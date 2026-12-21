using System.Text.Json;
using Npgsql;
using PriceHorizon.Predict;
using System.Text.Json.Nodes;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
public static class UnitConfiguration
{
    public static async Task<JsonObject?> Read(NpgsqlDataSource source, string unit, CancellationToken ct)
    {
        await using var exists = source.CreateCommand("SELECT to_regclass('control_plane.unit_configuration') IS NOT NULL");
        if (await exists.ExecuteScalarAsync(ct) is not true) return null;
        await using var command = source.CreateCommand("SELECT config FROM control_plane.unit_configuration WHERE code=$1");
        command.Parameters.AddWithValue(unit);
        return await command.ExecuteScalarAsync(ct) is string json ? JsonNode.Parse(json)!.AsObject() : null;
    }

    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    public static async Task<SourceBatch[]> Retrieve(NpgsqlDataSource source, InstallationVault vault,
        string unit, CancellationToken ct)
    {
        var config = await Read(source, unit, ct);
        if (config?["enabled"]?.GetValue<bool>() != true)
            throw new InvalidOperationException("ScanTrack is disabled.");
        var binding = config["binding"]!.GetValue<string>();
        var credential = await vault.ConnectorAsync(unit, binding, ct);
        await using var scope = source.CreateCommand("""
            SELECT coalesce(manifest->'grids', jsonb_build_array(manifest->'grid'))
            FROM current_forecast_publications WHERE unit_id=$1
            """);
        scope.Parameters.AddWithValue(unit);
        var members = await scope.ExecuteScalarAsync(ct) is string json
            ? JsonSerializer.Deserialize<ForecastGrid[]>(json) : null;
        var observations = await SyntheticScanTrack.Fetch(vault, unit, credential, ct, members);
        var current = await Read(source, unit, ct);
        if (current?["enabled"]?.GetValue<bool>() != true || current["binding"]?.GetValue<string>() != binding)
            throw new InvalidOperationException("ScanTrack connection changed. Retry retrieval.");
        return observations;
    }
}

// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
// @app-spec specs/application/technical/secrets-management.md § Secrets management
public static class SyntheticScanTrack
{
    // The local provider owns its account list independently of the connector binding.
    public static async Task<bool> Accepts(InstallationVault vault, string unit, string presented, CancellationToken ct)
    {
        var accounts = JsonSerializer.Deserialize<Dictionary<string,string[]>>(await vault.ReadAsync("scantrack",ct));
        return accounts != null && accounts.TryGetValue(unit, out var keys) && keys != null &&
            !string.IsNullOrWhiteSpace(presented) && keys.Contains(presented,StringComparer.Ordinal);
    }

    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    public static async Task<SourceBatch[]> Fetch(InstallationVault vault, string unit, string credential, CancellationToken ct,
        ForecastGrid[]? members = null)
    {
        if (!await Accepts(vault, unit, credential, ct))
            throw new InvalidDataException("ScanTrack denied retrieval.");
        using var stream = typeof(SyntheticScanTrack).Assembly.GetManifestResourceStream("ScanTrack.json")!;
        var feed = (await JsonSerializer.DeserializeAsync<SourceBatch>(stream, cancellationToken:ct))!;
        // The provider generates the same synthetic series for every requested cell.
        // Scope source record identities by product and market so adding a market never rewrites another.
        members ??= [feed.Settings with { Unit = unit }];
        if (members.Length == 0 || members.Any(g => g.Unit != unit))
            throw new InvalidDataException("ScanTrack needs active members in its own unit.");
        return members.Select(member =>
        {
            var product = JsonSerializer.Serialize(new[] { member.Competitor, member.Brand });
            SourcePrice Observation(SourcePrice p) => p with
            {
                Source = "ScanTrack", Geography = member.Market,
                Record = JsonSerializer.Serialize(new[] { product, p.Record })
            };
            return feed with
            {
                Settings = member,
                CompetitorProduct = feed.CompetitorProduct with { Id = product },
                CompetitorPrices = feed.CompetitorPrices.Select(p => Observation(p) with { ProductId = product }).ToArray(),
                Geographies = feed.Geographies.Select(g => g with { Source = "ScanTrack", Code = member.Market,
                    Market = member.Market }).ToArray(),
                BrandPrice = feed.BrandPrice == null ? null : Observation(feed.BrandPrice)
            };
        }).ToArray();
    }
}
