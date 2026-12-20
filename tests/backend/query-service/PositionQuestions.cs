using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using PriceHorizon.Predict;
using PriceHorizon.Query;
using Temporalio.Client;
using Xunit;

public sealed class PositionQuestions
{
    private static readonly ForecastBasis Basis = new(Guid.Empty, "Texas", new(2026, 1, 1), new(2026, 7, 1),
        new(2026, 7, 1), new(2026, 8, 1), "effective-price-per-unit");
    private static readonly OriginPrice Own = new("A", "Texas", Basis.Origin, "USD", Basis.Metric, 9m, "January sales");
    private static readonly ComparableMatch Match = new("A", "B", "Texas", "accepted");

    private static PositionCandidate[] Calculate(decimal? own, decimal? start, decimal? target,
        string match = "accepted", string market = "Texas") =>
        Position.Evaluate("Strategic", Basis, "USD", Own with { EffectivePrice = own, Market = market },
            Match with { Status = match }, JsonSerializer.SerializeToElement(new { StartingPrice = start,
                EffectivePrice = target, Confidence = .4m, Rationale = new { lowConfidenceWarning = true } }));

    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    [Theory]
    [InlineData(9, 10, 11, "9.90", "9.45", "9.00")]
    [InlineData(11, 10, 11, "12.10", "11.55", "13.20")]
    [InlineData(10, 10, 11, "11", "10.5", "11")]
    [InlineData(10, 10, 9, "9", "9.5", "9")]
    [InlineData(9, 10, 10, "9", "9", "9")]
    [InlineData(8, 10, 2, "1.6", "4.8", "0")]
    public void PricesFollowTheOriginRelationship(int own, int start, int target, string match, string midway, string diverge)
    {
        var candidates = Calculate(own, start, target);
        var prices = new[] { (decimal)own, Parse(match), Parse(midway), Parse(diverge) };
        Assert.Equal(prices, candidates.Select(c => c.EffectivePrice.Value!.Value));
        Assert.Equal(prices.Select(p => Math.Abs(p - target)), candidates.Select(c => c.PriceGap.Value!.Value));
        Assert.Equal(prices.Select(p => p * 100 / target), candidates.Select(c => c.RelativePriceIndex.Value!.Value));
        static decimal Parse(string value) => decimal.Parse(value, System.Globalization.CultureInfo.InvariantCulture);
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetypes
    [Fact]
    public void LargePricesRetainEveryRepresentableResult()
    {
        var flat = Calculate(decimal.MaxValue, decimal.MaxValue, decimal.MaxValue);
        Assert.All(flat, c => Assert.Equal(decimal.MaxValue, c.EffectivePrice.Value));
        Assert.All(flat, c => Assert.Equal(100m, c.RelativePriceIndex.Value));
        var increase = Calculate(decimal.MaxValue, 2, 3);
        Assert.Null(increase[1].EffectivePrice.Value);
        var discount = Calculate(2, 4, decimal.MaxValue);
        Assert.Equal(2m, discount[3].EffectivePrice.Value);
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine
    [Fact]
    public void CurrentObservationIsIndependentOfForecastOriginAndCandidateAvailability()
    {
        var current = Own with { Origin = Basis.Origin.AddDays(1), Source = "sales-2" };
        var evidence = QuestionPrice.Resolve(new(current, [.3m]), Basis, "USD");
        Assert.Equal(current, evidence.Observation);
        Assert.Null(evidence.UnavailableReason);
        var candidates = Position.Evaluate("Strategic", Basis, "USD", evidence.Observation, Match,
            JsonSerializer.SerializeToElement(new { StartingPrice = 10, EffectivePrice = 11, Confidence = .8m, Rationale = new { lowConfidenceWarning = false } }));
        Assert.Equal(new decimal?[] { 9, 9.9m, 9.45m, 9 }, candidates.Select(c => c.EffectivePrice.Value));
        foreach (var invalid in new[] { current with { Source = "" }, current with { Currency = "EUR" },
            current with { EffectivePrice = -1 }, current with { Market = "Maine" }, current with { PriceBasis = "case" } })
        {
            var missing = QuestionPrice.Resolve(new(invalid, [.3m]), Basis, "USD");
            Assert.Null(missing.Observation);
            Assert.NotNull(missing.UnavailableReason);
            Assert.Equal(.3m, Assert.Single(missing.MarginTargets));
        }
        Assert.Contains("market", QuestionPrice.Resolve(null, Basis, "USD").UnavailableReason);
    }

    internal sealed record Portfolio(string Name, decimal? Own, decimal Start, decimal Target,
        string Decision, decimal?[] Prices, string Status = "accepted");

    internal static readonly Portfolio[] Portfolios =
    [
        new("discount", 9, 10, 11, "Strategic", [9, 9.90m, 9.45m, 9]),
        new("tactical-discount", 9, 10, 11, "Tactical", [9, 9.90m, 9.45m]),
        new("premium", 11, 10, 11, "Strategic", [11, 12.10m, 11.55m, 13.20m]),
        new("parity-rise", 10, 10, 11, "Strategic", [10, 11, 10.5m, 11]),
        new("parity-fall", 10, 10, 9, "Strategic", [10, 9, 9.5m, 9]),
        new("flat", 9, 10, 10, "Strategic", [9, 9, 9, 9]),
        new("floor", 8, 10, 2, "Strategic", [8, 1.6m, 4.8m, 0]),
        new("flagged", 9, 10, 11, "Strategic", [9, null, null, null], "flagged"),
        new("cleared", 9, 10, 11, "Strategic", [9, 9.90m, 9.45m, 9]),
        new("missing-own", null, 10, 11, "Strategic", [null, null, null, null]),
        new("zero-start", 9, 0, 11, "Strategic", [9, null, null, null]),
        new("zero-target", 9, 10, 0, "Strategic", [9, 0, 4.5m, 0])
    ];

    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Test Scenarios
    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    internal static void CheckPortfolio(Portfolio portfolio, SelectionResult result, string market)
    {
        Assert.Equal(market, result.Basis!.Market);
        var forecast = result.Forecast!.Value;
        Assert.Equal(portfolio.Start, forecast.GetProperty("StartingPrice").GetDecimal());
        Assert.Equal(portfolio.Target, forecast.GetProperty("EffectivePrice").GetDecimal());
        var rationale = forecast.GetProperty("Rationale");
        string[] names = ["Hold", "Match", "Close the Gap", "Diverge"];
        var candidates = result.Candidates!;
        Assert.Equal(names.Take(portfolio.Prices.Length), candidates.Select(c => c.CandidateId));
        for (var i = 0; i < candidates.Length; i++)
        {
            var c = candidates[i];
            var price = portfolio.Prices[i];
            var priceReason = price.HasValue ? null : portfolio.Own is null ? "Own-brand"
                : portfolio.Status == "flagged" ? "under review" : "positive";
            var gapReason = portfolio.Status == "flagged" ? "under review" : priceReason;
            CheckField(c.EffectivePrice, price, priceReason);
            CheckField(c.PriceGap, gapReason is null ? Math.Abs(price!.Value - portfolio.Target) : null, gapReason);
            var indexReason = gapReason ?? (portfolio.Target == 0 ? "zero target" : null);
            CheckField(c.RelativePriceIndex, indexReason is null ? price * 100 / portfolio.Target : null, indexReason);
            Assert.Equal("USD", c.Currency);
            Assert.Equal(forecast.GetProperty("Confidence").GetDecimal(), c.Confidence);
            Assert.Equal(rationale.GetProperty("lowConfidenceWarning").GetBoolean(), c.LowConfidenceWarning);
            Assert.True(JsonElement.DeepEquals(rationale, c.Rationale));
        }

        static void CheckField(PositionValue actual, decimal? expected, string? reason)
        {
            Assert.Equal(expected, actual.Value);
            if (reason is null) Assert.Null(actual.Reason);
            else Assert.Contains(reason, actual.Reason);
        }
    }

    // @app-spec specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Test Scenarios
    [Fact]
    public void UnavailableValuesKeepIndependentPricesAndExplainTheirOwnReason()
    {
        var flagged = Calculate(9, 10, 11, "flagged");
        Assert.Equal(9m, flagged[0].EffectivePrice.Value);
        Assert.All(flagged, c => Assert.Contains("under review", c.PriceGap.Reason));
        Assert.All(flagged.Skip(1), c => Assert.Null(c.EffectivePrice.Value));
        Assert.Equal(2m, Calculate(9, 10, 11)[0].PriceGap.Value);
        Assert.All(Calculate(9, 10, 11, market: "Oregon"), c => Assert.Null(c.EffectivePrice.Value));
        Assert.All(Calculate(null, 10, 11), c => Assert.Contains("Own-brand", c.EffectivePrice.Reason));
        var invalidBase = Calculate(9, 0, 11);
        Assert.Equal(2m, invalidBase[0].PriceGap.Value);
        Assert.Contains("positive", invalidBase[1].EffectivePrice.Reason);
        var zero = Calculate(9, 10, 0);
        Assert.Equal(0m, zero[1].EffectivePrice.Value);
        Assert.Equal(4.5m, zero[2].PriceGap.Value);
        Assert.All(zero, c => Assert.Contains("zero target", c.RelativePriceIndex.Reason));
    }

    // @app-spec specs/application/technical/environments.md § Environments § Local
    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    [Fact]
    [Trait("Category", "golden-question")]
    public async Task ModelBackedQuestionsProduceTheExpectedPositioningOptions()
    {
        // The golden installation owns the curated Texas series (own 9, competitor 10 -> 11)
        // and serves the pinned models. The fixture-only AppHost is not that installation.
        var endpoint = Environment.GetEnvironmentVariable("PRICEHORIZON_GOLDEN_QUERY_URL");
        Assert.SkipUnless(Uri.TryCreate(endpoint, UriKind.Absolute, out var uri) && uri.Scheme == "https",
            "Missing prerequisite: a model-backed golden Query deployment with the curated Texas prices.");
        var address = Environment.GetEnvironmentVariable("PRICEHORIZON_GOLDEN_TEMPORAL_ADDRESS");
        var token = Environment.GetEnvironmentVariable("PRICEHORIZON_GOLDEN_QUERY_TOKEN");
        Assert.SkipUnless(!string.IsNullOrWhiteSpace(address) && !string.IsNullOrWhiteSpace(token),
            "Missing prerequisite: golden Query credentials and the matching Temporal endpoint.");
        using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false }) { BaseAddress = uri };
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token);
        var temporal = await TemporalClient.ConnectAsync(new(address!) { Tls = new() });
        foreach (var portfolio in Portfolios)
        {
            using var response = await http.PostAsJsonAsync("/questions", new {
                unit = "position-" + portfolio.Name,
                question = "Where will Competitor Brand's effective price be in Texas in 6 months for Brand A?",
                questionDecision = portfolio.Decision }, TestContext.Current.CancellationToken);
            var answer = await response.Content.ReadFromJsonAsync<JsonElement>(TestContext.Current.CancellationToken);
            Assert.True(response.IsSuccessStatusCode, answer.ToString());
            Assert.Equal("answer", answer.GetProperty("code").GetString());
            Assert.NotEmpty(answer.GetProperty("candidates").EnumerateArray());
            var result = await temporal.GetWorkflowHandle(answer.GetProperty("requestId").GetString()!).GetResultAsync<SelectionResult>();
            CheckPortfolio(portfolio, result, "Texas");
            if (portfolio.Name == "discount")
            {
                var simulation = Assert.IsType<SimulationResult>(result.Simulation);
                var hold = Assert.Single(simulation.Outcomes, o => o.CandidateId == "Hold");
                Assert.Equal(9m, hold.CandidatePrice);
                Assert.Equal(.20m, hold.Metrics["share"].Value);
                Assert.Equal(120m, hold.Metrics["volume"].Value);
                Assert.Equal(600m, hold.Metrics["category_units"].Value);
                Assert.Equal(20m, hold.Metrics["category_growth"].Value);
                Assert.Equal(500m, Assert.Single(hold.Metrics["category_growth"].Inputs, i => i.Name == "priorYearVolume").Value);
                Assert.Equal(1080m, hold.Metrics["revenue"].Value);
                Assert.All(hold.Calls, call => Assert.Equal(9m, call.Inputs["candidatePrice"].GetDecimal()));
                Assert.Contains("volume/" + hold.Calls.Single(c => c.Model == "volume").Declaration.Version,
                    simulation.Confidence.LimitingConfidence);
                Assert.True(result.Groups!.Length >= 2);
                Assert.Equal(result.Candidates!.Select(c => c.CandidateId).Order(),
                    result.Groups.SelectMany(g => g.MemberIds).Order());
            }
        }
    }
}
