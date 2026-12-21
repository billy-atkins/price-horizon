using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Microsoft.Extensions.DependencyInjection;
using Npgsql;
using Xunit;

public sealed class IdentityContract
{
    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit scope
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
    [Fact]
    [Trait("Category", "hosted-contract")]
    public async Task CurrentIdentityGrantGovernsEveryEditAndReplay()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={password}", $"--Parameters:bootstrap-db-password={password}",
            $"--Parameters:identity-admin-password={password}", $"--Parameters:control-admin-password={password}",
            $"--Parameters:control-client-secret={password}", $"--Parameters:query-person-password={password}",
            $"--Parameters:control-workload-secret={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=23580", "--LocalPorts:Model=23581"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        using var api = app.CreateHttpClient("control-plane-service", "http");
        using var identity = app.CreateHttpClient("identity", "http");
        var pg = app.GetEndpoint("publication-db", "tcp");
        await using var owner = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = pg.Host,
            Port = pg.Port,
            Username = "postgres",
            Password = password,
            Database = "pricehorizon"
        }.ConnectionString);
        const string path = "/identity-configuration";
        async Task<string> Token(string? name)
        {
            var form = new Dictionary<string, string>
            {
                ["client_id"] = name == null ? "local-control-workload" : "local-control-person",
                ["client_secret"] = password,
                ["grant_type"] = name == null ? "client_credentials" : "password"
            };
            if (name != null) { form["username"] = name; form["password"] = password; }
            using var response = await identity.PostAsync("/realms/pricehorizon/protocol/openid-connect/token",
                new FormUrlEncodedContent(form), ct);
            response.EnsureSuccessStatusCode();
            return (await response.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("access_token").GetString()!;
        }
        async Task<HttpResponseMessage> Send(string? token, object? change = null, Guid? key = null, string url = path)
        {
            using var request = new HttpRequestMessage(change == null ? HttpMethod.Get : HttpMethod.Patch, url);
            if (token != null) request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
            if (change != null)
            {
                request.Content = JsonContent.Create(change);
                request.Headers.Add("Idempotency-Key", (key ?? Guid.NewGuid()).ToString());
            }
            return await api.SendAsync(request, ct);
        }
        async Task<JsonElement> Read(HttpResponseMessage response)
        {
            using (response)
            {
                Assert.True(response.IsSuccessStatusCode, await response.Content.ReadAsStringAsync(ct));
                return await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            }
        }
        async Task<long> Count(string condition)
        {
            await using var cmd = owner.CreateCommand("SELECT count(*) FROM control_plane.mapping_audit WHERE " + condition);
            return (long)(await cmd.ExecuteScalarAsync(ct))!;
        }

        var admin = await Token("local-identity-admin");
        var unitAdmin = await Token("local-control-admin");
        var reader = await Token("local-query-person");
        Assert.Equal(HttpStatusCode.Unauthorized, (await Send(null)).StatusCode);
        foreach (var denied in new[] { unitAdmin, reader, await Token(null) })
        {
            Assert.Equal(HttpStatusCode.Forbidden, (await Send(denied)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await Send(denied, new { })).StatusCode);
        }
        var initial = await Read(await Send(admin));
        var revision = initial.GetProperty("revision").GetGuid();
        var key = Guid.NewGuid();
        const string claim = "local-forecast-readers";
        var grant = new { revision, action = "grant", claimValue = claim, role = "control_plane_admin", businessUnit = "demo-unit" };
        var responses = await Task.WhenAll(Send(admin, grant, key), Send(admin, grant, key));
        var next = (await Read(responses[0])).GetProperty("revision").GetGuid();
        Assert.Equal(next, (await Read(responses[1])).GetProperty("revision").GetGuid());
        Assert.Equal(1, await Count("previous_value IS NULL AND new_value IS NOT NULL"));
        Assert.Equal(HttpStatusCode.Conflict, (await Send(admin, grant)).StatusCode);
        Assert.Equal(HttpStatusCode.Conflict, (await Send(admin, grant with { revision = next })).StatusCode);
        Assert.Equal(HttpStatusCode.Conflict, (await Send(admin, grant with { revision = next }, key)).StatusCode);
        Assert.Equal(HttpStatusCode.BadRequest, (await Send(admin, grant with { revision = next, role = "identity_admin" })).StatusCode);
        using var unknown = await Send(admin, grant with { revision = next, businessUnit = "unknown" });
        Assert.Equal(HttpStatusCode.UnprocessableEntity, unknown.StatusCode);
        var problem = await unknown.Content.ReadFromJsonAsync<JsonElement>(ct);
        var invalid = Assert.Single(problem.GetProperty("errors").EnumerateArray());
        Assert.Equal("invalid-unit", invalid.GetProperty("code").GetString());
        Assert.Equal("/businessUnit", invalid.GetProperty("source").GetProperty("pointer").GetString());
        Assert.Equal(HttpStatusCode.OK, (await Send(reader, url: "/installation/model-routing")).StatusCode);
        var data = await Read(await Send(admin));
        var id = data.GetProperty("mappings").EnumerateArray().Single(g =>
            g.GetProperty("claimValue").GetString() == claim && g.GetProperty("role").GetString() == "control_plane_admin")
            .GetProperty("resourceId").GetGuid();
        async Task AssertPointer(object change, string pointer)
        {
            using var response = await Send(admin, change);
            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
            var error = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            var member = Assert.Single(error.GetProperty("errors").EnumerateArray());
            Assert.Equal(pointer, member.GetProperty("source").GetProperty("pointer").GetString());
        }
        await AssertPointer(new { revision = next, action = "grant", claimValue = claim, role = "query_user" }, "/businessUnit");
        await AssertPointer(new { revision = next, action = "withdraw", resourceId = id, claimValue = claim }, "/claimValue");
        var move = new
        {
            revision = next,
            action = "correct",
            resourceId = id,
            claimValue = claim,
            role = "control_plane_admin",
            installationPermission = "register_business_unit"
        };
        await using (var block = owner.CreateCommand("ALTER TABLE control_plane.mapping_audit ADD CONSTRAINT reject_change CHECK(false) NOT VALID"))
            await block.ExecuteNonQueryAsync(ct);
        Assert.Equal(HttpStatusCode.ServiceUnavailable, (await Send(admin, move)).StatusCode);
        Assert.Equal(next, (await Read(await Send(admin))).GetProperty("revision").GetGuid());
        await using (var unblock = owner.CreateCommand("ALTER TABLE control_plane.mapping_audit DROP CONSTRAINT reject_change"))
            await unblock.ExecuteNonQueryAsync(ct);
        // A second person receives independent mapping authority for the correction.
        await using (var fixture = owner.CreateCommand("""
            INSERT INTO control_plane.unit_claim_mapping
                (claim_value, role, created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject)
            VALUES ('local-forecast-admins', 'identity_admin', 'fixture', 'system', 'fixture', 'system')
            """))
            await fixture.ExecuteNonQueryAsync(ct);
        var moved = (await Read(await Send(unitAdmin, move))).GetProperty("revision").GetGuid();
        Assert.Equal(1, await Count("business_unit_id IS NULL AND previous_value IS NULL AND new_value LIKE '%register_business_unit%'"));
        Assert.Equal(1, await Count("business_unit_id IS NOT NULL AND previous_value LIKE '%demo-unit%' AND new_value IS NULL"));
        static (string Issuer, string Subject) Principal(string token)
        {
            var encoded = token.Split('.')[1].Replace('-', '+').Replace('_', '/');
            using var payload = JsonDocument.Parse(Convert.FromBase64String(encoded.PadRight((encoded.Length + 3) / 4 * 4, '=')));
            return (payload.RootElement.GetProperty("iss").GetString()!, payload.RootElement.GetProperty("sub").GetString()!);
        }
        var creator = Principal(admin);
        var editor = Principal(unitAdmin);
        Assert.NotEqual(creator.Subject, editor.Subject);
        await using (var stamps = owner.CreateCommand("""
            SELECT count(*) FROM control_plane.mapping_revision r
            JOIN control_plane.mapping_operation o ON o.result=r.revision
            WHERE r.revision=$1 AND r.created_by_issuer='local-installation' AND r.created_by_subject='system'
              AND r.updated_by_issuer=$2 AND r.updated_by_subject=$3 AND r.updated_at>=r.created_at
              AND o.created_by_issuer=$2 AND o.created_by_subject=$3
            """))
        {
            stamps.Parameters.AddWithValue(moved);
            stamps.Parameters.AddWithValue(editor.Issuer);
            stamps.Parameters.AddWithValue(editor.Subject);
            Assert.Equal(1L, await stamps.ExecuteScalarAsync(ct));
        }
        async Task VerifyAudit(Guid version, (string Issuer, string Subject) person, int expected)
        {
            await using var audit = owner.CreateCommand("""
                SELECT actor_role, actor_issuer, actor_subject, created_by_issuer, created_by_subject
                FROM control_plane.mapping_audit WHERE revision=$1
                """);
            audit.Parameters.AddWithValue(version);
            await using var rows = await audit.ExecuteReaderAsync(ct);
            var count = 0;
            while (await rows.ReadAsync(ct))
            {
                Assert.Equal("identity_admin", rows.GetString(0));
                Assert.Equal(person, (rows.GetString(1), rows.GetString(2)));
                Assert.Equal(person, (rows.GetString(3), rows.GetString(4)));
                count++;
            }
            Assert.Equal(expected, count);
        }
        await VerifyAudit(next, creator, 1);
        await VerifyAudit(moved, editor, 2);
        await using (var mapping = owner.CreateCommand("""
            SELECT created_by_issuer, created_by_subject, updated_by_issuer, updated_by_subject
            FROM control_plane.unit_claim_mapping WHERE resource_id=$1
            """))
        {
            mapping.Parameters.AddWithValue(id);
            await using var row = await mapping.ExecuteReaderAsync(ct);
            Assert.True(await row.ReadAsync(ct));
            Assert.Equal(creator, (row.GetString(0), row.GetString(1)));
            Assert.Equal(editor, (row.GetString(2), row.GetString(3)));
        }
        Assert.Equal(next, (await Read(await Send(admin, grant, key))).GetProperty("revision").GetGuid());
        foreach (var route in new[] { "/installation/model-routing", "/installation/versions", "/business-units/demo-unit/source-reviews" })
            Assert.Equal(HttpStatusCode.Forbidden, (await Send(reader, url: route)).StatusCode);
        // Discard the committed response body before retrying on the same key.
        var replayKey = Guid.NewGuid();
        var withdraw = new { revision = moved, action = "withdraw", resourceId = id };
        static string RequestId(HttpResponseMessage response) => Assert.Single(response.Headers.GetValues("X-Request-ID"));
        string firstId;
        using (var lost = await Send(admin, withdraw, replayKey))
        {
            Assert.Equal(HttpStatusCode.OK, lost.StatusCode);
            firstId = RequestId(lost);
        }
        var committed = (await Read(await Send(admin))).GetProperty("revision").GetGuid();
        using var replay = await Send(admin, withdraw, replayKey);
        var secondId = RequestId(replay);
        Assert.NotEqual(firstId, secondId);
        var logs = app.Services.GetRequiredService<ResourceLoggerService>();
        using var deadline = CancellationTokenSource.CreateLinkedTokenSource(ct);
        deadline.CancelAfter(TimeSpan.FromSeconds(20));
        var pending = new HashSet<string> { firstId, secondId };
        var instance = await app.ResourceNotifications.WatchAsync(deadline.Token)
            .FirstAsync(e => e.Resource.Name == "control-plane-service" && e.Snapshot.State?.Text == "Running", deadline.Token);
        await foreach (var lines in logs.WatchAsync(instance.ResourceId).WithCancellation(deadline.Token))
        {
            foreach (var line in lines)
                pending.RemoveWhere(value => line.Content.Contains($"HTTP request {value} finished with status 200"));
            if (pending.Count == 0) break;
        }
        Assert.Empty(pending);
        var withdrawn = await Read(replay);
        Assert.Equal(committed, withdrawn.GetProperty("revision").GetGuid());
        await VerifyAudit(withdrawn.GetProperty("revision").GetGuid(), creator, 1);
        Assert.Equal(4, await Count("true"));
        await using var revoke = owner.CreateCommand("DELETE FROM control_plane.unit_claim_mapping WHERE role='identity_admin'");
        await revoke.ExecuteNonQueryAsync(ct);
        Assert.Equal(HttpStatusCode.Forbidden, (await Send(admin, grant, key)).StatusCode);
        Assert.Equal(HttpStatusCode.Forbidden, (await Send(admin)).StatusCode);
        Assert.Equal(4, await Count("true"));
    }
}
