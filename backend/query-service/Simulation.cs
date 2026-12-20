using System.Text.Json;
using PriceHorizon.Predict;

namespace PriceHorizon.Query;

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
public sealed record Operand(string Name, decimal? Value, string Unit, string Source, DateOnly Start, DateOnly End);
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
public sealed record Projection(decimal? Value, string Unit, string? Reason, string Calculation, Operand[] Inputs);
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
public sealed record SimulationCall(string Model, SimulationVersion Declaration, Dictionary<string, JsonElement> Inputs,
    JsonElement Outputs);
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
public sealed record CandidateOutcome(string CandidateId, ForecastBasis Basis, Guid? ForecastId, LiveForecastKey? LiveKey,
    string Unit, string Brand, string Competitor, string Category, string Vintage, string Source,
    decimal? CandidatePrice, decimal CompetitorPrice, SimulationCall[] Calls, Dictionary<string, Projection> Metrics);
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
public sealed record SimulationIssue(string Name, string Version, string Reason);
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
public sealed record SimulationConfidence(decimal? Score, decimal? ModelConfidence, decimal? ModelFreshness,
    decimal? ParentScore, bool Capped, string[] LimitingConfidence, string[] LimitingFreshness,
    DateOnly? ScoringDate, SimulationRubric Rubric, Dictionary<string,string> Issues,
    Dictionary<string, SimulationVersion> Evidence, SimulationIssue[]? InputIssues = null, string[]? UnavailableReasons = null);
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
public sealed record SimulationResult(CandidateOutcome[] Outcomes, SimulationConfidence Confidence);
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
public sealed record OptionGroup(string[] MemberIds);

