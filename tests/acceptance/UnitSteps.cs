using System.Text.Json;
using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;
using Npgsql;
using PriceHorizon.Materialization;
using PriceHorizon.Predict;
using Aspire.Hosting.Testing;
using Microsoft.Playwright;
using Reqnroll;
using Xunit;

[Binding]
[Scope(Tag = "unit-administration")]
public sealed class UnitSteps
{
    private DistributedApplication? app;
    private IPlaywright? playwright;
    private IBrowser? browser;
    private IPage admin = null!;
    private IPage editor = null!;
    private readonly string secret = Guid.NewGuid().ToString("N");
    private readonly string replacement = Guid.NewGuid().ToString("N");
    private readonly string worker = Guid.NewGuid().ToString("N");

    // @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration § Test Scenarios
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    [Given("the identity and unit administrators are signed in")]
    public async Task SignIn()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            "--Parameters:scantrack-accounts=" + JsonSerializer.Serialize(new Dictionary<string,string[]> { ["demo-unit"] = [secret,replacement] }),
            $"--Parameters:workload-secret={password}", $"--Parameters:identity-admin-password={password}",
            $"--Parameters:control-admin-password={password}",
            $"--Parameters:publication-db-password={worker}", $"--Parameters:worker-vault-id={worker}",
            $"--Parameters:query-person-password={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=23980", "--LocalPorts:Model=23981"], ct);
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
        editor = await Login("local-control-admin", true);
        await admin.GetByLabel("Group claim").FillAsync("local-forecast-admins");
        await admin.GetByLabel("Permission").SelectOptionAsync("register_business_unit");
        await admin.GetByText("Grant access").ClickAsync();
        await admin.GetByText("Mapping saved.").WaitForAsync();
        await editor.GetByText("Reload units").ClickAsync();
    }

    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections § Test Scenarios
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Test Scenarios
    [When("the administrator registers a unit and enables ScanTrack for demo-unit")]
    public async Task Edit()
    {
        await editor.GetByLabel("Unique code").FillAsync("snacks");
        await editor.GetByLabel("Unit name").FillAsync("Snacks");
        await editor.GetByText("Register unit", new() { Exact = true }).ClickAsync();
        await editor.GetByText("Change saved.").WaitForAsync();
        await editor.GetByLabel("Administer unit").SelectOptionAsync("demo-unit");
        await editor.GetByLabel("Change").SelectOptionAsync("enable");
        await editor.GetByLabel("New ScanTrack credential").FillAsync(secret);
        await editor.GetByText("Save unit change").ClickAsync();
        await editor.GetByText("ScanTrack enabled", new() { Exact = false }).First.WaitForAsync();
        Assert.DoesNotContain(secret, await editor.ContentAsync());
        await Retrieve(secret);
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(2));
        var restarted = await app!.ResourceCommands.ExecuteCommandAsync("control-plane-service",
            KnownResourceCommands.RestartCommand, timeout.Token);
        Assert.True(restarted.Success, restarted.Message);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("control-plane-service", timeout.Token);
        await Retrieve(secret);
        await editor.ReloadAsync();
        await editor.GetByLabel("Administer unit").SelectOptionAsync("demo-unit");
        await editor.GetByLabel("Change").SelectOptionAsync("rotate");
        await editor.GetByLabel("New ScanTrack credential").FillAsync(replacement);
        await editor.GetByText("Save unit change").ClickAsync();
        await editor.GetByText("Change saved.").WaitForAsync();
        await Retrieve(replacement);
    }

    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections § Test Scenarios
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    private async Task Retrieve(string expected)
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(1));
        var ct = timeout.Token;
        var db = app!.GetEndpoint("publication-db", "tcp");
        await using var source = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = db.Host, Port = db.Port, Database = "pricehorizon", Username = "materialization", Password = worker
        }.ConnectionString);
        var origin = app!.GetEndpoint("installation-vault","http").GetLeftPart(UriPartial.Authority);
        using var vault = new InstallationVault("materialization", key => key switch
        {
            "VAULT_ADDRESS" or "VAULT_LOCAL_ORIGIN" => origin,
            "VAULT_PROVIDER" => "OpenBao",
            "VAULT_LOCAL_ASPIRE" => "Development",
            "VAULT_SECRET_ID" => worker,
            _ => null
        });
        await Assert.ThrowsAsync<InvalidDataException>(() => SyntheticScanTrack.Fetch(vault,"demo-unit","invalid",ct));
        var feed = Assert.Single(await UnitConfiguration.Retrieve(source,vault,"demo-unit",ct));
        Assert.Equal("demo-unit",feed.Settings.Unit);
        Assert.Equal(2,feed.CompetitorPrices.Length);
        Assert.All(feed.CompetitorPrices,p => Assert.Equal("ScanTrack",p.Source));
        Assert.Equal(5m,feed.CompetitorPrices[^1].List);
        var config = await UnitConfiguration.Read(source,"demo-unit",ct);
        var binding = config!["binding"]!.GetValue<string>();
        Assert.True(expected == await vault.ConnectorAsync("demo-unit",binding,ct));
        await using var delivered = source.CreateCommand("""
            SELECT EXISTS (SELECT FROM scantrack_receipt WHERE unit_code='demo-unit' AND binding=$1)
            """);
        delivered.Parameters.AddWithValue(binding);
        while (await delivered.ExecuteScalarAsync(ct) is not true) await Task.Delay(250,ct);
    }

    // @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections § Test Scenarios
    // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Test Scenarios
    [Then("ScanTrack is enabled and the new unit requires a separate grant")]
    public async Task Verify()
    {
        await editor.ReloadAsync();
        await editor.GetByLabel("Administer unit").SelectOptionAsync("demo-unit");
        await editor.GetByText("ScanTrack enabled", new() { Exact = false }).First.WaitForAsync();
        Assert.Equal(0, await editor.GetByLabel("Administer unit").Locator("option").Filter(new() { HasText = "snacks" }).CountAsync());
        await admin.GetByText("Reload grants").ClickAsync();
        await admin.GetByLabel("Business unit").SelectOptionAsync("snacks");
        await admin.GetByLabel("Group claim").FillAsync("local-forecast-admins");
        await admin.GetByLabel("Permission").SelectOptionAsync("control_plane_admin");
        await admin.GetByText("Grant access").ClickAsync();
        var entry = admin.GetByRole(AriaRole.Article).Filter(new() { HasText = "Control plane admin · snacks" });
        await entry.WaitForAsync();
        await editor.GetByText("Reload units").ClickAsync();
        await editor.GetByLabel("Administer unit").SelectOptionAsync("snacks");
        await editor.GetByRole(AriaRole.Heading, new() { Name = "Snacks" }).WaitForAsync();
        admin.Dialog += async (_, dialog) => await dialog.AcceptAsync();
        await entry.GetByText("Withdraw").ClickAsync();
        await entry.WaitForAsync(new() { State = WaitForSelectorState.Detached });
        await editor.GetByText("Reload units").ClickAsync();
        await editor.GetByText("Unit access withdrawn.").WaitForAsync();
        Assert.Equal(0, await editor.GetByText("Save unit change").CountAsync());
    }

    [AfterScenario]
    public async Task DisposeHost()
    {
        if (browser != null) await browser.CloseAsync();
        playwright?.Dispose();
        if (app != null) await app.DisposeAsync();
    }
}
