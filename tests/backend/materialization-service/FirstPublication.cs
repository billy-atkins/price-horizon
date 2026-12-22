using System.Text.Json;
using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Temporalio.Client;
using Temporalio.Exceptions;
using Temporalio.Worker;
using Temporalio.Worker.Interceptors;
using Xunit;

public sealed class FirstPublication
{
    // Compress elapsed time only on this test worker's private queue.
    private sealed class ShortRetryIntervals : IWorkerInterceptor
    {
        public WorkflowInboundInterceptor InterceptWorkflow(WorkflowInboundInterceptor next) => new Inbound(next);

        private sealed class Inbound(WorkflowInboundInterceptor next) : WorkflowInboundInterceptor(next)
        {
            public override void Init(WorkflowOutboundInterceptor outbound) => base.Init(new Outbound(outbound));
        }

        private sealed class Outbound(WorkflowOutboundInterceptor next) : WorkflowOutboundInterceptor(next)
        {
            public override Task<TResult> ScheduleActivityAsync<TResult>(ScheduleActivityInput input)
            {
                var options = (Temporalio.Workflows.ActivityOptions)input.Options.Clone();
                var policy = options.RetryPolicy!;
                options.RetryPolicy = policy with
                {
                    InitialInterval = policy.InitialInterval / 600,
                    MaximumInterval = policy.MaximumInterval / 600
                };
                return base.ScheduleActivityAsync<TResult>(input with { Options = options });
            }
        }
    }

