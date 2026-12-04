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
$publicationDb = docker ps --filter 'ancestor=postgres:19.0' --format '{{.Names}}'
docker exec $publicationDb psql -U materialization -d pricehorizon -c "SELECT publication_id, horizon, result->>'EffectivePrice' AS effective_price FROM current_forecasts WHERE unit_id='demo-unit' ORDER BY horizon"
```

The four horizons share one publication ID. The local fixture uses signal-free evidence, a monthly observation calendar and a separate monetary-output elasticity model version. The workflow rejects unsupported periods and incompatible model units. PostgreSQL keeps staged bundles private to the publication process until the unit switches its current publication.

Run the hosted contract with `dotnet test tests/backend/materialization-service`. The shared computation tests run with `dotnet test tests/backend/predict`.
