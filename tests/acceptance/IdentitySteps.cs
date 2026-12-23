using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.Testing;
using Microsoft.Playwright;
using Reqnroll;
using Xunit;

[Binding]
[Scope(Tag = "identity-administration")]
public sealed class IdentitySteps
{
    private DistributedApplication? app;
    private IPlaywright? playwright;
    private IBrowser? browser;
    private IPage admin = null!;
    private IPage analyst = null!;
    private IPage dual = null!;
    private IPage denied = null!;
    private const string Group = "local-forecast-readers";

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Given("an Identity admin and a Query user with one unit are signed in")]
    public async Task SignIn()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={password}", $"--Parameters:identity-admin-password={password}",
            $"--Parameters:control-admin-password={password}",
            $"--Parameters:query-person-password={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=23680", "--LocalPorts:Model=23681"], ct);
        MockInterpreter.Install(builder);
        app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        foreach (var service in new[] { "identity", "web", "control-plane-service", "query-service" })
            await app.ResourceNotifications.WaitForResourceHealthyAsync(service, ct);
        var web = new UriBuilder(app.GetEndpoint("web", "http")) { Host = "localhost" }.Uri;
        playwright = await Playwright.CreateAsync();
        browser = await playwright.Chromium.LaunchAsync();
        async Task<IPage> Login(string person, bool administration)
        {
            var page = await browser.NewPageAsync();
            await page.GotoAsync(web.AbsoluteUri);
            if (administration) await page.GetByRole(AriaRole.Link, new() { Name = "Administration" }).ClickAsync();
            await page.GetByRole(AriaRole.Button, new() { Name = administration ? "Sign in to administration" : "Sign in" }).ClickAsync();
            await page.Locator("#username").FillAsync(person);
            await page.Locator("#password").FillAsync(password);
            await page.Locator("#kc-login").ClickAsync();
            await page.GetByRole(AriaRole.Button, new() { Name = "Sign out" }).WaitForAsync();
            return page;
        }
        admin = await Login("local-identity-admin", true);
        analyst = await Login("local-query-person", false);
        dual = await Login("local-control-admin", false);
        denied = await Login("local-query-person", true);
        await CheckQuestion(analyst, "other-unit");
    }

    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
    // @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
    [Then("the analyst cannot administer grants")]
    public async Task Denied()
    {
        await denied.GetByText("Identity admin access required.").WaitForAsync();
        Assert.Equal(0, await denied.GetByLabel("Group claim").CountAsync());
    }

    private ILocator Entry(string group, string unit) => admin.GetByRole(AriaRole.Article)
        .Filter(new() { HasText = group }).Filter(new() { HasText = "Query user · " + unit });

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [When("the administrator moves the only Query grant to demo-unit")]
    public async Task Correct()
    {
        await Entry(Group, "other-unit").GetByText("Edit").ClickAsync();
        await admin.GetByLabel("Business unit").SelectOptionAsync("demo-unit");
        await admin.GetByText("Save correction").ClickAsync();
        await Entry(Group, "demo-unit").WaitForAsync();
    }

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [Then("the analyst can ask a question with only demo-unit access")]
    public Task Moved() => CheckQuestion(analyst, "demo-unit");

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [When("the administrator grants other-unit through an independent group")]
    public async Task Grant()
    {
        await admin.GetByLabel("Group claim").FillAsync("local-forecast-admins");
        await admin.GetByLabel("Business unit").SelectOptionAsync("other-unit");
        await admin.GetByRole(AriaRole.Button, new() { Name = "Grant access" }).ClickAsync();
        await Entry("local-forecast-admins", "other-unit").WaitForAsync();
    }

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [Then("the person asserting both groups can ask with both units")]
    public Task Both() => CheckQuestion(dual, "demo-unit", "other-unit");

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [When("the administrator withdraws the demo-unit grant")]
    public async Task Withdraw()
    {
        admin.Dialog += async (_, dialog) => await dialog.AcceptAsync();
        var entry = Entry(Group, "demo-unit");
        await entry.GetByText("Withdraw").ClickAsync();
        await entry.WaitForAsync(new() { State = WaitForSelectorState.Detached });
    }

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [Then("the person asserting both groups can ask with only other-unit access")]
    public Task Retained() => CheckQuestion(dual, "other-unit");

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    [Then("the unmapped analyst is denied on the next question")]
    public Task Unmapped() => CheckQuestion(analyst);

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit
    private static async Task CheckQuestion(IPage page, params string[] expected)
    {
        var context = await page.RunAndWaitForResponseAsync(async () => await page.ReloadAsync(),
            r => r.Url.EndsWith("/question-context") && r.Request.Method == "GET");
        var result = await page.RunAndWaitForResponseAsync(async () =>
        {
            await page.GetByLabel("Your question").FillAsync("Where will Competitor Brand's effective price be in Texas in 6 months for Brand A?");
            await page.GetByRole(AriaRole.Button, new() { Name = "Ask question" }).ClickAsync();
        }, r => r.Url.EndsWith("/questions") && r.Request.Method == "POST", new() { Timeout = 120000 });
        if (expected.Length == 0)
        {
            Assert.Equal(403, result.Status);
            return;
        }
        Assert.True(result.Ok, await result.TextAsync());
        Assert.True(context.Ok);
        using var payload = JsonDocument.Parse(await context.BodyAsync());
        Assert.Equal(expected, payload.RootElement.EnumerateArray().Select(u => u.GetProperty("code").GetString()!).Order().ToArray());
    }

    [AfterScenario]
    public async Task DisposeHost()
    {
        if (browser != null) await browser.CloseAsync();
        playwright?.Dispose();
        if (app != null) await app.DisposeAsync();
    }
}
