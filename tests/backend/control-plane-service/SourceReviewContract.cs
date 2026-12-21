using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting.Testing;
using Npgsql;
using Xunit;

public sealed class SourceReviewContract
{
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
    // @app-spec specs/application/technical/database-table-style-guide.md § Audit stamps
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    [Fact]
    public async Task OnlyTheUnitAdministratorCanResolveAnOpenReview()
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
             $"--Parameters:control-vault-id={role}", "--LocalPorts:Identity=31780", "--LocalPorts:Model=31781"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("identity", ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        using var api = app.CreateHttpClient("control-plane-service", "http");
        using var identity = app.CreateHttpClient("identity", "http");
        var db = app.GetEndpoint("publication-db", "tcp");
        await using var owner = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = "postgres", Password = password
        }.ConnectionString);
        // Aspire process readiness can precede the worker's database migrations.
        await using (var ready = owner.CreateCommand("SELECT to_regclass('public.prepared_inputs') IS NOT NULL"))
            while (await ready.ExecuteScalarAsync(ct) is not true)
                await Task.Delay(100, ct);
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

        await Change("""
            INSERT INTO source_review(unit_code,kind,evidence_key,evidence)
            VALUES ('demo-unit','geography','first','{"lookup":"[\"feed\",\"town\"]","targets":["west","east"]}'),
                   ('demo-unit','geography','second','{"lookup":"[\"feed\",\"town\"]","targets":["west","east"]}'),
                   ('demo-unit','product','third','{"Price":{"ObservedOn":"2026-09-12"},"targets":["A","B"]}'),
                   ('demo-unit','geography','fourth','{"lookup":"[\"feed\",\"new-code\"]","targets":["west","east"]}'),
                   ('demo-unit','geography','fifth','{"lookup":"[\"feed\",\"region\"]","targets":["west","east"]}'),
                   ('demo-unit','extraction','missing','{"currency":"USD","brands":["brand-a"],"competitors":["peer"],
                     "markets":["west"],"confirmable":false,"fact":{"Type":"tax change","Entity":"peer",
                     "EntityType":"Competitor","Geography":"west","Direction":"increase","EffectiveDate":"2026-09-01",
                     "Quote":"brand-a tax increase","Brands":["brand-a"]}}')
            """);
        const string path = "/business-units/demo-unit/source-reviews";
        Assert.Equal(HttpStatusCode.Unauthorized, (await api.GetAsync(path,ct)).StatusCode);
        api.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", await Token("local-support"));
        Assert.Equal(HttpStatusCode.Forbidden, (await api.GetAsync(path,ct)).StatusCode);
        api.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", await Token("local-control-admin"));
        Assert.Equal(HttpStatusCode.Forbidden, (await api.GetAsync("/business-units/other-unit/source-reviews",ct)).StatusCode);
        var items = await api.GetFromJsonAsync<JsonElement[]>(path, ct);
        Assert.Equal(6, items!.Length);
        Assert.Equal("2026-09-12", items[2].GetProperty("evidence").GetProperty("price").GetProperty("observedOn").GetString());
        var description = await api.GetFromJsonAsync<JsonElement>("/openapi.json", ct);
        var paths = description.GetProperty("paths");
        Assert.True(paths.GetProperty("/business-units/{unit}/source-reviews").TryGetProperty("get", out _));
        Assert.True(paths.GetProperty("/business-units/{unit}/source-reviews/{id}").TryGetProperty("put", out _));
        async Task<HttpStatusCode> Decide(int i, string state, string? target = null)
        {
            var body = new Dictionary<string,string> { ["state"] = state };
            if (target != null) body["target"] = target;
            using var response = await api.PutAsJsonAsync(path + "/" + items[i].GetProperty("resourceId").GetString(), body, ct);
            return response.StatusCode;
        }
        Assert.Equal(HttpStatusCode.Conflict, await Decide(0,"resolved","west"));
        for (int i = 0; i < items.Length; i++)
            Assert.Equal(HttpStatusCode.NoContent, await Decide(i, "under_review"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(0,"resolved","west"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(0,"resolved","west"));
        Assert.Equal(HttpStatusCode.Conflict, await Decide(1,"resolved","east"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(1,"dismissed"));
        Assert.Equal(HttpStatusCode.Conflict, await Decide(1,"under_review"));
        Assert.Equal(HttpStatusCode.Conflict, await Decide(2,"resolved","unknown"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(2,"resolved","A"));
        await Change("""
            INSERT INTO source_record(unit_code,kind,evidence_key,payload)
            VALUES ('demo-unit','geography-evidence','catalog','{"canonical":["region"]}');
            INSERT INTO source_mapping(unit_code,lookup,market,created_by_issuer,created_by_subject)
            VALUES ('demo-unit','["feed","new-code"]','east','local-installation','materialization')
            """);
        Assert.Equal(HttpStatusCode.Conflict, await Decide(3,"resolved","west"));
        Assert.Equal(HttpStatusCode.Conflict, await Decide(4,"resolved","west"));
        await using var pending = owner.CreateCommand("SELECT state FROM source_review WHERE evidence_key='fourth'");
        Assert.Equal("under_review", await pending.ExecuteScalarAsync(ct));
        await using var audit = owner.CreateCommand("""
            SELECT count(*) FROM source_review WHERE updated_by_subject <> created_by_subject AND
                (state='resolved' AND decision->>'target' IN ('A','west') OR state='dismissed')
            """);
        Assert.Equal(3L, await audit.ExecuteScalarAsync(ct));

        // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
        // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
        Assert.Equal(HttpStatusCode.Conflict, await Decide(5,"resolved","note:-1"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(5,"resolved","note:0.50"));
        Assert.Equal(HttpStatusCode.NoContent, await Decide(5,"resolved","note:0.50"));
        await using var changes = owner.CreateCommand("""
            SELECT count(*) FROM control_plane.unit_change c JOIN control_plane.business_unit u ON u.id=c.business_unit_id
            WHERE u.code='demo-unit' AND category='review' AND actor_subject=c.created_by_subject
              AND actor_issuer=c.created_by_issuer AND previous_value->>'state'='under_review'
              AND new_value->>'target'='note:0.50' AND new_value->>'state'='resolved'
            """);
        Assert.Equal(1L, await changes.ExecuteScalarAsync(ct));

        // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
        // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
        async Task<HttpStatusCode> Register(string code)
        {
            const string configuration = "/business-units/demo-unit/configuration";
            var current = await api.GetFromJsonAsync<JsonElement>(configuration,ct);
            using var request = new HttpRequestMessage(HttpMethod.Patch,configuration)
            {
                Content = JsonContent.Create(new { revision=current.GetProperty("revision"),action="geography",
                    source="feed",code,market="region" })
            };
            request.Headers.Add("Idempotency-Key",Guid.NewGuid().ToString());
            using var response = await api.SendAsync(request,ct);
            return response.StatusCode;
        }
        Assert.Equal(HttpStatusCode.OK, await Register("district"));
        Assert.Equal(HttpStatusCode.OK, await Register("district"));
        Assert.Equal(HttpStatusCode.Conflict, await Register("new-code"));
    }
}
