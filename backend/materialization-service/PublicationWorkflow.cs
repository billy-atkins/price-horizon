using PriceHorizon.Predict;
using Temporalio.Activities;
using Temporalio.Common;
using Temporalio.Exceptions;
using Temporalio.Workflows;

namespace PriceHorizon.Materialization;

[Workflow]
public sealed class PublicationWorkflow
{
    public const string Queue = "forecast-materialization";

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [WorkflowRun]
    public async Task<bool> RunAsync(ForecastGrid grid)
    {
        var id = Workflow.NewGuid();
        var scoringDate = DateOnly.FromDateTime(Workflow.UtcNow);
        var options = new ActivityOptions
        {
            StartToCloseTimeout = TimeSpan.FromSeconds(40),
            RetryPolicy = new RetryPolicy
            {
                MaximumAttempts = 4,
                InitialInterval = TimeSpan.FromMinutes(1),
                BackoffCoefficient = 2,
                MaximumInterval = TimeSpan.FromMinutes(4)
            }
        };
        await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Begin(id, grid, scoringDate), options);
        foreach (var months in new[] { 1, 3, 6, 12 })
            await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Compute(id, grid, months, scoringDate), options);
        return await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Publish(id), options);
    }
}

public sealed class PublicationActivities(PublicationStore store, ModelClient models)
{
    private static CancellationToken Cancellation => ActivityExecutionContext.Current.CancellationToken;

    // @app-spec specs/application/technical/identity-and-access.md § Writer identity
    [Activity]
    public async Task Begin(Guid id, ForecastGrid grid, DateOnly scoringDate)
    {
        if (await store.Exists(id, Cancellation)) return;
        var identity = await models.Authenticate(Cancellation);
        await store.Begin(id, grid, scoringDate, identity.Authority, identity.Subject, Cancellation);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Activity]
    public async Task Compute(Guid id, ForecastGrid grid, int months, DateOnly scoringDate)
    {
        if (await store.IsStaged(id, months, Cancellation)) return;
        ForecastResult result;
        try
        {
            result = await new ForecastComputer(models).ComputeAsync(grid, months, scoringDate, Cancellation);
        }
        catch (ModelInferenceException problem)
        {
            throw new ApplicationFailureException(problem.Message, problem.Code);
        }
        await store.Stage(id, result, Cancellation);
    }

    [Activity]
    public Task<bool> Publish(Guid id) => store.Publish(id, Cancellation);
}
