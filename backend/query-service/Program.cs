using Npgsql;
using PriceHorizon.Query;
using Temporalio.Client;
using Temporalio.Worker;

string Setting(string name) => Environment.GetEnvironmentVariable(name)
    ?? throw new InvalidOperationException($"Missing {name}.");

using var stopping = new CancellationTokenSource();
Console.CancelKeyPress += (_, e) => { e.Cancel = true; stopping.Cancel(); };
using var shutdown = System.Runtime.InteropServices.PosixSignalRegistration.Create(
    System.Runtime.InteropServices.PosixSignal.SIGTERM, context => { context.Cancel = true; stopping.Cancel(); });
var connection = new NpgsqlConnectionStringBuilder
{
    Host = Setting("DB_HOST"),
    Port = int.Parse(Setting("DB_PORT")),
    Database = "pricehorizon",
    Username = "scheduled_query",
    Password = Setting("DB_PASSWORD")
};
await using var source = NpgsqlDataSource.Create(connection.ConnectionString);
// The producer can start after this container. Poll for its committed read contract before taking work.
while (true)
{
    try
    {
        await using var ready = source.CreateCommand(
            "SELECT 1 FROM current_forecast_publications, published_forecasts LIMIT 0");
        await ready.ExecuteNonQueryAsync(stopping.Token);
        break;
    }
    catch (PostgresException ex) when (ex.SqlState == PostgresErrorCodes.UndefinedTable)
    {
        await Task.Delay(TimeSpan.FromSeconds(1), stopping.Token);
    }
    catch (NpgsqlException ex) when (ex.IsTransient)
    {
        await Task.Delay(TimeSpan.FromSeconds(1), stopping.Token);
    }
}
var client = await TemporalClient.ConnectAsync(new(Setting("TEMPORAL_ADDRESS")));
using var worker = new TemporalWorker(client, new TemporalWorkerOptions(ScheduledForecastWorkflow.Queue)
    .AddWorkflow<ScheduledForecastWorkflow>().AddAllActivities(new PublishedForecasts(source)));
await worker.ExecuteAsync(stopping.Token);
