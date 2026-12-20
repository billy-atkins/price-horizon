using System.Globalization;
using System.Numerics;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace PriceHorizon.Predict;

// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
public sealed record Observation(
    [property: JsonPropertyName("period")] string Period,
    [property: JsonPropertyName("value")] decimal Value);

public sealed record ModelPins(string ListPrice, string PromotionDepth, string Elasticity, string CompetitorPriceResponse);
public enum LeadTimeSupport { Unknown, Unsupported, Supported }

// @app-spec specs/application/technical/model-registry.md § Model registry
public sealed record LeadTime(decimal Amount, string Unit)
{
    public string? Key()
    {
        if (Amount <= 0) return null;
        (string family, int multiplier) = Unit switch
        {
            "month" => ("M", 1),
            "year" => ("M", 12),
            "millisecond" => ("S", 1),
            "second" => ("S", 1),
            "minute" => ("S", 60),
            "hour" => ("S", 3600),
            "day" => ("S", 86400),
            "week" => ("S", 604800),
            _ => ("", 0)
        };
        if (multiplier == 0) return null;

        // Scale the integer coefficient so unit conversion cannot round or overflow.
        var parts = decimal.GetBits(Amount);
        var coefficient = ((BigInteger)(uint)parts[2] << 64) |
                          ((BigInteger)(uint)parts[1] << 32) | (uint)parts[0];
        int places = Amount.Scale + (Unit == "millisecond" ? 3 : 0);
        var digits = (coefficient * multiplier).ToString(CultureInfo.InvariantCulture);
        if (places == 0) return family + digits;
        digits = digits.PadLeft(places + 1, '0');
        return family + digits.Insert(digits.Length - places, ".").TrimEnd('0').TrimEnd('.');
    }
}

// @app-spec specs/application/technical/model-registry.md § Model registry
public sealed record ModelSupport(string Version, int[]? MonthHorizons, DateOnly ValidatedOn, LeadTime[]? LeadTimes = null)
{
    public string[]? CanonicalDeclaration()
    {
        if (MonthHorizons is null && LeadTimes is null) return null;
        var keys = new SortedSet<string>(StringComparer.Ordinal);
        foreach (var duration in (MonthHorizons ?? []).Select(months => new LeadTime(months, "month")).Concat(LeadTimes ?? []))
        {
            if (duration?.Key() is not string key) return null;
            keys.Add(key);
        }
        return keys.ToArray();
    }

    public LeadTimeSupport Evaluate(string pin, LeadTime requested)
    {
        if (Version != pin || string.IsNullOrWhiteSpace(pin) || requested.Key() is not string key ||
            CanonicalDeclaration() is not { } supported) return LeadTimeSupport.Unknown;
        return supported.Contains(key) ? LeadTimeSupport.Supported : LeadTimeSupport.Unsupported;
    }
}
public sealed record Evidence(string Vintage, DateOnly Origin, DateOnly Snapshot, string Currency,
    string Calendar, string PriceBasis, DateOnly SupportedUntil, decimal StartingPrice,
    decimal Rebate, decimal Surcharge, string RebateSource, string SurchargeSource, Observation[] ListPrices, Observation[] Promotions, JsonElement[] Signals,
    MeasurementPeriod[]? MeasurementPeriods = null, AdjustmentTerm[]? AdjustmentTerms = null,
    DateOnly? RebateObservedOn = null, DateOnly? SurchargeObservedOn = null);

public sealed record AdjustmentTerm(string Component, DateOnly Start, DateOnly End, decimal Amount, string Source);
public sealed record MeasurementPeriod(DateOnly Start, DateOnly End, string Basis);
public sealed record ForecastWindow(DateOnly Target, DateOnly Start, DateOnly End, string Basis)
{
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    public static ForecastWindow? Resolve(Evidence evidence, LeadTime lead)
    {
        var key = lead.Key();
        if (key is null || evidence.PriceBasis != "effective-price-per-unit") return null;
        try
        {
            DateOnly target;
            if (key[0] == 'M')
            {
                if (!int.TryParse(key.AsSpan(1), NumberStyles.None, CultureInfo.InvariantCulture, out int months)) return null;
                target = evidence.Snapshot.AddMonths(months);
            }
            else
            {
                var seconds = BigInteger.Parse(key[1..].Split('.')[0], CultureInfo.InvariantCulture);
                target = evidence.Snapshot.AddDays(checked((int)(seconds / 86400)));
            }
            if (evidence.MeasurementPeriods is { } periods)
            {
                var matches = periods.Where(p => p.Start <= target && target < p.End && p.Basis == evidence.PriceBasis).Take(2).ToArray();
                if (matches.Length != 1 || matches[0].End > evidence.SupportedUntil) return null;
                return new(target, matches[0].Start, matches[0].End, matches[0].Basis);
            }
            if (evidence.Calendar is not ("calendar-day" or "calendar-month")) return null;
            var start = evidence.Calendar == "calendar-day" ? target : new DateOnly(target.Year, target.Month, 1);
            var end = evidence.Calendar == "calendar-day" ? start.AddDays(1) : start.AddMonths(1);
            return end <= evidence.SupportedUntil ? new(target, start, end, evidence.PriceBasis) : null;
        }
        catch (ArgumentOutOfRangeException) { return null; }
        catch (OverflowException) { return null; }
    }
}

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine
public sealed record OriginPrice(string ProductId, string Market, DateOnly Origin, string Currency,
    string PriceBasis, decimal? EffectivePrice, string Source);

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Product and Geography Match
public sealed record ComparableMatch(string? OwnProductId, string CompetitorProductId, string Market, string Status);

