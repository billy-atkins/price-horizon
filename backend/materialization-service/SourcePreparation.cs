using System.Text.Json;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.Materialization;

// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
public sealed record SourcePrice(string Source, string Record, string Geography, string Level, string Currency,
    string Period, decimal List, decimal Promotion, decimal Rebate, decimal Surcharge, DateOnly ObservedOn, string? ProductId = null);
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
public sealed record Geography(string Source, string Code, string Level, string Market, string? Currency, string? Parent = null);
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
public sealed record Exchange(string From, string To, decimal Rate, string Vintage);
// @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
public sealed record SourceBatch(ForecastGrid Settings, Product CompetitorProduct, Product[] Catalog, decimal Threshold,
    Geography[] Geographies, Exchange[] Rates, SourcePrice[] CompetitorPrices, SourcePrice? BrandPrice, Document[] Documents, string[]? BrandCodes = null, string[]? CompetitorCodes = null);
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
public sealed record LocalPrice(string Key, string Period, decimal List, decimal Promotion, decimal Rebate, decimal Surcharge,
    string Currency, decimal Rate, DateOnly ObservedOn);

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
// @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
// @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
// @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
public sealed class SourcePreparation(NpgsqlDataSource database, SourceModels models)
{
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
    public async Task<PublicationInput?> PrepareUnit(SourceBatch[] batches, CancellationToken ct)
    {
        if (batches.Length == 0 || batches.Select(b => b.Settings.Unit).Distinct().Count() != 1)
            throw new InvalidDataException("Expected one complete unit.");
        var decisions = await Decisions(batches[0].Settings.Unit, ct);
        var grids = new List<ForecastGrid>();
        foreach (var batch in batches)
            if (await Prepare(batch, ct) is { } prepared) grids.AddRange(prepared.Grids);
        if (grids.Count != batches.Length) return null;
        var input = new PublicationInput(grids.ToArray());
        var unit = input.Validate().Unit;
        await using var check = database.CreateCommand("""
            SELECT EXISTS (SELECT member->>'Competitor',member->>'Brand',member->>'Market'
                FROM current_forecast_publications,
                    LATERAL jsonb_array_elements(coalesce(manifest->'grids',jsonb_build_array(manifest->'grid'))) member
                WHERE unit_id=$1
                EXCEPT SELECT g->>'Competitor',g->>'Brand',g->>'Market' FROM jsonb_array_elements($2::jsonb) g)
            """);
        check.Parameters.AddWithValue(unit);
        check.Parameters.AddWithValue(JsonSerializer.Serialize(grids));
        if (await check.ExecuteScalarAsync(ct) is true)
            throw new InvalidDataException("Refresh omits a published member or market. Supply the complete unit.");
        if (await Decisions(unit, ct) != decisions) throw new InvalidDataException("Review changed during preparation.");
        await using var retain = database.CreateCommand("""
            INSERT INTO retained_delivery(unit_code,grids,batches,decisions)
            SELECT $1,$2::jsonb,$3::jsonb,$4::jsonb WHERE NOT EXISTS (
                SELECT FROM retained_delivery WHERE unit_code=$1 AND grids=$2::jsonb AND batches=$3::jsonb AND decisions=$4::jsonb)
            """);
        retain.Parameters.AddWithValue(unit);
        retain.Parameters.AddWithValue(JsonSerializer.Serialize(grids));
        retain.Parameters.AddWithValue(JsonSerializer.Serialize(batches));
        retain.Parameters.AddWithValue(decisions);
        await retain.ExecuteNonQueryAsync(ct);
        return input;
    }

    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    private async Task<string> Decisions(string unit, CancellationToken ct)
    {
        await using var cmd = database.CreateCommand("""
            SELECT jsonb_build_array(
                (SELECT jsonb_agg(id ORDER BY id) FROM source_review WHERE unit_code=$1 AND state IN ('resolved','dismissed')),
                (SELECT jsonb_agg(id ORDER BY id) FROM source_mapping WHERE unit_code=$1))::text
            """);
        cmd.Parameters.AddWithValue(unit);
        return (string)(await cmd.ExecuteScalarAsync(ct))!;
    }

    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization
    public async Task<PublicationInput> Reconcile(PublicationInput input, CancellationToken ct)
    {
        var unit = input.Validate().Unit;
        await using var find = database.CreateCommand("""
            SELECT batches,decisions::text FROM retained_delivery
            WHERE unit_code=$1 AND grids=$2::jsonb ORDER BY id DESC LIMIT 1
            """);
        find.Parameters.AddWithValue(unit);
        find.Parameters.AddWithValue(JsonSerializer.Serialize(input.Grids));
        await using var row = await find.ExecuteReaderAsync(ct);
        if (!await row.ReadAsync(ct)) return input;
        var batches = row.GetString(0);
        var decisions = row.GetString(1);
        await row.CloseAsync();
        if (await Decisions(unit, ct) == decisions) return input;
        var prepared = await PrepareUnit(JsonSerializer.Deserialize<SourceBatch[]>(batches)!, ct)
            ?? throw new InvalidDataException("The corrected delivery is incomplete.");
        return input with { Grids = prepared.Grids };
    }

