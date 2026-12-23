using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.DataProtection;
using Microsoft.AspNetCore.WebUtilities;
using Microsoft.Extensions.Caching.Memory;
using Npgsql;
using System.Globalization;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

namespace PriceHorizon.ControlPlane;

internal static class HistoryApi
{
    private sealed record Page(Guid Snapshot, int Offset, string Binding);
    private sealed record Snapshot(long[] Ids, DateTime From, DateTime To, string Grant);
    private static readonly MemoryCache Pages = new(new MemoryCacheOptions { SizeLimit = 500000 });
    private static readonly IDataProtector Protection = new EphemeralDataProtectionProvider().CreateProtector("history-v1");
    private static readonly string[] Parameters = ["unit", "actor", "action", "setting", "competitor", "geography", "wording", "from", "to", "limit", "cursor", "snapshot"];

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public static async Task<IResult> Handle(HttpContext context, RefreshAuthorization access, NpgsqlDataSource source, CancellationToken ct)
    {
        context.Response.Headers.CacheControl = "no-store";
        var request = context.Request;
        var path = request.Path.Value!;
        var q = request.Query;
        var auth = request.Headers.Authorization.ToString();
        var support = auth.StartsWith("Bearer phs_", StringComparison.OrdinalIgnoreCase);
        IResult Error(int status, string code) => RefreshApi.Problem(context, status, code, code.Replace('-', ' '));
        IResult Invalid() => Error(400, "invalid-request");
        IResult Deny() => Error(403, "access-denied");
        IResult Login()
        {
            context.Response.Headers.WWWAuthenticate = auth.Length == 0 ? "Bearer" : "Bearer error=\"invalid_token\"";
            return Error(401, auth.Length == 0 ? "unauthenticated" : "invalid-token");
        }
        if (!support && !(await context.AuthenticateAsync()).Succeeded) return Login();
        var secret = SHA256.HashData(Encoding.UTF8.GetBytes(support ? auth[7..] : ""));
        var issuer = context.User.FindFirst("iss")?.Value ?? "";
        var subject = context.User.FindFirst("sub")?.Value ?? "";
        var unit = q["unit"].ToString();
        try
        {
            await using var db = await source.OpenConnectionAsync(ct);
            await using var tx = await db.BeginTransactionAsync(System.Data.IsolationLevel.RepeatableRead, ct);
            NpgsqlCommand Sql(string sql, params object[] args)
            {
                var cmd = new NpgsqlCommand(sql, db, tx);
                foreach (var arg in args) cmd.Parameters.AddWithValue(arg);
                return cmd;
            }
            string grant;
            if (support)
            {
                await using var check = Sql("SELECT * FROM control_plane.current_support($1)", secret);
                await using var reader = await check.ExecuteReaderAsync(ct);
                if (!await reader.ReadAsync(ct)) return Deny();
                issuer = reader.GetString(0);
                subject = reader.GetString(1);
                grant = Convert.ToHexString(secret);
            }
            else
            {
                await using var check = Sql("""
                    SELECT string_agg(m.resource_id::text,',' ORDER BY m.resource_id)
                    FROM control_plane.unit_claim_mapping m LEFT JOIN control_plane.business_unit b ON m.business_unit_id=b.id
                    WHERE m.claim_value=ANY($1) AND (($2='' AND m.role='identity_admin')
                        OR (m.role='control_plane_admin' AND b.code=$2))
                    """, access.Groups(context.User), unit);
                if (await check.ExecuteScalarAsync(ct) is not string member) return Deny();
                grant = member;
            }
            context.Items["diagnostic-actor"] = (issuer, subject);
            context.Items["diagnostic-unit"] = unit;
            if (!HttpMethods.IsGet(request.Method))
            {
                if (!support) return Deny();
                if (q.Count != 0) return Invalid();
                if (!request.HasJsonContentType()) return Error(415, "unsupported-media-type");
                var payload = await request.ReadFromJsonAsync<JsonElement>(ct);
                if (payload.ValueKind != JsonValueKind.Object) return Invalid();
                if (path == "/installation/activation")
                {
                    if (payload.EnumerateObject().Count() != 2 || !payload.TryGetProperty("attempt", out var id)
                        || !payload.TryGetProperty("package", out var package) || !Guid.TryParse(id.ToString(), out var ticket)
                        || !Guid.TryParse(package.ToString(), out var elected)) return Invalid();
                    await using var probe = Sql("SELECT control_plane.probe_pin($1,$2,$3)", ticket, elected, secret);
                    if (await probe.ExecuteScalarAsync(ct) is string pin)
                    {
                        var runtime = Environment.GetEnvironmentVariable("LOCAL_MODEL_RUNTIME");
                        if (!Uri.TryCreate(runtime, UriKind.Absolute, out var local) ||
                            local.Host is not ("question-interpreter" or "question-interpreter.dev.internal"))
                            return Error(503, "dependency-unavailable");
                        using var client = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false })
                        { BaseAddress = local, Timeout = TimeSpan.FromSeconds(5) };
                        try
                        {
                            var installed = await client.GetFromJsonAsync<JsonElement>("api/tags", ct);
                            if (!installed.TryGetProperty("models", out var models) || models.ValueKind != JsonValueKind.Array ||
                                !models.EnumerateArray().Any(m => m.TryGetProperty("name", out var name) && name.GetString() == pin))
                                return Results.Ok(new { outcome = "pending" });
                        }
                        catch (Exception ex) when (!ct.IsCancellationRequested && ex is HttpRequestException or JsonException or TaskCanceledException)
                        { return Error(503, "dependency-unavailable"); }
                    }
                    await using var activate = Sql("SELECT control_plane.activate($1,$2,$3)::text", ticket, elected, secret);
                    if (await activate.ExecuteScalarAsync(ct) is not string result) return Deny();
                    await tx.CommitAsync(ct);
                    return Results.Content(result, "application/json");
                }
                if (payload.EnumerateObject().Count() != 1 || !payload.TryGetProperty("months", out var period)
                    || period.ValueKind != JsonValueKind.Number || !period.TryGetInt32(out var months) || months is < 12 or > 12000) return Invalid();
                await using var raise = Sql("SELECT control_plane.raise_retention($1,$2,$3)", months, issuer, subject);
                if (await raise.ExecuteScalarAsync(ct) is not true) return Error(409, "conflict");
                await tx.CommitAsync(ct);
                return Results.Ok(new { months });
            }
            if (context.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true) return Invalid();
            var logs = path == "/diagnostics";
            if (logs && !support) return Deny();
            if (q.Any(p => !Parameters.Contains(p.Key) || p.Value.Count != 1 || string.IsNullOrWhiteSpace(p.Value[0]))) return Invalid();
            if (support)
            {
                await using var record = Sql("SELECT control_plane.record_view($1,$2)", secret, logs ? "application" : "audit");
                if (await record.ExecuteScalarAsync(ct) is not true) return Deny();
            }
            if (logs)
            {
                if (q.Count != 0) return Invalid();
                await using var logsQuery = Sql("""
                    SELECT coalesce(jsonb_agg(row_to_json(s) ORDER BY recorded_at DESC),'[]')::text
                    FROM (SELECT s.recorded_at,s.attributes,a.issuer AS actor_issuer,a.subject AS actor_subject,r.created_by_issuer AS initiator_issuer,r.created_by_subject AS initiator_subject
                          FROM control_plane.signal s LEFT JOIN control_plane.refresh_request r
                            ON r.request_id::text=s.attributes->>'Initiator' AND r.unit=s.attributes->>'Unit'
                          LEFT JOIN control_plane.diagnostic_actor a ON a.reference::text=s.attributes->>'Actor'
                          WHERE recorded_at>clock_timestamp()-interval '21 days'
                        ORDER BY s.id DESC LIMIT 500) s
                    """);
                var content = (string)(await logsQuery.ExecuteScalarAsync(ct))!;
                await tx.CommitAsync(ct);
                return Results.Content(content, "application/json");
            }
            if (!int.TryParse(q["limit"].FirstOrDefault() ?? "50", out var limit) || limit is < 1 or > 100) return Invalid();
            var detail = context.Request.RouteValues["id"]?.ToString();
            var export = path == "/history/export";
            var binding = JsonSerializer.Serialize(new
            {
                issuer,
                subject,
                support,
                filters = q.Where(x => x.Key is not ("cursor" or "snapshot"))
                .OrderBy(x => x.Key).Select(x => new[] { x.Key, x.Value.ToString() })
            });
            var to = DateTime.UtcNow;
            var from = to.AddDays(-30);
            bool Date(string name, ref DateTime value)
            {
                if (!q.ContainsKey(name)) return true;
                return DateTime.TryParseExact(q[name].ToString(), ["yyyy-MM-dd", "yyyy-MM-dd'T'HH:mm:ss.FFFFFFF'Z'"],
                    CultureInfo.InvariantCulture, DateTimeStyles.AssumeUniversal | DateTimeStyles.AdjustToUniversal, out value);
            }
            if (!Date("to", ref to)) return Invalid();
            from = to.AddDays(-30);
            if (!Date("from", ref from) || from >= to) return Invalid();
            var page = new Page(Guid.NewGuid(), 0, binding);
            Snapshot? snapshot = null;
            if (q.ContainsKey("cursor") || q.ContainsKey("snapshot"))
            {
                if (q.ContainsKey("cursor") && (export || detail != null || q.ContainsKey("snapshot"))) return Invalid();
                page = JsonSerializer.Deserialize<Page>(Protection.Unprotect((q["cursor"].FirstOrDefault() ?? q["snapshot"].ToString())))!;
                if (page.Binding != binding) return Invalid();
                if (!Pages.TryGetValue(page.Snapshot, out snapshot) || snapshot == null) return Error(410, "snapshot-expired");
                if (snapshot.Grant != grant) return Deny();
                from = snapshot.From;
                to = snapshot.To;
            }
            await using var search = Sql("""
                SELECT id,resource_id,occurred_at FROM control_plane.history
                WHERE ($1 OR CASE WHEN $2='' THEN origin='mapping_audit' OR
                    (action_type='question_asked' AND outcome='query_denied' AND business_unit_id IS NULL AND evidence->>'noQueryGrant'='true')
                    ELSE unit=$2 OR (business_unit_id IS NULL AND action_type<>'question_asked') END)
                AND occurred_at >= $3 AND occurred_at < $4
                AND ($5='' OR actor_subject=$5) AND ($6='' OR action_type=$6) AND ($7='' OR changed_field=$7)
                AND ($8='' OR answer->>'competitor'=$8) AND ($9='' OR answer->>'requestedMarket'=$9)
                AND ($10='' OR strpos(lower(answer->>'renderedNarrative'),lower($10))>0)
                AND ($11 OR id=ANY($12))
                ORDER BY occurred_at DESC,id DESC
                """, support, unit, from, to, q["actor"].ToString(), q["action"].ToString(), q["setting"].ToString(),
                q["competitor"].ToString(), q["geography"].ToString(), q["wording"].ToString(), snapshot == null, snapshot?.Ids ?? Array.Empty<long>());
            var entries = new List<(long Id, Guid Resource, DateOnly Day)>();
            await using (var rows = await search.ExecuteReaderAsync(ct))
                while (await rows.ReadAsync(ct)) entries.Add((rows.GetInt64(0), rows.GetGuid(1), DateOnly.FromDateTime(rows.GetDateTime(2))));
            if (snapshot != null && entries.Count != snapshot.Ids.Length) return Error(410, "snapshot-expired");
            if (snapshot == null && !export && detail == null)
                Pages.Set(page.Snapshot, new Snapshot(entries.Select(x => x.Id).ToArray(), from, to, grant),
                    new MemoryCacheEntryOptions().SetSize(1 + entries.Count).SetAbsoluteExpiration(TimeSpan.FromMinutes(15)));
            var selection = detail != null ? entries.Where(x => x.Resource.ToString() == detail) :
                export ? entries.AsEnumerable() : entries.Skip(page.Offset).Take(limit);
            var ids = selection.Select(x => x.Id).ToArray();
            if (detail != null && ids.Length == 0) return Error(404, "not-found");
            await using var projection = Sql("""
                SELECT jsonb_strip_nulls(jsonb_build_object('id',resource_id,'unit',unit,'at',occurred_at,
                    'kind',CASE WHEN origin='refresh_run' THEN 'operational' ELSE 'audit' END,
                    'issuer',actor_issuer,'actor',actor_subject,'role',actor_role,'action',action_type,'outcome',outcome,
                    'setting',changed_field,'before',previous_value,'after',new_value,'evidence',evidence,
                    'writerIssuer',created_by_issuer,'writer',created_by_subject,'writtenAt',created_at,
                    'deliveryId',delivery_id,'forecastId',answer->>'forecastId','receivedAt',received))
                    || CASE WHEN $2 AND delivery IS NOT NULL THEN jsonb_build_object('answer',answer) ELSE '{}'::jsonb END
                FROM control_plane.history WHERE id=ANY($1) ORDER BY occurred_at DESC,id DESC
                """, ids, detail != null);
            var data = new List<JsonElement>();
            await using (var rows = await projection.ExecuteReaderAsync(ct))
                while (await rows.ReadAsync(ct)) data.Add(rows.GetFieldValue<JsonElement>(0));
            await using var policy = Sql("SELECT jsonb_build_object('months',months,'cutoff',cutoff) FROM control_plane.history_policy");
            var retention = JsonSerializer.Deserialize<JsonElement>((string)(await policy.ExecuteScalarAsync(ct))!);
            await tx.CommitAsync(ct);
            if (detail != null) return Results.Json(data.Single());
            if (export)
            {
                context.Response.Headers.ContentDisposition = "attachment; filename=history.json";
                return Results.Json(data);
            }
            string Token(int offset) => Protection.Protect(JsonSerializer.Serialize(page with { Offset = offset }));
            var next = page.Offset + data.Count;
            var url = $"{request.Scheme}://{request.Host}{request.PathBase}{request.Path}";
            var query = q.Where(p => p.Key is not ("snapshot" or "cursor")).ToDictionary(p => p.Key, p => (string?)p.Value.ToString());
            query["cursor"] = Token(next);
            return Results.Ok(new
            {
                data,
                retention,
                snapshot = Token(0),
                daily = entries.GroupBy(e => e.Day).Select(g => new { day = g.Key, count = g.Count() }),
                links = new { next = next < entries.Count ? QueryHelpers.AddQueryString(url, query) : null }
            });
        }
        catch (Exception ex) when (ex is CryptographicException or JsonException or BadHttpRequestException or ArgumentOutOfRangeException)
        { return Invalid(); }
        catch (NpgsqlException) { return Error(503, "dependency-unavailable"); }
    }
}
