using System.Security.Claims;
using System.Text.Json;
using Microsoft.AspNetCore.Authentication;
using Npgsql;
using Temporalio.Client;
using PriceHorizon.Predict;

namespace PriceHorizon.Query;

internal sealed record QuestionInput(string Question, string? Unit, string? Decision, string? QuestionDecision, string? EntityClarification);
internal sealed record Clarification(string Field, string Lifetime, string Prompt, string[] Options);

internal static class IntakeApi
{
    // @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
    internal static async Task LogTraffic(NpgsqlDataSource db, string unit, ILogger logger, CancellationToken ct)
    {
        await using var threshold = db.CreateCommand("SELECT threshold FROM control_plane.unit_logging WHERE code=$1");
        threshold.Parameters.AddWithValue(unit);
        var level = await threshold.ExecuteScalarAsync(ct);
        if (level is "trace") logger.LogTrace("Resolved forecast scope for {Unit}", unit);
        if (level is "trace" or "debug") logger.LogDebug("Starting forecast selection for {Unit}", unit);
        if (level is "trace" or "debug" or "info") logger.LogInformation("Question accepted for {Unit}", unit);
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    public static IResult Problem(HttpContext ctx, int status, string code, string detail, object? errors = null)
    {
        var extensions = new Dictionary<string, object?> { ["code"] = code, ["requestId"] = ctx.TraceIdentifier };
        if (errors is not null) extensions["errors"] = errors;
        if (status == 401)
        {
            bool missing = !ctx.Request.Headers.ContainsKey("Authorization");
            ctx.Response.Headers.WWWAuthenticate = missing ? "Bearer" : "Bearer error=\"invalid_token\"";
            if (missing) extensions["code"] = code = "unauthenticated";
        }
        return Results.Problem(type: $"https://api.pricehorizon.example/problems/{code}",
            statusCode: status, title: detail, detail: detail, extensions: extensions);
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private static IResult? CheckParameters(HttpContext ctx) => ctx.Request.Query.Count == 0 ? null :
        Problem(ctx, 400, "invalid-request", "Unsupported query parameters",
            ctx.Request.Query.Keys.Select(name => new { code = "unsupported-parameter", source = new { parameter = name } }));

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    private static async Task<ClaimsPrincipal?> Person(HttpContext ctx, IConfiguration config)
    {
        var token = await ctx.AuthenticateAsync();
        var p = token.Principal;
        return token.Succeeded && p is not null && p.HasClaim("typ", "Bearer") &&
            p.HasClaim("azp", config["QUERY_PERSON_CLIENT"]!) && !string.IsNullOrEmpty(p.FindFirst("sub")?.Value) ? p : null;
    }

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    private static async Task<UnitGlossary[]> Units(ClaimsPrincipal user, NpgsqlDataSource db, CancellationToken ct,
        Dictionary<string, Dictionary<string, string>>? labels = null)
    {
        await using var cmd = db.CreateCommand("""
            SELECT DISTINCT u.code,u.name,coalesce(g.entities,ARRAY[]::text[]),g.measures,n.names FROM control_plane.unit_claim_mapping m
            JOIN control_plane.business_unit u ON m.business_unit_id=u.id
            LEFT JOIN control_plane.competitor_names n ON n.code=u.code
            LEFT JOIN query_intake.glossary g ON g.business_unit_id=u.id
            WHERE m.role='query_user' AND m.claim_value=ANY($1) ORDER BY u.code
            """);
        cmd.Parameters.AddWithValue(user.FindAll("groups").Select(c => c.Value).ToArray());
        var units = new List<UnitGlossary>();
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        while (await rows.ReadAsync(ct))
        {
            Dictionary<string,string> names = rows.IsDBNull(4) ? [] :
                JsonSerializer.Deserialize<Dictionary<string,string>>(rows.GetString(4))!;
            if (labels != null) labels[rows.GetString(0)] = names;
            units.Add(new(rows.GetString(0), rows.GetString(1), rows.GetFieldValue<string[]>(2).Union(names.Values).ToArray(),
                rows.IsDBNull(3) ? [] : JsonSerializer.Deserialize<Dictionary<string, string[]>>(rows.GetString(3))!));
        }
        return units.ToArray();
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    public static async Task<IResult> Context(HttpContext ctx, NpgsqlDataSource db, IConfiguration config, CancellationToken ct)
    {
        var p = await Person(ctx, config);
        if (p is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
        return CheckParameters(ctx) ?? Results.Ok((await Units(p, db, ct)).Select(u => new { u.Code, u.Name }));
    }

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    private static string DeliveryOutcome(SelectionResult result) => result.PositionFailure is not null ? "position_failed" :
        result.SimulationFailure is not null ? "simulate_failed" : "answer_produced";

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public static async Task<IResult> Submit(HttpContext ctx, NpgsqlDataSource db, IConfiguration config,
        QuestionInterpreter interpreter, CancellationToken ct)
    {
        var p = await Person(ctx, config);
        if (p is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
        var labels = new Dictionary<string, Dictionary<string,string>>();
        var units = await Units(p, db, ct, labels);
        UnitGlossary? unit = units.Length == 1 ? units[0] : null;
        var started = System.Diagnostics.Stopwatch.GetTimestamp();
        if (await OperationalSignal.Capture(ct) is { } release)
            OperationalSignal.Bind(release with
            {
                Actor = await OperationalSignal.ActorReference(p.FindFirst("iss")?.Value, p.FindFirst("sub")?.Value),
                TraceRoot = ctx.TraceIdentifier,
                Scope = units.Select(u => u.Code).ToArray()
            });
        var intentFinished = false;
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        async Task FinishIntent(bool success)
        {
            if (intentFinished) return;
            intentFinished = true;
            await OperationalSignal.Emit("query", "intake", ctx.TraceIdentifier, unit?.Code, null,
                success, System.Diagnostics.Stopwatch.GetElapsedTime(started).TotalMilliseconds);
        }
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        async Task<IResult> End(string outcome, IResult result)
        {
            await FinishIntent(outcome == "clarification_needed");
            var writeStarted = System.Diagnostics.Stopwatch.GetTimestamp();
            await using var cmd = db.CreateCommand("""
                INSERT INTO query_intake.question_audit(issuer,subject,business_unit_id,outcome,created_by_issuer,created_by_subject,no_query_grant)
                VALUES ($1,$2,(SELECT id FROM control_plane.business_unit WHERE code=$3),$4,$1,$2,$5)
                """);
            cmd.Parameters.AddWithValue(p.FindFirst("iss")!.Value);
            cmd.Parameters.AddWithValue(p.FindFirst("sub")!.Value);
            cmd.Parameters.AddWithValue((object?)unit?.Code ?? (object)DBNull.Value).NpgsqlDbType = NpgsqlTypes.NpgsqlDbType.Text;
            cmd.Parameters.AddWithValue(outcome);
            cmd.Parameters.AddWithValue(outcome == "query_denied" && units.Length == 0);
            try { await cmd.ExecuteNonQueryAsync(ct); }
            catch (NpgsqlException)
            {
                return Problem(ctx, 503, "recording-unavailable", "The forecast could not be computed. Please try again.");
            }
            await OperationalSignal.Emit("query", outcome, ctx.TraceIdentifier, unit?.Code, null,
                outcome == "clarification_needed", System.Diagnostics.Stopwatch.GetElapsedTime(writeStarted).TotalMilliseconds);
            return result;
        }
        Task<IResult> Ask(string field, string lifetime, string prompt, string[] choices) =>
            End("clarification_needed", Results.Ok(new Clarification(field, lifetime, prompt, choices)));
        if (units.Length == 0) return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        QuestionInput? input;
        if (CheckParameters(ctx) is { } invalid) return invalid;
        try { input = await ctx.Request.ReadFromJsonAsync<QuestionInput>(ct); }
        catch (JsonException) { input = null; }
        catch (InvalidOperationException) { input = null; }
        if (input is null) return Problem(ctx, 400, "invalid-question", "Supply a JSON question");
        var invalidMembers = new List<string>();
        if (string.IsNullOrWhiteSpace(input.Question)) invalidMembers.Add("/question");
        if (input.Decision is not (null or "Strategic" or "Tactical")) invalidMembers.Add("/decision");
        if (input.QuestionDecision is not (null or "Strategic" or "Tactical")) invalidMembers.Add("/questionDecision");
        if (invalidMembers.Count != 0)
            return Problem(ctx, 400, "invalid-question", "Supply a question and valid decision choices",
                invalidMembers.Select(pointer => new { code = "invalid-value", source = new { pointer } }));
        var expires = long.Parse(p.FindFirst("exp")!.Value, System.Globalization.CultureInfo.InvariantCulture);
        async Task VerifyUnits(CancellationToken token)
        {
            var current = await Units(p, db, token);
            if (expires <= DateTimeOffset.UtcNow.ToUnixTimeSeconds() || units.Any(u => !current.Any(t => t.Code == u.Code)))
                throw new AccessLostException();
        }
        Interpretation? intent;
        try
        {
            intent = await interpreter.InterpretAsync(input.Question, units, ct, input.EntityClarification, VerifyUnits, ctx.TraceIdentifier, OperationalSignal.Interpreter);
        }
        catch (AccessLostException)
        {
            unit = null;
            return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        }
        if (intent is null) return await End("predict_failed", Problem(ctx, 503, "predict-failed", "Question interpretation unavailable"));
        // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling
        string? ResolveLabel(UnitGlossary glossary, string? label)
        {
            if (string.IsNullOrWhiteSpace(label)) return null;
            var candidates = glossary.Entities.Where(e => string.Equals(e, label, StringComparison.OrdinalIgnoreCase))
                .Distinct(StringComparer.Ordinal).ToArray();
            return candidates.Length == 1 ? candidates[0] : candidates.FirstOrDefault(e => e == label);
        }
        var matches = units.Where(u => intent.Entities.Length > 0 && intent.Entities.All(e => ResolveLabel(u, e) is not null)).ToArray();
        unit ??= matches.Length == 1 ? matches[0] : units.FirstOrDefault(u => u.Code == input.Unit);
        if (unit is null) return await Ask("unit", "session", "Which business unit?", units.Select(u => u.Code).ToArray());
        var competitor = ResolveLabel(unit, intent.Competitor);
        var brand = ResolveLabel(unit, intent.Brand);
        var market = ResolveLabel(unit, intent.Market);
        if (intent.Entities.Any(e => ResolveLabel(unit, e) is null) || competitor is null || brand is null ||
            market is null || intent.RequestedDuration?.Key() is null)
            return await Ask("entities", "question", "Please clarify the brands, market and forecast horizon.", unit.Entities);
        if (intent.Measures!.Any(label => !unit.Resolves(label)))
            return await Ask("entities", "question", "Which price measure do you mean?",
                unit.Measures.Keys.Where(unit.Resolves).Order(StringComparer.Ordinal).ToArray());
        var decision = input.QuestionDecision ?? ((intent.Tactical, intent.Strategic) switch
        {
            (true, false) => "Tactical", (false, true) => "Strategic", (false, false) => input.Decision, _ => null
        });
        if (decision is null) return await Ask("decision", intent.Tactical && intent.Strategic ? "question" : "session",
            "Which kind of decision are you making?", ["Strategic", "Tactical"]);
        if (!(await Units(p, db, ct)).Any(u => u.Code == unit.Code))
        {
            unit = null;
            return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        }
        await FinishIntent(true);
        await LogTraffic(db, unit.Code, ctx.RequestServices.GetRequiredService<ILoggerFactory>().CreateLogger("PriceHorizon.UnitTraffic"), ct);
        var names = labels[unit.Code];
        competitor = names.FirstOrDefault(pair => pair.Value == competitor).Key ?? competitor;
        var request = new ForecastRequest(unit.Code, competitor, brand, market,
            intent.RequestedDuration!, Decision: decision)
        {
            Authority = new(unit.Code, p.FindFirst("iss")!.Value, p.FindFirst("sub")!.Value,
                p.FindAll("groups").Select(g => g.Value).ToArray(), expires)
            { Execution = OperationalSignal.Active }
        };
        var id = ctx.TraceIdentifier;
        var selectionStart = System.Diagnostics.Stopwatch.GetTimestamp();
        var rpc = new RpcOptions { CancellationToken = ct };
        TemporalClient? temporal = null;
        SelectionResult selection;
        try
        {
            temporal = await TemporalClient.ConnectAsync(new(config["TEMPORAL_ADDRESS"]!));
            var handle = temporal.GetWorkflowHandle(id);
            try
            {
                await temporal.StartWorkflowAsync((ForecastSelectionWorkflow w) => w.RunAsync(request),
                    new(id, ScheduledForecastWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromMinutes(4), Rpc = rpc });
                selection = await handle.GetResultAsync<SelectionResult>(true, rpc);
            }
            catch (Temporalio.Exceptions.RpcException) when (!ct.IsCancellationRequested)
            {
                // A lost acknowledgement can follow an accepted start. Recover that same run.
                selection = await handle.GetResultAsync<SelectionResult>(true, rpc);
            }
        }
        catch (Exception) when (ct.IsCancellationRequested)
        {
            try { if (temporal is not null) await temporal.GetWorkflowHandle(id).CancelAsync(new() { Rpc = new() { Timeout = TimeSpan.FromSeconds(2) } }); }
            catch (Temporalio.Exceptions.RpcException) { }
            throw new OperationCanceledException(ct);
        }
        catch (Temporalio.Exceptions.WorkflowFailedException)
        {
            selection = new("predict-failed", "Forecast selection failed. Please try again.");
        }
        catch (Exception ex) when (ex is Temporalio.Exceptions.RpcException ||
            (temporal is null && ex is InvalidOperationException or IOException))
        {
            selection = new("predict-failed", "The forecast workflow is unavailable. Please try again.");
        }
        await OperationalSignal.Emit("query", "forecast-selection", id, unit.Code, null, selection.Reason == null,
            System.Diagnostics.Stopwatch.GetElapsedTime(selectionStart).TotalMilliseconds);
        if (selection.Source == "query-denied")
        {
            unit = null;
            return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        }
        if (selection.Reason is { } reason)
            return await End("predict_failed", Problem(ctx, 503, selection.Source, reason));
        try
        {
            var questionId = Guid.Parse(id);
            var model = intent.ServedModel;
            var current = selection;
            for (var attempt = 0; attempt <= (selection.Regions?.Length ?? 0) + 1; attempt++)
            {
                var response = await OperationalSignal.Measure("query", DeliveryOutcome(current), id, unit.Code,
                    () => Commit(db, p, current, questionId, input.Question, model, ct, computedBeforeRetry: attempt > 0), attempt: attempt + 1);
                if (response is not null) return response;
                var retry = request with { RetryCapture = selection.PrivateCapture! };
                current = await temporal!.ExecuteWorkflowAsync((ForecastSelectionWorkflow w) => w.RunAsync(retry),
                    new(id + "-committed-" + attempt, ScheduledForecastWorkflow.Queue) { ExecutionTimeout = TimeSpan.FromMinutes(4), Rpc = rpc });
                if (current.Source == "query-denied") throw new AccessLostException();
                if (current.Reason is not null) break;
            }
            return await End("predict_failed", Problem(ctx, 503, "predict-failed", "Forecast unavailable. Please try again."));
        }
        catch (AccessLostException)
        {
            unit = null;
            return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        }
        catch (Exception ex) when (ex is NpgsqlException or TimeoutException or Temporalio.Exceptions.RpcException
            or Temporalio.Exceptions.WorkflowFailedException)
        {
            return Problem(ctx, 503, "recording-unavailable", "The forecast could not be computed. Please try again.");
        }
    }

    // @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    private static string Represent(SelectionResult result, Guid delivery, Guid questionId, Guid forecastId,
        string question, string? interpreterModel, bool predictionInvoked)
    {
        var q = result.Question!;
        var forecast = result.Forecast!.Value.Deserialize<ForecastResult>()!;
        var currency = result.Currency!;
        var candidates = result.Candidates ?? [];
        var groups = result.Groups ?? candidates.Select(c => new OptionGroup([c.CandidateId])).ToArray();
        var claims = new List<AnswerClaim>();
        var price = FormattableString.Invariant($"Forecast: {currency} {forecast.EffectivePrice}.");
        var range = FormattableString.Invariant($"Range: {currency} {forecast.Lower} to {forecast.Upper}.");
        var target = new AnswerClaim(price, ["forecast.effectivePrice"]);
        var interval = new AnswerClaim(range, ["forecast.lower", "forecast.upper"]);
        claims.Add(result.Narrative?.RangeFirst == true ? interval : target);
        claims.Add(result.Narrative?.RangeFirst == true ? target : interval);
        if (result.Narrative is { } narration)
        {
            var evidence = result.Forecast!.Value.GetProperty("Rationale");
            var driver = narration.Driver;
            var contribution = evidence.GetProperty("contributions").GetProperty(driver).GetDecimal();
            var effect = contribution switch { > 0 => "raised", < 0 => "lowered", _ => "did not change" };
            var baseline = evidence.GetProperty("baseline").GetProperty("effectivePrice").GetDecimal();
            var correction = evidence.GetProperty("correction").GetDecimal();
            var amount = contribution == 0 ? "" : FormattableString.Invariant($" by {currency} {Math.Abs(contribution)}");
            claims.Add(new(FormattableString.Invariant($"The baseline was {currency} {baseline}. The {driver} factor {effect} the price{amount}. Together the drivers adjusted the baseline by {currency} {correction}."),
                ["forecast.rationale.baseline.effectivePrice", $"forecast.rationale.contributions.{driver}", "forecast.rationale.correction"]));
        }
        foreach (var group in groups)
        foreach (var id in group.MemberIds)
        {
            var candidate = candidates.Single(c => c.CandidateId == id);
            var amount = candidate.EffectivePrice.Value is decimal value
                ? FormattableString.Invariant($"{currency} {value}") : candidate.EffectivePrice.Reason;
            claims.Add(new($"{candidate.DisplayLabel}: {amount}.", [$"candidates[{id}].effectivePrice"]));
            var outcome = result.Simulation?.Outcomes.SingleOrDefault(o => o.CandidateId == id);
            if (outcome is not null && outcome.Metrics.TryGetValue("volume", out var volume))
            {
                var units = volume.Value.HasValue ? FormattableString.Invariant($"{volume.Value} {volume.Unit}") : volume.Reason;
                claims.Add(new($"Projected volume: {units}.", [$"simulation.outcomes[{id}].metrics.volume"]));
            }
        }
        string? notice = result.PositionFailure ?? result.SimulationFailure ?? result.GroupingFailure;
        var fallback = result.Simulation is not null && result.Narrative is null;
        var text = string.Join(" ", claims.Select(c => c.Wording));
        if (notice is not null) text += " " + notice;
        if (fallback) text += " Narrative unavailable. Showing the recorded figures.";
        var simulation = result.Simulation is null ? null : result.Simulation with
        {
            Outcomes = result.Simulation.Outcomes.Select(o => o with { ForecastId = forecastId }).ToArray()
        };
        var rationale = result.Forecast.Value.GetProperty("Rationale");
        var answer = new
        {
            code = "answer", resourceId = delivery, questionId, requestId = questionId,
            submittedQuestion = question, q.Unit, q.Competitor, q.Brand, requestedMarket = q.Market,
            decisionType = q.Decision, result.Basis, currency, result.Price, forecastId,
            source = result.Source == "private-live" ? "new-live" : result.Source,
            regions = (result.Regions ?? []).Select(r => new { r.Question!.Market, source = r.Source == "private-live" ? "new-live" : r.Source, r.ForecastId, r.Basis, r.Currency,
                r.Reason, forecast = r.Forecast?.Deserialize<ForecastResult>() }),
            result.MarketParents, result.LocalRate, result.LocalComponents, result.LocalMeasures,
            forecast, candidates, groups, simulation, result.PositionFailure, result.SimulationFailure, result.GroupingFailure,
            groupingStatus = simulation is null ? "not_attempted" : result.GroupingFailure is null ? "succeeded" : "retries_exhausted",
            renderedNarrative = text, narrativeEvidence = claims, fallback,
            provenance = new
            {
                q.ApplicationVersion, configurationVersion = q.Settings!.Version, q.ScoringDate,
                interpreterModel, narrativeModel = result.Narrative?.Model,
                vintage = rationale.GetProperty("Vintage"), predictionModels = rationale.GetProperty("Models"),
                predictionInvoked, producedAt = DateTimeOffset.UtcNow
            }
        };
        return JsonSerializer.Serialize(answer, JsonSerializerOptions.Web);
    }

    private sealed record AnswerClaim(string Wording, string[] Fields);

    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    private static async Task<IResult?> Commit(NpgsqlDataSource db, ClaimsPrincipal person, SelectionResult result,
        Guid questionId, string question, string? interpreterModel, CancellationToken ct, bool computedBeforeRetry = false)
    {
        var issuer = person.FindFirst("iss")!.Value;
        var subject = person.FindFirst("sub")!.Value;
        var forecastId = result.ForecastId ?? Guid.NewGuid();
        var delivery = Guid.NewGuid();
        var regions = (result.Regions ?? []).Select(r => r.Source == "private-live" ? r with { ForecastId = Guid.NewGuid() } : r).ToArray();
        result = result with { Regions = regions, ForecastId = forecastId };
        var pinned = result.Question!;
        var displayName = pinned.Settings?.CompetitorNames?.GetValueOrDefault(pinned.Competitor) ?? pinned.Competitor;
        var body = Represent(result with { Question = pinned with { Competitor = displayName } }, delivery, questionId, forecastId, question, interpreterModel,
            computedBeforeRetry || result.Source == "private-live" || regions.Any(r => r.Source == "private-live"));
        await using var connection = await db.OpenConnectionAsync(ct);
        await using var tx = await connection.BeginTransactionAsync(ct);
        foreach (var region in regions.Append(result).Where(r => r.Source == "private-live")
            .OrderBy(r => r.Basis!.Market, StringComparer.Ordinal))
        {
            await using var insert = new NpgsqlCommand("""
                INSERT INTO query_intake.committed_live_forecast(forecast_id,pinned_key,result)
                VALUES ($1,$2::jsonb,$3::jsonb) ON CONFLICT (pinned_key) DO NOTHING
                """, connection, tx);
            insert.Parameters.AddWithValue(region.ForecastId!.Value);
            insert.Parameters.AddWithValue(JsonSerializer.Serialize(region.Key!));
            insert.Parameters.AddWithValue(region.Forecast!.Value.GetRawText());
            // Another delivery committed this key. Rebuild against that forecast before persisting anything.
            if (await insert.ExecuteNonQueryAsync(ct) == 0) return null;
        }
        await using var reference = new NpgsqlCommand("""
            INSERT INTO query_intake.forecast_reference(forecast_id,publication_id,created_by_issuer,created_by_subject)
            VALUES ($1,$2,$3,$4) ON CONFLICT (forecast_id) DO NOTHING
            """, connection, tx);
        reference.Parameters.AddWithValue(forecastId);
        reference.Parameters.AddWithValue(result.Basis!.PublicationId);
        reference.Parameters.AddWithValue(issuer);
        reference.Parameters.AddWithValue(subject);
        await reference.ExecuteNonQueryAsync(ct);
        await using var save = new NpgsqlCommand("""
            WITH saved AS (
                INSERT INTO query_intake.delivered_answer
                    (resource_id,effective_price_forecast_id,representation,created_by_issuer,created_by_subject)
                SELECT $1,id,$2::json,$3,$4 FROM query_intake.forecast_reference WHERE forecast_id=$5 AND publication_id=$6
                RETURNING id
            )
            INSERT INTO query_intake.question_audit(resource_id,issuer,subject,business_unit_id,outcome,delivered_answer_id,created_by_issuer,created_by_subject)
            SELECT $7,$3,$4,u.id,$8,saved.id,$3,$4 FROM saved CROSS JOIN control_plane.business_unit u
            WHERE u.code=$9 AND EXISTS (SELECT FROM control_plane.unit_claim_mapping m
                WHERE m.business_unit_id=u.id AND m.role='query_user' AND m.claim_value=ANY($10))
            """, connection, tx);
        save.Parameters.AddWithValue(delivery);
        save.Parameters.AddWithValue(body);
        save.Parameters.AddWithValue(issuer);
        save.Parameters.AddWithValue(subject);
        save.Parameters.AddWithValue(forecastId);
        save.Parameters.AddWithValue(result.Basis.PublicationId);
        save.Parameters.AddWithValue(questionId);
        save.Parameters.AddWithValue(DeliveryOutcome(result));
        save.Parameters.AddWithValue(result.Question!.Unit);
        save.Parameters.AddWithValue(person.FindAll("groups").Select(c => c.Value).ToArray());
        if (await save.ExecuteNonQueryAsync(ct) != 1 ||
            result.Question.Authority is not { } authority || authority.Expires <= DateTimeOffset.UtcNow.ToUnixTimeSeconds())
            throw new AccessLostException();
        await tx.CommitAsync(ct);
        return Results.Text(body, "application/json");
    }

    private sealed class AccessLostException : Exception;

    internal sealed record Acknowledgement(Guid QuestionId, string Unit);

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
    public static Task<IResult> Reopen(HttpContext ctx, string resourceId, NpgsqlDataSource db,
        IConfiguration config, CancellationToken ct) => Retained(ctx, resourceId, db, config, false, ct);

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
    public static Task<IResult> Confirm(HttpContext ctx, string resourceId, NpgsqlDataSource db,
        IConfiguration config, CancellationToken ct) => Retained(ctx, resourceId, db, config, true, ct);

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private static async Task<IResult> Retained(HttpContext ctx, string resourceId, NpgsqlDataSource db,
        IConfiguration config, bool confirm, CancellationToken ct)
    {
        var person = await Person(ctx, config);
        if (person is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
        if ((await Units(person, db, ct)).Length == 0) return Problem(ctx, 403, "query-denied", "Query access denied");
        if (CheckParameters(ctx) is { } invalid) return invalid;
        if (!Guid.TryParseExact(resourceId, "D", out var delivery))
            return Problem(ctx, 400, "invalid-request", "Invalid answer identifier");
        Acknowledgement? receipt = null;
        if (confirm)
        {
            try { receipt = await ctx.Request.ReadFromJsonAsync<Acknowledgement>(ct); }
            catch (Exception error) when (error is JsonException or InvalidOperationException) { }
            if (receipt is null || receipt.QuestionId == Guid.Empty || string.IsNullOrWhiteSpace(receipt.Unit))
                return Problem(ctx, 400, "invalid-request", "Supply the question identifier and business unit.");
        }

        await using var connection = await db.OpenConnectionAsync(ct);
        await using var tx = await connection.BeginTransactionAsync(ct);
        await using var find = new NpgsqlCommand("""
            SELECT d.id, CASE WHEN $5::uuid IS NULL THEN d.representation END
            FROM query_intake.delivered_answer d
            JOIN query_intake.question_audit a ON a.delivered_answer_id=d.id
            JOIN control_plane.business_unit u ON a.business_unit_id=u.id
            WHERE d.resource_id=$1 AND a.issuer=$2 AND a.subject=$3
              AND EXISTS (SELECT FROM control_plane.unit_claim_mapping m
                          WHERE m.business_unit_id=u.id AND m.role='query_user' AND m.claim_value=ANY($4))
              AND ($5 IS NULL OR (a.resource_id=$5 AND u.code=$6))
            """, connection, tx);
        var issuer = person.FindFirst("iss")!.Value;
        var subject = person.FindFirst("sub")!.Value;
        find.Parameters.AddWithValue(delivery);
        find.Parameters.AddWithValue(issuer);
        find.Parameters.AddWithValue(subject);
        find.Parameters.AddWithValue(person.FindAll("groups").Select(c => c.Value).ToArray());
        find.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Uuid, (object?)receipt?.QuestionId ?? DBNull.Value);
        find.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Text, (object?)receipt?.Unit ?? DBNull.Value);
        await using var row = await find.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return Problem(ctx, 404, "answer-unavailable", "Answer unavailable");
        if (!confirm) return Results.Text(row.GetString(1), "application/json");
        var id = row.GetInt64(0);
        await row.CloseAsync();

        await using var first = new NpgsqlCommand("""
            INSERT INTO query_intake.delivery_receipt(delivered_answer_id,created_by_issuer,created_by_subject)
            VALUES ($1,$2,$3) ON CONFLICT (delivered_answer_id) DO NOTHING
            """, connection, tx);
        first.Parameters.AddWithValue(id);
        first.Parameters.AddWithValue(issuer);
        first.Parameters.AddWithValue(subject);
        await first.ExecuteNonQueryAsync(ct);
        await using var read = new NpgsqlCommand(
            "SELECT created_at FROM query_intake.delivery_receipt WHERE delivered_answer_id=$1", connection, tx);
        read.Parameters.AddWithValue(id);
        var confirmedAt = (DateTime)(await read.ExecuteScalarAsync(ct))!;
        await tx.CommitAsync(ct);
        return Results.Ok(new { resourceId = delivery, confirmedAt });
    }
}
