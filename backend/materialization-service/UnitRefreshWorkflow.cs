using Temporalio.Workflows;
using Temporalio.Client;

namespace PriceHorizon.Materialization;

public sealed record UnitRefreshState(PublicationInput Inputs, DateTime NextDue, bool Pending = true,
    RefreshReceipt? LastRun = null, RefreshReceipt? LastScheduledRun = null,
    RefreshTrigger[]? Waiting = null, long AcceptedThrough = 0);

public sealed record RefreshTrigger(DateTime First, DateTime Last, string Kind, Guid? Request = null,
    string? Issuer = null, string? Subject = null, string? Source = null);

public sealed record RefreshReceipt(string RunId, DateTime? CoveredFrom, DateTime? CoveredThrough, bool Succeeded, string? Result = null);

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
    private readonly List<RefreshTrigger> waiting = [];
    private long acceptedThrough;
    private bool signaled;

    [WorkflowSignal]
    public Task ManualAsync(long sequence, RefreshTrigger trigger)
    {
        if (sequence > acceptedThrough)
        {
            acceptedThrough = sequence;
            waiting.Add(trigger);
            signaled = true;
        }
        return Task.CompletedTask;
    }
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
        if (state is not null)
            waiting.Add(new(Workflow.UtcNow, Workflow.UtcNow, refreshedInputs is null ? "manual" : "source",
                Source: refreshedInputs?.Validate().Evidence.Vintage));
        signaled = true;
        return Task.CompletedTask;
    }

    [WorkflowQuery]
    public UnitRefreshState? Status() => state;

    [WorkflowRun]
    public async Task RunAsync(UnitRefreshState initial)
    {
        state = initial;
        acceptedThrough = Math.Max(acceptedThrough, initial.AcceptedThrough);
        waiting.InsertRange(0, initial.Waiting ?? []);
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
            var history = Workflow.Patched("refresh-history-v1");
            if (due) waiting.Add(new(from!.Value, through!.Value, "scheduled"));
            var batch = waiting.ToArray();
            waiting.Clear();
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
            if (history)
            {
                var result = await Workflow.ExecuteActivityAsync((PublicationActivities a) =>
                    a.RecordRun(runId, snapshot.Validate().Unit, success, batch), new() { StartToCloseTimeout = TimeSpan.FromSeconds(30) });
                receipt = new(runId, batch.Min(x => (DateTime?)x.First), batch.Max(x => (DateTime?)x.Last), result == "published", result);
            }
            activeRunId = null;
            state = state with
            {
                LastRun = receipt,
                LastScheduledRun = due ? receipt with { CoveredFrom = from, CoveredThrough = through } : state.LastScheduledRun,
                Waiting = waiting.ToArray(),
                AcceptedThrough = acceptedThrough,
                Pending = signaled
            };
            if (Workflow.ContinueAsNewSuggested)
                throw Workflow.CreateContinueAsNewException((UnitRefreshWorkflow w) => w.RunAsync(state));
        }
    }
}
