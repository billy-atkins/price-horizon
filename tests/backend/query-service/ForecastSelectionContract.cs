using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using PriceHorizon.Query;
using Temporalio.Client;
using Xunit;

public sealed class ForecastSelectionContract
{
    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Test Scenarios
    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Test Scenarios
    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Audit Log
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Test Scenarios
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    [Fact]
    public async Task IntakeSelectsOnTheCapturedPublicationAndAuditsExhaustedLiveWork()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(6));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:bootstrap-db-password={password}", $"--Parameters:query-test-client-secret={password}",
             $"--Parameters:query-person-password={password}", $"--Parameters:workload-secret={Guid.NewGuid():N}",
             "--DcpPublisher:RandomizePorts=false", "--LocalPorts:Identity=27880", "--LocalPorts:Model=27881"], ct);
        MockInterpreter.Install(builder);
        var query = builder.Resources.OfType<ContainerResource>().Single(r => r.Name == "query-service");
        builder.CreateResourceBuilder(query).WithEnvironment("QUERY_PERSON_CLIENT", "local-query-contract")
            .WithEnvironment("ForecastSettings__demo-unit__Version", "current-v2")
            .WithEnvironment("ForecastSettings__demo-unit__PositionLabels__Hold", "Maintain price")
            .WithEnvironment("ForecastSettings__demo-unit__DeadZone", "0.001")
            .WithEnvironment("ForecastSettings__demo-unit__WarningThreshold", "0.6");
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("query-service", ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        var pg = app.GetEndpoint("publication-db", "tcp");
        await using var db = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
            { Host = pg.Host, Port = pg.Port, Database = "pricehorizon", Username = "postgres", Password = password }.ConnectionString);
        await using (var seed = db.CreateCommand("UPDATE query_intake.glossary SET entities=$1"))
        {
            seed.Parameters.AddWithValue(new[] { "demo-competitor", "demo-brand", "demo-market-1", "district", "ungrounded" });
            await seed.ExecuteNonQueryAsync(ct);
        }
        var temporal = await TemporalClient.ConnectAsync(new(app.GetEndpoint("temporal", "grpc").Authority));
        using var http = new HttpClient { BaseAddress = app.GetEndpoint("query-service", "http") };
        using var form = new FormUrlEncodedContent(new Dictionary<string, string> { ["grant_type"] = "password",
            ["client_id"] = "local-query-contract", ["client_secret"] = password, ["username"] = "local-intake-person", ["password"] = password });
        using var login = await http.PostAsync(new Uri(app.GetEndpoint("identity", "http"), "/realms/pricehorizon/protocol/openid-connect/token"), form, ct);
        login.EnsureSuccessStatusCode();
        var token = await login.Content.ReadFromJsonAsync<JsonElement>(ct);
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token.GetProperty("access_token").GetString());
        async Task<JsonElement> Ask(string market, string lead, string code, string? decision = null)
        {
            using var response = await http.PostAsJsonAsync("/questions", new { unit = "demo-unit",
                question = $"Forecast demo-brand in {market} for {lead}", questionDecision = decision }, ct);
            var result = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            Assert.True(result.TryGetProperty("code", out var actual) && actual.GetString() == code, result.ToString());
            return result;
        }
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        foreach (var model in new[] { "list-price", "promotion-depth" })
            grid.Support[model] = grid.Support[model] with { LeadTimes = [new(30,"day"), new(31,"day"), new(2,"month")] };
        await Ask(grid.Market, "1 month", "awaiting-publication");
        var input = new PublicationInput([grid], null, grid, new() { ["district"] = grid.Market });
        Assert.True(await temporal.ExecuteWorkflowAsync((GridPublicationWorkflow w) => w.RunAsync(input),
            new(Guid.NewGuid().ToString(), PublicationWorkflow.Queue)));
        // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
        // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetype seeds
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetypes
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Price gap and relative price index, defined
        // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
        async Task CheckPosition(JsonElement response, string source, bool strategic)
        {
            Assert.False(response.GetProperty("selection").TryGetProperty("candidates", out _));
            var run = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var result = await run.GetResultAsync<SelectionResult>();
            Assert.Equal(source, result.Source);
            if (result.Simulation is null)
            {
                var history = await run.FetchHistoryAsync();
                var failure = history.Events.LastOrDefault(e => e.ActivityTaskFailedEventAttributes is not null);
                Assert.Fail($"{result.SimulationFailure} {failure?.ActivityTaskFailedEventAttributes.Failure.Message} " +
                    $"Window {result.Basis?.WindowStart}; candidate prices {string.Join(", ", result.Candidates!.Select(c => c.EffectivePrice.Value))}");
            }
            Assert.NotNull(result.Groups);
            Assert.Equal(result.Candidates!.Select(c => c.CandidateId), result.Simulation!.Outcomes.Select(o => o.CandidateId));
            foreach (var outcome in result.Simulation.Outcomes)
            {
                Assert.Equal(3, outcome.Calls.Length);
                Assert.All(outcome.Calls, c => Assert.Equal(outcome.CandidatePrice, c.Inputs["candidatePrice"].GetDecimal()));
                Assert.Equal(outcome.CandidatePrice * outcome.Metrics["volume"].Value, outcome.Metrics["revenue"].Value);
                Assert.Equal(result.Basis, outcome.Basis);
            }
            var forecast = result.Forecast!.Value;
            var expected = strategic ? new[] { "Hold", "Match", "Close the Gap", "Diverge" }
                : new[] { "Hold", "Match", "Close the Gap" };
            Assert.Equal(expected, result.Candidates!.Select(c => c.CandidateId));
            Assert.Equal("Maintain price", result.Candidates![0].DisplayLabel);
            Assert.Equal("Match", result.Candidates[1].DisplayLabel);
            Assert.Equal(10m, result.Candidates![0].EffectivePrice.Value);
            Assert.All(result.Candidates, c =>
            {
                var target = forecast.GetProperty("EffectivePrice").GetDecimal();
                Assert.Equal(Math.Abs(c.EffectivePrice.Value!.Value - target), c.PriceGap.Value);
                Assert.Equal(c.EffectivePrice.Value * 100 / target, c.RelativePriceIndex.Value);
                Assert.Equal(forecast.GetProperty("Confidence").GetDecimal(), c.Confidence);
                Assert.True(JsonElement.DeepEquals(forecast.GetProperty("Rationale"), c.Rationale));
                Assert.Equal(c.Rationale.GetProperty("lowConfidenceWarning").GetBoolean(), c.LowConfidenceWarning);
            });
        }
        var ancestor = await Ask("district", "1 month", "delivery-unavailable");
        await CheckPosition(ancestor, "published-cell", true);
        Assert.Equal(grid.Market, ancestor.GetProperty("selection").GetProperty("basis").GetProperty("market").GetString());
        await Ask("ungrounded", "1 month", "no-grounded-market");
        await Ask(grid.Market, "18 month", "unresolved-observation-window");
        var rejected = await Ask(grid.Market, "9 month", "unsupported-lead-time");
        Assert.Contains("9 month", rejected.GetProperty("detail").GetString());
        var requested = new ForecastRequest(grid.Unit, grid.Competitor, grid.Brand, grid.Market, new(30,"day"), grid.Evidence.Snapshot,
            "local-query-1", new("current-v2", 0.001m, 0.6m));
        Task<SelectionResult> Select(ForecastRequest q) => temporal.ExecuteWorkflowAsync((ForecastSelectionWorkflow w) =>
            w.RunAsync(q), new(Guid.NewGuid().ToString(), ScheduledForecastWorkflow.Queue));
        var live = await Select(requested);
        var ungrouped = await Select(requested with
        {
            Lead = new(1, "month"),
            Decision = "Strategic",
            Settings = requested.Settings! with { Materiality = new() { ["share"] = 3m } }
        });
        Assert.NotNull(ungrouped.GroupingFailure);
        Assert.Null(ungrouped.Groups);
        Assert.NotNull(ungrouped.Forecast);
        Assert.Equal(ungrouped.Candidates!.Select(c => c.CandidateId),
            ungrouped.Simulation!.Outcomes.Select(o => o.CandidateId));
        Assert.True(live.Source == "private-live", live.Reason);
        Assert.Equal(grid.Evidence.Snapshot.AddDays(30), live.Basis!.Target);
        Assert.Equal(0.001m, live.Forecast!.Value.GetProperty("DeadZone").GetDecimal());
        await CheckPosition(await Ask(grid.Market, "30 day", "delivery-unavailable", "Tactical"), "private-live", false);
        async Task SetPositionMatch(string json)
        {
            await using var update = db.CreateCommand("""
                UPDATE forecast_publication SET manifest=jsonb_set(manifest,'{grids,0,PositionMatch}',$1::jsonb)
                WHERE resource_id=$2
                """);
            update.Parameters.AddWithValue(json);
            update.Parameters.AddWithValue(live.Basis.PublicationId);
            Assert.Equal(1, await update.ExecuteNonQueryAsync(ct));
        }
        await SetPositionMatch("false");
        foreach (var (lead, source) in new[] { ("1 month", "published-cell"), ("30 day", "private-live") })
        {
            var response = await Ask(grid.Market, lead, "delivery-unavailable");
            var run = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var degraded = await run.GetResultAsync<SelectionResult>();
            Assert.Equal(source, degraded.Source);
            Assert.NotNull(degraded.Forecast);
            Assert.Null(degraded.Candidates);
            Assert.Contains("Position and Simulate", degraded.PositionFailure);
            Assert.Equal(degraded.PositionFailure, response.GetProperty("selection").GetProperty("positionFailure").GetString());
            var events = (await run.FetchHistoryAsync()).Events;
            var attempt = events.Single(e => e.ActivityTaskFailedEventAttributes is not null).ActivityTaskFailedEventAttributes;
            Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, attempt.RetryState);
        }
        await SetPositionMatch(JsonSerializer.Serialize(grid.PositionMatch));
        await using (var seed = db.CreateCommand("INSERT INTO query_intake.committed_live_forecast VALUES (gen_random_uuid(),$1::jsonb,$2::jsonb)"))
        {
            seed.Parameters.AddWithValue(JsonSerializer.Serialize(live.Key));
            seed.Parameters.AddWithValue(live.Forecast.Value.GetRawText());
            await seed.ExecuteNonQueryAsync(ct);
        }
        await CheckPosition(await Ask(grid.Market, "30 day", "delivery-unavailable"), "stored-live", true);
        Assert.Equal("private-live", (await Select(requested with { ApplicationVersion = "different" })).Source);
        // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Audit Log
        // @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § A failed run's output
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
        // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
        // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
        async Task CheckFailedRequest(string lead, string reason, string activity)
        {
            await using var baseline = db.CreateCommand("""
                SELECT COALESCE(max(id), 0), (SELECT count(*) FROM forecast_bundle) FROM query_intake.question_audit
                """);
            await using var before = await baseline.ExecuteReaderAsync(ct);
            Assert.True(await before.ReadAsync(ct));
            var priorAudit = before.GetInt64(0);
            var priorBundles = before.GetInt64(1);
            await before.CloseAsync();
            var failed = await Ask(grid.Market, lead, "predict-failed");
            var detail = failed.GetProperty("detail").GetString();
            Assert.Contains(reason, detail);
            Assert.Contains("try again", detail);

            await using var audit = db.CreateCommand("""
                SELECT action_type, outcome, delivered_answer_id, (SELECT count(*) FROM forecast_bundle),
                    (SELECT count(*) FROM query_intake.committed_live_forecast)
                FROM query_intake.question_audit WHERE id > $1
                """);
            audit.Parameters.AddWithValue(priorAudit);
            await using var rows = await audit.ExecuteReaderAsync(ct);
            Assert.True(await rows.ReadAsync(ct));
            Assert.Equal("question_asked", rows.GetString(0));
            Assert.Equal("predict_failed", rows.GetString(1));
            Assert.True(rows.IsDBNull(2));
            Assert.Equal(priorBundles, rows.GetInt64(3));
            Assert.Equal(1L, rows.GetInt64(4));
            Assert.False(await rows.ReadAsync(ct));

            var workflowId = failed.GetProperty("requestId").GetString()!;
            var handle = temporal.GetWorkflowHandle(workflowId);
            var result = await handle.GetResultAsync<SelectionResult>();
            Assert.Equal(detail, result.Reason);
            Assert.Equal("predict-failed", result.Source);
            Assert.Null(result.ForecastId);
            Assert.Null(result.Forecast);
            Assert.Null(result.Candidates);
            Assert.Null(result.Key);
            var history = (await handle.FetchHistoryAsync()).Events;
            var scheduled = history.Where(e => e.ActivityTaskScheduledEventAttributes is not null).ToArray();
            var expected = activity == "Compute"
                ? new[] { "CaptureForecastSelection", "FindCommitted", "Compute" }
                : new[] { "CaptureForecastSelection", "ReadCell" };
            Assert.Equal(expected, scheduled.Select(e => e.ActivityTaskScheduledEventAttributes.ActivityType.Name));
            var last = scheduled[^1];
            var failure = Assert.Single(history, e => e.ActivityTaskFailedEventAttributes is not null).ActivityTaskFailedEventAttributes;
            Assert.Equal(last.EventId, failure.ScheduledEventId);
            Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, failure.RetryState);
            Assert.Equal(3, history.Single(e => e.EventId == failure.StartedEventId).ActivityTaskStartedEventAttributes.Attempt);
            if (activity == "ReadCell")
                Assert.Equal(live.Basis.PublicationId, JsonSerializer.Deserialize<Guid>(
                    last.ActivityTaskScheduledEventAttributes.Input.Payloads_[1].Data.ToStringUtf8()));
        }
        await CheckFailedRequest("2 month", "missing-inference-fixture", "Compute");
        // Inject corrupt retained metadata after publication, without changing the model responses.
        var tax = new DriverSignal("tax-1", "filing-1", "regulatory filing", grid.Evidence.Snapshot,
            grid.Evidence.Snapshot.AddDays(1), grid.Competitor, [grid.Brand], false, grid.Market,
            "tax change", "decrease", 4m, 6m, 1m, null, "Competitor", grid.Unit, "extract-v1", "USD/unit", "filing-1:tax");
        await using (var damage = db.CreateCommand("""
            UPDATE forecast_publication SET manifest=jsonb_set(jsonb_set(manifest,
                '{grids,0,ConfidenceMapping}', 'null'), '{grids,0,Evidence,Signals}', $1::jsonb) WHERE resource_id=$2
            """))
        {
            damage.Parameters.AddWithValue(JsonSerializer.Serialize(new[] { tax }));
            damage.Parameters.AddWithValue(live.Basis.PublicationId);
            await damage.ExecuteNonQueryAsync(ct);
        }
        await CheckFailedRequest("31 day", "Missing pinned signal confidence mapping", "Compute");
        var stopped = await app.ResourceCommands.ExecuteCommandAsync("model-service", KnownResourceCommands.StopCommand, ct);
        Assert.True(stopped.Success, stopped.Message);
        await app.ResourceNotifications.WaitForResourceAsync("model-service", KnownResourceStates.TerminalStates, ct);
        var stoppedResponse = await Ask(grid.Market, "1 month", "delivery-unavailable");
        var partial = await temporal.GetWorkflowHandle(stoppedResponse.GetProperty("requestId").GetString()!)
            .GetResultAsync<SelectionResult>();
        Assert.Equal("published-cell", partial.Source);
        Assert.NotNull(partial.Forecast);
        Assert.NotNull(partial.Candidates);
        Assert.NotNull(partial.SimulationFailure);
        Assert.Null(partial.Simulation);
        Assert.Null(partial.Groups);
        Assert.Equal("stored-live", (await Select(requested)).Source);
        foreach (var portfolio in PositionQuestions.Portfolios)
        {
            // Seed the captured database rows for this question, including the persisted forecast.
            await using var scenario = db.CreateCommand("""
                WITH publication AS (
                    UPDATE forecast_publication SET manifest=jsonb_set(jsonb_set(manifest,
                        '{grids,0,OwnBrandOrigin,EffectivePrice}', $1::jsonb),
                        '{grids,0,PositionMatch,Status}', $2::jsonb)
                    WHERE resource_id=$3 RETURNING id
                )
                UPDATE forecast_bundle SET result=jsonb_set(jsonb_set(result,
                    '{StartingPrice}', to_jsonb($4::numeric)), '{EffectivePrice}', to_jsonb($5::numeric))
                WHERE publication_id=(SELECT id FROM publication) AND horizon=1
                """);
            scenario.Parameters.AddWithValue(JsonSerializer.Serialize(portfolio.Own));
            scenario.Parameters.AddWithValue(JsonSerializer.Serialize(portfolio.Status));
            scenario.Parameters.AddWithValue(live.Basis.PublicationId);
            scenario.Parameters.AddWithValue(portfolio.Start);
            scenario.Parameters.AddWithValue(portfolio.Target);
            Assert.Equal(1, await scenario.ExecuteNonQueryAsync(ct));
            var response = await Ask(grid.Market, "1 month", "delivery-unavailable", portfolio.Decision);
            var handle = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var selected = await handle.GetResultAsync<SelectionResult>();
            Assert.Equal("published-cell", selected.Source);
            PositionQuestions.CheckPortfolio(portfolio, selected, grid.Market);
        }
        await using var removeCell = db.CreateCommand("DELETE FROM forecast_bundle WHERE horizon=1");
        await removeCell.ExecuteNonQueryAsync(ct);
        await CheckFailedRequest("1 month", "scheduled", "ReadCell");

        await using var lastAudit = db.CreateCommand("SELECT max(id) FROM query_intake.question_audit");
        var previousId = (long)(await lastAudit.ExecuteScalarAsync(ct))!;
        var stopTemporal = await app.ResourceCommands.ExecuteCommandAsync("temporal", KnownResourceCommands.StopCommand, ct);
        Assert.True(stopTemporal.Success, stopTemporal.Message);
        await app.ResourceNotifications.WaitForResourceAsync("temporal", KnownResourceStates.TerminalStates, ct);
        var unavailable = await Ask(grid.Market, "1 month", "predict-failed");
        Assert.Contains("workflow is unavailable", unavailable.GetProperty("detail").GetString());
        await using var outageAudit = db.CreateCommand("""
            SELECT outcome, delivered_answer_id FROM query_intake.question_audit WHERE id > $1
            """);
        outageAudit.Parameters.AddWithValue(previousId);
        await using var outageRows = await outageAudit.ExecuteReaderAsync(ct);
        Assert.True(await outageRows.ReadAsync(ct));
        Assert.Equal("predict_failed", outageRows.GetString(0));
        Assert.True(outageRows.IsDBNull(1));
        Assert.False(await outageRows.ReadAsync(ct));
    }
}