    // @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/identity-and-access.md § Writer identity
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Publication decision
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Fact]
    public async Task FourHorizonPublicationIsAtomicAndStaleRunsCannotReplaceIt()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var workerSecret = Guid.NewGuid().ToString("N");
        var bootstrapPassword = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={Guid.NewGuid():N}", $"--Parameters:publication-db-password={password}",
             $"--Parameters:materialization-secret={workerSecret}", $"--Parameters:bootstrap-db-password={bootstrapPassword}",
             "--LocalPorts:Identity=19480", "--LocalPorts:Model=19481"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);

        var db = app.GetEndpoint("publication-db", "tcp");
        await using var source = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host,
            Port = db.Port,
            Database = "pricehorizon",
            Username = "materialization",
            Password = password
        }.ConnectionString);
        var grpc = app.GetEndpoint("temporal", "grpc");
        var client = await TemporalClient.ConnectAsync(new(grpc.Authority));
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        var store = new PublicationStore(source);

        using var http = new HttpClient();
        var modelClient = new ModelClient(http,
            new Uri(app.GetEndpoint("identity", "http"), "/realms/pricehorizon/protocol/openid-connect/token"),
            new Uri(app.GetEndpoint("model-service", "http"), "/inferences"), workerSecret,
            app.GetEndpoint("identity", "http"), app.GetEndpoint("model-service", "http"));
        var retryQueue = $"publication-contract-{Guid.NewGuid():N}";

        async Task<ApplicationFailureException> ExhaustRetries(ForecastGrid input)
        {
            using var worker = new TemporalWorker(client, new TemporalWorkerOptions(retryQueue)
            { Interceptors = [new ShortRetryIntervals()] }.AddWorkflow<PublicationWorkflow>()
                .AddAllActivities(new PublicationActivities(store, modelClient)));
            return await worker.ExecuteAsync(async () =>
            {
                var handle = await client.StartWorkflowAsync((PublicationWorkflow wf) => wf.RunAsync(input),
                    new(Guid.NewGuid().ToString(), retryQueue) { ExecutionTimeout = TimeSpan.FromSeconds(90) });
                var failure = await Assert.ThrowsAsync<WorkflowFailedException>(() => handle.GetResultAsync());
                var activity = Assert.IsType<ActivityFailureException>(failure.InnerException);
                var events = (await handle.FetchHistoryAsync()).Events;
                var failures = events.Select(e => e.ActivityTaskFailedEventAttributes).OfType<Temporalio.Api.History.V1.ActivityTaskFailedEventAttributes>().ToArray();
                Assert.NotEmpty(failures);
                Assert.All(failures, failed =>
                {
                    Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, failed.RetryState);
                    Assert.Equal("Compute", events.Single(e => e.EventId == failed.ScheduledEventId).ActivityTaskScheduledEventAttributes.ActivityType.Name);
                    Assert.Equal(4, events.Single(e => e.EventId == failed.StartedEventId).ActivityTaskStartedEventAttributes.Attempt);
                });
                return Assert.IsType<ApplicationFailureException>(activity.InnerException);
            }, ct);
        }

        async Task Publish()
        {
            var handle = await client.StartWorkflowAsync((PublicationWorkflow wf) => wf.RunAsync(grid),
                new(Guid.NewGuid().ToString(), PublicationWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromSeconds(90) });
            Assert.True(await handle.GetResultAsync());
            var events = (await handle.FetchHistoryAsync()).Events;
            var computeIds = events.Where(e => e.ActivityTaskScheduledEventAttributes?.ActivityType.Name == "Compute")
                .Select(e => e.EventId).ToHashSet();
            var starts = events.Where(e => computeIds.Contains(e.ActivityTaskStartedEventAttributes?.ScheduledEventId ?? -1))
                .Select(e => e.EventTime.ToDateTime()).Order().ToArray();
            var firstFinish = events.Where(e => computeIds.Contains(e.ActivityTaskCompletedEventAttributes?.ScheduledEventId ?? -1))
                .Min(e => e.EventTime.ToDateTime());
            Assert.True(starts[1] < firstFinish);
            var scheduled = events.Select(e => e.ActivityTaskScheduledEventAttributes)
                .OfType<Temporalio.Api.History.V1.ActivityTaskScheduledEventAttributes>().ToArray();
            Assert.Equal(new[] { "Begin", "Compute", "Compute", "Compute", "Compute", "Publish" }, scheduled.Select(a => a.ActivityType.Name));
            foreach (var activity in scheduled)
            {
                Assert.Equal(4, activity.RetryPolicy.MaximumAttempts);
                Assert.Equal(TimeSpan.FromMinutes(1), activity.RetryPolicy.InitialInterval.ToTimeSpan());
                Assert.Equal(2, activity.RetryPolicy.BackoffCoefficient);
                Assert.Equal(TimeSpan.FromMinutes(4), activity.RetryPolicy.MaximumInterval.ToTimeSpan());
            }
        }
        async Task<List<(Guid Id, ForecastResult Forecast)>> Read()
        {
            var rows = new List<(Guid, ForecastResult)>();
            await using var query = source.CreateCommand(
                "SELECT publication_id,result::text FROM current_forecasts WHERE unit_id=$1 ORDER BY horizon");
            query.Parameters.AddWithValue(grid.Unit);
            await using var reader = await query.ExecuteReaderAsync(ct);
            while (await reader.ReadAsync(ct))
                rows.Add((reader.GetGuid(0), JsonSerializer.Deserialize<ForecastResult>(reader.GetString(1))!));
            return rows;
        }

        var unsupported = grid with { Evidence = grid.Evidence with { SupportedUntil = new(2027, 5, 1) } };
        Assert.Equal(nameof(InvalidDataException), (await ExhaustRetries(unsupported)).ErrorType);
        Assert.Empty(await Read());
        await using (var staged = source.CreateCommand("SELECT count(*) FROM forecast_bundle"))
            Assert.Equal(3L, (long)(await staged.ExecuteScalarAsync(ct))!);

        await Publish();
        var published = await Read();
        var current = Assert.Single(published.Select(x => x.Id).Distinct());
        var writer = await modelClient.Authenticate(ct);
        var template = new DriverSignal("list", "document-1", "regulatory filing", grid.Evidence.Snapshot,
            grid.Evidence.Snapshot, grid.Competitor, [grid.Brand], false, grid.Market, "announced price change",
            "increase", 1m, 1m, 1m, null, "Competitor", grid.Unit, "extract-v1", "USD/unit", "document-1");
        var trigger = JsonSerializer.SerializeToElement(new { eventType = "competitor plan", direction = "increase", historicalPrice = 10 });
        DriverSignal[] signals = [template, template with { Reference = "promo", EventType = "promotional calendar change", Minimum = 2m, Maximum = 4m, Direction = "decrease" },
            template with { Reference = "plan", EventType = "product launch", Minimum = null, Maximum = null, Trigger = trigger },
            template with { Reference = "up", EventType = "tax change" },
            template with { Reference = "down", EventType = "tax change", Direction = "decrease" },
            template with { Reference = "unresolved", EventType = "tax change", ConversionEvidence = null },
            template with { Reference = "wrong-scale", EventType = "tax change", ConversionFactor = 5m }];
        var mixed = grid with { Evidence = grid.Evidence with { Signals = signals.Select(s => JsonSerializer.SerializeToElement(s)).ToArray() } };
        var attributed = await new ForecastComputer(modelClient).ComputeAsync(mixed, 1, grid.Evidence.Snapshot, ct);
        var trace = JsonSerializer.SerializeToElement(attributed.Rationale);
        Assert.Equal(0m, trace.GetProperty("contributions").GetProperty("tax").GetDecimal());
        Assert.Equal(0.1m, trace.GetProperty("contributions").GetProperty("competitor plans").GetDecimal());
        Assert.Equal(2, trace.GetProperty("driverEvidence").GetProperty("tax").GetProperty("effects").GetArrayLength());
        Assert.Equal(new[] { "unresolved", "wrong-scale" }, trace.GetProperty("inputIssues").EnumerateArray().Select(issue => issue.GetProperty("Reference").GetString()));
        var missingFixture = await Assert.ThrowsAsync<ModelInferenceException>(() =>
            modelClient.InvokeAsync("list-price", "unregistered-version", new { market = grid.Market }, ct));
        Assert.Equal(System.Net.HttpStatusCode.UnprocessableEntity, missingFixture.StatusCode);
        Assert.Equal("missing-inference-fixture", missingFixture.Code);
        Assert.False(string.IsNullOrWhiteSpace(missingFixture.RequestId));
        var missingInput = grid with { Evidence = grid.Evidence with { StartingPrice = 12345m } };
        var inferenceFailure = await ExhaustRetries(missingInput);
        Assert.Equal("missing-inference-fixture", inferenceFailure.ErrorType);
        Assert.Equal(Enumerable.Repeat(current, 4), (await Read()).Select(row => row.Id));
        await using (var metadata = source.CreateCommand("""
            SELECT created_by_issuer, created_by_subject, manifest->'grid'->'Models'->>'CompetitorPriceResponse'
            FROM forecast_publication WHERE resource_id=$1
            """))
        {
            metadata.Parameters.AddWithValue(current);
            await using var receipt = await metadata.ExecuteReaderAsync(ct);
            Assert.True(await receipt.ReadAsync(ct));
            Assert.Equal(writer.Authority, receipt.GetString(0));
            Assert.Equal(writer.Subject, receipt.GetString(1));
            Assert.Equal(grid.Models.CompetitorPriceResponse, receipt.GetString(2));
        }
        Assert.Equal(new[] { 1, 3, 6, 12 }, published.Select(x => x.Forecast.Horizon));
        for (var i = 0; i < published.Count; i++)
        {
            var forecast = published[i].Forecast;
            var target = grid.Evidence.Origin.AddMonths(forecast.Horizon);
            Assert.Equal(target, forecast.Target);
            Assert.Equal(new DateOnly(target.Year, target.Month, 1), forecast.WindowStart);
            Assert.Equal(forecast.WindowStart.AddMonths(1), forecast.WindowEnd);
            Assert.Equal(9.05m + 0.25m * i, forecast.EffectivePrice);
            Assert.Equal(forecast.EffectivePrice - 9, forecast.Move);
            Assert.Equal(forecast.Move - 0.8m, forecast.Lower);
            Assert.Equal(forecast.Move + 0.8m, forecast.Upper);
            var rationale = (JsonElement)forecast.Rationale;
            var scoringDate = rationale.GetProperty("scoringDate").Deserialize<DateOnly>();
            Assert.Equal(scoringDate.DayNumber - grid.Evidence.Snapshot.DayNumber <= grid.FreshnessDays
                ? grid.FreshScore : grid.StaleScore, forecast.Confidence);
            Assert.Equal(forecast.Confidence < grid.WarningThreshold, rationale.GetProperty("lowConfidenceWarning").GetBoolean());
            Assert.Equal(-0.2m, rationale.GetProperty("correction").GetDecimal());
            Assert.Equal("v2", rationale.GetProperty("calls")[2].GetProperty("version").GetString());
        }
        Assert.Equal(nameof(InvalidDataException), (await ExhaustRetries(unsupported)).ErrorType);
        Assert.Equal(Enumerable.Repeat(current, 4), (await Read()).Select(row => row.Id));

        // Deliberately hold a partially staged contender while another real workflow wins.
        var contender = Guid.NewGuid();
        await store.Begin(contender, grid, DateOnly.FromDateTime(DateTime.UtcNow), "test-authority", "test-writer", ct);
        foreach (var row in published.Take(3)) await store.Stage(contender, row.Forecast, ct);
        Assert.False(await store.Publish(contender, ct));
        Assert.Equal(published.Select(x => x.Id), (await Read()).Select(x => x.Id));
        await Publish();
        var winner = Assert.Single((await Read()).Select(x => x.Id).Distinct());
        Assert.NotEqual(current, winner);
        await store.Stage(contender, published[3].Forecast, ct);
        Assert.False(await store.Publish(contender, ct));
        Assert.Equal(Enumerable.Repeat(winner, 4), (await Read()).Select(x => x.Id));
        await VerifyUpgrade(source, password, bootstrapPassword, grid, published[0].Forecast, ct);
        await VerifyRefreshAdmission(source, client, grid, ct);
        await VerifyTimerRecovery(client, new PublicationActivities(store, modelClient), grid, ct);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    private static async Task VerifyUpgrade(NpgsqlDataSource writer, string password, string bootstrapPassword,
        ForecastGrid grid, ForecastResult forecast, CancellationToken ct)
    {
        const string database = "legacy_publication";
        await using var bootstrap = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder(writer.ConnectionString)
            { Username = "postgres", Password = bootstrapPassword }.ConnectionString);
        await using (var create = bootstrap.CreateCommand("CREATE DATABASE legacy_publication OWNER materialization"))
            await create.ExecuteNonQueryAsync(ct);
        var connection = new NpgsqlConnectionStringBuilder(writer.ConnectionString) { Database = database, Password = password }.ConnectionString;
        var upgrade = DbUp.DeployChanges.To.PostgresqlDatabase(connection)
            .WithScriptsEmbeddedInAssembly(typeof(PublicationStore).Assembly, name =>
                name.Contains("001_forecast_publications") || name.Contains("002_current_forecast_publications"))
            .WithTransaction().Build().PerformUpgrade();
        Assert.True(upgrade.Successful, upgrade.Error?.Message);
        await using var source = NpgsqlDataSource.Create(connection);
        var publicationId = Guid.NewGuid();
        var forecastId = Guid.NewGuid();
        // Seed the previously deployed schema before invoking the normal migration runner.
        await using (var unit = source.CreateCommand("""
            INSERT INTO publication_unit(unit_code,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
            VALUES ($1,'issuer','writer','issuer','writer')
            """))
        {
            unit.Parameters.AddWithValue(grid.Unit);
            await unit.ExecuteNonQueryAsync(ct);
        }
        await using (var publication = source.CreateCommand("""
            INSERT INTO forecast_publication(resource_id,unit_id,manifest,published,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
            SELECT $1,id,$2::jsonb,true,'issuer','writer','issuer','writer' FROM publication_unit
            """))
        {
            publication.Parameters.AddWithValue(publicationId);
            publication.Parameters.AddWithValue(JsonSerializer.Serialize(new { grid, horizons = PublicationInput.Horizons }));
            await publication.ExecuteNonQueryAsync(ct);
        }
        await using (var bundle = source.CreateCommand("""
            INSERT INTO forecast_bundle(resource_id,publication_id,horizon,computed_via,result,created_by_issuer,created_by_subject)
            SELECT $1,id,$2,'batch',$3::jsonb,'issuer','writer' FROM forecast_publication
            """))
        {
            bundle.Parameters.AddWithValue(forecastId);
            bundle.Parameters.AddWithValue(forecast.Horizon);
            bundle.Parameters.AddWithValue(JsonSerializer.Serialize(forecast));
            await bundle.ExecuteNonQueryAsync(ct);
        }
        await using (var seed = source.CreateCommand("""
            UPDATE publication_unit u SET current_publication=p.id FROM forecast_publication p WHERE p.unit_id=u.id;
            WITH staged AS (
                INSERT INTO forecast_publication(unit_id,resource_id,predecessor,manifest,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                SELECT unit_id,gen_random_uuid(),id,manifest,'issuer','writer','issuer','writer' FROM forecast_publication WHERE published
                RETURNING id,predecessor
            )
            INSERT INTO forecast_bundle(publication_id,horizon,computed_via,result,created_by_issuer,created_by_subject)
            SELECT staged.id,b.horizon,b.computed_via,b.result,b.created_by_issuer,b.created_by_subject
            FROM staged JOIN forecast_bundle b ON b.publication_id=staged.predecessor;
            """)) await seed.ExecuteNonQueryAsync(ct);
        PublicationStore.Migrate(connection);
        await using (var lineage = source.CreateCommand("""
            SELECT count(*) FROM forecast_bundle b JOIN forecast_publication p ON b.publication_id=p.id
            JOIN publication_unit u ON u.id=p.unit_id AND u.current_publication=p.predecessor
            WHERE NOT p.published AND b.competitor=$1 AND b.brand=$2 AND b.market=$3
            """))
        {
            lineage.Parameters.AddWithValue(grid.Competitor);
            lineage.Parameters.AddWithValue(grid.Brand);
            lineage.Parameters.AddWithValue(grid.Market);
            Assert.Equal(1L, (long)(await lineage.ExecuteScalarAsync(ct))!);
        }
        await using var verify = source.CreateCommand("""
            SELECT publication_id,forecast_id,competitor,brand,market,result::text,
                   has_table_privilege('forecast_reader','published_forecasts','select')
            FROM published_forecasts
            """);
        await using var row = await verify.ExecuteReaderAsync(ct);
        Assert.True(await row.ReadAsync(ct));
        Assert.Equal(publicationId, row.GetGuid(0));
        Assert.Equal(forecastId, row.GetGuid(1));
        Assert.Equal(grid.Competitor, row.GetString(2));
        Assert.Equal(grid.Brand, row.GetString(3));
        Assert.Equal(grid.Market, row.GetString(4));
        Assert.True(JsonElement.DeepEquals(JsonSerializer.SerializeToElement(forecast), JsonDocument.Parse(row.GetString(5)).RootElement));
        Assert.True(row.GetBoolean(6));
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    private static async Task VerifyTimerRecovery(TemporalClient client, PublicationActivities activities, ForecastGrid grid, CancellationToken ct)
    {
        var unit = grid with { Unit = "restarted-unit" };
        var queue = $"timer-recovery-{Guid.NewGuid():N}";
        var due = DateTime.UtcNow.AddSeconds(4);
        var handle = await client.StartWorkflowAsync((UnitRefreshWorkflow w) =>
            w.RunAsync(new(new PublicationInput(new[] { unit }, null, null), due, false, null, null)),
            new(UnitRefreshClient.Id(unit.Unit), queue));
        TemporalWorker Worker() => new(client, new TemporalWorkerOptions(queue)
            .AddWorkflow<UnitRefreshWorkflow>().AddWorkflow<GridPublicationWorkflow>().AddAllActivities(activities));
        using (var first = Worker())
            await first.ExecuteAsync(async () =>
            {
                while (!(await handle.FetchHistoryAsync()).Events.Any(e => e.TimerStartedEventAttributes is not null))
                    await Task.Delay(50, ct);
            }, ct);
        while (!(await handle.FetchHistoryAsync()).Events.Any(e => e.TimerFiredEventAttributes is not null))
            await Task.Delay(50, ct);
        using var restarted = Worker();
        await restarted.ExecuteAsync(async () =>
        {
            RefreshReceipt? receipt;
            do
            {
                receipt = (await handle.QueryAsync(w => w.Status()))?.LastScheduledRun;
                if (receipt is null) await Task.Delay(50, ct);
            } while (receipt is null);
            Assert.True(receipt.Succeeded);
            Assert.Equal(due, receipt.CoveredFrom);
            Assert.Equal(due, receipt.CoveredThrough);
            Assert.Single((await handle.FetchHistoryAsync()).Events, e => e.ChildWorkflowExecutionStartedEventAttributes is not null);
        }, ct);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    private static async Task VerifyRefreshAdmission(NpgsqlDataSource source, TemporalClient client, ForecastGrid grid, CancellationToken ct)
    {
        var unit = grid with { Unit = "queued-unit" };
        var independent = grid with { Unit = "independent-unit" };
        var overdue = DateTime.UtcNow.Date.AddDays(-2);
        async Task<long> Published(string name)
        {
            await using var count = source.CreateCommand("""
                SELECT count(*) FROM forecast_publication p JOIN publication_unit u ON u.id=p.unit_id
                WHERE u.unit_code=$1 AND p.published
                """);
            count.Parameters.AddWithValue(name);
            return (long)(await count.ExecuteScalarAsync(ct))!;
        }
        // Hold just this unit's pointer lock. Its Begin can commit, but its promotion must wait.
        var store = new PublicationStore(source);
        await store.Begin(Guid.NewGuid(), unit, DateOnly.FromDateTime(overdue), "test", "producer", ct);
        await using var db = await source.OpenConnectionAsync(ct);
        await using var tx = await db.BeginTransactionAsync(ct);
        await using var guard = new NpgsqlCommand("SELECT id FROM publication_unit WHERE unit_code=$1 FOR NO KEY UPDATE", db, tx);
        guard.Parameters.AddWithValue(unit.Unit);
        await guard.ExecuteScalarAsync(ct);
        await UnitRefreshClient.SourceRefreshedAsync(client, new([unit]), overdue);
        var handle = client.GetWorkflowHandle<UnitRefreshWorkflow>(UnitRefreshClient.Id(unit.Unit));
        while (!(await handle.FetchHistoryAsync()).Events.Any(e => e.ChildWorkflowExecutionStartedEventAttributes is not null))
            await Task.Delay(50, ct);
        await UnitRefreshClient.RequestAuthorizedAsync(client, unit.Unit);
        var conflicting = unit with { Market = "demo-market-2", DeadZone = unit.DeadZone + 0.01m };
        Assert.Throws<InvalidDataException>(() => new PublicationInput([unit, conflicting]).Validate());
        var updated = unit with { MembershipRevision = "membership-2" };
        await UnitRefreshClient.SourceRefreshedAsync(client, new([updated, updated with { Market = "demo-market-2" }]), overdue);
        await UnitRefreshClient.RequestAuthorizedAsync(client, unit.Unit);
        await UnitRefreshClient.SourceRefreshedAsync(client, new([independent]), DateTime.UtcNow.Date.AddDays(1));
        while (await Published(independent.Unit) != 1) await Task.Delay(100, ct);
        Assert.Equal(0L, await Published(unit.Unit));
        await tx.CommitAsync(ct);
        while (await Published(unit.Unit) < 2) await Task.Delay(100, ct);
        UnitRefreshState? state;
        do
        {
            state = await handle.QueryAsync(w => w.Status());
            if (state?.LastRun?.RunId != state?.LastScheduledRun?.RunId) break;
            await Task.Delay(50, ct);
        } while (true);
        Assert.Equal(overdue, state!.LastScheduledRun!.CoveredFrom);
        Assert.Equal(DateTime.UtcNow.Date, state.LastScheduledRun.CoveredThrough);
        Assert.True(state.LastScheduledRun.Succeeded);
        Assert.Equal(2, (await handle.FetchHistoryAsync()).Events.Count(e => e.ChildWorkflowExecutionStartedEventAttributes is not null));
        await using var current = source.CreateCommand("SELECT count(*), min(manifest->'grid'->>'MembershipRevision') FROM current_forecasts WHERE unit_id=$1");
        current.Parameters.AddWithValue(unit.Unit);
        await using var rows = await current.ExecuteReaderAsync(ct);
        Assert.True(await rows.ReadAsync(ct));
        Assert.Equal(8L, rows.GetInt64(0));
        Assert.Equal("membership-2", rows.GetString(1));
    }
}