    private static string Key(params string[] values) => JsonSerializer.Serialize(values);

    private static NpgsqlCommand Command(NpgsqlConnection db, string sql, params object[] values)
    {
        var cmd = db.CreateCommand();
        cmd.CommandText = sql;
        foreach (var v in values) cmd.Parameters.AddWithValue(v);
        return cmd;
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
    public Task<PublicationInput?> Prepare(SourceBatch batch, CancellationToken ct) =>
        OperationalSignal.Measure("materialization", "source-preparation", Guid.NewGuid().ToString(), batch.Settings.Unit,
            () => PrepareCore(batch, ct));

    // @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
    // @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
    private async Task<PublicationInput?> PrepareCore(SourceBatch batch, CancellationToken ct)
    {
        var grid = batch.Settings;
        var unit = grid.Unit;
        var e = grid.Evidence;
        var product = batch.CompetitorProduct;
        if (batch.Threshold is < 0 or > 1 || batch.Catalog.Select(p => p.Id).Distinct().Count() != batch.Catalog.Length)
            throw new InvalidDataException("Invalid catalog or threshold.");
        await using var db = await database.OpenConnectionAsync(ct);
        await using var tx = await db.BeginTransactionAsync(ct);
        await using var guard = Command(db, "SELECT pg_advisory_xact_lock(hashtextextended($1, 801)) FROM query_intake.source_units WHERE code=$1", unit);
        await using (var rows = await guard.ExecuteReaderAsync(ct))
            if (!await rows.ReadAsync(ct)) throw new InvalidDataException("Unknown unit.");

        async Task<string?> Existing(string kind, string key)
        {
            await using var read = Command(db,
                "SELECT payload::text FROM source_record WHERE unit_code=$1 AND kind=$2 AND evidence_key=$3", unit, kind, key);
            return (string?)await read.ExecuteScalarAsync(ct);
        }
        async Task Record(string kind, string key, object value)
        {
            await using var save = Command(db, """
                INSERT INTO source_record(unit_code, kind, evidence_key, payload) VALUES ($1,$2,$3,$4::jsonb)
                ON CONFLICT DO NOTHING
                """, unit, kind, key, JsonSerializer.Serialize(value));
            if (await save.ExecuteNonQueryAsync(ct) == 1) return;
            await using var same = Command(db, """
                SELECT payload=$4::jsonb FROM source_record WHERE unit_code=$1 AND kind=$2 AND evidence_key=$3
                """, unit, kind, key, JsonSerializer.Serialize(value));
            if (await same.ExecuteScalarAsync(ct) is not true)
                throw new InvalidDataException("Conflicting source evidence. Supply a new vintage or revision.");
        }

        async Task<string?> Review(string kind, string key, object details, bool flag, string? fallback)
        {
            if (flag)
            {
                await using var insert = Command(db, """
                    INSERT INTO source_review(unit_code,kind,evidence_key,evidence) VALUES ($1,$2,$3,$4::jsonb)
                    ON CONFLICT DO NOTHING
                    """, unit, kind, key, JsonSerializer.Serialize(details));
                await insert.ExecuteNonQueryAsync(ct);
            }
            await using var get = Command(db, """
                SELECT state,decision->>'target' FROM source_review WHERE unit_code=$1 AND kind=$2 AND evidence_key=$3
                """, unit, kind, key);
            await using var row = await get.ExecuteReaderAsync(ct);
            if (!await row.ReadAsync(ct)) return fallback;
            return row.GetString(0) == "resolved" ? row.GetString(1) : null;
        }

        if (batch.CompetitorPrices.Length == 0 || batch.CompetitorPrices.Select(p => p.Source).Distinct().Count() != 1)
            throw new InvalidDataException("A batch needs a single competitor feed.");
        if (batch.CompetitorPrices.Any(p => p.ProductId != null && p.ProductId != product.Id))
            throw new InvalidDataException("Competitor price belongs to another product.");
        var key = Key(batch.CompetitorPrices[0].Source, product.Id, e.Vintage);
        var previous = await Existing("match", key);
        var match = previous == null ? await models.Match(product, batch.Catalog, ct)
            : JsonSerializer.Deserialize<ProductCandidate>(previous);
        await Record("catalog", key, new { product, batch.Catalog, batch.Threshold });
        await Record("match", key, (object?)match ?? JsonSerializer.SerializeToElement<object?>(null));
        var flagged = match != null && match.Confidence < batch.Threshold;
        var own = await Review("product", key, new { product, batch.Catalog, batch.Threshold, candidate = match, targets = batch.Catalog.Select(p => p.Id) },
            flagged, match?.Id);
        var position = new ComparableMatch(own, product.Id, grid.Market,
            own != null ? "accepted" : flagged ? "flagged" : "whitespace");

        // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
        string CurrencyFor(string target)
        {
            string? currency = null;
            var seen = new HashSet<string>();
            var market = target;
            while (currency == null)
            {
                if (market == null || !seen.Add(market))
                    throw new InvalidDataException("No resolved currency in geography hierarchy.");
                var region = batch.Geographies.Where(g => g.Market == market)
                    .Select(g => (g.Currency, g.Parent)).Distinct().Single();
                currency = region.Currency;
                market = region.Parent;
            }
            return currency;
        }

        // @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration
        // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation
        // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
        // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review
        async Task<LocalPrice?> Normalize(SourcePrice price)
        {
            var id = Key(price.Source, price.Geography, price.Record, e.Vintage);
            await Record("raw", id, price);
            var lookup = Key(price.Source, price.Geography);
            var choices = batch.Geographies.Where(g => g.Level == price.Level && g.Source == price.Source).ToArray();
            var mapped = choices.Where(g => g.Code == price.Geography || g.Market == price.Geography)
                .Select(g => g.Market).Distinct().ToArray();
            var target = mapped.Length == 1 ? mapped[0] : null;
            var canonicalCode = batch.Geographies.Any(g => g.Market == price.Geography);
            if (canonicalCode && target != price.Geography) target = null;
            // Reference data stays under Control Plane authority. Retain the
            // observed lookup and governed catalog only as conflict evidence.
            await Record("geography-evidence", id, new
            {
                lookup, target, canonical = batch.Geographies.Select(g => g.Market).Distinct().Order().ToArray()
            });
            await using var registered = Command(db, "SELECT market FROM source_mapping WHERE unit_code=$1 AND lookup=$2", unit, lookup);
            var correction = (string?)await registered.ExecuteScalarAsync(ct);
            if (target != null && correction != null && correction != target)
                throw new InvalidDataException("Conflicting source geography.");
            var canonical = choices.Select(g => g.Market).Distinct().ToArray();
            var possible = canonicalCode ? canonical.Where(x => x == price.Geography).ToArray() : canonical;
            if (!possible.Contains(correction)) correction = null;
            target = await Review("geography", id, new { lookup, targets = possible, price },
                target == null && correction == null, correction ?? target);
            if (target == null || target != grid.Market || !possible.Contains(target)) return null;
            var currency = CurrencyFor(target);
            if (currency != e.Currency) throw new InvalidDataException("Publication currency mismatch.");
            var rate = price.Currency == currency ? 1m : batch.Rates.SingleOrDefault(x =>
                x.Vintage == e.Vintage && x.From == price.Currency && x.To == currency)?.Rate;
            if (rate is not > 0) throw new InvalidDataException("Missing positive vintage exchange rate.");
            await Record("rate", Key(e.Vintage, price.Currency, currency), rate.Value);
            if (price.ObservedOn == default || price.ObservedOn > e.Origin ||
                price.ObservedOn.ToString("yyyy-MM", System.Globalization.CultureInfo.InvariantCulture) != price.Period)
                throw new InvalidDataException("Source observation date is missing or outside its reported period.");
            var normalized = new LocalPrice(id, price.Period, price.List * rate.Value, price.Promotion * rate.Value,
                price.Rebate * rate.Value, price.Surcharge * rate.Value, currency, rate.Value, price.ObservedOn);
            await Record("normalized", id, new { target, normalized });
            return normalized;
        }

        var prices = new List<LocalPrice>();
        foreach (var row in batch.CompetitorPrices.OrderBy(p => p.Period, StringComparer.Ordinal))
            if (await Normalize(row) is { } normalized && !prices.Contains(normalized)) prices.Add(normalized);
        var brand = own != null && batch.BrandPrice is { } offer && offer.ProductId == own && offer.ObservedOn == e.Origin &&
            offer.Period == e.Origin.ToString("yyyy-MM", System.Globalization.CultureInfo.InvariantCulture)
            ? await Normalize(offer) : null;
        var brands = batch.BrandCodes ?? [grid.Brand];
        if (!brands.Contains(grid.Brand)) throw new InvalidDataException("Unknown grid brand.");
        var competitors = batch.CompetitorCodes ?? [grid.Competitor];
        var markets = batch.Geographies.Select(g => g.Market).Distinct().Order().ToArray();
        var signals = new Dictionary<string,JsonElement>();
        bool Covers(DriverSignal signal) => signal.Market == grid.Market &&
            (signal.EntityType == "Business Unit" ? signal.Entity == unit : signal.Entity == grid.Competitor) &&
            (signal.PortfolioWide || signal.Brands.Contains(grid.Brand));
        var pending = new Queue<(Document Document, Extraction Extraction, int Index)>();
        var processed = new HashSet<string>();
        foreach (var doc in batch.Documents)
        {
            if (doc.Path is not ("filing" or "licensed" or "analyst")) throw new InvalidDataException("Unknown ingestion path.");
            await Record("document", doc.Revision, doc);
            var stored = await Existing("extraction", doc.Revision);
            var extraction = stored == null ? await models.Extract(doc, [.. competitors, unit], markets, ct) :
                JsonSerializer.Deserialize<Extraction>(stored)!;
            await Record("extraction", doc.Revision, extraction);
            for (int index = 0; index < extraction.Events.Length; index++)
                pending.Enqueue((doc, extraction, index));
        }
        while (pending.TryDequeue(out var item))
        {
            var (doc, extraction, i) = item;
            var fact = extraction.Events[i];
            var reference = Key(doc.Revision, i.ToString(System.Globalization.CultureInfo.InvariantCulture));
            if (!processed.Add(reference)) continue;
            var currency = fact.Geography != null && markets.Contains(fact.Geography)
                ? CurrencyFor(fact.Geography) : null;
            decimal? exchange = null;
            if (currency != null && fact.SourceUnit is { Length: > 4 } reported && reported[3] == '/'
                && reported[..3] != currency && reported[..3].All(char.IsAsciiLetterUpper))
            {
                var from = reported[..3];
                exchange = batch.Rates.SingleOrDefault(x =>
                    x.Vintage == e.Vintage && x.From == from && x.To == currency)?.Rate;
                if (exchange is > 0) await Record("rate", Key(e.Vintage, from, currency), exchange.Value);
            }
            var signal = Qualify(doc, fact, currency, exchange, grid, reference, extraction, brands, competitors, markets);
            var confirmable = signal == null && fact.Ambiguous
                ? Qualify(doc, fact with { Ambiguous = false }, currency, exchange, grid, reference, extraction, brands, competitors, markets) : null;
            var disposition = await Review("extraction", reference,
                new { doc.Revision, fact, Competitor = fact.Entity ?? grid.Competitor,
                    Market = fact.Geography ?? grid.Market, grid.Brand, currency, brands, competitors, markets, confirmable = confirmable != null },
                signal == null, reference);
            if (disposition == null) continue;
            if (disposition == "confirm") signal = confirmable ?? signal;
            else if (disposition.StartsWith("note:", StringComparison.Ordinal))
            {
                await using var origin = Command(db, """
                    SELECT resource_id, (updated_at AT TIME ZONE 'UTC')::date FROM source_review
                    WHERE unit_code=$1 AND kind='extraction' AND evidence_key=$2
                    """, unit, reference);
                await using var row = await origin.ExecuteReaderAsync(ct);
                await row.ReadAsync(ct);
                var revision = "analyst-note-" + row.GetGuid(0).ToString("N");
                var date = row.GetFieldValue<DateOnly>(1);
                await row.CloseAsync();
                var note = AnalystNote(disposition, fact, currency, unit, revision, date, brands, competitors, markets);
                if (note == null) continue;
                (doc, extraction, signal) = note.Value;
                fact = extraction.Events[0];
                reference = Key(revision, "0");
                await Record("document", revision, doc);
                await Record("extraction", revision, extraction);
            }
            else if (disposition != reference)
            {
                // The reviewed reference pins an event. Reapply this vintage's conversion,
                // even when the cited document was not in the incoming batch.
                var keyParts = JsonSerializer.Deserialize<string[]>(disposition)!;
                var revision = keyParts[0];
                var index = int.Parse(keyParts[1], System.Globalization.CultureInfo.InvariantCulture);
                if (await Existing("document", revision) is string original &&
                    await Existing("extraction", revision) is string parsed)
                    pending.Enqueue((JsonSerializer.Deserialize<Document>(original)!,
                        JsonSerializer.Deserialize<Extraction>(parsed)!, index));
                continue;
            }
            if (signal == null) continue;
            // The document event and its vector survive replay. Each grid pins its own monetary basis.
            if (Covers(signal)) signals[reference] = JsonSerializer.SerializeToElement(signal);
            await using var known = Command(db, "SELECT 1 FROM source_signal WHERE unit_code=$1 AND reference=$2", unit, reference);
            if (await known.ExecuteScalarAsync(ct) != null) continue;
            var vector = await models.Embed(fact.Quote, ct);
            await using var save = Command(db, """
                INSERT INTO source_signal(unit_code,reference,payload,chunk,embedding,embedding_model)
                VALUES ($1,$2,$3::jsonb,$4,$5::vector,$6)
                """, unit, reference, JsonSerializer.Serialize(signal), fact.Quote, JsonSerializer.Serialize(vector), models.Embedding);
            await save.ExecuteNonQueryAsync(ct);
        }

        PublicationInput? result = null;
        if (prices.Count != 0 && prices[^1].Period == batch.CompetitorPrices.Max(x => x.Period))
        {
            var latest = prices.Last();
            if (prices.GroupBy(p => p.Period).Any(g => g.Count() > 1))
                throw new InvalidDataException("Ambiguous competitor price period.");
            var lineage = new { key, prices, brand };
            var series = Convert.ToHexString(System.Security.Cryptography.SHA256.HashData(
                JsonSerializer.SerializeToUtf8Bytes(lineage)));
            await Record("price-series", series, lineage);
            var source = Key(latest.Key, series);
            var prepared = grid with
            {
                PositionMatch = position,
                OwnBrandOrigin = brand == null || own == null ? null : new(own, grid.Market, e.Origin, e.Currency, e.PriceBasis,
                    brand.List - brand.Promotion - brand.Rebate + brand.Surcharge, brand.Key),
                Evidence = e with
                {
                    StartingPrice = latest.List - latest.Promotion - latest.Rebate + latest.Surcharge,
                    ListPrices = prices.Select(p => new Observation(p.Period, p.List)).ToArray(),
                    Promotions = prices.Select(p => new Observation(p.Period, p.Promotion)).ToArray(),
                    Rebate = latest.Rebate, Surcharge = latest.Surcharge,
                    RebateSource = source, SurchargeSource = source, RebateObservedOn = latest.ObservedOn, SurchargeObservedOn = latest.ObservedOn,
                    Signals = signals.OrderBy(x => x.Key, StringComparer.Ordinal).Select(x => x.Value).ToArray()
                }
            };
            await using var save = Command(db, """
                INSERT INTO prepared_grid(unit_code, grid, lineage)
                SELECT $1,$2::jsonb,$3::jsonb WHERE NOT EXISTS
                    (SELECT FROM prepared_grid WHERE unit_code=$1 AND grid=$2::jsonb)
                """, unit, JsonSerializer.Serialize(prepared), JsonSerializer.Serialize(lineage));
            await save.ExecuteNonQueryAsync(ct);
            result = new([prepared]);
            result.Validate();
        }
        await tx.CommitAsync(ct);
        return result;
    }

    // @app-spec specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    // @app-spec specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
    private static DriverSignal? Qualify(Document doc, ExtractedEvent fact, string? currency, decimal? exchange, ForecastGrid grid,
        string reference, Extraction extraction, string[] brands, string[] competitors, string[] markets) =>
        Qualify(doc, fact, currency, exchange, grid.Unit, grid.Evidence.Vintage, reference, extraction, brands, competitors, markets);

    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    public static (Document, Extraction, DriverSignal)? AnalystNote(string target, ExtractedEvent fact, string? currency,
        string businessUnit, string revision, DateOnly date, string[] brands, string[] competitors, string[] markets)
    {
        if (currency == null || fact.Brands is not { Length: > 0 } || fact.PortfolioWide ||
            !target.StartsWith("note:", StringComparison.Ordinal) || target.Length > 48 ||
            !decimal.TryParse(target.AsSpan(5), System.Globalization.NumberStyles.AllowDecimalPoint,
                System.Globalization.CultureInfo.InvariantCulture, out var amount) || amount <= 0) return null;
        var quote = FormattableString.Invariant($"{string.Join(", ", fact.Brands)}: {amount} {currency}/unit");
        var doc = new Document(revision, "analyst", date, quote);
        var corrected = fact with { Quote = quote, SourceUnit = currency + "/unit", Minimum = amount, Maximum = amount,
            ConversionFactor = 1, ConversionEvidence = quote, Ambiguous = false, ExtractionConfidence = 1, Malformed = null };
        var extraction = new Extraction("analyst", [corrected]);
        var signal = Qualify(doc, corrected, currency, null, businessUnit, "", Key(revision, "0"),
            extraction, brands, competitors, markets);
        return signal == null ? null : (doc, extraction, signal);
    }

    // @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
    // @app-spec specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction
    private static DriverSignal? Qualify(Document doc, ExtractedEvent fact, string? currency, decimal? exchange, string businessUnit, string vintage, string reference, Extraction extraction, string[] brands, string[] competitors, string[] markets)
    {
        if (currency == null || fact.ExtractionConfidence is not (>= 0 and <= 1) ||
            fact.Ambiguous || fact.EffectiveDate == null || string.IsNullOrWhiteSpace(fact.Quote) ||
            !Excerpt(doc.Text, fact.Quote, fact.PortfolioWide) ||
            fact.Direction is not ("increase" or "decrease" or "neutral") ||
            fact.Geography == null || !markets.Contains(fact.Geography) || fact.Entity == null ||
            !(fact.EntityType == "Competitor" && competitors.Contains(fact.Entity) ||
              fact.EntityType == "Business Unit" && fact.Entity == businessUnit)) return null;

        static bool Mentions(string text, string value) => System.Text.RegularExpressions.Regex.IsMatch(text,
            @"(?<![\w-])" + System.Text.RegularExpressions.Regex.Escape(value) + @"(?![\w-])",
            System.Text.RegularExpressions.RegexOptions.CultureInvariant | System.Text.RegularExpressions.RegexOptions.IgnoreCase);

        bool Excerpt(string text, string quote, bool wide = false)
        {
            var pattern = @"(?<![\w/−–\-])" + (char.IsDigit(quote[0]) ? @"(?<!\d[.,'’\s])" : "") +
                System.Text.RegularExpressions.Regex.Escape(quote) + @"(?![\w/])" +
                (char.IsDigit(quote[^1]) ? @"(?![.,'’]\d)" : "");
            var matches = System.Text.RegularExpressions.Regex.Matches(text, pattern);
            if (matches.Count == 0) return false;
            if (!wide) return true;
            if (fact.ProductCoverage != "all" || string.IsNullOrWhiteSpace(fact.ScopeStatement)) return false;
            var statement = fact.ScopeStatement.Trim().TrimEnd('.', '!', '?');
            if (!statement.Contains(quote.TrimEnd('.', '!', '?'), StringComparison.Ordinal)) return false;

            // Match the complete assertion, including qualifications outside the amount excerpt.
            var assertion = @"(?:^|[.!?]\s+)\s*" + System.Text.RegularExpressions.Regex.Escape(statement) +
                @"(?=[.!?](?:\s|$)|\s*$)";
            if (!System.Text.RegularExpressions.Regex.IsMatch(text, assertion) ||
                brands.Any(code => Mentions(statement, code))) return false;

            return extraction.ScopeModel != null && extraction.AllProductEvents?.Any(claim =>
                claim.Statement?.Trim().TrimEnd('.', '!', '?') == statement && claim.Entity == fact.Entity &&
                claim.Geography == fact.Geography && claim.Type == fact.Type &&
                claim.EffectiveDate == fact.EffectiveDate && claim.Direction == fact.Direction) == true;
        }

        var named = brands.Where(code => Mentions(fact.Quote, code)).Distinct().ToArray();
        if (!named.ToHashSet(StringComparer.Ordinal).SetEquals(fact.Brands ?? [])) return null;
        // Wide assertions have already been checked against the complete source and
        // the local coverage reading. Named events require at least one governed code.
        if (fact.PortfolioWide ? named.Length != 0 : named.Length == 0) return null;
        if (fact.Type is not ("product launch" or "capacity change"))
        {
            if (fact.SourceUnit is not { Length: > 0 } unit || string.IsNullOrWhiteSpace(unit)) return null;
            const string magnitude = @"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?";
            const string number = @"(?<![\w.,'’−–\-])(?<!\d\s)" + magnitude;
            static string Literal(string value) => System.Text.RegularExpressions.Regex.Escape(value);
            static bool Matches(string text, string pattern, decimal? low, decimal? high)
            {
                foreach (System.Text.RegularExpressions.Match match in System.Text.RegularExpressions.Regex.Matches(text, pattern))
                {
                    bool Equal(string name, decimal? expected) =>
                        decimal.TryParse(match.Groups[name].Value, System.Globalization.NumberStyles.AllowDecimalPoint | System.Globalization.NumberStyles.AllowThousands,
                            System.Globalization.CultureInfo.InvariantCulture, out var value) && value == expected;
                    if (Equal("low", low) && Equal(match.Groups["high"].Success ? "high" : "low", high)) return true;
                }
                return false;
            }
            var amount = $@"(?<low>{number})(?:\s*(?:to|[-–])\s*(?<high>{magnitude}))?\s*{Literal(unit)}(?![\w/])";
            if (!Matches(fact.Quote, amount, fact.Minimum, fact.Maximum)) return null;
            if (fact.Type is "tax change" or "rate change" or "input cost change" or "discretionary spending change")
            {
                var monetaryUnit = currency + "/unit";
                if (unit == monetaryUnit)
                {
                    fact = fact with { ConversionFactor = 1, ConversionEvidence = fact.Quote };
                }
                else if (unit.Length == 8 && unit.EndsWith("/unit", StringComparison.Ordinal) && unit[..3].All(char.IsAsciiLetterUpper))
                {
                    if (exchange is not > 0) return null;
                    fact = fact with
                    {
                        ConversionFactor = exchange,
                        ConversionEvidence = JsonSerializer.Serialize(new Exchange(unit[..^5], currency, exchange.Value, vintage))
                    };
                }
                else
                {
                    var basis = fact.ConversionEvidence ?? fact.Quote;
                    if (string.IsNullOrWhiteSpace(basis) || !Excerpt(fact.Quote, basis)) return null;
                    var factor = fact.ConversionFactor.GetValueOrDefault();
                    if (unit is "%" or "percent" or "percentage points")
                    {
                        if (factor <= 0 || factor > decimal.MaxValue / 100) return null;
                        var perUnit = factor * 100;
                        var pattern = $@"(?i:\bbase(?:\s+of|\s+is|:)?|\bon)\s+(?<low>{number})\s*{Literal(monetaryUnit)}(?![\w/])";
                        if (!Matches(basis, pattern, perUnit, perUnit)) return null;
                        fact = fact with { ConversionEvidence = basis };
                    }
                    else
                    {
                        var stated = $@"(?<low>{number})\s*{Literal(monetaryUnit)}\s+per\s+{Literal(unit)}(?![\w/])";
                        var supported = factor > 0 && Matches(basis, stated, factor, factor);
                        fact = fact with { ConversionEvidence = basis };
                        if (unit.Length > 4 && unit[3] == '/' && unit[..3].All(char.IsAsciiLetterUpper))
                        {
                            var rate = unit[..3] == currency ? 1m : exchange;
                            if (rate is not > 0) return null;
                            var pack = $@"(?<size>{number})\s+units?\s+per\s+{Literal(unit[4..])}(?![\w/])";
                            decimal? packSize = null;
                            foreach (System.Text.RegularExpressions.Match match in System.Text.RegularExpressions.Regex.Matches(fact.Quote, pack))
                            {
                                if (!decimal.TryParse(match.Groups["size"].Value, System.Globalization.NumberStyles.AllowDecimalPoint | System.Globalization.NumberStyles.AllowThousands,
                                    System.Globalization.CultureInfo.InvariantCulture, out var size) || size < 1 ||
                                    packSize != null && packSize != size) return null;
                                packSize = size;
                            }
                            if (packSize is { } units)
                            {
                                // The extractor sees the document, but only preparation has the vintage rate.
                                if (fact.ConversionFactor is { } proposed && proposed != 1m / units &&
                                    proposed != rate.Value / units) return null;
                                fact = fact with { ConversionFactor = rate.Value / units };
                                supported = true;
                            }
                            fact = fact with { ConversionEvidence = JsonSerializer.Serialize(new
                            {
                                fact.Quote, Exchange = new Exchange(unit[..3], currency, rate.Value, vintage)
                            }) };
                        }
                        if (!supported) return null;
                    }
                }
            }
        }
        var type = doc.Path switch { "filing" => "regulatory filing", "licensed" => "licensed third-party commentary",
            _ => "internal analyst note" };
        var signal = new DriverSignal(reference, doc.Revision, type, doc.Published, fact.EffectiveDate.Value,
            fact.Entity, named, fact.PortfolioWide, fact.Geography, fact.Type, fact.Direction,
            fact.Minimum, fact.Maximum, fact.ConversionFactor, fact.Trigger, fact.EntityType!, businessUnit, extraction.Model,
            fact.SourceUnit, fact.ConversionEvidence, fact.ExtractionConfidence);
        return signal.ReadyForForecast(currency) ? signal : null;
    }
}
