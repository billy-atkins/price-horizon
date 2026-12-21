using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Authentication;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.ControlPlane;

// @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
// @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
// @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
// @app-spec specs/application/technical/identity-and-access.md § Writer identity
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
internal static class UnitApi
{
    internal static NpgsqlCommand Command(NpgsqlConnection db, string sql, params object[] args)
    {
        var cmd = db.CreateCommand();
        cmd.CommandText = sql;
        foreach (var arg in args) cmd.Parameters.AddWithValue(arg);
        return cmd;
    }

    private sealed class Invalid(string name) : Exception
    {
        public string Name => name;
    }

    private static string Text(JsonObject body, string name, int max = 120)
    {
        if (body[name] is not JsonValue v || !v.TryGetValue<string>(out var text) ||
            string.IsNullOrWhiteSpace(text) || text != text.Trim() || text.Length > max || text.Any(char.IsControl))
            throw new Invalid(name);
        return text;
    }

    private static void Only(JsonObject body, params string[] fields)
    {
        foreach (var (key, _) in body)
            if (!fields.Contains(key)) throw new Invalid(key);
    }

    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
    public static async Task<IResult> Handle(HttpContext ctx, NpgsqlDataSource source, RefreshAuthorization auth,
        InstallationVault vault, IConfiguration settings, CancellationToken ct)
    {
        ctx.Response.Headers.CacheControl = "no-store";
        var unit = ctx.Request.RouteValues["unit"] as string;
        var read = HttpMethods.IsGet(ctx.Request.Method);
        var request = ctx.Request;
        IResult Error(int status, string code, string title) => RefreshApi.Problem(ctx, status, code, title);
        IResult Denied() => Error(403, "access-denied", "Unit administration required");
        IResult Conflict() => Error(409, "configuration-conflict", "Reload the current unit and check for a conflicting change.");
        IResult Bad() => Error(400, "invalid-request", "Invalid unit request");
        if (!(await ctx.AuthenticateAsync()).Succeeded)
        {
            var missing = !request.Headers.ContainsKey("Authorization");
            ctx.Response.Headers.WWWAuthenticate = missing ? "Bearer" : "Bearer error=\"invalid_token\"";
            return Error(401, missing ? "unauthenticated" : "invalid-token", "Authentication required");
        }
        var groups = auth.Groups(ctx.User);
        if (groups.Length == 0) return Denied();
        var issuer = settings["CONTROL_ISSUER"]!;
        var subject = ctx.User.FindFirst("sub")!.Value;
        try
        {
            await using var db = await source.OpenConnectionAsync(ct);
            await using var tx = await db.BeginTransactionAsync(ct);
            await using var gate = Command(db, "SELECT pg_advisory_xact_lock_shared(18480,12)");
            await gate.ExecuteNonQueryAsync(ct);
            await using var grants = Command(db, """
                SELECT jsonb_build_object(
                  'registration',coalesce(bool_or(installation_permission='register_business_unit'),false),
                  'units',coalesce(jsonb_agg(DISTINCT u.code ORDER BY u.code) FILTER (WHERE u.code IS NOT NULL),'[]'))::text
                FROM control_plane.unit_claim_mapping m
                LEFT JOIN control_plane.business_unit u ON u.id=m.business_unit_id
                WHERE role='control_plane_admin' AND claim_value=ANY($1)
                """, (object)groups);
            var allowed = JsonNode.Parse((string)(await grants.ExecuteScalarAsync(ct))!)!;
            var units = allowed["units"]!.AsArray();
            if (unit == null ? !allowed["registration"]!.GetValue<bool>() && (!read || units.Count == 0)
                : !units.Any(n => n!.GetValue<string>() == unit)) return Denied();
            if (request.Query.Count != 0)
                return RefreshApi.Problem(ctx, 400, "invalid-request", "Unsupported query parameters",
                    request.Query.Keys.Select(name => new { code = "unsupported-parameter", source = new { parameter = name } }).ToArray());
            if (read && unit == null) return Results.Ok(allowed);
            if (read)
            {
                if (ctx.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true)
                    return Bad();
                var (_, revision, currentConfig) = await Current(db, unit!, ct);
                // A new installation can accept unit edits before the first worker migration.
                await using var ready = Command(db, "SELECT to_regclass('public.current_competitor') IS NOT NULL");
                if (await ready.ExecuteScalarAsync(ct) is true)
                {
                    await using var list = Command(db, """
                        SELECT ARRAY(SELECT competitor FROM current_competitor WHERE code=$1 ORDER BY competitor)
                        """, unit!);
                    currentConfig["competitors"] = JsonSerializer.SerializeToNode((string[])(await list.ExecuteScalarAsync(ct))!);
                }
                return Results.Ok(new { revision, config = currentConfig });
            }

            if (!request.HasJsonContentType() ||
                !Guid.TryParseExact(request.Headers["Idempotency-Key"].ToString(), "D", out var key) || key == Guid.Empty)
                return Bad();
            using var document = await JsonDocument.ParseAsync(request.Body, cancellationToken: ct);
            if (document.RootElement.ValueKind != JsonValueKind.Object) return Bad();
            var body = new JsonObject();
            foreach (var field in document.RootElement.EnumerateObject())
                if (!body.TryAdd(field.Name, JsonNode.Parse(field.Value.GetRawText()))) throw new Invalid(field.Name);
            var registration = unit == null;
            var action = registration ? "register" : Text(body, "action");
            if (registration)
            {
                Only(body, "code", "name");
                unit = Text(body, "code", 48);
                if (!Regex.IsMatch(unit, "^[a-z][a-z0-9-]*$")) throw new Invalid("code");
                Text(body, "name");
            }
            else if (action is "register" or "review") throw new Invalid("action");
            var secret = action is "enable" or "rotate" ? Text(body, "credential", 4096) : null;
            if (secret != null) body.Remove("credential");
            var category = registration ? "register" : secret != null ? "ScanTrack" : "configure";
            await using var serialize = Command(db,
                "SELECT pg_advisory_xact_lock(hashtextextended($1,801))", registration ? "registration" : unit!);
            await serialize.ExecuteNonQueryAsync(ct);
            await using (var replay = Command(db, """
                SELECT c.revision, c.request=$5::jsonb, c.snapshot->>'binding',u.code,c.snapshot->>'expires'
                FROM control_plane.unit_change c JOIN control_plane.business_unit u ON u.id=c.business_unit_id
                WHERE actor_issuer=$1 AND actor_subject=$2 AND category=$3 AND operation=$4
                  AND (category='register' OR u.code=$6)
                """, issuer, subject, category, key, body.ToJsonString(), unit!))
            await using (var row = await replay.ExecuteReaderAsync(ct))
            {
                if (await row.ReadAsync(ct))
                {
                    if (!row.GetBoolean(1)) return Conflict();
                    if (secret != null && !await vault.MatchesConnectorAsync(unit!, row.GetString(2), secret, ct))
                        return Conflict();
                    return Results.Ok(new { revision = row.GetGuid(0), code = row.GetString(3),
                        expires = row.IsDBNull(4) ? null : row.GetString(4) });
                }
            }

            int id;
            var next = Guid.NewGuid();
            JsonObject config;
            string before;
            if (registration)
            {
                await using var create = Command(db, """
                    INSERT INTO control_plane.business_unit
                      (code,name,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                    VALUES ($1,$2,$3,$4,$3,$4) RETURNING id
                    """, unit!, Text(body, "name"), issuer, subject);
                id = (int)(await create.ExecuteScalarAsync(ct))!;
                before = "null";
                config = new JsonObject { ["name"] = Text(body, "name") };
                await using var glossary = Command(db, """
                    INSERT INTO query_intake.glossary(business_unit_id,entities,measures)
                    VALUES ($1,'{}','{"effective price":["effective-price-per-unit"]}')
                    """, id);
                await glossary.ExecuteNonQueryAsync(ct);
            }
            else
            {
                var current = await Current(db, unit!, ct);
                id = current.Id;
                if (!Guid.TryParseExact(Text(body, "revision"), "D", out var expected)) throw new Invalid("revision");
                if (expected != current.Revision) return Conflict();
                config = current.Config;
                before = config.ToJsonString();
                if (!await Change(db, id, unit!, action, body, config, next, issuer, subject, vault, secret, ct))
                    return Conflict();
            }
            var edited = action switch
            {
                "rotate" or "enable" => "ScanTrack.credentials",
                "disable" => "ScanTrack.enabled",
                "label" or "materiality" => action + "." + Text(body,"field"),
                "rename" or "retire" => action + "." + Text(body,"competitor"),
                "alias" => "alias." + Text(body,"alias"),
                "geography" => "geography." + JsonSerializer.Serialize(new[] { Text(body,"source"), Text(body,"code") }),
                _ => action
            };
            object Value(JsonNode? data)
            {
                if (data == null || secret != null) return DBNull.Value;
                JsonNode? value = action switch
                {
                    "register" => JsonSerializer.SerializeToNode(new { code = unit, name = data["name"] }),
                    "stablePrice" => data["settings"]?["DeadZone"],
                    "label" => data["settings"]?["PositionLabels"]?[Text(body,"field")],
                    "materiality" => data["settings"]?["Materiality"]?[Text(body,"field")],
                    "rename" => data["names"]?[Text(body,"competitor")] ?? JsonValue.Create(Text(body,"competitor")),
                    "retire" => data["retired"]?[Text(body,"competitor")] ?? JsonValue.Create(false),
                    "alias" => data["aliases"]?[Text(body,"alias")],
                    "geography" => data["geographies"]?[edited["geography.".Length..]],
                    "diagnostics" => data["expires"] == null ? null : JsonSerializer.SerializeToNode(new
                        { detail = data["detail"], activated = data["activated"], expires = data["expires"] }),
                    "disable" => data["enabled"],
                    _ => null
                };
                return (object?)value?.ToJsonString() ?? DBNull.Value;
            }
            await using var record = Command(db, """
                INSERT INTO control_plane.unit_change(revision,business_unit_id,operation,actor_issuer,actor_subject,
                    category,request,previous_value,new_value,created_by_issuer,created_by_subject,changed_field,snapshot)
                VALUES ($1,$2,$3,$4,$5,$6,$7::jsonb,$8::jsonb,$9::jsonb,$4,$5,$10,$11::jsonb)
                """, next,id,key,issuer,subject,category,body.ToJsonString(),Value(JsonNode.Parse(before)),Value(config),
                edited,config.ToJsonString());
            await record.ExecuteNonQueryAsync(ct);
            await tx.CommitAsync(ct);
            return Results.Ok(new { revision = next, code = unit, expires = config["expires"] });
        }
        catch (Invalid error)
        {
            return RefreshApi.Problem(ctx, 400, "invalid-request", "Invalid unit request",
                new[] { new { code = "invalid-value", source = new { pointer = "/" + error.Name.Replace("~", "~0").Replace("/", "~1") } } });
        }
        catch (JsonException) { return Bad(); }
        catch (BadHttpRequestException) { return Bad(); }
        catch (PostgresException e) when (e.SqlState == PostgresErrorCodes.UniqueViolation) { return Conflict(); }
        catch (Exception e) when (e is HttpRequestException or NpgsqlException or InvalidDataException or TimeoutException or OperationCanceledException)
        {
            ct.ThrowIfCancellationRequested();
            return Error(503, "dependency-unavailable", "Unit configuration unavailable");
        }
    }

