using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Http;
using Npgsql;
using PriceHorizon.Predict;
using Xunit;

public sealed class InstallationContract
{
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    [Fact]
    public async Task ReadableVaultWithoutAnAuditDeviceCannotStart()
    {
        await using var server = WebApplication.CreateSlimBuilder().Build();
        server.Urls.Add("http://127.0.0.1:0");
        server.MapPost("/v1/auth/approle/login", () => Results.Json(new { auth = new { client_token = "test", policies = new[] { "control" } } }));
        server.MapGet("/v1/secret/data/control/database", () => Results.Json(new
        {
            data = new { data = new { value = "fixture" }, metadata = new { version = 1 } }
        }));
        var audited = false;
        var denyPolicy = false;
        server.MapGet("/v1/sys/audit", () => Results.Json(new { data = audited ? new { file = true } : (object)new { } }));
        server.MapGet("/v1/sys/policies/acl/control", () => denyPolicy ? Results.StatusCode(403) : Results.Json(new
        {
            data = new
            {
                policy = """
                    path "sys/audit" { capabilities = ["read", "sudo"] }
                    path "sys/policies/acl/control" { capabilities = ["read"] }
                    path "secret/data/control/*" { capabilities = ["read"] }
                    path "secret/data/query/vector-future-unit" { capabilities = ["read"] }
                    """
            }
        }));
        await server.StartAsync(TestContext.Current.CancellationToken);
        using var vault = new InstallationVault("control", key => key switch
        {
            "VAULT_PROVIDER" => "OpenBao", "VAULT_LOCAL_ASPIRE" => "Development", "VAULT_SECRET_ID" => "test", _ => server.Urls.Single()
        });
        Assert.Equal("fixture", await vault.ReadAsync("database", TestContext.Current.CancellationToken));
        var missing = await Assert.ThrowsAsync<InvalidOperationException>(() => vault.StartupAsync("database"));
        Assert.Contains("audit", missing.Message);
        audited = true;
        var broad = await Assert.ThrowsAsync<InvalidOperationException>(() => vault.StartupAsync("database"));
        Assert.Contains("scoped", broad.Message);
        denyPolicy = true;
        var denied = await Assert.ThrowsAsync<InvalidOperationException>(() => vault.StartupAsync("database"));
        Assert.Equal("Cannot verify scoped vault access.", denied.Message);
        Assert.Throws<InvalidOperationException>(() => new InstallationVault("query", key => key switch
        {
            "VAULT_PROVIDER" => "OpenBao", "VAULT_LOCAL_ASPIRE" => "Development", _ => "http://external.invalid"
        }));
        Assert.Throws<InvalidOperationException>(() => new InstallationVault("query", key =>
            key == "VAULT_PROVIDER" ? "OpenBao" : "http://127.0.0.1:8200"));
    }

    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Support access integration tests
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/project-structure.md § Project Structure
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    [Fact]
    public async Task CustomerWithdrawalSurvivesOutageAndRestoration()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var emergency = Guid.NewGuid().ToString("N");
        var worker = Guid.NewGuid().ToString("N");
        var query = Guid.NewGuid().ToString("N");
        var role = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={password}", $"--Parameters:bootstrap-db-password={password}",
             $"--Parameters:control-admin-password={password}", $"--Parameters:control-client-secret={password}",
             $"--Parameters:support-password={password}", $"--Parameters:emergency-password={emergency}",
             $"--Parameters:worker-vault-id={worker}", $"--Parameters:query-vault-id={query}",
             "--Intake:Model=local-test:1",
             $"--Parameters:control-vault-id={role}", "--LocalPorts:Identity=21780", "--LocalPorts:Model=21781"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("identity", ct);
        using var api = app.CreateHttpClient("control-plane-service", "http");
        using var identity = app.CreateHttpClient("identity", "http");
        var db = app.GetEndpoint("publication-db", "tcp");
        await using var owner = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = "postgres", Password = password
        }.ConnectionString);
        async Task Change(string sql)
        {
            await using var cmd = owner.CreateCommand(sql);
            await cmd.ExecuteNonQueryAsync(ct);
        }
        async Task<string> Token(string name)
        {
            using var fields = new FormUrlEncodedContent(new Dictionary<string,string>
            {
                ["client_id"]="local-control-person", ["client_secret"]=password,
                ["grant_type"]="password", ["username"]=name, ["password"]=password
            });
            using var response = await identity.PostAsync("/realms/pricehorizon/protocol/openid-connect/token", fields, ct);
            response.EnsureSuccessStatusCode();
            return (await response.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("access_token").GetString()!;
        }
        async Task<string> Login(string? bearer, string? credential, long? expected)
        {
            using var request = new HttpRequestMessage(HttpMethod.Post, "/support/sessions")
                { Content = credential is null ? null : JsonContent.Create(new { @operator = "local-support", credential }) };
            if (bearer != null) request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", bearer);
            using var response = await api.SendAsync(request, ct);
            var body = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            if (expected == null)
            {
                Assert.Equal(HttpStatusCode.Forbidden, response.StatusCode);
                Assert.False(body.TryGetProperty("accessToken", out _));
                return "";
            }
            response.EnsureSuccessStatusCode();
            Assert.Equal(expected, body.GetProperty("generation").GetInt64());
            return body.GetProperty("accessToken").GetString()!;
        }
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        async Task Read(string? token, bool granted, bool challenge = false, bool verifySignals = false)
        {
            using var request = new HttpRequestMessage(HttpMethod.Get, "/installation/versions");
            if (token != null) request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
            using var response = await api.SendAsync(request, ct);
            var body = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            Assert.Equal(granted ? HttpStatusCode.OK : challenge ? HttpStatusCode.Unauthorized : HttpStatusCode.Forbidden, response.StatusCode);
            if (challenge) Assert.Equal(token == null ? "Bearer" : "Bearer error=\"invalid_token\"",
                response.Headers.WwwAuthenticate.ToString());
            Assert.Equal(granted, body.TryGetProperty("models", out var models));
            if (granted)
            {
                if (verifySignals)
                {
                    await using var signals = owner.CreateCommand("""
                        SELECT array_agg(DISTINCT attributes->>'Kind' ORDER BY attributes->>'Kind')
                        FROM control_plane.signal s
                        JOIN control_plane.diagnostic_actor a ON a.reference::text=s.attributes->>'Actor'
                        JOIN control_plane.support_session p USING (issuer,subject)
                        WHERE s.attributes->>'Run'=$1 AND p.digest=$2
                        """);
                    signals.Parameters.AddWithValue(response.Headers.GetValues("X-Request-ID").Single());
                    signals.Parameters.AddWithValue(System.Security.Cryptography.SHA256.HashData(System.Text.Encoding.UTF8.GetBytes(token!)));
                    string[] kinds = [];
                    for (var attempt = 0; attempt < 60; attempt++)
                    {
                        kinds = await signals.ExecuteScalarAsync(ct) as string[] ?? [];
                        if (kinds.Length >= 2) break;
                        await Task.Delay(250, ct);
                    }
                    Assert.Equal(new[] { "metrics", "traces" }, kinds);
                }
                Assert.Equal("local-query-1", body.GetProperty("applicationVersion").GetString());
                Assert.Equal(8, models.EnumerateObject().Count());
                foreach (var model in new[] { "list-price", "promotion-depth", "competitor-price-response", "volume", "margin", "share-response" })
                    Assert.Equal("v1", models.GetProperty(model).GetString());
                Assert.Equal("v2", models.GetProperty("elasticity").GetString());
                Assert.Equal("local-test:1", models.GetProperty("interpreter").GetString());
            }
        }
        await Read(null, false, true);
        await Read("invalid", false, true);
        await Read("phs_unknown", false, true);
        var op = await Token("local-support");
        using var probe = new FormUrlEncodedContent(new Dictionary<string,string>
        {
            ["client_id"]="local-control-person", ["client_secret"]=password, ["token"]=op
        });
        using var checkedToken = await identity.PostAsync("/realms/pricehorizon/protocol/openid-connect/token/introspect", probe, ct);
        checkedToken.EnsureSuccessStatusCode();
        var active = await checkedToken.Content.ReadFromJsonAsync<JsonElement>(ct);
        Assert.True(active.GetProperty("active").GetBoolean());
        Assert.True(active.TryGetProperty("sub", out _));
        var admin = await Token("local-control-admin");
        await Login(op, null, null);
        await Read(admin, true);
        async Task CheckRouting(string token, HttpStatusCode expected, params string[] kinds)
        {
            using var request = new HttpRequestMessage(HttpMethod.Get, "/installation/model-routing");
            request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
            using var result = await api.SendAsync(request, ct);
            Assert.Equal(expected, result.StatusCode);
            var payload = await result.Content.ReadFromJsonAsync<JsonElement>(ct);
            if (expected == HttpStatusCode.OK)
                Assert.Equal(kinds, payload.GetProperty("permittedKinds").Deserialize<string[]>());
            else Assert.False(payload.TryGetProperty("permittedKinds", out _));
        }
        await CheckRouting(admin, HttpStatusCode.OK);
        await CheckRouting(op, HttpStatusCode.Forbidden);
        await Change("""
            SELECT control_plane.publish_routes('[{"kind":"narration","provider":"Atlas","version":"2026-06-01"}]');
            SELECT control_plane.publish_routes('[]');
            SELECT control_plane.publish_routes('[{"kind":"narration","provider":"Atlas","version":"2026-06-01"}]');
            """);
        await CheckRouting(admin, HttpStatusCode.OK, "narration");
        await using var history = owner.CreateCommand("""
            SELECT count(*) FROM control_plane.routing_audit
            WHERE actor_role='client_infrastructure' AND action_type='frontier_models_changed'
              AND business_unit_id IS NULL AND NOT baseline
            """);
        using (var timeout = CancellationTokenSource.CreateLinkedTokenSource(ct))
        {
            timeout.CancelAfter(TimeSpan.FromSeconds(15));
            while (await history.ExecuteScalarAsync(timeout.Token) is not 3L)
                await Task.Delay(100, timeout.Token);
        }
        using (var unsupported = new HttpRequestMessage(HttpMethod.Get, "/installation/versions?extra=true"))
        {
            unsupported.Headers.Authorization = new AuthenticationHeaderValue("Bearer", admin);
            using var rejected = await api.SendAsync(unsupported, ct);
            Assert.Equal(HttpStatusCode.BadRequest, rejected.StatusCode);
            var problem = await rejected.Content.ReadFromJsonAsync<JsonElement>(ct);
            Assert.Equal("extra", problem.GetProperty("errors")[0].GetProperty("source").GetProperty("parameter").GetString());
            Assert.Equal(HttpStatusCode.Unauthorized, (await api.GetAsync("/installation/versions?extra=true", ct)).StatusCode);
        }
        await Change("UPDATE control_plane.support_permission SET enabled=true,generation=NULL");
        await Login(op, null, null);
        await Change("UPDATE control_plane.support_permission SET generation=12");
        await Login("invalid", emergency, null);
        await Login(admin, emergency, null);
        foreach (var person in new[] { admin, op })
        {
            using var unsupported = new HttpRequestMessage(HttpMethod.Post, "/support/sessions?extra=true");
            unsupported.Headers.Authorization = new AuthenticationHeaderValue("Bearer", person);
            using var result = await api.SendAsync(unsupported, ct);
            Assert.Equal(person == op ? HttpStatusCode.BadRequest : HttpStatusCode.Forbidden, result.StatusCode);
        }
        using (var broken = new HttpRequestMessage(HttpMethod.Post, "/support/sessions"))
        {
            broken.Headers.Authorization = new AuthenticationHeaderValue("Bearer", op);
            broken.Content = new StringContent("{", System.Text.Encoding.UTF8, "application/json");
            Assert.Equal(HttpStatusCode.BadRequest, (await api.SendAsync(broken, ct)).StatusCode);
        }
        foreach (var json in new[] { """{"operator":"local-support","credential":null}""",
                                     """{"operator":"local-support","credential":false}""" })
        {
            using var invalid = new HttpRequestMessage(HttpMethod.Post, "/support/sessions?extra=true");
            invalid.Headers.Authorization = new AuthenticationHeaderValue("Bearer", op);
            invalid.Content = new StringContent(json, System.Text.Encoding.UTF8, "application/json");
            using var failure = await api.SendAsync(invalid, ct);
            Assert.Equal(HttpStatusCode.BadRequest, failure.StatusCode);
            var problem = await failure.Content.ReadFromJsonAsync<JsonElement>(ct);
            Assert.Equal("/credential", problem.GetProperty("errors")[0].GetProperty("source").GetProperty("pointer").GetString());
        }
        await Change("UPDATE control_plane.unit_claim_mapping SET claim_value='unmapped' WHERE role='platform_admin'");
        await Login(op, null, null);
        await Change("UPDATE control_plane.unit_claim_mapping SET claim_value='local-platform-operators' WHERE role='platform_admin'");
        var session = await Login(op, null, 12);
        await Read(session, true);
        await CheckRouting(session, HttpStatusCode.Forbidden);
        await Change("UPDATE control_plane.support_session SET generation=11");
        await Read(session, false);
        await Change("UPDATE control_plane.support_session SET generation=12,expires_at=now()");
        await Read(session, false, true);
        session = await Login(op, null, 12);
        var address = app.GetEndpoint("installation-vault", "http").GetLeftPart(UriPartial.Authority);
        using var vault = new InstallationVault("control", key => key switch
        {
            "VAULT_PROVIDER" => "OpenBao", "VAULT_LOCAL_ASPIRE" => "Development", "VAULT_SECRET_ID" => role, _ => address
        });
        Assert.NotEmpty(await vault.ReadAsync("database", ct, 1));
        using var bao = new HttpClient { BaseAddress = new Uri(address) };
        foreach (var (name, id) in new[] { ("control", role), ("query", query), ("materialization", worker) })
        foreach (var path in new[] { "control/database", "query/database", "materialization/database", "emergency/local-support" })
        {
            using var auth = await bao.PostAsJsonAsync("/v1/auth/approle/login", new { role_id = name, secret_id = id }, ct);
            auth.EnsureSuccessStatusCode();
            var credentials = await auth.Content.ReadFromJsonAsync<JsonElement>(ct);
            using var get = new HttpRequestMessage(HttpMethod.Get, "/v1/secret/data/" + path);
            get.Headers.Add("X-Vault-Token", credentials.GetProperty("auth").GetProperty("client_token").GetString());
            using var retrieved = await bao.SendAsync(get, ct);
            Assert.Equal(path.StartsWith(name + "/", StringComparison.Ordinal) ? HttpStatusCode.OK : HttpStatusCode.Forbidden, retrieved.StatusCode);
        }
        var stopped = await app.ResourceCommands.ExecuteCommandAsync("identity", KnownResourceCommands.StopCommand, ct);
        Assert.True(stopped.Success, stopped.Message);
        await app.ResourceNotifications.WaitForResourceAsync("identity", KnownResourceStates.TerminalStates, ct);
        using var malformed = new StringContent("{", System.Text.Encoding.UTF8, "application/json");
        Assert.Equal(HttpStatusCode.BadRequest, (await api.PostAsync("/support/sessions", malformed, ct)).StatusCode);
        await Login(null, "invalid", null);
        var local = await Login(null, emergency, 12);
        await Change("INSERT INTO control_plane.log_policy(threshold,created_by_issuer,created_by_subject) VALUES ('error','test','support-signals')");
        await Read(local, true, verifySignals: true);
        await Change("DELETE FROM control_plane.log_policy WHERE created_by_subject='support-signals'");
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
        // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
        async Task View(HttpStatusCode expected)
        {
            using var request = new HttpRequestMessage(HttpMethod.Get, "/diagnostics");
            request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", local);
            using var response = await api.SendAsync(request, ct);
            Assert.Equal(expected, response.StatusCode);
            var body = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            Assert.Equal(expected == HttpStatusCode.OK, body.ValueKind == JsonValueKind.Array);
        }
        await View(HttpStatusCode.OK);
        await using var audit = owner.CreateCommand("SELECT count(*) FROM control_plane.operation_event WHERE origin='viewer'");
        Assert.Equal(1L, await audit.ExecuteScalarAsync(ct));
        await Change("ALTER TABLE control_plane.operation_event ADD CONSTRAINT reject_view CHECK (origin<>'viewer') NOT VALID");
        await View(HttpStatusCode.ServiceUnavailable);
        await Change("ALTER TABLE control_plane.operation_event DROP CONSTRAINT reject_view");
        await Change("UPDATE control_plane.support_permission SET enabled=false");
        await View(HttpStatusCode.Forbidden);
        Assert.Equal(1L, await audit.ExecuteScalarAsync(ct));
        await Read(session, false);
        await Read(local, false);
        await Login(null, emergency, null);
        await Change("UPDATE control_plane.support_permission SET enabled=true");
        await Read(local, false);
        await Read(await Login(null, emergency, 13), true);
        await using var count = owner.CreateCommand("SELECT count(*) FROM control_plane.support_audit WHERE action_type='pinned_versions_viewed'");
        Assert.Equal(3L, await count.ExecuteScalarAsync(ct));
        var pause = await app.ResourceCommands.ExecuteCommandAsync("control-plane-service", KnownResourceCommands.StopCommand, ct);
        Assert.True(pause.Success, pause.Message);
        await app.ResourceNotifications.WaitForResourceAsync("control-plane-service", KnownResourceStates.TerminalStates, ct);
        await Change("SELECT control_plane.publish_routes('[]')");
        Assert.Equal(3L, await history.ExecuteScalarAsync(ct));
        await using var caughtUp = owner.CreateCommand("""
            SELECT c.revision = s.revision AND c.routes = '[]' AND s.routes = c.routes
                AND (SELECT array_agg(routing_revision ORDER BY id) FROM control_plane.routing_audit)
                    = ARRAY[s.revision-3,s.revision-2,s.revision-1,s.revision]
                AND EXISTS (SELECT FROM control_plane.routing_audit
                    WHERE routing_revision=s.revision AND new_value='[]' AND previous_value->0->>'kind'='narration')
            FROM control_plane.routing_checkpoint c CROSS JOIN control_plane.routing_source s
            """);
        Assert.Equal(false, await caughtUp.ExecuteScalarAsync(ct));
        var restart = await app.ResourceCommands.ExecuteCommandAsync("control-plane-service", KnownResourceCommands.StartCommand, ct);
        Assert.True(restart.Success, restart.Message);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        using (var timeout = CancellationTokenSource.CreateLinkedTokenSource(ct))
        {
            timeout.CancelAfter(TimeSpan.FromSeconds(15));
            while (await caughtUp.ExecuteScalarAsync(timeout.Token) is not true)
                await Task.Delay(100, timeout.Token);
        }
        Assert.Equal(4L, await history.ExecuteScalarAsync(ct));
        await Read(await Login(null, emergency, 13), true);
    }
}
