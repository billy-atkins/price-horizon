using System.Text.Json;
using DbUp;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
public sealed class PublicationStore(NpgsqlDataSource source)
{
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    public static void Migrate(string connectionString)
    {
        // Standalone publication databases can predate corpus provisioning.
        // Leave the vector migration pending until the installation supplies pgvector.
        using var db = new NpgsqlConnection(connectionString);
        db.Open();
        using var check = new NpgsqlCommand("SELECT to_regtype('vector') IS NOT NULL", db);
        var corpus = check.ExecuteScalar() is true;
        var result = DeployChanges.To.PostgresqlDatabase(connectionString)
            .WithScriptsEmbeddedInAssembly(typeof(PublicationStore).Assembly,
                name => name.EndsWith(".sql", StringComparison.Ordinal) &&
                    (corpus || !name.EndsWith("006_source_vectors.sql", StringComparison.Ordinal)))
            .WithTransaction().Build().PerformUpgrade();
        if (!result.Successful) throw result.Error;
    }

    public async Task<bool> Exists(Guid id, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("SELECT 1 FROM forecast_publication WHERE resource_id=$1");
        cmd.Parameters.AddWithValue(id);
        return await cmd.ExecuteScalarAsync(ct) is not null;
    }

    public async Task<bool> IsStaged(Guid id, ForecastGrid grid, int horizon, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("SELECT 1 FROM forecast_bundle WHERE publication_id=(SELECT id FROM forecast_publication WHERE resource_id=$1) AND horizon=$2 AND competitor=$3 AND brand=$4 AND market=$5");
        cmd.Parameters.AddWithValue(id);
        cmd.Parameters.AddWithValue(horizon);
        cmd.Parameters.AddWithValue(grid.Competitor);
        cmd.Parameters.AddWithValue(grid.Brand);
        cmd.Parameters.AddWithValue(grid.Market);
        return await cmd.ExecuteScalarAsync(ct) is not null;
    }

    // @app-spec specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    public async Task<PublicationInput> Configure(PublicationInput input, CancellationToken ct)
    {
        var first = input.Validate();
        await using var installation = await source.OpenConnectionAsync(ct);
        if (await HasHistory(installation, ct))
        {
            await using var release = new NpgsqlCommand("SELECT application_version,models FROM control_plane.installed_versions WHERE revision>0", installation);
            await using var active = await release.ExecuteReaderAsync(ct);
            if (await active.ReadAsync(ct))
            {
                var version = active.GetString(0);
                var pins = JsonSerializer.Deserialize<Dictionary<string, string>>(active.GetString(1))!;
                ForecastGrid Pin(ForecastGrid grid) => grid with
                {
                    ApplicationVersion = version,
                    Models = new(pins["list-price"], pins["promotion-depth"], pins["elasticity"], pins["competitor-price-response"]),
                    Simulation = grid.Simulation is { } simulation ? simulation with
                    {
                        Registry = simulation.Registry.ToDictionary(pair => pair.Key, pair => pins.TryGetValue(pair.Key, out var pin)
                            ? pair.Value with { Version = pin } : pair.Value)
                    } : null
                };
                input = input with { Grids = input.Grids.Select(Pin).ToArray(), UnitSnapshot = Pin(first) };
                first = input.Validate();
            }
        }
        await installation.CloseAsync();
        var config = await UnitConfiguration.Read(source, first.Unit, ct);
        if (config == null) return input;
        var retired = config["retired"]?.AsObject();
        var settings = config["settings"];
        bool Active(string competitor) => retired?[competitor] == null;
        ForecastGrid Apply(ForecastGrid grid) => grid with
        {
            MembershipRevision = config["membershipVersion"]?.GetValue<string>() ?? grid.MembershipRevision,
            ConfigurationVersion = settings?["Version"]?.GetValue<string>() ?? grid.ConfigurationVersion,
            DeadZone = settings?["DeadZone"]?.GetValue<decimal>() ?? grid.DeadZone
        };
        return input with
        {
            Grids = input.Grids.Where(g => Active(g.Competitor)).Select(Apply).ToArray(),
            UnitSnapshot = Apply(first),
            LocalPrices = input.LocalPrices?.Where(p => Active(p.Competitor)).ToArray(),
            LocalMeasures = input.LocalMeasures?.Where(p => Active(p.Competitor)).ToArray(),
            RetiredBrands = (input.RetiredBrands ?? []).Concat(input.Grids.Where(g => !Active(g.Competitor))
                .Select(g => new MembershipKey(g.Competitor, g.Brand))).Distinct().ToArray()
        };
    }

