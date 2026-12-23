using Microsoft.AspNetCore.Authentication;
using Npgsql;
using PriceHorizon.Materialization;
using Temporalio.Client;
using Temporalio.Exceptions;

namespace PriceHorizon.ControlPlane;

internal static class RefreshApi
{
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Successful response
    public static async Task<IResult> Handle(string unit, HttpContext context, RefreshAuthorization access,
        NpgsqlDataSource source, ITemporalClient temporal, CancellationToken ct)
    {
        if (!(await context.AuthenticateAsync()).Succeeded)
        {
            var missing = !context.Request.Headers.ContainsKey("Authorization");
            context.Response.Headers.WWWAuthenticate = missing ? "Bearer" : "Bearer error=\"invalid_token\"";
            return Problem(context, 401, missing ? "unauthenticated" : "invalid-token", "Authentication required");
        }
        try
        {
            if (!await access.PermitsAsync(context.User, unit, source, ct))
                return Problem(context, 403, "access-denied", "Unit administration required");
            if (context.Request.Query.Count != 0)
                return Problem(context, 400, "invalid-request", "Query parameters are unsupported",
                    context.Request.Query.Keys.Select(name => new { code = "unsupported-parameter", source = new { parameter = name } }));
            if (context.Features.Get<Microsoft.AspNetCore.Http.Features.IHttpRequestBodyDetectionFeature>()?.CanHaveBody == true)
                return Problem(context, 400, "invalid-request", "This operation accepts no request body");
            var handle = temporal.GetWorkflowHandle<UnitRefreshWorkflow>(UnitRefreshClient.Id(unit));
            var rpc = new RpcOptions { CancellationToken = ct, Timeout = TimeSpan.FromSeconds(10) };
            if (HttpMethods.IsPost(context.Request.Method))
            {
                await handle.QueryAsync(w => w.Progress(), new() { Rpc = rpc });
                var key = Guid.NewGuid();
                if (context.Request.Headers.TryGetValue("Idempotency-Key", out var header) && !Guid.TryParse(header, out key))
                    return Problem(context, 400, "invalid-request", "Invalid Idempotency-Key");
                await using var connection = await source.OpenConnectionAsync(ct);
                await using var tx = await connection.BeginTransactionAsync(ct);
                await using var gate = new NpgsqlCommand("SELECT pg_advisory_xact_lock(18480,12)", connection, tx);
                await gate.ExecuteNonQueryAsync(ct);
                await using var enqueue = new NpgsqlCommand("""
                    INSERT INTO control_plane.refresh_request(request_id,unit,created_by_issuer,created_by_subject)
                    SELECT $1,$2,$3,$4 WHERE EXISTS (
                        SELECT FROM control_plane.unit_claim_mapping m JOIN control_plane.business_unit b ON m.business_unit_id=b.id
                        WHERE b.code=$2 AND m.role='control_plane_admin' AND m.claim_value=ANY($5))
                    ON CONFLICT(request_id) DO NOTHING
                    """, connection, tx);
                enqueue.Parameters.AddWithValue(key);
                enqueue.Parameters.AddWithValue(unit);
                enqueue.Parameters.AddWithValue(context.User.FindFirst("iss")!.Value);
                enqueue.Parameters.AddWithValue(context.User.FindFirst("sub")!.Value);
                enqueue.Parameters.AddWithValue(access.Groups(context.User));
                await enqueue.ExecuteNonQueryAsync(ct);
                await using var match = new NpgsqlCommand("SELECT unit=$2 AND created_by_issuer=$3 AND created_by_subject=$4 FROM control_plane.refresh_request WHERE request_id=$1", connection, tx);
                foreach (NpgsqlParameter p in enqueue.Parameters.Take(4)) match.Parameters.AddWithValue(p.Value!);
                var same = await match.ExecuteScalarAsync(ct);
                if (same == null) return Problem(context, 403, "access-denied", "Unit administration required");
                if (same is false) return Problem(context, 409, "conflict", "Request key is already in use");
                await tx.CommitAsync(ct);
                var status = $"/business-units/{Uri.EscapeDataString(unit)}/forecast-refresh";
                return Results.Accepted(status, new { statusUrl = status });
            }
            var progress = await handle.QueryAsync(w => w.Progress(), new() { Rpc = rpc });
            return Results.Ok(progress);
        }
        catch (RpcException ex) when (ex.Code == RpcException.StatusCode.NotFound)
        {
            return Problem(context, 404, "refresh-unavailable", "No initialized refresh for this unit");
        }
        catch (Exception ex) when (ex is RpcException or NpgsqlException or TimeoutException)
        {
            ct.ThrowIfCancellationRequested();
            return Problem(context, 503, "dependency-unavailable", "Refresh service temporarily unavailable");
        }
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    internal static IResult Problem(HttpContext context, int status, string code, string title, object? errors = null)
    {
        var extensions = new Dictionary<string, object?> { ["code"] = code, ["requestId"] = context.TraceIdentifier };
        if (errors is not null) extensions["errors"] = errors;
        return Results.Problem(type: $"https://api.pricehorizon.example/problems/{code}", title: title, statusCode: status,
            detail: title, extensions: extensions);
    }
}

// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
internal sealed class RefreshDispatcher(NpgsqlDataSource source, ITemporalClient temporal) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken ct)
    {
        while (!ct.IsCancellationRequested)
        {
            try
            {
                await using var db = await source.OpenConnectionAsync(ct);
                await using var tx = await db.BeginTransactionAsync(ct);
                await using var get = new NpgsqlCommand("""
                    SELECT id,request_id,unit,created_at,created_by_issuer,created_by_subject
                    FROM control_plane.refresh_request WHERE dispatched_at IS NULL ORDER BY id LIMIT 1 FOR UPDATE
                    """, db, tx);
                await using var r = await get.ExecuteReaderAsync(ct);
                if (await r.ReadAsync(ct))
                {
                    var seq = r.GetInt64(0);
                    var at = r.GetDateTime(3);
                    var unit = r.GetString(2);
                    var trigger = new RefreshTrigger(at, at, "manual", r.GetGuid(1), r.GetString(4), r.GetString(5));
                    await r.CloseAsync();
                    await temporal.GetWorkflowHandle<UnitRefreshWorkflow>(UnitRefreshClient.Id(unit))
                        .SignalAsync(w => w.ManualAsync(seq, trigger), new() { Rpc = new() { CancellationToken = ct, Timeout = TimeSpan.FromSeconds(10) } });
                    await using var done = new NpgsqlCommand("UPDATE control_plane.refresh_request SET dispatched_at=clock_timestamp() WHERE id=$1", db, tx);
                    done.Parameters.AddWithValue(seq);
                    await done.ExecuteNonQueryAsync(ct);
                    await tx.CommitAsync(ct);
                    continue;
                }
            }
            catch (Exception e) when (e is RpcException or NpgsqlException or TimeoutException)
            {
                if (!ct.IsCancellationRequested) await Task.Delay(1000, ct);
            }
            await Task.Delay(100, ct);
        }
    }
}
