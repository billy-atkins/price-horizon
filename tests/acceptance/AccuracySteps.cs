using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;
using Aspire.Hosting.Testing;
using Microsoft.Playwright;
using Npgsql;
using Reqnroll;
using Xunit;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;

[Binding]
[Scope(Tag = "forecast-accuracy")]
public sealed class AccuracySteps
{
    private DistributedApplication? app;
    private NpgsqlDataSource db = null!;
    private IPlaywright? playwright;
    private IBrowser? browser;
    private IPage page = null!;
    private readonly string password = Guid.NewGuid().ToString("N");

    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Test Scenarios
    [Given("two deliveries share one forecast and only the first is confirmed")]
    public async Task Setup()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(5));
        var ct = timeout.Token;
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>([
            $"--Parameters:workload-secret={password}",$"--Parameters:bootstrap-db-password={password}",
            $"--Parameters:control-admin-password={password}", "--DcpPublisher:RandomizePorts=false",
            "--LocalPorts:Identity=24980","--LocalPorts:Model=24981"], ct);
        MockInterpreter.Install(builder);
        app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        foreach (var name in new[] { "identity", "web", "materialization", "query-service" })
            await app.ResourceNotifications.WaitForResourceHealthyAsync(name, ct);
        var host = app.GetEndpoint("publication-db", "tcp");
        db = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = host.Host,
            Port = host.Port,
            Username = "postgres",
            Password = password,
            Database = "pricehorizon"
        }.ConnectionString);
        await using var seed = db.CreateCommand("""
            INSERT INTO query_intake.committed_live_forecast(forecast_id,pinned_key,result)
            SELECT gen_random_uuid(), jsonb_build_object('Unit',code,'Brand','Snack','Competitor','A',
                'Basis',jsonb_build_object('Market','Central','Target','2025-05-01')),
                '{"Target":"2025-05-01","WindowStart":"2025-05-01","WindowEnd":"2025-06-01","Rationale":{"driver":"promotion"}}'
            FROM control_plane.business_unit;
            INSERT INTO query_intake.forecast_reference(forecast_id,publication_id,created_by_issuer,created_by_subject)
                SELECT forecast_id,gen_random_uuid(),'test','asker' FROM query_intake.committed_live_forecast WHERE pinned_key->>'Unit'='demo-unit';
            INSERT INTO query_intake.committed_live_forecast(forecast_id,pinned_key,result)
                SELECT gen_random_uuid(),jsonb_set(pinned_key,'{Basis,Market}','"West"'),result
                FROM query_intake.committed_live_forecast WHERE pinned_key->>'Unit'='demo-unit';
            INSERT INTO query_intake.delivered_answer(resource_id,effective_price_forecast_id,representation,created_by_issuer,created_by_subject)
                SELECT gen_random_uuid(),id,json_build_object('submittedQuestion',wording,'renderedNarrative','Saved figures',
                    'regions',(SELECT json_agg(json_build_object('forecastId',forecast_id)) FROM query_intake.committed_live_forecast
                               WHERE pinned_key->>'Unit'='demo-unit')),'test','asker'
                FROM query_intake.forecast_reference CROSS JOIN (VALUES ('First question'),('Second question')) x(wording);
            INSERT INTO query_intake.question_audit(issuer,subject,delivered_answer_id,business_unit_id,outcome,created_by_issuer,created_by_subject)
                SELECT 'test',CASE WHEN d.representation->>'submittedQuestion'='Second question' THEN 'Luis' ELSE 'Maya' END,
                    d.id,u.id,'answer_produced','local-installation','fixture-writer' FROM query_intake.delivered_answer d
                CROSS JOIN control_plane.business_unit u WHERE u.code='demo-unit';
            INSERT INTO query_intake.delivery_receipt(delivered_answer_id,created_by_issuer,created_by_subject)
                SELECT id,'test','asker' FROM query_intake.delivered_answer WHERE representation->>'submittedQuestion'='First question';
            INSERT INTO query_intake.delivery_receipt(delivered_answer_id,created_by_issuer,created_by_subject)
                SELECT id,'test','asker' FROM query_intake.delivered_answer WHERE representation->>'submittedQuestion'='First question'
                ON CONFLICT DO NOTHING;
            UPDATE query_intake.accuracy_history SET continuous_from=now()-interval '60 days' WHERE measure='questions';
            """);
        await seed.ExecuteNonQueryAsync(ct);
    }

    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Test Scenarios
    // @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility
    [When("a unit administrator checks the retained deliveries")]
    public async Task Inspect()
    {
        var web = new UriBuilder(app!.GetEndpoint("web", "http")) { Host = "localhost" }.Uri;
        playwright = await Playwright.CreateAsync();
        browser = await playwright.Chromium.LaunchAsync();
        page = await browser.NewPageAsync();
        await page.GotoAsync(web.AbsoluteUri);
        await page.GetByRole(AriaRole.Button, new() { Name = "Sign in" }).ClickAsync();
        await page.Locator("#username").FillAsync("local-control-admin");
        await page.Locator("#password").FillAsync(password);
        await page.Locator("#kc-login").ClickAsync();
        await page.GetByRole(AriaRole.Button, new() { Name = "Sign out" }).WaitForAsync();
        await page.GetByText("Forecast accuracy").ClickAsync();
        await page.GetByLabel("Business unit code").FillAsync("demo-unit");
        await page.GetByText("Open report").ClickAsync();
        await page.GetByText("Luis · Second question · Unconfirmed").First.ClickAsync();
        await page.Locator("article details[open]").GetByText("Saved figures", new() { Exact = true }).WaitForAsync();
        Assert.Equal(2, await page.GetByText("First question · Confirmed").CountAsync());
        Assert.Equal(2, await page.GetByText("2 prepared").CountAsync());
        Assert.Equal(2, await page.GetByText("1 confirmed").CountAsync());
        Assert.Contains("retained only", await page.Locator("article").First.InnerTextAsync());
        Assert.Contains("Complete", await page.Locator("article").First.InnerTextAsync());
    }

    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Continuing a report
    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Test Scenarios
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge
    // @app-spec specs/application/technical/identity-and-access.md § Platform admin access
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Initial comparison
    // @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Who sees which business units
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    [Then("late confirmation changes a fresh report and other units remain private")]
    public async Task Confirm()
    {
        await using var confirm = db.CreateCommand("""
            INSERT INTO query_intake.delivery_receipt(delivered_answer_id,created_by_issuer,created_by_subject)
                SELECT id,'test','asker' FROM query_intake.delivered_answer WHERE representation->>'submittedQuestion'='Second question';
            """);
        await confirm.ExecuteNonQueryAsync();
        await page.GetByText("Open report").ClickAsync();
        await page.GetByText("Second question · Confirmed").First.WaitForAsync();
        Assert.Equal(2, await page.GetByText("2 confirmed").CountAsync());
        await page.GetByLabel("Until (exclusive, UTC)").FillAsync(DateTime.UtcNow.AddDays(-1).ToString("yyyy-MM-dd"));
        await page.GetByText("Open report").ClickAsync();
        await page.GetByText("Zero does not establish no activity.").First.WaitForAsync();
        Assert.Equal(2, await page.GetByText("0 confirmed").CountAsync());
        var delayed = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        var resume = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
        await page.RouteAsync("**/accuracy-reports*", async route =>
        {
            var reply = await route.FetchAsync();
            delayed.SetResult();
            await resume.Task;
            await route.FulfillAsync(new() { Response = reply });
        }, new() { Times = 1 });
        await page.GetByText("Open report").ClickAsync();
        await delayed.Task.WaitAsync(TimeSpan.FromSeconds(10));
        await page.GetByText("Forecast accuracy").ClickAsync();
        await page.GetByLabel("Business unit code").WaitForAsync(new() { State = WaitForSelectorState.Hidden });
        resume.SetResult();
        await page.GetByText("Forecast accuracy").ClickAsync();
        await page.WaitForLoadStateAsync(LoadState.NetworkIdle);
        Assert.Equal("", await page.GetByLabel("Business unit code").InputValueAsync());
        Assert.Empty(await page.Locator("article").AllAsync());
        await page.GetByLabel("Business unit code").FillAsync("other-unit");
        await page.GetByText("Open report").ClickAsync();
        await page.GetByText("Report access denied.").WaitForAsync();
        Assert.Empty(await page.Locator("article").AllAsync());

        var token = "phs_" + Guid.NewGuid().ToString("N");
        await using var enable = db.CreateCommand("UPDATE control_plane.support_permission SET enabled=true");
        await enable.ExecuteNonQueryAsync();
        await using var session = db.CreateCommand("""
            INSERT INTO control_plane.support_session(digest,generation,issuer,subject,platform_grants,expires_at)
            SELECT $1,generation,'local','operator','{}',now()+interval '5 minutes' FROM control_plane.support_permission
            """);
        session.Parameters.AddWithValue(System.Security.Cryptography.SHA256.HashData(System.Text.Encoding.UTF8.GetBytes(token)));
        await session.ExecuteNonQueryAsync();
        using var http = new HttpClient { BaseAddress = app!.GetEndpoint("query-service", "http") };
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token);
        var invalid = await http.GetAsync("/accuracy-reports?limit=0");
        Assert.Equal(400, (int)invalid.StatusCode);
        Assert.Equal("limit", (await invalid.Content.ReadFromJsonAsync<JsonElement>()).GetProperty("errors")[0]
            .GetProperty("source").GetProperty("parameter").GetString());
        Assert.Equal(400, (int)(await http.GetAsync("/accuracy-reports?until=0001-01-01")).StatusCode);
        var capped = await http.GetFromJsonAsync<JsonElement>("/accuracy-reports?until=" + DateTime.UtcNow.AddDays(1).ToString("yyyy-MM-dd"));
        Assert.Equal(capped.GetProperty("snapshot").GetDateTime(), capped.GetProperty("until").GetDateTime());
        var first = await http.GetFromJsonAsync<JsonElement>("/accuracy-reports?limit=1");
        Assert.Equal(JsonValueKind.Null, first.GetProperty("data")[0].GetProperty("details").ValueKind);
        var next = first.GetProperty("links").GetProperty("next").GetString()!;
        Assert.Equal(400, (int)(await http.GetAsync(next.Replace("limit=1", "limit=2"))).StatusCode);
        await using var update = db.CreateCommand("""
            INSERT INTO accuracy_disposition SELECT forecast_id,now(),'unevaluable','Missing terms',null
            FROM query_intake.committed_live_forecast ON CONFLICT DO NOTHING
            """);
        await update.ExecuteNonQueryAsync();
        var second = await http.GetFromJsonAsync<JsonElement>(next);
        Assert.Equal("pending actuals", second.GetProperty("data")[0].GetProperty("state").GetString());
        await using var count = db.CreateCommand("SELECT count(*) FROM query_intake.accuracy_access WHERE subject='operator'");
        Assert.Equal(3L, await count.ExecuteScalarAsync());
        await using var purge = db.CreateCommand("""
            BEGIN;
            SET LOCAL pricehorizon.purge_cutoff='2026-05-15T00:00:00Z';
            DELETE FROM query_intake.delivery_receipt WHERE created_at<'2026-05-15';
            SELECT query_intake.record_purge_cutoff('2026-05-16');
            SELECT query_intake.record_purge_cutoff('2026-04-01');
            COMMIT;
            """);
        await purge.ExecuteNonQueryAsync();
        await using var boundaries = db.CreateCommand("SELECT count(*) FROM query_intake.accuracy_history WHERE purged_through='2026-05-16'");
        Assert.Equal(2L, await boundaries.ExecuteScalarAsync());
        Assert.Equal(410, (int)(await http.GetAsync(next)).StatusCode);
        await using var blockAudit = db.CreateCommand("REVOKE INSERT (issuer,subject,generation) ON query_intake.accuracy_access FROM intake_query");
        await blockAudit.ExecuteNonQueryAsync();
        var withheld = await http.GetAsync("/accuracy-reports");
        Assert.False(withheld.IsSuccessStatusCode);
        Assert.DoesNotContain("Snack", await withheld.Content.ReadAsStringAsync());
        await using var revoke = db.CreateCommand("UPDATE control_plane.support_permission SET enabled=false");
        await revoke.ExecuteNonQueryAsync();
        Assert.Equal(403, (int)(await http.GetAsync(next)).StatusCode);
        Assert.Equal(403, (int)(await http.GetAsync("/accuracy-reports?limit=0")).StatusCode);
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", "phs_unknown");
        Assert.Equal(401, (int)(await http.GetAsync("/accuracy-reports?limit=0")).StatusCode);
    }

    [AfterScenario]
    public async Task DisposeHost()
    {
        if (browser != null) await browser.CloseAsync();
        playwright?.Dispose();
        if (db != null) await db.DisposeAsync();
        if (app != null) await app.DisposeAsync();
    }
}
