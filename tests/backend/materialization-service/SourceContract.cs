using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Temporalio.Client;
using Xunit;

public sealed class SourceContract
{
    private sealed class Models : HttpMessageHandler
    {
        public int Remote, Embedded, ScopeChecks;
        public List<JsonElement> Sent { get; } = [];

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken ct)
        {
            var body = await request.Content!.ReadFromJsonAsync<JsonElement>(ct);
            var model = body.GetProperty("model").GetString();
            if (request.RequestUri!.AbsolutePath == "/api/embed")
            {
                Assert.Equal("local", request.RequestUri.Host);
                Embedded++;
                return new(HttpStatusCode.OK) { Content = JsonContent.Create(new { model, embeddings = new[] { new[] { 1f, 2f } } }) };
            }
            if (body.TryGetProperty("messages", out var messages) &&
                messages[0].GetProperty("content").GetString()!.Contains("allProductEvents", StringComparison.Ordinal))
            {
                Assert.Equal("local", request.RequestUri.Host);
                ScopeChecks++;
                var source = JsonSerializer.Deserialize<JsonElement>(messages[1].GetProperty("content").GetString()!);
                Assert.Equal(3, source.EnumerateObject().Count());
                Assert.Contains("only to November sales of bottled water", source.GetProperty("document").GetString());
                string[] periods = ["applies only in November", "applies only to sales made in November",
                    "covers all product lines for one month", "applies only through Friday",
                    "applies only in the first half of November", "applies only for the period from November 1 through November 30"];
                var checks = periods.Select(period => new ScopeClaim(
                    $"The portfolio-wide tax increase of 0.2 USD/unit {period}.", "demo-competitor",
                    "demo-market-1", "tax change", new(2026,11,1), "increase"))
                    .Append(new ScopeClaim("The tax increase of 0.2 USD/unit applies to every product in the entire portfolio effective November 1, 2026.",
                        "demo-competitor", "demo-market-1", "tax change", new(2026,11,1), "increase"));
                var verification = JsonSerializer.Serialize(new { allProductEvents = checks });
                return new(HttpStatusCode.OK) { Content = JsonContent.Create(new { model, message = new { content = verification } }) };
            }
            if (request.RequestUri.Host != "local")
            {
                Remote++;
                Sent.Add(body.GetProperty("input"));
            }
            var events = body.ToString().Contains("tax increase", StringComparison.Ordinal)
                ? new[] { new ExtractedEvent("demo-brand tax increase 0.2 USD/unit on 2026-11-01", "tax change", new(2026,11,1), "increase",
                    ["demo-brand"], false, 0.2m, 0.2m, "USD/unit", 1, "reported in USD/unit", null,
                    EntityType: "Competitor", Entity: "demo-competitor", Geography: "demo-market-1", ExtractionConfidence: 0.86m),
                    new ExtractedEvent("unclear", "tax change", null, "increase", null, false, null,null,null,null,null,null) }
                : [];
            var content = JsonSerializer.Serialize(new { events });
            if (body.ToString().Contains("scope fixture", StringComparison.Ordinal))
            {
                ExtractedEvent Wide(string statement, string? timing = null, string coverage = "all", string? excerpt = null)
                    => events[0] with { Brands = [], PortfolioWide = true, Quote = excerpt ?? statement,
                        ScopeStatement = statement, ProductCoverage = coverage, TimeRestriction = timing };
                content = JsonSerializer.Serialize(new { events = new[]
                {
                    Wide("portfolio-wide tax increase of 0.2 USD/unit effective tomorrow"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit applies only in November", "only in November"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies to SISTER alone",
                        excerpt: "The market-wide tax increase of 0.2 USD/unit"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies only for some brands"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies only for select products"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit applies only to sales made in November",
                        "only to sales made in November"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies only to bottled water", "only to bottled water"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit covers all product lines for one month", "for one month"),
                    Wide("The market-wide tax increase of 0.2 USD/unit affects beverages", coverage: "limited"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit applies only through Friday", "only through Friday"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies only to bottled water in November",
                        "only to bottled water in November"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit applies only in the first half of November",
                        "only in the first half of November"),
                    Wide("The market-wide tax increase of 0.2 USD/unit applies only to November sales of bottled water",
                        "only to November sales of bottled water"),
                    Wide("The portfolio-wide tax increase of 0.2 USD/unit applies only for the period from November 1 through November 30",
                        "only for the period from November 1 through November 30"),
                    Wide("The tax increase of 0.2 USD/unit applies to every product in the entire portfolio effective November 1, 2026")
                } });
            }
            if (body.ToString().Contains("export carton", StringComparison.Ordinal))
            {
                var pack = events[0] with
                {
                    Quote = "demo-brand tax increase 20 EUR/carton with 10 units per carton",
                    SourceUnit = "EUR/carton", Minimum = 20, Maximum = 20,
                    ConversionFactor = body.ToString().Contains("factor omitted", StringComparison.Ordinal) ? null : 0.1m,
                    ConversionEvidence = "10 units per carton"
                };
                content = JsonSerializer.Serialize(new { events = new[] { pack } });
            }
            if (body.ToString().Contains("multi", StringComparison.Ordinal))
            {
                var valid = events[0] with { Brands = ["demo-brand","sister"], Quote = "sister demo-brand tax increase 0.2 USD/unit on 2026-11-01" };
                content = JsonSerializer.Serialize(new { events = new object[]
                {
                    valid, new { effectiveDate = "not-a-date" }, valid with { Ambiguous = true },
                    valid with { Brands = [], PortfolioWide = true },
                    valid with { Brands = [], PortfolioWide = true, Quote = "not portfolio-wide 0.2 USD/unit" },
                    valid with { Quote = "sister demo-brand tax increase" },
                    valid with { Quote = "sister demo-branded 0.2 USD/unit" },
                    valid with { Quote = "sister demo-brand 5 percent", Minimum = 5, Maximum = 5 },
                    valid with { Quote = "sister demo-brand 5 percent", Minimum = 5, Maximum = 5, SourceUnit = "percent" },
                    valid with { Quote = "sister demo-brand 5 percent on 10 USD/unit", Minimum = 5, Maximum = 5,
                        SourceUnit = "percent", ConversionEvidence = "on 10 USD/unit", ConversionFactor = 0.1m },
                    valid with { ExtractionConfidence = null },
                    valid with { Brands = [], PortfolioWide = true, Quote = "portfolio-wide 0.2 USD/unit" },
                    valid with { Minimum = 2, Maximum = 2, SourceUnit = "points", ConversionFactor = 1,
                        Quote = "sister demo-brand 2 points at 21 USD/unit per points", ConversionEvidence = "1 USD/unit per points" },
                    valid with { Minimum = 200, Maximum = 200, Quote = "200 USD/unit for sister demo-brand" },
                    valid with { Minimum = 200, Maximum = 200, Quote = "sister demo-brand 1,200 USD/unit" },
                    valid with { Minimum = 1200, Maximum = 1200, Quote = "sister demo-brand 1,200 USD/unit" },
                    valid with { Ambiguous = true, SourceUnit = "EUR/unit", Quote = "sister demo-brand tax increase 0.2 EUR/unit on 2026-11-01" },
                    valid with { Minimum = 20, Maximum = 20, SourceUnit = "USD/carton", ConversionFactor = 0.1m,
                        ConversionEvidence = "10 units per carton", Quote = "sister demo-brand 20 USD/carton with 10 units per carton" },
                    valid with { Minimum = 20, Maximum = 20, SourceUnit = "USD/carton", ConversionFactor = 1,
                        ConversionEvidence = "10 units per carton", Quote = "sister demo-brand 20 USD/carton with 10 units per carton" },
                    valid with { SourceUnit = "EUR/unit", Quote = "sister demo-brand tax increase 0.2 EUR/unit on 2026-11-01" },
                    valid with { SourceUnit = "CAD/unit", Quote = "sister demo-brand tax increase 0.2 CAD/unit on 2026-11-01" },
                    valid with { Brands = ["demo-brand"], Quote = "demo-brand increases 0.2 USD/unit while sister stays unchanged" },
                    valid with { EntityType = "Business Unit", Entity = "demo-unit", Geography = "second-market",
                        SourceUnit = "EUR/unit", Quote = "sister demo-brand tax increase 0.2 EUR/unit on 2026-11-01" }
                }});
            }
            return new(HttpStatusCode.OK) { Content = JsonContent.Create(new { model, message = new { content } }) };
        }
    }

    // @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Product and Geography Match
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    [Fact]
    public async Task PreparePublishAndReplay()
    {
        using var timeout = CancellationTokenSource.CreateLinkedTokenSource(TestContext.Current.CancellationToken);
        timeout.CancelAfter(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var secret = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={secret}", $"--Parameters:publication-db-password={secret}",
             $"--Parameters:control-admin-password={secret}", $"--Parameters:control-client-secret={secret}",
             $"--Parameters:materialization-secret={secret}", $"--Parameters:bootstrap-db-password={secret}",
             $"--Parameters:demo-vector-password={secret}", $"--Parameters:other-vector-password={secret}",
             "--Parameters:scantrack-accounts=" + JsonSerializer.Serialize(new Dictionary<string,string[]> { ["demo-unit"] = [secret] }),
             $"--Parameters:worker-vault-id={secret}", $"--Parameters:control-vault-id=control-{secret}",
             "--LocalPorts:Identity=30780", "--LocalPorts:Model=30781"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        var db = app.GetEndpoint("publication-db", "tcp");
        NpgsqlDataSource Connect(string role) => NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = role, Password = secret
        }.ConnectionString);
        await using var writer = Connect("materialization");
        await using var owner = Connect("postgres");
        // Aspire process readiness can precede the worker's database migrations.
        await using (var ready = owner.CreateCommand("SELECT to_regclass('public.prepared_inputs') IS NOT NULL"))
            while (await ready.ExecuteScalarAsync(ct) is not true)
                await Task.Delay(100, ct);
        await using var demo = Connect("vector_demo-unit");
        await using var other = Connect("vector_other-unit");
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        using var handler = new Models();
        using var http = new HttpClient(handler, false) { BaseAddress = new Uri("http://local") };
        var dispatch = new ProviderDispatch(writer, key => key == "ROUTING_PROVIDERS"
            ? """{"Atlas":"https://atlas.invalid"}""" : "false", () => new HttpClient(handler, false));
        var models = new SourceModels(http, "local-chat", "local-embed", dispatch);
        var service = new SourcePreparation(writer, models);
        var sku = new Product("sku", "equal", "fruit", 1, 1, "fresh");
        var catalog = new[] { sku with { Id = "own", Count = 2 }, sku with { Id = "pack", Count = 6, PackSize = 6 } };
        var first = new SourcePrice("feed","1","town","market","EUR","2026-09",4.5m,0.45m,0,0,new(2026,9,12));
        var batch = new SourceBatch(grid, sku, catalog, 0.8m,
            [new("feed","town","market",grid.Market,"USD"), new("feed","other","market","second-market","EUR")],
            [new("EUR","USD",2,grid.Evidence.Vintage)],
            [first, first with { Record="2", Period="2026-10", ObservedOn=grid.Evidence.Origin, List=5, Promotion=0.5m }], null,
            [new("empty","filing",grid.Evidence.Snapshot,"Nothing happened.")]);
        await Assert.ThrowsAsync<InvalidDataException>(() => service.Prepare(batch with { Rates = [] }, ct));
        await Assert.ThrowsAsync<InvalidDataException>(() => service.Prepare(batch with
        {
            CompetitorPrices = [first, batch.CompetitorPrices[1] with { ProductId = "another-sku" }]
        }, ct));
        var one = (await service.PrepareUnit([batch], ct))!;
        var prepared = one.Grids.Single();
        Assert.Equal("flagged", prepared.PositionMatch!.Status);
        Assert.Equal(9, prepared.Evidence.StartingPrice);
        Assert.Equal(0, handler.Embedded);
        Assert.Empty(prepared.Evidence.Signals);
        Assert.Equal("semantic matching", (await models.Match(sku, [new("other", "equal", null,null,null,null)], ct))!.Method);
        Assert.Null(await models.Match(sku, [], ct));
        var client = await TemporalClient.ConnectAsync(new(app.GetEndpoint("temporal","grpc").Authority));
        async Task Publish(PublicationInput snapshot)
        {
            var run = await client.StartWorkflowAsync((GridPublicationWorkflow w) => w.RunAsync(snapshot),
                new($"source-{Guid.NewGuid():N}", PublicationWorkflow.Queue));
            Assert.True(await run.GetResultAsync().WaitAsync(ct));
        }
        var term = new AdjustmentTerm("rebate", new(2026,11,1), new(2026,11,30), 0.3m, "contract");
        var alternate = await service.Prepare(batch with
        {
            Settings = grid with { Evidence = grid.Evidence with { AdjustmentTerms = [term] } },
            CompetitorPrices = [first with { Record="different" }, batch.CompetitorPrices[1]]
        }, ct);
        var alternateEvidence = alternate!.Grids.Single().Evidence;
        Assert.Equal(term, Assert.Single(alternateEvidence.AdjustmentTerms!));
        Assert.NotEqual(prepared.Evidence.RebateSource, alternateEvidence.RebateSource);
        await Publish(one);
        var sister = batch with { Settings = grid with { Brand="sister" } };
        await Assert.ThrowsAsync<InvalidDataException>(() => service.PrepareUnit([sister], ct));
        Assert.Equal(2, (await service.PrepareUnit([batch, sister], ct))!.Grids.Length);
        await using var route = owner.CreateCommand("""
            SELECT control_plane.publish_routes('[{"kind":"extraction","provider":"Atlas","version":"2026-06-01"}]');
            SELECT control_plane.reconcile_routes()
            """);
        await route.ExecuteNonQueryAsync(ct);
        var mixed = batch with { Documents = [new("doc","licensed",grid.Evidence.Snapshot,
            "In 2026 demo-brand tax increase 0.2 USD/unit on 2026-11-01. A second update is unclear.")] };
        var attempts = await Task.WhenAll(service.Prepare(mixed, ct),service.Prepare(mixed, ct));
        var signal = Assert.Single(attempts[0]!.Grids.Single().Evidence.Signals);
        Assert.Equal("Atlas@2026-06-01", signal.GetProperty("ExtractionModelVersion").GetString());
        Assert.Equal(0.86m, signal.GetProperty("ExtractionConfidence").GetDecimal());
        Assert.Equal("medium", signal.GetProperty("CredibilityTier").GetString());
        Assert.Equal(1, handler.Remote);
        Assert.Equal(3, Assert.Single(handler.Sent).EnumerateObject().Count());
        await Publish(attempts[0]!);
        async Task<long> Count(NpgsqlDataSource data, string sql)
        {
            await using var command = data.CreateCommand(sql);
            return (long)(await command.ExecuteScalarAsync(ct))!;
        }
        Assert.Equal(1, await Count(demo,"SELECT count(*) FROM prepared_inputs WHERE kind='signal'"));
        Assert.Equal(0, await Count(other,"SELECT count(*) FROM prepared_inputs"));
        Assert.Equal(0, await Count(owner,"SELECT count(*) FROM source_mapping"));
        Assert.Equal(2, await Count(owner,"SELECT count(*) FROM source_review"));
        Assert.Equal(2, await Count(owner,"SELECT count(DISTINCT publication_id) FROM publication_source"));
        await using var revoke = owner.CreateCommand("SELECT control_plane.publish_routes('[]')");
        await revoke.ExecuteNonQueryAsync(ct);
        Assert.Null(await service.Prepare(batch with { CompetitorPrices = [first with { Record="3", Geography="unknown" }],
            Documents = [new("new", "filing",grid.Evidence.Snapshot,"No change.")] }, ct));
        Assert.Equal(1, handler.Remote);
        Assert.Equal(3, await Count(owner,"SELECT count(*) FROM source_review"));

        using var api = app.CreateHttpClient("control-plane-service", "http");
        using var identity = app.CreateHttpClient("identity", "http");
        using var form = new FormUrlEncodedContent(new Dictionary<string,string>
        {
            ["client_id"]="local-control-person", ["client_secret"]=secret, ["grant_type"]="password",
            ["username"]="local-control-admin", ["password"]=secret
        });
        using var token = await identity.PostAsync("/realms/pricehorizon/protocol/openid-connect/token", form, ct);
        token.EnsureSuccessStatusCode();
        api.DefaultRequestHeaders.Authorization = new("Bearer",
            (await token.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("access_token").GetString());
        const string queue = "/business-units/demo-unit/source-reviews";
        var reviews = await api.GetFromJsonAsync<JsonElement[]>(queue, ct);
        foreach (var review in reviews!)
        {
            var path = queue + "/" + review.GetProperty("resourceId").GetString();
            using var open = await api.PutAsJsonAsync(path, new { state = "under_review" }, ct);
            open.EnsureSuccessStatusCode();
            using var finish = review.GetProperty("kind").GetString() switch
            {
                "product" => await api.PutAsJsonAsync(path, new { state = "resolved", target = "own" }, ct),
                "geography" => await api.PutAsJsonAsync(path, new { state = "resolved", target = grid.Market }, ct),
                _ => await api.PutAsJsonAsync(path, new { state = "dismissed" }, ct)
            };
            finish.EnsureSuccessStatusCode();
        }
        var stale = first with { Record="brand", ProductId="pack", Period="2026-10", ObservedOn=grid.Evidence.Origin };
        var corrected = await service.Prepare(mixed with { BrandPrice = stale }, ct);
        Assert.Null(corrected!.Grids.Single().OwnBrandOrigin);
        var aligned = await service.Prepare(mixed with { BrandPrice = stale with { ProductId="own" } }, ct);
        Assert.Equal("own", aligned!.Grids.Single().OwnBrandOrigin!.ProductId);
        Assert.Null((await service.Prepare(mixed with { BrandPrice = stale with { ProductId="own", Period="2026-09" } }, ct))!
            .Grids.Single().OwnBrandOrigin);
        Assert.Equal("accepted", corrected!.Grids.Single().PositionMatch!.Status);
        Assert.Equal("flagged", prepared.PositionMatch.Status);
        Assert.Equal(3, await Count(owner, "SELECT count(*) FROM source_review WHERE state IN ('dismissed','resolved')"));
        var fixedGeography = await service.Prepare(batch with
        {
            CompetitorPrices = [first with { Record="3", Geography="unknown" }]
        }, ct);
        Assert.Equal(9m, fixedGeography!.Grids.Single().Evidence.ListPrices.Single().Value);
        Assert.Equal(first.ObservedOn, fixedGeography.Grids.Single().Evidence.RebateObservedOn);
        await Publish(corrected);
        Assert.Equal(1, await Count(owner, """
            SELECT count(*) FROM publication_source b JOIN prepared_grid g ON g.id=b.grid_id
            WHERE grid#>>'{PositionMatch,Status}'='accepted'
            """));
        Assert.Equal(2, await Count(owner, """
            SELECT count(*) FROM publication_source b JOIN prepared_grid g ON g.id=b.grid_id
            WHERE grid#>>'{PositionMatch,Status}'='flagged'
            """));
        var multiple = batch with
        {
            BrandCodes = ["demo-brand","sister"],
            Documents = [new("multi","filing",grid.Evidence.Snapshot,"multi sister demo-brand tax increase 0.2 USD/unit on 2026-11-01. " +
                "This is not portfolio-wide 0.2 USD/unit. Separate sister demo-branded 0.2 USD/unit. " +
                "sister demo-brand 5 percent on 10 USD/unit. demo-brand increases 0.2 USD/unit while sister stays unchanged. " +
                "sister demo-brand 2 points at 21 USD/unit per points. Tax increased 1,200 USD/unit for sister demo-brand. sister demo-brand 1,200 USD/unit. sister demo-brand 20 USD/carton with 10 units per carton. " +
                "sister demo-brand tax increase 0.2 EUR/unit on 2026-11-01. sister demo-brand tax increase 0.2 CAD/unit on 2026-11-01.")]
        };
        var firstPass = (await service.Prepare(multiple, ct))!.Grids.Single().Evidence.Signals;
        Assert.Equal(5, firstPass.Length);
        Assert.Contains(firstPass, x => x.GetProperty("Minimum").GetDecimal() == 1200m);
        Assert.DoesNotContain(firstPass, x => x.GetProperty("Minimum").GetDecimal() == 200m);
        var carton = Assert.Single(firstPass, x => x.GetProperty("SourceUnit").GetString() == "USD/carton");
        Assert.Equal(2m, carton.Deserialize<DriverSignal>()!.MonetaryEffect());
        var foreign = Assert.Single(firstPass, x => x.GetProperty("SourceUnit").GetString() == "EUR/unit")
            .Deserialize<DriverSignal>()!;
        Assert.Equal(0.4m, foreign.MonetaryEffect());
        Assert.Equal(batch.Rates.Single(), JsonSerializer.Deserialize<Exchange>(foreign.ConversionEvidence!));
        Assert.All(firstPass, signal => Assert.Equal(2, signal.GetProperty("Brands").GetArrayLength()));
        Assert.Contains(firstPass, signal => signal.GetProperty("ConversionFactor").GetDecimal() == 0.1m);
        var pending = (await api.GetFromJsonAsync<JsonElement[]>(queue, ct))!
            .Where(item => item.GetProperty("state").GetString() == "flagged").ToArray();
        Assert.Equal(17, pending.Length);
        Assert.Equal(1, await Count(owner, """
            SELECT count(*) FROM source_signal
            WHERE payload->>'EntityType'='Business Unit' AND payload->>'Market'='second-market'
                AND payload->>'SourceUnit'='EUR/unit' AND payload->>'ExtractionConfidence'='0.86'
            """));
        foreach (var item in pending)
        {
            var path = queue + "/" + item.GetProperty("resourceId").GetString();
            using var open = await api.PutAsJsonAsync(path, new { state = "under_review" }, ct);
            open.EnsureSuccessStatusCode();
            var evidence = item.GetProperty("evidence");
            var replacement = evidence.GetProperty("fact").GetProperty("quote").GetString() == "200 USD/unit for sister demo-brand";
            using var finish = replacement
                ? await api.PutAsJsonAsync(path, new { state = "resolved", target = foreign.Reference }, ct)
                : evidence.GetProperty("confirmable").GetBoolean()
                ? await api.PutAsJsonAsync(path, new { state = "resolved", target = "confirm" }, ct)
                : await api.PutAsJsonAsync(path, new { state = "dismissed" }, ct);
            finish.EnsureSuccessStatusCode();
        }
        var replay = (await service.Prepare(multiple with { Settings = grid with { Brand="sister" } }, ct))!;
        Assert.Equal(7, replay.Grids.Single().Evidence.Signals.Length);
        var reviewedCount = await Count(owner, "SELECT count(*) FROM source_review WHERE kind='extraction'");
        var embeddings = handler.Embedded;
        var next = await service.Prepare(multiple with
        {
            Settings = grid with { Evidence = grid.Evidence with { Vintage = "next-vintage" } },
            Rates = [new("EUR","USD",3,"next-vintage")]
        }, ct);
        var converted = next!.Grids.Single().Evidence.Signals.Where(x => x.GetProperty("SourceUnit").GetString() == "EUR/unit").ToArray();
        Assert.Equal(2, converted.Length);
        Assert.Equal(embeddings, handler.Embedded);
        Assert.Contains(converted, x => x.GetProperty("Reference").GetString() == foreign.Reference);
        Assert.All(converted, x => Assert.Equal(0.6m, x.Deserialize<DriverSignal>()!.MonetaryEffect()));
        Assert.Equal(reviewedCount, await Count(owner, "SELECT count(*) FROM source_review WHERE kind='extraction'"));
        Assert.All(replay.Grids.Single().Evidence.Signals, x => Assert.Equal("high", x.GetProperty("CredibilityTier").GetString()));
        Assert.Equal(1, handler.Remote);
        Assert.Null(await service.Prepare(batch with
        {
            CompetitorPrices = [first with { Record = "4", Geography = "unknown", Level = "region" }]
        }, ct));
        Assert.Equal(1, await Count(owner, "SELECT count(*) FROM source_review WHERE kind='geography' AND state='flagged'"));

        var scopeBatch = batch with
        {
            BrandCodes = ["demo-brand", "sister"],
            Documents = [new("scope", "filing", grid.Evidence.Snapshot,
                "Scope test, scope fixture. This is not\nportfolio-wide tax increase of 0.2 USD/unit effective tomorrow. " +
                "The portfolio-wide tax increase of 0.2 USD/unit applies only in November. " +
                "The market-wide tax increase of 0.2 USD/unit applies to SISTER alone. " +
                "The market-wide tax increase of 0.2 USD/unit applies only for some brands. " +
                "The market-wide tax increase of 0.2 USD/unit applies only for select products. " +
                "The portfolio-wide tax increase of 0.2 USD/unit applies only to sales made in November. " +
                "The market-wide tax increase of 0.2 USD/unit applies only to bottled water. " +
                "The portfolio-wide tax increase of 0.2 USD/unit covers all product lines for one month. " +
                "The market-wide tax increase of 0.2 USD/unit affects beverages. " +
                "The portfolio-wide tax increase of 0.2 USD/unit applies only through Friday. " +
                "The market-wide tax increase of 0.2 USD/unit applies only to bottled water in November. " +
                "The portfolio-wide tax increase of 0.2 USD/unit applies only in the first half of November. " +
                "The market-wide tax increase of 0.2 USD/unit applies only to November sales of bottled water. " +
                "The portfolio-wide tax increase of 0.2 USD/unit applies only for the period from November 1 through November 30. " +
                "The tax increase of 0.2 USD/unit applies to every product in the entire portfolio effective November 1, 2026.")]
        };
        var scope = await service.Prepare(scopeBatch, ct);
        var repeated = await service.Prepare(scopeBatch, ct);
        Assert.Equal(1, handler.ScopeChecks);
        Assert.Equal(JsonSerializer.Serialize(scope), JsonSerializer.Serialize(repeated));
        var wide = scope!.Grids.Single().Evidence.Signals;
        Assert.All(wide, x => Assert.True(x.GetProperty("PortfolioWide").GetBoolean()));
        Assert.Equal(new[] { """["scope","1"]""", """["scope","11"]""", """["scope","13"]""", """["scope","14"]""", """["scope","5"]""", """["scope","7"]""", """["scope","9"]""" },
            wide.Select(x => x.GetProperty("Reference").GetString()));

        async Task<decimal> ExportEffect(string revision, string vintage, decimal rate)
        {
            var snapshot = await service.Prepare(batch with
            {
                Settings = grid with { Evidence = grid.Evidence with { Vintage = vintage } },
                Rates = [new("EUR","USD",rate,vintage)],
                Documents = [new(revision, "filing", grid.Evidence.Snapshot,
                    $"export carton {revision}: demo-brand tax increase 20 EUR/carton with 10 units per carton")]
            }, ct);
            return Assert.Single(snapshot!.Grids.Single().Evidence.Signals).Deserialize<DriverSignal>()!.MonetaryEffect();
        }
        Assert.Equal(4m, await ExportEffect("export", grid.Evidence.Vintage, 2));
        Assert.Equal(4m, await ExportEffect("factor omitted", grid.Evidence.Vintage, 2));
        Assert.Equal(6m, await ExportEffect("export", "next-vintage", 3));

        var origin = app.GetEndpoint("installation-vault", "http").GetLeftPart(UriPartial.Authority);
        InstallationVault Vault(string role, string id) => new(role, key => key switch
        {
            "VAULT_ADDRESS" or "VAULT_LOCAL_ORIGIN" => origin,
            "VAULT_PROVIDER" => "OpenBao",
            "VAULT_LOCAL_ASPIRE" => "Development",
            "VAULT_SECRET_ID" => id,
            _ => null
        });
        using var control = Vault("control", "control-" + secret);
        var binding = await control.StageConnectorAsync(grid.Unit, secret, ct);
        async Task Configure(bool enabled, bool retire)
        {
            await using var change = owner.CreateCommand("""
                INSERT INTO control_plane.unit_change(revision,business_unit_id,operation,actor_issuer,actor_subject,
                    category,changed_field,request,snapshot,created_by_issuer,created_by_subject)
                SELECT gen_random_uuid(),id,gen_random_uuid(),'test','user','configure','fixture','{}',$2::jsonb,'test','user'
                FROM control_plane.business_unit WHERE code=$1
                """);
            change.Parameters.AddWithValue(grid.Unit);
            change.Parameters.AddWithValue(JsonSerializer.Serialize(new
            {
                enabled, binding, settings = new { Version = "changed", DeadZone = 0.04m },
                retired = retire ? new Dictionary<string,bool> { [grid.Competitor] = true } : null
            }));
            Assert.Equal(1, await change.ExecuteNonQueryAsync(ct));
        }
        using var unopened = Vault("materialization", secret);
        await Assert.ThrowsAsync<InvalidOperationException>(() => UnitConfiguration.Retrieve(writer, unopened, grid.Unit, ct));
        await Configure(true, false);
        for (var restart = 0; restart < 2; restart++)
        {
            using var reader = Vault("materialization", secret);
            Assert.Equal("ScanTrack",Assert.Single(await UnitConfiguration.Retrieve(writer, reader, grid.Unit, ct)).CompetitorPrices[0].Source);
            Assert.Equal(secret, await reader.ConnectorAsync(grid.Unit, binding, ct));
            await Assert.ThrowsAsync<HttpRequestException>(() => reader.ConnectorAsync("other-unit", binding, ct));
        }

        await Publish(attempts[0]!);
        Assert.Equal(1, await Count(owner, """
            SELECT count(*) FROM publication_unit u JOIN forecast_publication p ON p.id=u.current_publication
            WHERE p.manifest->'grid'->>'ConfigurationVersion'='changed'
              AND (p.manifest->'grid'->>'DeadZone')::numeric=0.04
              AND EXISTS (SELECT FROM publication_source WHERE publication_id=p.id)
            """));
        // The source must cover the entire predecessor, including a second market.
        var firstMarket = attempts[0]!.Grids.Single();
        var secondMarket = firstMarket with
        {
            Market = "demo-market-2",
            Simulation = firstMarket.Simulation! with
            {
                Market = "demo-market-2",
                HistoricalVolumes = firstMarket.Simulation.HistoricalVolumes.Select(v =>
                    v with { Market = "demo-market-2", Value = v.Value + 1 }).ToArray()
            }
        };
        var pair = new PublicationInput([firstMarket,secondMarket]);
        await Publish(pair);
        var delivery = await UnitConfiguration.Retrieve(writer,unopened,grid.Unit,ct);
        Assert.Equal(new[] { grid.Market, "demo-market-2" },delivery.Select(b => b.Settings.Market));
        var complete = await service.PrepareUnit(delivery,ct);
        Assert.Equal(2,complete!.Grids.Length);
        var simulator = complete.Grids.Single(g => g.Market == secondMarket.Market).Simulation!;
        Assert.Equal(secondMarket.Market,simulator.Market);
        Assert.Equal(secondMarket.Simulation.HistoricalVolumes,simulator.HistoricalVolumes);
        await Publish(complete);
        Assert.Equal(2,await Count(owner, """
            SELECT count(DISTINCT market) FROM required_forecast_cells c
            JOIN publication_unit u ON u.current_publication=c.publication_id
            """));
        await Configure(false, true);
        using var disabled = Vault("materialization", secret);
        await Assert.ThrowsAsync<InvalidOperationException>(() => UnitConfiguration.Retrieve(writer, disabled, grid.Unit, ct));
        Assert.True(await Count(owner,"SELECT count(*) FROM current_competitor") > 0);
        await Publish(complete);
        Assert.Equal(0, await Count(owner,"SELECT count(*) FROM current_competitor"));
    }
}
