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
// @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
public sealed record QuestionSettings(string Version, decimal DeadZone, decimal WarningThreshold)
{
    public Dictionary<string, string>? CompetitorNames { get; init; }
    public Dictionary<string, string>? PositionLabels { get; init; }
    public Dictionary<string, decimal>? Materiality { get; init; }
}
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
internal sealed class QuestionConfiguration(IConfiguration configuration, string unit)
{
    private readonly Microsoft.Extensions.Primitives.IChangeToken revision = configuration.GetReloadToken();
    private readonly string version = configuration["QUERY_APPLICATION_VERSION"]
        ?? throw new InvalidOperationException("Missing Query version.");
    private readonly QuestionSettings? settings = configuration.GetSection("ForecastSettings").GetSection(unit).Get<QuestionSettings>();

    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    public QuestionSettings Resolve(JsonObject overrides, JsonElement manifest)
    {
        var grid = manifest.GetProperty("grid");
        overrides["DeadZone"] ??= settings?.DeadZone ?? grid.GetProperty("DeadZone").GetDecimal();
        overrides["WarningThreshold"] ??= settings?.WarningThreshold ?? grid.GetProperty("WarningThreshold").GetDecimal();
        var resolved = overrides.Deserialize<QuestionSettings>(
            new JsonSerializerOptions { RespectRequiredConstructorParameters = true, RespectNullableAnnotations = true })!;
        return resolved with
        {
            Materiality = Merge(settings?.Materiality, resolved.Materiality),
            PositionLabels = Merge(settings?.PositionLabels, resolved.PositionLabels),
            CompetitorNames = Merge(settings?.CompetitorNames, resolved.CompetitorNames)
        };

        static Dictionary<string,T>? Merge<T>(Dictionary<string,T>? defaults, Dictionary<string,T>? edits)
        {
            if (defaults == null) return edits;
            var values = new Dictionary<string,T>(defaults);
            foreach (var entry in edits ?? []) values[entry.Key] = entry.Value;
            return values;
        }
    }

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Release activation
    public PublicationSnapshot Complete(Guid id, JsonElement manifest, string[] conflicts, DateOnly date, BrandInputs[] prices,
        QuestionSettings? unitSettings = null, string? activeVersion = null)
    {
        if (revision.HasChanged) throw new InvalidOperationException("Settings changed during capture.");
        return new(id, manifest, conflicts, activeVersion ?? version, unitSettings ?? settings, date, prices);
    }
}

public sealed record ForecastRequest(string Unit, string Competitor, string Brand, string Market,
    LeadTime Lead, DateOnly ScoringDate = default, string ApplicationVersion = "", QuestionSettings? Settings = null,
    string? Decision = null)
{
    // Region reads and collision retries use the question's original capture.
    public PublicationSnapshot? RetryCapture { get; init; }
    public QueryAuthority? Authority { get; init; }
}
// @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
public sealed record QueryAuthority(string Unit, string Issuer, string Subject, string[] Groups, long Expires)
{
    public OperationalSignal.Release? Execution { get; init; }

    public async Task RequireAsync(NpgsqlDataSource db, string unit, CancellationToken ct)
    {
        await using var check = db.CreateCommand("""
            SELECT EXISTS(SELECT FROM control_plane.unit_claim_mapping m
                JOIN control_plane.business_unit u ON u.id=m.business_unit_id
                WHERE u.code=$1 AND m.role='query_user' AND m.claim_value=ANY($2))
            """);
        check.Parameters.AddWithValue(unit);
        check.Parameters.AddWithValue(Groups);
        if (Unit != unit || string.IsNullOrWhiteSpace(Subject) || string.IsNullOrWhiteSpace(Issuer) ||
            await check.ExecuteScalarAsync(ct) is not true || Expires <= DateTimeOffset.UtcNow.ToUnixTimeSeconds())
            throw new ApplicationFailureException("Query access denied.", "query-denied", nonRetryable: true);
    }
}

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
internal sealed class DelegatedInference(IModelInference models, NpgsqlDataSource db, string unit, QueryAuthority authority) : IModelInference
{
    public async Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct)
    {
        Task Verify(CancellationToken token) => authority.RequireAsync(db, unit, token);
        await Verify(ct);
        try
        {
            return models is ModelClient client
                ? await client.InvokeAuthorizedAsync(model, version, inputs, ct, Verify)
                : await models.InvokeAsync(model, version, inputs, ct);
        }
        catch (HttpRequestException error) when (error.StatusCode is System.Net.HttpStatusCode.Unauthorized or System.Net.HttpStatusCode.Forbidden)
        {
            throw new ApplicationFailureException("Inference access denied.", "query-denied", nonRetryable: true);
        }
    }
}

public sealed record Narration(string Model, bool RangeFirst, string Driver);
public sealed record BrandInputs(OriginPrice Observation, decimal[] MarginTargets);
public sealed record PublicationSnapshot(Guid Id, JsonElement Manifest, string[] ConflictedModels,
    string ApplicationVersion, QuestionSettings? Settings, DateOnly ScoringDate, BrandInputs[] Prices);
