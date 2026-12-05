# Query Service

The scheduled forecast reader is an internal entry point for the question workflow. Call `ScheduledForecastQuery.ReadAsync` with a principal authenticated by that workflow, its resolved unit and cell, and a source of current IdP claim mappings. The reader checks Query user access on each request. A published result carries the publication ID, forecast ID and stored forecast. Other forecast-source cases return to the wider selection stage.

The local HTTP Aspire profile starts the Query worker, Temporal and the producer's PostgreSQL database. Materialization installs the publication views. The worker connects as `scheduled_query`, which can read the published header and cells. Temporal records the captured publication ID before it schedules the cell read, so a retry can still read that publication after its successor becomes current.

Prepare the local service images using the [local setup commands](../model-service/README.md). From the repository root, run the consumer contract:

```powershell
dotnet test tests/backend/query-service
```

The public intake API serves the current unit choices at `GET /question-context` and accepts a question and optional session choices at `POST /questions`. Web signs in to the local Keycloak realm using authorization code with PKCE. Query reads current grants on every submission. A clarification names the missing field, the available choices, and how long a choice applies. Query commits the question audit before it responds. Forecast-bearing delivery is a subsequent milestone.

Build the browser image on the same Docker engine as AppHost:

```powershell
docker build -t pricehorizon/web:latest frontend/web
```

The local interpreter uses Ollama and the `pricehorizon-intake-models` volume. Provision the local CPU model before the first browser run:

```powershell
docker run --rm -v pricehorizon-intake-models:/root/.ollama --entrypoint sh ollama/ollama:0.40.18 -c 'ollama serve >/tmp/ollama.log 2>&1 & until ollama list >/dev/null 2>&1; do sleep 1; done; ollama pull qwen2.5:0.5b'
npm ci --prefix frontend/web
npm test --prefix frontend/web
dotnet build tests/acceptance
pwsh artifacts/bin/Acceptance/debug/playwright.ps1 install chromium
dotnet test tests/acceptance
```

For manual use, set `Parameters:query-person-password` in your local AppHost configuration and sign in as `local-intake-person`. The disposable realm grants that account access to two synthetic business units. AppHost serves Web at `http://localhost:18482` by default.
