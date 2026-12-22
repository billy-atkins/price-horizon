using Npgsql;
using NpgsqlTypes;
using System.Text.Json;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
public sealed class AccuracyWorker(NpgsqlDataSource source)
{
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
    public async Task Run(CancellationToken ct)
    {
        using var timer = new PeriodicTimer(TimeSpan.FromMinutes(1));
        do
        {
            try { await CatchUp(DateTime.UtcNow, ct); }
            catch (NpgsqlException ex) when (!ct.IsCancellationRequested)
            {
                Console.Error.WriteLine($"Comparison cutoff retained for retry ({ex.SqlState ?? "connection"}).");
            }
        } while (await timer.WaitForNextTickAsync(ct));
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
    public async Task CatchUp(DateTime through, CancellationToken ct)
    {
        await using var db = await source.OpenConnectionAsync(ct);
        while (true)
        {
            await using var tx = await db.BeginTransactionAsync(ct);
            await using var due = new NpgsqlCommand(
                "SELECT next_due FROM accuracy_cutoff WHERE singleton FOR UPDATE", db, tx);
            if (await due.ExecuteScalarAsync(ct) is not DateTime nightly)
                throw new InvalidOperationException("Missing comparison schedule.");
            await using var pending = new NpgsqlCommand(
                "SELECT min(due) FROM accuracy_refresh_cutoff", db, tx);
            var cutoff = await pending.ExecuteScalarAsync(ct) is DateTime refresh && refresh < nightly
                ? refresh : nightly;
            if (cutoff > through) return;
            await using var comparison = new NpgsqlCommand(Compare, db, tx);
            comparison.Parameters.AddWithValue(cutoff);
            await comparison.ExecuteNonQueryAsync(ct);
            await using var advance = new NpgsqlCommand("""
                WITH completed AS (DELETE FROM accuracy_refresh_cutoff WHERE due=$1)
                UPDATE accuracy_cutoff SET next_due=next_due + interval '24 hours' WHERE next_due=$1
                """, db, tx);
            advance.Parameters.AddWithValue(cutoff);
            await advance.ExecuteNonQueryAsync(ct);
            await tx.CommitAsync(ct);
        }
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
    public async Task Import(JsonElement periods, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("""
            INSERT INTO accuracy_actual(vintage_id,unit_id,competitor,brand,market,currency,physical_unit,
                price_basis,calendar,starts,ends,complete,list_price,promotion,rebate,surcharge,sources)
            SELECT vintage_id,unit_id,competitor,brand,market,currency,physical_unit,price_basis,calendar,
                starts,ends,complete,list_price,promotion,rebate,surcharge,sources
            FROM jsonb_to_recordset($1) AS p(vintage_id uuid,unit_id text,competitor text,brand text,market text,
                currency text,physical_unit text,price_basis text,calendar text,starts date,ends date,
                complete boolean,list_price numeric,promotion numeric,rebate numeric,surcharge numeric,sources text[])
            ON CONFLICT (vintage_id) DO NOTHING
            """);
        cmd.Parameters.AddWithValue(NpgsqlDbType.Jsonb, periods.GetRawText());
        await cmd.ExecuteNonQueryAsync(ct);
    }

    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Reading the verdict
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check § Comparison eligibility
    private const string Compare = """
        WITH candidates AS (
            SELECT f.*, (result->>'StartingPrice')::numeric AS base,
                (result->>'Move')::numeric AS predicted, (result->>'DeadZone')::numeric AS threshold,
                (result->>'Lower')::numeric AS low, (result->>'Upper')::numeric AS high,
                result->>'Direction' AS direction, a.vintage_id,a.sources,
                a.list_price-a.promotion-a.rebate+a.surcharge AS observed
            FROM accuracy_forecast f
            LEFT JOIN LATERAL (
                SELECT * FROM accuracy_actual a WHERE a.ingested_at<=$1 AND a.complete
                    AND (a.unit_id,a.competitor,a.brand,a.market,a.currency,a.physical_unit,a.price_basis,
                         a.calendar,a.starts,a.ends) =
                        (f.unit_id,f.competitor,f.brand,f.market,f.currency,'unit',f.price_basis,
                         f.calendar,f.starts,f.ends)
                ORDER BY a.ingested_at,a.vintage_id LIMIT 1
            ) a ON true
            WHERE available_at<=$1 AND NOT EXISTS (
                SELECT FROM accuracy_outcome o WHERE o.forecast_id=f.forecast_id)
        ), eligible AS (
            SELECT *, observed-base AS actual,
                CASE WHEN num_nulls(base,predicted,threshold,low,high,direction,currency,price_basis,calendar)>0
                         THEN 'Original terms unavailable'
                     WHEN starts IS NULL OR ends IS NULL OR starts>=ends OR target IS NULL
                          OR target<starts OR target>=ends THEN 'Ambiguous target interval'
                     WHEN ends>($1 AT TIME ZONE 'UTC')::date THEN 'Target window still open'
                     WHEN vintage_id IS NULL THEN 'Awaiting complete comparable observations' END AS missing
            FROM candidates
        ), judged AS (
            SELECT *, CASE WHEN missing IS NOT NULL THEN NULL
                      WHEN actual BETWEEN low AND high THEN 'Right'
                      WHEN base=0 AND actual<>0 THEN NULL
                      WHEN direction=(CASE WHEN actual=0 OR abs(actual)<threshold*base THEN 'stable'
                                        WHEN actual>0 THEN 'increase' ELSE 'decrease' END) THEN 'Right direction'
                      ELSE 'Wrong' END AS verdict
            FROM eligible
        ), scored AS (
            INSERT INTO accuracy_outcome(forecast_id,cutoff,starts,ends,observed_price,actual_vintage,
                                          sources,move,signed_error,verdict)
            SELECT forecast_id,$1,starts,ends,observed,vintage_id,sources,actual,predicted-actual,verdict
            FROM judged WHERE verdict IS NOT NULL ON CONFLICT DO NOTHING
        )
        INSERT INTO accuracy_disposition(forecast_id,cutoff,state,reason,signed_error)
        SELECT forecast_id,$1,CASE missing WHEN 'Target window still open' THEN 'pending period'
                  WHEN 'Awaiting complete comparable observations' THEN 'pending actuals' ELSE 'unevaluable' END,
               coalesce(missing,'Zero starting price prevents direction comparison'),
               CASE WHEN missing IS NULL THEN predicted-actual END
        FROM judged WHERE verdict IS NULL
        ON CONFLICT (forecast_id) DO UPDATE SET cutoff=excluded.cutoff,state=excluded.state,
            reason=excluded.reason,signed_error=excluded.signed_error
        WHERE excluded.cutoff>accuracy_disposition.cutoff
        """;
}
