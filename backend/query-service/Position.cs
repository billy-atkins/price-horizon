using System.Numerics;
using System.Text.Json;
using PriceHorizon.Predict;

namespace PriceHorizon.Query;

public sealed record PositionValue(decimal? Value, string? Reason = null);

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate
public sealed record PositionCandidate(string CandidateId, string DisplayLabel, string TradeOff,
    string Currency, PositionValue EffectivePrice, PositionValue PriceGap, PositionValue RelativePriceIndex,
    decimal Confidence, bool LowConfidenceWarning, JsonElement Rationale);

internal static class Position
{
    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § The Strategies
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Open Questions
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetype seeds
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetypes
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Price gap and relative price index, defined
    public static PositionCandidate[] Evaluate(string decision, ForecastBasis basis, string currency, OriginPrice? origin,
        ComparableMatch? match, JsonElement forecast, Dictionary<string, string>? labels = null)
    {
        var own = origin is not null && origin.Market == basis.Market && origin.Origin == basis.Origin &&
            origin.Currency == currency && origin.PriceBasis == basis.Metric && !string.IsNullOrWhiteSpace(origin.Source) &&
            !string.IsNullOrWhiteSpace(origin.ProductId) && origin.EffectivePrice >= 0
            ? new PositionValue(origin.EffectivePrice) : new(null, "Own-brand origin effective price unavailable on the selected basis.");
        var matchReason = match?.Status == "flagged" ? "Product or geography match is under review."
            : match?.Status != "accepted" || match.Market != basis.Market || match.OwnProductId != origin?.ProductId ||
              string.IsNullOrWhiteSpace(match.OwnProductId) || string.IsNullOrWhiteSpace(match.CompetitorProductId)
            ? "Product or geography match is unresolved." : null;
        static decimal? Price(JsonElement f, string key) => f.TryGetProperty(key, out var p) &&
            p.ValueKind == JsonValueKind.Number && p.TryGetDecimal(out var value) && value >= 0 ? value : null;
        var start = Price(forecast, "StartingPrice");
        var target = Price(forecast, "EffectivePrice");
        var comparisonReason = matchReason ?? (target is null ? "Competitor target effective price unavailable." : null);
        var strategyReason = own.Reason ?? comparisonReason ?? (start is null or 0 ? "A positive competitor origin price is required." : null);
        var confidence = forecast.GetProperty("Confidence").GetDecimal();
        var rationale = forecast.GetProperty("Rationale");
        var warning = rationale.GetProperty("lowConfidenceWarning").GetBoolean();
        PositionCandidate Candidate(string name, string tradeOff, PositionValue price)
        {
            var reason = price.Reason ?? comparisonReason;
            var gap = Calculate(reason, () => Math.Abs(price.Value!.Value - target!.Value));
            var index = Calculate(reason ?? (target == 0 ? "Relative price index is undefined for a zero target." : null),
                () => Ratio(Units(price.Value!.Value) * 100, Units(target!.Value)));
            var label = labels?.GetValueOrDefault(name);
            return new(name, string.IsNullOrWhiteSpace(label) ? name : label, tradeOff, currency,
                price, gap, index, confidence, warning, rationale);
        }
        var ownUnits = Units(own.Value.GetValueOrDefault());
        var startUnits = Units(start.GetValueOrDefault());
        var targetUnits = Units(target.GetValueOrDefault());
        var denominator = startUnits * DecimalUnit;
        var matched = Calculate(strategyReason, () => Ratio(ownUnits * targetUnits, denominator));
        var midway = Calculate(strategyReason, () => Ratio(ownUnits * (startUnits + targetUnits), 2 * denominator));
        var options = new List<PositionCandidate>
        {
            Candidate("Hold", "Keep the current effective price and let the relative position change.", own),
            Candidate("Match", "Follow the competitor’s percentage move to preserve the starting price index.", matched),
            Candidate("Close the Gap", "Take half of the price change needed to match the competitor’s move.", midway)
        };
        if (decision == "Strategic")
        {
            var increment = ownUnits.CompareTo(startUnits) * BigInteger.Abs(targetUnits - startUnits);
            var diverge = Calculate(strategyReason, () => Ratio(ownUnits * BigInteger.Max(0, targetUnits + increment), denominator));
            options.Add(Candidate("Diverge", "Deepen the starting premium or discount, subject to a zero price floor.", diverge));
        }
        return options.ToArray();
    }

    private static readonly BigInteger DecimalUnit = BigInteger.Pow(10, 28);
    private static readonly BigInteger MaxCoefficient = (BigInteger.One << 96) - 1;

    // Prices are nonnegative. Use a common unit so the products and sums remain exact.
    private static BigInteger Units(decimal price)
    {
        var bits = decimal.GetBits(price);
        var coefficient = ((BigInteger)(uint)bits[2] << 64) + ((BigInteger)(uint)bits[1] << 32) + (uint)bits[0];
        return coefficient * BigInteger.Pow(10, 28 - ((bits[3] >> 16) & 255));
    }

    private static decimal Ratio(BigInteger numerator, BigInteger denominator)
    {
        if (numerator > MaxCoefficient * denominator) throw new OverflowException();
        var scaled = numerator * DecimalUnit;
        for (var scale = 28; scale >= 0; scale--)
        {
            var coefficient = BigInteger.DivRem(scaled, denominator, out var remainder);
            var halfway = (2 * remainder).CompareTo(denominator);
            if (halfway > 0 || halfway == 0 && !coefficient.IsEven) coefficient++;
            if (coefficient <= MaxCoefficient)
                return new decimal((int)(uint)(coefficient & uint.MaxValue),
                    (int)(uint)((coefficient >> 32) & uint.MaxValue), (int)(uint)(coefficient >> 64), false, (byte)scale);
            scaled /= 10;
        }
        throw new OverflowException();
    }

    private static PositionValue Calculate(string? reason, Func<decimal> calculation)
    {
        if (reason is not null) return new(null, reason);
        try { return new(calculation()); }
        catch (OverflowException) { return new(null, "Price calculation exceeds the supported decimal range."); }
    }
}
