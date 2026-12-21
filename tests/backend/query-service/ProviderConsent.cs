using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.Testing;
using Microsoft.Extensions.Configuration;
using Npgsql;
using PriceHorizon.Predict;
using PriceHorizon.Query;
using Xunit;

public sealed class ProviderConsent
{
    private sealed class Provider : HttpMessageHandler, IHttpClientFactory
    {
        public List<(string Host, JsonElement Body)> Requests { get; } = [];
        public bool Fail { get; set; }
        public HttpClient CreateClient(string name)
        {
            Assert.Equal("external-model", name);
            return new HttpClient(this, disposeHandler: false);
        }

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
        {
            var body = await request.Content!.ReadFromJsonAsync<JsonElement>(ct);
            var remote = request.RequestUri!.Scheme == "https";
            if (remote)
            {
                Assert.Null(request.Headers.Authorization);
                Requests.Add((request.RequestUri.Host, body));
                if (Fail) return new(HttpStatusCode.ServiceUnavailable);
            }
            var content = remote && body.GetProperty("kind").GetString() == "narration"
                ? """{"lead":"price","driver":"supply"}"""
                : """{"measures":[],"entities":["Brand A"],"tactical":false,"strategic":false}""";
            return new(HttpStatusCode.OK)
            {
                Content = JsonContent.Create(new { model = body.GetProperty("model").GetString(), message = new { content } })
            };
        }
    }

    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Audit attribution
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Recorded changes
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/project-structure.md § Project Structure
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    [Fact]
    public async Task OnlyAcknowledgedDestinationsReceivePermittedInputs()
    {
        using var deadline = CancellationTokenSource.CreateLinkedTokenSource(TestContext.Current.CancellationToken);
        deadline.CancelAfter(TimeSpan.FromMinutes(4));
        var ct = deadline.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:bootstrap-db-password={password}", $"--Parameters:intake-db-password={password}",
             $"--Parameters:workload-secret={Guid.NewGuid():N}", "--LocalPorts:Identity=29780", "--LocalPorts:Model=29781"], ct);
        // Hold automatic reconciliation so the test can inspect the unacknowledged intervals.
        var control = builder.Resources.Single(r => r.Name == "control-plane-service");
        builder.CreateResourceBuilder(control).WithExplicitStart();
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("publication-db", ct);
        var db = app.GetEndpoint("publication-db", "tcp");
        NpgsqlDataSource Connect(string user) => NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = user, Password = password
        }.ConnectionString);
        await using var owner = Connect("postgres");
        await using var reader = Connect("intake_query");
        async Task Execute(string sql)
        {
            await using var cmd = owner.CreateCommand(sql);
            await cmd.ExecuteNonQueryAsync(ct);
        }
        async Task<long> Count(string predicate)
        {
            await using var cmd = owner.CreateCommand("SELECT count(*) FROM control_plane.routing_audit WHERE " + predicate);
            return (long)(await cmd.ExecuteScalarAsync(ct))!;
        }
        async Task Publish(string routes)
        {
            await using var cmd = owner.CreateCommand("SELECT control_plane.publish_routes($1::jsonb)");
            cmd.Parameters.AddWithValue(routes);
            await cmd.ExecuteNonQueryAsync(ct);
        }
        Task Confirm() => Execute("SELECT control_plane.reconcile_routes()");
        using var provider = new Provider();
        var settings = new ConfigurationBuilder().AddInMemoryCollection().Build();
        settings["INTERPRETER_MODEL"] = "local";
        settings["ROUTING_AIR_GAPPED"] = "false";
        settings["ROUTING_PROVIDERS"] = """{"Atlas":"https://atlas.invalid","Cedar":"https://cedar.invalid"}""";
        var routes = new ExternalModels(reader, settings, provider);
        using var local = new HttpClient(provider, false) { BaseAddress = new Uri("http://localhost") };
        var interpreter = new QuestionInterpreter(local, settings, routes);
        var authority = new QueryAuthority("demo-unit", "local", "reader", ["local-intake-readers"],
            DateTimeOffset.UtcNow.AddMinutes(4).ToUnixTimeSeconds());
        Task Verify(CancellationToken token) => authority.RequireAsync(reader, "demo-unit", token);
        Task<Interpretation?> Ask() => interpreter.InterpretAsync("Brand A?", [new("demo-unit", "Unit", ["secret-label"],
            new() { ["secret-measure"] = [] })], ct, authorize: Verify);
        const string choice = """
            [{"kind":"reasoning","provider":"Atlas","version":"2026-06-01"},
             {"kind":"narration","provider":"Atlas","version":"2026-06-01"},
             {"kind":"extraction","provider":"Atlas","version":"2026-06-01"}]
            """;
        Assert.Equal("local", (await Ask())!.ServedModel);
        await using (var forbidden = reader.CreateCommand("SELECT control_plane.publish_routes('[]')"))
            Assert.Equal("42501", (await Assert.ThrowsAsync<PostgresException>(() => forbidden.ExecuteScalarAsync(ct))).SqlState);
        await Execute("DELETE FROM control_plane.routing_checkpoint");
        await Publish(choice);
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Task.WhenAll(Confirm(), Confirm());
        Assert.Equal(1, await Count("NOT baseline AND previous_value='[]'"));
        settings["ROUTING_AIR_GAPPED"] = "true";
        Assert.Equal("local", (await Ask())!.ServedModel);
        settings["ROUTING_AIR_GAPPED"] = "false";
        var question = LanguageCall.Reasoning("Brand A?", new Dictionary<string, decimal> { ["target"] = 4m, ["forecast"] = 4.2m });
        Assert.Null(await routes.AttemptAsync(question, Verify, ct, new("Cedar", "2026-06-01")));
        Assert.Null(await routes.AttemptAsync(question, Verify, ct, new("Atlas", "2026-07-01")));
        var mapping = settings["ROUTING_PROVIDERS"];
        foreach (var invalid in new[] { "{", """{"Atlas":"https://atlas.invalid","Atlas":"https://cedar.invalid"}""" })
        {
            settings["ROUTING_PROVIDERS"] = invalid;
            Assert.Equal("local", (await Ask())!.ServedModel);
        }
        settings["ROUTING_PROVIDERS"] = mapping;
        Assert.Empty(provider.Requests);

        Assert.Equal("Atlas@2026-06-01", (await Ask())!.ServedModel);
        Assert.Equal("""{"question":"Brand A?"}""", provider.Requests.Single().Body.GetProperty("input").GetRawText());
        Assert.NotNull(await routes.AttemptAsync(question, Verify, ct));
        Assert.Equal(4.2m, provider.Requests.Last().Body.GetProperty("input").GetProperty("citedValues").GetProperty("forecast").GetDecimal());
        Assert.NotNull(await routes.AttemptAsync(LanguageCall.Extraction("May report", ["BRAND-B"], ["US-TX"]), Verify, ct));
        Assert.Equal("""{"document":"May report","entityCodes":["BRAND-B"],"geographyCodes":["US-TX"]}""",
            provider.Requests.Last().Body.GetProperty("input").GetRawText());
        var activities = new SelectionActivities(reader, reader, null!, settings, provider);
        var rationale = JsonSerializer.SerializeToElement(new { baseline = 4, final = 4.2, correction = 0.2,
            contributions = new { supply = 0.2 }, unrelated = "private" });
        Assert.Equal("Atlas@2026-06-01", (await activities.RenderAsync(rationale, "demo-unit", authority, ct)).Model);
        Assert.DoesNotContain("private", provider.Requests.Last().Body.GetRawText());
        Assert.All(provider.Requests, r => Assert.Equal("atlas.invalid", r.Host));
        Assert.Equal(4, provider.Requests.Count);

        await Publish(choice);
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Confirm();
        Assert.Equal(1, await Count("true"));
        await Publish(choice.Replace("Atlas", "Cedar"));
        await Execute("ALTER TABLE control_plane.routing_audit ADD CONSTRAINT fail_write CHECK (false) NOT VALID");
        await Assert.ThrowsAsync<PostgresException>(Confirm);
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Execute("ALTER TABLE control_plane.routing_audit DROP CONSTRAINT fail_write");
        await Confirm();
        Assert.Equal("Cedar@2026-06-01", (await Ask())!.ServedModel);
        Assert.Equal("cedar.invalid", provider.Requests.Last().Host);

        var checks = 0;
        provider.Fail = true;
        var recovered = await interpreter.InterpretAsync("Retry?", [], ct, authorize: async token =>
        {
            if (++checks == 3) await Publish("[]");
            await Verify(token);
        });
        Assert.Equal("local", recovered!.ServedModel);
        Assert.Equal(6, provider.Requests.Count);
        provider.Fail = false;
        Assert.Null(await routes.AttemptAsync(question, Verify, ct, new("Cedar", "2026-06-01")));
        await Confirm();
        await Publish(choice);
        await Execute("DELETE FROM control_plane.routing_revision WHERE revision=5");
        await Assert.ThrowsAsync<PostgresException>(Confirm);
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Execute("INSERT INTO control_plane.routing_revision SELECT revision, routes, now() FROM control_plane.routing_source");
        await Confirm();
        await Publish(choice.Replace("2026-06-01", "2026-07-01"));
        Assert.Equal("local", (await Ask())!.ServedModel);
        Assert.Equal(6, provider.Requests.Count);
        await Confirm();
        Assert.Equal(1, await Count("""
            previous_value->0->>'provider'='Atlas' AND new_value->0->>'provider'='Atlas'
            AND previous_value->0->>'version'='2026-06-01' AND new_value->0->>'version'='2026-07-01'
            """));
        Assert.Equal("Atlas@2026-07-01", (await Ask())!.ServedModel);
        Assert.Equal("2026-07-01", provider.Requests.Last().Body.GetProperty("model").GetString());
        await Execute("UPDATE control_plane.routing_source SET air_gapped=true");
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Execute("UPDATE control_plane.routing_source SET air_gapped=false; DELETE FROM control_plane.routing_checkpoint");
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Confirm();
        Assert.Equal("local", (await Ask())!.ServedModel);
        await Publish("[]");
        await Confirm();
        await Confirm();
        Assert.Equal(1, await Count("baseline AND previous_value IS NULL AND new_value='[]'"));
        await Execute("DELETE FROM control_plane.routing_source; DELETE FROM control_plane.routing_checkpoint");
        Assert.Equal("local", (await Ask())!.ServedModel);
        Assert.Equal(7, provider.Requests.Count);

        // Simulate a pre-revision installation. The newest legacy record is an
        // observed withdrawal, even though the previous provider is unknown.
        await Execute("""
            TRUNCATE control_plane.routing_audit, control_plane.routing_revision;
            INSERT INTO control_plane.routing_audit(baseline, new_value)
            VALUES (false, '[{"kind":"reasoning","version":"2026-06-01"}]'), (false, '[]');
            SELECT control_plane.migrate_routes(false, '[]');
            """);
        await Confirm();
        Assert.Equal(0, await Count("routing_revision IS NOT NULL"));
        await Execute("""
            TRUNCATE control_plane.routing_source, control_plane.routing_checkpoint, control_plane.routing_revision,
                     control_plane.routing_audit;
            INSERT INTO control_plane.routing_audit(baseline, new_value)
            VALUES (false, '[{"kind":"reasoning","version":"2026-06-01"}]');
            SELECT control_plane.migrate_routes(false, '[]');
            """);
        await Confirm();
        Assert.Equal(1, await Count("baseline AND previous_value->0->>'version'='2026-06-01' AND new_value='[]'"));
        await Execute("""
            TRUNCATE control_plane.routing_source, control_plane.routing_checkpoint, control_plane.routing_revision,
                     control_plane.routing_audit;
            INSERT INTO control_plane.routing_audit(baseline, new_value)
            VALUES (false, '[{"kind":"reasoning","provider":"Atlas","version":"latest"}]');
            SELECT control_plane.migrate_routes(false, '[]');
            """);
        await Confirm();
        Assert.Equal(1, await Count("baseline AND previous_value->0->>'version'='latest' AND new_value='[]'"));
    }
}