public sealed record ForecastGrid(string Unit, string Competitor, string Brand, string Market,
    string MembershipRevision, string ConfigurationVersion, string ApplicationVersion,
    ModelPins Models, string DriverRubric, decimal DeadZone,
    string ConfidenceRubric, int FreshnessDays, decimal FreshScore, decimal StaleScore,
    Evidence Evidence, Dictionary<string, ModelSupport> Support, decimal WarningThreshold,
    Dictionary<string, decimal> DriverWeights, ConfidenceMapping? ConfidenceMapping = null,
    OriginPrice? OwnBrandOrigin = null, ComparableMatch? PositionMatch = null, SimulationSnapshot? Simulation = null);

// @app-spec specs/application/technical/model-registry.md § Model registry
public sealed record SimulationVersion(string Version, string Output, string Unit, string Period,
    decimal? Lower, decimal? Upper, decimal? Coverage, DateOnly? Validated,
    string? Calibration, decimal? ReferenceWidth, string? ReferenceUnit, string? ReferencePeriod,
    decimal? ReferenceCoverage, string[] InputNames);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
public sealed record SimulationRubric(string Version, decimal WidthLimit, decimal NarrowScore, decimal WideScore,
    int FreshDays, decimal FreshScore, decimal StaleScore, decimal ConfidenceWeight, decimal FreshnessWeight);

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
public sealed record CategoryVolume(string Source, string Vintage, string Category, string Market,
    DateOnly Start, DateOnly End, string Unit, decimal Value);
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
public sealed record SimulationSnapshot(string Category, string Market, string Source, Dictionary<string, JsonElement> Inputs,
    Dictionary<string, SimulationVersion> Registry, SimulationRubric Rubric, CategoryVolume[] HistoricalVolumes);

public interface IModelInference
{
    Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct);
}

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast
public sealed record ForecastResult([property: JsonIgnore(Condition = JsonIgnoreCondition.WhenWritingDefault)] int Horizon, DateOnly Target, DateOnly WindowStart, DateOnly WindowEnd,
    decimal EffectivePrice, decimal Move, decimal Magnitude, string Direction, decimal Lower,
    decimal Upper, decimal StartingPrice, decimal DeadZone, decimal Confidence, object Rationale,
    [property: JsonIgnore(Condition = JsonIgnoreCondition.WhenWritingNull)] LeadTime? RequestedLeadTime = null);

