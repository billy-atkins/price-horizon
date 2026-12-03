using System.Reflection;
using System.Security.Claims;
using PriceHorizon.Query;
using Temporalio.Client;
using Xunit;

public sealed class QueryAccess
{
    public class NoWorkflow : DispatchProxy
    {
        protected override object? Invoke(MethodInfo? method, object?[]? args) =>
            throw new InvalidOperationException($"Unexpected workflow access through {method?.Name}.");
    }

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    [Fact]
    public async Task DeniedAndUnresolvedUnitsNeverStartRetrieval()
    {
        var identity = new ClaimsIdentity([new Claim("groups", "planning")], "test-provider");
        var principal = new ClaimsPrincipal(identity);
        var mappings = new List<UnitClaimMapping> { new("groups", "planning", "control_plane_admin", "west") };
        var query = new ScheduledForecastQuery(DispatchProxy.Create<ITemporalClient, NoWorkflow>(),
            _ => Task.FromResult<IReadOnlyCollection<UnitClaimMapping>>(mappings));
        var cell = new ScheduledCell("competitor", "brand", "market", 1);
        Task<ForecastLookup> Read(string? unit) => query.ReadAsync(principal, unit, cell, CancellationToken.None);
        Assert.Equal(LookupOutcome.AccessDenied, (await Read("west")).Outcome);
        mappings.Add(new("groups", "planning", "query_user", "west"));
        Assert.Equal(LookupOutcome.AccessDenied, (await Read("east")).Outcome);
        mappings.Add(new("groups", "planning", "query_user", "east"));
        Assert.Equal(LookupOutcome.ClarificationNeeded, (await Read(null)).Outcome);
        var untrusted = new ClaimsPrincipal(new ClaimsIdentity(identity.Claims));
        Assert.Equal(LookupOutcome.AccessDenied, (await query.ReadAsync(untrusted, "west", cell, TestContext.Current.CancellationToken)).Outcome);
        using var cancelled = new CancellationTokenSource();
        cancelled.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => query.ReadAsync(principal, "west", cell, cancelled.Token));
    }
}
