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
if (args.Length > 0) throw new ArgumentException("Expected source-refresh <snapshot>.");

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
using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
var models = new ModelClient(http, new Uri(Setting("TOKEN_URL")), new Uri(Setting("INFERENCE_URL")),
    await vault.StartupAsync("inference"), LocalOrigin("LOCAL_IDENTITY_ORIGIN"), LocalOrigin("LOCAL_MODEL_ORIGIN"));
Uri? LocalOrigin(string key) => Environment.GetEnvironmentVariable(key) is string origin ? new Uri(origin) : null;
using var worker = new TemporalWorker(client, new TemporalWorkerOptions(PublicationWorkflow.Queue)
    .AddWorkflow<PublicationWorkflow>().AddWorkflow<GridPublicationWorkflow>().AddWorkflow<UnitRefreshWorkflow>().AddAllActivities(new PublicationActivities(new(source), models)));
await worker.ExecuteAsync(stopping.Token);
