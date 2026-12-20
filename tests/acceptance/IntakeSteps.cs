using System.Text.Json;
using Aspire.Hosting.ApplicationModel;
using PriceHorizon.Predict;
using Temporalio.Client;
using Aspire.Hosting;
using Aspire.Hosting.Testing;
using Microsoft.Playwright;
using Npgsql;
using Reqnroll;
using Xunit;

[Binding]
public sealed class IntakeSteps
{
    private DistributedApplication app = null!;
    private IPlaywright playwright = null!;
    private IBrowser browser = null!;
    private IPage page = null!;
    private NpgsqlDataSource db = null!;
    private readonly CancellationTokenSource deadline = new(TimeSpan.FromMinutes(6));
    private readonly string password = Guid.NewGuid().ToString("N");
    private const string Question = "Where will Competitor Brand's effective price be in Texas in 6 months for Brand A?";

    [Given("a signed-in Query user skips the greeting")]
    public async Task SignIn()
    {
        var bootstrap = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={Guid.NewGuid():N}", $"--Parameters:bootstrap-db-password={bootstrap}",
            $"--Parameters:query-person-password={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=22880", "--LocalPorts:Model=22881",
            "--LocalPorts:Web=22882", "--LocalPorts:Query=22883"], deadline.Token);
        MockInterpreter.Install(builder);
        builder.CreateResourceBuilder(builder.Resources.OfType<ContainerResource>().Single(r => r.Name == "question-interpreter"))
            .WithEnvironment("NARRATION_LIMIT", "1");
        app = await builder.BuildAsync(deadline.Token);
        await app.StartAsync(deadline.Token);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("identity", deadline.Token);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("web", deadline.Token);
        var pg = app.GetEndpoint("publication-db", "tcp");
        db = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder {Host=pg.Host,Port=pg.Port,Database="pricehorizon",Username="postgres",Password=bootstrap}.ConnectionString);
        playwright = await Playwright.CreateAsync();
        browser = await playwright.Chromium.LaunchAsync();
        page = await browser.NewPageAsync();
        await page.GotoAsync(new UriBuilder(app.GetEndpoint("web", "http")) { Host = "localhost" }.Uri.AbsoluteUri);
        await page.GetByRole(AriaRole.Button, new(){Name="Sign in"}).ClickAsync();
        try { await page.Locator("#username").FillAsync("local-intake-person"); }
        catch (TimeoutException error)
        {
            throw new InvalidOperationException($"Sign-in failed at {new Uri(page.Url).GetLeftPart(UriPartial.Path)}: {await page.Locator("body").InnerTextAsync()}", error);
        }
        await page.Locator("#password").FillAsync(password);
        await page.Locator("#kc-login").ClickAsync();
        await page.GetByLabel("Your question").WaitForAsync();
    }

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run
    [When("the user asks an ambiguous pricing question")]
    public async Task Ask()
    {
        await page.GetByLabel("Your question").FillAsync(Question);
        var response = await page.RunAndWaitForResponseAsync(
            () => page.GetByRole(AriaRole.Button, new(){Name="Ask question"}).ClickAsync(),
            r => r.Url.EndsWith("/questions") && r.Request.Method == "POST", new(){Timeout=120000});
        Assert.True(response.Ok, $"Question returned HTTP {response.Status}: {await response.TextAsync()}");
    }

    // @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context § Test Scenarios
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    [Then("the browser offers the two authorized units")]
    public async Task Units()
    {
        await page.GetByRole(AriaRole.Heading, new(){Name="Which business unit?"}).WaitForAsync(new(){Timeout=120000});
        Assert.Equal(2, await page.Locator("section[aria-live] button").CountAsync());
        await Audit("clarification_needed", 1);
    }

    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type
    [When("the user selects one of those units")]
    public async Task ChooseUnit()
    {
        var response = await page.RunAndWaitForResponseAsync(
            () => page.GetByRole(AriaRole.Button, new(){Name="demo-unit"}).ClickAsync(),
            r => r.Url.EndsWith("/questions") && r.Request.Method == "POST", new(){Timeout=120000});
        var body = await response.TextAsync();
        Assert.True(response.Ok, $"Unit selection returned HTTP {response.Status}: {body}");
        using var result = System.Text.Json.JsonDocument.Parse(body);
        Assert.True(result.RootElement.GetProperty("field").GetString() == "decision", body);
    }

    // @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context § Test Scenarios
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type
    [Then("Query asks which decision the question concerns")]
    public async Task Decision()
    {
        await page.GetByRole(AriaRole.Heading, new(){Name="Which kind of decision are you making?"}).WaitForAsync(new(){Timeout=120000});
        Assert.Equal(Question, await page.GetByLabel("Your question").InputValueAsync());
        await Audit("clarification_needed", 2);
    }

    [When("the user's Query access is withdrawn before the next choice")]
    public async Task Withdraw()
    {
        await using var remove = db.CreateCommand("DELETE FROM control_plane.unit_claim_mapping WHERE claim_value='local-intake-readers'");
        Assert.Equal(2, await remove.ExecuteNonQueryAsync(deadline.Token));
        await page.GetByRole(AriaRole.Button, new(){Name="Strategic"}).ClickAsync();
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    [Then("the resubmission is denied and audited")]
    public async Task Denied()
    {
        await Assertions.Expect(page.GetByRole(AriaRole.Alert)).ToHaveTextAsync("Query access denied");
        await Audit("query_denied", 1);
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries
    private async Task Audit(string outcome, long count)
    {
        await using var cmd = db.CreateCommand("SELECT count(*) FROM query_intake.question_audit WHERE outcome=$1");
        cmd.Parameters.AddWithValue(outcome);
        Assert.Equal(count,(long)(await cmd.ExecuteScalarAsync(deadline.Token))!);
    }

    private string wording = "";

    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    [Given("a forecast is available for the demo market")]
    public async Task Publish()
    {
        var ct = deadline.Token;
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        var grid = JsonSerializer.Deserialize<ForecastGrid>(await File.ReadAllTextAsync(
            Path.Combine(AppContext.BaseDirectory, "first-publication.json"), ct))!;
        await using var glossary = db.CreateCommand("UPDATE query_intake.glossary SET entities=$1");
        glossary.Parameters.AddWithValue(new[] { grid.Competitor, grid.Brand, grid.Market });
        await glossary.ExecuteNonQueryAsync(ct);
        var temporal = await TemporalClient.ConnectAsync(new(app.GetEndpoint("temporal", "grpc").Authority));
        var handle = await temporal.StartWorkflowAsync("GridPublicationWorkflow",
            new object[] { new { Grids = new[] { grid, grid with { Market = "demo-market-2" } },
                UnitSnapshot = grid, MarketParents = new Dictionary<string,string> { ["demo-market-2"] = grid.Market } } },
            new(Guid.NewGuid().ToString(), "forecast-materialization"));
        Assert.True(await handle.GetResultAsync<bool>());
    }

    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
    [When("the user requests a forecast and reopens its saved link")]
    [When("the user asks again after narration becomes unavailable")]
    public async Task ReceiveAndReopen()
    {
        await page.GetByLabel("Business unit").SelectOptionAsync("demo-unit");
        await page.GetByLabel("Your question").FillAsync("Forecast demo-brand in demo-market-1 for 1 month");
        var receipt = await page.RunAndWaitForResponseAsync(
            () => page.GetByRole(AriaRole.Button, new(){ Name="Ask question" }).ClickAsync(),
            r => r.Url.EndsWith("/receipt") && r.Request.Method == "POST", new(){ Timeout=120000 });
        Assert.True(receipt.Ok, $"Receipt returned HTTP {receipt.Status}");
        wording = await page.GetByTestId("narrative").InnerTextAsync(new(){ Timeout=15000 }).WaitAsync(TimeSpan.FromSeconds(20));
        await CheckEvidence().WaitAsync(TimeSpan.FromSeconds(40));
        await page.ReloadAsync(new(){ WaitUntil=WaitUntilState.DOMContentLoaded, Timeout=30000 });
        await CheckEvidence().WaitAsync(TimeSpan.FromSeconds(40));
        Assert.Equal(wording, await page.GetByTestId("narrative").InnerTextAsync());
    }

    // @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do
    // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
    private async Task CheckEvidence()
    {
        await page.GetByRole(AriaRole.Heading, new(){ Name="Price comparison", Exact=false }).WaitForAsync();
        await Assertions.Expect(page.GetByLabel("Market coverage")).ToContainTextAsync("demo-market-1");
        var state = page.GetByLabel("Market coverage").Locator("details[aria-label='demo-market-1']");
        await Assertions.Expect(state.Locator("details[aria-label='demo-market-2'] strong")).ToContainTextAsync("USD");
        await Assertions.Expect(page.GetByLabel("Forecast scorecard")).ToContainTextAsync("Confidence");
        await Assertions.Expect(page.GetByLabel("Forecast rationale")).ToContainTextAsync("Driver breakdown");
        await Assertions.Expect(page.GetByLabel("Pricing options")).ToContainTextAsync("Hold");
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
    [Then("the original comparison, confidence and wording remain visible")]
    public void Original()
    {
        Assert.Contains("Forecast:", wording);
        Assert.DoesNotContain("Narrative unavailable", wording);
    }

    // @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
    [Then("the saved fallback keeps the figures and evidence")]
    public async Task Fallback()
    {
        Assert.Contains("Narrative unavailable", wording);
        await Audit("answer_produced", 2);
    }

    [AfterScenario]
    public async Task Stop()
    {
        if (browser is not null) await browser.CloseAsync();
        playwright?.Dispose();
        if (db is not null) await db.DisposeAsync();
        if (app is not null) await app.DisposeAsync();
        deadline.Dispose();
    }
}
