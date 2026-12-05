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

    private static IResult? CheckParameters(HttpContext ctx) => ctx.Request.Query.Count == 0 ? null :
        Problem(ctx, 400, "invalid-request", "Unsupported query parameters",
            ctx.Request.Query.Keys.Select(name => new { code = "unsupported-parameter", source = new { parameter = name } }));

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
            SELECT DISTINCT u.code,u.name,coalesce(g.entities,ARRAY[]::text[]) FROM control_plane.unit_claim_mapping m
            JOIN control_plane.business_unit u ON m.business_unit_id=u.id
            LEFT JOIN query_intake.glossary g ON g.business_unit_id=u.id
            WHERE m.role='query_user' AND m.claim_value=ANY($1) ORDER BY u.code
            """);
        cmd.Parameters.AddWithValue(user.FindAll("groups").Select(c => c.Value).ToArray());
        var units = new List<UnitGlossary>();
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        while (await rows.ReadAsync(ct))
            units.Add(new(rows.GetString(0), rows.GetString(1), rows.GetFieldValue<string[]>(2)));
        return units.ToArray();
    }

    public static async Task<IResult> Context(HttpContext ctx, NpgsqlDataSource db, IConfiguration config, CancellationToken ct)
    {
        var p = await Person(ctx, config);
        if (p is null) return Problem(ctx, 401, "invalid-token", "Interactive sign-in required");
        return CheckParameters(ctx) ?? Results.Ok((await Units(p, db, ct)).Select(u => new { u.Code, u.Name }));
    }

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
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
        async Task<IResult> End(string outcome, IResult result)
        {
            // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log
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
        bool Knows(UnitGlossary u, string name) => u.Entities.Contains(name, StringComparer.OrdinalIgnoreCase);
        var matches = units.Where(u => intent.Entities.Length > 0 && intent.Entities.All(e => Knows(u, e))).ToArray();
        unit ??= matches.Length == 1 ? matches[0] : units.FirstOrDefault(u => u.Code == input.Unit);
        if (unit is null) return await Ask("unit", "session", "Which business unit?", units.Select(u => u.Code).ToArray());
        if (intent.Entities.Any(e => !Knows(unit, e)) || string.IsNullOrWhiteSpace(intent.Brand) ||
            string.IsNullOrWhiteSpace(intent.Competitor) || string.IsNullOrWhiteSpace(intent.Market) ||
            !Knows(unit, intent.Brand) || !Knows(unit, intent.Competitor) || !Knows(unit, intent.Market) || intent.HorizonMonths is not > 0)
            return await Ask("entities", "question", "Please clarify the brands, market and forecast horizon.", unit.Entities);
        var decision = input.QuestionDecision ?? ((intent.Tactical, intent.Strategic) switch
        {
            (true, false) => "Tactical", (false, true) => "Strategic", (false, false) => input.Decision, _ => null
        });
        if (decision is null) return await Ask("decision", intent.Tactical && intent.Strategic ? "question" : "session",
            "Which kind of decision are you making?", ["Strategic", "Tactical"]);
        var temporal = await TemporalClient.ConnectAsync(new(config["TEMPORAL_ADDRESS"]!));
        var reader = new ScheduledForecastQuery(temporal, async token => (await Units(p, db, token))
            .Select(u => new UnitClaimMapping("sub", p.FindFirst("sub")!.Value, "query_user", u.Code)).ToArray());
        var forecast = await reader.ReadAsync(p, unit.Code, new(intent.Competitor, intent.Brand, intent.Market, intent.HorizonMonths.Value), ct);
        if (forecast.Outcome == LookupOutcome.AccessDenied)
            return await End("query_denied", Problem(ctx, 403, "query-denied", "Query access denied"));
        if (forecast.Outcome is LookupOutcome.AwaitingPublication or LookupOutcome.PredictFailed or LookupOutcome.RetiredBrand)
            return await End("predict_failed", Problem(ctx, 503, "forecast-unavailable", forecast.Outcome.ToString()));
        return Problem(ctx, 503, "delivery-unavailable", "Answer delivery unavailable");
    }
}
