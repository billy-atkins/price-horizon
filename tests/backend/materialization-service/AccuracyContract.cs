using Aspire.Hosting.Testing;
using Npgsql;
using PriceHorizon.Materialization;
using System.Text.Json;
using Xunit;

public sealed class AccuracyContract
{
    // @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Reading the verdict
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check
    [Fact]
    [Trait("Category", "hosted-contract")]
    public async Task EachCutoffUsesOnlyTheFirstCompleteMatchingVintage()
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromMinutes(4));
        var ct = timeout.Token;
        var password = Guid.NewGuid().ToString("N");
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<ForecastAppHost>(
            [$"--Parameters:workload-secret={Guid.NewGuid():N}", $"--Parameters:publication-db-password={password}",
             $"--Parameters:materialization-secret={Guid.NewGuid():N}", $"--Parameters:bootstrap-db-password={Guid.NewGuid():N}",
             "--LocalPorts:Identity=19580", "--LocalPorts:Model=19581"], ct);
        await using var app = await builder.BuildAsync(ct);
        await app.StartAsync(ct);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("materialization", ct);
        var endpoint = app.GetEndpoint("publication-db", "tcp");
        await using var db = NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
        {
            Host = endpoint.Host,
            Port = endpoint.Port,
            Username = "materialization",
            Password = password,
            Database = "pricehorizon"
        }.ConnectionString);
        var worker = new AccuracyWorker(db);
        var day = DateTime.UtcNow.Date;
        await using var seed = db.CreateCommand("""
            INSERT INTO publication_unit(unit_code,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                VALUES ('test','test','test','test','test');
            INSERT INTO forecast_publication(resource_id,unit_id,manifest,published,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                SELECT gen_random_uuid(),id,
                  '{"grid":{"Competitor":"A","Brand":"B","Market":"US","Evidence":{"Calendar":"calendar-day","Currency":"USD","PriceBasis":"effective-price-per-unit"}}}',
                  published,'test','test','test','test' FROM publication_unit CROSS JOIN (VALUES (true),(false)) s(published)
                WHERE unit_code='test';
            INSERT INTO forecast_bundle(publication_id,competitor,brand,market,computed_via,horizon,result,created_by_issuer,created_by_subject)
                SELECT id,'A','B','US','batch',h,
                  jsonb_build_object('WindowStart','2025-02-01','WindowEnd','2025-02-02','Target','2025-02-01',
                    'StartingPrice',base,'Move',2,'DeadZone',0.1,'Direction','increase','Lower',lo,'Upper',hi),
                  'test','test' FROM forecast_publication CROSS JOIN
                    (VALUES (1,10,1,2),(3,10,0,1),(6,10,2,3),(12,0,1,2)) f(h,base,lo,hi)
                WHERE created_by_subject='test';
            """);
        await seed.ExecuteNonQueryAsync(ct);
        object Period(bool complete, decimal price, string currency = "USD") => new
        {
            vintage_id = Guid.NewGuid(),
            unit_id = "test",
            competitor = "A",
            brand = "B",
            market = "US",
            currency,
            physical_unit = "unit",
            price_basis = "effective-price-per-unit",
            calendar = "calendar-day",
            starts = "2025-02-01",
            ends = "2025-02-02",
            complete,
            list_price = price,
            promotion = 1,
            rebate = 1,
            surcharge = 1,
            sources = new[] { "synthetic" }
        };
        await worker.Import(JsonSerializer.SerializeToElement(new[] { Period(false, 100), Period(true, 100, "EUR") }), ct);
        await worker.CatchUp(day.AddDays(1), ct);
        await using var pending = db.CreateCommand("SELECT count(*) FROM accuracy_disposition WHERE state='pending actuals'");
        Assert.Equal(4L, await pending.ExecuteScalarAsync(ct));
        await worker.Import(JsonSerializer.SerializeToElement(new[] { Period(true, 12) }), ct);
        await Task.WhenAll(worker.CatchUp(day.AddDays(3), ct), worker.CatchUp(day.AddDays(3), ct));
        await worker.Import(JsonSerializer.SerializeToElement(new[] { Period(true, 99) }), ct);
        await worker.CatchUp(day.AddDays(4), ct);
        await using var query = db.CreateCommand("""
            SELECT horizon,verdict,coalesce(o.signed_error,d.signed_error),o.cutoff,o.observed_price
            FROM published_forecasts f LEFT JOIN accuracy_outcome o USING(forecast_id)
            LEFT JOIN accuracy_disposition d USING(forecast_id) WHERE unit_id='test' ORDER BY horizon
            """);
        await using (var rows = await query.ExecuteReaderAsync(ct))
        {
            foreach (var expected in new string?[] { "Right", "Right", "Right direction", null })
            {
                Assert.True(await rows.ReadAsync(ct));
                Assert.Equal(expected, rows.IsDBNull(1) ? null : rows.GetString(1));
                Assert.Equal(expected == null ? -9m : 1m, rows.GetDecimal(2));
                if (expected != null)
                {
                    Assert.Equal(day.AddDays(2), rows.GetDateTime(3));
                    Assert.Equal(11m, rows.GetDecimal(4));
                }
            }
            Assert.False(await rows.ReadAsync(ct));
        }
        await using var extra = db.CreateCommand("""
            INSERT INTO forecast_publication(resource_id,unit_id,manifest,published,created_by_issuer,created_by_subject,updated_by_issuer,updated_by_subject)
                SELECT gen_random_uuid(),unit_id,manifest,true,'test','extra','test','extra'
                FROM forecast_publication WHERE created_by_subject='test' AND published;
            INSERT INTO forecast_bundle(publication_id,competitor,brand,market,computed_via,horizon,result,created_by_issuer,created_by_subject)
                SELECT id,'A','B','US','batch',h,
                  jsonb_build_object('WindowStart','2025-02-01','WindowEnd','2025-02-02','Target','2025-02-01',
                    'StartingPrice',base,'Move',2,'DeadZone',0.1,'Direction','increase','Lower',lo,'Upper',hi),
                  'test','extra' FROM forecast_publication CROSS JOIN
                    (VALUES (1,11,1,2),(3,0,10,12)) f(h,base,lo,hi)
                WHERE created_by_subject='extra';
            """);
        await extra.ExecuteNonQueryAsync(ct);
        // A refresh after the nightly pass must run at its own cutoff before the next night.
        await worker.CatchUp(DateTime.UtcNow, ct);
        await using var verify = db.CreateCommand("""
            SELECT count(*) FROM accuracy_outcome JOIN published_forecasts f USING(forecast_id)
            JOIN forecast_publication p ON p.resource_id=f.publication_id
            WHERE f.created_by_subject='extra' AND observed_price=11 AND cutoff=p.created_at AND
                ((horizon=1 AND verdict='Wrong' AND signed_error=2)
                 OR (horizon=3 AND verdict='Right' AND signed_error=-9))
            """);
        Assert.Equal(2L, await verify.ExecuteScalarAsync(ct));
    }
}
