using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Microsoft.Extensions.DependencyInjection;
using Npgsql;
using Xunit;

public sealed class UnitContract
{
    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    // @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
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
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    [Fact]
    [Trait("Category", "hosted-contract")]
    public async Task RegistrationAndConfigurationRespectLiveGrants()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var keys = Enumerable.Range(0,4).Select(_ => Guid.NewGuid().ToString("N")).ToArray();
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            "--Parameters:scantrack-accounts=" + JsonSerializer.Serialize(new Dictionary<string,string[]> { ["demo-unit"] = keys }),
            $"--Parameters:workload-secret={password}", $"--Parameters:bootstrap-db-password={password}",
            $"--Parameters:identity-admin-password={password}", $"--Parameters:control-admin-password={password}",
            $"--Parameters:control-client-secret={password}", $"--Parameters:query-person-password={password}",
            $"--Parameters:control-workload-secret={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=23780", "--LocalPorts:Model=23781"], ct);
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
        const string registration = "/unit-administration";
        const string config = "/business-units/demo-unit/configuration";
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
            using var request = new HttpRequestMessage(change == null ? HttpMethod.Get : url == registration ? HttpMethod.Post : HttpMethod.Patch, url);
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
        var admin = await Token("local-control-admin");
        var identityAdmin = await Token("local-identity-admin");
        var analyst = await Token("local-query-person");
        var key = Guid.NewGuid();
        var create = new { code = "new-unit", name = "New unit" };
        Assert.Equal(HttpStatusCode.Forbidden, (await Send(analyst, url: config)).StatusCode);
        Assert.Equal(HttpStatusCode.Forbidden, (await Send(admin, create, key, registration)).StatusCode);
        var initial = await Read(await Send(identityAdmin));
        var grant = await Read(await Send(identityAdmin, new {
            revision = initial.GetProperty("revision"), action = "grant", role = "control_plane_admin",
            installationPermission = "register_business_unit", claimValue = "local-forecast-admins"
        }));
        var created = await Task.WhenAll(Send(admin,create,key,registration),Send(admin,create,key,registration));
        var result = await Read(created[0]);
        Assert.Equal(result.GetRawText(), (await Read(created[1])).GetRawText());
        Assert.Equal(HttpStatusCode.Forbidden, (await Send(admin,url:"/business-units/new-unit/configuration")).StatusCode);
        Assert.Equal(HttpStatusCode.Conflict, (await Send(admin,create with {name="Other"},key,registration)).StatusCode);
        var mapping = (await Read(await Send(identityAdmin))).GetProperty("mappings").EnumerateArray()
            .Single(m => m.GetProperty("installationPermission").GetString()=="register_business_unit");
        await Read(await Send(identityAdmin,new { revision=grant.GetProperty("revision"),action="withdraw",resourceId=mapping.GetProperty("resourceId") }));
        Assert.Equal(HttpStatusCode.Forbidden,(await Send(admin,create,key,registration)).StatusCode);

        async Task<Guid> Version() => (await Read(await Send(admin,url:config))).GetProperty("revision").GetGuid();
        var revision = await Version();
        var edit = new {revision,action="label",field="Hold",value="Maintain"};
        await Read(await Send(admin,edit,url:config));
        Assert.Equal(HttpStatusCode.Conflict,(await Send(admin,edit,url:config)).StatusCode);
        await Read(await Send(admin,new {revision=await Version(),action="stablePrice",value=.02m},url:config));
        await Read(await Send(admin,new {revision=await Version(),action="alias",term="effective price",alias="net unit"},url:config));
        var debug = new {revision=await Version(),action="diagnostics",detail="debug"};
        var activated = await Read(await Send(admin,debug,key,config));
        Assert.Equal(activated.GetRawText(),(await Read(await Send(admin,debug,key,config))).GetRawText());
        var state = (await Read(await Send(admin,url:config))).GetProperty("config");
        Assert.Equal("debug",state.GetProperty("effectiveDetail").GetString());
        Assert.Equal(TimeSpan.FromMinutes(30),state.GetProperty("expires").GetDateTime()-state.GetProperty("activated").GetDateTime());
        Assert.Equal("Maintain",state.GetProperty("settings").GetProperty("PositionLabels").GetProperty("Hold").GetString());
        using var unsupported = await Send(admin,url:config+"?unknown=true");
        Assert.Equal(HttpStatusCode.BadRequest,unsupported.StatusCode);
        var errors = (await unsupported.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("errors");
        Assert.Equal("unknown",errors[0].GetProperty("source").GetProperty("parameter").GetString());
        var enable = new {revision=await Version(),action="enable",connector="ScanTrack",credential=keys[0]};
        Assert.Equal(HttpStatusCode.BadRequest,(await Send(admin,enable with {connector="unknown"},url:config)).StatusCode);
        var saved = await Read(await Send(admin,enable,key,config));
        var rotate = enable with {revision=await Version(),action="rotate",credential=keys[1]};
        Assert.Equal(HttpStatusCode.BadRequest,(await Send(admin,rotate with {credential="unknown"},url:config)).StatusCode);
        Assert.Equal(rotate.revision,await Version());
        var rotationKey = Guid.NewGuid();
        var rotated = await Read(await Send(admin,rotate,rotationKey,config));
        var replacement = rotate with { revision=await Version(),credential=keys[2] };
        await Read(await Send(admin,replacement,url:config));
        var active = await Version();
        Assert.Equal(rotated.GetRawText(),(await Read(await Send(admin,rotate,rotationKey,config))).GetRawText());

        // Force a transaction failure after the vault write. The active pointer must not move.
        var failedKey = Guid.NewGuid();
        await using var fail = owner.CreateCommand($"ALTER TABLE control_plane.unit_change ADD CONSTRAINT reject_fixture CHECK(operation <> '{failedKey:D}')");
        await fail.ExecuteNonQueryAsync(ct);
        var failed = replacement with { revision=active,credential=keys[3] };
        Assert.Equal(HttpStatusCode.ServiceUnavailable,(await Send(admin,failed,failedKey,config)).StatusCode);
        Assert.Equal(active,await Version());
        Assert.Equal(HttpStatusCode.Conflict,(await Send(admin,rotate,url:config)).StatusCode);
        Assert.Equal(HttpStatusCode.NotFound,(await Send(admin,url:"/logs")).StatusCode);
        Assert.Equal(saved.GetRawText(),(await Read(await Send(admin,enable,key,config))).GetRawText());
        Assert.Equal(HttpStatusCode.Conflict,(await Send(admin,enable with {credential="different"},key,config)).StatusCode);
        Assert.Equal(active,await Version());
        await using var check = owner.CreateCommand("""
            SELECT count(*) FILTER (WHERE category='register'),count(*),bool_and(actor_subject=created_by_subject
                AND actor_issuer=created_by_issuer),jsonb_agg(to_jsonb(c))::text FROM control_plane.unit_change c
            """);
        await using var reader = await check.ExecuteReaderAsync(ct);
        Assert.True(await reader.ReadAsync(ct));
        Assert.Equal(1,reader.GetInt64(0));
        Assert.Equal(8,reader.GetInt64(1));
        Assert.True(reader.GetBoolean(2));
        Assert.DoesNotContain(enable.credential,reader.GetString(3));
        Assert.DoesNotContain(rotate.credential,reader.GetString(3));
        Assert.DoesNotContain(replacement.credential,reader.GetString(3));
        Assert.DoesNotContain(failed.credential,reader.GetString(3));
        await reader.CloseAsync();
        await using var history = owner.CreateCommand("""
            SELECT u.code,changed_field,previous_value,new_value,c.actor_role,c.actor_subject,c.actor_issuer
            FROM control_plane.unit_change c JOIN control_plane.business_unit u ON u.id=c.business_unit_id ORDER BY c.id
            """);
        var encoded = admin.Split('.')[1].Replace('-', '+').Replace('_', '/');
        using var claims = JsonDocument.Parse(Convert.FromBase64String(encoded.PadRight((encoded.Length + 3) / 4 * 4, '=')));
        await using var rows = await history.ExecuteReaderAsync(ct);
        foreach (var field in new[] { "register","label.Hold","stablePrice","alias.net unit","diagnostics",
            "ScanTrack.credentials","ScanTrack.credentials","ScanTrack.credentials" })
        {
            Assert.True(await rows.ReadAsync(ct));
            Assert.Equal(field == "register" ? "new-unit" : "demo-unit",rows.GetString(0));
            Assert.Equal(field,rows.GetString(1));
            Assert.True(rows.IsDBNull(2));
            if (field == "ScanTrack.credentials") Assert.True(rows.IsDBNull(3));
            else
            {
                var value = rows.GetFieldValue<JsonElement>(3);
                switch (field)
                {
                    case "register": Assert.Equal("New unit",value.GetProperty("name").GetString()); break;
                    case "label.Hold": Assert.Equal("Maintain",value.GetString()); break;
                    case "stablePrice": Assert.Equal(.02m,value.GetDecimal()); break;
                    case "alias.net unit": Assert.Equal("effective price",value.GetString()); break;
                    case "diagnostics": Assert.Equal("debug",value.GetProperty("detail").GetString()); break;
                }
            }
            Assert.Equal("control_plane_admin",rows.GetString(4));
            Assert.Equal(claims.RootElement.GetProperty("sub").GetString(),rows.GetString(5));
            Assert.Equal(claims.RootElement.GetProperty("iss").GetString(),rows.GetString(6));
        }
    }
}
