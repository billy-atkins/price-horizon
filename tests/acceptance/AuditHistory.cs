using Aspire.Hosting;
using Aspire.Hosting.Testing;
using Microsoft.Playwright;
using Xunit;

public sealed class AuditHistory
{
    // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility
    // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
    // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Values in the change history
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
    [Fact]
    public async Task GrantHistoryPreservesFiltersAndDiscardsLateResults()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={password}", $"--Parameters:identity-admin-password={password}",
            $"--Parameters:control-admin-password={password}",
            $"--Parameters:query-person-password={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=23780", "--LocalPorts:Model=23781"], ct);
        MockInterpreter.Install(builder);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        foreach (var service in new[] { "identity", "web", "control-plane-service", "query-service" })
            await app.ResourceNotifications.WaitForResourceHealthyAsync(service, ct);
        var web = new UriBuilder(app.GetEndpoint("web", "http")) { Host = "localhost" }.Uri;
        using var playwright = await Playwright.CreateAsync();
        await using var browser = await playwright.Chromium.LaunchAsync();
        var admin = await browser.NewPageAsync();
        await admin.GotoAsync(new Uri(web, "administration").AbsoluteUri);
        await admin.GetByRole(AriaRole.Button, new() { Name = "Sign in to administration" }).ClickAsync();
        await admin.Locator("#username").FillAsync("local-identity-admin");
        await admin.Locator("#password").FillAsync(password);
        await admin.Locator("#kc-login").ClickAsync();
        var mapping = admin.GetByRole(AriaRole.Article).Filter(new() { HasText = "local-forecast-readers" });
        await mapping.GetByText("Edit").ClickAsync();
        await admin.GetByLabel("Business unit").SelectOptionAsync("demo-unit");
        await admin.GetByText("Save correction").ClickAsync();
        await mapping.GetByText("Query user · demo-unit").WaitForAsync();
        var history = admin.GetByRole(AriaRole.Region, new() { Name = "Audit history" });
        await history.GetByLabel("Setting", new() { Exact = true }).FillAsync("IdP claim mapping");
        await history.GetByText("Search history").ClickAsync();
        await history.GetByRole(AriaRole.Button, new() { Name = "configuration_changed" }).First.ClickAsync();
        await history.GetByText("Event details").WaitForAsync();
        Assert.Equal("IdP claim mapping", await history.GetByLabel("Setting", new() { Exact = true }).InputValueAsync());
        await history.GetByText("Close details").ClickAsync();
        await history.GetByLabel("Setting", new() { Exact = true }).FillAsync("unknown setting");
        await history.GetByText("Search history").ClickAsync();
        await history.GetByText("No matching activity.").WaitForAsync();
        var delivered = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        var started = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        var resume = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        await admin.RouteAsync("**/history?setting=IdP*", async route =>
        {
            var response = await route.FetchAsync();
            started.TrySetResult();
            await resume.Task.WaitAsync(ct);
            await route.FulfillAsync(new() { Response = response });
            delivered.TrySetResult();
        });
        var setting = history.GetByLabel("Setting", new() { Exact = true });
        await setting.FillAsync("IdP claim mapping");
        await history.GetByText("Search history").ClickAsync();
        await started.Task.WaitAsync(TimeSpan.FromSeconds(15), ct);
        await setting.FillAsync("unknown setting");
        await history.GetByText("Search history").ClickAsync();
        await history.GetByText("No matching activity.").WaitForAsync();
        resume.SetResult();
        await delivered.Task.WaitAsync(TimeSpan.FromSeconds(15), ct);
        await history.GetByText("No matching activity.").WaitForAsync();
        Assert.Empty(await history.GetByRole(AriaRole.Listitem).AllAsync());
    }
}