public sealed record DatedObservations(decimal StartingPrice, decimal Rebate, decimal Surcharge,
    string RebateSource, string SurchargeSource, DateOnly RebateObservedOn, DateOnly SurchargeObservedOn,
    Observation[] ListPrices, Observation[] Promotions);

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
public sealed record QuestionPrice(OriginPrice? Observation, string? UnavailableReason, decimal[] MarginTargets)
{
    public static QuestionPrice Resolve(BrandInputs? inputs, ForecastBasis basis, string currency)
    {
        var price = inputs?.Observation;
        string? reason = price switch
        {
            null => "Own-brand observation unavailable for this market.",
            { EffectivePrice: null or < 0 } => "Own-brand effective price missing or invalid.",
            _ when price.Currency != currency || price.PriceBasis != basis.Metric || price.Market != basis.Market =>
                "Own-brand price unavailable on the selected basis.",
            _ when string.IsNullOrWhiteSpace(price.Source) || string.IsNullOrWhiteSpace(price.ProductId) =>
                "Own-brand price has no verifiable source or product.",
            _ => null
        };
        return new(reason is null ? price : null, reason, inputs?.MarginTargets ?? []);
    }
}
public sealed record ForecastBasis(Guid PublicationId, string Market, DateOnly Origin, DateOnly Target,
    DateOnly WindowStart, DateOnly WindowEnd, string Metric);
public sealed record LiveForecastKey(string Unit, string Competitor, string Brand, ForecastBasis Basis, string Duration,
    string Vintage, ModelPins Models, string ApplicationVersion, string ConfigurationVersion, string PublicationConfigurationVersion);
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record LocalMeasure(string CandidateId, string Metric, string Market, string ParentMarket,
    DateOnly Start, DateOnly End, string Unit, decimal? Estimate, string? Reason,
    decimal? ParentValue, string? ParentSource, JsonElement? Evidence);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record SelectionResult(string Source, string? Reason = null, ForecastBasis? Basis = null,
    Guid? ForecastId = null, JsonElement? Forecast = null, LiveForecastKey? Key = null,
    PositionCandidate[]? Candidates = null, string? PositionFailure = null,
    SimulationResult? Simulation = null, OptionGroup[]? Groups = null,
    string? SimulationFailure = null, string? GroupingFailure = null, QuestionPrice? Price = null, ForecastRequest? Question = null,
    PublicationSnapshot? PrivateCapture = null, string? Currency = null, Narration? Narrative = null,
    SelectionResult[]? Regions = null, Dictionary<string,string>? MarketParents = null,
    JsonElement? LocalComponents = null, decimal? LocalRate = null, LocalMeasure[]? LocalMeasures = null);

// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
[Workflow]
public sealed class ForecastSelectionWorkflow
{
    // @app-spec specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    internal static LocalMeasure[] ResolveLocal(SelectionResult selected, JsonElement member, JsonElement manifest)
    {
        var basis = selected.Basis!;
        var market = selected.Question!.Market;
        var match = member.TryGetProperty("PositionMatch", out var position) ? position.Deserialize<ComparableMatch>() : null;
        JsonElement[] inputs = manifest.TryGetProperty("localMeasures", out var rows) && rows.ValueKind == JsonValueKind.Array
            ? rows.EnumerateArray().ToArray() : [];
        var results = new List<LocalMeasure>();
        foreach (var outcome in selected.Simulation!.Outcomes)
        foreach (var metric in new[] { "volume", "margin", "share" })
        {
            var parent = outcome.Metrics[metric];
            var unit = parent.Unit;
            var additive = metric == "volume" || metric == "margin" && unit == selected.Currency;
            var source = parent.Value.HasValue && !string.IsNullOrWhiteSpace(parent.Calculation) ? parent.Calculation : null;
            var value = source == null ? null : parent.Value;
            var scoped = inputs.Where(p => p.GetProperty("Market").GetString() == market &&
                p.GetProperty("ParentMarket").GetString() == basis.Market &&
                p.GetProperty("Brand").GetString() == outcome.Brand && p.GetProperty("Competitor").GetString() == outcome.Competitor &&
                p.GetProperty("Category").GetString() == outcome.Category && p.GetProperty("CandidateId").GetString() == outcome.CandidateId &&
                p.GetProperty("Metric").GetString() == metric && p.GetProperty("WindowStart").Deserialize<DateOnly>() == basis.WindowStart &&
                p.GetProperty("WindowEnd").Deserialize<DateOnly>() == basis.WindowEnd &&
                !string.IsNullOrWhiteSpace(p.GetProperty("Population").GetString())).ToArray();
            var reasons = new List<string>();
            decimal? estimate = null;
            JsonElement? evidence = null;
            var local = scoped.Length == 1 ? scoped[0].GetProperty("Match").Deserialize<ComparableMatch>() : null;
            if (local?.Status != "accepted" || local.Market != market || match?.Status != "accepted" ||
                match.Market != basis.Market || string.IsNullOrWhiteSpace(local.OwnProductId) ||
                string.IsNullOrWhiteSpace(local.CompetitorProductId) || local.OwnProductId != match.OwnProductId ||
                local.CompetitorProductId != match.CompetitorProductId || local.OwnProductId != selected.Price?.Observation?.ProductId)
                reasons.Add("Local product or geography match is unresolved. Local comparisons and dependent simulations are unavailable.");
            try
            {
                if (additive)
                {
                    var allocation = scoped.Length == 1 ? scoped[0].GetProperty("Allocation") : default;
                    if (allocation.ValueKind == JsonValueKind.Object && allocation.GetProperty("Kind").GetString() is "population" or "retail-footprint" &&
                        allocation.GetProperty("AsOf").Deserialize<DateOnly>() is var date && date != default && date <= basis.Origin &&
                        !string.IsNullOrWhiteSpace(allocation.GetProperty("Version").GetString()) &&
                        !string.IsNullOrWhiteSpace(allocation.GetProperty("Source").GetString()) &&
                        allocation.GetProperty("Weight").GetDecimal() is var weight && weight is >= 0 and <= 1)
                    {
                        evidence = scoped[0];
                        if (reasons.Count == 0) estimate = value * weight;
                    }
                    else reasons.Add("A dated, versioned population or retail-footprint allocation weight is missing or incompatible.");
                }
                else
                {
                    var n = scoped.Length == 1 ? scoped[0].GetProperty("Numerator") : default;
                    var d = scoped.Length == 1 ? scoped[0].GetProperty("Denominator") : default;
                    var perUnit = unit == selected.Currency + "/unit";
                    var numeratorUnit = metric == "share" ? "units" : selected.Currency;
                    var denominatorUnit = metric == "share" || perUnit ? "units" : selected.Currency;
                    if ((perUnit || unit is "fraction" or "percent") && n.ValueKind == JsonValueKind.Object && d.ValueKind == JsonValueKind.Object &&
                        n.GetProperty("Unit").GetString() == numeratorUnit && d.GetProperty("Unit").GetString() == denominatorUnit &&
                        !string.IsNullOrWhiteSpace(n.GetProperty("Source").GetString()) && !string.IsNullOrWhiteSpace(d.GetProperty("Source").GetString()) &&
                        d.GetProperty("Value").GetDecimal() is var denominator && denominator > 0 &&
                        n.GetProperty("Value").GetDecimal() is var numerator && (metric != "share" || numerator >= 0 && numerator <= denominator))
                    {
                        evidence = scoped[0];
                        if (reasons.Count == 0) estimate = numerator / denominator * (unit == "percent" ? 100 : 1);
                    }
                    else reasons.Add("Compatible local components with a positive denominator are unavailable.");
                }
            }
            catch (OverflowException) { reasons.Add("The local estimate exceeds the supported numeric range."); }
            if (estimate is null && value is null) reasons.Add($"Parent {metric} unavailable. {parent.Reason}");
            results.Add(new(outcome.CandidateId, metric, market, basis.Market, basis.WindowStart, basis.WindowEnd, unit,
                estimate, reasons.Count == 0 ? null : string.Join(" ", reasons), value, source, evidence));
        }
        return results.ToArray();
    }

