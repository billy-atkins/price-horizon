using Npgsql;
using System.Text.Json;

namespace PriceHorizon.Query;

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report
internal sealed record Activity(Guid Delivery, DateTime Asked, bool Confirmed, JsonElement? Answer,
    string? Issuer = null, string? Subject = null);

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Report assembly
internal sealed record UsageCount(int Total, int Earlier, int Certified, DateTime CoveredFrom, DateTime Until, bool Complete)
{
    // @app-spec specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification
    public string Label => Complete ? "complete" : "retained only";

    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Report assembly
    public static UsageCount Count(IEnumerable<Activity> items, DateTime from, DateTime until, DateTime continuous)
    {
        var times = items.Select(x => x.Asked).Where(at => at >= from && at < until).ToArray();
        var boundary = continuous < from ? from : continuous > until ? until : continuous;
        var earlier = times.Count(at => at < boundary);
        return new(times.Length, earlier, times.Length - earlier, boundary, until, continuous <= from);
    }
}

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report
internal sealed record AccuracyRow(Guid ForecastId, string BusinessUnit, string Origin, string Competitor,
    string Brand, string Market, DateOnly? Start, DateOnly? End, string? Currency, string? Vintage,
    JsonElement Evidence, string State, string? Reason, DateTime? Cutoff, decimal? SignedError,
    string? Verdict, JsonElement? Outcome, UsageCount Deliveries, UsageCount Receipts, Activity[]? Details);

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report
internal sealed record AccuracyReport(DateTime Snapshot, DateTime From, DateTime Until,
    int Scored, AccuracyRow[] Rows)
{
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § History available for counting
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Initial comparison
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Report assembly
    internal static async Task<AccuracyReport> Read(NpgsqlConnection db, string[] units, bool details,
        DateTime from, DateTime until, CancellationToken ct)
    {
        await using var cmd = new NpgsqlCommand("""
            SELECT transaction_timestamp(),measure,greatest(continuous_from,purged_through)
            FROM query_intake.accuracy_history;

            SELECT used.forecast_id,u.code,d.resource_id,a.occurred_at,c.id IS NOT NULL,
                   CASE WHEN @details THEN d.representation END,
                   CASE WHEN @details THEN a.issuer END, CASE WHEN @details THEN a.subject END
            FROM query_intake.question_audit a
            JOIN control_plane.business_unit u ON u.id=a.business_unit_id
            JOIN query_intake.delivered_answer d ON d.id=a.delivered_answer_id
            JOIN query_intake.forecast_reference r ON r.id=d.effective_price_forecast_id
            CROSS JOIN LATERAL (
                SELECT r.forecast_id
                UNION
                SELECT (region->>'forecastId')::uuid
                FROM json_array_elements(d.representation->'regions') AS region
                WHERE region->>'forecastId' IS NOT NULL
            ) used
            LEFT JOIN query_intake.delivery_receipt c ON c.delivered_answer_id=d.id
            WHERE u.code=ANY(@units) AND a.occurred_at>=@fromDate AND a.occurred_at<@until
            ORDER BY a.occurred_at,d.resource_id;

            SELECT f.forecast_id,f.unit_id,f.origin,f.competitor,f.brand,f.market,f.starts,f.ends,
                   f.currency,f.vintage,f.result, d.state,d.reason,coalesce(o.cutoff,d.cutoff),
                   coalesce(o.signed_error,d.signed_error),o.verdict,
                   CASE WHEN o.verdict IS NOT NULL THEN jsonb_build_object('observedPrice',o.observed_price,
                     'actualVintage',o.actual_vintage,'sources',o.sources,'move',o.move) END
            FROM accuracy_forecast f
            LEFT JOIN accuracy_outcome o USING(forecast_id)
            LEFT JOIN accuracy_disposition d USING(forecast_id)
            WHERE f.unit_id=ANY(@units) ORDER BY f.unit_id,f.forecast_id
            """, db);
        cmd.Parameters.AddWithValue("units", units);
        cmd.Parameters.AddWithValue("fromDate", from);
        cmd.Parameters.AddWithValue("until", until);
        cmd.Parameters.AddWithValue("details", details);
        await using var reader = await cmd.ExecuteReaderAsync(ct);
        var snapshot = DateTime.UtcNow;
        var coverage = new Dictionary<string, DateTime>();
        while (await reader.ReadAsync(ct))
        {
            snapshot = reader.GetDateTime(0);
            coverage[reader.GetString(1)] = reader.GetDateTime(2);
        }
        var questions = coverage.GetValueOrDefault("questions", snapshot);
        var receipts = coverage.GetValueOrDefault("receipts", snapshot);
        if (questions > receipts) receipts = questions;
        await reader.NextResultAsync(ct);
        var activity = new Dictionary<(Guid, string), List<Activity>>();
        while (await reader.ReadAsync(ct))
        {
            var key = (reader.GetGuid(0), reader.GetString(1));
            if (!activity.TryGetValue(key, out var list)) activity[key] = list = [];
            list.Add(new(reader.GetGuid(2), reader.GetDateTime(3), reader.GetBoolean(4),
                details ? reader.GetFieldValue<JsonElement>(5) : null,
                details ? reader.GetString(6) : null, details ? reader.GetString(7) : null));
        }
        await reader.NextResultAsync(ct);
        var rows = new List<AccuracyRow>();
        while (await reader.ReadAsync(ct))
        {
            var id = reader.GetGuid(0);
            var unit = reader.GetString(1);
            var uses = activity.GetValueOrDefault((id, unit)) ?? [];
            DateOnly? end = reader.IsDBNull(7) ? null : reader.GetFieldValue<DateOnly>(7);
            var verdict = reader.IsDBNull(15) ? null : reader.GetString(15);
            var open = end > DateOnly.FromDateTime(snapshot);
            rows.Add(new(id, unit, reader.GetString(2), reader.GetString(3), reader.GetString(4), reader.GetString(5),
                reader.IsDBNull(6) ? null : reader.GetFieldValue<DateOnly>(6), end,
                reader.IsDBNull(8) ? null : reader.GetString(8), reader.IsDBNull(9) ? null : reader.GetString(9),
                reader.GetFieldValue<JsonElement>(10),
                verdict != null ? "scored" : !reader.IsDBNull(11) ? reader.GetString(11) :
                    open ? "pending period" : "pending actuals",
                verdict != null ? null : !reader.IsDBNull(12) ? reader.GetString(12) :
                    open ? "Target window still open" : "Awaiting the first scheduled check of comparable observations",
                reader.IsDBNull(13) ? null : reader.GetDateTime(13), reader.IsDBNull(14) ? null : reader.GetDecimal(14),
                verdict, reader.IsDBNull(16) ? null : reader.GetFieldValue<JsonElement>(16),
                UsageCount.Count(uses, from, until, questions),
                UsageCount.Count(uses.Where(x => x.Confirmed), from, until, receipts), details ? uses.ToArray() : null));
        }
        return new(snapshot, from, until, rows.Count(r => r.Verdict != null), rows.ToArray());
    }
}
