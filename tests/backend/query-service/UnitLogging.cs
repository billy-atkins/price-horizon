using Aspire.Hosting.Testing;
using Microsoft.Extensions.Logging;
using Npgsql;
using PriceHorizon.Query;
using Xunit;

public sealed class UnitLogging
{
    private sealed class Capture : ILogger
    {
        public List<LogLevel> Levels { get; } = [];
        public bool IsEnabled(LogLevel level) => true;
        public IDisposable? BeginScope<TState>(TState state) where TState : notnull => null;
        public void Log<TState>(LogLevel level, EventId id, TState state, Exception? error,
            Func<TState, Exception?, string> format) => Levels.Add(level);
    }

    // @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    [Fact]
    public async Task EachEmissionUsesCurrentPolicy()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={password}", $"--Parameters:bootstrap-db-password={password}",
            $"--Parameters:identity-admin-password={password}", $"--Parameters:control-admin-password={password}",
            $"--Parameters:control-client-secret={password}", $"--Parameters:query-person-password={password}",
            $"--Parameters:control-workload-secret={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=24780", "--LocalPorts:Model=24781"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        var pg = app.GetEndpoint("publication-db", "tcp");
        await using var owner = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = pg.Host,
            Port = pg.Port,
            Username = "postgres",
            Password = password,
            Database = "pricehorizon"
        }.ConnectionString);

        async Task Execute(string sql)
        {
            await using var command = owner.CreateCommand(sql);
            await command.ExecuteNonQueryAsync(ct);
        }
        async Task Check(params LogLevel[] expected)
        {
            foreach (var unit in new[] { "demo-unit", "other-unit" })
            {
                var logger = new Capture();
                await IntakeApi.LogTraffic(owner, unit, logger, ct);
                Assert.Equal<LogLevel>(unit == "demo-unit" ? expected : [LogLevel.Information], logger.Levels);
            }
        }
        await Check(LogLevel.Information);
        await Execute("""
            INSERT INTO control_plane.unit_change(revision,business_unit_id,operation,actor_issuer,actor_subject,
                category,changed_field,request,snapshot,created_by_issuer,created_by_subject)
            SELECT gen_random_uuid(),id,gen_random_uuid(),'test','user','configure','fixture','{}',
                jsonb_build_object('detail','trace','expires',now()+interval '30 minutes'),'test','user'
            FROM control_plane.business_unit WHERE code='demo-unit'
            """);
        await Check(LogLevel.Trace, LogLevel.Debug, LogLevel.Information);
        owner.Clear();
        await Check(LogLevel.Trace, LogLevel.Debug, LogLevel.Information);
        const string policy = """
            INSERT INTO control_plane.log_policy(business_unit_id,threshold,until_utc,created_by_issuer,created_by_subject)
            SELECT id,'warn',now()+interval '40 minutes','test','operator'
            FROM control_plane.business_unit WHERE code='demo-unit'
            """;
        await Execute(policy);
        await Check();
        await Execute("UPDATE control_plane.log_policy SET until_utc=now()");
        await Check(LogLevel.Trace, LogLevel.Debug, LogLevel.Information);
        await Execute(policy);
        await Execute("UPDATE control_plane.unit_change SET snapshot=snapshot || jsonb_build_object('expires',now())");
        await Check();
        await Execute("UPDATE control_plane.log_policy SET until_utc=now()");
        await Check(LogLevel.Information);
    }
}
