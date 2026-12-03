# Run the first forecast publication

From the repository root, build the local Model Service image and start the HTTP Aspire profile as described in the [Model Service setup](../model-service/README.md). AppHost builds the Materialization image and starts a Temporal development server and a disposable PostgreSQL database. Wait for the Materialization worker to start.

With one local AppHost running, submit the checked-in synthetic grid from a second PowerShell window.

```powershell
$temporalContainer = docker ps --filter 'ancestor=temporalio/temporal:1.10.1' --format '{{.Names}}'
Get-Content -Raw backend/materialization-service/fixtures/first-publication.json |
    docker exec -i $temporalContainer temporal workflow execute --type PublicationWorkflow --task-queue forecast-materialization --input-file /dev/stdin
```

A successful workflow returns `true`. Read the committed grid through the publication view.

```powershell
$publicationDb = docker ps --filter 'ancestor=postgres:19.0' --format '{{.Names}}'
docker exec $publicationDb psql -U materialization -d pricehorizon -c "SELECT publication_id, horizon, result->>'EffectivePrice' AS effective_price FROM current_forecasts WHERE unit_id='demo-unit' ORDER BY horizon"
```

The four horizons share one publication ID. The local fixture uses signal-free evidence, a monthly observation calendar and a separate monetary-output elasticity model version. The workflow rejects unsupported periods, incoming driver signals and incompatible model units. PostgreSQL keeps staged bundles private to the publication process until the unit switches its current publication.

Run the hosted contract with `dotnet test backend/tests/materialization-service`. The shared computation tests run with `dotnet test backend/tests/predict`.
