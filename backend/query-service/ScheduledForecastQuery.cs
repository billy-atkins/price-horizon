using System.Security.Claims;
using System.Text.Json;
using Temporalio.Client;

namespace PriceHorizon.Query;

public sealed record ScheduledCell(string Competitor, string Brand, string Market, int Horizon);
public sealed record UnitClaimMapping(string ClaimType, string ClaimValue, string Role, string? Unit);
public sealed record PublishedCell(Guid PublicationId, Guid ForecastId, JsonElement Result);
public enum LookupOutcome { PublishedCell, AwaitingPublication, AccessDenied, ClarificationNeeded, RequiresForecastSelection, PredictFailed, RetiredBrand }
public sealed record ForecastLookup(LookupOutcome Outcome, PublishedCell? Forecast = null);

public sealed class ScheduledForecastQuery(
    ITemporalClient client,
    Func<CancellationToken, Task<IReadOnlyCollection<UnitClaimMapping>>> currentMappings)
{
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    public async Task<ForecastLookup> ReadAsync(ClaimsPrincipal principal, string? resolvedUnit,
        ScheduledCell cell, CancellationToken ct)
    {
        ct.ThrowIfCancellationRequested();
        var identities = principal.Identities.Where(identity => identity.IsAuthenticated).ToArray();
        if (identities.Length == 0) return new(LookupOutcome.AccessDenied);
        var mappings = await currentMappings(ct);
        var units = mappings.Where(mapping => mapping.Role == "query_user" && mapping.Unit is not null
                && identities.Any(identity => identity.HasClaim(mapping.ClaimType, mapping.ClaimValue)))
            .Select(mapping => mapping.Unit!).ToHashSet(StringComparer.Ordinal);
        if (units.Count == 0 || (resolvedUnit is not null && !units.Contains(resolvedUnit)))
            return new(LookupOutcome.AccessDenied);
        if (resolvedUnit is null && units.Count > 1) return new(LookupOutcome.ClarificationNeeded);

        var workflowId = Guid.NewGuid().ToString();
        var rpc = new RpcOptions { CancellationToken = ct };
        try
        {
            var handle = await client.StartWorkflowAsync(
                (ScheduledForecastWorkflow w) => w.RunAsync(resolvedUnit ?? units.Single(), cell),
                new(id: workflowId, taskQueue: ScheduledForecastWorkflow.Queue)
                { Rpc = rpc, ExecutionTimeout = TimeSpan.FromMinutes(2) });
            return await handle.GetResultAsync(true, rpc);
        }
        catch (Exception) when (ct.IsCancellationRequested)
        {
            // The server may have accepted the start before cancellation reached the client.
            try
            {
                await client.GetWorkflowHandle(workflowId).CancelAsync(
                    new() { Rpc = new() { Timeout = TimeSpan.FromSeconds(2) } });
            }
            catch (Temporalio.Exceptions.RpcException)
            {
                // A workflow that never started or an unavailable server cannot acknowledge cancellation.
            }
            throw new OperationCanceledException(ct);
        }
        catch (Temporalio.Exceptions.WorkflowFailedException ex)
            when (ex.InnerException is Temporalio.Exceptions.TimeoutFailureException)
        {
            return new(LookupOutcome.PredictFailed);
        }
    }
}
