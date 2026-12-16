# PriceHorizon: Technical Specifications

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `architecture.md` | How the services share data and models in a self-hosted installation, enforce trust boundaries and turn evidence into layered answers through scheduled and live forecasts. Covers accuracy reporting, audit, telemetry, testing and review, and maps each product layer to its technical mechanism |
| `project-structure.md` | Where the application projects and tests belong, what each project owns, how the projects are packaged and run locally, how producers, consumers and whole-system tests verify contracts, and which projects and tests cover each product domain |
| `rest-api-style-guide.md` | The shared contract for all PriceHorizon REST APIs, covering requests and retries, credentials and error responses, filtering, sorting and pagination, partial representations, and compatibility across versions |
| `stack.md` | The languages, frameworks, build and test tools, code roots and shared technologies PriceHorizon uses, its HTTPS requirements, and the criteria and evidence for selecting releases |
| `environments.md` | Infrastructure, dependencies and data for local development, continuous integration and customer installations. Covers local and CI tasks, quantitative inference fixtures for local integration tests, model-backed golden questions, and evidence for environment releases and targeted test runs |
| `data-model.md` | The harmonized quantitative foundation, Driver Signals in the vector store, reference and master data, pipeline and answer records, forecast and delivery provenance, realized outcomes, review queue states and audit entries. Covers relational storage conventions and verification of relationships and queries. |
| `database-table-style-guide.md` | PostgreSQL table conventions for keys, relationships, audit attribution, defaults and indexes. |
| `model-registry.md` | The versioned models and weighting rubrics, the lead times forecast models support, how simulation intervals are calibrated, what each language-model call sends, which calls a client may route to a frontier provider, how their versions are recorded, and the registry's open questions |
| `secrets-management.md` | The credential vault: where break-glass and every other credential live, what the vault provides for them, the scoped credential each service draws from it, and the adapter PriceHorizon reaches it through |
| `glossary-and-grounding.md` | The governed business glossary and the effective-price definition it grounds |
| `identity-and-access.md` | Federated business unit access, authorization to reopen a retained answer, writer identity for people, workloads and installation automation, and client control of Acme AI support access |
| `predict-computation.md` | How scheduled and live forecasts route and size Driver Signals, build the effective price baseline, apply driver corrections, compute the forecast band, flag conflicts, score confidence and preserve the rationale and low-confidence warning assessment |
| `guarantees-mechanics.md` | How PriceHorizon makes numeric results repeatable, traces figures to evidence, weighs qualitative signals, explains confidence and flags uncertainty |
| `evaluation-and-monitoring.md` | How golden questions check forecast, positioning and simulation rules before release, how integration tests check support sign-in and access to pinned versions, and how forecast errors reveal model drift |
| `engineering-and-production-considerations.md` | Pipeline cadence, latency and cost, the shared API and service boundaries, orchestration and partial failures, deployment and release activation, access controls, transactional audit logging, delivery receipts, audit visibility, export and purge, comparison of retained answers, application telemetry, and open questions about retries and retention decreases |
| `query-service/` | How the query service resolves intent and session choices, selects or reuses forecasts, retrieves live inputs, generates positioning candidates, simulates eligible candidates, consolidates options and renders or replays answers with drill-down. Covers confidence and rationale, administrator access to the bulk evidence and accuracy report, forecast outcomes and retention coverage for delivery and confirmation counts. See `query-service/index.md`. |
| `materialization-service/` | How the materialization service reconciles products, geographies and currencies, extracts Driver Signals, schedules and publishes each business unit’s complete forecast grid and checks realized outcomes for batch and live forecasts. See `materialization-service/index.md`. |
| `control-plane-service/` | The self-service configuration surface and its governance table, and the read-only views of the installation's pinned versions, frontier-model choice and audit retention. See `control-plane-service/index.md`. |
