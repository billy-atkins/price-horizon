using System.Data;
using System.Globalization;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using Microsoft.AspNetCore.DataProtection;
using Microsoft.Extensions.Caching.Memory;
using Npgsql;

namespace PriceHorizon.Query;

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
internal sealed record AccuracyFilter(string? Unit, DateOnly? Start, DateOnly? End, int Limit)
{
    public static AccuracyFilter? Parse(IQueryCollection query) => Parse(query, out _);

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    public static AccuracyFilter? Parse(IQueryCollection query, out string parameter)
    {
        foreach (var p in query)
        {
            parameter = p.Key;
            if (p.Key is not ("businessUnit" or "from" or "until" or "limit" or "cursor")
                || p.Value.Count != 1 || string.IsNullOrWhiteSpace(p.Value[0])) return null;
        }
        parameter = "limit";
        var limit = 50;
        if (query.ContainsKey("limit") && (!int.TryParse(query["limit"], NumberStyles.None,
                CultureInfo.InvariantCulture, out limit) || limit is < 1 or > 100)) return null;
        DateOnly? Date(string key) => DateOnly.TryParseExact(query[key], "yyyy-MM-dd", CultureInfo.InvariantCulture,
            DateTimeStyles.None, out var day) ? day : null;
        var from = Date("from");
        var until = Date("until");
        parameter = "from";
        if (from.HasValue != query.ContainsKey("from")) return null;
        parameter = "until";
        if (until.HasValue != query.ContainsKey("until")
            || from >= until || until > DateOnly.FromDateTime(DateTime.UtcNow.AddDays(1))) return null;
        return new(query["businessUnit"].FirstOrDefault(), from, until, limit);
    }
}

// @app-spec specs/application/technical/identity-and-access.md § Platform admin access
// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Who sees which business units
internal sealed record ReportAccess(string Issuer, string Subject, long? Generation, string[] Units);