public static class Simulation
{
    private static readonly string[] Models = ["share-response", "volume", "margin"];

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    public static async Task<SimulationResult> Project(IModelInference inference, ForecastRequest question,
        SelectionResult selection, ForecastGrid grid, CancellationToken ct)
    {
        var snapshot = grid.Simulation ?? throw new InvalidDataException("This publication has no simulation inputs.");
        var basis = selection.Basis!;
        if (snapshot.Market != basis.Market || string.IsNullOrWhiteSpace(snapshot.Category) || string.IsNullOrWhiteSpace(snapshot.Source))
            throw new InvalidDataException("No simulation inputs match the selected market and category.");
        var forecast = selection.Forecast!.Value;
        var competitor = forecast.GetProperty("EffectivePrice").GetDecimal();
        var results = new List<CandidateOutcome>();
        foreach (var candidate in selection.Candidates!)
        {
            if (candidate.EffectivePrice.Value is null) continue;
            var calls = new List<SimulationCall>();
            var start = basis.WindowStart;
            var end = basis.WindowEnd;
            var values = new Dictionary<string, Projection>();
            var period = start.Day == 1 && end == start.AddMonths(1)
                ? FormattableString.Invariant($"{start:yyyy-MM}")
                : FormattableString.Invariant($"{start:yyyy-MM-dd}/{end:yyyy-MM-dd}");
            var context = new Dictionary<string, JsonElement>
            {
                ["businessUnit"] = JsonSerializer.SerializeToElement(question.Unit),
                ["brand"] = JsonSerializer.SerializeToElement(question.Brand),
                ["category"] = JsonSerializer.SerializeToElement(snapshot.Category),
                ["competitor"] = JsonSerializer.SerializeToElement(question.Competitor),
                ["market"] = JsonSerializer.SerializeToElement(basis.Market),
                ["period"] = JsonSerializer.SerializeToElement(period),
                ["currency"] = JsonSerializer.SerializeToElement(candidate.Currency),
                ["candidateId"] = JsonSerializer.SerializeToElement(candidate.CandidateId),
                ["candidatePrice"] = JsonSerializer.SerializeToElement(candidate.EffectivePrice.Value),
                ["competitorPrice"] = JsonSerializer.SerializeToElement(competitor),
                ["forecastVersion"] = JsonSerializer.SerializeToElement(new
                {
                    vintage = grid.Evidence.Vintage, models = grid.Models,
                    publicationConfiguration = grid.ConfigurationVersion
                }),
                ["inputSnapshot"] = JsonSerializer.SerializeToElement(snapshot.Source)
            };
            foreach (var model in Models)
            {
                var metric = model == "share-response" ? "share" : model;
                var unit = model switch { "share-response" => "fraction", "volume" => "units", _ => "margin" };
                var reason = candidate.EffectivePrice.Reason;
                if (!snapshot.Registry.TryGetValue(model, out var version))
                    reason ??= $"Missing {model} declaration.";
                if (reason is not null || candidate.EffectivePrice.Value is null)
                {
                    values[metric] = new(null, version?.Unit ?? unit, reason ?? "Missing candidate price.", model, []);
                    continue;
                }
                var sent = new Dictionary<string, JsonElement>(context);
                var missing = new List<string>();
                foreach (var name in version!.InputNames)
                {
                    if ((!context.TryGetValue(name, out var input) && !snapshot.Inputs.TryGetValue(name, out input)) ||
                        input.ValueKind is JsonValueKind.Null or JsonValueKind.Undefined)
                        missing.Add(name);
                    else
                        sent[name] = input;
                }
                if (missing.Count > 0)
                {
                    values[metric] = new(null, version.Unit, "Missing inputs: " + string.Join(", ", missing), model, []);
                    continue;
                }
                var output = await inference.InvokeAsync(model, version.Version, sent, ct);
                calls.Add(new(model, version, sent, output));
                var reference = model + "/" + version.Version;
                decimal raw = 0;
                bool valid = output.TryGetProperty(version.Output, out var result) && result.ValueKind == JsonValueKind.Number &&
                    result.TryGetDecimal(out raw) && output.TryGetProperty("unit", out var declared) &&
                    declared.ValueKind == JsonValueKind.String && declared.GetString() == version.Unit;
                decimal? normalized = !valid ? null : metric switch
                {
                    "share" when version.Unit == "percent" && raw is >= 0 and <= 100 => raw / 100,
                    "share" when version.Unit == "fraction" && raw is >= 0 and <= 1 => raw,
                    "volume" when version.Unit == "thousand units" && raw >= 0 && raw <= decimal.MaxValue / 1000 => raw * 1000,
                    "volume" when version.Unit == "units" && raw >= 0 => raw,
                    "margin" => raw,
                    _ => null
                };
                values[metric] = new(normalized, metric == "margin" ? version.Unit : unit,
                    normalized is null ? $"Invalid {model} value or unit." : null, reference,
                    [new(version.Output, valid ? raw : null, version.Unit, reference, start, end)]);
            }
            Operand Field(string name) => new(name, values[name].Value, values[name].Unit, values[name].Calculation, start, end);
            var volume = Field("volume");
            var share = Field("share");
            var price = new Operand("price", candidate.EffectivePrice.Value, candidate.Currency + "/unit", candidate.CandidateId, start, end);
            var history = snapshot.HistoricalVolumes.Where(h => h.Category == snapshot.Category && h.Market == basis.Market &&
                h.Start == start.AddYears(-1) && h.End == end.AddYears(-1) &&
                h.End.DayNumber - h.Start.DayNumber == end.DayNumber - start.DayNumber &&
                h.Unit == "units" && h.Value > 0).ToArray();
            var historical = history.Length == 1 ? history[0] : null;
            var historyReason = historical is null ? "No unique comparable prior-year volume."
                : string.IsNullOrWhiteSpace(historical.Source) || string.IsNullOrWhiteSpace(historical.Vintage)
                    ? "Prior-year volume is missing its source or vintage." : null;
            var prior = new Operand("priorYearVolume", historical?.Value, "units",
                historyReason ?? historical!.Source + "/" + historical.Vintage,
                start.AddYears(-1), end.AddYears(-1));
            var categoryReason = values["volume"].Reason ?? values["share"].Reason ??
                (share.Value <= 0 ? "A positive volume share is required." : volume.Value == 0 ? "Zero brand volume is incompatible with positive share." : null);
            values["category_units"] = Derived("units", "volume / share", categoryReason,
                () => volume.Value!.Value / share.Value!.Value, volume, share);
            var category = Field("category_units");
            values["category_growth"] = Derived("percent", "100 × (category units − prior-year units) / prior-year units",
                values["category_units"].Reason ?? historyReason,
                () => (category.Value!.Value - prior.Value!.Value) / prior.Value.Value * 100, category, prior);
            values["revenue"] = Derived(candidate.Currency, "price × volume", candidate.EffectivePrice.Reason ?? values["volume"].Reason,
                () => price.Value!.Value * volume.Value!.Value, price, volume);
            results.Add(new(candidate.CandidateId, basis, selection.ForecastId, selection.Key, question.Unit, question.Brand,
                question.Competitor, snapshot.Category, grid.Evidence.Vintage, snapshot.Source, candidate.EffectivePrice.Value,
                competitor, calls.ToArray(), values));
        }
        decimal? parent = forecast.TryGetProperty("Confidence", out var confidence) &&
            confidence.ValueKind == JsonValueKind.Number && confidence.TryGetDecimal(out var value) ? value : null;
        return new(results.ToArray(), Score(results, snapshot.Rubric, grid.Evidence.Snapshot, parent));
    }

