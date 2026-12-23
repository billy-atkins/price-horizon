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
    internal static ActivityOptions BatchOptions() => new()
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

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [WorkflowRun]
    public async Task<bool> RunAsync(ForecastGrid grid)
    {
        var id = Workflow.NewGuid();
        var scoringDate = DateOnly.FromDateTime(Workflow.UtcNow);
        var options = BatchOptions();
        await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Begin(id, grid, scoringDate), options);
        if (Workflow.Patched("parallel-publication-cells"))
            await Task.WhenAll(PublicationInput.Horizons.Select(months =>
                Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Compute(id, grid, months, scoringDate), options)));
        else
            foreach (var months in PublicationInput.Horizons)
                await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Compute(id, grid, months, scoringDate), options);
        return await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Publish(id), options);
    }
}

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
[Workflow]
public sealed class GridPublicationWorkflow
{
    [WorkflowRun]
    public async Task<bool> RunAsync(PublicationInput snapshot)
    {
        var id = Workflow.NewGuid();
        var scoringDate = DateOnly.FromDateTime(Workflow.UtcNow);
        var options = PublicationWorkflow.BatchOptions();
        if (Workflow.Patched("unit-configuration-v1"))
        {
            var original = Workflow.Patched("reviewed-delivery-v1")
                ? await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Reconcile(snapshot), options)
                : snapshot;
            snapshot = await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Configure(original), options);
            await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.BeginConfigured(id, snapshot, original, scoringDate), options);
        }
        else
            await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.BeginGrid(id, snapshot, scoringDate), options);
        var work = from grid in snapshot.Grids
                   from horizon in PublicationInput.Horizons
                   select Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Compute(id, grid, horizon, scoringDate), options);
        await Task.WhenAll(work);
        return await Workflow.ExecuteActivityAsync((PublicationActivities a) => a.Publish(id), options);
    }
}

public sealed class PublicationActivities(PublicationStore store, ModelClient models, SourcePreparation? preparation = null)
{
    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [Activity]
    public Task<PublicationInput> Reconcile(PublicationInput input) =>
        preparation?.Reconcile(input, Cancellation) ?? Task.FromResult(input);

    private static CancellationToken Cancellation => ActivityExecutionContext.Current.CancellationToken;

    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [Activity]
    public Task<PublicationInput> Configure(PublicationInput input) => store.Configure(input, Cancellation);

    // @app-spec specs/application/technical/identity-and-access.md § Writer identity
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [Activity]
    public async Task BeginConfigured(Guid id, PublicationInput input, PublicationInput original, DateOnly scoringDate)
    {
        if (await store.Exists(id, Cancellation)) return;
        var identity = await models.Authenticate(Cancellation);
        await store.BeginGrid(id, input, scoringDate, identity.Authority, identity.Subject, Cancellation, original);
    }

    // @app-spec specs/application/technical/identity-and-access.md § Writer identity
    [Activity]
    public async Task BeginGrid(Guid id, PublicationInput input, DateOnly scoringDate)
    {
        if (await store.Exists(id, Cancellation)) return;
        var identity = await models.Authenticate(Cancellation);
        await store.BeginGrid(id, input, scoringDate, identity.Authority, identity.Subject, Cancellation);
    }

    // @app-spec specs/application/technical/identity-and-access.md § Writer identity
    [Activity]
    public async Task Begin(Guid id, ForecastGrid grid, DateOnly scoringDate)
    {
        if (await store.Exists(id, Cancellation)) return;
        var identity = await models.Authenticate(Cancellation);
        await store.Begin(id, grid, scoringDate, identity.Authority, identity.Subject, Cancellation);
    }

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Activity]
    public async Task Compute(Guid id, ForecastGrid grid, int months, DateOnly scoringDate)
    {
        if (await store.IsStaged(id, grid, months, Cancellation)) return;
        ForecastResult result;
        try
        {
            result = await OperationalSignal.Measure("materialization", "cell-" + months, ActivityExecutionContext.Current.Info.WorkflowId ?? id.ToString(), grid.Unit,
                () => new ForecastComputer(models).ComputeAsync(grid, months, scoringDate, Cancellation),
                attempt: ActivityExecutionContext.Current.Info.Attempt);
        }
        catch (ModelInferenceException problem)
        {
            throw new ApplicationFailureException(problem.Message, problem.Code);
        }
        await store.Stage(id, grid, result, Cancellation);
    }

    [Activity]
    public Task<bool> Publish(Guid id) => store.Publish(id, Cancellation, ActivityExecutionContext.Current.Info.WorkflowId);

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Publication decision
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
    [Activity]
    public async Task<string> RecordRun(string id, string unit, bool success, RefreshTrigger[] triggers)
    {
        OperationalSignal.Bind(await OperationalSignal.Capture(Cancellation));
        var result = await store.RecordRun(id, unit, success, triggers, Cancellation);
        foreach (var trigger in triggers)
            await OperationalSignal.Emit("materialization", trigger.Kind + "-" + result, id, unit,
                trigger.Request?.ToString(), success,
                Math.Max(0, (DateTime.UtcNow - trigger.First).TotalMilliseconds));
        return result;
    }
}
