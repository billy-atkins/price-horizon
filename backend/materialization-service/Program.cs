using Npgsql;
using PriceHorizon.Materialization;
using Temporalio.Client;
using Temporalio.Worker;

string Setting(string name) => Environment.GetEnvironmentVariable(name)
    ?? throw new InvalidOperationException($"Missing {name}.");

var database = new NpgsqlConnectionStringBuilder
{
    Host = Setting("DB_HOST"),
    Port = int.Parse(Setting("DB_PORT")),
    Database = "pricehorizon",
    Username = "materialization",
    Password = Setting("DB_PASSWORD")
}.ConnectionString;
using var stopping = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; stopping.Cancel(); };
PublicationStore.Migrate(database);
await using var source = NpgsqlDataSource.Create(database);
using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
var models = new ModelClient(http, new Uri(Setting("TOKEN_URL")), new Uri(Setting("INFERENCE_URL")),
    Setting("MATERIALIZATION_SECRET"), LocalOrigin("LOCAL_IDENTITY_ORIGIN"), LocalOrigin("LOCAL_MODEL_ORIGIN"));
Uri? LocalOrigin(string key) => Environment.GetEnvironmentVariable(key) is string origin ? new Uri(origin) : null;
var client = await TemporalClient.ConnectAsync(new(Setting("TEMPORAL_ADDRESS")));
using var worker = new TemporalWorker(client, new TemporalWorkerOptions(PublicationWorkflow.Queue)
    .AddWorkflow<PublicationWorkflow>().AddAllActivities(new PublicationActivities(new(source), models)));
await worker.ExecuteAsync(stopping.Token);