    private static Projection Derived(string unit, string rule, string? reason, Func<decimal> calculate, params Operand[] operands)
    {
        if (reason is not null) return new(null, unit, reason, rule, operands);
        try { return new(calculate(), unit, null, rule, operands); }
        catch (OverflowException) { return new(null, unit, "The result exceeds the supported numeric range.", rule, operands); }
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
    public static SimulationConfidence Score(IEnumerable<CandidateOutcome> outcomes, SimulationRubric rubric, DateOnly? date, decimal? parent)
    {
        if (date == default(DateOnly)) date = null;
        var failures = new List<SimulationIssue>();
        var confidence = new Dictionary<string,decimal>();
        var freshness = new Dictionary<string,decimal>();
        var evidence = new Dictionary<string, SimulationVersion>();
        foreach (var call in outcomes.SelectMany(o => o.Calls).DistinctBy(c => (c.Model, c.Declaration.Version)))
        {
            var v = call.Declaration;
            var id = call.Model + "/" + v.Version;
            evidence[id] = v;
            var before = failures.Count;
            void Check(bool invalid, string reason)
            {
                if (invalid) failures.Add(new(call.Model, v.Version, reason));
            }
            Check(v.Lower is null, "missing lower endpoint");
            Check(v.Upper is null, "missing upper endpoint");
            Check(v.Upper < v.Lower, "inverted interval");
            Check(string.IsNullOrWhiteSpace(v.Calibration), "missing calibration version");
            Check(v.ReferenceWidth is null, "missing reference width");
            Check(v.ReferenceWidth <= 0, "nonpositive reference width");
            Check(v.Coverage is null, "missing interval coverage");
            Check(v.ReferenceCoverage is null, "missing reference coverage");
            Check(v.Coverage is <= 0 or > 1, "invalid interval coverage");
            Check(v.ReferenceCoverage is <= 0 or > 1, "invalid reference coverage");
            Check(v.Coverage.HasValue && v.ReferenceCoverage.HasValue && v.Coverage != v.ReferenceCoverage, "coverage mismatch");
            void Compare(string? interval, string? reference, string field)
            {
                Check(string.IsNullOrWhiteSpace(interval), "missing interval " + field);
                Check(string.IsNullOrWhiteSpace(reference), "missing reference " + field);
                Check(!string.IsNullOrWhiteSpace(interval) && !string.IsNullOrWhiteSpace(reference) &&
                    interval != reference, field + " mismatch");
            }
            Compare(v.Unit, v.ReferenceUnit, "unit");
            Compare(v.Period, v.ReferencePeriod, "period");
            Check(v.Validated is null, "missing validation date");
            Check(v.Validated > date, "validation postdates scoring date");
            if (failures.Count != before || date is null) continue;
            try
            {
                confidence[id] = (v.Upper!.Value - v.Lower!.Value) / v.ReferenceWidth!.Value <= rubric.WidthLimit
                    ? rubric.NarrowScore : rubric.WideScore;
            }
            catch (OverflowException)
            {
                Check(true, "normalized interval exceeds the supported numeric range");
                continue;
            }
            freshness[id] = date.Value.DayNumber - v.Validated!.Value.DayNumber <= rubric.FreshDays ? rubric.FreshScore : rubric.StaleScore;
        }
        var reasons = new List<string>();
        if (evidence.Count == 0) reasons.Add("no invoked model versions");
        if (date is null) reasons.Add("missing scoring date");
        if (parent is null) reasons.Add("missing parent confidence");
        if (failures.Count > 0) reasons.Add("model evidence unavailable");
        var issues = failures.GroupBy(i => i.Name + "/" + i.Version)
            .ToDictionary(g => g.Key, g => string.Join(", ", g.Select(i => i.Reason)));
        if (reasons.Count > 0) return new(null, null, null, parent, false, [], [], date, rubric, issues, evidence,
            failures.ToArray(), reasons.ToArray());
        decimal c = confidence.Values.Min(), f = freshness.Values.Min();
        var raw = c * rubric.ConfidenceWeight + f * rubric.FreshnessWeight;
        return new(Math.Min(parent!.Value,raw), c, f, parent, raw > parent, confidence.Where(p => p.Value == c).Select(p => p.Key).ToArray(),
            freshness.Where(p => p.Value == f).Select(p => p.Key).ToArray(), date, rubric, issues, evidence, [], []);
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
    public static OptionGroup[] Group(PositionCandidate[] candidates, SimulationResult simulation, Dictionary<string,decimal>? limits)
    {
        var outcomes = simulation.Outcomes.ToDictionary(o => o.CandidateId);
        var byId = candidates.ToDictionary(c => c.CandidateId);
        var groups = new List<List<string>>();
        string[] fields = ["share","relative_price_index","price_gap","volume","category_growth","revenue","margin"];
        bool Points(string field) => field is "share" or "relative_price_index";
        decimal Threshold(string field)
        {
            var baseline = Points(field) ? 1m : .01m;
            var limit = limits?.GetValueOrDefault(field, baseline) ?? baseline;
            if (limit < 0 || limit > 2 * baseline)
                throw new InvalidDataException("Invalid materiality threshold for " + field);
            return limit;
        }
        var thresholds = fields.ToDictionary(field => field, Threshold);
        decimal? Value(PositionCandidate c, string field) => field switch
        {
            "relative_price_index" => c.RelativePriceIndex.Value,
            "price_gap" => c.PriceGap.Value,
            "share" => outcomes[c.CandidateId].Metrics[field].Value * 100,
            _ => outcomes[c.CandidateId].Metrics[field].Value
        };
        bool Comparable(PositionCandidate a, PositionCandidate b)
        {
            if (!outcomes.ContainsKey(a.CandidateId) || !outcomes.ContainsKey(b.CandidateId)) return false;
            foreach (var field in fields)
            {
                if (Value(a,field) is not decimal x || Value(b,field) is not decimal y) return false;
                var limit = thresholds[field];
                if (!Points(field))
                {
                    // Opposite signs differ by at least the larger magnitude.
                    if (Math.Sign(x) * Math.Sign(y) < 0) return false;
                    limit *= Math.Max(Math.Abs(x), Math.Abs(y));
                }
                if (Math.Abs(x - y) > limit) return false;
            }
            return true;
        }
        foreach (var c in candidates.OrderBy(c => c.PriceGap.Value is null).ThenBy(c => c.PriceGap.Value))
        {
            if (groups.Count > 0 && (groups.Count > 1 || groups[0].Count + 1 < candidates.Length) &&
                groups[^1].All(id => Comparable(byId[id], c))) groups[^1].Add(c.CandidateId);
            else groups.Add([c.CandidateId]);
        }
        return groups.Select(g => new OptionGroup(g.ToArray())).ToArray();
    }
}
