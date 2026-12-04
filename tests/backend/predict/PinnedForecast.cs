using System.Text.Json;
using PriceHorizon.Predict;
using Xunit;

public sealed class PinnedForecast
{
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

    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package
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
        grid = grid with { Evidence = grid.Evidence with { Origin = new(2027, 1, 31) } };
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
}