    private static async Task<(int Id, Guid Revision, JsonObject Config)> Current(NpgsqlConnection db, string unit, CancellationToken ct)
    {
        await using var cmd = Command(db, """
            SELECT u.id, coalesce(c.revision,u.resource_id), coalesce(c.config,'{}') ||
                jsonb_build_object('name',u.name,'effectiveDetail',l.threshold,'terms',g.measures,
                    'settings',coalesce(s.settings,'{}'))
            FROM control_plane.business_unit u
            LEFT JOIN control_plane.unit_configuration c ON c.code=u.code
            JOIN control_plane.unit_logging l ON l.code=u.code
            LEFT JOIN query_intake.glossary g ON g.business_unit_id=u.id
            LEFT JOIN query_intake.current_settings s ON s.code=u.code WHERE u.code=$1
            """,unit);
        await using var row = await cmd.ExecuteReaderAsync(ct);
        await row.ReadAsync(ct);
        return (row.GetInt32(0), row.GetGuid(1), JsonNode.Parse(row.GetString(2))!.AsObject());
    }

    // @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    private static async Task<bool> Change(NpgsqlConnection db, int id, string unit, string action,
        JsonObject body, JsonObject config, Guid next, string issuer, string subject, InstallationVault vault,
        string? secret, CancellationToken ct)
    {
        void Fields(params string[] names) => Only(body, ["action","revision",..names]);
        decimal Amount(decimal max)
        {
            if (body["value"] is not JsonValue v || !v.TryGetValue<decimal>(out var d) || d < 0 || d > max)
                throw new Invalid("value");
            return d;
        }
        switch (action)
        {
            case "stablePrice":
            case "label":
            case "materiality":
                var settings = config["settings"]!.AsObject();
                if (action == "stablePrice")
                {
                    Fields("value");
                    settings["DeadZone"] = Amount(1);
                }
                else
                {
                    Fields("field","value");
                    var field = Text(body, "field");
                    if (action == "label")
                    {
                        if (field is not ("Hold" or "Match" or "Close the Gap" or "Diverge")) throw new Invalid("field");
                        (settings["PositionLabels"] ??= new JsonObject())[field] = Text(body, "value");
                    }
                    else
                    {
                        if (field is not ("share" or "relative_price_index" or "price_gap" or "volume" or "category_growth" or "revenue" or "margin"))
                            throw new Invalid("field");
                        (settings["Materiality"] ??= new JsonObject())[field] = Amount(field is "share" or "relative_price_index" ? 2 : .02m);
                    }
                }
                break;
            case "alias":
                Fields("term","alias");
                var term = Text(body, "term");
                var alias = Text(body, "alias");
                var terms = config["terms"]!.AsObject();
                if (terms[term] == null || config["aliases"]?[term] != null) throw new Invalid("term");
                if (terms.Any(p => p.Key.Equals(alias,StringComparison.OrdinalIgnoreCase))) return false;
                terms[alias] = terms[term]!.DeepClone();
                (config["aliases"] ??= new JsonObject())[alias] = term;
                await using (var save = Command(db, "UPDATE query_intake.glossary SET measures=$2::jsonb WHERE business_unit_id=$1",
                    id,terms.ToJsonString())) await save.ExecuteNonQueryAsync(ct);
                break;
            case "rename":
            case "retire":
                Fields(action == "rename" ? ["competitor","name"] : ["competitor"]);
                var competitor = Text(body,"competitor");
                await using (var known = Command(db,"SELECT EXISTS(SELECT FROM current_competitor WHERE code=$1 AND competitor=$2)",unit,competitor))
                    if (await known.ExecuteScalarAsync(ct) is not true) throw new Invalid("competitor");
                if (action == "retire")
                {
                    (config["retired"] ??= new JsonObject())[competitor] = true;
                    config["membershipVersion"] = next.ToString();
                }
                else
                {
                    var name = Text(body,"name");
                    var names = (config["names"] ??= new JsonObject()).AsObject();
                    if (names.Any(x => x.Key != competitor && name.Equals(x.Value!.GetValue<string>(),StringComparison.OrdinalIgnoreCase)))
                        return false;
                    await using var collision = Command(db, """
                        SELECT EXISTS (SELECT FROM query_intake.glossary g, unnest(g.entities) e
                          WHERE business_unit_id=$1 AND lower(e)=lower($2) AND e<>$3)
                        """, id,name,competitor);
                    if (await collision.ExecuteScalarAsync(ct) is true) return false;
                    if ((names[competitor]?.GetValue<string>() ?? competitor) == name) return false;
                    names[competitor] = name;
                    config["settings"]!["CompetitorNames"] = names.DeepClone();
                }
                break;
            case "geography":
                Fields("source","code","market");
                var market = Text(body,"market");
                var lookup = JsonSerializer.Serialize(new[] {Text(body,"source"),Text(body,"code")});
                await using (var mapping = Command(db, """
                    INSERT INTO source_mapping(unit_code,lookup,market,created_by_issuer,created_by_subject)
                    SELECT $1,$2,$3,$4,$5 WHERE EXISTS (
                        SELECT FROM source_geography_evidence WHERE unit_code=$1 AND canonical ? $3)
                    AND NOT EXISTS (SELECT FROM source_geography_evidence WHERE unit_code=$1 AND
                        (lookup=$2 AND target IS NOT NULL AND target<>$3 OR
                         canonical ? ($2::jsonb->>1) AND $2::jsonb->>1<>$3))
                    ON CONFLICT DO NOTHING
                    """,unit,lookup,market,issuer,subject))
                    if (await mapping.ExecuteNonQueryAsync(ct) != 1)
                    {
                        await using var existing = Command(db,
                            "SELECT market FROM source_mapping WHERE unit_code=$1 AND lookup=$2",unit,lookup);
                        if ((string?)await existing.ExecuteScalarAsync(ct) != market) return false;
                    }
                (config["geographies"] ??= new JsonObject())[lookup] = market;
                break;
            case "diagnostics":
                Fields("detail");
                var level = Text(body,"detail");
                if (level is not ("debug" or "trace")) throw new Invalid("detail");
                var now = DateTime.UtcNow;
                config["detail"] = level;
                config["activated"] = now.ToString("O");
                config["expires"] = now.AddMinutes(30).ToString("O");
                break;
            case "enable":
            case "rotate":
            case "disable":
                Fields("connector");
                if (Text(body,"connector") != "ScanTrack") throw new Invalid("connector");
                var active = config["enabled"]?.GetValue<bool>() == true;
                if (active == (action == "enable")) return false;
                if (secret != null)
                {
                    if (!await PriceHorizon.Materialization.SyntheticScanTrack.Accepts(vault,unit,secret,ct))
                        throw new Invalid("credential");
                    config["binding"] = await vault.StageConnectorAsync(unit,secret,ct);
                }
                config["enabled"] = action != "disable";
                break;
            default: throw new Invalid("action");
        }
        if (action is "stablePrice" or "materiality" or "label" or "rename")
        {
            var updated = config["settings"]!.AsObject();
            updated["Version"] = next.ToString();
            await using var save = Command(db, """
                INSERT INTO query_intake.unit_settings(business_unit_id,settings,created_by_issuer,created_by_subject)
                VALUES($1,$2::jsonb,$3,$4)
                """,id,updated.ToJsonString(),issuer,subject);
            await save.ExecuteNonQueryAsync(ct);
        }
        config.Remove("effectiveDetail");
        return true;
    }
}
