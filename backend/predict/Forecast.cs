using System.Globalization;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace PriceHorizon.Predict;

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
public sealed record Observation(
    [property: JsonPropertyName("period")] string Period,
    [property: JsonPropertyName("value")] decimal Value);

public sealed record ModelPins(string ListPrice, string PromotionDepth, string Elasticity, string CompetitorPriceResponse);
public sealed record ModelSupport(string Version, int[] MonthHorizons, DateOnly ValidatedOn);
public sealed record Evidence(string Vintage, DateOnly Origin, DateOnly Snapshot, string Currency,
    string Calendar, string PriceBasis, DateOnly SupportedUntil, decimal StartingPrice,
    decimal Rebate, decimal Surcharge, string RebateSource, string SurchargeSource, Observation[] ListPrices, Observation[] Promotions, JsonElement[] Signals);

public sealed record ForecastGrid(string Unit, string Competitor, string Brand, string Market,
    string MembershipRevision, string ConfigurationVersion, string ApplicationVersion,
    ModelPins Models, string DriverRubric, decimal DeadZone,
    string ConfidenceRubric, int FreshnessDays, decimal FreshScore, decimal StaleScore,
    Evidence Evidence, Dictionary<string, ModelSupport> Support, decimal WarningThreshold,
    Dictionary<string, decimal> DriverWeights);

public interface IModelInference
{
    Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct);
}

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast
public sealed record ForecastResult(int Horizon, DateOnly Target, DateOnly WindowStart, DateOnly WindowEnd,
    decimal EffectivePrice, decimal Move, decimal Magnitude, string Direction, decimal Lower,
    decimal Upper, decimal StartingPrice, decimal DeadZone, decimal Confidence, object Rationale);

