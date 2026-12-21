# Run the first forecast publication

Prepare the local service images and start the HTTP Aspire profile from the repository root using the [local setup commands](../model-service/README.md). AppHost starts the published Materialization image alongside Temporal and a disposable PostgreSQL database. Wait for the Materialization worker to start.

With one local AppHost running, submit the checked-in synthetic grid from a second PowerShell window.

```powershell
$worker = docker ps --filter 'ancestor=pricehorizon/materialization:latest' --format '{{.Names}}'
$grid = Get-Content -Raw backend/materialization-service/fixtures/first-publication.json | ConvertFrom-Json
@{ Grids = @($grid) } | ConvertTo-Json -Depth 32 -Compress |
    docker exec -i $worker dotnet PriceHorizon.Materialization.dll source-refresh /dev/stdin
```

The command returns after Temporal accepts the refresh. Once the unit’s worker promotes the publication, the view returns its committed grid.

```powershell
$publicationDb = docker ps --filter 'ancestor=pgvector/pgvector:0.8.7-pg19' --format '{{.Names}}'
docker exec $publicationDb psql -U materialization -d pricehorizon -c "SELECT publication_id, horizon, result->>'EffectivePrice' AS effective_price FROM current_forecasts WHERE unit_id='demo-unit' ORDER BY horizon"
```

The four horizons share one publication ID. The local fixture uses signal-free evidence, a monthly observation calendar and a separate monetary-output elasticity model version. The workflow rejects unsupported periods and incompatible model units. PostgreSQL keeps staged bundles private to the publication process until the unit switches its current publication.

Run the hosted contract with `dotnet test tests/backend/materialization-service`. The shared computation tests run with `dotnet test tests/backend/predict`.

## Prepare synthetic sources

With the same Aspire host and rebuilt images, run this from the repository root. The [source batch](fixtures/source-batch.json) supplies model settings, a catalog, two raw competitor records, a Brand A price and the vintage's exchange rate. It needs no external account or language model download.

```powershell
$worker = docker ps --filter 'ancestor=pricehorizon/materialization:latest' --format '{{.Names}}'
Get-Content -Raw backend/materialization-service/fixtures/source-batch.json |
    docker exec -i $worker dotnet PriceHorizon.Materialization.dll prepare-sources /dev/stdin
```

Supply the complete business unit as one source batch or a JSON array of batches, one per grid. A refresh that omits an existing brand or market stops before publication. Each price needs an `ObservedOn` date within its month. The own-brand offer must match the selected product and the forecast origin date. Include the named brands, amount and unit in the supporting quotation for a sized event and identify the affected entity and market.

The October price converts from EUR 5 to USD 10. After the USD 1 promotion the starting price is USD 9. Three of four product attributes agree. At the configured threshold of 0.8 the comparison waits for review while the competitor price remains usable.

Use the local Control Plane with a current administrator token for `demo-unit`. Read `GET /business-units/demo-unit/source-reviews` and find the product item's `resourceId`. Send `PUT /business-units/demo-unit/source-reviews/{id}` with `{"state":"under_review"}`, then `{"state":"resolved","target":"demo-brand-sku"}`. Repeat the preparation command and inspect the new publication. The match is accepted and the normalized price stays USD 9. To exclude unusable evidence, send `{"state":"dismissed"}` instead of resolving it.

Geography decisions use a canonical market from the offered targets. For a complete extraction with an ambiguity flag, use the target `confirm` to preserve the original document. To supply or correct a figure, cite the reference of a complete replacement signal in the same unit. A reference is the compact JSON encoding of the revision and zero-based event position, such as `["filing-v2","0"]`. Record a reviewer's own information through the analyst path. Set `BrandCodes` to the unit’s governed brand codes for multi-brand documents. Each document needs a unique revision, ingestion path (`filing`, `licensed` or `analyst`), publication date and text. Local extraction and name matching use the installation's language and embedding models. Configure external extraction only through [customer routing](../control-plane-service/README.md#customer-managed-model-routing).

Run the hosted contracts for the synthetic document, consent withdrawal, review permissions and cross-unit checks. The tests supply the model responses locally.

```powershell
dotnet test tests/backend/materialization-service --filter FullyQualifiedName~SourceContract
dotnet test tests/backend/control-plane-service --filter FullyQualifiedName~SourceReviewContract
```
