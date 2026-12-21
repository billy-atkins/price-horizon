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
                await handle.SignalAsync(w => w.RequestAsync(null), new() { Rpc = rpc });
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
