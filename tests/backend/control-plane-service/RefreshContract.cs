using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Temporalio.Client;
using Xunit;

public sealed class RefreshContract
{
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Refresh request intake
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Unit refresh
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Successful response
    [Fact]
    public async Task OnlyCurrentUnitAdministratorsCanTriggerAndObserveTheSharedJob()
    {
        using var deadline = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var bootstrapPassword = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={password}", $"--Parameters:publication-db-password={password}",
             $"--Parameters:bootstrap-db-password={bootstrapPassword}", $"--Parameters:control-admin-password={password}", $"--Parameters:control-client-secret={password}",
             $"--Parameters:control-workload-secret={password}", $"--Parameters:query-test-client-secret={password}",
              $"--Parameters:identity-admin-password={password}", $"--Parameters:query-person-password={password}", "--LocalPorts:Identity=21480", "--LocalPorts:Model=21481"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        using var api = app.CreateHttpClient("control-plane-service", "http");
        using var identity = app.CreateHttpClient("identity", "http");
        var admin = await Token("local-control-person", "local-control-admin");
        // Check the real issuer's test fixture without logging credentials.
        var payload = admin.Split('.')[1].Replace('-', '+').Replace('_', '/');
        using var claims = JsonDocument.Parse(Convert.FromBase64String(payload.PadRight((payload.Length + 3) / 4 * 4, '=')));
        Assert.True(claims.RootElement.TryGetProperty("sub", out _), "Local person token requires a subject");
        Assert.Equal("Bearer", claims.RootElement.GetProperty("typ").GetString());
        Assert.Equal("local-control-person", claims.RootElement.GetProperty("azp").GetString());
        Assert.Contains(claims.RootElement.GetProperty("groups").EnumerateArray(), g => g.GetString() == "local-forecast-admins");
        var reader = await Token("local-control-person", "local-query-person");
        var wrongAudience = await Token("local-query-contract", "local-query-person");
        var workload = await Token("local-control-workload", null);
        var db = app.GetEndpoint("publication-db", "tcp");
        await using var source = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = "materialization", Password = password
        }.ConnectionString);
        var temporal = await TemporalClient.ConnectAsync(new(app.GetEndpoint("temporal", "grpc").Authority));
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        var unit = grid.Unit;
        await ExpectProblem(HttpMethod.Put, unit, admin, HttpStatusCode.MethodNotAllowed, "method-not-allowed");
        using (var unknown = await api.GetAsync("/absent", ct))
        {
            Assert.Equal(HttpStatusCode.NotFound, unknown.StatusCode);
            Assert.Equal("application/problem+json", unknown.Content.Headers.ContentType?.MediaType);
        }
        var handle = temporal.GetWorkflowHandle<UnitRefreshWorkflow>(UnitRefreshClient.Id(unit));
        await ExpectProblem(HttpMethod.Post, unit, admin, HttpStatusCode.NotFound, "refresh-unavailable");
        await UnitRefreshClient.SourceRefreshedAsync(temporal, new([grid]), DateTime.UtcNow.Date.AddDays(1));
        await WaitUntil(async () => (await handle.QueryAsync(w => w.Progress())).LastCompleted?.Succeeded == true);
        var seed = await handle.QueryAsync(w => w.Progress());
        var seedPublication = await Publication();
        int Signals(Temporalio.Common.WorkflowHistory history) =>
            history.Events.Count(e => e.WorkflowExecutionSignaledEventAttributes is not null);
        var seedSignals = Signals(await handle.FetchHistoryAsync());
        using (var malformed = new HttpRequestMessage(HttpMethod.Get, $"/business-units/{unit}/forecast-refresh?fields=result"))
        {
            malformed.Headers.Authorization = new AuthenticationHeaderValue("Bearer", admin);
            using var rejected = await api.SendAsync(malformed, ct);
            Assert.Equal(HttpStatusCode.BadRequest, rejected.StatusCode);
            using var problem = JsonDocument.Parse(await rejected.Content.ReadAsStringAsync(ct));
            Assert.Equal("fields", problem.RootElement.GetProperty("errors")[0].GetProperty("source").GetProperty("parameter").GetString());
        }
        foreach (var method in new[] { HttpMethod.Post, HttpMethod.Get })
        {
            await ExpectProblem(method, unit, null, HttpStatusCode.Unauthorized, "unauthenticated");
            await ExpectProblem(method, unit, "invalid", HttpStatusCode.Unauthorized, "invalid-token");
            await ExpectProblem(method, unit, wrongAudience, HttpStatusCode.Unauthorized, "invalid-token");
            await ExpectProblem(method, unit, reader, HttpStatusCode.Forbidden, "access-denied");
            await ExpectProblem(method, unit, workload, HttpStatusCode.Forbidden, "access-denied");
            await ExpectProblem(method, "other-unit", admin, HttpStatusCode.Forbidden, "access-denied");
        }
        Assert.Equal(seedSignals, Signals(await handle.FetchHistoryAsync()));

        await using var conn = await source.OpenConnectionAsync(ct);
        await using var tx = await conn.BeginTransactionAsync(ct);
        await using var hold = new NpgsqlCommand("SELECT id FROM publication_unit WHERE unit_code=$1 FOR NO KEY UPDATE", conn, tx);
        hold.Parameters.AddWithValue(unit);
        await hold.ExecuteScalarAsync(ct);
        using var accepted = await Request(HttpMethod.Post, unit, admin);
        Assert.Equal(HttpStatusCode.Accepted, accepted.StatusCode);
        Assert.Equal($"/business-units/{unit}/forecast-refresh", accepted.Headers.Location?.OriginalString);
        await WaitUntil(async () => (await Progress()).ActiveRunId is not null);
        await Task.WhenAll(Enumerable.Range(0, 3).Select(async _ =>
        {
            using var reply = await Request(HttpMethod.Post, unit, admin);
            Assert.Equal(HttpStatusCode.Accepted, reply.StatusCode);
        }));
        await WaitUntil(async () => (await Progress()).Queued);
        var active = await Progress();
        Assert.Equal(seed.LastCompleted, active.LastCompleted);
        await tx.CommitAsync(ct);
        await WaitUntil(async () =>
        {
            var result = await Progress();
            return !result.Queued && result.ActiveRunId is null && result.LastCompleted?.RunId != seed.LastCompleted!.RunId;
        });
        var history = await handle.FetchHistoryAsync();
        Assert.Equal(3, history.Events.Count(e => e.ChildWorkflowExecutionStartedEventAttributes is not null));
        var receipt = (await Progress()).LastCompleted!;
        Assert.True(receipt.Succeeded);
        Assert.NotNull(receipt.CoveredFrom);
        Assert.True(receipt.CoveredThrough > receipt.CoveredFrom);
        await using var coverage = source.CreateCommand("""
            SELECT jsonb_array_length(triggers),first_trigger,last_trigger
            FROM control_plane.refresh_run WHERE run_id=$1
            """);
        coverage.Parameters.AddWithValue(receipt.RunId);
        await using (var rows = await coverage.ExecuteReaderAsync(ct))
        {
            Assert.True(await rows.ReadAsync(ct));
            Assert.Equal(3, rows.GetInt32(0));
            Assert.Equal(receipt.CoveredFrom, rows.GetDateTime(1));
            Assert.Equal(receipt.CoveredThrough, rows.GetDateTime(2));
        }
        Assert.NotEqual(seedPublication, await Publication());
        const string withdrawSql = "DELETE FROM control_plane.unit_claim_mapping WHERE claim_value='local-forecast-admins'";
        await using (var forbidden = source.CreateCommand(withdrawSql))
            Assert.Equal("42501", (await Assert.ThrowsAsync<PostgresException>(() => forbidden.ExecuteNonQueryAsync(ct))).SqlState);
        await using var fixtureAdmin = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder(source.ConnectionString)
        {
            Username = "postgres", Password = bootstrapPassword
        }.ConnectionString);
        // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
        // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
        // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
        // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
        // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
        async Task<HttpResponseMessage> History(string path, string token)
        {
            using var request = new HttpRequestMessage(HttpMethod.Get, path);
            request.Headers.Authorization = new("Bearer", token);
            return await api.SendAsync(request, ct);
        }
        var identityAdmin = await Token("local-control-person", "local-identity-admin");
        await using (var denials = fixtureAdmin.CreateCommand("""
            INSERT INTO query_intake.question_audit(issuer,subject,outcome,created_by_issuer,created_by_subject,no_query_grant)
            SELECT 'test',reason,'query_denied','test',reason,reason='no-grants'
            FROM (VALUES('no-grants'),('partial-loss'),('token-expired')) cases(reason)
            """))
            await denials.ExecuteNonQueryAsync(ct);
        using var refusals = await History("/history/export?action=question_asked", identityAdmin);
        refusals.EnsureSuccessStatusCode();
        var visible = await refusals.Content.ReadFromJsonAsync<JsonElement[]>(ct);
        Assert.Equal("no-grants", Assert.Single(visible!).GetProperty("actor").GetString());
        var search = $"/history?unit={unit}&setting=Out-of-cycle%20materialization&limit=1";
        using var first = await History(search, admin);
        first.EnsureSuccessStatusCode();
        var page = await first.Content.ReadFromJsonAsync<JsonElement>(ct);
        Assert.Single(page.GetProperty("data").EnumerateArray());
        var continuation = page.GetProperty("links").GetProperty("next").GetString()!;
        using var second = await History(continuation, admin);
        second.EnsureSuccessStatusCode();
        using var export = await History(search.Replace("/history?", "/history/export?") + "&snapshot=" + page.GetProperty("snapshot").GetString(), admin);
        export.EnsureSuccessStatusCode();
        var exported = await export.Content.ReadFromJsonAsync<JsonElement[]>(ct);
        Assert.True(exported!.Length >= 3);
        Assert.All(exported, row => Assert.False(row.TryGetProperty("answer", out _)));
        using var runs = await History($"/history/export?unit={unit}&action=refresh_completed", admin);
        runs.EnsureSuccessStatusCode();
        var outcomes = await runs.Content.ReadFromJsonAsync<JsonElement[]>(ct);
        var completed = Assert.Single(outcomes!, e => e.GetProperty("evidence").GetProperty("runId").GetString() == receipt.RunId);
        Assert.Equal("published", completed.GetProperty("outcome").GetString());
        var covered = completed.GetProperty("evidence").GetProperty("triggers").EnumerateArray().ToArray();
        Assert.Equal(3, covered.Length);
        Assert.All(covered, trigger => Assert.Contains(exported, row =>
            row.GetProperty("after").GetString() == trigger.GetProperty("requestId").GetString()));
        using var denied = await History("/diagnostics", admin);
        Assert.Equal(HttpStatusCode.Forbidden, denied.StatusCode);
        await using var diagnostics = fixtureAdmin.CreateCommand("""
            SELECT count(DISTINCT attributes->>'Kind') FROM control_plane.signal WHERE attributes->>'Service'='materialization'
                AND attributes->>'Step' LIKE 'manual-%' AND attributes->>'Initiator' IS NOT NULL
                AND NOT attributes ?| ARRAY['Question','Price','Credentials','Claims']
            """);
        for (var i = 0; i < 30 && (long)(await diagnostics.ExecuteScalarAsync(ct))! < 3L; i++)
            await Task.Delay(300, ct);
        Assert.True((long)(await diagnostics.ExecuteScalarAsync(ct))! == 3, "Expected a redacted manual trigger through the local collector.");
        await using var withdraw = fixtureAdmin.CreateCommand(withdrawSql);
        Assert.Equal(1, await withdraw.ExecuteNonQueryAsync(ct));
        using var revoked = await History(continuation, admin);
        Assert.Equal(HttpStatusCode.Forbidden, revoked.StatusCode);
        await ExpectProblem(HttpMethod.Get, unit, admin, HttpStatusCode.Forbidden, "access-denied");
        await ExpectProblem(HttpMethod.Post, unit, admin, HttpStatusCode.Forbidden, "access-denied");
        Assert.Equal(Signals(history), Signals(await handle.FetchHistoryAsync()));

        async Task<string> Token(string client, string? person)
        {
            var form = new Dictionary<string,string> { ["client_id"] = client, ["client_secret"] = password,
                ["grant_type"] = person is null ? "client_credentials" : "password" };
            if (person is not null) { form["username"] = person; form["password"] = password; }
            using var content = new FormUrlEncodedContent(form);
            using var response = await identity.PostAsync("/realms/pricehorizon/protocol/openid-connect/token", content, ct);
            response.EnsureSuccessStatusCode();
            using var payload = JsonDocument.Parse(await response.Content.ReadAsStringAsync(ct));
            return payload.RootElement.GetProperty("access_token").GetString()!;
        }
        async Task<Guid> Publication()
        {
            await using var cmd = source.CreateCommand("SELECT publication_id FROM current_forecasts WHERE unit_id=$1 LIMIT 1");
            cmd.Parameters.AddWithValue(unit);
            return (Guid)(await cmd.ExecuteScalarAsync(ct))!;
        }
        async Task<HttpResponseMessage> Request(HttpMethod method, string target, string? token)
        {
            using var request = new HttpRequestMessage(method, $"/business-units/{target}/forecast-refresh");
            if (token is not null) request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
            return await api.SendAsync(request, ct);
        }
        async Task<UnitRefreshProgress> Progress()
        {
            using var reply = await Request(HttpMethod.Get, unit, admin);
            reply.EnsureSuccessStatusCode();
            return (await reply.Content.ReadFromJsonAsync<UnitRefreshProgress>(ct))!;
        }
        async Task ExpectProblem(HttpMethod method, string target, string? token, HttpStatusCode status, string code)
        {
            using var reply = await Request(method, target, token);
            Assert.Equal(status, reply.StatusCode);
            Assert.Equal("application/problem+json", reply.Content.Headers.ContentType?.MediaType);
            using var body = JsonDocument.Parse(await reply.Content.ReadAsStringAsync(ct));
            Assert.Equal(code, body.RootElement.GetProperty("code").GetString());
            Assert.Equal(Assert.Single(reply.Headers.GetValues("X-Request-ID")), body.RootElement.GetProperty("requestId").GetString());
            if (status == HttpStatusCode.Unauthorized)
                Assert.Equal(token is null ? "Bearer" : "Bearer error=\"invalid_token\"", Assert.Single(reply.Headers.WwwAuthenticate).ToString());
        }
        async Task WaitUntil(Func<Task<bool>> condition)
        {
            while (!await condition()) await Task.Delay(75, ct);
        }
    }
}
