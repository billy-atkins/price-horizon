using System.Globalization;
using System.Text.Json;
using System.Text.Json.Nodes;
using Npgsql;
using PriceHorizon.Predict;
using Temporalio.Activities;
using Temporalio.Common;
using Temporalio.Exceptions;
using Temporalio.Workflows;

namespace PriceHorizon.Query;

// @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
public sealed record QuestionSettings(string Version, decimal DeadZone, decimal WarningThreshold)
{
    public Dictionary<string, string>? PositionLabels { get; init; }
    public Dictionary<string, decimal>? Materiality { get; init; }
}
public sealed record ForecastRequest(string Unit, string Competitor, string Brand, string Market,
    LeadTime Lead, DateOnly ScoringDate, string ApplicationVersion, QuestionSettings? Settings, string? Decision = null);
public sealed record PublicationSnapshot(Guid Id, JsonElement Manifest, string[] ConflictedModels);
public sealed record ForecastBasis(Guid PublicationId, string Market, DateOnly Origin, DateOnly Target,
    DateOnly WindowStart, DateOnly WindowEnd, string Metric);
public sealed record LiveForecastKey(string Unit, string Competitor, string Brand, ForecastBasis Basis, string Duration,
    string Vintage, ModelPins Models, string ApplicationVersion, string ConfigurationVersion, string PublicationConfigurationVersion);
public sealed record SelectionResult(string Source, string? Reason = null, ForecastBasis? Basis = null,
    Guid? ForecastId = null, JsonElement? Forecast = null, LiveForecastKey? Key = null,
    PositionCandidate[]? Candidates = null, string? PositionFailure = null,
    SimulationResult? Simulation = null, OptionGroup[]? Groups = null,
    string? SimulationFailure = null, string? GroupingFailure = null);

// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
[Workflow]
public sealed class ForecastSelectionWorkflow
{
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    [WorkflowRun]
    public async Task<SelectionResult> RunAsync(ForecastRequest request)
    {
        var options = new ActivityOptions
        {
            StartToCloseTimeout = TimeSpan.FromSeconds(30), HeartbeatTimeout = TimeSpan.FromSeconds(5),
            CancellationType = ActivityCancellationType.WaitCancellationCompleted,
            RetryPolicy = new RetryPolicy { MaximumAttempts = 3, InitialInterval = TimeSpan.FromMilliseconds(200) }
        };
        var failure = "The published forecast inputs could not be read. Please try again.";
        try
        {
            var publication = await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.Capture(request.Unit), options);
            if (publication is null) return new("awaiting-publication", "This business unit is awaiting its first publication.");
            var root = publication.Manifest;
            var grid = root.GetProperty("grid");
            bool keyed = root.TryGetProperty("grids", out var grids);
            var members = (keyed ? grids.EnumerateArray().ToArray() : [grid]).Where(g =>
                g.GetProperty("Competitor").GetString() == request.Competitor && g.GetProperty("Brand").GetString() == request.Brand).ToArray();
            if (members.Length == 0) return new("untracked", "This competitor and brand are not tracked in the captured publication.");
            string market = request.Market;
            JsonElement member;
            var visited = new HashSet<string>(StringComparer.Ordinal);
            while ((member = members.FirstOrDefault(g => g.GetProperty("Market").GetString() == market)).ValueKind == JsonValueKind.Undefined)
            {
                if (!visited.Add(market) || !root.TryGetProperty("marketParents", out var parents) ||
                    parents.ValueKind != JsonValueKind.Object || !parents.TryGetProperty(market, out var parent) ||
                    parent.GetString() is not string next)
                    return new("no-grounded-market", "There is no grounded market or ancestor for this brand.");
                market = next;
            }
            var duration = request.Lead.Key();
            var horizons = root.GetProperty("horizons").Deserialize<int[]>()!;
            int months = horizons.FirstOrDefault(h => new LeadTime(h, "month").Key() == duration);
            var evidence = member.GetProperty("Evidence");
            var origin = evidence.GetProperty("Snapshot").Deserialize<DateOnly>();
            var metric = evidence.GetProperty("PriceBasis").GetString()!;
            async Task<SelectionResult> Success(string source, ForecastBasis basis, JsonElement forecast,
                Guid? id = null, LiveForecastKey? key = null)
            {
                var selected = new SelectionResult(source, Basis: basis, ForecastId: id, Forecast: forecast, Key: key);
                if (request.Decision is not ("Strategic" or "Tactical")) return selected;
                var labels = request.Settings?.PositionLabels;
                try
                {
                    var candidates = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.PositionForecast(request.Decision, basis, member, forecast, labels), options);
                    selected = selected with { Candidates = candidates };
                }
                catch (ActivityFailureException) when (!Workflow.CancellationToken.IsCancellationRequested)
                {
                    return selected with { PositionFailure = "Position and Simulate are unavailable. The forecast is available." };
                }
                if (!Workflow.Patched("question-simulation-v1")) return selected;
                try
                {
                    var simulation = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.Simulate(request, selected, member), options);
                    selected = selected with { Simulation = simulation };
                }
                catch (ActivityFailureException) when (!Workflow.CancellationToken.IsCancellationRequested)
                {
                    return selected with { SimulationFailure = "Simulation is unavailable. The positioned options are available." };
                }
                var limits = request.Settings?.Materiality;
                try
                {
                    var groups = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.Consolidate(selected.Candidates!, selected.Simulation!, limits), options);
                    return selected with { Groups = groups };
                }
                catch (ActivityFailureException) when (!Workflow.CancellationToken.IsCancellationRequested)
                {
                    return selected with { GroupingFailure = "Grouping is unavailable. Individual simulated outcomes are available in seed order." };
                }
            }
            if (months > 0)
            {
                failure = "The scheduled forecast could not be retrieved. Please try again.";
                var cell = new ScheduledCell(request.Competitor, request.Brand, market, months);
                var row = keyed
                    ? await Workflow.ExecuteActivityAsync((PublishedForecasts a) => a.ReadCellAsync(request.Unit, publication.Id, cell), options)
                    : await Workflow.ExecuteActivityAsync((PublishedForecasts a) => a.ReadAsync(request.Unit, publication.Id, months), options);
                var value = row.Result;
                var basis = new ForecastBasis(publication.Id, market, origin, value.GetProperty("Target").Deserialize<DateOnly>(),
                    value.GetProperty("WindowStart").Deserialize<DateOnly>(), value.GetProperty("WindowEnd").Deserialize<DateOnly>(), metric);
                return await Success("published-cell", basis, value, row.ForecastId);
            }
            var window = ForecastWindow.Resolve(evidence.Deserialize<Evidence>()!, request.Lead);
            if (window is null)
                return new("unresolved-observation-window", $"No unique observation window for {request.Lead.Amount} {request.Lead.Unit} from {origin:yyyy-MM-dd} in {market}.");
            var pins = PublishedForecasts.ReadPins(member, publication.ConflictedModels);
            // Unknown support takes precedence over an explicitly unsupported second model.
            string? unsupported = null;
            foreach (var name in new[] { "list-price", "promotion-depth" })
            {
                pins.TryGetValue(name, out var pin);
                var support = pin?.Declaration?.Evaluate(pin.Version, request.Lead) ?? LeadTimeSupport.Unknown;
                var detail = $"{name}/{pin?.Version ?? "unknown"} at {request.Lead.Amount} {request.Lead.Unit}";
                if (support == LeadTimeSupport.Unknown) return new("unknown-model-support", $"Cannot verify support for {detail}.");
                if (support == LeadTimeSupport.Unsupported) unsupported ??= detail;
            }
            if (unsupported is not null) return new("unsupported-lead-time", $"Unsupported lead time for {unsupported}.");
            var liveBasis = new ForecastBasis(publication.Id, market, origin, window.Target, window.Start, window.End, metric);
            var publishedConfig = member.GetProperty("ConfigurationVersion").GetString()!;
            var key = new LiveForecastKey(request.Unit, request.Competitor, request.Brand, liveBasis, duration!,
                evidence.GetProperty("Vintage").GetString()!, member.GetProperty("Models").Deserialize<ModelPins>()!, request.ApplicationVersion,
                request.Settings?.Version ?? publishedConfig, publishedConfig);
            var stored = await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.FindCommitted(key), options);
            if (stored is not null) return await Success("stored-live", liveBasis, stored.Result, stored.ForecastId, key);
            var predictInputs = member.Deserialize<JsonObject>()!;
            predictInputs.Remove(nameof(ForecastGrid.OwnBrandOrigin));
            predictInputs.Remove(nameof(ForecastGrid.PositionMatch));
            predictInputs.Remove(nameof(ForecastGrid.Simulation));
            var selected = predictInputs.Deserialize<ForecastGrid>()!;
            if (request.Settings is { } settings)
                selected = selected with { DeadZone = settings.DeadZone, WarningThreshold = settings.WarningThreshold,
                    ConfigurationVersion = settings.Version };
            selected = selected with { ApplicationVersion = request.ApplicationVersion };
            failure = "The live forecast or its rationale could not be calculated. Please try again.";
            var result = await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.Compute(selected, request.Lead, request.ScoringDate), options);
            return await Success("private-live", liveBasis, result, key: key);
        }
        catch (ActivityFailureException ex) when (!Workflow.CancellationToken.IsCancellationRequested)
        {
            if (ex.InnerException is ApplicationFailureException { ErrorType: "forecast-calculation" } error)
                failure = error.Message;
            return new("predict-failed", failure);
        }
        catch (Exception ex) when (ex is JsonException or InvalidOperationException or KeyNotFoundException or FormatException)
        {
            return new("predict-failed", "The captured forecast evidence is incomplete. Please try again.");
        }
    }
}

