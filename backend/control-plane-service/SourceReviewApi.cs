using System.Text.Json;
using System.Text.Json.Nodes;
using Microsoft.AspNetCore.Authentication;
using Npgsql;
using PriceHorizon.Materialization;

namespace PriceHorizon.ControlPlane;

// @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
// @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
// @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
// @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
internal static class SourceReviewApi
{
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
    // @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    public static async Task<IResult> Handle(string unit, HttpContext context, RefreshAuthorization access,
        NpgsqlDataSource source, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        if (!(await context.AuthenticateAsync()).Succeeded)
        {
            var missing = !context.Request.Headers.ContainsKey("Authorization");
            context.Response.Headers.WWWAuthenticate = missing ? "Bearer" : "Bearer error=\"invalid_token\"";
            return RefreshApi.Problem(context, 401, missing ? "unauthenticated" : "invalid-token", "Authentication required");
        }
        try
        {
            await using var db = await source.OpenConnectionAsync(ct);
            await using var tx = await db.BeginTransactionAsync(ct);
            await using var grants = new NpgsqlCommand("SELECT pg_advisory_xact_lock_shared(18480,12)", db, tx);
            await grants.ExecuteNonQueryAsync(ct);
            if (!await access.PermitsAsync(context.User, unit, source, ct))
                return RefreshApi.Problem(context, 403, "access-denied", "Unit administration required");
            if (context.Request.Query.Count != 0) return Invalid(context);
            if (HttpMethods.IsGet(context.Request.Method))
            {
                if (context.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true)
                    return Invalid(context);
                await using var list = new NpgsqlCommand("""
                    SELECT r.resource_id,r.kind,r.state,
                        CASE WHEN r.kind='product' THEN r.evidence || coalesce(c.payload,'{}')
                        WHEN r.kind='extraction' THEN r.evidence || jsonb_build_object('references',ARRAY(
                            SELECT s.reference FROM source_signal s WHERE s.unit_code=r.unit_code
                            AND s.payload->>'Entity'=r.evidence->>'Competitor'
                            AND s.payload->>'Market'=r.evidence->>'Market'
                            AND ((s.payload->>'PortfolioWide')::boolean OR (s.payload->'Brands') ? (r.evidence->>'Brand'))
                            AND (coalesce(r.evidence#>>'{fact,Type}','')='' OR s.payload->>'EventType'=r.evidence#>>'{fact,Type}')
                            ORDER BY s.reference))
                        ELSE r.evidence END, r.decision
                    FROM source_review r LEFT JOIN review_catalog c
                        ON r.kind='product' AND c.unit_code=r.unit_code AND c.evidence_key=r.evidence_key
                    WHERE r.unit_code=$1 ORDER BY r.id
                    """, db, tx);
                list.Parameters.AddWithValue(unit);
                var items = new List<object>();
                await using var reader = await list.ExecuteReaderAsync(ct);
                while (await reader.ReadAsync(ct))
                    items.Add(new { resourceId = reader.GetGuid(0), kind = reader.GetString(1), state = reader.GetString(2),
                        evidence = Project(reader.GetFieldValue<JsonElement>(3)),
                        decision = reader.IsDBNull(4) ? (JsonElement?)null : reader.GetFieldValue<JsonElement>(4) });
                return Results.Ok(items);
            }
            if (!Guid.TryParse(context.Request.RouteValues["id"]?.ToString(), out var id) ||
                !context.Request.HasJsonContentType()) return Invalid(context);
            var request = await context.Request.ReadFromJsonAsync<JsonElement>(ct);
            if (request.ValueKind != JsonValueKind.Object ||
                request.EnumerateObject().Any(x => x.Name is not ("state" or "target") || x.Value.ValueKind != JsonValueKind.String) ||
                request.EnumerateObject().Select(p => p.Name).Distinct().Count() != request.EnumerateObject().Count() ||
                !request.TryGetProperty("state", out var action)) return Invalid(context);
            var state = action.GetString()!;
            var target = request.TryGetProperty("target", out var t) ? t.GetString() : null;
            if (state is not ("under_review" or "dismissed" or "resolved") ||
                (state == "resolved" ? string.IsNullOrWhiteSpace(target) : target != null)) return Invalid(context);

            var issuer = context.User.FindFirst("iss")!.Value;
            var subject = context.User.FindFirst("sub")!.Value;
            await using var gate = new NpgsqlCommand("SELECT pg_advisory_xact_lock(hashtextextended($1,801))", db, tx);
            gate.Parameters.AddWithValue(unit);
            await gate.ExecuteNonQueryAsync(ct);
            await using var get = new NpgsqlCommand("""
                SELECT kind,state,evidence,decision->>'target' FROM source_review
                WHERE unit_code=$1 AND resource_id=$2 FOR UPDATE
                """, db, tx);
            get.Parameters.AddWithValue(unit);
            get.Parameters.AddWithValue(id);
            string kind, current;
            JsonElement evidence;
            await using (var row = await get.ExecuteReaderAsync(ct))
            {
                if (!await row.ReadAsync(ct)) return RefreshApi.Problem(context, 404, "not-found", "Unknown review item");
                kind = row.GetString(0);
                current = row.GetString(1);
                evidence = row.GetFieldValue<JsonElement>(2);
                if (current == state && (row.IsDBNull(3) ? null : row.GetString(3)) == target) return Results.NoContent();
            }
            if (current != (state == "under_review" ? "flagged" : "under_review")) return Conflict(context);
            if (target != null)
            {
                if (kind == "extraction" && target == "confirm")
                {
                    if (!evidence.GetProperty("confirmable").GetBoolean()) return Conflict(context);
                }
                else if (kind == "extraction" && target.StartsWith("note:", StringComparison.Ordinal))
                {
                    if (!evidence.TryGetProperty("currency", out var currency) ||
                        SourcePreparation.AnalystNote(target, evidence.GetProperty("fact").Deserialize<ExtractedEvent>()!,
                            currency.GetString(), unit, "analyst-note-" + id.ToString("N"), DateOnly.FromDateTime(DateTime.UtcNow),
                            evidence.GetProperty("brands").Deserialize<string[]>()!,
                            evidence.GetProperty("competitors").Deserialize<string[]>()!,
                            evidence.GetProperty("markets").Deserialize<string[]>()!) == null) return Conflict(context);
                }
                else if (kind == "extraction")
                {
                    await using var cited = new NpgsqlCommand("""
                        SELECT EXISTS (SELECT FROM source_signal WHERE unit_code=$1 AND reference=$2
                        AND payload->>'Entity'=$3 AND payload->>'Market'=$4
                        AND ((payload->>'PortfolioWide')::boolean OR (payload->'Brands') ? $5)
                        AND ($6 = '' OR payload->>'EventType'=$6))
                        """, db, tx);
                    cited.Parameters.AddWithValue(unit);
                    cited.Parameters.AddWithValue(target);
                    foreach (var field in new[] { "Competitor", "Market", "Brand" })
                        cited.Parameters.AddWithValue(evidence.GetProperty(field).GetString()!);
                    cited.Parameters.AddWithValue(evidence.GetProperty("fact").GetProperty("Type").GetString() ?? "");
                    if (await cited.ExecuteScalarAsync(ct) is not true) return Conflict(context);
                }
                else if (!evidence.GetProperty("targets").EnumerateArray().Any(v => v.GetString() == target))
                    return Conflict(context);
                if (kind == "geography")
                {
                    var lookup = evidence.GetProperty("lookup").GetString()!;
                    await using var conflict = new NpgsqlCommand("""
                        SELECT EXISTS (SELECT FROM source_geography_evidence WHERE unit_code=$1 AND
                            (lookup=$2 AND target IS NOT NULL AND target<>$3 OR
                             canonical ? ($2::jsonb->>1) AND $2::jsonb->>1<>$3))
                        """, db, tx);
                    foreach (var v in new[] { unit, lookup, target }) conflict.Parameters.AddWithValue(v);
                    if (await conflict.ExecuteScalarAsync(ct) is true) return Conflict(context);
                    await using var register = new NpgsqlCommand("""
                        INSERT INTO source_mapping(unit_code,lookup,market,created_by_issuer,created_by_subject)
                        VALUES ($1,$2,$3,$4,$5) ON CONFLICT DO NOTHING
                        """, db, tx);
                    foreach (var v in new[] { unit, lookup, target, issuer, subject }) register.Parameters.AddWithValue(v);
                    await register.ExecuteNonQueryAsync(ct);
                    await using var mapping = new NpgsqlCommand("SELECT market FROM source_mapping WHERE unit_code=$1 AND lookup=$2", db, tx);
                    mapping.Parameters.AddWithValue(unit);
                    mapping.Parameters.AddWithValue(lookup);
                    if ((string?)await mapping.ExecuteScalarAsync(ct) != target) return Conflict(context);
                }
            }
            if (!await access.PermitsAsync(context.User, unit, source, ct))
                return RefreshApi.Problem(context, 403, "access-denied", "Unit administration required");
            await using var update = new NpgsqlCommand("""
                UPDATE source_review SET state=$3, decision=$4::jsonb, updated_at=clock_timestamp(),
                    updated_by_issuer=$5,updated_by_subject=$6 WHERE unit_code=$1 AND resource_id=$2
                """, db, tx);
            update.Parameters.AddWithValue(unit);
            update.Parameters.AddWithValue(id);
            update.Parameters.AddWithValue(state);
            update.Parameters.AddWithValue(request.GetRawText());
            update.Parameters.AddWithValue(issuer);
            update.Parameters.AddWithValue(subject);
            await update.ExecuteNonQueryAsync(ct);
            // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
            // @app-spec specs/application/technical/identity-and-access.md § Writer identity
            await using var audit = UnitApi.Command(db, """
                INSERT INTO control_plane.unit_change(revision,business_unit_id,operation,actor_issuer,actor_subject,
                    category,request,previous_value,new_value,created_by_issuer,created_by_subject,changed_field)
                SELECT $1,id,$1,$2,$3,'review',$4::jsonb,$5::jsonb,$6::jsonb,$2,$3,'review.'||($6::jsonb->>'id')
                FROM control_plane.business_unit WHERE code=$7
                """, Guid.NewGuid(), issuer, subject, request.GetRawText(),
                JsonSerializer.Serialize(new { id, kind, state = current }), JsonSerializer.Serialize(new { id, kind, state, target }), unit);
            if (await audit.ExecuteNonQueryAsync(ct) != 1) return Conflict(context);
            await tx.CommitAsync(ct);
            return Results.NoContent();
        }
        catch (JsonException) { return Invalid(context); }
        catch (Exception ex) when (ex is NpgsqlException or TimeoutException)
        {
            ct.ThrowIfCancellationRequested();
            return RefreshApi.Problem(context, 503, "dependency-unavailable", "Review unavailable");
        }
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide
    private static object Project(JsonElement value) => value.ValueKind switch
    {
        JsonValueKind.Object => value.EnumerateObject().ToDictionary(
            p => JsonNamingPolicy.CamelCase.ConvertName(p.Name), p => Project(p.Value)),
        JsonValueKind.Array => value.EnumerateArray().Select(Project).ToArray(),
        _ => value
    };

    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    public static IResult Describe(string path)
    {
        var document = JsonNode.Parse(File.ReadAllText(path))!;
        var paths = document["paths"]!.AsObject();
        var unit = paths["/business-units/{unit}/forecast-refresh"]!["parameters"]![0]!;
        var security = new[] { new { bearer = Array.Empty<string>() } };
        var headers = new Dictionary<string,object> { ["X-Request-ID"] = new { schema = new { type = "string" } } };
        object JsonBody(object schema) => new Dictionary<string,object> { ["application/json"] = new { schema } };
        object Ref(string name) => new JsonObject { ["$ref"] = "#/components/responses/" + name };
        Dictionary<string,object> Errors() => new()
        {
            ["400"] = Ref("InvalidRequest"), ["401"] = Ref("Unauthenticated"), ["403"] = Ref("Forbidden"),
            ["500"] = Ref("InternalError"), ["503"] = Ref("DependencyUnavailable")
        };
        const string route = "/business-units/{unit}/source-reviews";
        const string grant = "Requires a pricehorizon-control-plane person token and current unit administrator grant. No query parameters.";
        var read = Errors();
        var fields = new
        {
            resourceId = new { type = "string", format = "uuid" },
            kind = new { type = "string", @enum = new[] { "product", "geography", "extraction" } },
            state = new { type = "string", @enum = new[] { "flagged", "under_review", "resolved", "dismissed" } },
            evidence = new { type = "object" }, decision = new { type = new[] { "object", "null" } }
        };
        read["200"] = new { description = "Unit reviews", headers, content = JsonBody(new
        {
            type = "array", items = new { type = "object", properties = fields,
                required = new[] { "resourceId", "kind", "state", "evidence", "decision" } }
        }) };
        paths[route] = JsonSerializer.SerializeToNode(new { parameters = new[] { unit },
            get = new { operationId = "listSourceReviews", description = grant, security, responses = read } });
        var write = Errors();
        write["204"] = new { description = "Decision recorded", headers };
        write["404"] = new { description = "Unknown item", headers };
        write["409"] = new { description = "Conflicting decision", headers };
        var requestBody = new { required = true, content = JsonBody(new
        {
            type = "object", additionalProperties = false, required = new[] { "state" },
            properties = new { state = new { type = "string", @enum = new[] { "under_review", "resolved", "dismissed" } },
                target = new { type = "string", description = "Required only for resolution. Product, market, confirm, an ingested signal reference or note:<amount> in market currency per unit." } },
            @if = new { properties = new { state = new { @const = "resolved" } } },
            then = new { required = new[] { "target" } }, @else = new { not = new { required = new[] { "target" } } }
        }) };
        paths[route + "/{id}"] = JsonSerializer.SerializeToNode(new
        {
            parameters = new object[] { unit, new { name = "id", @in = "path", required = true,
                schema = new { type = "string", format = "uuid" } } },
            put = new { operationId = "decideSourceReview", description = grant, security, requestBody, responses = write }
        });
        return Results.Json(document);
    }

    private static IResult Invalid(HttpContext context) =>
        RefreshApi.Problem(context, 400, "invalid-request", "Invalid review request");
    private static IResult Conflict(HttpContext context) =>
        RefreshApi.Problem(context, 409, "review-conflict", "Decision conflicts with current evidence or state");
}
