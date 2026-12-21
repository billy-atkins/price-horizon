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
if (args.Length > 0 && args is not ["prepare-sources", _])
    throw new ArgumentException("Expected source-refresh <snapshot> or prepare-sources <batch>.");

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
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/model-registry.md § Model registry
if (args is ["prepare-sources", var path])
{
    using var json = JsonDocument.Parse(await File.ReadAllTextAsync(path));
    var batches = json.RootElement.ValueKind == JsonValueKind.Array
        ? json.RootElement.Deserialize<SourceBatch[]>()!
        : [json.RootElement.Deserialize<SourceBatch>() ?? throw new InvalidDataException("Missing source batch.")];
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
    .AddWorkflow<PublicationWorkflow>().AddWorkflow<GridPublicationWorkflow>().AddWorkflow<UnitRefreshWorkflow>().AddAllActivities(new PublicationActivities(new(source), models)));
await worker.ExecuteAsync(stopping.Token);