public sealed class SelectionActivities(NpgsqlDataSource publicationDb, NpgsqlDataSource queryDb, IModelInference inference)
{
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Activity]
    public Task<SimulationResult> Simulate(ForecastRequest question, SelectionResult selected, JsonElement member) =>
        PublishedForecasts.WithHeartbeat(ct => Simulation.Project(inference, question, selected, member.Deserialize<ForecastGrid>()!, ct));

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
    [Activity]
    public OptionGroup[] Consolidate(PositionCandidate[] candidates, SimulationResult simulation, Dictionary<string,decimal>? limits) =>
        Simulation.Group(candidates, simulation, limits);

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine
    [Activity]
    public PositionCandidate[] PositionForecast(string decision, ForecastBasis basis, JsonElement member,
        JsonElement forecast, Dictionary<string, string>? labels) =>
        Position.Evaluate(decision, basis, member.GetProperty("Evidence").GetProperty("Currency").GetString()!,
            member.TryGetProperty("OwnBrandOrigin", out var own) ? own.Deserialize<OriginPrice>() : null,
            member.TryGetProperty("PositionMatch", out var match) ? match.Deserialize<ComparableMatch>() : null,
            forecast, labels);

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    [Activity("CaptureForecastSelection")]
    public Task<PublicationSnapshot?> Capture(string unit) => PublishedForecasts.WithHeartbeat(async ct =>
    {
        await using var cmd = publicationDb.CreateCommand(
            "SELECT publication_id, manifest, conflicting_models FROM current_forecast_publications WHERE unit_id=$1");
        cmd.Parameters.AddWithValue(unit);
        await using var row = await cmd.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return null;
        using var manifest = JsonDocument.Parse(row.GetString(1));
        return new PublicationSnapshot(row.GetGuid(0), manifest.RootElement.Clone(), row.GetFieldValue<string[]>(2));
    });

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    [Activity]
    public Task<PublishedCell?> FindCommitted(LiveForecastKey key) => PublishedForecasts.WithHeartbeat(async ct =>
    {
        await using var cmd = queryDb.CreateCommand("SELECT forecast_id,result FROM query_intake.committed_live_forecast WHERE pinned_key=$1::jsonb");
        cmd.Parameters.AddWithValue(JsonSerializer.Serialize(key));
        await using var row = await cmd.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return null;
        using var result = JsonDocument.Parse(row.GetString(1));
        return new PublishedCell(key.Basis.PublicationId, row.GetGuid(0), result.RootElement.Clone());
    });

    [Activity]
    public Task<JsonElement> Compute(ForecastGrid grid, LeadTime lead, DateOnly scoringDate) => PublishedForecasts.WithHeartbeat(async ct =>
    {
        try { return JsonSerializer.SerializeToElement(await new ForecastComputer(inference).ComputeAsync(grid, lead, scoringDate, ct)); }
        catch (ModelInferenceException ex)
        {
            throw new ApplicationFailureException($"Model inference failed ({ex.Code}). Please try again.", "forecast-calculation");
        }
        catch (InvalidDataException ex)
        {
            throw new ApplicationFailureException($"Forecast calculation failed. {ex.Message} Please try again.", "forecast-calculation");
        }
    });
}
