using System.Text.Json;
using System.Text.Json.Nodes;
using PriceHorizon.Predict;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record Allocation(string Kind, DateOnly AsOf, string Version, decimal Weight, string Source);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record LocalComponent(decimal Value, string Unit, string Source);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record LocalMeasureInput(string Competitor, string Brand, string Category, string ParentMarket,
    string Market, string Population, DateOnly WindowStart, DateOnly WindowEnd, string CandidateId, string Metric,
    ComparableMatch Match, Allocation? Allocation = null, LocalComponent? Numerator = null, LocalComponent? Denominator = null);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record LocalPriceComponents(string Competitor, string Brand, string Market, DateOnly WindowStart,
    DateOnly WindowEnd, string Currency, string PriceBasis, decimal Revenue, decimal Units,
    string RevenueSource, string UnitsSource);

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
public sealed record PublicationInput(ForecastGrid[] Grids, MembershipKey[]? RetiredBrands = null, ForecastGrid? UnitSnapshot = null,
    Dictionary<string, string>? MarketParents = null, LocalPriceComponents[]? LocalPrices = null,
    LocalMeasureInput[]? LocalMeasures = null)
{
    public static readonly IReadOnlyList<int> Horizons = Array.AsReadOnly(new[] { 1, 3, 6, 12 });

    public ForecastGrid Validate()
    {
        var first = UnitSnapshot ?? Grids.FirstOrDefault() ??
            throw new InvalidDataException("A publication requires a pinned unit snapshot.");
        var pinned = Configuration(first);
        var keys = new HashSet<(string, string, string)>();
        foreach (var grid in Grids)
        {
            if (grid.Unit != first.Unit || grid.MembershipRevision != first.MembershipRevision ||
                grid.ConfigurationVersion != first.ConfigurationVersion || grid.ApplicationVersion != first.ApplicationVersion ||
                grid.Evidence.Snapshot != first.Evidence.Snapshot || grid.Evidence.Vintage != first.Evidence.Vintage || grid.Models != first.Models ||
                !JsonNode.DeepEquals(pinned, Configuration(grid)) ||
                string.IsNullOrWhiteSpace(grid.Competitor) || string.IsNullOrWhiteSpace(grid.Brand) ||
                string.IsNullOrWhiteSpace(grid.Market) || !keys.Add((grid.Competitor, grid.Brand, grid.Market)) ||
                (RetiredBrands?.Contains(new MembershipKey(grid.Competitor, grid.Brand)) ?? false))
                throw new InvalidDataException("Inconsistent publication membership or pins.");
        }
        return first;
    }

    private static JsonNode? Configuration(ForecastGrid grid) => JsonSerializer.SerializeToNode(new
    {
        grid.DriverRubric,
        grid.DriverWeights,
        grid.DeadZone,
        grid.ConfidenceRubric,
        grid.ConfidenceMapping,
        grid.FreshnessDays,
        grid.FreshScore,
        grid.StaleScore,
        grid.WarningThreshold,
        SimulationRegistry = grid.Simulation?.Registry,
        SimulationRubric = grid.Simulation?.Rubric,
        Support = grid.Support?.ToDictionary(pair => pair.Key, pair => ComparableSupport(pair.Value))
    });

    // @app-spec specs/application/technical/model-registry.md § Model registry
    private static object? ComparableSupport(ModelSupport? entry) =>
        entry?.CanonicalDeclaration() is { } durations
            ? new { entry.Version, entry.ValidatedOn, Durations = durations }
            : entry;
}

public sealed record MembershipKey(string Competitor, string Brand);
