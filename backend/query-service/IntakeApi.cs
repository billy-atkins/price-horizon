using System.Security.Claims;
using System.Text.Json;
using Microsoft.AspNetCore.Authentication;
using Npgsql;
using Temporalio.Client;

namespace PriceHorizon.Query;

internal sealed record QuestionInput(string Question, string? Unit, string? Decision, string? QuestionDecision, string? EntityClarification);
internal sealed record Clarification(string Field, string Lifetime, string Prompt, string[] Options);

internal static class IntakeApi
{
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    public static IResult Problem(HttpContext ctx, int status, string code, string detail, object? errors = null,
        object? selection = null)
    {
        var extensions = new Dictionary<string, object?> { ["code"] = code, ["requestId"] = ctx.TraceIdentifier };
        if (errors is not null) extensions["errors"] = errors;
        if (selection is not null) extensions["selection"] = selection;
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
    private static async Task<UnitGlossary[]> Units(ClaimsPrincipal user, NpgsqlDataSource db, CancellationToken ct)
    {
        await using var cmd = db.CreateCommand("""
            SELECT DISTINCT u.code,u.name,coalesce(g.entities,ARRAY[]::text[]),g.measures FROM control_plane.unit_claim_mapping m
            JOIN control_plane.business_unit u ON m.business_unit_id=u.id
            LEFT JOIN query_intake.glossary g ON g.business_unit_id=u.id
            WHERE m.role='query_user' AND m.claim_value=ANY($1) ORDER BY u.code
            """);
        cmd.Parameters.AddWithValue(user.FindAll("groups").Select(c => c.Value).ToArray());
        var units = new List<UnitGlossary>();
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        while (await rows.ReadAsync(ct))
            units.Add(new(rows.GetString(0), rows.GetString(1), rows.GetFieldValue<string[]>(2),
                rows.IsDBNull(3) ? [] : JsonSerializer.Deserialize<Dictionary<string, string[]>>(rows.GetString(3))!));
        return units.ToArray();
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    public static async Task<IResult> Context(HttpContext ctx, NpgsqlDataSource db, IConfiguration config, CancellationToken ct)
    {
        var p = await Person(ctx, config);
        if (p is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
        return CheckParameters(ctx) ?? Results.Ok((await Units(p, db, ct)).Select(u => new { u.Code, u.Name }));
    }

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/glossary-and-grounding.md § Guaranteed grounding
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public static async Task<IResult> Submit(HttpContext ctx, NpgsqlDataSource db, IConfiguration config,
        QuestionInterpreter interpreter, CancellationToken ct)
    {
        var p = await Person(ctx, config);
        if (p is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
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
        var units = await Units(p, db, ct);
        UnitGlossary? unit = units.Length == 1 ? units[0] : null;
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
        async Task<IResult> End(string outcome, IResult result)
        {
            await using var cmd = db.CreateCommand("""
                INSERT INTO query_intake.question_audit(issuer,subject,business_unit_id,outcome)
                VALUES ($1,$2,(SELECT id FROM control_plane.business_unit WHERE code=$3),$4)
                """);
            cmd.Parameters.AddWithValue(p.FindFirst("iss")!.Value);
            cmd.Parameters.AddWithValue(p.FindFirst("sub")!.Value);
            cmd.Parameters.AddWithValue((object?)unit?.Code ?? (object)DBNull.Value).NpgsqlDbType = NpgsqlTypes.NpgsqlDbType.Text;
            cmd.Parameters.AddWithValue(outcome);
            await cmd.ExecuteNonQueryAsync(ct);
            return result;
        }
        Task<IResult> Ask(string field, string lifetime, string prompt, string[] choices) =>
            End("clarification_needed", Results.Ok(new Clarification(field, lifetime, prompt, choices)));
        if (units.Length == 0) return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        var intent = await interpreter.InterpretAsync(input.Question, units, ct, input.EntityClarification);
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
        var request = new ForecastRequest(unit.Code, competitor, brand, market,
            intent.RequestedDuration!, Decision: decision);
        var id = ctx.TraceIdentifier;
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
        if (selection.Reason is { } reason)
            return await End("predict_failed", Problem(ctx, 503, selection.Source, reason));
        // The delivery milestone owns exposing forecast values after commitment.
        return Problem(ctx, 503, "delivery-unavailable", "Answer delivery unavailable",
            selection: selection.PositionFailure is null ? (object)new { selection.Source, selection.Basis }
                : new { selection.Source, selection.Basis, selection.PositionFailure });
    }
}