// @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Continuing a report
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
internal sealed record ReportCursor(Guid Snapshot, int Offset, string Issuer, string Subject, long? Generation,
    string[] Units, string History, AccuracyFilter Filter);

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report
internal static class AccuracyApi
{
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Who sees which business units
    private static async Task<ReportAccess?> Authorize(HttpContext ctx, NpgsqlConnection db, string? unit,
        string? support, CancellationToken ct)
    {
        await using var cmd = new NpgsqlCommand { Connection = db };
        if (support != null)
        {
            cmd.CommandText = """
                SELECT s.issuer,s.subject,s.generation,ARRAY(SELECT code FROM control_plane.business_unit
                    WHERE $2::text IS NULL OR code=$2 ORDER BY code)
                FROM control_plane.support_session s JOIN control_plane.support_permission p USING(generation)
                WHERE p.enabled AND s.digest=$1 AND s.expires_at>clock_timestamp()
                    AND (cardinality(s.platform_grants)=0 OR EXISTS (SELECT FROM control_plane.unit_claim_mapping m
                         WHERE m.role='platform_admin' AND m.business_unit_id IS NULL AND m.resource_id=ANY(s.platform_grants)))
                """;
            cmd.Parameters.AddWithValue(SHA256.HashData(Encoding.UTF8.GetBytes(support)));
            cmd.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Text, (object?)unit ?? DBNull.Value);
            await using var reader = await cmd.ExecuteReaderAsync(ct);
            if (!await reader.ReadAsync(ct)) return null;
            return new(reader.GetString(0), reader.GetString(1), reader.GetInt64(2), reader.GetFieldValue<string[]>(3));
        }
        if (unit == null) return null;
        cmd.CommandText = """
            SELECT EXISTS(SELECT FROM control_plane.unit_claim_mapping m
                JOIN control_plane.business_unit u ON m.business_unit_id=u.id
                WHERE m.role='control_plane_admin' AND u.code=$1 AND m.claim_value=ANY($2))
            """;
        cmd.Parameters.AddWithValue(unit);
        cmd.Parameters.AddWithValue(ctx.User.FindAll("groups").Select(c => c.Value).ToArray());
        return await cmd.ExecuteScalarAsync(ct) is true
            ? new(ctx.User.FindFirst("iss")!.Value, ctx.User.FindFirst("sub")!.Value, null, [unit]) : null;
    }

    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Continuing a report
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    public static async Task Page(HttpContext ctx, NpgsqlDataSource db, IConfiguration config, IMemoryCache cache,
        IDataProtectionProvider protection, CancellationToken ct)
    {
        var request = ctx.Request;
        var header = request.Headers.Authorization.ToString();
        var support = header.StartsWith("Bearer phs_", StringComparison.OrdinalIgnoreCase) ? header[7..] : null;
        Task Fail(int status, string code, string detail) => IntakeApi.Problem(ctx, status, code, detail).ExecuteAsync(ctx);
        if (support == null && (ctx.User.Identity?.IsAuthenticated != true || !ctx.User.HasClaim("typ", "Bearer")
            || !ctx.User.HasClaim("azp", config["QUERY_PERSON_CLIENT"]!) || ctx.User.FindFirst("sub") == null))
        {
            await Fail(401, "invalid-token", "Sign in to read the report."); return;
        }
        Task Invalid(string parameter, string message) =>
            IntakeApi.Problem(ctx, 400, "invalid-request", message, new[] {
                new { code = "invalid-value", source = new { parameter } }
            }).ExecuteAsync(ctx);
        await using var conn = await db.OpenConnectionAsync(ct);
        await using var gate = new NpgsqlCommand("SELECT pg_advisory_lock_shared(18480,12)", conn);
        await gate.ExecuteNonQueryAsync(ct);
        try
        {
            await using var tx = await conn.BeginTransactionAsync(IsolationLevel.RepeatableRead, ct);
            if (support != null)
            {
                await using var valid = new NpgsqlCommand("""
                    SELECT EXISTS(SELECT FROM control_plane.support_session
                                  WHERE digest=$1 AND expires_at>clock_timestamp())
                    """, conn);
                valid.Parameters.AddWithValue(SHA256.HashData(Encoding.UTF8.GetBytes(support)));
                if (await valid.ExecuteScalarAsync(ct) is not true)
                {
                    await Fail(401, "invalid-token", "Sign in to read the report."); return;
                }
            }
            var access = await Authorize(ctx, conn, request.Query["businessUnit"].FirstOrDefault(), support, ct);
            if (access == null)
            {
                ctx.Response.Headers.WWWAuthenticate = "Bearer error=\"insufficient_scope\"";
                await Fail(403, "forbidden", "Report access denied."); return;
            }
            var filter = AccuracyFilter.Parse(request.Query, out var parameter);
            if (filter == null)
            {
                await Invalid(parameter, "Invalid report parameters."); return;
            }
            var protector = protection.CreateProtector("PriceHorizon.Accuracy.v1");
            var cursor = request.Query["cursor"].FirstOrDefault();
            ReportCursor? page = null;
            if (cursor != null)
            {
                try { page = JsonSerializer.Deserialize<ReportCursor>(protector.Unprotect(cursor)); }
                catch (CryptographicException) { }
                if (page == null || page.Issuer != access.Issuer || page.Subject != access.Subject || page.Filter != filter)
                {
                    await Invalid("cursor", "Invalid continuation."); return;
                }
                if (page.Generation != access.Generation || !page.Units.SequenceEqual(access.Units))
                {
                    await Fail(409, "collection-scope-changed", "Access changed. Reopen the report."); return;
                }
            }
            await using var version = new NpgsqlCommand(
                "SELECT string_agg(xmin::text,',' ORDER BY measure) FROM query_intake.accuracy_history", conn);
            var history = await version.ExecuteScalarAsync(ct) as string ?? "";
            AccuracyReport? report;
            if (page == null)
            {
                await using var clock = new NpgsqlCommand("SELECT transaction_timestamp()", conn);
                var snapshot = (DateTime)(await clock.ExecuteScalarAsync(ct))!;
                var until = filter.End?.ToDateTime(TimeOnly.MinValue, DateTimeKind.Utc) ?? snapshot;
                if (until > snapshot) until = snapshot;
                var from = filter.Start?.ToDateTime(TimeOnly.MinValue, DateTimeKind.Utc)
                    ?? (until.Ticks < TimeSpan.TicksPerDay * 30 ? DateTime.UnixEpoch : until.AddDays(-30));
                if (from >= until)
                {
                    await Invalid(filter.Start.HasValue ? "from" : "until", "The report start must precede its end."); return;
                }
                report = await AccuracyReport.Read(conn, access.Units, support == null, from, until, ct);
                page = new(Guid.NewGuid(), 0, access.Issuer, access.Subject, access.Generation, access.Units, history, filter);
            }
            else if (history != page.History || !cache.TryGetValue(page.Snapshot, out report) || report == null)
            {
                await Fail(410, "snapshot-unavailable", "Report unavailable. Start again."); return;
            }
            if (access.Generation is long generation)
            {
                await using var audit = new NpgsqlCommand(
                    "INSERT INTO query_intake.accuracy_access(issuer,subject,generation,created_by_issuer,created_by_subject) VALUES ($1,$2,$3,$1,$2)", conn);
                audit.Parameters.AddWithValue(access.Issuer);
                audit.Parameters.AddWithValue(access.Subject);
                audit.Parameters.AddWithValue(generation);
                await audit.ExecuteNonQueryAsync(ct);
            }
            await tx.CommitAsync(ct);
            var data = report.Rows.Skip(page.Offset).Take(filter.Limit).ToArray();
            string? next = null;
            if (page.Offset + data.Length < report.Rows.Length)
            {
                if (page.Offset == 0) cache.Set(page.Snapshot, report, TimeSpan.FromMinutes(10));
                var token = protector.Protect(JsonSerializer.Serialize(page with { Offset = page.Offset + data.Length }));
                var query = request.Query.Where(p => p.Key != "cursor")
                    .ToDictionary(p => p.Key, p => p.Value.ToString());
                query["cursor"] = token;
                next = $"{request.Scheme}://{request.Host}{request.PathBase}{request.Path}{QueryString.Create(query!)}";
            }
            await ctx.Response.WriteAsJsonAsync(new
            {
                data,
                links = new { next },
                report.Snapshot,
                report.From,
                report.Until,
                report.Scored
            }, ct);
        }
        catch (NpgsqlException) when (!ctx.Response.HasStarted && !ct.IsCancellationRequested)
        {
            await Fail(503, "report-unavailable", "The report could not be read. Try again.");
        }
        finally
        {
            await using var release = new NpgsqlCommand("SELECT pg_advisory_unlock_shared(18480,12)", conn);
            await release.ExecuteNonQueryAsync(CancellationToken.None);
        }
    }
}
