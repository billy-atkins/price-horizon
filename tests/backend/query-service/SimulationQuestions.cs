using PriceHorizon.Query;
using Xunit;

public sealed class SimulationQuestions
{
    private static string Publication => Path.Combine(AppContext.BaseDirectory, "first-publication.json");

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Fact]
    public async Task MissingDeclaredInputWithholdsOnlyTheModelThatRequiresIt()
    {
        var selected = await SimulationExample.Run(Publication, requireDemandIndex: true);
        foreach (var outcome in selected.Simulation!.Outcomes)
        {
            Assert.Equal(new[] { "volume", "margin" }, outcome.Calls.Select(c => c.Model));
            Assert.Equal("Missing inputs: demandIndex", outcome.Metrics["share"].Reason);
            Assert.Null(outcome.Metrics["category_growth"].Value);
            Assert.Equal(1080m, outcome.Metrics["revenue"].Value);
        }
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Fact]
    public async Task LeapYearReferenceMustSpanTheProjectedDuration()
    {
        var selected = await SimulationExample.Run(Publication, dailyStart: new DateOnly(2028, 2, 28), windowDays: 2);
        var metrics = selected.Simulation!.Outcomes[0].Metrics;
        Assert.Null(metrics["category_growth"].Value);
        Assert.Contains("comparable", metrics["category_growth"].Reason);
        Assert.Equal(600m, metrics["category_units"].Value);
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Fact]
    public async Task ModelRequestsDistinguishDailyWindowsWithinTheSameMonth()
    {
        foreach (var day in new[] { 11, 12 })
        {
            var result = await SimulationExample.Run(Publication, dailyStart: new DateOnly(2026, 11, day));
            Assert.All(result.Simulation!.Outcomes.SelectMany(o => o.Calls), c =>
                Assert.Equal($"2026-11-{day}/2026-11-{day+1}", c.Inputs["period"].GetString()));
        }
    }

    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Fact]
    public async Task GrowthRequiresTraceableHistoricalEvidence()
    {
        var result = await SimulationExample.Run(Publication, traceableHistory: false);
        var metrics = result.Simulation!.Outcomes[0].Metrics;
        Assert.Null(metrics["category_growth"].Value);
        Assert.Contains("source or vintage", metrics["category_growth"].Reason);
        Assert.Equal(600m, metrics["category_units"].Value);
        Assert.Equal(1080m, metrics["revenue"].Value);
    }

    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    [Theory]
    [InlineData(20, 120, true, 600, 20)]
    [InlineData(0, 120, true, null, null)]
    [InlineData(20, 0, true, null, null)]
    [InlineData(20, 120, false, 600, null)]
    public async Task MissingInputsWithholdOnlyDependentFigures(int sharePoints, int units, bool history, int? category, int? growth)
    {
        var selected = await SimulationExample.Run(Publication, modelShare: sharePoints / 100m, units: units, comparableHistory: history);
        foreach (var outcome in selected.Simulation!.Outcomes)
        {
            var m = outcome.Metrics;
            Assert.All(outcome.Calls, call =>
            {
                Assert.Equal(outcome.CandidateId, call.Inputs["candidateId"].GetString());
                Assert.Equal("demo-unit", call.Inputs["businessUnit"].GetString());
                Assert.Equal(outcome.Brand, call.Inputs["brand"].GetString());
                Assert.Equal(outcome.Category, call.Inputs["category"].GetString());
                Assert.Equal(outcome.CompetitorPrice, call.Inputs["competitorPrice"].GetDecimal());
                Assert.Equal(outcome.Vintage, call.Inputs["forecastVersion"].GetProperty("vintage").GetString());
                Assert.Equal(outcome.Source, call.Inputs["inputSnapshot"].GetString());
            });
            Assert.Equal((decimal?)category, m["category_units"].Value);
            Assert.Equal((decimal?)growth, m["category_growth"].Value);
            Assert.Equal(growth is null, m["category_growth"].Reason is not null);
            Assert.Equal(9m * units, m["revenue"].Value);
            Assert.Equal(3m, m["margin"].Value);
            Assert.Equal("USD/unit", m["margin"].Unit);
        }
    }

    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended § A Simulated Outcome's ceiling
    [Fact]
    public async Task CalibrationUsesComparableUnitsAndThePinnedScoringDate()
    {
        var simulation = (await SimulationExample.Run(Publication)).Simulation!;
        var confidence = simulation.Confidence;
        var candidate = simulation.Outcomes[0];
        var date = confidence.ScoringDate!.Value;
        var calls = candidate.Calls.Select(c => c with { Declaration = c.Declaration with
            { Validated = date.AddDays(c.Model == "volume" ? -31 : -30) } }).ToArray();
        var sample = candidate with { Calls = calls };
        var score = Simulation.Score([sample], confidence.Rubric, date, 1);
        Assert.Equal(3, score.LimitingConfidence.Length);
        Assert.Equal(["volume/v1"], score.LimitingFreshness);
        Assert.Equal(.74m, score.Score);
        var volume = Array.FindIndex(calls, c => c.Model == "volume");
        calls[volume] = calls[volume] with { Declaration = calls[volume].Declaration with
            { Unit = "thousand units", ReferenceUnit = "thousand units", Lower = .11m, Upper = .13m, ReferenceWidth = .04m } };
        var equal = Simulation.Score([sample], confidence.Rubric, date, .74m);
        Assert.Equal(score.Score, equal.Score);
        Assert.Equal(score.LimitingConfidence, equal.LimitingConfidence);
        Assert.False(equal.Capped);
        Assert.True(Simulation.Score([sample], confidence.Rubric, date, .7m).Capped);
        calls[volume] = calls[volume] with { Declaration = calls[volume].Declaration with { ReferenceWidth = null } };
        var unavailable = Simulation.Score([sample], confidence.Rubric, date, 1);
        Assert.Null(unavailable.Score);
        Assert.Equal("missing reference width", unavailable.Issues["volume/v1"]);
        Assert.Equal(0m, Simulation.Score([candidate], confidence.Rubric, date, 0m).Score);
        calls[volume] = calls[volume] with { Declaration = calls[volume].Declaration with
            { ReferenceWidth = 1m, Lower = 2m, Validated = date.AddDays(1) } };
        var invalid = Simulation.Score([sample, sample], confidence.Rubric, date, null);
        Assert.Null(invalid.ModelConfidence);
        Assert.Null(invalid.ModelFreshness);
        Assert.Equal(["missing parent confidence", "model evidence unavailable"], invalid.UnavailableReasons!);
        Assert.Equal([new SimulationIssue("volume", "v1", "inverted interval"),
            new SimulationIssue("volume", "v1", "validation postdates scoring date")], invalid.InputIssues!);
        var absent = Simulation.Score([], confidence.Rubric, null, null);
        Assert.Equal(["no invoked model versions", "missing scoring date", "missing parent confidence"], absent.UnavailableReasons!);
    }

    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Position and Simulate golden questions
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation § A choice, never one option
    [Fact]
    public async Task GroupingRequiresEveryPairAndKeepsAtLeastTwoChoices()
    {
        var selected = await SimulationExample.Run(Publication);
        var candidates = selected.Candidates!;
        var simulation = selected.Simulation!;
        string[][] Groups() => Simulation.Group(candidates, simulation, null).Select(g => g.MemberIds).ToArray();
        Assert.Equal(new[] { "Hold", "Match", "Close the Gap" }, Groups()[0]);
        Assert.Equal(2, Groups().Length);
        for (var i = 0; i < candidates.Length; i++)
        {
            var metrics = simulation.Outcomes[i].Metrics;
            metrics["share"] = metrics["share"] with { Value = .20m + i * .01m };
        }
        Assert.Equal(new[] { "Hold", "Match" }, Groups()[0]);
        Assert.Equal(new[] { "Close the Gap", "Diverge" }, Groups()[1]);
        var first = simulation.Outcomes[0].Metrics;
        first["margin"] = first["margin"] with { Value = -3 };
        Assert.Single(Groups()[0]);
        first["margin"] = first["margin"] with { Value = null };
        Assert.Single(Groups()[0]);
    }
}
