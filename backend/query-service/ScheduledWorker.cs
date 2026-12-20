using Npgsql;
using Temporalio.Client;
using Temporalio.Worker;

namespace PriceHorizon.Query;

internal sealed class ScheduledWorker([FromKeyedServices("scheduled")] NpgsqlDataSource source, NpgsqlDataSource intake,
    PriceHorizon.Predict.IModelInference models, IConfiguration configuration, IHttpClientFactory clients) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken ct)
    {
        // The producer can start after this container. Poll for its committed read contract before taking work.
        while (true)
        {
            try
            {
                await using var ready = source.CreateCommand(
                    "SELECT 1 FROM current_forecast_publications, published_forecasts LIMIT 0");
                await ready.ExecuteNonQueryAsync(ct);
                break;
            }
            catch (PostgresException ex) when (ex.SqlState == PostgresErrorCodes.UndefinedTable)
            {
                await Task.Delay(TimeSpan.FromSeconds(1), ct);
            }
            catch (NpgsqlException ex) when (ex.IsTransient)
            {
                await Task.Delay(TimeSpan.FromSeconds(1), ct);
            }
        }
        var client = await TemporalClient.ConnectAsync(new(configuration["TEMPORAL_ADDRESS"]!));
        using var worker = new TemporalWorker(client, new TemporalWorkerOptions(ScheduledForecastWorkflow.Queue)
            .AddWorkflow<ScheduledForecastWorkflow>().AddWorkflow<ForecastSelectionWorkflow>()
            .AddAllActivities(new PublishedForecasts(source))
            .AddAllActivities(new SelectionActivities(source, intake, models, configuration, clients)));
        await worker.ExecuteAsync(ct);
    }
}
