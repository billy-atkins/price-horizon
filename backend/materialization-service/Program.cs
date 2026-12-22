// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
// @app-spec specs/application/technical/secrets-management.md § Secrets management
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Temporalio.Client;
using Temporalio.Worker;
using System.Text.Json;

string Setting(string name) => Environment.GetEnvironmentVariable(name)
    ?? throw new InvalidOperationException($"Missing {name}.");

var client = await TemporalClient.ConnectAsync(new(Setting("TEMPORAL_ADDRESS")));
if (args is ["source-refresh", var inputFile])
{
    var inputs = JsonSerializer.Deserialize<PublicationInput>(await File.ReadAllTextAsync(inputFile))
        ?? throw new InvalidDataException("Missing refresh inputs.");
    await UnitRefreshClient.SourceRefreshedAsync(client, inputs, DateTime.UtcNow.Date.AddDays(1));
    return;
}

// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
async Task RunPurges(NpgsqlDataSource source, CancellationToken ct)
{
    while (!ct.IsCancellationRequested)
    {
        try
        {
            await using var command = source.CreateCommand("SELECT control_plane.purge_next()");
            if (await command.ExecuteScalarAsync(ct) is true) continue;
        }
        catch (NpgsqlException) when (!ct.IsCancellationRequested)
        {
            Console.Error.WriteLine("History maintenance unavailable. Retrying the durable scan.");
        }
        await Task.Delay(TimeSpan.FromMinutes(1), ct);
    }
}
if (args.Length > 0 && args is not ["prepare-sources" or "synthetic-actuals", _])
    throw new ArgumentException("Expected source-refresh <snapshot>, prepare-sources <batch> or synthetic-actuals <periods>.");

using var vault = new PriceHorizon.Predict.InstallationVault("materialization", Environment.GetEnvironmentVariable);
var databasePassword = await vault.StartupAsync("database");
var database = new NpgsqlConnectionStringBuilder
{
    Host = Setting("DB_HOST"),
    Port = int.Parse(Setting("DB_PORT")),
    Database = "pricehorizon",
    Username = "materialization",
    Password = databasePassword
}.ConnectionString;
using var stopping = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; stopping.Cancel(); };
PublicationStore.Migrate(database);
await using var source = NpgsqlDataSource.Create(database);
PriceHorizon.OperationalSignal.Database = source;
var accuracy = new AccuracyWorker(source);
if (args is ["synthetic-actuals", var periods])
{
    using var observations = JsonDocument.Parse(await File.ReadAllTextAsync(periods));
    await accuracy.Import(observations.RootElement, stopping.Token);
    return;
}
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/model-registry.md § Model registry
var origin = new Uri(Setting("LOCAL_EMBEDDING_ORIGIN"));
if (origin.Scheme is not ("http" or "https") || origin.Host is not ("question-interpreter" or "question-interpreter.dev.internal") ||
    origin.UserInfo.Length != 0 || origin.PathAndQuery != "/" || origin.Fragment.Length != 0)
    throw new InvalidOperationException("Expected local language service.");
using var local = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false })
    { BaseAddress = origin };
var dispatch = new ProviderDispatch(source, Environment.GetEnvironmentVariable, () =>
    new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseCookies = false, UseProxy = false })
        { Timeout = TimeSpan.FromSeconds(15) });
var preparation = new SourcePreparation(source, new SourceModels(local, Setting("INTERPRETER_MODEL"),
    Setting("SOURCE_EMBEDDING_MODEL"), dispatch));
