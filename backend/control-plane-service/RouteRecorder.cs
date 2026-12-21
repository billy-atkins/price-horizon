using Npgsql;

namespace PriceHorizon.ControlPlane;

// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
internal sealed class RouteRecorder(NpgsqlDataSource database, ILogger<RouteRecorder> logger) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        using var timer = new PeriodicTimer(TimeSpan.FromSeconds(1));
        do
        {
            try
            {
                await using var record = database.CreateCommand("SELECT control_plane.reconcile_routes()");
                await record.ExecuteNonQueryAsync(stoppingToken);
            }
            catch (Exception error) when (error is NpgsqlException or TimeoutException)
            {
                // The dispatch view stays closed until the whole sequence is acknowledged.
                logger.LogWarning("Routing reconciliation unavailable ({Type})", error.GetType().Name);
            }
        }
        while (await timer.WaitForNextTickAsync(stoppingToken));
    }
}
