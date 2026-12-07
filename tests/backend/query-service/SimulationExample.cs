using System.Text.Json;
using PriceHorizon.Predict;
using PriceHorizon.Query;

public static class SimulationExample
{
    public static async Task<SelectionResult> Run(string publicationFile, bool calibrated = true, decimal modelShare = .2m,
        decimal units = 120, bool comparableHistory = true, DateOnly? dailyStart = null, bool traceableHistory = true,
        int windowDays = 1, bool preciseMargins = false, bool requireDemandIndex = false)
    {
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(publicationFile))!;
        var snapshot = grid.Simulation!;
        if (requireDemandIndex)
        {
            var share = snapshot.Registry["share-response"];
            snapshot.Registry["share-response"] = share with { InputNames = [..share.InputNames, "demandIndex"] };
        }
        if (!calibrated) snapshot.Registry["margin"] = snapshot.Registry["margin"] with { ReferenceWidth = null };
        if (!comparableHistory) snapshot = snapshot with { HistoricalVolumes = [] };
        if (!traceableHistory) snapshot = snapshot with { HistoricalVolumes = snapshot.HistoricalVolumes.Select(h => h with { Vintage = "" }).ToArray() };
        grid = grid with { Simulation = snapshot };
        var basis = new ForecastBasis(Guid.Parse("02000000-0000-0000-0000-000000000000"), grid.Market,
            grid.Evidence.Snapshot, new(2026,11,12), new(2026,11,1), new(2026,12,1), grid.Evidence.PriceBasis);
        if (dailyStart is { } day)
        {
            basis = basis with { WindowStart = day, WindowEnd = day.AddDays(windowDays), Target = day };
            grid = grid with { Simulation = snapshot with { HistoricalVolumes = snapshot.HistoricalVolumes.Select(h =>
                h with { Start = basis.WindowStart.AddYears(-1), End = basis.WindowEnd.AddYears(-1) }).ToArray() } };
        }
        var q = new ForecastRequest(grid.Unit, grid.Competitor,grid.Brand,grid.Market,new(1,"month"),
            grid.Evidence.Snapshot,"demo",null,"Strategic");
        var forecast = JsonSerializer.SerializeToElement(new { EffectivePrice=11m, Confidence=.7m });
        PositionCandidate Candidate(string name) => new(name,name,"Compare the candidate price", "USD",new(9),new(2),new(9m/11*100),.7m,false,forecast);
        PositionCandidate[] options = [Candidate("Hold"),Candidate("Match"),Candidate("Close the Gap"),Candidate("Diverge")];
        var selected = new SelectionResult("published-cell",Basis:basis,Forecast:forecast,Candidates:options);
        var simulation = await Simulation.Project(new Fixture(modelShare,units,preciseMargins),q,selected,grid,CancellationToken.None);
        var groups = Simulation.Group(options,simulation,null);
        return selected with {Simulation=simulation,Groups=groups};
    }

    private sealed class Fixture(decimal share, decimal volume, bool preciseMargins) : IModelInference
    {
        public Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct)
        {
            var payload = JsonSerializer.SerializeToElement(inputs);
            if (version != "v1" || payload.GetProperty("candidatePrice").GetDecimal() != 9 ||
                payload.GetProperty("market").GetString() != "demo-market-1") throw new InvalidDataException("Unmatched simulation example.");
            var response = model switch
            {
                "share-response" => JsonSerializer.SerializeToElement(new { volumeShare=share, unit="fraction" }),
                "volume" => JsonSerializer.SerializeToElement(new { volume, unit="units" }),
                "margin" => JsonSerializer.SerializeToElement(new { unitMargin = !preciseMargins ? 3m :
                    payload.GetProperty("candidateId").GetString() == "Match" ? 3.0000000000000002m : 3.0000000000000001m,
                    unit="USD/unit" }),
                _ => throw new InvalidDataException("Unknown model.")
            };
            return Task.FromResult(response);
        }
    }
}