if (args is ["prepare-sources", var path])
{
    using var json = JsonDocument.Parse(await File.ReadAllTextAsync(path));
    var batches = json.RootElement.ValueKind == JsonValueKind.Array
        ? json.RootElement.Deserialize<SourceBatch[]>()!
        : [json.RootElement.Deserialize<SourceBatch>() ?? throw new InvalidDataException("Missing source batch.")];
    if (batches.Any(b => b.CompetitorPrices.Any(p => p.Source != "synthetic") ||
        b.BrandPrice?.Source is not (null or "synthetic")))
        throw new InvalidDataException("Only standalone synthetic imports are accepted. Enable ScanTrack through unit administration.");
    var prepared = await preparation.PrepareUnit(batches, stopping.Token);
    if (prepared == null) Console.WriteLine("No eligible prices. Check the unit review queue.");
    else await UnitRefreshClient.SourceRefreshedAsync(client, prepared, DateTime.UtcNow.Date.AddDays(1));
    return;
}
using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
var models = new ModelClient(http, new Uri(Setting("TOKEN_URL")), new Uri(Setting("INFERENCE_URL")),
    await vault.StartupAsync("inference"), LocalOrigin("LOCAL_IDENTITY_ORIGIN"), LocalOrigin("LOCAL_MODEL_ORIGIN"));
Uri? LocalOrigin(string key) => Environment.GetEnvironmentVariable(key) is string origin ? new Uri(origin) : null;
using var worker = new TemporalWorker(client, new TemporalWorkerOptions(PublicationWorkflow.Queue)
    .AddWorkflow<PublicationWorkflow>().AddWorkflow<GridPublicationWorkflow>().AddWorkflow<UnitRefreshWorkflow>().AddAllActivities(new PublicationActivities(new(source), models, preparation)));
var feeds = RunFeeds(stopping.Token);
var comparisons = accuracy.Run(stopping.Token);
var purges = RunPurges(source, stopping.Token);
try { await worker.ExecuteAsync(stopping.Token); }
finally
{
    stopping.Cancel();
    try { await Task.WhenAll(feeds, comparisons, purges); }
    catch (OperationCanceledException) when (stopping.IsCancellationRequested) { }
}

// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/secrets-management.md § Secrets management
async Task RunFeeds(CancellationToken ct)
{
    using var timer = new PeriodicTimer(TimeSpan.FromSeconds(10));
    while (await timer.WaitForNextTickAsync(ct))
    {
        try
        {
            await using var pending = source.CreateCommand("""
                SELECT code, config->>'binding' FROM control_plane.unit_configuration c
                WHERE config->>'enabled'='true' AND NOT EXISTS (
                    SELECT FROM scantrack_receipt WHERE unit_code=c.code AND binding=c.config->>'binding')
                """);
            var active = new List<(string Unit,string Binding)>();
            await using (var rows = await pending.ExecuteReaderAsync(ct))
                while (await rows.ReadAsync(ct)) active.Add((rows.GetString(0),rows.GetString(1)));
            foreach (var (unit,binding) in active)
            {
                try
                {
                    var batches = await UnitConfiguration.Retrieve(source,vault,unit,ct);
                    var prepared = await preparation.PrepareUnit(batches,ct);
                    var current = await UnitConfiguration.Read(source,unit,ct);
                    if (prepared == null || current?["enabled"]?.GetValue<bool>() != true ||
                        current["binding"]?.GetValue<string>() != binding) continue;
                    await UnitRefreshClient.SourceRefreshedAsync(client,prepared,DateTime.UtcNow.Date.AddDays(1));
                    await using var mark = source.CreateCommand("""
                        INSERT INTO scantrack_receipt(unit_code,binding) VALUES($1,$2) ON CONFLICT DO NOTHING
                        """);
                    mark.Parameters.AddWithValue(unit);
                    mark.Parameters.AddWithValue(binding);
                    await mark.ExecuteNonQueryAsync(ct);
                }
                catch (Exception) when (!ct.IsCancellationRequested)
                {
                    Console.Error.WriteLine("ScanTrack delivery failed. Retrying the current connection.");
                }
            }
        }
        catch (NpgsqlException) when (!ct.IsCancellationRequested)
        {
            Console.Error.WriteLine("ScanTrack configuration unavailable. Retrying.");
        }
    }
}
