# Query Service

Authorized question intake runs forecast selection against one captured publication. A scheduled or previously committed forecast can be read with inference offline. An eligible live miss uses the Query workload identity to invoke the fixture-backed Model Service and keeps the result private to the question. An exhausted calculation records the failed question and returns a reason and retry guidance. Query commits each completed forecast response with its evidence, wording and question audit entry. A new live result becomes reusable in that same transaction. If another request wins the forecast key, Query rebuilds the dependent results against the winner using the original question’s settings and price evidence.

`POST /questions` returns a clarification or a committed answer. A later-stage failure preserves the completed figures and explains the missing stage. The local narrative call uses the installation’s language model to choose the opening clause from forecast rationale. Query supplies the numbers and assembles the option text.

The original asker can revisit `GET /delivered-answers/{resourceId}` while they retain Query access to the original business unit. The web client posts the matching question ID and unit to `/delivered-answers/{resourceId}/receipt` after receiving the complete answer. A repeated acknowledgement returns the first confirmation time. A missing acknowledgement leaves the committed answer unconfirmed.

The scheduled forecast reader is an internal entry point for the question workflow. Call `ScheduledForecastQuery.ReadAsync` with a principal authenticated by that workflow, its resolved unit and cell, and a source of current IdP claim mappings. The reader checks Query user access on each request. A published result carries the publication ID, forecast ID and stored forecast. Other forecast-source cases return to the wider selection stage.

The local HTTP Aspire profile starts the Query worker, Temporal and the producer's PostgreSQL database. Materialization installs the publication views. The worker connects as `scheduled_query`, which can read the published header and cells. Temporal records the captured publication ID before it schedules the cell read, so a retry can still read that publication after its successor becomes current.

Prepare the local service images using the [local setup commands](../model-service/README.md). From the repository root, run the consumer contract:

```powershell
dotnet test tests/backend/query-service
```

The public intake API serves the current unit choices at `GET /question-context` and accepts a question and optional session choices at `POST /questions`. Web signs in to the local Keycloak realm using authorization code with PKCE. Query reads current grants on every submission. A clarification names the missing field, the available choices, and how long a choice applies. Query commits the question audit before it responds.

Build the browser image on the same Docker engine as AppHost:

```powershell
docker build -t pricehorizon/web:latest frontend/web
```

The browser acceptance and hosted selection tests replace the interpreter with deterministic HTTP fixtures. Run the browser suite against the local service images:

```powershell
npm ci --prefix frontend/web
npm test --prefix frontend/web
dotnet build tests/acceptance
pwsh artifacts/bin/Acceptance/debug/playwright.ps1 install chromium
dotnet test tests/acceptance
```

For manual use, set `Parameters:query-person-password` in your local AppHost configuration and sign in as `local-intake-person`. The disposable realm grants that account access to two synthetic business units. AppHost serves Web at `http://localhost:18482` by default.
