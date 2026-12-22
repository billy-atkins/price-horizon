using Npgsql;
using System.Text.Json;
namespace PriceHorizon.ControlPlane;

// @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
internal sealed class LocalCollector(NpgsqlDataSource source) : BackgroundService
{
    public static async Task<IResult> Receive(HttpContext context, NpgsqlDataSource source, CancellationToken ct)
    {
        var key = Environment.GetEnvironmentVariable("LOCAL_SINK");
        if (string.IsNullOrEmpty(key) || context.Request.Headers["X-Installation"] != key) return Results.StatusCode(403);
        using var doc = await JsonDocument.ParseAsync(context.Request.Body, cancellationToken: ct);
        var kind = context.Request.Path.Value!.Split('/').Last();
        static IEnumerable<JsonElement> Records(JsonElement parent, string path)
        {
            var parts = path.Split('.', 2);
            foreach (var item in parent.GetProperty(parts[0]).EnumerateArray())
                if (parts.Length == 1) yield return item;
                else foreach (var child in Records(item, parts[1])) yield return child;
        }
        var path = kind switch
        {
            "logs" => "resourceLogs.scopeLogs.logRecords",
            "traces" => "resourceSpans.scopeSpans.spans",
            "metrics" => "resourceMetrics.scopeMetrics.metrics",
            _ => throw new BadHttpRequestException("Invalid signal")
        };
        foreach (var item in Records(doc.RootElement, path))
        {
            var points = kind == "metrics" ? Records(item.GetProperty("gauge"), "dataPoints") : new[] { item };
            foreach (var point in points)
            {
                var body = kind == "logs" ? point.GetProperty("body") : point.GetProperty("attributes").EnumerateArray()
                    .First(a => a.GetProperty("key").GetString() == "signal").GetProperty("value");
                if (!body.TryGetProperty("stringValue", out var value) || value.ValueKind != JsonValueKind.String ||
                    OperationalSignal.Verify(value.GetString()) is not string record) continue;
                await using var insert = source.CreateCommand("""
                INSERT INTO control_plane.signal(attributes)
                SELECT payload || jsonb_build_object('Kind',$2::text)
                FROM (SELECT $1::jsonb AS payload) signal
                """);
                insert.Parameters.AddWithValue(record);
                insert.Parameters.AddWithValue(kind);
                await insert.ExecuteNonQueryAsync(ct);
            }
        }
        return Results.Json(new { });
    }

    protected override async Task ExecuteAsync(CancellationToken ct)
    {
        using var timer = new PeriodicTimer(TimeSpan.FromHours(1));
        do
        {
            try
            {
                if (Directory.Exists("/signals"))
                    foreach (var file in Directory.EnumerateFiles("/signals", "*.json"))
                        if (File.GetLastWriteTimeUtc(file) < DateTime.UtcNow.AddHours(-2)) File.Delete(file);
                await using var delete = source.CreateCommand("DELETE FROM control_plane.signal WHERE recorded_at<clock_timestamp()-interval '21 days'");
                await delete.ExecuteNonQueryAsync(ct);
                await using var expire = source.CreateCommand("DELETE FROM control_plane.diagnostic_actor WHERE last_used<clock_timestamp()-interval '21 days'");
                await expire.ExecuteNonQueryAsync(ct);
            }
            catch (Exception ex) when (ex is NpgsqlException or IOException or UnauthorizedAccessException) { Console.Error.WriteLine("Local diagnostic expiry unavailable."); }
        } while (await timer.WaitForNextTickAsync(ct));
    }
}
