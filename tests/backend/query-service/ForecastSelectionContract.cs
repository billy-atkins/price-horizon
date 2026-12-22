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
    private sealed class CountingInference : IModelInference
    {
        public int Calls { get; private set; }
        public bool Refuse { get; set; }
        public Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct)
        {
            Calls++;
            if (Refuse) throw new HttpRequestException("Forbidden", null, System.Net.HttpStatusCode.Forbidden);
            return Task.FromResult(JsonSerializer.SerializeToElement(new { volume = 10 }));
        }
    }

    // @app-spec specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § Test Scenarios
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    [Fact]
    public async Task AllocationsRequireBothSourcesAndRatesNeverUsePopulationWeights()
    {
        var path = Path.Combine(AppContext.BaseDirectory, "first-publication.json");
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(path, TestContext.Current.CancellationToken))!;
        var result = await SimulationExample.Run(path, units: 1000m);
        var basis = result.Basis!;
        result = result with { Price = new(grid.OwnBrandOrigin, null, []), Currency = "USD",
            Question = new(grid.Unit, grid.Competitor, grid.Brand, "county", new(1, "month"),
                grid.Evidence.Snapshot, "demo", null, "Strategic") };
        var row = new LocalMeasureInput(grid.Competitor, grid.Brand, grid.Simulation!.Category, grid.Market,
            "county", "county residents", basis.WindowStart, basis.WindowEnd, "Hold", "volume",
            grid.PositionMatch! with { Market = "county" }, new("population", basis.Origin, "v1", .1m, "census"));
        LocalMeasure Resolve(LocalMeasureInput input) => ForecastSelectionWorkflow.ResolveLocal(result,
            JsonSerializer.SerializeToElement(grid), JsonSerializer.SerializeToElement(new { localMeasures = new[] { input } }))
            .Single(r => r.CandidateId == "Hold" && r.Metric == input.Metric);
        var quantity = Resolve(row);
        Assert.Equal(100m, quantity.Estimate);
        Assert.Equal("units", quantity.Unit);
        Assert.Equal("volume/v1", quantity.ParentSource);
        Assert.Equal("census", quantity.Evidence!.Value.GetProperty("Allocation").GetProperty("Source").GetString());
        Assert.Null(Resolve(row with { Allocation = row.Allocation! with { AsOf = basis.Origin.AddDays(1) } }).Estimate);
        var rate = row with { Metric = "share" };
        Assert.Null(Resolve(rate).Estimate);
        Assert.Equal(.2m, Resolve(rate).ParentValue);
        var metrics = result.Simulation!.Outcomes[0].Metrics;
        foreach (var key in new[] { "share", "volume" })
            metrics[key] = metrics[key] with { Value = null, Reason = "No projection." };
        Assert.Contains("Parent volume unavailable", Resolve(row).Reason);
        var absent = Resolve(rate);
        Assert.Null(absent.ParentValue);
        Assert.Contains("Parent share unavailable", absent.Reason);
        Assert.Contains("local components", absent.Reason);
        Assert.Equal(.25m, Resolve(rate with { Allocation = null, Numerator = new(1, "units", "brand"),
            Denominator = new(4, "units", "category") }).Estimate);
    }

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

    // @app-spec specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § Test Scenarios
    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Test Scenarios
    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Test Scenarios
    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Audit Log
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Test Scenarios
    // @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
    // @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live input readiness
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    [Fact]
    public async Task IntakeSelectsOnTheCapturedPublicationAndAuditsExhaustedLiveWork()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(6));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:bootstrap-db-password={password}", $"--Parameters:query-test-client-secret={password}",
             $"--Parameters:query-person-password={password}", $"--Parameters:workload-secret={Guid.NewGuid():N}",
             $"--Parameters:control-admin-password={password}", $"--Parameters:control-client-secret={password}",
             "--DcpPublisher:RandomizePorts=false", "--LocalPorts:Identity=27880", "--LocalPorts:Model=27881"], ct);
        MockInterpreter.Install(builder);
        builder.CreateResourceBuilder(builder.Resources.OfType<ContainerResource>().Single(r => r.Name == "question-interpreter"))
            .WithEnvironment("NARRATION_LIMIT", "4"); // First four published answers precede the outage.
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
            Assert.Equal(code == "answer", response.IsSuccessStatusCode);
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
        var window = ForecastWindow.Resolve(grid.Evidence, new(1, "month"))!;
        var local = new LocalMeasureInput(grid.Competitor, grid.Brand, grid.Simulation!.Category, grid.Market,
            "district", "district households", window.Start, window.End, "Hold", "volume",
            grid.PositionMatch! with { Market = "district" }, new("population", grid.Evidence.Snapshot, "v1", .1m, "census"));
        grid.Simulation.Registry["volume"] = grid.Simulation.Registry["volume"] with
            { Lower = 140m, Validated = grid.Evidence.Snapshot.AddDays(1) };
        var input = new PublicationInput([grid], null, grid, new() { ["district"] = grid.Market },
            [new(grid.Competitor, grid.Brand, "district", window.Start, window.End, grid.Evidence.Currency,
                grid.Evidence.PriceBasis, 80m, 10m, "district sales", "district volume")],
            [local, local with { WindowStart = window.Start.AddDays(1) },
             local with { Metric = "share", Allocation = null, Numerator = new(2, "units", "brand sales"),
                 Denominator = new(10, "units", "category sales") },
             local with { Metric = "margin", Allocation = null, Numerator = new(2, "USD", "profit"),
                 Denominator = new(0, "units", "sales") },
             local with { CandidateId = "Match", Match = local.Match with { Status = "flagged" } }]);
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
        async Task CheckPosition(JsonElement response, string source, bool strategic, bool fallback = false)
        {
            Assert.Equal("answer", response.GetProperty("code").GetString());
            Assert.NotEmpty(response.GetProperty("candidates").EnumerateArray());
            Assert.Equal(fallback, response.GetProperty("fallback").GetBoolean());
            var provenance = response.GetProperty("provenance");
            Assert.Equal("served-interpreter-v2", provenance.GetProperty("interpreterModel").GetString());
            Assert.Equal(fallback ? null : "served-narrator-v3", provenance.GetProperty("narrativeModel").GetString());
            if (!fallback) Assert.Contains("The baseline was", response.GetProperty("renderedNarrative").GetString());
            Assert.Contains("Forecast:", response.GetProperty("renderedNarrative").GetString());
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
        Assert.Equal("answer", clarified.GetProperty("code").GetString());
        await CheckPosition(clarified, "published-cell", true);
        foreach (var comparison in new[] { "price gap", "relative price index" })
            Assert.Equal("answer", (await Measure(comparison)).GetProperty("code").GetString());
        var ancestor = await Ask("district", "1 month", "answer");
        await CheckPosition(ancestor, "published-cell", true);
        JsonElement MeasureFor(string id, string metric) => ancestor.GetProperty("localMeasures").EnumerateArray()
            .Single(m => m.GetProperty("candidateId").GetString() == id && m.GetProperty("metric").GetString() == metric);
        var volume = MeasureFor("Hold", "volume");
        Assert.Equal(volume.GetProperty("parentValue").GetDecimal() * .1m, volume.GetProperty("estimate").GetDecimal());
        Assert.Equal("census", volume.GetProperty("evidence").GetProperty("Allocation").GetProperty("Source").GetString());
        Assert.Equal("volume/v1", volume.GetProperty("parentSource").GetString());
        Assert.Equal(.2m, MeasureFor("Hold", "share").GetProperty("estimate").GetDecimal());
        Assert.Equal(JsonValueKind.Null, MeasureFor("Hold", "margin").GetProperty("estimate").ValueKind);
        Assert.Contains("positive denominator", MeasureFor("Hold", "margin").GetProperty("reason").GetString());
        Assert.Contains("match", MeasureFor("Match", "volume").GetProperty("reason").GetString());
        Assert.Equal(JsonValueKind.Null, MeasureFor("Match", "volume").GetProperty("estimate").ValueKind);
        Assert.Contains("allocation weight", MeasureFor("Close the Gap", "volume").GetProperty("reason").GetString());
        var assessment = ancestor.GetProperty("simulation").GetProperty("confidence");
        Assert.Equal(JsonValueKind.Null, assessment.GetProperty("score").ValueKind);
        Assert.Equal(["inverted interval", "validation postdates scoring date"], assessment.GetProperty("inputIssues")
            .EnumerateArray().Where(i => i.GetProperty("name").GetString() == "volume").Select(i => i.GetProperty("reason").GetString()));
        Assert.Equal(8m, ancestor.GetProperty("localRate").GetDecimal());
        Assert.Equal("district sales", ancestor.GetProperty("localComponents").GetProperty("RevenueSource").GetString());
        Assert.Equal(grid.Market, ancestor.GetProperty("basis").GetProperty("market").GetString());
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
        // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
        async Task VerifyReceipt(JsonElement answer)
        {
            var path = "/delivered-answers/" + answer.GetProperty("resourceId").GetString();
            var questionId = answer.GetProperty("questionId").GetGuid();
            async Task<HttpResponseMessage> Confirm(Guid id, string unit = "demo-unit") =>
                await http.PostAsJsonAsync(path + "/receipt", new { questionId = id, unit }, ct);
            Assert.Equal(System.Net.HttpStatusCode.NotFound, (await Confirm(Guid.NewGuid())).StatusCode);
            Assert.Equal(System.Net.HttpStatusCode.NotFound, (await Confirm(questionId, "other-unit")).StatusCode);
            await using var count = db.CreateCommand("SELECT count(*) FROM query_intake.delivery_receipt");
            Assert.Equal(0L, await count.ExecuteScalarAsync(ct));
            await using (var reject = db.CreateCommand(
                "ALTER TABLE query_intake.delivery_receipt ADD CONSTRAINT injected_receipt_failure CHECK(false) NOT VALID"))
                await reject.ExecuteNonQueryAsync(ct);
            using var failed = await Confirm(questionId);
            Assert.Equal(System.Net.HttpStatusCode.InternalServerError, failed.StatusCode);
            var problem = await failed.Content.ReadAsStringAsync(ct);
            Assert.Contains("internal-error", problem);
            Assert.DoesNotContain("injected_receipt_failure", problem);
            Assert.Equal(0L, await count.ExecuteScalarAsync(ct));
            await using (var clear = db.CreateCommand(
                "ALTER TABLE query_intake.delivery_receipt DROP CONSTRAINT injected_receipt_failure"))
                await clear.ExecuteNonQueryAsync(ct);
            var confirmations = await Task.WhenAll(Confirm(questionId), Confirm(questionId));
            Assert.All(confirmations, r => Assert.True(r.IsSuccessStatusCode));
            Assert.Equal(await confirmations[0].Content.ReadAsStringAsync(ct), await confirmations[1].Content.ReadAsStringAsync(ct));
            Assert.Equal(1L, await count.ExecuteScalarAsync(ct));
            Assert.Equal(answer.GetRawText(), await http.GetStringAsync(path, ct));
            await using var changeActor = db.CreateCommand("""
                UPDATE query_intake.question_audit SET subject='another-person' WHERE resource_id=$1 RETURNING issuer
                """);
            changeActor.Parameters.AddWithValue(questionId);
            await using var original = db.CreateCommand("SELECT subject FROM query_intake.question_audit WHERE resource_id=$1");
            original.Parameters.AddWithValue(questionId);
            var subject = (string)(await original.ExecuteScalarAsync(ct))!;
            await changeActor.ExecuteScalarAsync(ct);
            Assert.Equal(System.Net.HttpStatusCode.NotFound, (await http.GetAsync(path, ct)).StatusCode);
            Assert.Equal(System.Net.HttpStatusCode.NotFound, (await Confirm(questionId)).StatusCode);
            await using var restore = db.CreateCommand("UPDATE query_intake.question_audit SET subject=$1 WHERE resource_id=$2");
            restore.Parameters.AddWithValue(subject);
            restore.Parameters.AddWithValue(questionId);
            await restore.ExecuteNonQueryAsync(ct);
        }
        await using (var changeInputs = db.CreateCommand(
            "UPDATE forecast_publication SET manifest = manifest - 'localMeasures'"))
            await changeInputs.ExecuteNonQueryAsync(ct);
        await VerifyReceipt(ancestor);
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
        var degradedAnswer = await Ask(grid.Market, "1 month", "answer", "Strategic");
        Assert.Equal("retries_exhausted", degradedAnswer.GetProperty("groupingStatus").GetString());
        Assert.True(degradedAnswer.GetProperty("fallback").GetBoolean());
        Assert.Contains("Grouping is unavailable", degradedAnswer.GetProperty("renderedNarrative").GetString());
        Assert.Contains("Narrative unavailable", degradedAnswer.GetProperty("renderedNarrative").GetString());
        Assert.Equal(4, degradedAnswer.GetProperty("candidates").GetArrayLength());
        await ChangeSettings(null);
        Assert.NotNull(ungrouped.GroupingFailure);
        Assert.Null(ungrouped.Groups);
        Assert.NotNull(ungrouped.Forecast);
        Assert.Equal(ungrouped.Candidates!.Select(c => c.CandidateId),
            ungrouped.Simulation!.Outcomes.Select(o => o.CandidateId));
        var missingPriceValue = new PositionValue(null, "No comparable price.");
        var unpriced = ungrouped.Candidates!.Select(c => c with
            { EffectivePrice = missingPriceValue, PriceGap = missingPriceValue, RelativePriceIndex = missingPriceValue }).ToArray();
        // No model can run without an eligible candidate.
        var noOutcomes = await Simulation.Project(null!, requested, ungrouped with { Candidates = unpriced }, grid, ct);
        Assert.Empty(noOutcomes.Outcomes);
        Assert.Equal(unpriced.Length, Simulation.Group(unpriced, noOutcomes, null).Length);
        Assert.True(live.Source == "private-live", live.Reason);
        Assert.Equal(grid.Evidence.Snapshot.AddDays(30), live.Basis!.Target);
        Assert.Equal(9m, live.Forecast!.Value.GetProperty("StartingPrice").GetDecimal());
        Assert.Equal("demo-rebate-terms-2026-10", live.Forecast.Value.GetProperty("Rationale").GetProperty("RebateSource").GetString());
        Assert.Equal(0.001m, live.Forecast!.Value.GetProperty("DeadZone").GetDecimal());
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        async Task<long> DeliveryCount()
        {
            await using var count = db.CreateCommand("SELECT count(*) FROM query_intake.delivered_answer");
            return (long)(await count.ExecuteScalarAsync(ct))!;
        }
        var beforeRace = await DeliveryCount();
        await using (var reject = db.CreateCommand("""
            ALTER TABLE query_intake.question_audit ADD CONSTRAINT injected_audit_failure
                CHECK (delivered_answer_id IS NULL) NOT VALID
            """))
            await reject.ExecuteNonQueryAsync(ct);
        await Ask(grid.Market, "30 day", "recording-unavailable");
        Assert.Equal(beforeRace, await DeliveryCount());
        await using (var check = db.CreateCommand("SELECT count(*) FROM query_intake.committed_live_forecast"))
            Assert.Equal(0L, await check.ExecuteScalarAsync(ct));
        await using (var clear = db.CreateCommand("ALTER TABLE query_intake.question_audit DROP CONSTRAINT injected_audit_failure"))
            await clear.ExecuteNonQueryAsync(ct);
        // Allow both reads to miss but block promotion until both predictions have finished.
        await using var gate = await db.OpenConnectionAsync(ct);
        await using var barrier = await gate.BeginTransactionAsync(ct);
        await using (var hold = new NpgsqlCommand(
            "LOCK TABLE query_intake.committed_live_forecast IN SHARE MODE", gate, barrier))
            await hold.ExecuteNonQueryAsync(ct);
        var race = Task.WhenAll(Ask(grid.Market, "30 day", "answer", "Tactical"),
            Ask(grid.Market, "30 day", "answer", "Strategic"));
        await using (var waiting = db.CreateCommand("""
            SELECT count(*) FROM pg_locks WHERE relation='query_intake.committed_live_forecast'::regclass
              AND mode='RowExclusiveLock' AND NOT granted
            """))
        {
            using var timeout = CancellationTokenSource.CreateLinkedTokenSource(ct);
            timeout.CancelAfter(TimeSpan.FromSeconds(45));
            while ((long)(await waiting.ExecuteScalarAsync(timeout.Token))! < 2)
                await Task.Delay(50, timeout.Token);
        }
        await barrier.CommitAsync(ct);
        var raced = await race;
        Assert.All(raced, answer => Assert.True(answer.GetProperty("provenance").GetProperty("predictionInvoked").GetBoolean()));
        Assert.Equal(beforeRace + 2, await DeliveryCount());
        Assert.NotEqual(raced[0].GetProperty("resourceId").GetGuid(), raced[1].GetProperty("resourceId").GetGuid());
        Assert.Equal(raced[0].GetProperty("forecastId").GetGuid(), raced[1].GetProperty("forecastId").GetGuid());
        Assert.True(JsonElement.DeepEquals(raced[0].GetProperty("forecast"), raced[1].GetProperty("forecast")));
        Assert.Equal(3, raced[0].GetProperty("candidates").GetArrayLength());
        Assert.Equal(4, raced[1].GetProperty("candidates").GetArrayLength());
        Assert.Single(raced, a => a.GetProperty("source").GetString() == "new-live");
        Assert.Single(raced, a => a.GetProperty("source").GetString() == "stored-live");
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
        foreach (var (lead, source) in new[] { ("1 month", "published-cell"), ("30 day", "stored-live") })
        {
            var response = await Ask(grid.Market, lead, "answer");
            var run = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var degraded = await run.GetResultAsync<SelectionResult>();
            Assert.Equal(source, degraded.Source);
            Assert.NotNull(degraded.Forecast);
            Assert.Null(degraded.Candidates);
            Assert.Equal("demo-own-brand-october", degraded.Price!.Observation!.Source);
            Assert.Equal("current-v2", degraded.Question!.Settings!.Version);
            Assert.Contains("Position and Simulate", degraded.PositionFailure);
            Assert.Equal(degraded.PositionFailure, response.GetProperty("positionFailure").GetString());
            var events = (await run.FetchHistoryAsync()).Events;
            var attempt = events.Single(e => e.ActivityTaskFailedEventAttributes is not null).ActivityTaskFailedEventAttributes;
            Assert.Equal(Temporalio.Api.Enums.V1.RetryState.MaximumAttemptsReached, attempt.RetryState);
        }
        await SetPositionMatch(JsonSerializer.Serialize(grid.PositionMatch));
        var storedAnswer = await Ask(grid.Market, "30 day", "answer");
        Assert.False(storedAnswer.GetProperty("provenance").GetProperty("predictionInvoked").GetBoolean());
        await CheckPosition(storedAnswer, "stored-live", true, fallback: true);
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
                    (SELECT count(*) FROM query_intake.committed_live_forecast),
                    created_at IS NOT NULL AND created_by_issuer=issuer AND created_by_subject=subject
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
            Assert.True(rows.GetBoolean(5));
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
                "ReadAuthorizedCell" => ["CaptureForecastSelection", "ReadAuthorizedCell"],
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
            if (activity == "ReadAuthorizedCell")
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
        // Hold capture after acceptance, then withdraw before the scheduled read.
        var deliveredBeforeWithdrawal = await DeliveryCount();
        await using (var pending = await gate.BeginTransactionAsync(ct))
        {
            await using (var block = new NpgsqlCommand(
                "LOCK TABLE query_intake.brand_position IN ACCESS EXCLUSIVE MODE", gate, pending))
                await block.ExecuteNonQueryAsync(ct);
            var accepted = Ask(grid.Market, "1 month", "query-denied", "Strategic");
            await using var blocked = db.CreateCommand("""
                SELECT EXISTS (SELECT FROM pg_locks WHERE relation='query_intake.brand_position'::regclass
                    AND NOT granted)
                """);
            using var timeout = CancellationTokenSource.CreateLinkedTokenSource(ct);
            timeout.CancelAfter(TimeSpan.FromSeconds(25));
            while (await blocked.ExecuteScalarAsync(timeout.Token) is not true)
                await Task.Delay(50, timeout.Token);
            await using (var withdraw = new NpgsqlCommand("""
                UPDATE control_plane.unit_claim_mapping SET claim_value='temporarily-withdrawn'
                WHERE role='query_user' AND claim_value='local-intake-readers'
                """, gate, pending))
                Assert.True(await withdraw.ExecuteNonQueryAsync(ct) > 0);
            await pending.CommitAsync(ct);
            var denied = await accepted;
            var history = await temporal.GetWorkflowHandle(denied.GetProperty("requestId").GetString()!).FetchHistoryAsync();
            Assert.DoesNotContain(history.Events, e =>
                e.ActivityTaskScheduledEventAttributes?.ActivityType.Name is "Compute" or "Simulate" or "Narrate");
            Assert.Contains(history.Events, e => e.ActivityTaskFailedEventAttributes is not null);
            Assert.Equal(deliveredBeforeWithdrawal, await DeliveryCount());
            await using var restore = db.CreateCommand("""
                UPDATE control_plane.unit_claim_mapping SET claim_value='local-intake-readers'
                WHERE role='query_user' AND claim_value='temporarily-withdrawn'
                """);
            await restore.ExecuteNonQueryAsync(ct);
        }
        var stopped = await app.ResourceCommands.ExecuteCommandAsync("model-service", KnownResourceCommands.StopCommand, ct);
        Assert.True(stopped.Success, stopped.Message);
        await app.ResourceNotifications.WaitForResourceAsync("model-service", KnownResourceStates.TerminalStates, ct);
        var stoppedResponse = await Ask(grid.Market, "1 month", "answer");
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
        var storedAnswers = new List<JsonElement>();
        async Task<SelectionResult> Repeat(decimal price)
        {
            await RecordPrice(price);
            var response = await Ask(grid.Market, "30 day", "answer");
            storedAnswers.Add(response);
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
        var retainedPath = "/delivered-answers/" + storedAnswers[0].GetProperty("resourceId").GetString();
        var originalAnswer = await http.GetFromJsonAsync<JsonElement>(retainedPath, ct);
        Assert.True(JsonElement.DeepEquals(storedAnswers[0], originalAnswer));
        Assert.Equal(9m, originalAnswer.GetProperty("price").GetProperty("observation").GetProperty("effectivePrice").GetDecimal());
        Assert.Equal(10m, storedAnswers[1].GetProperty("price").GetProperty("observation").GetProperty("effectivePrice").GetDecimal());
        Assert.Equal(earlier.ForecastId, later.ForecastId);
        Assert.True(JsonElement.DeepEquals(earlier.Forecast!.Value, later.Forecast!.Value));
        Assert.NotEqual(earlier.Price!.Observation!.Source, later.Price!.Observation!.Source);
        Assert.Equal(9m, earlier.Price.Observation.EffectivePrice);
        Assert.NotEqual(earlier.Candidates![1].EffectivePrice, later.Candidates![1].EffectivePrice);
        // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
        // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
        // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
        // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
        using var admin = app.CreateHttpClient("control-plane-service","http");
        using var adminLogin = await admin.PostAsync(new Uri(app.GetEndpoint("identity","http"),
            "/realms/pricehorizon/protocol/openid-connect/token"), new FormUrlEncodedContent(new Dictionary<string,string>
            {
                ["grant_type"]="password", ["client_id"]="local-control-person", ["client_secret"]=password,
                ["username"]="local-control-admin", ["password"]=password
            }),ct);
        adminLogin.EnsureSuccessStatusCode();
        admin.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer",
            (await adminLogin.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("access_token").GetString());
        const string unitConfig = "/business-units/demo-unit/configuration";
        async Task<Guid> EditUnit(Func<Guid,object> edit)
        {
            var state = await admin.GetFromJsonAsync<JsonElement>(unitConfig,ct);
            using var change = new HttpRequestMessage(HttpMethod.Patch,unitConfig)
                { Content = JsonContent.Create(edit(state.GetProperty("revision").GetGuid())) };
            change.Headers.Add("Idempotency-Key",Guid.NewGuid().ToString());
            using var response = await admin.SendAsync(change,ct);
            response.EnsureSuccessStatusCode();
            return (await response.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("revision").GetGuid();
        }
        var beforeName = await Ask(grid.Market,"1 month","answer");
        await EditUnit(revision => new { revision, action="diagnostics", detail="debug" });
        var nameVersion = await EditUnit(revision => new { revision, action="rename", competitor=grid.Competitor, name="New peer" });
        var renamed = await Ask(grid.Market,"1 month","answer");
        var capturedName = await temporal.GetWorkflowHandle(renamed.GetProperty("requestId").GetString()!)
            .GetResultAsync<SelectionResult>();
        Assert.Equal(.001m,capturedName.Question!.Settings!.DeadZone);
        Assert.Equal(.6m,capturedName.Question.Settings.WarningThreshold);
        Assert.Equal("New peer",renamed.GetProperty("competitor").GetString());
        Assert.Equal(nameVersion,renamed.GetProperty("provenance").GetProperty("configurationVersion").GetGuid());
        Assert.Equal(beforeName.GetProperty("forecastId").GetGuid(),renamed.GetProperty("forecastId").GetGuid());
        var changedVersion = await EditUnit(revision => new {revision,action="stablePrice",value=.015m});
        var changed = await Ask(grid.Market,"1 month","answer");
        Assert.Equal(changedVersion,changed.GetProperty("provenance").GetProperty("configurationVersion").GetGuid());
        Assert.Equal(beforeName.GetProperty("forecastId").GetGuid(),changed.GetProperty("forecastId").GetGuid());
        var reopened = await http.GetFromJsonAsync<JsonElement>("/delivered-answers/" + beforeName.GetProperty("resourceId").GetString(),ct);
        Assert.True(JsonElement.DeepEquals(beforeName,reopened));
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
            var response = await Ask(grid.Market, "1 month", "answer", portfolio.Decision);
            var handle = temporal.GetWorkflowHandle(response.GetProperty("requestId").GetString()!);
            var selected = await handle.GetResultAsync<SelectionResult>();
            Assert.Equal("published-cell", selected.Source);
            if (portfolio.Own is null) Assert.Contains("missing", selected.Price!.UnavailableReason);
            PositionQuestions.CheckPortfolio(portfolio, selected, grid.Market);
        }
        await using var removeCell = db.CreateCommand("DELETE FROM forecast_bundle WHERE horizon=1");
        await removeCell.ExecuteNonQueryAsync(ct);
        await CheckFailedRequest("1 month", "scheduled", "ReadAuthorizedCell");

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
        await outageRows.CloseAsync();
        var grant = new QueryAuthority(grid.Unit, "local", "reader", ["local-intake-readers"],
            DateTimeOffset.UtcNow.AddMinutes(1).ToUnixTimeSeconds());
        var counting = new CountingInference();
        var delegated = new DelegatedInference(counting, db, grid.Unit, grant);
        await delegated.InvokeAsync("volume", "v1", new {}, ct);
        var refused = new DelegatedInference(new CountingInference { Refuse = true }, db, grid.Unit, grant);
        var forbidden = await Assert.ThrowsAsync<Temporalio.Exceptions.ApplicationFailureException>(
            () => refused.InvokeAsync("volume", "v1", new {}, ct));
        Assert.Equal("query-denied", forbidden.ErrorType);
        Assert.True(forbidden.NonRetryable);
        await using var revoke = db.CreateCommand("DELETE FROM control_plane.unit_claim_mapping WHERE role='query_user'");
        await revoke.ExecuteNonQueryAsync(ct);
        var lost = await Assert.ThrowsAsync<Temporalio.Exceptions.ApplicationFailureException>(
            () => delegated.InvokeAsync("volume", "v1", new {}, ct));
        Assert.Equal("query-denied", lost.ErrorType);
        Assert.Equal(1, counting.Calls);
        Assert.Equal(System.Net.HttpStatusCode.Forbidden, (await http.GetAsync(retainedPath, ct)).StatusCode);
        using var malformed = new StringContent("{", System.Text.Encoding.UTF8, "application/json");
        Assert.Equal(System.Net.HttpStatusCode.Forbidden, (await http.PostAsync("/questions?unknown=true", malformed, ct)).StatusCode);
    }
}
