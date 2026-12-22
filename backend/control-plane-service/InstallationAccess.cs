using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.ControlPlane;

// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
// @app-spec specs/application/technical/identity-and-access.md § Platform admin access
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/secrets-management.md § Secrets management
internal sealed class InstallationAccess(NpgsqlDataSource database, IConfiguration settings, HttpClient provider,
    InstallationVault control, InstallationVault emergency)
{
    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public async Task<IResult> Routing(HttpContext context, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        if (!Person(context, allowWeb: true))
            return context.User.Identity?.IsAuthenticated == true || Bearer(context).StartsWith(Prefix, StringComparison.Ordinal)
                ? Deny(context) : Challenge(context);
        await using var grant = database.CreateCommand("""
            SELECT EXISTS (SELECT FROM control_plane.unit_claim_mapping
                WHERE role='control_plane_admin' AND business_unit_id IS NOT NULL AND claim_value=ANY($1))
            """);
        grant.Parameters.AddWithValue(context.User.FindAll(settings["CONTROL_GROUP_CLAIM"]!).Select(x => x.Value).ToArray());
        if (await grant.ExecuteScalarAsync(ct) is not true) return Deny(context);
        if (await InvalidRequest(context, false, false, ct) is { } invalid) return invalid;
        await using var inspect = database.CreateCommand("""
            SELECT CASE WHEN air_gapped OR $1 THEN ARRAY[]::text[]
                ELSE ARRAY(SELECT route->>'kind' FROM jsonb_array_elements(routes) route ORDER BY 1) END
            FROM control_plane.routing_source
            """);
        inspect.Parameters.AddWithValue(!bool.TryParse(settings["ROUTING_AIR_GAPPED"], out var isolated) || isolated);
        return await inspect.ExecuteScalarAsync(ct) is string[] kinds
            ? Results.Ok(new { permittedKinds = kinds })
            : RefreshApi.Problem(context, 503, "dependency-unavailable", "Routing unavailable");
    }

    private const string Prefix = "phs_";

    private static IResult Deny(HttpContext context) =>
        RefreshApi.Problem(context, 403, "access-denied", "Installation access denied");

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    private static IResult Challenge(HttpContext context)
    {
        context.Response.Headers.WWWAuthenticate = context.Request.Headers.ContainsKey("Authorization")
            ? "Bearer error=\"invalid_token\"" : "Bearer";
        return RefreshApi.Problem(context, 401, context.Request.Headers.ContainsKey("Authorization") ? "invalid-token" : "unauthenticated", "Authentication required");
    }

    private static string Bearer(HttpContext context) =>
        AuthenticationHeaderValue.TryParse(context.Request.Headers.Authorization, out var value) &&
        value.Scheme.Equals("Bearer", StringComparison.OrdinalIgnoreCase) ? value.Parameter ?? "" : "";

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    private bool Person(HttpContext context, bool allowWeb = false) =>
        context.User.Identity?.IsAuthenticated == true && context.User.HasClaim("typ", "Bearer") &&
        (context.User.HasClaim("azp", settings["CONTROL_PERSON_CLIENT"]!) ||
         allowWeb && context.User.HasClaim("azp", settings["CONTROL_WEB_CLIENT"]!)) &&
        !string.IsNullOrWhiteSpace(context.User.FindFirst("sub")?.Value);

    // Only a transport outage at the configured provider permits local authentication.
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private async Task<(string Issuer, string Subject, bool Local)?> Authenticate(HttpContext context, CancellationToken ct)
    {
        var secret = await control.ReadAsync("identity", ct);
        var token = Bearer(context);
        try
        {
            using var fields = new FormUrlEncodedContent(new Dictionary<string,string>
            {
                ["token"] = token.Length > 0 ? token : "no-token",
                ["client_id"] = settings["CONTROL_PERSON_CLIENT"]!,
                ["client_secret"] = secret
            });
            using var response = await provider.PostAsync("", fields, ct);
            if (!response.IsSuccessStatusCode || !Person(context)) return null;
            var check = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            var subject = context.User.FindFirst("sub")!.Value;
            if (!check.GetProperty("active").GetBoolean() || check.GetProperty("sub").GetString() != subject) return null;
            return (settings["CONTROL_ISSUER"]!, subject, false);
        }
        catch (HttpRequestException error) when (error.HttpRequestError is HttpRequestError.ConnectionError or HttpRequestError.NameResolutionError) { }
        catch (OperationCanceledException) when (!ct.IsCancellationRequested) { }

        if (!context.Request.HasJsonContentType()) return null;
        var input = await ReadLogin(context, ct);
        if (input?.Operator != "local-support" || string.IsNullOrWhiteSpace(input.Credential)) return null;
        var expected = await emergency.ReadAsync(input.Operator, ct);
        if (!CryptographicOperations.FixedTimeEquals(Encoding.UTF8.GetBytes(expected), Encoding.UTF8.GetBytes(input.Credential))) return null;
        return ("installation-local", input.Operator, true);
    }

    private sealed record EmergencyLogin(string Operator, string Credential);

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private static async Task<EmergencyLogin?> ReadLogin(HttpContext context, CancellationToken ct)
    {
        if (!context.Request.HasJsonContentType()) return null;
        try
        {
            var body = await context.Request.ReadFromJsonAsync<JsonElement>(ct);
            if (body.ValueKind != JsonValueKind.Object) throw new BadHttpRequestException("Expected an object.");
            var invalid = new[] { "operator", "credential" }.Where(name =>
                !body.TryGetProperty(name, out var value) || value.ValueKind != JsonValueKind.String).ToArray();
            if (invalid.Length != 0)
            {
                var error = new BadHttpRequestException("Invalid sign-in fields.");
                error.Data["errors"] = invalid.Select(name => new { code = "invalid-member", source = new { pointer = "/" + name } }).ToArray();
                throw error;
            }
            return new EmergencyLogin(body.GetProperty("operator").GetString()!, body.GetProperty("credential").GetString()!);
        }
        catch (JsonException) { throw new BadHttpRequestException("Invalid sign-in JSON."); }
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private static async Task<IResult?> InvalidRequest(HttpContext context, bool signIn, bool local, CancellationToken ct)
    {
        if (!local && context.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true)
        {
            if (!signIn || await ReadLogin(context, ct) is not { Operator: not null, Credential: not null })
                return RefreshApi.Problem(context, 400, "invalid-request", "Invalid request body");
        }
        if (context.Request.Query.Count != 0)
            return RefreshApi.Problem(context, 400, "invalid-request", "Query parameters are unsupported",
                context.Request.Query.Keys.Select(name => new { code = "unsupported-parameter", source = new { parameter = name } }));
        return null;
    }

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public async Task<IResult> SignIn(HttpContext context, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        (string Issuer, string Subject, bool Local)? actor;
        try { actor = await Authenticate(context, ct); }
        catch (BadHttpRequestException error)
        {
            return RefreshApi.Problem(context, 400, "invalid-request", "Invalid sign-in request", error.Data["errors"]);
        }
        if (actor is null) return Deny(context);
        var (issuer, subject, local) = actor.Value;
        var token = Prefix + Convert.ToHexString(RandomNumberGenerator.GetBytes(32));
        await using var db = await database.OpenConnectionAsync(ct);
        await using var tx = await db.BeginTransactionAsync(ct);
        await using var gate = new NpgsqlCommand("SELECT pg_advisory_xact_lock_shared(18480,12)", db, tx);
        await gate.ExecuteNonQueryAsync(ct);
        await using var issue = new NpgsqlCommand("""
            WITH issued AS (
                INSERT INTO control_plane.support_session(digest, generation, issuer, subject, expires_at, platform_grants)
                SELECT $1, generation, $2, $3, clock_timestamp() + interval '15 minutes', grants.ids
                FROM control_plane.support_permission
                CROSS JOIN (SELECT ARRAY(SELECT resource_id FROM control_plane.unit_claim_mapping
                    WHERE NOT $4 AND role='platform_admin' AND business_unit_id IS NULL
                    AND claim_value=ANY($5)) AS ids) grants
                WHERE enabled AND generation IS NOT NULL AND ($4 OR cardinality(grants.ids)>0)
                RETURNING issuer, subject, generation
            )
            INSERT INTO control_plane.support_audit(issuer,subject,generation,action_type,created_by_issuer,created_by_subject)
            SELECT issuer,subject,generation,'diagnostic support session',issuer,subject FROM issued RETURNING generation
            """, db, tx);
        issue.Parameters.AddWithValue(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
        issue.Parameters.AddWithValue(issuer);
        issue.Parameters.AddWithValue(subject);
        issue.Parameters.AddWithValue(local);
        issue.Parameters.AddWithValue(context.User.FindAll(settings["CONTROL_GROUP_CLAIM"]!).Select(x => x.Value).ToArray());
        if (await issue.ExecuteScalarAsync(ct) is not long generation) return Deny(context);
        try
        {
            if (await InvalidRequest(context, true, local, ct) is { } invalid) return invalid;
        }
        catch (BadHttpRequestException error)
        {
            return RefreshApi.Problem(context, 400, "invalid-request", "Invalid sign-in request", error.Data["errors"]);
        }
        await tx.CommitAsync(ct);
        context.Items["diagnostic-actor"] = (issuer, subject);
        return Results.Ok(new { accessToken = token, generation, expiresIn = 900 });
    }

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public async Task<IResult> Versions(HttpContext context, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        var token = Bearer(context);
        var support = token.StartsWith(Prefix, StringComparison.Ordinal);
        if (!support && !Person(context, allowWeb: true))
            return context.User.Identity?.IsAuthenticated == true ? Deny(context) : Challenge(context);
        await using var db = await database.OpenConnectionAsync(ct);
        // A withdrawal waits for a response already being delivered. Once withdrawn, no later read can cross this gate.
        await using var gate = new NpgsqlCommand("SELECT pg_advisory_lock_shared(18480,12)", db);
        await gate.ExecuteNonQueryAsync(ct);
        try
        {
            if (support)
            {
                await using var live = new NpgsqlCommand("""
                    SELECT EXISTS (SELECT FROM control_plane.support_session
                        WHERE digest=$1 AND expires_at>clock_timestamp())
                    """, db);
                live.Parameters.AddWithValue(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
                if (await live.ExecuteScalarAsync(ct) is not true) return Challenge(context);
            }
            await using var tx = await db.BeginTransactionAsync(ct);
            await using var read = new NpgsqlCommand(support ? """
                WITH audited AS (
                    INSERT INTO control_plane.support_audit(issuer,subject,generation,action_type,created_by_issuer,created_by_subject)
                    SELECT s.issuer,s.subject,s.generation,'pinned_versions_viewed',s.issuer,s.subject
                    FROM control_plane.support_session s JOIN control_plane.support_permission p USING (generation)
                    WHERE p.enabled AND s.digest=$1 AND s.expires_at>clock_timestamp()
                      AND (cardinality(s.platform_grants)=0 OR EXISTS (SELECT FROM control_plane.unit_claim_mapping m
                          WHERE m.role='platform_admin' AND m.business_unit_id IS NULL AND m.resource_id=ANY(s.platform_grants)))
                      AND EXISTS (SELECT FROM control_plane.installed_versions)
                    RETURNING id
                )
                SELECT jsonb_build_object('applicationVersion',application_version,'models',jsonb_build_object('interpreter',$2::text) || models)::text
                , s.issuer, s.subject
                FROM control_plane.installed_versions CROSS JOIN control_plane.support_session s
                WHERE s.digest=$1 AND EXISTS (SELECT FROM audited)
                """ : """
                SELECT jsonb_build_object('applicationVersion',application_version,'models',jsonb_build_object('interpreter',$2::text) || models)::text
                FROM control_plane.installed_versions WHERE EXISTS (
                    SELECT FROM control_plane.unit_claim_mapping WHERE role='control_plane_admin' AND business_unit_id IS NOT NULL AND claim_value=ANY($1))
                """, db, tx);
            if (support) read.Parameters.AddWithValue(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
            else read.Parameters.AddWithValue(context.User.FindAll(settings["CONTROL_GROUP_CLAIM"]!).Select(x => x.Value).ToArray());
            read.Parameters.AddWithValue(settings["INTERPRETER_MODEL"] ?? throw new InvalidOperationException("Missing interpreter pin."));
            await using var rows = await read.ExecuteReaderAsync(ct);
            if (!await rows.ReadAsync(ct)) return Deny(context);
            var versions = rows.GetString(0);
            if (support) context.Items["diagnostic-actor"] = (rows.GetString(1), rows.GetString(2));
            await rows.CloseAsync();
            if (await InvalidRequest(context, false, false, ct) is { } invalid) return invalid;
            await tx.CommitAsync(ct);
            context.Response.ContentType = "application/json";
            await context.Response.WriteAsync(versions, ct);
            return Results.Empty;
        }
        finally
        {
            await using var unlock = new NpgsqlCommand("SELECT pg_advisory_unlock_shared(18480,12)", db);
            await unlock.ExecuteNonQueryAsync(CancellationToken.None);
        }
    }
}
