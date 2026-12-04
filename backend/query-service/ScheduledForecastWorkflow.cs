using Temporalio.Common;
using Temporalio.Exceptions;
using Temporalio.Workflows;

namespace PriceHorizon.Query;

[Workflow]
public sealed class ScheduledForecastWorkflow
{
    public const string Queue = "query-scheduled-forecast";

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    [WorkflowRun]
    public async Task<ForecastLookup> RunAsync(string unit, ScheduledCell cell)
    {
        var options = new ActivityOptions
        {
            StartToCloseTimeout = TimeSpan.FromSeconds(10),
            HeartbeatTimeout = TimeSpan.FromSeconds(3),
            CancellationType = ActivityCancellationType.WaitCancellationCompleted,
            RetryPolicy = new RetryPolicy
            {
                MaximumAttempts = 3,
                InitialInterval = TimeSpan.FromMilliseconds(200),
                BackoffCoefficient = 2,
                MaximumInterval = TimeSpan.FromMilliseconds(400)
            }
        };
        try
        {
            var publication = await Workflow.ExecuteActivityAsync((PublishedForecasts a) => a.CaptureAsync(unit), options);
            if (publication is null) return new(LookupOutcome.AwaitingPublication);
            if (publication.Cells is not null)
            {
                if (publication.RetiredMemberships?.Contains(new RetiredMembership(cell.Competitor, cell.Brand)) == true
                    || publication.RetiredBrands?.Contains(cell.Brand, StringComparer.Ordinal) == true)
                    return new(LookupOutcome.RetiredBrand);
                if (!publication.Cells.Contains(cell)) return new(LookupOutcome.RequiresForecastSelection);
                var keyed = await Workflow.ExecuteActivityAsync(
                    (PublishedForecasts a) => a.ReadCellAsync(unit, publication.Id, cell), options);
                return new(LookupOutcome.PublishedCell, keyed);
            }
            if (publication.Competitor != cell.Competitor || publication.Brand != cell.Brand
                || publication.Market != cell.Market || !publication.Horizons.Contains(cell.Horizon))
                return new(LookupOutcome.RequiresForecastSelection);
            var result = await Workflow.ExecuteActivityAsync(
                (PublishedForecasts a) => a.ReadAsync(unit, publication.Id, cell.Horizon), options);
            return new(LookupOutcome.PublishedCell, result);
        }
        catch (ActivityFailureException) when (!Workflow.CancellationToken.IsCancellationRequested)
        {
            return new(LookupOutcome.PredictFailed);
        }
    }
}
