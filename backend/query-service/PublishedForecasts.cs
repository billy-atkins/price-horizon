using System.Text.Json;
using Npgsql;
using Temporalio.Activities;

namespace PriceHorizon.Query;

public sealed record CapturedPublication(Guid Id, string Competitor, string Brand, string Market, int[] Horizons);

public sealed class PublishedForecasts(NpgsqlDataSource source)
{
    [Activity]
    public Task<CapturedPublication?> CaptureAsync(string unit) =>
        WithHeartbeat(ct => CaptureAsync(unit, ct));

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    public async Task<CapturedPublication?> CaptureAsync(string unit, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand(
            "SELECT publication_id, manifest FROM current_forecast_publications WHERE unit_id=$1");
        cmd.Parameters.AddWithValue(unit);
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        if (!await rows.ReadAsync(ct)) return null;
        using var manifest = JsonDocument.Parse(rows.GetString(1));
        var grid = manifest.RootElement.GetProperty("grid");
        string Field(string name) => grid.GetProperty(name).GetString()
            ?? throw new InvalidDataException($"Missing publication grid field {name}.");
        return new(rows.GetGuid(0), Field("Competitor"), Field("Brand"), Field("Market"),
            manifest.RootElement.GetProperty("horizons").EnumerateArray().Select(item => item.GetInt32()).ToArray());
    }

    [Activity]
    public Task<PublishedCell> ReadAsync(string unit, Guid publication, int horizon) =>
        WithHeartbeat(ct => ReadAsync(unit, publication, horizon, ct));

    private static async Task<T> WithHeartbeat<T>(Func<CancellationToken, Task<T>> operation)
    {
        var context = ActivityExecutionContext.Current;
        using var stop = CancellationTokenSource.CreateLinkedTokenSource(context.CancellationToken);
        async Task Heartbeat()
        {
            using var timer = new PeriodicTimer(TimeSpan.FromMilliseconds(250));
            do { context.Heartbeat(); }
            while (await timer.WaitForNextTickAsync(stop.Token));
        }
        var heartbeat = Heartbeat();
        try { return await operation(context.CancellationToken); }
        finally
        {
            stop.Cancel();
            try { await heartbeat; }
            catch (OperationCanceledException) when (stop.IsCancellationRequested) { }
        }
    }

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    public async Task<PublishedCell> ReadAsync(string unit, Guid publication, int horizon, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("""
            SELECT forecast_id, result FROM published_forecasts
            WHERE unit_id=$1 AND publication_id=$2 AND horizon=$3
            """);
        cmd.Parameters.AddWithValue(unit);
        cmd.Parameters.AddWithValue(publication);
        cmd.Parameters.AddWithValue(horizon);
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        if (!await rows.ReadAsync(ct)) throw new InvalidDataException("The captured publication lacks its scheduled cell.");
        using var result = JsonDocument.Parse(rows.GetString(1));
        return new(publication, rows.GetGuid(0), result.RootElement.Clone());
    }
}
