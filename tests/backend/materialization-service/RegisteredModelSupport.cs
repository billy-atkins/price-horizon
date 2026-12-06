using System.Text.Json;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Xunit;

public sealed class RegisteredModelSupport
{
    // @app-spec specs/application/technical/model-registry.md § Model registry
    [Fact]
    public void PublicationComparesPinnedSupportByDurationSet()
    {
        var first = JsonSerializer.Deserialize<ForecastGrid>(File.ReadAllText(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json")))!;
        var second = first with { Brand = first.Brand + "-other", Support = new(first.Support) };
        var pin = first.Support["list-price"];
        var equivalent = pin with { MonthHorizons = [6, 1], LeadTimes = [new(1, "year"), new(3, "month"), new(6, "month")] };
        second.Support["list-price"] = equivalent;
        var publication = new PublicationInput([first, second]);
        Assert.Same(first, publication.Validate());
        var simulation = second.Simulation!;
        var changedRegistry = new Dictionary<string, SimulationVersion>(simulation.Registry);
        changedRegistry["volume"] = changedRegistry["volume"] with { ReferenceWidth = 250 };
        var conflict = second with { Simulation = simulation with { Registry = changedRegistry } };
        Assert.Throws<InvalidDataException>(() => new PublicationInput([first, conflict]).Validate());
        foreach (var mismatch in new[] { equivalent with { Version = pin.Version + "-other" },
            equivalent with { ValidatedOn = pin.ValidatedOn.AddDays(1) },
            equivalent with { LeadTimes = [new(1, "year"), new(90, "day")] } })
        {
            second.Support["list-price"] = mismatch;
            Assert.Throws<InvalidDataException>(() => publication.Validate());
        }
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    [Fact]
    public async Task LegacyConflictsAndConcurrentWritersPreserveThePinnedDeclaration()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(4));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:bootstrap-db-password={password}", $"--Parameters:workload-secret={Guid.NewGuid():N}"], ct);
        foreach (var other in builder.Resources.OfType<ContainerResource>().Where(r => r.Name != "publication-db").ToArray())
            builder.Resources.Remove(other);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("publication-db", ct);
        var endpoint = app.GetEndpoint("publication-db", "tcp");
        var connection = new NpgsqlConnectionStringBuilder
        {
            Host = endpoint.Host,
            Port = endpoint.Port,
            Username = "postgres",
            Password = password,
            Database = "postgres"
        };
        await using var bootstrap = NpgsqlDataSource.Create(connection.ConnectionString);
        // The container can report running while Postgres is restarting after its init scripts.
        while (true)
        {
            try { await using var ready = await bootstrap.OpenConnectionAsync(ct); break; }
            catch (NpgsqlException e) when (e.IsTransient) { await Task.Delay(TimeSpan.FromSeconds(1), ct); }
        }
        await using (var create = bootstrap.CreateCommand("CREATE DATABASE registry_upgrade"))
            await create.ExecuteNonQueryAsync(ct);
        connection.Database = "registry_upgrade";
        var legacy = DbUp.DeployChanges.To.PostgresqlDatabase(connection.ConnectionString)
            .WithScriptsEmbeddedInAssembly(typeof(PublicationStore).Assembly, name =>
                name.Contains("001_forecast_publications") || name.Contains("002_current_forecast_publications"))
            .WithTransaction().Build().PerformUpgrade();
        Assert.True(legacy.Successful, legacy.Error?.Message);
        await using var source = NpgsqlDataSource.Create(connection.ConnectionString);
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        await using var unit = source.CreateCommand("""
            INSERT INTO publication_unit(unit_code,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
            VALUES ($1,'issuer','writer','issuer','writer')
            """);
        unit.Parameters.AddWithValue(grid.Unit);
        await unit.ExecuteNonQueryAsync(ct);
        await using var current = source.CreateCommand("""
            INSERT INTO forecast_publication(unit_id,resource_id,manifest,published,created_by_issuer,created_by_subject,
                updated_by_issuer,updated_by_subject)
            SELECT id,gen_random_uuid(),$1::jsonb,true,'issuer','writer','issuer','writer' FROM publication_unit
            """);
        current.Parameters.AddWithValue(JsonSerializer.Serialize(new { grid, horizons = new[] { 3 } }));
        await current.ExecuteNonQueryAsync(ct);
        await using var stage = source.CreateCommand("""
            UPDATE publication_unit u SET current_publication=p.id FROM forecast_publication p WHERE p.unit_id=u.id;
            WITH pending AS (
                INSERT INTO forecast_publication(unit_id,resource_id,predecessor,manifest,created_by_issuer,created_by_subject,
                    updated_by_issuer,updated_by_subject)
                SELECT unit_id,gen_random_uuid(),id,manifest,'issuer','writer','issuer','writer' FROM forecast_publication
                RETURNING id)
            INSERT INTO forecast_bundle(publication_id,computed_via,horizon,result,created_by_issuer,created_by_subject)
            SELECT id,'batch',3,'{}','issuer','writer' FROM pending
            """);
        await stage.ExecuteNonQueryAsync(ct);
        await SeedLegacyConflict(source, ct);
        PublicationStore.Migrate(connection.ConnectionString);
        await VerifyUpgradeAndConcurrentWriters(source, grid, ct);
    }

    private static async Task SeedLegacyConflict(NpgsqlDataSource source, CancellationToken ct)
    {
        await using var seed = source.CreateCommand("""
            INSERT INTO forecast_publication(unit_id,resource_id,manifest,published,created_by_issuer,created_by_subject,
                updated_by_issuer,updated_by_subject)
            SELECT unit_id,gen_random_uuid(),jsonb_set(manifest,'{grid,Support,list-price,MonthHorizons}','[24]'),
                true,'issuer','writer','issuer','writer' FROM forecast_publication WHERE published
            """);
        Assert.Equal(1, await seed.ExecuteNonQueryAsync(ct));
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    private static async Task VerifyUpgradeAndConcurrentWriters(NpgsqlDataSource source, ForecastGrid grid, CancellationToken ct)
    {
        await using var capture = source.CreateCommand("SELECT conflicting_models FROM current_forecast_publications WHERE unit_id=$1");
        capture.Parameters.AddWithValue(grid.Unit);
        Assert.Equal(new[] { "list-price" }, (string[])(await capture.ExecuteScalarAsync(ct))!);
        var store = new PublicationStore(source);
        await using var staged = source.CreateCommand("""
            SELECT p.resource_id FROM forecast_publication p JOIN publication_unit u ON u.id=p.unit_id
            WHERE NOT p.published AND p.predecessor=u.current_publication
            """);
        Assert.False(await store.Publish((Guid)(await staged.ExecuteScalarAsync(ct))!, ct));
        Task Write(ForecastGrid input, Guid id) => store.Begin(id, input, input.Evidence.Snapshot, "issuer", "writer", ct);
        var rejected = Guid.NewGuid();
        await Assert.ThrowsAsync<InvalidDataException>(() => Write(grid, rejected));
        Assert.False(await store.Exists(rejected, ct));

        ForecastGrid Version(int months, string unit)
        {
            var pin = grid.Support["list-price"] with { Version = "corrected", MonthHorizons = [months] };
            return grid with
            {
                Unit = unit,
                Models = grid.Models with { ListPrice = pin.Version },
                Support = new(grid.Support) { ["list-price"] = pin }
            };
        }
        async Task<bool> Attempt(ForecastGrid input, Guid id)
        {
            try { await Write(input, id); return true; }
            catch (InvalidDataException) { return false; }
        }
        var first = Version(12, "concurrent-a");
        var second = Version(24, "concurrent-b");
        var ids = new[] { Guid.NewGuid(), Guid.NewGuid() };
        var accepted = await Task.WhenAll(Attempt(first, ids[0]), Attempt(second, ids[1]));
        Assert.NotEqual(accepted[0], accepted[1]);
        var winner = accepted[0] ? first : second;
        await Write(winner, ids[accepted[0] ? 0 : 1]);
        Assert.False(await store.Exists(ids[accepted[0] ? 1 : 0], ct));
        var equivalent = winner.Support["list-price"] with
        {
            MonthHorizons = null,
            LeadTimes = [new(accepted[0] ? 1 : 2, "year")]
        };
        await Write(winner with { Support = new(winner.Support) { ["list-price"] = equivalent } }, Guid.NewGuid());
    }
}
