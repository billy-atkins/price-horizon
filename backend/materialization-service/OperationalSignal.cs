using System.Diagnostics;
using Npgsql;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

namespace PriceHorizon;

// @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
public sealed record OperationalSignal(string Service, string Step, string Run, string? Unit, string? Initiator,
    string Version, long Revision, string Outcome, double Milliseconds, string Trace, string Span, DateTime At, int Attempt)
{
    public string? Actor { get; init; }
    public string[]? Scope { get; init; }
    public string? Detail { get; init; }
    public Dictionary<string, string>? Registry { get; init; }
    private static readonly ActivitySource Activities = new("PriceHorizon.Operations");
    private static readonly object WriteLock = new();
    private static readonly AsyncLocal<Release?> Current = new();
    public sealed record Release(string Version, long Revision, string? Interpreter)
    {
        public string? Actor { get; init; }
        public string? TraceRoot { get; init; }
        public string[]? Scope { get; init; }
        public Dictionary<string, string>? Registry { get; init; }
    }

    public static async Task<string?> ActorReference(string? issuer, string? subject)
    {
        if (Database == null || string.IsNullOrEmpty(issuer) || string.IsNullOrEmpty(subject)) return null;
        try
        {
            await using var cmd = Database.CreateCommand("SELECT control_plane.reference_actor($1,$2)");
            cmd.Parameters.AddWithValue(issuer);
            cmd.Parameters.AddWithValue(subject);
            return (await cmd.ExecuteScalarAsync())?.ToString();
        }
        catch (NpgsqlException) { return null; }
    }
    public static NpgsqlDataSource? Database { private get; set; }
    public static Release? Active => Current.Value;
    public static string? Interpreter => Current.Value?.Interpreter;

    public static async Task<Release?> Capture(CancellationToken ct)
    {
        if (Database == null) return null;
        await using var read = Database.CreateCommand("SELECT application_version,revision,models->>'interpreter',models FROM query_intake.active_release");
        await using var row = await read.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) throw new InvalidOperationException("No active release");
        return new(row.GetString(0), row.GetInt64(1), row.IsDBNull(2) ? null : row.GetString(2)) { Registry = JsonSerializer.Deserialize<Dictionary<string, string>>(row.GetString(3)) };
    }
    public static void Bind(Release? release) => Current.Value = release;

    public static async Task<T> Measure<T>(string service, string step, string run, string? unit, Func<Task<T>> work,
        string? principal = null, int attempt = 1, Release? execution = null)
    {
        var prior = Current.Value;
        Current.Value = execution ?? Current.Value ?? await Capture(CancellationToken.None);
        var start = Stopwatch.GetTimestamp();
        var success = false;
        try
        {
            var value = await work();
            success = value != null;
            return value;
        }
        finally
        {
            await Emit(service, step, run, unit, principal, success, Stopwatch.GetElapsedTime(start).TotalMilliseconds, attempt);
            Current.Value = prior;
        }
    }

    public static async Task Emit(string service, string step, string run, string? unit, string? principal, bool success, double elapsed, int attempt = 1)
    {
        var root = Current.Value?.TraceRoot ?? run;
        var trace = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(root)))[..32];
        var level = "info";
        if (Database != null)
        {
            try
            {
                await using var policy = Database.CreateCommand("""
                    SELECT coalesce((SELECT threshold FROM control_plane.unit_logging WHERE code=$1),
                        (SELECT threshold FROM control_plane.installation_logging))
                    """);
                policy.Parameters.AddWithValue(unit ?? "");
                level = (string?)await policy.ExecuteScalarAsync() ?? "error";
            }
            catch (NpgsqlException) { level = "error"; }
        }
        var writeLog = !success || level is "info" or "debug" or "trace";
        using var activity = Activities.StartActivity(step);
        activity?.SetTag("run", run);
        activity?.SetTag("attempt", attempt);
        activity?.SetTag("elapsed_ms", elapsed);
        activity?.SetStatus(success ? ActivityStatusCode.Ok : ActivityStatusCode.Error);
        var key = Environment.GetEnvironmentVariable("LOCAL_SIGNAL_KEY");
        if (string.IsNullOrEmpty(key)) return;
        var identity = principal;
        var entry = new OperationalSignal(service, step, run, unit, identity, Current.Value?.Version ?? "unknown", Current.Value?.Revision ?? -1,
            success ? "success" : "failure", elapsed, trace, ActivitySpanId.CreateRandom().ToHexString(), DateTime.UtcNow, attempt)
        {
            Actor = Current.Value?.Actor,
            Scope = unit == null ? Current.Value?.Scope : [unit],
            Registry = Current.Value?.Registry,
            Detail = level switch { "debug" => service + "/" + step, "trace" => service + "/" + step + "/" + attempt + "/" + root, _ => null }
        };
        Forward(entry, key, writeLog);
    }

    private static void Forward(OperationalSignal entry, string key, bool writeLog)
    {
        try
        {
            var json = JsonSerializer.Serialize(entry);
            var mac = HMACSHA256.HashData(Encoding.UTF8.GetBytes(key), Encoding.UTF8.GetBytes(json));
            var value = new { stringValue = Convert.ToHexString(mac) + json };
            var attributes = new[] { new { key = "signal", value } };
            var resource = new
            {
                attributes = new[]{
                new {key="host.name",value=new {stringValue=Environment.MachineName}},
                new {key="service.name",value=new {stringValue=entry.Service}},
                new {key="service.version",value=new {stringValue=entry.Version}} }
            };
            var spanAttributes = attributes.Concat((entry.Registry ?? new()).Select(pin => new { key = "model." + pin.Key, value = new { stringValue = pin.Value } })).ToArray();
            var end = (entry.At.Ticks - DateTime.UnixEpoch.Ticks) * 100;
            var start = end - (long)(entry.Milliseconds * 1000000);
            var log = new { body = value, severityText = entry.Outcome == "success" ? "INFO" : "ERROR", traceId = entry.Trace, spanId = entry.Span, timeUnixNano = end.ToString() };
            var span = new { traceId = entry.Trace, spanId = entry.Span, name = entry.Step, attributes = spanAttributes, startTimeUnixNano = start.ToString(), endTimeUnixNano = end.ToString(), status = new { code = entry.Outcome == "success" ? 1 : 2 } };
            var point = new { attributes, timeUnixNano = end.ToString(), asDouble = entry.Milliseconds };
            var metric = new { name = "pricehorizon.operation.duration", unit = "ms", gauge = new { dataPoints = new[] { point } } };
            void Write(string kind, object payload)
            {
                var path = $"/signals/{entry.Service}-{entry.At:yyyyMMddHH}.{kind}.json";
                File.AppendAllText(path, JsonSerializer.Serialize(payload) + "\n");
            }
            lock (WriteLock)
            {
                Write("traces", new { resourceSpans = new[] { new { resource, scopeSpans = new[] { new { spans = new[] { span } } } } } });
                Write("metrics", new { resourceMetrics = new[] { new { resource, scopeMetrics = new[] { new { metrics = new[] { metric } } } } } });
                if (writeLog) Write("logs", new { resourceLogs = new[] { new { resource, scopeLogs = new[] { new { logRecords = new[] { log } } } } } });
            }
        }
        catch (Exception error) when (error is IOException or UnauthorizedAccessException)
        { Console.Error.WriteLine("Local diagnostic output unavailable."); }
    }

    public static string? Verify(string? body)
    {
        var key = Environment.GetEnvironmentVariable("LOCAL_SIGNAL_KEY");
        if (string.IsNullOrEmpty(key) || body is null || body.Length is < 65 or > 8192) return null;
        var json = body[64..];
        var mac = HMACSHA256.HashData(Encoding.UTF8.GetBytes(key), Encoding.UTF8.GetBytes(json));
        if (!CryptographicOperations.FixedTimeEquals(Encoding.UTF8.GetBytes(Convert.ToHexString(mac)), Encoding.UTF8.GetBytes(body[..64]))) return null;
        var entry = JsonSerializer.Deserialize<OperationalSignal>(json);
        if (entry == null || entry.At < DateTime.UtcNow.AddMinutes(-10) || entry.At > DateTime.UtcNow.AddMinutes(1)) return null;
        return JsonSerializer.Serialize(entry);
    }
}
