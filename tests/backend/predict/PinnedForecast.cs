using System.Text.Json;
using PriceHorizon.Predict;
using Xunit;

public sealed class PinnedForecast
{
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    [Fact]
    public void CalendarAndElapsedDurationsResolveAgainstOnePinnedPeriod()
    {
        var e = Grid().Evidence with { Snapshot = new(2026, 1, 31) };
        Assert.Equal(new DateOnly(2026, 2, 28), ForecastWindow.Resolve(e, new(1, "month"))!.Target);
        Assert.Equal(new DateOnly(2026, 3, 2), ForecastWindow.Resolve(e, new(30, "day"))!.Target);
        var custom = new MeasurementPeriod(new(2026, 2, 15), new(2026, 3, 15), e.PriceBasis);
        var window = ForecastWindow.Resolve(e with { MeasurementPeriods = [custom] }, new(1, "month"));
        Assert.Equal(custom.Start, window!.Start);
        Assert.Equal(custom.End, window.End);
        Assert.Null(ForecastWindow.Resolve(e with { MeasurementPeriods = [custom, custom] }, new(30, "day")));
        Assert.Null(ForecastWindow.Resolve(e, new(decimal.MaxValue, "week")));
    }

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    [Fact]
    public async Task LiveTermsAndObservedFallbackCarryTheirOwnSources()
    {
        var grid = Grid();
        var observationDate = grid.Evidence.Snapshot.AddDays(-1);
        var terms = new AdjustmentTerm("rebate", new(2026, 11, 1), new(2026, 12, 1), 1m, "november-contract");
        grid = grid with { Evidence = grid.Evidence with { AdjustmentTerms = [terms], SurchargeObservedOn = observationDate } };
        var result = await new ForecastComputer(new MonetaryModels()).ComputeAsync(grid, 1, grid.Evidence.Snapshot,
            TestContext.Current.CancellationToken);
        var rationale = JsonSerializer.SerializeToElement(result.Rationale);
        Assert.Equal(1m, rationale.GetProperty("Rebate").GetDecimal());
        Assert.Equal("november-contract", rationale.GetProperty("RebateSource").GetString());
        Assert.Equal(observationDate, rationale.GetProperty("surchargeObservedOn").Deserialize<DateOnly>());
        var undated = grid with { Evidence = grid.Evidence with { SurchargeObservedOn = null } };
        var computer = new ForecastComputer(new MonetaryModels());
        var ct = TestContext.Current.CancellationToken;
        await Assert.ThrowsAsync<InvalidDataException>(() => computer.ComputeAsync(undated, 1, grid.Evidence.Snapshot, ct));
        await Assert.ThrowsAsync<InvalidDataException>(() => computer.ComputeAsync(undated, new LeadTime(1, "month"), grid.Evidence.Snapshot, ct));
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    [Fact]
    public void LeadTimeConversionIsExactAcrossTheDecimalRange()
    {
        const decimal smallest = 1e-28m;
        var support = new ModelSupport("v1", null, new(2026, 12, 3),
            [new(smallest, "millisecond"), new(smallest, "second"), new(decimal.MaxValue, "week")]);
        Assert.Equal(LeadTimeSupport.Supported, support.Evaluate("v1", new(smallest, "millisecond")));
        Assert.Equal(LeadTimeSupport.Unsupported, support.Evaluate("v1", new(2 * smallest, "millisecond")));
        Assert.Equal(LeadTimeSupport.Supported, support.Evaluate("v1", new(1000 * smallest, "millisecond")));
        Assert.Equal(LeadTimeSupport.Supported, support.Evaluate("v1", new(decimal.MaxValue, "week")));
        Assert.Equal(LeadTimeSupport.Unsupported, support.Evaluate("v1", new(decimal.MaxValue - 1, "week")));
    }

    private static ForecastGrid Grid() => JsonSerializer.Deserialize<ForecastGrid>(
        File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "first-publication.json")))!;

    private sealed class MonetaryModels(decimal effect = -0.400001m, string unit = "USD/unit") : IModelInference
    {
        public List<string> Calls { get; } = [];
        public Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct)
        {
            Calls.Add(model);
            var result = model == "elasticity"
                ? JsonSerializer.SerializeToElement(new { effect, unit })
                : JsonSerializer.SerializeToElement(new
                {
                    point = model == "list-price" ? 10.5m : 1.25m,
                    lowerBoundOffset = 0.35m,
                    upperBoundOffset = 0.45m,
                    unit = "USD/unit"
                });
            return Task.FromResult(result);
        }
    }

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Forecast confidence score
    // @app-spec specs/application/technical/predict-computation.md § Facts
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package § Forecast confidence warning
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task WeightedCorrectionsRoundHalfEvenAndWarningBoundaryIsStrict()
    {
        var grid = Grid() with { WarningThreshold = 0.4m };
        var result = await new ForecastComputer(new MonetaryModels()).ComputeAsync(
            grid, 1, new DateOnly(2026, 12, 3), TestContext.Current.CancellationToken);
        Assert.Equal(0.05m, result.Move);
        Assert.Equal("stable", result.Direction);
        Assert.Equal(0.4m, result.Confidence);
        var rationale = JsonSerializer.SerializeToElement(result.Rationale);
        Assert.False(rationale.GetProperty("lowConfidenceWarning").GetBoolean());
        Assert.Equal(0.25m, rationale.GetProperty("baseline").GetProperty("move").GetDecimal());
        Assert.Equal(JsonValueKind.Null, rationale.GetProperty("sourceCredibility").ValueKind);
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    [Fact]
    public async Task CalendarMonthsClipAndTheWindowUsesTheWholeTargetMonth()
    {
        var grid = Grid();
        grid = grid with { Evidence = grid.Evidence with { Snapshot = new(2027, 1, 31) } };
        var result = await new ForecastComputer(new MonetaryModels()).ComputeAsync(grid, 1, new(2027, 2, 1), TestContext.Current.CancellationToken);
        Assert.Equal(new DateOnly(2027, 2, 28), result.Target);
        Assert.Equal(new DateOnly(2027, 2, 1), result.WindowStart);
        Assert.Equal(new DateOnly(2027, 3, 1), result.WindowEnd);
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    [Fact]
    public async Task MissingBaselineHorizonSupportPreventsInference()
    {
        var grid = Grid();
        var models = new MonetaryModels();
        var compute = new ForecastComputer(models);
        grid.Support["list-price"] = grid.Support["list-price"] with { MonthHorizons = [1, 3, 6] };
        await Assert.ThrowsAsync<InvalidDataException>(() => compute.ComputeAsync(grid, 12, new(2026, 12, 3), TestContext.Current.CancellationToken));
        Assert.Empty(models.Calls);
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    [Fact]
    public void SupportUsesThePinnedVersionAndSeparatesCalendarFromElapsedTime()
    {
        var support = new ModelSupport("v1", [12], default, [new(2, "week")]);
        Assert.Equal(LeadTimeSupport.Supported, support.Evaluate("v1", new(1, "year")));
        Assert.Equal(LeadTimeSupport.Supported, support.Evaluate("v1", new(336, "hour")));
        Assert.Equal(LeadTimeSupport.Supported, (support with { LeadTimes = [new(1.5m, "day")] }).Evaluate("v1", new(36, "hour")));
        Assert.Equal(LeadTimeSupport.Unsupported, support.Evaluate("v1", new(365, "day")));
        Assert.Equal(LeadTimeSupport.Unknown, support.Evaluate("v2", new(1, "year")));
        Assert.Equal(LeadTimeSupport.Unknown, (support with { LeadTimes = [new(0, "week")] }).Evaluate("v1", new(1, "year")));
        Assert.Equal(LeadTimeSupport.Unknown, new ModelSupport("v1", null, default).Evaluate("v1", new(1, "month")));
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task AbsentCompetitorPlansProduceZeroContributionWithoutCallingTheResponseModel()
    {
        var grid = Grid();
        var models = new MonetaryModels();
        var result = await new ForecastComputer(models).ComputeAsync(
            grid, 1, new(2026, 12, 3), TestContext.Current.CancellationToken);
        Assert.DoesNotContain("competitor-price-response", models.Calls);
        var rationale = JsonSerializer.SerializeToElement(result.Rationale);
        Assert.Equal(0m, rationale.GetProperty("contributions").GetProperty("competitor plans").GetDecimal());
        var evidence = rationale.GetProperty("driverEvidence").GetProperty("competitor plans");
        Assert.Equal(0m, evidence.GetProperty("contribution").GetDecimal());
        Assert.Equal(JsonValueKind.Null, evidence.GetProperty("modelVersion").ValueKind);
        Assert.Empty(rationale.GetProperty("signals").EnumerateArray());
        Assert.False(string.IsNullOrWhiteSpace(evidence.GetProperty("source").GetString()));
    }

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task RejectsCoefficientWhereAPriceEffectIsRequired()
    {
        var compute = new ForecastComputer(new MonetaryModels(unit: "dimensionless"));
        await Assert.ThrowsAsync<InvalidDataException>(() => compute.ComputeAsync(Grid(), 1, new(2026, 12, 3), TestContext.Current.CancellationToken));
    }

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task DailyTaxReversalReconcilesTheBandAndCapsConfidence()
    {
        var grid = Grid();
        var tax = new DriverSignal("tax-1", "filing-1", "regulatory filing", grid.Evidence.Snapshot,
            grid.Evidence.Snapshot.AddDays(1), grid.Competitor, [grid.Brand], false, grid.Market,
            "tax change", "decrease", 4m, 6m, 1m, null, "Competitor", grid.Unit, "extract-v1", "USD/unit", "filing-1:tax-table");
        var nextMarket = tax with { Reference = "other-market", Market = "other" };
        grid = grid with
        {
            Evidence = grid.Evidence with
            {
                Calendar = "calendar-day",
                Signals = [JsonSerializer.SerializeToElement(tax), JsonSerializer.SerializeToElement(nextMarket),
                JsonSerializer.SerializeToElement(tax with { EntityType = "Business Unit" })]
            }
        };
        await Assert.ThrowsAsync<InvalidDataException>(() => new ForecastComputer(new MonetaryModels())
            .ComputeAsync(grid, 1, grid.Evidence.Snapshot, TestContext.Current.CancellationToken));
        grid = grid with
        {
            Evidence = grid.Evidence with
            {
                ListPrices = [new("2026-10-10", 9m), new("2026-10-11", 10m)],
                Promotions = [new("2026-10-10", 0.9m), new("2026-10-11", 1m)]
            }
        };
        var result = await new ForecastComputer(new MonetaryModels()).ComputeAsync(grid, 1, grid.Evidence.Snapshot,
            TestContext.Current.CancellationToken);
        Assert.Equal(grid.Evidence.Snapshot.AddMonths(1), result.WindowStart);
        Assert.Equal(result.WindowStart.AddDays(1), result.WindowEnd);
        Assert.Equal(-0.45m, result.Move);
        Assert.Equal("decrease", result.Direction);
        Assert.Equal(-1.25m, result.Lower);
        Assert.Equal(0.35m, result.Upper);
        Assert.Equal(0.35m, result.Confidence);
        var rationale = JsonSerializer.SerializeToElement(result.Rationale);
        var included = Assert.Single(rationale.GetProperty("signals").EnumerateArray());
        Assert.Equal("high", included.GetProperty("CredibilityTier").GetString());
        Assert.Equal("extract-v1", included.GetProperty("ExtractionModelVersion").GetString());
        Assert.Single(rationale.GetProperty("conflicts").EnumerateArray());
        Assert.Equal(-0.5m, rationale.GetProperty("contributions").GetProperty("tax").GetDecimal());
        Assert.Equal(result.Direction, rationale.GetProperty("final").GetProperty("direction").GetString());

        var zero = grid with { Evidence = grid.Evidence with { StartingPrice = 0m } };
        var zeroResult = await new ForecastComputer(new MonetaryModels()).ComputeAsync(zero, 1, grid.Evidence.Snapshot,
            TestContext.Current.CancellationToken);
        Assert.Empty(JsonSerializer.SerializeToElement(zeroResult.Rationale).GetProperty("conflicts").EnumerateArray());
    }

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Zero contributions
    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Forecast golden questions
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task RetainedEffectsDistinguishZerosOnReplay()
    {
        var grid = Grid();
        var ct = TestContext.Current.CancellationToken;
        foreach (var (amount, weight, reason) in new[]
        {
            (.0000004m, 1m, "before weighting"), (0m, 1m, "recorded effect"),
            (.000001m, .5m, "after weighting"), (0m, 0m, "zero weight")
        })
        {
            grid.DriverWeights["elasticity"] = weight;
            var models = new MonetaryModels(amount);
            var result = await new ForecastComputer(models).ComputeAsync(grid, 1, grid.Evidence.Snapshot, ct);
            var calls = models.Calls.Count;
            using var saved = JsonDocument.Parse(JsonSerializer.Serialize(result));
            var driver = saved.RootElement.GetProperty("Rationale").GetProperty("driverEvidence").GetProperty("elasticity");
            Assert.Equal(amount, driver.GetProperty("originalAmount").GetDecimal());
            Assert.Equal(0m, driver.GetProperty("contribution").GetDecimal());
            var reasons = driver.GetProperty("zeroReasons").EnumerateArray().Select(r => r.GetString()).ToArray();
            Assert.Contains(reasons, r => r!.Contains(reason));
            Assert.Equal(amount == 0, reasons.Any(r => r!.Contains("recorded effect")));
            Assert.Equal(weight == 0 ? 2 : 1, reasons.Length);
            Assert.Equal(calls, models.Calls.Count);
        }
        grid.DriverWeights["elasticity"] = .75m;
        var compute = new ForecastComputer(new MonetaryModels(.12345651m));
        foreach (var result in new[] { await compute.ComputeAsync(grid, 1, grid.Evidence.Snapshot, ct),
            await compute.ComputeAsync(grid, new LeadTime(1, "month"), grid.Evidence.Snapshot, ct) })
        {
            var driver = JsonSerializer.SerializeToElement(result.Rationale).GetProperty("driverEvidence").GetProperty("elasticity");
            Assert.Equal(.123457m, driver.GetProperty("signedEffect").GetDecimal());
            Assert.Equal(.092593m, driver.GetProperty("contribution").GetDecimal());
        }
    }

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Zero contributions
    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Forecast golden questions
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    [Fact]
    public async Task CancellationRetainsBothSourcesAndZeroWeight()
    {
        var grid = Grid();
        var tax = new DriverSignal("tax-1", "filing-1", "regulatory filing", grid.Evidence.Snapshot,
            grid.Evidence.Snapshot.AddDays(1), grid.Competitor, [grid.Brand], false, grid.Market,
            "tax change", "decrease", 4m, 6m, 1m, null, "Competitor", grid.Unit, "extract-v1", "USD/unit", "filing-1:tax-table");
        grid.DriverWeights["tax"] = 0m;
        grid = grid with { Evidence = grid.Evidence with { Signals = [JsonSerializer.SerializeToElement(tax),
            JsonSerializer.SerializeToElement(tax with { Reference = "tax-2", SourceCitation = "filing-2", Direction = "increase" })] } };
        var result = await new ForecastComputer(new MonetaryModels()).ComputeAsync(grid, 1, grid.Evidence.Snapshot,
            TestContext.Current.CancellationToken);
        var drivers = JsonSerializer.SerializeToElement(result.Rationale).GetProperty("driverEvidence");
        Assert.Equal(2, drivers.GetProperty("tax").GetProperty("effects").GetArrayLength());
        Assert.Equal(2, drivers.GetProperty("tax").GetProperty("zeroReasons").GetArrayLength());
        Assert.Contains(drivers.EnumerateObject(), d => d.Value.GetProperty("zeroReasons").ToString().Contains("No qualifying signal"));
    }
}