    // @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Open Questions
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live input readiness
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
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
            var publication = request.RetryCapture ?? await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.Capture(request.Unit, request.Brand, request.Authority), options);
            if (publication is null) return new("awaiting-publication", "This business unit is awaiting its first publication.");
            request = request with
            {
                RetryCapture = null, ScoringDate = publication.ScoringDate,
                ApplicationVersion = publication.ApplicationVersion,
                Settings = publication.Settings
            };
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
            var publishedConfig = member.GetProperty("ConfigurationVersion").GetString()!;
            if (request.Settings is null)
                request = request with { Settings = new(publishedConfig, member.GetProperty("DeadZone").GetDecimal(),
                    member.GetProperty("WarningThreshold").GetDecimal()) };
            var duration = request.Lead.Key();
            var horizons = root.GetProperty("horizons").Deserialize<int[]>()!;
            int months = horizons.FirstOrDefault(h => new LeadTime(h, "month").Key() == duration);
            var evidence = member.GetProperty("Evidence");
            var origin = evidence.GetProperty("Snapshot").Deserialize<DateOnly>();
            var metric = evidence.GetProperty("PriceBasis").GetString()!;
            async Task<SelectionResult> Success(string source, ForecastBasis basis, JsonElement forecast,
                Guid? id = null, LiveForecastKey? key = null)
            {
                var price = QuestionPrice.Resolve(publication.Prices.SingleOrDefault(p => p.Observation.Market == market),
                    basis, evidence.GetProperty("Currency").GetString()!);
                var selected = new SelectionResult(source, Basis: basis, ForecastId: id, Forecast: forecast, Key: key,
                    Price: price, Question: request, Currency: evidence.GetProperty("Currency").GetString(),
                    PrivateCapture: source == "private-live" ? publication : null);
                if (request.Decision is not ("Strategic" or "Tactical")) return selected;
                if (Workflow.Patched("reported-regions-v1"))
                {
                    var parents = root.TryGetProperty("marketParents", out var links)
                        ? links.Deserialize<Dictionary<string,string>>() ?? [] : new Dictionary<string,string>();
                    // Each regional read uses the same selector with no Position or Simulate work.
                    async Task<SelectionResult> Regional(string name)
                    {
                        var local = request with { Market = name, Decision = null, RetryCapture = publication };
                        var region = await RunAsync(local);
                        return region with { Question = region.Question ?? local with { RetryCapture = null }, PrivateCapture = null };
                    }
                    var others = await Task.WhenAll(members.Select(m => m.GetProperty("Market").GetString()!)
                        .Where(name => name != market).Order(StringComparer.Ordinal).Select(Regional));
                    if (others.FirstOrDefault(o => o.Source == "query-denied") is { } denied) return denied;
                    selected = selected with { Regions = others, MarketParents = parents,
                        PrivateCapture = source == "private-live" || others.Any(r => r.Source == "private-live") ? publication : null };
                    if (request.Market != market && root.TryGetProperty("localPrices", out var prices) && prices.ValueKind == JsonValueKind.Array)
                    {
                        var matches = prices.EnumerateArray().Where(p => p.GetProperty("Market").GetString() == request.Market &&
                            p.GetProperty("Brand").GetString() == request.Brand && p.GetProperty("Competitor").GetString() == request.Competitor &&
                            p.GetProperty("WindowStart").Deserialize<DateOnly>() == basis.WindowStart && p.GetProperty("WindowEnd").Deserialize<DateOnly>() == basis.WindowEnd &&
                            p.GetProperty("Currency").GetString() == selected.Currency && p.GetProperty("PriceBasis").GetString() == basis.Metric &&
                            !string.IsNullOrWhiteSpace(p.GetProperty("RevenueSource").GetString()) &&
                            !string.IsNullOrWhiteSpace(p.GetProperty("UnitsSource").GetString()) &&
                            p.GetProperty("Units").GetDecimal() > 0 && p.GetProperty("Revenue").GetDecimal() >= 0).ToArray();
                        if (matches is [var components])
                        {
                            try
                            {
                                var rate = components.GetProperty("Revenue").GetDecimal() / components.GetProperty("Units").GetDecimal();
                                selected = selected with { LocalComponents = components, LocalRate = rate };
                            }
                            catch (OverflowException) { /* The local rate is outside the supported range. */ }
                        }
                    }
                }
                var labels = request.Settings?.PositionLabels;
                try
                {
                    var candidates = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.PositionForecast(request.Decision, basis, member, forecast, labels, price.Observation, request.Authority), options);
                    selected = selected with { Candidates = candidates };
                }
                catch (ActivityFailureException error) when (!Workflow.CancellationToken.IsCancellationRequested &&
                    error.InnerException is not ApplicationFailureException { ErrorType: "query-denied" })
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
                catch (ActivityFailureException error) when (!Workflow.CancellationToken.IsCancellationRequested &&
                    error.InnerException is not ApplicationFailureException { ErrorType: "query-denied" })
                {
                    return selected with { SimulationFailure = "Simulation is unavailable. The positioned options are available." };
                }
                if (request.Market != market && Workflow.Patched("local-measures-v1"))
                    selected = selected with { LocalMeasures = ResolveLocal(selected, member, root) };
                var limits = request.Settings?.Materiality;
                try
                {
                    var groups = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.Consolidate(selected.Candidates!, selected.Simulation!, limits, request.Authority), options);
                    selected = selected with { Groups = groups };
                }
                catch (ActivityFailureException error) when (!Workflow.CancellationToken.IsCancellationRequested &&
                    error.InnerException is not ApplicationFailureException { ErrorType: "query-denied" })
                {
                    selected = selected with { GroupingFailure = "Grouping is unavailable. Individual simulated outcomes are available in seed order." };
                }
                if (!Workflow.Patched("answer-narration-v1")) return selected;
                try
                {
                    var wording = await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.Narrate(forecast.GetProperty("Rationale"), request.Unit, request.Authority), options);
                    return selected with { Narrative = wording };
                }
                catch (ActivityFailureException error) when (!Workflow.CancellationToken.IsCancellationRequested &&
                    error.InnerException is not ApplicationFailureException { ErrorType: "query-denied" })
                {
                    return selected;
                }
            }
            if (months > 0)
            {
                failure = "The scheduled forecast could not be retrieved. Please try again.";
                var cell = new ScheduledCell(request.Competitor, request.Brand, market, months);
                var row = request.Authority is { } authority
                    ? await Workflow.ExecuteActivityAsync((SelectionActivities a) =>
                        a.ReadAuthorizedCell(request.Unit, publication.Id, keyed ? cell : null, months, authority), options)
                    : keyed
                    ? await Workflow.ExecuteActivityAsync((PublishedForecasts a) => a.ReadCellAsync(request.Unit, publication.Id, cell), options)
                    : await Workflow.ExecuteActivityAsync((PublishedForecasts a) => a.ReadAsync(request.Unit, publication.Id, months), options);
                var value = row.Result;
                var basis = new ForecastBasis(publication.Id, market, origin, value.GetProperty("Target").Deserialize<DateOnly>(),
                    value.GetProperty("WindowStart").Deserialize<DateOnly>(), value.GetProperty("WindowEnd").Deserialize<DateOnly>(), metric);
                return await Success("published-cell", basis, value, row.ForecastId);
            }
            var metadata = evidence.Deserialize<JsonObject>()!;
            foreach (var property in typeof(DatedObservations).GetProperties())
                metadata.Remove(property.Name);
            metadata.Remove(nameof(Evidence.Signals));
            metadata.Remove(nameof(Evidence.AdjustmentTerms));
            var window = ForecastWindow.Resolve(metadata.Deserialize<Evidence>()!, request.Lead);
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
            var key = new LiveForecastKey(request.Unit, request.Competitor, request.Brand, liveBasis, duration!,
                evidence.GetProperty("Vintage").GetString()!, member.GetProperty("Models").Deserialize<ModelPins>()!, request.ApplicationVersion,
                request.Settings.Version, publishedConfig);
            var stored = await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.FindCommitted(key, request.Authority), options);
            if (stored is not null) return await Success("stored-live", liveBasis, stored.Result, stored.ForecastId, key);
            var observations = Workflow.ExecuteActivityAsync((SelectionActivities a) => a.ReadObservations(key, request.Authority), options);
            var terms = Workflow.ExecuteActivityAsync((SelectionActivities a) => a.ReadTerms(key, request.Authority), options);
            var signals = Workflow.ExecuteActivityAsync((SelectionActivities a) => a.ReadSignals(key, request.Authority), options);
            await Task.WhenAll(observations, terms, signals);
            if (await observations is not { ListPrices.Length: > 0, Promotions.Length: > 0 } series)
                return new("predict-failed", "Missing comparable observations at the captured vintage.");
            var predictInputs = member.Deserialize<JsonObject>()!;
            predictInputs.Remove(nameof(ForecastGrid.OwnBrandOrigin));
            predictInputs.Remove(nameof(ForecastGrid.PositionMatch));
            predictInputs.Remove(nameof(ForecastGrid.Simulation));
            predictInputs[nameof(ForecastGrid.Evidence)] = metadata;
            foreach (var field in JsonSerializer.SerializeToElement(series).EnumerateObject())
                metadata[field.Name] = JsonNode.Parse(field.Value.GetRawText());
            metadata[nameof(Evidence.AdjustmentTerms)] = JsonSerializer.SerializeToNode(await terms);
            metadata[nameof(Evidence.Signals)] = JsonSerializer.SerializeToNode(await signals);
            var selected = predictInputs.Deserialize<ForecastGrid>()!;
            selected = selected with
            {
                DeadZone = request.Settings.DeadZone, WarningThreshold = request.Settings.WarningThreshold,
                ConfigurationVersion = request.Settings.Version, ApplicationVersion = request.ApplicationVersion
            };
            failure = "The live forecast or its rationale could not be calculated. Please try again.";
            var result = await Workflow.ExecuteActivityAsync((SelectionActivities a) => a.Compute(selected, request.Lead, request.ScoringDate, request.Authority), options);
            return await Success("private-live", liveBasis, result, key: key);
        }
        catch (ActivityFailureException ex) when (!Workflow.CancellationToken.IsCancellationRequested)
        {
            if (ex.InnerException is ApplicationFailureException { ErrorType: "query-denied" })
                return new("query-denied", "Query access denied.");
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

public sealed class SelectionActivities(NpgsqlDataSource publicationDb, NpgsqlDataSource queryDb, IModelInference inference,
    IConfiguration configuration, IHttpClientFactory clients)
{
    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Activity]
    public Task<Narration> Narrate(JsonElement rationale, string unit = "", QueryAuthority? authority = null) =>
        TraceStep("narrative", unit, () => PublishedForecasts.WithHeartbeat(ct => RenderAsync(rationale, unit, authority, ct)), authority);

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    private static Task<T> TraceStep<T>(string step, string unit, Func<Task<T>> work, QueryAuthority? authority = null)
    {
        if (!ActivityExecutionContext.HasCurrent) return work();
        var info = ActivityExecutionContext.Current.Info;
        return OperationalSignal.Measure("query", step, info.WorkflowId ?? info.ActivityId, unit, work, attempt: info.Attempt, execution: authority?.Execution);
    }

    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    internal async Task<Narration> RenderAsync(JsonElement rationale, string unit, QueryAuthority? authority, CancellationToken ct)
    {
        // Constrain the model to verified clauses. Only the installation fills in the figures.
        var model = OperationalSignal.Interpreter ?? configuration["INTERPRETER_MODEL"] ?? throw new InvalidOperationException("Missing narrative model.");
        var final = rationale.GetProperty("final");
        var input = new { baseline = rationale.GetProperty("baseline"), final,
            correction = rationale.GetProperty("correction"), contributions = rationale.GetProperty("contributions") };
        var drivers = input.contributions.EnumerateObject().Select(d => d.Name).ToArray();
        var payload = new
        {
            model, stream = false, options = new { temperature = 0, num_predict = 80 },
            format = new { type = "object", required = new[] { "lead", "driver" },
                properties = new { driver = new { type = "string", @enum = drivers }, lead = new { type = "string", @enum = new[] { "range", "price" } } } },
            messages = new[]
            {
                new { role = "system", content = "Select the driver that best explains the correction to the baseline and the opening clause for this forecast rationale. Lead with range for greater uncertainty, price otherwise." },
                new { role = "user", content = JsonSerializer.Serialize(input) }
            }
        };
        if (authority != null)
        {
            var external = new ExternalModels(queryDb, configuration, clients);
            var rendered = await external.AttemptAsync(LanguageCall.Narration(rationale),
                token => authority.RequireAsync(queryDb, unit, token), ct);
            if (rendered != null) return ParseNarration(rendered.Model, rendered.Content, drivers);
        }
        using var client = clients.CreateClient("narrative");
        if (authority != null) await authority.RequireAsync(queryDb, unit, ct);
        using var response = await client.PostAsJsonAsync("api/chat", payload, ct);
        if (response.StatusCode is System.Net.HttpStatusCode.Unauthorized or System.Net.HttpStatusCode.Forbidden)
            throw new ApplicationFailureException("Inference access denied.", "query-denied", nonRetryable: true);
        response.EnsureSuccessStatusCode();
        var reply = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
        var served = reply.GetProperty("model").GetString();
        if (string.IsNullOrWhiteSpace(served) || OperationalSignal.Interpreter is string active && served != active)
            throw new InvalidDataException("Missing or mismatched narrative model version.");
        return ParseNarration(served, reply.GetProperty("message").GetProperty("content").GetString()!, drivers);
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    private static Narration ParseNarration(string served, string content, string[] drivers)
    {
        using var choice = JsonDocument.Parse(content);
        var driver = choice.RootElement.GetProperty("driver").GetString();
        if (driver is null || !drivers.Contains(driver)) throw new InvalidDataException("Unknown explanation driver.");
        return choice.RootElement.GetProperty("lead").GetString() switch
        {
            "range" => new Narration(served, true, driver),
            "price" => new Narration(served, false, driver),
            _ => throw new InvalidDataException("Invalid narrative structure.")
        };
    }

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Activity]
    public Task<SimulationResult> Simulate(ForecastRequest question, SelectionResult selected, JsonElement member) =>
        TraceStep("simulation", question.Unit, () => PublishedForecasts.WithHeartbeat(ct => Simulation.Project(question.Authority is null ? inference :
            new DelegatedInference(inference, queryDb, question.Unit, question.Authority), question, selected, member.Deserialize<ForecastGrid>()!, ct)), question.Authority);

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
    [Activity]
    public OptionGroup[] Consolidate(PositionCandidate[] candidates, SimulationResult simulation, Dictionary<string, decimal>? limits, QueryAuthority? authority = null) =>
        TraceStep("consolidate", authority?.Unit ?? "", () => Task.FromResult(Simulation.Group(candidates, simulation, limits)), authority).GetAwaiter().GetResult();

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine
    [Activity]
    public PositionCandidate[] PositionForecast(string decision, ForecastBasis basis, JsonElement member,
        JsonElement forecast, Dictionary<string, string>? labels, OriginPrice? currentPrice, QueryAuthority? authority = null) =>
        TraceStep("position", member.GetProperty("Unit").GetString()!, () => Task.FromResult(Position.Evaluate(decision, basis, member.GetProperty("Evidence").GetProperty("Currency").GetString()!,
            currentPrice,
            member.TryGetProperty("PositionMatch", out var match) ? match.Deserialize<ComparableMatch>() : null,
            forecast, labels)), authority).GetAwaiter().GetResult();

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    [Activity]
    public Task<PublishedCell> ReadAuthorizedCell(string unit, Guid publication, ScheduledCell? cell, int months, QueryAuthority authority) =>
        PublishedForecasts.WithHeartbeat(async ct =>
        {
            await authority.RequireAsync(queryDb, unit, ct);
            var source = new PublishedForecasts(publicationDb);
            return cell is null ? await source.ReadAsync(unit, publication, months, ct)
                : await source.ReadCellAsync(unit, publication, cell, ct);
        });

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    [Activity("CaptureForecastSelection")]
    public Task<PublicationSnapshot?> Capture(string unit, string brand, QueryAuthority? authority = null) =>
        TraceStep("capture", unit, () => PublishedForecasts.WithHeartbeat(async ct =>
    {
        if (authority != null) await authority.RequireAsync(queryDb, unit, ct);
        var capture = new QuestionConfiguration(configuration, unit);
        var scoringDate = DateOnly.FromDateTime(DateTime.UtcNow);
        await using var cmd = publicationDb.CreateCommand("""
            SELECT publication_id, manifest, conflicting_models, product, market, observed_on,
                   currency, metric, price, source, margin_targets,
                   (SELECT settings FROM query_intake.current_settings WHERE code=$1),
                   (SELECT application_version FROM query_intake.active_release)
            FROM current_forecast_publications
            LEFT JOIN (
                SELECT DISTINCT ON (market) * FROM query_intake.question_prices
                WHERE code=$1 AND brand=$2 AND observed_on <= $3
                ORDER BY market, observed_on DESC, id DESC
            ) AS current_price ON true
            WHERE unit_id=$1
            """);
        cmd.Parameters.AddWithValue(unit);
        cmd.Parameters.AddWithValue(brand);
        cmd.Parameters.AddWithValue(scoringDate);
        await using var row = await cmd.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return null;
        var id = row.GetGuid(0);
        using var manifest = JsonDocument.Parse(row.GetString(1));
        var conflicts = row.GetFieldValue<string[]>(2);
        var activeVersion = row.GetString(12);
        var unitSettings = row.IsDBNull(11) ? null : capture.Resolve(
            JsonNode.Parse(row.GetString(11))!.AsObject(), manifest.RootElement);
        var prices = new List<BrandInputs>();
        do
        {
            if (!row.IsDBNull(3))
                prices.Add(new(new(row.GetString(3), row.GetString(4), row.GetFieldValue<DateOnly>(5),
                    row.GetString(6), row.GetString(7), row.IsDBNull(8) ? null : row.GetDecimal(8), row.GetString(9)),
                    row.GetFieldValue<decimal[]>(10)));
        } while (await row.ReadAsync(ct));
        return capture.Complete(id, manifest.RootElement.Clone(), conflicts, scoringDate, prices.ToArray(), unitSettings, authority?.Execution?.Version ?? activeVersion);
    }), authority);

    // Signal connections have access to their namespace only. Check publication membership before opening one.
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    private static NpgsqlCommand Inputs(NpgsqlConnection connection, LiveForecastKey key, string kind, string projection)
    {
        var cmd = connection.CreateCommand();
        cmd.CommandText = $"""
            WITH pinned AS (
                SELECT kind,reference,payload,embedding,embedding_model FROM prepared_inputs
                WHERE code=$1 AND competitor=$2 AND brand=$3 AND market=$4 AND metric=$5 AND vintage=$6
                  AND publication_id=$8
            )
            SELECT {projection} FROM (
                SELECT * FROM pinned
                UNION ALL
                SELECT kind,reference,payload,embedding,embedding_model FROM query_intake.live_inputs
            WHERE code=$1 AND competitor=$2 AND brand=$3 AND market=$4 AND metric=$5 AND vintage=$6
                  AND NOT EXISTS (SELECT FROM pinned)
            ) inputs WHERE kind=$7
            """;
        cmd.Parameters.AddWithValue(key.Unit);
        cmd.Parameters.AddWithValue(key.Competitor);
        cmd.Parameters.AddWithValue(key.Brand);
        cmd.Parameters.AddWithValue(key.Basis.Market);
        cmd.Parameters.AddWithValue(key.Basis.Metric);
        cmd.Parameters.AddWithValue(key.Vintage);
        cmd.Parameters.AddWithValue(kind);
        cmd.Parameters.AddWithValue(key.Basis.PublicationId);
        if (kind != "signal")
        {
            cmd.CommandText += " AND EXISTS (SELECT FROM published_forecasts WHERE unit_id=$1 AND publication_id=$8)";
        }
        return cmd;
    }

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    [Activity]
    public Task<DatedObservations?> ReadObservations(LiveForecastKey key, QueryAuthority? authority = null) => TraceStep("ReadObservations", key.Unit, () => PublishedForecasts.WithHeartbeat(async ct =>
    {
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        await using var db = await publicationDb.OpenConnectionAsync(ct);
        await using var cmd = Inputs(db, key, "observations", "payload");
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        if (!await rows.ReadAsync(ct)) return null;
        var values = JsonSerializer.Deserialize<DatedObservations>(rows.GetString(0),
            new JsonSerializerOptions { RespectRequiredConstructorParameters = true, RespectNullableAnnotations = true });
        if (await rows.ReadAsync(ct)) throw new InvalidDataException("Ambiguous observation series.");
        return values;
    }), authority);

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    [Activity]
    public Task<AdjustmentTerm[]> ReadTerms(LiveForecastKey key, QueryAuthority? authority = null) => TraceStep("ReadTerms", key.Unit, () => PublishedForecasts.WithHeartbeat(async ct =>
    {
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        await using var db = await publicationDb.OpenConnectionAsync(ct);
        await using var cmd = Inputs(db, key, "term", "payload");
        cmd.CommandText += " AND (payload->>'Start')::date < $9 AND (payload->>'End')::date > $10 ORDER BY reference";
        cmd.Parameters.AddWithValue(key.Basis.WindowEnd);
        cmd.Parameters.AddWithValue(key.Basis.WindowStart);
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        var terms = new List<AdjustmentTerm>();
        while (await rows.ReadAsync(ct)) terms.Add(JsonSerializer.Deserialize<AdjustmentTerm>(rows.GetString(0))!);
        return terms.ToArray();
    }), authority);

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    [Activity]
    public Task<JsonElement[]> ReadSignals(LiveForecastKey key, QueryAuthority? authority = null) => TraceStep("ReadSignals", key.Unit, () => PublishedForecasts.WithHeartbeat(async ct =>
    {
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        await using (var published = publicationDb.CreateCommand(
            "SELECT EXISTS (SELECT FROM published_forecasts WHERE unit_id=$1 AND publication_id=$2)"))
        {
            published.Parameters.AddWithValue(key.Unit);
            published.Parameters.AddWithValue(key.Basis.PublicationId);
            if (await published.ExecuteScalarAsync(ct) is not true)
                throw new InvalidDataException("Unknown captured publication.");
        }
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        using var vault = new InstallationVault("query", Environment.GetEnvironmentVariable);
        var vectorConnection = new NpgsqlConnectionStringBuilder
        {
            Host = configuration["DB_HOST"], Port = int.Parse(configuration["DB_PORT"]!, CultureInfo.InvariantCulture),
            Database = "pricehorizon", Username = "vector_" + key.Unit,
            Password = await vault.ReadAsync("vector-" + key.Unit, ct)
        };
        await using var db = new NpgsqlConnection(vectorConnection.ConnectionString);
        await db.OpenAsync(ct);
        await using var snapshot = await db.BeginTransactionAsync(System.Data.IsolationLevel.RepeatableRead, ct);
        await using var models = Inputs(db, key, "signal", "DISTINCT embedding_model");
        string model;
        await using (var rows = await models.ExecuteReaderAsync(ct))
        {
            if (!await rows.ReadAsync(ct)) return Array.Empty<JsonElement>();
            model = rows.GetString(0);
            if (await rows.ReadAsync(ct)) throw new InvalidDataException("Inconsistent corpus model.");
        }
        var input = JsonSerializer.Serialize(new { key.Competitor, key.Brand, key.Basis.Market, key.Basis.Metric,
            key.Basis.WindowStart, key.Basis.WindowEnd });
        using var client = clients.CreateClient("corpus");
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        using var response = await client.PostAsJsonAsync("api/embed", new { model, input }, ct);
        if (response.StatusCode is System.Net.HttpStatusCode.Unauthorized or System.Net.HttpStatusCode.Forbidden)
            throw new ApplicationFailureException("Inference access denied.", "query-denied", nonRetryable: true);
        response.EnsureSuccessStatusCode();
        var result = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
        var vector = result.GetProperty("embeddings")[0].Deserialize<float[]>();
        if (result.GetProperty("model").GetString() != model || vector is not { Length: > 0 } || vector.Any(v => !float.IsFinite(v)))
            throw new InvalidDataException("Invalid corpus embedding.");
        await using var cmd = Inputs(db, key, "signal", "payload");
        cmd.CommandText += " ORDER BY embedding <=> $9::vector";
        cmd.Parameters.AddWithValue(JsonSerializer.Serialize(vector));
        await using var signals = await cmd.ExecuteReaderAsync(ct);
        var candidates = new List<JsonElement>();
        while (await signals.ReadAsync(ct)) candidates.Add(JsonSerializer.Deserialize<JsonElement>(signals.GetString(0)));
        return candidates.OrderBy(s => s.GetProperty("Reference").GetString(), StringComparer.Ordinal).ToArray();
    }), authority);

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    [Activity]
    public Task<PublishedCell?> FindCommitted(LiveForecastKey key, QueryAuthority? authority = null) => TraceStep("FindCommitted", key.Unit, () => PublishedForecasts.WithHeartbeat(async ct =>
    {
        if (authority != null) await authority.RequireAsync(queryDb, key.Unit, ct);
        await using var cmd = queryDb.CreateCommand("SELECT forecast_id,result FROM query_intake.committed_live_forecast WHERE pinned_key=$1::jsonb");
        cmd.Parameters.AddWithValue(JsonSerializer.Serialize(key));
        await using var row = await cmd.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return null;
        using var result = JsonDocument.Parse(row.GetString(1));
        return new PublishedCell(key.Basis.PublicationId, row.GetGuid(0), result.RootElement.Clone());
    }), authority);

    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Activity]
    public Task<JsonElement> Compute(ForecastGrid grid, LeadTime lead, DateOnly scoringDate, QueryAuthority? authority = null) => PublishedForecasts.WithHeartbeat(async ct =>
    {
        try { return JsonSerializer.SerializeToElement(await new ForecastComputer(authority is null ? inference :
            new DelegatedInference(inference, queryDb, grid.Unit, authority)).ComputeAsync(grid, lead, scoringDate, ct)); }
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
