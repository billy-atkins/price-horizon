using System.Text.Json;

namespace PriceHorizon.Predict;

public sealed record ConfidenceMapping(Dictionary<string, decimal> Credibility, decimal CredibilityWeight,
    decimal FreshnessWeight, decimal AgreementWeight, decimal ConflictCeiling, decimal Agreement, decimal Disagreement);

// @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
public sealed record DriverSignal(string Reference, string SourceCitation, string SourceType, DateOnly PublishedOn,
    DateOnly EffectiveDate, string Entity, string[] Brands, bool PortfolioWide, string Market, string EventType,
    string Direction, decimal? Minimum, decimal? Maximum, decimal? ConversionFactor, JsonElement? Trigger,
    string EntityType, string BusinessUnit, string ExtractionModelVersion, string? SourceUnit = null, string? ConversionEvidence = null,
    [property: System.Text.Json.Serialization.JsonIgnore(Condition = System.Text.Json.Serialization.JsonIgnoreCondition.WhenWritingNull)]
    decimal? ExtractionConfidence = null)
{
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
    public string CredibilityTier => SourceType switch
    {
        "regulatory filing" => "high",
        "licensed third-party commentary" => "medium",
        "internal analyst note" => "low",
        _ => throw new InvalidDataException("Unknown source type.")
    };

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Event Type Taxonomy
    public string? Route => EventType switch
    {
        "announced price change" => "list-price",
        "promotional calendar change" => "promotion-depth",
        "product launch" or "capacity change" => "competitor plans",
        "rate change" or "tax change" => "tax",
        "input cost change" => "input costs",
        "discretionary spending change" => "discretionary spending",
        _ => null
    };

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Signal route
    public decimal? SignedMidpoint => HasMagnitude ? Direction switch
    {
        "neutral" => 0m,
        "decrease" => -(Minimum + Maximum) / 2,
        _ => (Minimum + Maximum) / 2
    } : null;

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    public bool ReadyForForecast(string currency) => Route switch
    {
        null => false,
        "competitor plans" => Trigger is { ValueKind: JsonValueKind.Object },
        "list-price" or "promotion-depth" => HasMagnitude,
        _ => HasMagnitude && ConversionFactor is > 0 && !string.IsNullOrWhiteSpace(SourceUnit)
            && !string.IsNullOrWhiteSpace(ConversionEvidence) && (SourceUnit != currency + "/unit" || ConversionFactor == 1m)
    };

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Signal route
    private bool HasMagnitude => Minimum is >= 0 && Maximum >= Minimum && Direction is "increase" or "decrease" or "neutral";

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    public decimal MonetaryEffect()
    {
        if (string.IsNullOrWhiteSpace(SourceUnit) || string.IsNullOrWhiteSpace(ConversionEvidence)
            || ConversionFactor is not > 0 || Minimum < 0 || Maximum < Minimum)
            throw new InvalidDataException("A signal requires a documented monetary basis and ordered magnitude.");
        return SignedMidpoint!.Value * ConversionFactor.Value;
    }
}