public sealed class ForecastComputer(IModelInference inference)
{
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package § Forecast confidence warning
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    public async Task<ForecastResult> ComputeAsync(ForecastGrid grid, int horizon, DateOnly scoringDate, CancellationToken ct)
    {
        var e = grid.Evidence;
        string[] drivers = ["elasticity", "input costs", "discretionary spending", "competitor plans", "tax"];
        if (grid.DeadZone < 0 || grid.FreshnessDays < 0 || grid.WarningThreshold is < 0 or > 1 ||
            grid.FreshScore is < 0 or > 1 || grid.StaleScore is < 0 or > 1 ||
            drivers.Any(driver => !grid.DriverWeights.ContainsKey(driver)))
            throw new InvalidDataException("Incomplete or invalid pinned rubric.");
        var target = e.Origin.AddMonths(horizon);
        var start = new DateOnly(target.Year, target.Month, 1);
        var end = start.AddMonths(1);
        if (e.Calendar != "calendar-month" || e.PriceBasis != "effective-price-per-unit" ||
            end > e.SupportedUntil || e.ListPrices.Length == 0 || e.Promotions.Length == 0 ||
            string.IsNullOrWhiteSpace(e.RebateSource) || string.IsNullOrWhiteSpace(e.SurchargeSource) ||
            scoringDate < e.Snapshot || e.Signals is not { Length: 0 })
            throw new InvalidDataException("No supported measurement window or comparable series.");
        foreach (var (model, version) in new Dictionary<string, string>
        {
            ["list-price"] = grid.Models.ListPrice,
            ["promotion-depth"] = grid.Models.PromotionDepth,
            ["elasticity"] = grid.Models.Elasticity,
            ["competitor-price-response"] = grid.Models.CompetitorPriceResponse
        })
        {
            if (string.IsNullOrWhiteSpace(version))
                throw new InvalidDataException($"Missing version pin for {model}.");
            if (model == "competitor-price-response") continue;
            if (!grid.Support.TryGetValue(model, out var entry) || entry.Version != version ||
                ((model == "list-price" || model == "promotion-depth") && !entry.MonthHorizons.Contains(horizon)))
                throw new InvalidDataException($"Unsupported {horizon}-month horizon for {model}/{version}.");
        }

        var calls = new List<object>();
        async Task<JsonElement> Call(string model, string version, object inputs)
        {
            var output = await inference.InvokeAsync(model, version, inputs, ct);
            if (output.GetProperty("unit").GetString() != e.Currency + "/unit")
                throw new InvalidDataException($"Incompatible units for {model}/{version}.");
            calls.Add(new { model, version, inputs, outputs = output });
            return output;
        }

        object Series(Observation[] observations) => new
        {
            market = grid.Market,
            period = target.ToString("yyyy-MM", CultureInfo.InvariantCulture),
            currency = e.Currency,
            observations,
            forecastWindow = new { start, end },
            signals = Array.Empty<object>()
        };
        var list = await Call("list-price", grid.Models.ListPrice, Series(e.ListPrices));
        var promo = await Call("promotion-depth", grid.Models.PromotionDepth, Series(e.Promotions));
        var elastic = await Call("elasticity", grid.Models.Elasticity, new
        {
            market = grid.Market,
            period = e.Origin.ToString("yyyy-MM", CultureInfo.InvariantCulture),
            currency = e.Currency,
            currentEffectivePrice = e.StartingPrice
        });
        decimal Offset(JsonElement output, string key)
        {
            var value = output.GetProperty(key).GetDecimal();
            return value >= 0 ? value : throw new InvalidDataException("Negative interval offset.");
        }
        var baseline = list.GetProperty("point").GetDecimal() - promo.GetProperty("point").GetDecimal()
            + e.Surcharge - e.Rebate;
        var magnitude = elastic.GetProperty("effect").GetDecimal();
        var correction = decimal.Round(magnitude * grid.DriverWeights["elasticity"], 6, MidpointRounding.ToEven);
        var move = baseline - e.StartingPrice + correction;
        var direction = DirectionOf(move, e.StartingPrice, grid.DeadZone);
        var lower = move - Offset(list, "lowerBoundOffset") - Offset(promo, "upperBoundOffset");
        var upper = move + Offset(list, "upperBoundOffset") + Offset(promo, "lowerBoundOffset");
        var freshness = scoringDate.DayNumber - e.Snapshot.DayNumber <= grid.FreshnessDays
            ? grid.FreshScore : grid.StaleScore;
        var contributions = new Dictionary<string, decimal>
        {
            ["elasticity"] = correction,
            ["input costs"] = 0,
            ["discretionary spending"] = 0,
            ["competitor plans"] = 0,
            ["tax"] = 0
        };
        var rationale = new
        {
            baseline = new
            {
                effectivePrice = baseline,
                move = baseline - e.StartingPrice,
                direction = DirectionOf(baseline - e.StartingPrice, e.StartingPrice, grid.DeadZone)
            },
            e.StartingPrice,
            e.Rebate,
            e.Surcharge,
            e.RebateSource,
            e.SurchargeSource,
            grid.DriverRubric,
            grid.DriverWeights,
            elasticityMagnitude = magnitude,
            contributions,
            correction,
            driverEvidence = drivers.ToDictionary(driver => driver, driver => new
            {
                modelVersion = driver == "elasticity" ? grid.Models.Elasticity : null,
                signedEffect = driver == "elasticity" ? magnitude : 0m,
                weight = grid.DriverWeights[driver],
                contribution = contributions[driver],
                source = driver == "elasticity" ? "model" : "no contributing signal"
            }),
            calls,
            signals = Array.Empty<object>(),
            conflicts = Array.Empty<object>(),
            grid.ConfidenceRubric,
            dataFreshness = freshness,
            sourceCredibility = (decimal?)null,
            triangulationAgreement = (decimal?)null,
            confidenceWeights = new { sourceCredibility = 0, dataFreshness = 1, triangulationAgreement = 0 },
            scoringDate,
            e.Snapshot,
            e.Vintage,
            grid.Models,
            grid.Support,
            grid.WarningThreshold,
            lowConfidenceWarning = freshness < grid.WarningThreshold,
            sourceCredibilityReason = "No qualitative signals contributed",
            triangulationReason = "No qualitative signals contributed",
            retrievalTrace = new { grid.Unit, grid.Brand, grid.Market, e.Vintage, e.Snapshot, e.Calendar, e.PriceBasis },
            inputIssues = Array.Empty<string>()
        };
        return new(horizon, target, start, end, baseline + correction, move, Math.Abs(move),
            direction, lower, upper, e.StartingPrice, grid.DeadZone, freshness, rationale);
    }

    private static string DirectionOf(decimal move, decimal startingPrice, decimal threshold) =>
        move == 0 || Math.Abs(move) < threshold * startingPrice ? "stable" : move > 0 ? "increase" : "decrease";
}
