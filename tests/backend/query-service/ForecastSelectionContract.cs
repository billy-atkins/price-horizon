using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Microsoft.Extensions.Configuration;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using PriceHorizon.Query;
using Temporalio.Client;
using Xunit;

public sealed class ForecastSelectionContract
{
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    [Fact]
    public void CorpusEmbeddingsStayAtTheInstallationService()
    {
        Assert.Equal(new Uri("https://question-interpreter/"), CorpusEndpoint.Resolve(false, "http://outside.example"));
        Assert.Throws<InvalidOperationException>(() => CorpusEndpoint.Resolve(true, "https://outside.example"));
        Assert.Throws<InvalidOperationException>(() => CorpusEndpoint.Resolve(true, "http://question-interpreter@outside.example"));
        Assert.Equal("http", CorpusEndpoint.Resolve(true, "http://question-interpreter.dev.internal:11434").Scheme);
    }

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    [Fact]
    public void ReloadDuringPublicationReadRequiresANewCapture()
    {
        var config = new ConfigurationBuilder().AddInMemoryCollection().Build();
        config["QUERY_APPLICATION_VERSION"] = "build-1";
        config["ForecastSettings:east:Version"] = "east-1";
        config["ForecastSettings:east:DeadZone"] = "0.01";
        config["ForecastSettings:east:WarningThreshold"] = "0.5";
        var pending = new QuestionConfiguration(config, "east");
        var publication = Guid.NewGuid();
        config["QUERY_APPLICATION_VERSION"] = "build-2";
        config["ForecastSettings:east:Version"] = "east-2";
        config.Reload();
        Assert.Throws<InvalidOperationException>(() => pending.Complete(publication, default, [], default, []));
        var captured = new QuestionConfiguration(config, "east").Complete(publication, default, [], default, []);
        config["ForecastSettings:east:Version"] = "east-3";
        config.Reload();
        Assert.Equal(publication, captured.Id);
        Assert.Equal("build-2", captured.ApplicationVersion);
        Assert.Equal("east-2", captured.Settings!.Version);
    }

    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Test Scenarios
    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Test Scenarios
    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Audit Log
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Test Scenarios
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live input readiness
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
        async Task<JsonElement> Measure(string measure, string? clarification = null)
        {
            using var response = await http.PostAsJsonAsync("/questions", new { unit = grid.Unit,
                question = $"Forecast demo-brand in {grid.Market} for 1 month measuring {measure}",
                entityClarification = clarification }, ct);
            return await response.Content.ReadFromJsonAsync<JsonElement>(ct);
        }
        await using (var ambiguous = db.CreateCommand("""
            UPDATE query_intake.glossary SET measures = measures || '{"rate":["effective-price-per-unit","growth"]}'
            """))
            await ambiguous.ExecuteNonQueryAsync(ct);
        foreach (var label in new[] { "velocity", "rate" })
        {
            var clarification = await Measure(label);
            Assert.Equal("entities", clarification.GetProperty("field").GetString());
            Assert.Equal("question", clarification.GetProperty("lifetime").GetString());
            Assert.Contains("measure", clarification.GetProperty("prompt").GetString());
            Assert.False(clarification.TryGetProperty("selection", out _));
        }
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
            Assert.Equal("current-v2", result.Question!.Settings!.Version);
            Assert.Equal("local-query-1", result.Question.ApplicationVersion);
            if (source != "private-live")
                Assert.DoesNotContain((await run.FetchHistoryAsync()).Events, e =>
                    e.ActivityTaskScheduledEventAttributes?.ActivityType.Name is "ReadSignals" or "ReadTerms" or "ReadObservations" or "Compute");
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
        var clarified = await Measure("rate", "effective price");
        Assert.Equal("delivery-unavailable", clarified.GetProperty("code").GetString());
        await CheckPosition(clarified, "published-cell", true);
        foreach (var comparison in new[] { "price gap", "relative price index" })
            Assert.Equal("delivery-unavailable", (await Measure(comparison)).GetProperty("code").GetString());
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
        async Task SetVintage(string vintage)
        {
            await using var cmd = db.CreateCommand("UPDATE query_intake.forecast_input SET vintage=$1 WHERE kind='observations'");
            cmd.Parameters.AddWithValue(vintage);
            Assert.Equal(1, await cmd.ExecuteNonQueryAsync(ct));
        }
        await SetVintage("another-vintage");
        var empty = await Ask(grid.Market, "30 day", "predict-failed");
        var emptyRun = temporal.GetWorkflowHandle(empty.GetProperty("requestId").GetString()!);
        Assert.Contains("Missing comparable observations", (await emptyRun.GetResultAsync<SelectionResult>()).Reason);
        var eventsOnEmpty = (await emptyRun.FetchHistoryAsync()).Events;
        Assert.DoesNotContain(eventsOnEmpty, e => e.ActivityTaskFailedEventAttributes is not null ||
            e.ActivityTaskScheduledEventAttributes?.ActivityType.Name == "Compute");
        Assert.Contains(eventsOnEmpty, e => e.ActivityTaskScheduledEventAttributes?.ActivityType.Name == "ReadObservations");
        await SetVintage(grid.Evidence.Vintage);
        await using (var stale = db.CreateCommand("""
            UPDATE forecast_publication SET manifest=jsonb_set(manifest,'{grids,0,Evidence}',
                (manifest#>'{grids,0,Evidence}') || '{"StartingPrice":99,"ListPrices":[],
                  "AdjustmentTerms":[{"Component":"rebate","Start":"2026-11-01","End":"2026-12-01","Amount":5,"Source":"stale"}],
                  "Signals":[{"Reference":"stale"}]}'::jsonb)
            """))
            Assert.Equal(1, await stale.ExecuteNonQueryAsync(ct));
        var live = await Select(requested);
        async Task ChangeSettings(QuestionSettings? settings)
        {
            await using var cmd = db.CreateCommand(settings is null
                ? "DELETE FROM query_intake.unit_settings"
                : """
                  INSERT INTO query_intake.unit_settings (business_unit_id,settings,created_by_issuer,created_by_subject)
                  SELECT id,$1::jsonb,'fixture','admin' FROM control_plane.business_unit WHERE code='demo-unit'
                  """);
            if (settings is not null) cmd.Parameters.AddWithValue(JsonSerializer.Serialize(settings));
            Assert.Equal(1, await cmd.ExecuteNonQueryAsync(ct));
        }
        await ChangeSettings(requested.Settings! with { Version = "changed", Materiality = new() { ["share"] = 3m } });
        var ungrouped = await Select(requested with { Lead = new(1, "month"), Decision = "Strategic" });
        Assert.Equal("changed", ungrouped.Question!.Settings!.Version);
        await ChangeSettings(null);
        Assert.NotNull(ungrouped.GroupingFailure);
        Assert.Null(ungrouped.Groups);
        Assert.NotNull(ungrouped.Forecast);
        Assert.Equal(ungrouped.Candidates!.Select(c => c.CandidateId),
            ungrouped.Simulation!.Outcomes.Select(o => o.CandidateId));
        Assert.True(live.Source == "private-live", live.Reason);
        Assert.Equal(grid.Evidence.Snapshot.AddDays(30), live.Basis!.Target);
        Assert.Equal(9m, live.Forecast!.Value.GetProperty("StartingPrice").GetDecimal());
        Assert.Equal("demo-rebate-terms-2026-10", live.Forecast.Value.GetProperty("Rationale").GetProperty("RebateSource").GetString());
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
            Assert.Equal("demo-own-brand-october", degraded.Price!.Observation!.Source);
            Assert.Equal("current-v2", degraded.Question!.Settings!.Version);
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
        var reused = await Select(requested with { ApplicationVersion = "different", ScoringDate = new(2001, 1, 1),
            Settings = requested.Settings! with { Version = "stale" } });
        Assert.Equal("stored-live", reused.Source);
        Assert.Equal("local-query-1", reused.Question!.ApplicationVersion);
        Assert.Equal("current-v2", reused.Question.Settings!.Version);
        Assert.Equal(10m, reused.Price!.Observation!.EffectivePrice);
        Assert.True(reused.Question.ScoringDate >= grid.Evidence.Snapshot);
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
            if (detail?.Contains(reason, StringComparison.Ordinal) != true)
            {
                var run = temporal.GetWorkflowHandle(failed.GetProperty("requestId").GetString()!);
                var failureEvent = (await run.FetchHistoryAsync()).Events.LastOrDefault(e =>
                    e.ActivityTaskFailedEventAttributes is not null)?.ActivityTaskFailedEventAttributes;
                Assert.Fail($"Expected {reason}. Got {detail} Activity error: {failureEvent?.Failure.Message}");
            }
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
            string[] expected = activity switch
            {
                "ReadCell" => ["CaptureForecastSelection", "ReadCell"],
                "ReadTerms" => ["CaptureForecastSelection", "FindCommitted", "ReadObservations", "ReadTerms", "ReadSignals"],
                _ => ["CaptureForecastSelection", "FindCommitted", "ReadObservations", "ReadTerms", "ReadSignals", "Compute"]
            };
            Assert.Equal(expected, scheduled.Select(e => e.ActivityTaskScheduledEventAttributes.ActivityType.Name));
            var last = scheduled.Single(e => e.ActivityTaskScheduledEventAttributes.ActivityType.Name == activity);
            if (activity == "ReadTerms")
                Assert.Single(scheduled.Skip(2).Select(e =>
                    e.ActivityTaskScheduledEventAttributes.Input.Payloads_[0].Data.ToStringUtf8()).Distinct());
            var failure = Assert.Single(history, e => e.ActivityTaskFailedEventAttributes is not null).ActivityTaskFailedEventAttributes;
            Assert.Equal(last.EventId, failure.ScheduledEventId);
            Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, failure.RetryState);
            Assert.Equal(3, history.Single(e => e.EventId == failure.StartedEventId).ActivityTaskStartedEventAttributes.Attempt);
            if (activity == "ReadCell")
                Assert.Equal(live.Basis.PublicationId, JsonSerializer.Deserialize<Guid>(
                    last.ActivityTaskScheduledEventAttributes.Input.Payloads_[1].Data.ToStringUtf8()));
        }
        await CheckFailedRequest("2 month", "missing-inference-fixture", "Compute");
        await using (var invalid = db.CreateCommand("""
            INSERT INTO query_intake.forecast_input
                (business_unit_id,competitor,brand,market,metric,vintage,kind,reference,payload,created_by_issuer,created_by_subject)
            SELECT business_unit_id,competitor,brand,market,metric,vintage,'term','november',
                   '{"Start":"invalid","End":"2026-12-01"}',created_by_issuer,created_by_subject
            FROM query_intake.forecast_input WHERE kind='observations'
            """))
            Assert.Equal(1, await invalid.ExecuteNonQueryAsync(ct));
        await CheckFailedRequest("31 day", "could not be read", "ReadTerms");
        await using (var valid = db.CreateCommand("""
            UPDATE query_intake.forecast_input SET payload=
                '{"Start":"2026-11-01","End":"2026-12-01","Component":"rebate","Amount":0.1,"Source":"november-rebate"}'
            WHERE kind='term'
            """))
            Assert.Equal(1, await valid.ExecuteNonQueryAsync(ct));
        await ChangeSettings(requested.Settings! with { Version = "newer" });
        var adjusted = await Select(requested);
        Assert.Equal("private-live", adjusted.Source);
        await ChangeSettings(null);
        Assert.True(adjusted.Forecast.HasValue, adjusted.Reason);
        Assert.Equal("november-rebate", adjusted.Forecast.Value.GetProperty("Rationale").GetProperty("RebateSource").GetString());
        Assert.Equal(live.Forecast.Value.GetProperty("EffectivePrice").GetDecimal() - .1m,
            adjusted.Forecast.Value.GetProperty("EffectivePrice").GetDecimal());
        // Inject corrupt retained metadata after publication, without changing the model responses.
        var tax = new DriverSignal("tax-1", "filing-1", "regulatory filing", grid.Evidence.Snapshot,
            grid.Evidence.Snapshot.AddDays(1), grid.Competitor, [grid.Brand], false, grid.Market,
            "tax change", "decrease", 4m, 6m, 1m, null, "Competitor", grid.Unit, "extract-v1", "USD/unit", "filing-1:tax");
        await using (var damage = db.CreateCommand("""
            WITH damaged AS (
                UPDATE forecast_publication SET manifest=jsonb_set(manifest,'{grids,0,ConfidenceMapping}', 'null')
                WHERE resource_id=$2 RETURNING id
            )
            INSERT INTO query_intake.forecast_input
                (business_unit_id,competitor,brand,market,metric,vintage,kind,reference,payload,embedding,embedding_model,
                 created_by_issuer,created_by_subject)
            SELECT business_unit_id,competitor,brand,market,metric,vintage,'signal','tax-1',$1::jsonb,'[0,1]','fixture-model',
                   created_by_issuer,created_by_subject FROM query_intake.forecast_input WHERE kind='observations'
            """))
        {
            damage.Parameters.AddWithValue(JsonSerializer.Serialize(tax));
            damage.Parameters.AddWithValue(live.Basis.PublicationId);
            await damage.ExecuteNonQueryAsync(ct);
        }
        // @app-spec specs/application/technical/secrets-management.md § Secrets management
        async Task CheckSignalRole(string role, string? allowedUnit)
        {
            await using var connection = await db.OpenConnectionAsync(ct);
            await using var transaction = await connection.BeginTransactionAsync(ct);
            await using var changeRole = connection.CreateCommand();
            changeRole.CommandText = "SET LOCAL ROLE " + new NpgsqlCommandBuilder().QuoteIdentifier(role);
            await changeRole.ExecuteNonQueryAsync(ct);
            await using var all = connection.CreateCommand();
            all.CommandText = "SELECT code FROM query_intake.live_inputs WHERE kind='signal'";
            await using var rows = await all.ExecuteReaderAsync(ct);
            if (allowedUnit is not null)
            {
                Assert.True(await rows.ReadAsync(ct));
                Assert.Equal(allowedUnit, rows.GetString(0));
            }
            Assert.False(await rows.ReadAsync(ct));
        }
        await using (var other = db.CreateCommand("""
            INSERT INTO query_intake.forecast_input
                (business_unit_id,competitor,brand,market,metric,vintage,kind,reference,payload,embedding,embedding_model,
                 created_by_issuer,created_by_subject)
            SELECT (SELECT id FROM control_plane.business_unit WHERE code='other-unit'), competitor,brand,market,metric,
                   vintage,kind,reference,payload,embedding,'other-model',created_by_issuer,created_by_subject
            FROM query_intake.forecast_input WHERE kind='signal'
            """))
            Assert.Equal(1, await other.ExecuteNonQueryAsync(ct));
        await CheckSignalRole("vector_demo-unit", "demo-unit");
        await CheckSignalRole("vector_other-unit", "other-unit");
        await CheckSignalRole("scheduled_query", null);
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
        async Task RecordPrice(decimal? price)
        {
            await using var add = db.CreateCommand("""
                INSERT INTO query_intake.brand_position
                    (business_unit_id,brand,market,product,observed_on,currency,metric,price,source,margin_targets,created_by_issuer,created_by_subject)
                SELECT business_unit_id,brand,market,product,observed_on+1,currency,metric,$1,gen_random_uuid()::text,
                       margin_targets,created_by_issuer,created_by_subject FROM query_intake.brand_position ORDER BY id DESC LIMIT 1
                """);
            add.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Numeric, (object?)price ?? DBNull.Value);
            Assert.Equal(1, await add.ExecuteNonQueryAsync(ct));
        }
        await using (var fixedTarget = db.CreateCommand("""
            UPDATE query_intake.committed_live_forecast SET result=jsonb_set(result,'{EffectivePrice}','10')
            """))
            Assert.Equal(1, await fixedTarget.ExecuteNonQueryAsync(ct));
        async Task<SelectionResult> Repeat(decimal price)
        {
            await RecordPrice(price);
            var response = await Ask(grid.Market, "30 day", "delivery-unavailable");
            var run = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var result = await run.GetResultAsync<SelectionResult>();
            Assert.Equal("stored-live", result.Source);
            Assert.DoesNotContain((await run.FetchHistoryAsync()).Events, e =>
                e.ActivityTaskScheduledEventAttributes?.ActivityType.Name is "ReadSignals" or "ReadTerms" or "ReadObservations" or "Compute");
            Assert.Equal(price, result.Price!.Observation!.EffectivePrice);
            Assert.Equal(0.25m, Assert.Single(result.Price.MarginTargets));
            Assert.Equal("USD", result.Price.Observation.Currency);
            Assert.Equal(grid.Evidence.PriceBasis, result.Price.Observation.PriceBasis);
            Assert.True(result.Price.Observation.Origin > result.Basis!.Origin);
            var hold = result.Candidates![0];
            Assert.Equal(price, hold.EffectivePrice.Value);
            Assert.Equal(10 - price, hold.PriceGap.Value);
            Assert.Equal(10 * price, hold.RelativePriceIndex.Value);
            return result;
        }
        var earlier = await Repeat(9);
        var later = await Repeat(10);
        Assert.Equal(earlier.ForecastId, later.ForecastId);
        Assert.True(JsonElement.DeepEquals(earlier.Forecast!.Value, later.Forecast!.Value));
        Assert.NotEqual(earlier.Price!.Observation!.Source, later.Price!.Observation!.Source);
        Assert.Equal(9m, earlier.Price.Observation.EffectivePrice);
        Assert.NotEqual(earlier.Candidates![1].EffectivePrice, later.Candidates![1].EffectivePrice);
        foreach (var portfolio in PositionQuestions.Portfolios)
        {
            await RecordPrice(portfolio.Own);
            await using var scenario = db.CreateCommand("""
                WITH publication AS (
                    UPDATE forecast_publication SET manifest=jsonb_set(manifest,
                        '{grids,0,PositionMatch,Status}', $1::jsonb)
                    WHERE resource_id=$2 RETURNING id
                )
                UPDATE forecast_bundle SET result=jsonb_set(jsonb_set(result,
                    '{StartingPrice}', to_jsonb($3::numeric)), '{EffectivePrice}', to_jsonb($4::numeric))
                WHERE publication_id=(SELECT id FROM publication) AND horizon=1
                """);
            scenario.Parameters.AddWithValue(JsonSerializer.Serialize(portfolio.Status));
            scenario.Parameters.AddWithValue(live.Basis.PublicationId);
            scenario.Parameters.AddWithValue(portfolio.Start);
            scenario.Parameters.AddWithValue(portfolio.Target);
            Assert.Equal(1, await scenario.ExecuteNonQueryAsync(ct));
            var response = await Ask(grid.Market, "1 month", "delivery-unavailable", portfolio.Decision);
            var handle = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var selected = await handle.GetResultAsync<SelectionResult>();
            Assert.Equal("published-cell", selected.Source);
            if (portfolio.Own is null) Assert.Contains("missing", selected.Price!.UnavailableReason);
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
