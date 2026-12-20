using System.Net.Http.Headers;
using System.Security.Claims;
using System.Text.Json;
using Aspire.Hosting.Testing;
using Aspire.Hosting.ApplicationModel;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using PriceHorizon.Query;
using Temporalio.Activities;
using Temporalio.Client;
using Temporalio.Worker;
using Xunit;

public sealed class ScheduledForecastContract
{
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    [Fact]
    public async Task ScopedReadsStayOnTheirPublicationUntilTheNextRequest()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = deadline.Token;
        var writerPassword = Guid.NewGuid().ToString("N");
        var readerPassword = Guid.NewGuid().ToString("N");
        var personPassword = Guid.NewGuid().ToString("N");
        var clientSecret = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={Guid.NewGuid():N}", $"--Parameters:publication-db-password={writerPassword}",
             $"--Parameters:query-db-password={readerPassword}", $"--Parameters:query-person-password={personPassword}",
             $"--Parameters:query-test-client-secret={clientSecret}", "--LocalPorts:Identity=20480", "--LocalPorts:Model=20481"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        var principal = await LocalPerson(app.GetEndpoint("identity", "http"), personPassword, clientSecret, ct);
        var db = app.GetEndpoint("publication-db", "tcp");
        NpgsqlDataSource Connection(string user, string password) => NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host,
            Port = db.Port,
            Database = "pricehorizon",
            Username = user,
            Password = password
        }.ConnectionString);
        await using var writer = Connection("materialization", writerPassword);
        await using var reader = Connection("scheduled_query", readerPassword);
        var temporal = await TemporalClient.ConnectAsync(new(app.GetEndpoint("temporal", "grpc").Authority));
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        var grants = new List<UnitClaimMapping> { new("groups", "local-forecast-readers", "query_user", grid.Unit) };
        var query = new ScheduledForecastQuery(temporal, _ => Task.FromResult<IReadOnlyCollection<UnitClaimMapping>>(grants));
        var cell = new ScheduledCell(grid.Competitor, grid.Brand, grid.Market, 3);
        Task<ForecastLookup> Lookup(ScheduledCell target) => query.ReadAsync(principal, grid.Unit, target, ct);
        Assert.Equal(LookupOutcome.AwaitingPublication, (await Lookup(cell)).Outcome);
        await using (var forbidden = reader.CreateCommand("SELECT * FROM forecast_bundle"))
            Assert.Equal("42501", (await Assert.ThrowsAsync<PostgresException>(() => forbidden.ExecuteScalarAsync(ct))).SqlState);
        await using (var forbidden = reader.CreateCommand("UPDATE forecast_publication SET published=false WHERE false"))
            Assert.Equal("42501", (await Assert.ThrowsAsync<PostgresException>(() => forbidden.ExecuteNonQueryAsync(ct))).SqlState);

        Task<bool> Publish() => temporal.ExecuteWorkflowAsync((PublicationWorkflow w) => w.RunAsync(grid),
            new(Guid.NewGuid().ToString(), PublicationWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromMinutes(2) });
        Assert.True(await Publish());
        var initial = (await Lookup(cell)).Forecast!;
        var source = new PublishedForecasts(reader);
        var captured = (await source.CaptureAsync(grid.Unit, ct))!;
        Assert.Equal(LeadTimeSupport.Supported, captured.CheckSupport("list-price", new(1, "year")).Outcome);
        Assert.Equal(LeadTimeSupport.Unsupported, captured.CheckSupport("list-price", new(30, "day")).Outcome);
        Assert.Equal(grid.Models.ListPrice, captured.CheckSupport("list-price", new(3, "month")).Version);
        await using (var expected = writer.CreateCommand(
            "SELECT publication_id, forecast_id, result FROM current_forecasts WHERE unit_id=$1 AND horizon=$2"))
        {
            expected.Parameters.AddWithValue(grid.Unit);
            expected.Parameters.AddWithValue(cell.Horizon);
            await using var row = await expected.ExecuteReaderAsync(ct);
            Assert.True(await row.ReadAsync(ct));
            Assert.Equal(row.GetGuid(0), initial.PublicationId);
            Assert.Equal(row.GetGuid(1), initial.ForecastId);
            using var value = JsonDocument.Parse(row.GetString(2));
            Assert.True(JsonElement.DeepEquals(value.RootElement, initial.Result));
        }
        foreach (var other in new[] { cell with { Brand = "other" }, cell with { Market = "other" },
            cell with { Competitor = "other" }, cell with { Horizon = 2 } })
            Assert.Equal(LookupOutcome.RequiresForecastSelection, (await Lookup(other)).Outcome);
        Assert.Equal(LookupOutcome.AccessDenied, (await query.ReadAsync(principal, "another-unit", cell, ct)).Outcome);
        grants.Clear();
        Assert.Equal(LookupOutcome.AccessDenied, (await Lookup(cell)).Outcome);
        grants.Add(new("groups", "local-forecast-readers", "query_user", grid.Unit));

        var store = new PublicationStore(writer);
        var staged = Guid.NewGuid();
        await store.Begin(staged, grid, new(2026, 10, 15), "test", "producer", ct);
        Assert.Equal(initial.ForecastId, (await Lookup(cell)).Forecast!.ForecastId);

        foreach (var horizon in new[] { 1, 3, 6, 12 })
        {
            var old = await source.ReadAsync(grid.Unit, initial.PublicationId, horizon, ct);
            var bundle = old.Result.Deserialize<ForecastResult>()!;
            await store.Stage(staged, bundle with { EffectivePrice = bundle.EffectivePrice + 1m }, ct);
        }
        var fault = new SwitchOnRead(source, () => store.Publish(staged, ct));
        var queue = $"retry-contract-{Guid.NewGuid():N}";
        using var retryWorker = new TemporalWorker(temporal, new TemporalWorkerOptions(queue)
            .AddWorkflow<ScheduledForecastWorkflow>().AddAllActivities(fault));
        var retried = await retryWorker.ExecuteAsync(() => temporal.ExecuteWorkflowAsync(
            (ScheduledForecastWorkflow w) => w.RunAsync(grid.Unit, cell),
            new(Guid.NewGuid().ToString(), queue) { ExecutionTimeout = TimeSpan.FromMinutes(2) }), ct);
        Assert.Equal(initial.ForecastId, retried.Forecast!.ForecastId);
        Assert.True(JsonElement.DeepEquals(initial.Result, retried.Forecast.Result));
        Assert.Equal(new[] { initial.PublicationId, initial.PublicationId }, fault.Attempts);
        var successor = (await Lookup(cell)).Forecast!;
        Assert.NotEqual(initial.PublicationId, successor.PublicationId);
        Assert.Equal(initial.PublicationId, captured.CheckSupport("list-price", new(3, "month")).PublicationId);
        Assert.Equal(successor.PublicationId, (await source.CaptureAsync(grid.Unit, ct))!.Id);
        Assert.NotEqual(initial.ForecastId, successor.ForecastId);
        Assert.Equal(initial.Result.GetProperty("EffectivePrice").GetDecimal() + 1m,
            successor.Result.GetProperty("EffectivePrice").GetDecimal());

        await VerifyCancellation(query, principal, grid.Unit, cell, writer, ct);

        // Simulate a damaged publication after promotion. Its header still exists even with zero cells.
        await using var damage = writer.CreateCommand("""
            DELETE FROM forecast_bundle WHERE publication_id=(SELECT id FROM forecast_publication WHERE resource_id=$1)
            """);
        damage.Parameters.AddWithValue(successor.PublicationId);
        Assert.Equal(4, await damage.ExecuteNonQueryAsync(ct));
        Assert.Equal(LookupOutcome.PredictFailed, (await Lookup(cell)).Outcome);

        var second = grid with { Market = "demo-market-2" };
        Task<bool> PublishGrid(params ForecastGrid[] grids) => temporal.ExecuteWorkflowAsync(
            (GridPublicationWorkflow w) => w.RunAsync(new PublicationInput(grids, null, grid)),
            new(Guid.NewGuid().ToString(), PublicationWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromMinutes(2) });
        Assert.True(await PublishGrid(grid, second));
        var east = (await Lookup(cell)).Forecast!;
        var west = (await Lookup(cell with { Market = second.Market })).Forecast!;
        Assert.Equal(east.PublicationId, west.PublicationId);
        Assert.NotEqual(east.ForecastId, west.ForecastId);
        Assert.Equal(east.Result.GetProperty("EffectivePrice").GetDecimal() + 2m,
            west.Result.GetProperty("EffectivePrice").GetDecimal());
        var namesake = second with { Competitor = "other-competitor" };
        Assert.True(await PublishGrid(grid, namesake));
        Assert.True(await PublishGrid(namesake));
        Assert.Equal(LookupOutcome.PublishedCell, (await Lookup(cell with { Competitor = namesake.Competitor, Market = namesake.Market })).Outcome);
        Assert.False(await Publish());
        Assert.Equal(LookupOutcome.RetiredBrand, (await Lookup(cell)).Outcome);
        var historical = await source.ReadCellAsync(grid.Unit, east.PublicationId, cell, ct);
        Assert.Equal(east.ForecastId, historical.ForecastId);
        var stop = await app.ResourceCommands.ExecuteCommandAsync("model-service", KnownResourceCommands.StopCommand, ct);
        Assert.True(stop.Success, stop.Message);
        await app.ResourceNotifications.WaitForResourceAsync("model-service", KnownResourceStates.TerminalStates, ct);
        var offline = (await source.CaptureAsync(grid.Unit, ct))!;
        Assert.Equal(LeadTimeSupport.Supported, offline.CheckSupport("list-price", new(3, "month")).Outcome);
        await using var corrupt = writer.CreateCommand("""
            UPDATE forecast_publication SET manifest=jsonb_set(manifest,'{grid,Support,list-price,MonthHorizons}','"unreadable"')
            WHERE resource_id=$1
            """);
        corrupt.Parameters.AddWithValue(offline.Id);
        Assert.Equal(1, await corrupt.ExecuteNonQueryAsync(ct));
        var damaged = (await source.CaptureAsync(grid.Unit, ct))!;
        Assert.Equal(LeadTimeSupport.Unknown, damaged.CheckSupport("list-price", new(3, "month")).Outcome);
        Assert.Equal(LeadTimeSupport.Supported, damaged.CheckSupport("promotion-depth", new(3, "month")).Outcome);
        Assert.Equal(LeadTimeSupport.Supported, offline.CheckSupport("list-price", new(3, "month")).Outcome);
        Assert.Equal(LookupOutcome.PublishedCell, (await Lookup(cell with { Competitor = namesake.Competitor, Market = namesake.Market })).Outcome);
    }

    private static async Task VerifyCancellation(ScheduledForecastQuery query, ClaimsPrincipal principal, string unit,
        ScheduledCell cell, NpgsqlDataSource writer, CancellationToken ct)
    {
        await using var connection = await writer.OpenConnectionAsync(ct);
        await using var transaction = await connection.BeginTransactionAsync(ct);
        await using var block = new NpgsqlCommand("LOCK TABLE publication_unit IN ACCESS EXCLUSIVE MODE", connection, transaction);
        await block.ExecuteNonQueryAsync(ct);
        using var deadline = CancellationTokenSource.CreateLinkedTokenSource(ct);
        deadline.CancelAfter(TimeSpan.FromSeconds(20));
        using var cancelled = CancellationTokenSource.CreateLinkedTokenSource(deadline.Token);
        async Task<bool> Waiting()
        {
            await using var state = writer.CreateCommand("""
                SELECT EXISTS (SELECT FROM pg_stat_activity WHERE usename='scheduled_query' AND $1=ANY(pg_blocking_pids(pid)))
                """);
            state.Parameters.AddWithValue(connection.ProcessID);
            return (bool)(await state.ExecuteScalarAsync(deadline.Token))!;
        }
        var pending = query.ReadAsync(principal, unit, cell, cancelled.Token);
        while (!await Waiting()) await Task.Delay(50, deadline.Token);
        cancelled.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => pending);
        while (await Waiting()) await Task.Delay(50, deadline.Token);
        // Hold the lock beyond both retry intervals; a further attempt would still be blocked.
        await Task.Delay(TimeSpan.FromSeconds(1), deadline.Token);
        Assert.False(await Waiting());
    }

    private sealed class SwitchOnRead(PublishedForecasts source, Func<Task<bool>> publish)
    {
        public List<Guid> Attempts { get; } = [];

        [Activity]
        public Task<CapturedPublication?> CaptureAsync(string unit) =>
            source.CaptureAsync(unit, ActivityExecutionContext.Current.CancellationToken);

        [Activity]
        public async Task<PublishedCell> ReadAsync(string unit, Guid publication, int horizon)
        {
            Attempts.Add(publication);
            if (ActivityExecutionContext.Current.Info.Attempt == 1)
            {
                Assert.True(await publish());
                throw new IOException("Transient cell read failure after publication switch.");
            }
            return await source.ReadAsync(unit, publication, horizon, ActivityExecutionContext.Current.CancellationToken);
        }
    }

    private static async Task<ClaimsPrincipal> LocalPerson(Uri identity, string password, string secret, CancellationToken ct)
    {
        using var http = new HttpClient { BaseAddress = new(identity, "/realms/pricehorizon/protocol/openid-connect/") };
        using var login = new FormUrlEncodedContent(new Dictionary<string, string>
        {
            ["grant_type"] = "password",
            ["client_id"] = "local-query-contract",
            ["client_secret"] = secret,
            ["username"] = "local-query-person",
            ["password"] = password,
            ["scope"] = "openid"
        });
        using var token = await http.PostAsync("token", login, ct);
        token.EnsureSuccessStatusCode();
        using var tokens = JsonDocument.Parse(await token.Content.ReadAsStringAsync(ct));
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer",
            tokens.RootElement.GetProperty("access_token").GetString());
        using var response = await http.GetAsync("userinfo", ct);
        response.EnsureSuccessStatusCode();
        using var info = JsonDocument.Parse(await response.Content.ReadAsStringAsync(ct));
        var person = new ClaimsIdentity("local-oidc");
        person.AddClaim(new("sub", info.RootElement.GetProperty("sub").GetString()!));
        foreach (var group in info.RootElement.GetProperty("groups").EnumerateArray())
            person.AddClaim(new("groups", group.GetString()!));
        return new(person);
    }
}
