using Temporalio.Workflows;
using Temporalio.Client;

namespace PriceHorizon.Materialization;

public sealed record UnitRefreshState(PublicationInput Inputs, DateTime NextDue, bool Pending = true,
    RefreshReceipt? LastRun = null, RefreshReceipt? LastScheduledRun = null);

public sealed record RefreshReceipt(string RunId, DateTime? CoveredFrom, DateTime? CoveredThrough, bool Succeeded);

public sealed record UnitRefreshProgress(string? ActiveRunId, bool Queued, RefreshReceipt? LastCompleted);

public static class UnitRefreshClient
{
    public static string Id(string unit) => $"materialization-refresh/{unit}";

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    public static async Task SourceRefreshedAsync(ITemporalClient client, PublicationInput inputs, DateTime nextDue)
    {
        if (nextDue.Kind != DateTimeKind.Utc) throw new ArgumentException("The due time must be UTC.", nameof(nextDue));
        var unit = inputs.Validate().Unit;
        var options = new WorkflowOptions(Id(unit), PublicationWorkflow.Queue)
        {
            StartSignal = "Request",
            StartSignalArgs = [inputs]
        };
        await client.StartWorkflowAsync((UnitRefreshWorkflow w) => w.RunAsync(new(inputs, nextDue, true, null, null)), options);
    }

    public static Task RequestAuthorizedAsync(ITemporalClient client, string unit) =>
        client.GetWorkflowHandle<UnitRefreshWorkflow>(Id(unit)).SignalAsync(w => w.RequestAsync(null));
}

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
[Workflow]
public sealed class UnitRefreshWorkflow
{
    private UnitRefreshState? state;
    private readonly List<PublicationInput> earlyUpdates = [];
    private bool signaled;
    private string? activeRunId;

    [WorkflowQuery]
    public UnitRefreshProgress Progress() => new(activeRunId, signaled || state?.Pending == true, state?.LastRun);

    [WorkflowSignal]
    public Task RequestAsync(PublicationInput? refreshedInputs = null)
    {
        if (refreshedInputs is not null)
        {
            if (state is null) earlyUpdates.Add(refreshedInputs);
            else if (refreshedInputs.Validate().Unit == state.Inputs.Validate().Unit)
                state = state with { Inputs = refreshedInputs };
            else throw new Temporalio.Exceptions.ApplicationFailureException("Refresh unit mismatch.", nonRetryable: true);
        }
        signaled = true;
        return Task.CompletedTask;
    }

    [WorkflowQuery]
    public UnitRefreshState? Status() => state;

    [WorkflowRun]
    public async Task RunAsync(UnitRefreshState initial)
    {
        state = initial;
        foreach (var update in earlyUpdates)
            await RequestAsync(update);
        while (true)
        {
            var wait = state.NextDue - Workflow.UtcNow;
            if (!state.Pending && !signaled && wait > TimeSpan.Zero)
                await Workflow.WaitConditionAsync(() => signaled, wait);
            var start = Workflow.UtcNow;
            var due = state.NextDue <= start;
            var from = due ? state.NextDue : (DateTime?)null;
            var through = due ? state.NextDue.AddDays(Math.Floor((start - state.NextDue).TotalDays)) : (DateTime?)null;
            var snapshot = state.Inputs;
            state = state with { Pending = false, NextDue = through?.AddDays(1) ?? state.NextDue };
            signaled = false;
            var runId = Workflow.NewGuid().ToString();
            activeRunId = runId;
            bool success;
            try
            {
                success = await Workflow.ExecuteChildWorkflowAsync((GridPublicationWorkflow w) => w.RunAsync(snapshot),
                    new() { Id = runId });
            }
            catch (Temporalio.Exceptions.ChildWorkflowFailureException) when (!Workflow.CancellationToken.IsCancellationRequested)
            {
                success = false;
            }
            var receipt = new RefreshReceipt(runId, from, through, success);
            activeRunId = null;
            state = state with
            {
                LastRun = receipt,
                LastScheduledRun = due ? receipt : state.LastScheduledRun,
                Pending = signaled
            };
            if (Workflow.ContinueAsNewSuggested)
                throw Workflow.CreateContinueAsNewException((UnitRefreshWorkflow w) => w.RunAsync(state));
        }
    }
}
