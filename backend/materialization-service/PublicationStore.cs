using System.Text.Json;
using DbUp;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
public sealed class PublicationStore(NpgsqlDataSource source)
{
    public static void Migrate(string connectionString)
    {
        var result = DeployChanges.To.PostgresqlDatabase(connectionString)
            .WithScriptsEmbeddedInAssembly(typeof(PublicationStore).Assembly)
            .WithTransaction().Build().PerformUpgrade();
        if (!result.Successful) throw result.Error;
    }

    public async Task<bool> Exists(Guid id, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("SELECT 1 FROM forecast_publication WHERE resource_id=$1");
        cmd.Parameters.AddWithValue(id);
        return await cmd.ExecuteScalarAsync(ct) is not null;
    }

    public async Task<bool> IsStaged(Guid id, int horizon, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("SELECT 1 FROM forecast_bundle WHERE publication_id=(SELECT id FROM forecast_publication WHERE resource_id=$1) AND horizon=$2");
        cmd.Parameters.AddWithValue(id);
        cmd.Parameters.AddWithValue(horizon);
        return await cmd.ExecuteScalarAsync(ct) is not null;
    }

    public async Task Begin(Guid id, ForecastGrid grid, DateOnly scoringDate, string authority, string subject, CancellationToken ct)
    {
        await using var db = await source.OpenConnectionAsync(ct);
        await using var tx = await db.BeginTransactionAsync(ct);
        await using var unit = new NpgsqlCommand(
            """
            INSERT INTO publication_unit(unit_code,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
            VALUES ($1,$2,$3,$2,$3) ON CONFLICT DO NOTHING
            """, db, tx);
        unit.Parameters.AddWithValue(grid.Unit);
        unit.Parameters.AddWithValue(authority);
        unit.Parameters.AddWithValue(subject);
        await unit.ExecuteNonQueryAsync(ct);
        await using var create = new NpgsqlCommand("""
            INSERT INTO forecast_publication(resource_id,unit_id,predecessor,manifest,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
            SELECT $1,id,current_publication,$3::jsonb,$4,$5,$4,$5 FROM publication_unit WHERE unit_code=$2
            ON CONFLICT(resource_id) DO NOTHING
            """, db, tx);
        create.Parameters.AddWithValue(id);
        create.Parameters.AddWithValue(grid.Unit);
        create.Parameters.AddWithValue(JsonSerializer.Serialize(new { grid, scoringDate, horizons = new[] { 1, 3, 6, 12 } }));
        create.Parameters.AddWithValue(authority);
        create.Parameters.AddWithValue(subject);
        await create.ExecuteNonQueryAsync(ct);
        await tx.CommitAsync(ct);
    }

    public async Task Stage(Guid id, ForecastResult result, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("""
            INSERT INTO forecast_bundle(publication_id,horizon,result,created_by_issuer,created_by_subject,computed_via)
            SELECT id,$2,$3::jsonb,created_by_issuer,created_by_subject,'batch' FROM forecast_publication WHERE resource_id=$1 AND NOT published
            ON CONFLICT(publication_id,horizon) DO NOTHING
            """);
        cmd.Parameters.AddWithValue(id);
        cmd.Parameters.AddWithValue(result.Horizon);
        cmd.Parameters.AddWithValue(JsonSerializer.Serialize(result));
        await cmd.ExecuteNonQueryAsync(ct);
    }

    public async Task<bool> Publish(Guid id, CancellationToken ct)
    {
        await using var db = await source.OpenConnectionAsync(ct);
        await using var tx = await db.BeginTransactionAsync(ct);
        // Serialize switches for this unit. Read the current pointer after acquiring its lock.
        await using var guard = new NpgsqlCommand("""
            SELECT u.id FROM publication_unit u JOIN forecast_publication p ON p.unit_id=u.id
            WHERE p.resource_id=$1 FOR UPDATE OF u
            """, db, tx);
        guard.Parameters.AddWithValue(id);
        if (await guard.ExecuteScalarAsync(ct) is null) throw new InvalidOperationException("Unknown publication.");
        await using var promote = new NpgsqlCommand("""
            UPDATE publication_unit u SET current_publication=p.id, updated_at=transaction_timestamp(),
                updated_by_issuer=p.created_by_issuer, updated_by_subject=p.created_by_subject
            FROM forecast_publication p
            WHERE p.resource_id=$1 AND u.id=p.unit_id AND NOT p.published
              AND u.current_publication IS NOT DISTINCT FROM p.predecessor
              AND (SELECT count(*) FROM forecast_bundle WHERE publication_id=p.id)=4
            """, db, tx);
        promote.Parameters.AddWithValue(id);
        if (await promote.ExecuteNonQueryAsync(ct) == 1)
        {
            await using var mark = new NpgsqlCommand("UPDATE forecast_publication SET published=true, updated_at=transaction_timestamp(), updated_by_issuer=created_by_issuer, updated_by_subject=created_by_subject WHERE resource_id=$1", db, tx);
            mark.Parameters.AddWithValue(id);
            await mark.ExecuteNonQueryAsync(ct);
        }
        await using var outcome = new NpgsqlCommand("SELECT published FROM forecast_publication WHERE resource_id=$1", db, tx);
        outcome.Parameters.AddWithValue(id);
        var published = (bool)(await outcome.ExecuteScalarAsync(ct))!;
        await tx.CommitAsync(ct);
        return published;
    }
}