public sealed class ForecastComputer(IModelInference inference)
{
    public Task<ForecastResult> ComputeAsync(ForecastGrid grid, int horizon, DateOnly scoringDate, CancellationToken ct) =>
        ComputeAsync(grid, new LeadTime(horizon, "month"), scoringDate, ct);

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Zero contributions
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package § Forecast confidence warning
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Signal route
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Triangulation and conflict checks
    public async Task<ForecastResult> ComputeAsync(ForecastGrid grid, LeadTime lead, DateOnly scoringDate, CancellationToken ct)
    {
        var e = grid.Evidence;
        string[] drivers = ["elasticity", "input costs", "discretionary spending", "competitor plans", "tax"];
        if (grid.DeadZone < 0 || grid.FreshnessDays < 0 || grid.WarningThreshold is < 0 or > 1 ||
            grid.FreshScore is < 0 or > 1 || grid.StaleScore is < 0 or > 1 ||
            drivers.Any(driver => !grid.DriverWeights.ContainsKey(driver)))
            throw new InvalidDataException("Incomplete or invalid pinned rubric.");
        var window = ForecastWindow.Resolve(e, lead) ?? throw new InvalidDataException("No unique supported measurement window.");
        var (target, start, end, _) = window;
        AdjustmentTerm? Term(string component)
        {
            var terms = (e.AdjustmentTerms ?? []).Where(t => t.Component == component &&
                t.Start < end && t.End > start).Take(2).ToArray();
            if (terms.Length == 0) return null;
            if (terms.Length != 1 || terms[0].Start > start || terms[0].End < end ||
                string.IsNullOrWhiteSpace(terms[0].Source))
                throw new InvalidDataException($"No single {component} term covers the forecast window.");
            return terms[0];
        }
        var rebate = Term("rebate");
        var surcharge = Term("surcharge");
        if ((rebate is null && e.RebateObservedOn is null) || (surcharge is null && e.SurchargeObservedOn is null))
            throw new InvalidDataException("Missing observation date for a price adjustment.");
        if ((rebate is null && e.RebateObservedOn > e.Snapshot) || (surcharge is null && e.SurchargeObservedOn > e.Snapshot))
            throw new InvalidDataException("Adjustment observation follows the pinned vintage.");
        e = e with { Rebate = rebate?.Amount ?? e.Rebate, RebateSource = rebate?.Source ?? e.RebateSource,
            Surcharge = surcharge?.Amount ?? e.Surcharge, SurchargeSource = surcharge?.Source ?? e.SurchargeSource };
        var daily = e.Calendar == "calendar-day";
        if ((!daily && e.Calendar != "calendar-month") || e.PriceBasis != "effective-price-per-unit" ||
            end > e.SupportedUntil || e.ListPrices.Length == 0 || e.Promotions.Length == 0 ||
            string.IsNullOrWhiteSpace(e.RebateSource) || string.IsNullOrWhiteSpace(e.SurchargeSource) ||
            scoringDate < e.Snapshot || e.Signals is null)
            throw new InvalidDataException("No supported measurement window or comparable series.");
        bool Comparable(Observation value) => DateOnly.TryParseExact(
            daily ? value.Period : value.Period + "-01", "yyyy-MM-dd", CultureInfo.InvariantCulture,
            DateTimeStyles.None, out var date) && date <= e.Snapshot;
        if (!e.ListPrices.All(Comparable) || !e.Promotions.All(Comparable))
            throw new InvalidDataException("The observation dates must match the pinned calendar and vintage.");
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
            if (!grid.Support.TryGetValue(model, out var entry) || entry?.Version != version)
                throw new InvalidDataException($"Unknown model support for {model}/{version}.");
            if (model is "list-price" or "promotion-depth")
            {
                var support = entry.Evaluate(version, lead);
                if (support != LeadTimeSupport.Supported)
                    throw new InvalidDataException($"{support} lead-time support for {model}/{version} at {lead.Amount} {lead.Unit}.");
            }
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

        var scoped = e.Signals.Select(s => s.Deserialize<DriverSignal>(JsonSerializerOptions.Web)
            ?? throw new InvalidDataException("Invalid Driver Signal."))
            .Where(s => ((s.EntityType == "Competitor" && s.Entity == grid.Competitor) ||
                (s.EntityType == "Business Unit" && s.Entity == grid.Unit)) && s.BusinessUnit == grid.Unit && s.Market == grid.Market
                && (s.PortfolioWide || s.Brands.Contains(grid.Brand)) && s.EffectiveDate >= e.Snapshot
                && s.EffectiveDate <= target).ToArray();
        var signals = scoped.Where(s => s.ReadyForForecast(e.Currency)).ToArray();
        if (signals.DistinctBy(s => s.Reference).Count() != signals.Length ||
            signals.Any(s => string.IsNullOrWhiteSpace(s.Reference) || string.IsNullOrWhiteSpace(s.SourceCitation)
                || string.IsNullOrWhiteSpace(s.ExtractionModelVersion)))
            throw new InvalidDataException("Duplicate or incomplete signal evidence.");
        object Series(Observation[] observations, string route) => new
        {
            market = grid.Market,
            period = target.ToString(daily ? "yyyy-MM-dd" : "yyyy-MM", CultureInfo.InvariantCulture),
            currency = e.Currency,
            observations,
            forecastWindow = new { start, end },
            signals = signals.Where(s => s.Route == route).ToArray()
        };
        var list = await Call("list-price", grid.Models.ListPrice, Series(e.ListPrices, "list-price"));
        var promo = await Call("promotion-depth", grid.Models.PromotionDepth, Series(e.Promotions, "promotion-depth"));
        var elastic = await Call("elasticity", grid.Models.Elasticity, new
        {
            market = grid.Market,
            period = e.Snapshot.ToString("yyyy-MM", CultureInfo.InvariantCulture),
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
        static decimal RoundEffect(decimal amount) => decimal.Round(amount, 6, MidpointRounding.ToEven);
        var sized = new List<(DriverSignal Signal, decimal Original, decimal Effect, decimal Weighted)>();
        var baselineMove = baseline - e.StartingPrice;
        var baselineDirection = DirectionOf(baselineMove, e.StartingPrice, grid.DeadZone);
        foreach (var signal in signals.Where(s => s.Route != "list-price" && s.Route != "promotion-depth"))
        {
            decimal effect;
            if (signal.Route == "competitor plans")
            {
                if (signal.Trigger is null || !grid.Support.TryGetValue("competitor-price-response", out var support)
                    || support.Version != grid.Models.CompetitorPriceResponse)
                    throw new InvalidDataException("Missing pinned competitor-plan trigger or model support.");
                var response = await Call("competitor-price-response", grid.Models.CompetitorPriceResponse,
                    new
                    {
                        market = grid.Market,
                        period = target.ToString("yyyy-MM", CultureInfo.InvariantCulture),
                        currency = e.Currency,
                        trigger = signal.Trigger
                    });
                effect = response.GetProperty("magnitude").GetDecimal();
            }
            else
                effect = signal.MonetaryEffect();
            var retained = RoundEffect(effect);
            sized.Add((signal, effect, retained, RoundEffect(retained * grid.DriverWeights[signal.Route!])));
        }
        var totals = drivers.ToDictionary(d => d, d => d == "elasticity" ? RoundEffect(magnitude)
            : sized.Where(s => s.Signal.Route == d).Sum(s => s.Effect));
        var contributions = drivers.ToDictionary(d => d, d => RoundEffect(grid.DriverWeights[d] * totals[d]));
        string[] ExplainZero(string driver)
        {
            if (contributions[driver] != 0) return [];
            decimal[] originals = driver == "elasticity" ? [magnitude]
                : sized.Where(s => s.Signal.Route == driver).Select(s => s.Original).ToArray();
            if (originals.Length == 0) return ["No qualifying signal."];
            var reasons = new List<string>();
            if (originals.Contains(0m)) reasons.Add("The recorded effect was zero.");
            if (originals.Any(x => x != 0 && RoundEffect(x) == 0))
                reasons.Add("A nonzero amount rounded to zero before weighting.");
            if (totals[driver] == 0 && originals.Any(x => RoundEffect(x) != 0))
                reasons.Add("The signed effects canceled each other.");
            if (grid.DriverWeights[driver] == 0) reasons.Add("The evidence received zero weight.");
            else if (totals[driver] != 0) reasons.Add("The contribution rounded to zero after weighting.");
            return reasons.ToArray();
        }
        var conflicts = sized.Where(s => e.StartingPrice > 0 && DirectionOf(s.Weighted, e.StartingPrice, grid.DeadZone) is var direction
            && direction != "stable" && direction != baselineDirection)
            .Select(s => new { signal = s.Signal, contribution = s.Weighted, baselineDirection }).ToArray();
        var correction = contributions.Values.Sum();
        var move = baselineMove + correction;
        var direction = DirectionOf(move, e.StartingPrice, grid.DeadZone);
        var lower = move - Offset(list, "lowerBoundOffset") - Offset(promo, "upperBoundOffset");
        var upper = move + Offset(list, "upperBoundOffset") + Offset(promo, "lowerBoundOffset");
        decimal Freshness(DateOnly date) => scoringDate.DayNumber - date.DayNumber <= grid.FreshnessDays
            ? grid.FreshScore : grid.StaleScore;
        var freshness = Freshness(e.Snapshot);
        decimal? credibility = null, agreement = null;
        var score = freshness;
        var weights = new { sourceCredibility = 0m, dataFreshness = 1m, triangulationAgreement = 0m };
        if (signals.Length > 0)
        {
            var rubric = grid.ConfidenceMapping ?? throw new InvalidDataException("Missing pinned signal confidence mapping.");
            if (new[] { rubric.CredibilityWeight, rubric.FreshnessWeight, rubric.AgreementWeight, rubric.ConflictCeiling,
                    rubric.Agreement, rubric.Disagreement }.Concat(rubric.Credibility.Values).Any(x => x is < 0 or > 1)
                || rubric.CredibilityWeight + rubric.FreshnessWeight + rubric.AgreementWeight != 1
                || !rubric.Credibility.TryGetValue("high", out var high)
                || !rubric.Credibility.TryGetValue("medium", out var medium)
                || !rubric.Credibility.TryGetValue("low", out var low) || high <= medium || medium <= low)
                throw new InvalidDataException("Invalid pinned signal confidence mapping.");
            weights = new
            {
                sourceCredibility = rubric.CredibilityWeight,
                dataFreshness = rubric.FreshnessWeight,
                triangulationAgreement = rubric.AgreementWeight
            };
            credibility = signals.Min(s => rubric.Credibility[s.CredibilityTier]);
            freshness = Math.Min(freshness, signals.Min(s => Freshness(s.EffectiveDate)));
            agreement = conflicts.Length == 0 ? rubric.Agreement : rubric.Disagreement;
            score = credibility.Value * weights.sourceCredibility + freshness * weights.dataFreshness
                + agreement.Value * weights.triangulationAgreement;
        }
        var uncapped = score;
        if (conflicts.Length > 0) score = Math.Min(score, grid.ConfidenceMapping!.ConflictCeiling);
        var rationale = new
        {
            baseline = new
            {
                effectivePrice = baseline,
                move = baseline - e.StartingPrice,
                direction = DirectionOf(baseline - e.StartingPrice, e.StartingPrice, grid.DeadZone)
            },
            final = new { effectivePrice = baseline + correction, move, direction, lower, upper, confidence = score },
            e.StartingPrice,
            e.Rebate,
            e.Surcharge,
            e.RebateSource,
            e.SurchargeSource,
            rebateObservedOn = rebate is null ? e.RebateObservedOn : null,
            surchargeObservedOn = surcharge is null ? e.SurchargeObservedOn : null,
            grid.DriverRubric,
            grid.DriverWeights,
            elasticityMagnitude = magnitude,
            contributions,
            correction,
            driverEvidence = drivers.ToDictionary(driver => driver, driver => new
            {
                modelVersion = driver == "elasticity" ? grid.Models.Elasticity
                    : driver == "competitor plans" && sized.Any(s => s.Signal.Route == driver) ? grid.Models.CompetitorPriceResponse : null,
                effects = sized.Where(s => s.Signal.Route == driver).Select(s => new { signal = s.Signal, originalAmount = s.Original, signedEffect = s.Effect, contribution = s.Weighted }),
                originalAmount = driver == "elasticity" ? (decimal?)magnitude : null,
                signedEffect = totals[driver],
                zeroReasons = ExplainZero(driver),
                weight = grid.DriverWeights[driver],
                contribution = contributions[driver],
                source = driver == "elasticity" ? "model" : sized.Any(s => s.Signal.Route == driver) ? "contributing signal" : "no contributing signal"
            }),
            calls,
            signals,
            conflicts,
            grid.ConfidenceRubric,
            dataFreshness = freshness,
            sourceCredibility = credibility,
            triangulationAgreement = agreement,
            confidenceWeights = weights,
            confidenceBeforeCeiling = uncapped,
            grid.ConfidenceMapping,
            scoringDate,
            originDate = e.Snapshot,
            e.Snapshot,
            e.Vintage,
            grid.Models,
            grid.Support,
            grid.WarningThreshold,
            lowConfidenceWarning = score < grid.WarningThreshold,
            sourceCredibilityReason = signals.Length == 0 ? "No qualitative signals contributed" : "Lowest contributing credibility",
            weakestSources = signals.Where(s => grid.ConfidenceMapping!.Credibility[s.CredibilityTier] == credibility).Select(s => s.Reference),
            triangulationReason = signals.Length == 0 ? "No qualitative signals contributed" : "Recorded conflicts",
            retrievalTrace = new { grid.Unit, grid.Brand, grid.Market, e.Vintage, e.Snapshot, e.Calendar, e.PriceBasis },
            inputIssues = scoped.Where(s => !s.ReadyForForecast(e.Currency)).Select(s => new
            {
                s.Reference,
                s.SourceCitation,
                reason = "Signal requires routing or sizing review"
            })
        };
        int legacyMonths = lead.Unit == "month" && lead.Amount == decimal.Truncate(lead.Amount)
            ? decimal.ToInt32(lead.Amount) : 0;
        return new(legacyMonths, target, start, end, baseline + correction, move, Math.Abs(move),
            direction, lower, upper, e.StartingPrice, grid.DeadZone, score, rationale, legacyMonths == 0 ? lead : null);
    }

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast
    private static string DirectionOf(decimal move, decimal startingPrice, decimal threshold) =>
        move == 0 || Math.Abs(move) < threshold * startingPrice ? "stable" : move > 0 ? "increase" : "decrease";
}