    public Task Begin(Guid id, ForecastGrid grid, DateOnly scoringDate, string authority, string subject, CancellationToken ct) =>
        Begin(id, grid, new { grid, scoringDate, horizons = PublicationInput.Horizons }, authority, subject, ct);

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    public Task BeginGrid(Guid id, PublicationInput input, DateOnly scoringDate, string authority, string subject, CancellationToken ct, PublicationInput? original = null)
    {
        var grid = input.Validate();
        var manifest = new
        {
            grid,
            grids = input.Grids,
            marketParents = input.MarketParents,
            localPrices = input.LocalPrices,
            localMeasures = input.LocalMeasures,
            retiredMemberships = input.RetiredBrands ?? [],
            scoringDate,
            horizons = PublicationInput.Horizons
        };
        return Begin(id, grid, manifest, authority, subject, ct, original, input.RetiredBrands);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    private async Task Begin(Guid id, ForecastGrid grid, object manifest, string authority, string subject, CancellationToken ct,
        PublicationInput? original = null, MembershipKey[]? retired = null)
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
            SELECT $1,u.id,u.current_publication,
                CASE WHEN $3::jsonb ? 'grids' THEN $3::jsonb || jsonb_build_object('retiredMemberships', COALESCE((
                    SELECT jsonb_agg(jsonb_build_object('Competitor',competitor,'Brand',brand) ORDER BY competitor,brand) FROM (
                        SELECT m->>'Competitor' AS competitor, m->>'Brand' AS brand FROM jsonb_array_elements($3::jsonb->'retiredMemberships') m
                        UNION
                        SELECT m->>'Competitor', m->>'Brand' FROM jsonb_array_elements(previous.manifest->'retiredMemberships') m
                        UNION
                        SELECT competitor, brand FROM required_forecast_cells WHERE publication_id=previous.id
                        EXCEPT
                        SELECT g->>'Competitor', g->>'Brand' FROM jsonb_array_elements($3::jsonb->'grids') g
                    ) retired
                ), '[]'::jsonb)) ELSE $3::jsonb END,$4,$5,$4,$5
            FROM publication_unit u LEFT JOIN forecast_publication previous ON previous.id=u.current_publication
            WHERE u.unit_code=$2
            ON CONFLICT(resource_id) DO NOTHING
            """, db, tx);
        create.Parameters.AddWithValue(id);
        create.Parameters.AddWithValue(grid.Unit);
        create.Parameters.AddWithValue(JsonSerializer.Serialize(manifest));
        create.Parameters.AddWithValue(authority);
        create.Parameters.AddWithValue(subject);
        if (await create.ExecuteNonQueryAsync(ct) == 1)
        {
            // Bind once, before promotion. A later correction may have the same vintage.
            await using var bind = new NpgsqlCommand("""
                INSERT INTO publication_source(publication_id,grid_id,created_by_issuer,created_by_subject)
                SELECT p.id,g.id,$2,$3 FROM forecast_publication p
                JOIN publication_unit u ON u.id=p.unit_id
                CROSS JOIN LATERAL jsonb_array_elements(coalesce($4::jsonb,p.manifest->'grids',
                    jsonb_build_array(p.manifest->'grid'))) member
                JOIN prepared_grid g ON g.unit_code=u.unit_code AND g.grid=member
                WHERE p.resource_id=$1
                """, db, tx);
            bind.Parameters.AddWithValue(id);
            bind.Parameters.AddWithValue(authority);
            bind.Parameters.AddWithValue(subject);
            var keys = original?.Grids.Where(g => !(retired ?? []).Contains(new MembershipKey(g.Competitor, g.Brand)));
            bind.Parameters.AddWithValue(keys == null ? (object)DBNull.Value : JsonSerializer.Serialize(keys));
            // A full imported snapshot declares its own membership. A prepared feed must
            // also account for every cell of its predecessor, even if no input survived.
            var bound = await bind.ExecuteNonQueryAsync(ct);
            await using var predecessor = new NpgsqlCommand("""
                SELECT EXISTS (SELECT FROM publication_source s JOIN forecast_publication p
                    ON p.predecessor=s.publication_id WHERE p.resource_id=$1)
                """, db, tx);
            predecessor.Parameters.AddWithValue(id);
            if (bound > 0 || original != null && await predecessor.ExecuteScalarAsync(ct) is true)
            {
                // Recheck membership against the predecessor chosen by this transaction.
                await using var omitted = new NpgsqlCommand("""
                    SELECT EXISTS (
                        SELECT competitor,brand,market FROM required_forecast_cells
                        WHERE publication_id=(SELECT predecessor FROM forecast_publication WHERE resource_id=$1)
                        AND NOT EXISTS (SELECT FROM jsonb_array_elements($2::jsonb) r
                            WHERE r->>'Competitor'=competitor AND r->>'Brand'=brand)
                        EXCEPT
                        SELECT competitor,brand,market FROM required_forecast_cells
                        WHERE publication_id=(SELECT id FROM forecast_publication WHERE resource_id=$1))
                    """, db, tx);
                omitted.Parameters.AddWithValue(id);
                omitted.Parameters.AddWithValue(JsonSerializer.Serialize(retired ?? []));
                if (await omitted.ExecuteScalarAsync(ct) is true)
                    throw new InvalidDataException("Partial prepared publication.");
            }
            await BindSupport("list-price", grid.Models.ListPrice);
            await BindSupport("promotion-depth", grid.Models.PromotionDepth);
        }
        await tx.CommitAsync(ct);

        // @app-spec specs/application/technical/model-registry.md § Model registry
        async Task BindSupport(string model, string version)
        {
            if (!grid.Support.TryGetValue(model, out var entry) || entry?.Version != version ||
                entry.CanonicalDeclaration() is not { } keys)
                throw new InvalidDataException($"Unknown model support for {model}/{version}.");
            await using var insert = new NpgsqlCommand("""
                INSERT INTO model_lead_time_declaration
                    (model_name,model_version,supported_keys,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                VALUES ($1,$2,$3,$4,$5,$4,$5) ON CONFLICT (model_name,model_version) DO NOTHING
                """, db, tx);
            insert.Parameters.AddWithValue(model);
            insert.Parameters.AddWithValue(version);
            insert.Parameters.AddWithValue(keys);
            insert.Parameters.AddWithValue(authority);
            insert.Parameters.AddWithValue(subject);
            if (await insert.ExecuteNonQueryAsync(ct) == 1) return;
            await using var existing = new NpgsqlCommand("""
                SELECT supported_keys FROM model_lead_time_declaration WHERE model_name=$1 AND model_version=$2
                """, db, tx);
            existing.Parameters.AddWithValue(model);
            existing.Parameters.AddWithValue(version);
            if (await existing.ExecuteScalarAsync(ct) is not string[] stored || !stored.SequenceEqual(keys))
                throw new InvalidDataException($"Conflicting model support for {model}/{version}.");
        }
    }

    public Task Stage(Guid id, ForecastResult result, CancellationToken ct) =>
        Stage(id, null, result, ct);

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    public async Task Stage(Guid id, ForecastGrid? grid, ForecastResult result, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("""
            INSERT INTO forecast_bundle(publication_id, competitor, brand, market, horizon, result,
                created_by_issuer, created_by_subject, computed_via)
            SELECT p.id, k.competitor, k.brand, k.market, k.horizon, $3::jsonb,
                p.created_by_issuer, p.created_by_subject, 'batch'
            FROM forecast_publication p JOIN required_forecast_cells k ON k.publication_id=p.id
            WHERE p.resource_id=$1 AND NOT p.published AND k.horizon=$2
                AND (($4 IS NULL AND NOT (p.manifest ? 'grids'))
                    OR (k.competitor=$4 AND k.brand=$5 AND k.market=$6))
            ON CONFLICT(publication_id,competitor,brand,market,horizon) DO NOTHING
            """);
        cmd.Parameters.AddWithValue(id);
        cmd.Parameters.AddWithValue(result.Horizon);
        cmd.Parameters.AddWithValue(JsonSerializer.Serialize(result));
        foreach (var value in new[] { grid?.Competitor, grid?.Brand, grid?.Market })
            cmd.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Text, (object?)value ?? DBNull.Value);
        await cmd.ExecuteNonQueryAsync(ct);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Publication decision
    public async Task<bool> Publish(Guid id, CancellationToken ct, string? runId = null)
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
              AND NOT EXISTS (SELECT FROM conflicted_publication_models c WHERE c.publication_id=p.id)
              AND (p.manifest ? 'grids' OR NOT EXISTS (
                  SELECT 1 FROM forecast_publication previous
                  WHERE previous.id=p.predecessor AND previous.manifest ? 'grids'
              ))
              AND NOT EXISTS (
                  SELECT competitor,brand,market,horizon FROM required_forecast_cells WHERE publication_id=p.id
                  EXCEPT
                  SELECT competitor,brand,market,horizon FROM forecast_bundle WHERE publication_id=p.id
              )
              AND NOT EXISTS (
                  SELECT competitor,brand,market,horizon FROM forecast_bundle WHERE publication_id=p.id
                  EXCEPT
                  SELECT competitor,brand,market,horizon FROM required_forecast_cells WHERE publication_id=p.id
              )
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
        if (runId != null && await HasHistory(db, ct))
        {
            await using var record = new NpgsqlCommand("""
                INSERT INTO control_plane.refresh_run(run_id,unit,result)
                SELECT $1,u.unit_code,CASE WHEN p.published THEN 'published'
                    WHEN u.current_publication IS DISTINCT FROM p.predecessor THEN 'superseded' ELSE 'failed' END
                FROM publication_unit u JOIN forecast_publication p ON u.id=p.unit_id WHERE p.resource_id=$2
                ON CONFLICT DO NOTHING
                """, db, tx);
            record.Parameters.AddWithValue(runId);
            record.Parameters.AddWithValue(id);
            await record.ExecuteNonQueryAsync(ct);
        }
        await tx.CommitAsync(ct);
        return published;
    }

    private static async Task<bool> HasHistory(NpgsqlConnection db, CancellationToken ct)
    {
        await using var check = new NpgsqlCommand("SELECT EXISTS (SELECT FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='control_plane' AND c.relname='refresh_run')", db);
        return await check.ExecuteScalarAsync(ct) is true;
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Publication decision
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
    public async Task<string> RecordRun(string id, string unit, bool success, RefreshTrigger[] triggers, CancellationToken ct)
    {
        await using var db = await source.OpenConnectionAsync(ct);
        string result = success ? "published" : "failed";
        if (!await HasHistory(db, ct)) return result;
        await using var command = new NpgsqlCommand("""
            INSERT INTO control_plane.refresh_run(run_id,unit,result,first_trigger,last_trigger,triggers,completed_at)
            VALUES($1,$2,$3,$4,$5,$6::jsonb,clock_timestamp())
            ON CONFLICT (run_id) DO UPDATE SET first_trigger=excluded.first_trigger,last_trigger=excluded.last_trigger,
                triggers=excluded.triggers,completed_at=coalesce(refresh_run.completed_at,excluded.completed_at)
            RETURNING result
            """, db);
        command.Parameters.AddWithValue(id);
        command.Parameters.AddWithValue(unit);
        command.Parameters.AddWithValue(result);
        command.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.TimestampTz, (object?)triggers.Min(t => (DateTime?)t.First) ?? DBNull.Value);
        command.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.TimestampTz, (object?)triggers.Max(t => (DateTime?)t.Last) ?? DBNull.Value);
        command.Parameters.AddWithValue(JsonSerializer.Serialize(triggers, JsonSerializerOptions.Web));
        return (string)(await command.ExecuteScalarAsync(ct))!;
    }
}
