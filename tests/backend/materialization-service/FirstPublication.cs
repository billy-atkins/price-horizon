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

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Fact]
    public async Task FourHorizonPublicationIsAtomicAndStaleRunsCannotReplaceIt()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var workerSecret = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={Guid.NewGuid():N}", $"--Parameters:publication-db-password={password}",
             $"--Parameters:materialization-secret={workerSecret}",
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
                var failed = Assert.Single(events.Select(e => e.ActivityTaskFailedEventAttributes).OfType<Temporalio.Api.History.V1.ActivityTaskFailedEventAttributes>());
                Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, failed.RetryState);
                Assert.Equal("Compute", events.Single(e => e.EventId == failed.ScheduledEventId).ActivityTaskScheduledEventAttributes.ActivityType.Name);
                Assert.Equal(4, events.Single(e => e.EventId == failed.StartedEventId).ActivityTaskStartedEventAttributes.Attempt);
                return Assert.IsType<ApplicationFailureException>(activity.InnerException);
            }, ct);
        }

        async Task Publish()
        {
            var handle = await client.StartWorkflowAsync((PublicationWorkflow wf) => wf.RunAsync(grid),
                new(Guid.NewGuid().ToString(), PublicationWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromSeconds(90) });
            Assert.True(await handle.GetResultAsync());
            var scheduled = (await handle.FetchHistoryAsync()).Events.Select(e => e.ActivityTaskScheduledEventAttributes)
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
    }
}
