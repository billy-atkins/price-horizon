using System.Text.Json;
using Microsoft.AspNetCore.Authentication;
using Npgsql;
using NpgsqlTypes;

namespace PriceHorizon.ControlPlane;

internal static class IdentityApi
{
    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Successful response
    public static async Task<IResult> Handle(HttpContext context, NpgsqlDataSource database,
        IConfiguration settings, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        var request = context.Request;
        IResult Problem(int status, string code, string title) => RefreshApi.Problem(context, status, code, title);
        IResult Denied() => Problem(403, "access-denied", "Identity administration required");
        IResult Invalid() => Problem(400, "invalid-request", "Invalid mapping change");
        if (!(await context.AuthenticateAsync()).Succeeded)
        {
            var missing = !request.Headers.ContainsKey("Authorization");
            context.Response.Headers.WWWAuthenticate = missing ? "Bearer" : "Bearer error=\"invalid_token\"";
            return Problem(401, missing ? "unauthenticated" : "invalid-token", "Authentication required");
        }

        var user = context.User;
        var subject = user.FindFirst("sub")?.Value;
        var client = user.FindFirst("azp")?.Value;
        if (!user.HasClaim("typ", "Bearer") || string.IsNullOrWhiteSpace(subject) ||
            string.IsNullOrEmpty(client) || client != settings["CONTROL_WEB_CLIENT"] && client != settings["CONTROL_PERSON_CLIENT"])
            return Denied();
        var groups = user.FindAll(settings["CONTROL_GROUP_CLAIM"]!).Select(c => c.Value).ToArray();
        try
        {
            await using var check = database.CreateCommand("""
                SELECT EXISTS (SELECT FROM control_plane.unit_claim_mapping
                    WHERE role='identity_admin' AND business_unit_id IS NULL AND claim_value=ANY($1))
                """);
            check.Parameters.AddWithValue(groups);
            if (await check.ExecuteScalarAsync(ct) is not true) return Denied();
            if (request.Query.Count > 0)
                return RefreshApi.Problem(context, 400, "invalid-request", "Query parameters are unsupported",
                    request.Query.Keys.Select(parameter => new { code = "unsupported-parameter", source = new { parameter } }));
            if (HttpMethods.IsGet(request.Method))
            {
                if (context.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true)
                    return Invalid();
                await using var read = database.CreateCommand("""
                    SELECT jsonb_build_object('revision',revision,
                        'businessUnits',(SELECT COALESCE(jsonb_agg(code ORDER BY code), '[]'::jsonb) FROM control_plane.business_unit),
                        'mappings',(SELECT jsonb_agg(jsonb_build_object('resourceId',m.resource_id,
                            'claimValue',m.claim_value,'role',m.role,'businessUnit',b.code,
                            'installationPermission',m.installation_permission) ORDER BY m.claim_value,m.role,m.id)
                            FROM control_plane.unit_claim_mapping m
                            LEFT JOIN control_plane.business_unit b ON b.id=m.business_unit_id))::text
                    FROM control_plane.mapping_revision WHERE EXISTS
                        (SELECT FROM control_plane.unit_claim_mapping WHERE role='identity_admin'
                            AND business_unit_id IS NULL AND claim_value=ANY($1))
                    """);
                read.Parameters.AddWithValue(groups);
                return await read.ExecuteScalarAsync(ct) is string response
                    ? Results.Content(response, "application/json") : Denied();
            }

            if (!request.HasJsonContentType() ||
                !Guid.TryParseExact(request.Headers["Idempotency-Key"].ToString(), "D", out var key) || key == Guid.Empty)
                return Invalid();
            var body = await request.ReadFromJsonAsync<JsonElement>(ct);
            if (InvalidField(body) is { } field)
                return RefreshApi.Problem(context, 400, "invalid-request", "Invalid mapping change",
                    new[] { new { code = "invalid-value", source = new { pointer = field } } });
            await using var edit = database.CreateCommand("SELECT control_plane.edit_mapping($1,$2,$3,$4,$5)");
            edit.Parameters.AddWithValue(settings["CONTROL_ISSUER"]!);
            edit.Parameters.AddWithValue(subject);
            edit.Parameters.AddWithValue(groups);
            edit.Parameters.AddWithValue(key);
            edit.Parameters.AddWithValue(NpgsqlDbType.Jsonb, body.GetRawText());
            return await edit.ExecuteScalarAsync(ct) switch
            {
                "denied" => Denied(),
                "conflict" => Conflict(context),
                "invalid" => RefreshApi.Problem(context, 422, "invalid-unit", "Select an existing business unit",
                    new[] { new { code = "invalid-unit", source = new { pointer = "/businessUnit" } } }),
                string revision => Results.Ok(new { revision }),
                _ => throw new InvalidOperationException("Missing mapping result.")
            };
        }
        catch (JsonException) { return Invalid(); }
        catch (BadHttpRequestException) { return Invalid(); }
        catch (PostgresException e) when (e.SqlState == PostgresErrorCodes.UniqueViolation &&
            e.TableName == "unit_claim_mapping")
        { return Conflict(context); }
        catch (Exception e) when (e is NpgsqlException or TimeoutException)
        {
            ct.ThrowIfCancellationRequested();
            return Problem(503, "dependency-unavailable", "Identity configuration unavailable");
        }
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
    private static IResult Conflict(HttpContext context) =>
        RefreshApi.Problem(context, 409, "mapping-conflict", "Reload the current grants and check for a duplicate or changed mapping");

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    private static string? InvalidField(JsonElement body)
    {
        if (body.ValueKind != JsonValueKind.Object) return "";
        var values = new Dictionary<string, string>();
        foreach (var p in body.EnumerateObject())
        {
            if (p.Name is not ("action" or "revision" or "resourceId" or "claimValue" or "role" or "businessUnit" or "installationPermission") ||
                p.Value.ValueKind != JsonValueKind.String || !values.TryAdd(p.Name, p.Value.GetString()!))
                return "/" + p.Name.Replace("~", "~0").Replace("/", "~1");
        }
        string? Field(string name) => values.GetValueOrDefault(name);
        if (!Guid.TryParseExact(Field("revision"), "D", out _)) return "/revision";
        var action = Field("action");
        if (action is not ("grant" or "correct" or "withdraw")) return "/action";
        if (action == "grant" ? values.ContainsKey("resourceId") : !Guid.TryParseExact(Field("resourceId"), "D", out _))
            return "/resourceId";
        if (action == "withdraw")
        {
            foreach (var name in values.Keys)
                if (name is not ("action" or "revision" or "resourceId")) return "/" + name;
            return null;
        }
        var claim = Field("claimValue");
        if (string.IsNullOrWhiteSpace(claim) || claim.Length > 256 || claim.Trim() != claim || claim.Any(char.IsControl))
            return "/claimValue";
        var unit = Field("businessUnit");
        var permission = Field("installationPermission");
        if (unit != null && (string.IsNullOrWhiteSpace(unit) || unit.Any(char.IsControl))) return "/businessUnit";
        return Field("role") switch
        {
            "control_plane_admin" when unit == null && permission == "register_business_unit" => null,
            "query_user" or "control_plane_admin" when permission != null => "/installationPermission",
            "query_user" or "control_plane_admin" => unit == null ? "/businessUnit" : null,
            "identity_admin" or "platform_admin" when unit != null => "/businessUnit",
            "identity_admin" or "platform_admin" => permission == null ? null : "/installationPermission",
            _ => "/role"
        };
    }
}
