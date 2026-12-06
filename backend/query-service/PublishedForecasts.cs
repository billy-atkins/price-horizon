using System.Text.Json;
using Npgsql;
using PriceHorizon.Predict;
using Temporalio.Activities;

namespace PriceHorizon.Query;

public sealed record CapturedPublication(Guid Id, string Competitor, string Brand, string Market, int[] Horizons,
    ScheduledCell[]? Cells = null, string[]? RetiredBrands = null, RetiredMembership[]? RetiredMemberships = null,
    Dictionary<string, CapturedModelPin>? ForecastModels = null)
{
    // @app-spec specs/application/technical/model-registry.md § Model registry
    public PublicationSupport CheckSupport(string model, LeadTime requested)
    {
        var pin = ForecastModels?.GetValueOrDefault(model);
        return new(Id, model, pin?.Version, requested,
            pin?.Declaration?.Evaluate(pin.Version, requested) ?? LeadTimeSupport.Unknown);
    }
}

public sealed record CapturedModelPin(string Version, ModelSupport? Declaration);
public sealed record PublicationSupport(Guid PublicationId, string Model, string? Version, LeadTime Requested, LeadTimeSupport Outcome);

public sealed record RetiredMembership(string Competitor, string Brand);

public sealed class PublishedForecasts(NpgsqlDataSource source)
{
    [Activity]
    public Task<CapturedPublication?> CaptureAsync(string unit) =>
        WithHeartbeat(ct => CaptureAsync(unit, ct));

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    public async Task<CapturedPublication?> CaptureAsync(string unit, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand(
            "SELECT publication_id, manifest, conflicting_models FROM current_forecast_publications WHERE unit_id=$1");
        cmd.Parameters.AddWithValue(unit);
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        if (!await rows.ReadAsync(ct)) return null;
        using var manifest = JsonDocument.Parse(rows.GetString(1));
        var grid = manifest.RootElement.GetProperty("grid");
        string Field(string name) => grid.GetProperty(name).GetString()
            ?? throw new InvalidDataException($"Missing publication grid field {name}.");
        var horizons = manifest.RootElement.GetProperty("horizons").Deserialize<int[]>()!;
        var cells = manifest.RootElement.TryGetProperty("grids", out var grids)
            ? (from g in grids.EnumerateArray()
               from h in horizons
               select new ScheduledCell(g.GetProperty("Competitor").GetString()!, g.GetProperty("Brand").GetString()!,
                   g.GetProperty("Market").GetString()!, h)).ToArray()
            : null;
        var retired = manifest.RootElement.TryGetProperty("retiredBrands", out var brands) ? brands.Deserialize<string[]>() : null;
        var memberships = manifest.RootElement.TryGetProperty("retiredMemberships", out var pairs)
            ? pairs.Deserialize<RetiredMembership[]>() : null;
        return new(rows.GetGuid(0), Field("Competitor"), Field("Brand"), Field("Market"), horizons, cells, retired, memberships,
            ReadPins(grid, rows.GetFieldValue<string[]>(2)));
    }

    // @app-spec specs/application/technical/model-registry.md § Model registry
    internal static Dictionary<string, CapturedModelPin> ReadPins(JsonElement grid, string[] conflicts)
    {
        var result = new Dictionary<string, CapturedModelPin>();
        if (!grid.TryGetProperty("Models", out var pins) || pins.ValueKind != JsonValueKind.Object) return result;
        grid.TryGetProperty("Support", out var declarations);
        foreach (var (name, property) in new[] { ("list-price", "ListPrice"), ("promotion-depth", "PromotionDepth"),
            ("elasticity", "Elasticity"), ("competitor-price-response", "CompetitorPriceResponse") })
        {
            if (!pins.TryGetProperty(property, out var value) || value.ValueKind != JsonValueKind.String ||
                value.GetString() is not { Length: > 0 } version) continue;
            ModelSupport? declaration = null;
            if (!conflicts.Contains(name) && declarations.ValueKind == JsonValueKind.Object &&
                declarations.TryGetProperty(name, out var raw))
            {
                try { declaration = raw.Deserialize<ModelSupport>(); }
                catch (JsonException) { /* Keep the pin and return unknown for this declaration. */ }
            }
            result[name] = new(version, declaration);
        }
        return result;
    }

    [Activity]
    public Task<PublishedCell> ReadAsync(string unit, Guid publication, int horizon) =>
        WithHeartbeat(ct => ReadAsync(unit, publication, horizon, ct));

    [Activity]
    public Task<PublishedCell> ReadCellAsync(string unit, Guid publication, ScheduledCell cell) =>
        WithHeartbeat(ct => ReadCellAsync(unit, publication, cell, ct));

    internal static async Task<T> WithHeartbeat<T>(Func<CancellationToken, Task<T>> operation)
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

    public Task<PublishedCell> ReadAsync(string unit, Guid publication, int horizon, CancellationToken ct) =>
        Read(unit, publication, horizon, null, ct);

    public Task<PublishedCell> ReadCellAsync(string unit, Guid publication, ScheduledCell cell, CancellationToken ct) =>
        Read(unit, publication, cell.Horizon, cell, ct);

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source
    private async Task<PublishedCell> Read(string unit, Guid publication, int horizon, ScheduledCell? cell, CancellationToken ct)
    {
        await using var cmd = source.CreateCommand("""
            SELECT forecast_id, result FROM published_forecasts
            WHERE unit_id=$1 AND publication_id=$2 AND horizon=$3
              AND (($4 IS NULL AND NOT (manifest ? 'grids')) OR (competitor=$4 AND brand=$5 AND market=$6))
            """);
        cmd.Parameters.AddWithValue(unit);
        cmd.Parameters.AddWithValue(publication);
        cmd.Parameters.AddWithValue(horizon);
        foreach (var value in new[] { cell?.Competitor, cell?.Brand, cell?.Market })
            cmd.Parameters.AddWithValue(NpgsqlTypes.NpgsqlDbType.Text, (object?)value ?? DBNull.Value);
        await using var rows = await cmd.ExecuteReaderAsync(ct);
        if (!await rows.ReadAsync(ct)) throw new InvalidDataException("The captured publication lacks its scheduled cell.");
        using var result = JsonDocument.Parse(rows.GetString(1));
        return new(publication, rows.GetGuid(0), result.RootElement.Clone());
    }
}
