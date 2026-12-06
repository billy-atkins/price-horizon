using System.Diagnostics;
using System.Text.Json;
using Microsoft.Playwright;
using Xunit;

public sealed class SimulationViewTests
{
    // @app-spec specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business § Test Scenarios
    [Fact]
    [Trait("Category", "simulate")]
    public async Task AnalystCanInspectTheSelectedMembersGrowthAndConfidence()
    {
        var root = new DirectoryInfo(AppContext.BaseDirectory);
        while (root is not null && !File.Exists(Path.Combine(root.FullName, "backend", "PriceHorizon.slnx"))) root = root.Parent;
        Assert.NotNull(root);
        var info = new ProcessStartInfo("node") { WorkingDirectory = root.FullName,
            RedirectStandardOutput = true, RedirectStandardError = true, UseShellExecute = false, CreateNoWindow = true };
        info.ArgumentList.Add("tests/frontend/web/build-simulation-harness.mjs");
        using var bundle = Process.Start(info)!;
        var code = bundle.StandardOutput.ReadToEndAsync(TestContext.Current.CancellationToken);
        var errors = bundle.StandardError.ReadToEndAsync(TestContext.Current.CancellationToken);
        await bundle.WaitForExitAsync(TestContext.Current.CancellationToken);
        Assert.True(bundle.ExitCode == 0, await errors);
        using var playwright = await Playwright.CreateAsync();
        await using var browser = await playwright.Chromium.LaunchAsync();
        var page = await browser.NewPageAsync();
        await page.SetContentAsync("<main id='root'></main>");
        await page.AddScriptTagAsync(new() { Content = await code });
        var fixture = Path.Combine(AppContext.BaseDirectory, "first-publication.json");
        async Task Render(bool calibrated, bool preciseMargins = false)
        {
            var result = await SimulationExample.Run(fixture, calibrated, preciseMargins: preciseMargins);
            await page.EvaluateAsync("json => simulationHarness.render(json)",
                JsonSerializer.Serialize(result, new JsonSerializerOptions(JsonSerializerDefaults.Web)));
        }
        await Render(true);
        var comparison = page.GetByRole(AriaRole.Table, new() { Name = "Projected outcomes by pricing option" });
        await Assertions.Expect(comparison.GetByRole(AriaRole.Row, new() { Name = "Revenue 1080 USD 1080 USD" })).ToBeVisibleAsync();
        await Assertions.Expect(page.GetByText("Both choices have equal projected results.")).ToBeVisibleAsync();
        await page.Locator("summary:text-is('Hold / Match / Close the Gap')").ClickAsync();
        await page.GetByText("Match (Match)", new() { Exact = true }).ClickAsync();
        var member = page.Locator("details").Filter(new() { Has = page.Locator("summary:text-is('Match (Match)')") }).Last;
        await Assertions.Expect(member.GetByText("At 9 USD per unit", new() { Exact = false })).ToContainTextAsync("yielding 1080 USD in revenue");
        await member.GetByText("Category growth · 20 percent", new() { Exact = true }).ClickAsync();
        await Assertions.Expect(member.GetByText("priorYearVolume · 500 units",new() {Exact=false})).ToContainTextAsync("demo-category-archive/2025-11-final");
        await Assertions.Expect(member.GetByText("category_units · 600 units", new() {Exact=false})).ToBeVisibleAsync();
        var growth = member.Locator("details").Filter(new() { Has = page.Locator("summary:text-is('Category growth · 20 percent')") });
        foreach (var version in new[] { "volume/v1", "share-response/v1" })
            await Assertions.Expect(growth.GetByRole(AriaRole.Heading, new() { Name = version, Exact = true })).ToBeVisibleAsync();
        await Assertions.Expect(growth.GetByText("\"volume\": 120", new() { Exact = false })).ToBeVisibleAsync();
        await Assertions.Expect(growth.GetByText("\"volumeShare\": 0.2", new() { Exact = false })).ToBeVisibleAsync();
        await member.GetByText("Simulation confidence · 0.7",new(){Exact=true}).ClickAsync();
        await Assertions.Expect(member.GetByText("Capped by forecast confidence · 0.7")).ToBeVisibleAsync();
        await Assertions.Expect(member.GetByText("Limiting freshness ·",new(){Exact=false})).ToContainTextAsync("volume/v1");
        await Render(false);
        await Assertions.Expect(member.GetByText("margin/v1 · missing or invalid calibration")).ToBeVisibleAsync();
        await Assertions.Expect(member.GetByText("Revenue · 1080 USD")).ToBeVisibleAsync();
        await Render(true, preciseMargins: true);
        await Assertions.Expect(comparison.GetByRole(AriaRole.Row, new() { Name = "Margin Varies by member 3.0000000000000001 USD/unit" })).ToBeVisibleAsync();
        await Assertions.Expect(page.GetByText("Both choices have equal projected results.")).ToHaveCountAsync(0);
        await member.GetByText("Margin · 3.0000000000000002 USD/unit", new() { Exact = true }).ClickAsync();
        await Assertions.Expect(member.GetByText("\"unitMargin\": 3.0000000000000002", new() { Exact = false })).ToBeVisibleAsync();
    }
}
