## Architecture Overview

PriceHorizon is a versioned, self-hosted installation inside each customer's own environment. That topology is the primary security control. Each installation has its own data stores. With local processing, workload data stays inside the customer's infrastructure. Before each external attempt, Query and Materialization require a connected installation, confirmation of all client changes and current authorization for the call kind, provider and dated model version under [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization`](/specs/application/technical/control-plane-service/control-plane.md#external-call-authorization). Only the permitted payload may leave the installation. For external document extraction, the payload includes the document and the codes used to resolve its entities and geographies. The registry specifies each workload's payload ([`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)). Access control and audit logging are a governed second layer on top of that decision, not a substitute for it. Within an installation, the architecture is a shared foundation, computational layers built on it, and services that run those layers.

The foundation is common to every service, and the technical stack names each technology it relies on ([`specs/application/technical/stack.md § Technical Stack`](/specs/application/technical/stack.md#technical-stack)). The foundation holds one harmonized structured database (syndicated retail data, POS history, elasticity models, tax and macroeconomic data), and beside it one vector database (the qualitative corpus, chunked and embedded). It also holds a versioned registry of every callable model and weighting rubric, a secrets vault that issues service credentials and namespace-specific vector credentials, and a governed business glossary that every question resolves against before anything computes. Identity is federated from the customer's own IdP, which sits inside the customer's own environment. The customer's own people sign in through that IdP. Acme AI's own staff sign in through an account the client provisions in that same IdP. Only where the IdP cannot be reached do they sign in through local break-glass credentials drawn from that same vault. So no path needs a connection outside the customer's environment. The workflow determines which stage runs. The stage's algorithm invokes its quantitative models. The language model interprets terms and explains retrieved facts and computed figures.

The layers run on that foundation. Knowledge embedding happens before any question is asked. Qualitative documents are extracted into driver signals, and competitor and Brand A catalogs are reconciled to a common product and geography reference. From that knowledge and the competitor's own price history, the batch path also computes and stores an effective price forecast for every combination a business unit tracks, so most questions become a lookup rather than a live computation.

After intent resolution, the query service captures the unit's last complete publication. Before its first publication, the service explains why a forecast is unavailable. The captured publication supplies scheduled forecasts. For an eligible live request, the query service reuses an exact committed forecast and rationale or stages a new forecast from the publication's pinned inputs before Position. The audited answer commit makes it reusable. [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval) specifies selection.

Layered output synthesis then turns a Predict result into the full, final answer. It produces a bounded, deterministic set of positioning options, chosen by the kind of decision the question is asked for. A clarification for this question takes precedence over its wording and the session choice. Without a clarification, mixed cues pause the request. A single kind of cue overrides the session choice. With no cues, the service uses the session choice or asks for one if missing.

Completed simulation leads to option consolidation. Successful grouping sends the resulting groups to narration. If grouping exhausts its retries, narration continues with individual options and their available outcomes. If narration fails, labeled figures remain available ([`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)).

Drill-down can change the granularity, geography or metric at any stage.

Not every question reaches an answer. A question from an asker with no unit in which they hold the Query user role is denied. The service selects a sole authorized unit automatically. With multiple grants, it asks the user to choose when neither the question nor the session resolves the unit under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit`](/specs/application/technical/query-service/intent-and-retrieval.md#business-unit). Ambiguous entities or an unsettled decision also require clarification. A failed forecast leaves no answer. If positioning or simulation fails, the answer identifies the missing stages and retains completed results under [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior).

The evidence those layers work from has named origins, and each kind has one home. Market data, meaning the competitor's syndicated data and Brand A's own internal data, lands in the structured database alongside tax and macroeconomic data. Reconciliation then matches the two market views there. Reconciliation is also where a price reported in a currency other than its geography's own is converted, once, at the rate captured with that data. From then on, every price stays in its geography's own currency and is never converted or combined across currencies.

Qualitative documents arrive by ingestion path. The path sets whether a document is a regulatory filing, licensed third-party commentary, or an internal analyst note, and with that, how credible the document counts. Extraction reads each document first. A document stating no event in any driver category is skipped. Only a complete Driver Signal is stored, in its business unit's own namespace of the vector database. An extraction sent to the review queue is stored only once resolved, and a product or geography match under review becomes usable only after resolution. A figure a reviewer supplies or corrects takes the credibility of the document that states it. Where the figure comes from the reviewer's own knowledge, it takes the credibility of an internal analyst note. Predict computation reads both stores and the model registry. [`§ Architecture Overview § Diagrams § From Evidence to Answer`](#from-evidence-to-answer) pictures where each kind of evidence comes from and where it is stored.

Predict computation builds each forecast the same way, on the batch path or live. Signals matching the unit, market, product scope, effective window and applicable entity still need sufficient evidence under [`specs/application/technical/predict-computation.md § Predict Computation § Signal route`](/specs/application/technical/predict-computation.md#signal-route). Each admitted Driver Signal goes, by its event type, to exactly one consumer, so no signal is counted twice. The competitor's announced price change, or a change to its promotional calendar, adjusts the baseline. The baseline carries forward the competitor's own price trend, seasonality and promotional cadence. Every other admitted signal goes to driver attribution. Driver attribution sizes each driver's correction from that driver's weight in a versioned rubric and from the magnitudes of the signals routed to that driver. For elasticity, a registered model's estimate stands in place of those magnitudes, and for competitor plans, a registered model's translation of the signal it was given. The forecast's move is exactly the baseline move plus those corrections.

Triangulation selects the signals routed to driver attribution that take effect inside the horizon. A selected signal can disagree with the baseline when its individually weighted and rounded contribution counts as a move in a different direction. That signal still counts in its driver's correction. It is also flagged as a conflict, which is recorded and shown rather than averaged away silently. When qualitative signals contribute, confidence reflects the weakest source, the freshness of the evidence and any flagged conflict. With market and model data alone, the score reflects the age of the data snapshot. A conflict also caps the confidence score, however strong the rest is. The rationale retains model validation dates. Their role in Predict is governed by [`specs/application/technical/model-registry.md § Open Questions [Name: Model Freshness in Predict]`](/specs/application/technical/model-registry.md#open-questions). Simulate accounts for the freshness of its models. The confidence band around the forecast comes from the forecasting models alone.

An answer is a set of records. Intent parsing turns a question into a Question Intent, which is not stored in either database. A grid lookup, a reused live bundle or a new live computation yields an Effective Price Forecast carrying its Rationale Record. The Rationale Record is what the forecast's baseline, drivers and confidence open to. The positioning engine produces Positioning Candidates, each carrying that same Rationale Record. A completed simulation produces one Simulated Outcome per eligible candidate. Those outcomes share one Rationale Record computed for the question. An unpriced candidate keeps its reason and has no outcome. For a completed forecast, the query service commits the Delivered Answer, its provenance, the question audit entry and any new live forecast bundle together in the structured database. A failed commit leaves no new delivery or forecast and preserves previously committed forecasts. Every successful delivery records the selected forecast, decision, versions and data. If Position completes, it also records the candidates and their availability. If Simulate completes, it retains the outcomes produced. The delivery preserves the displayed membership, order and labels for the options shown. [`§ Architecture Overview § Diagrams § The Answer`](#the-answer) pictures this.

The services split along a different axis than the layers do. A query service runs the live path, which is request-driven and latency-sensitive. A materialization service runs the batch path, which is throughput-oriented and tolerant of long jobs. The materialization service runs its forecasts nightly, whenever competitor data refreshes, and on demand for one business unit. It runs its document extraction as the corpus refreshes. A control plane service is separated for a security reason, not a workload one. The control plane service alone writes application-managed reference data and settings. The client's infrastructure team controls installation support permission and external model destinations. The installation checks support permission on both sign-in paths and throughout each privileged session. So a vulnerability in the far larger, far more exposed query surface can never reach the capability to change what a competitor's code means or what a business unit's threshold is.

The control plane service is also the client's own self-service surface. A Control plane admin tunes their own business unit there without Acme AI, while the forecasting mechanism itself stays with Acme AI. An Identity admin maps the customer's identity claims to business units and roles there. The control plane service also serves read-only views of the installation's pinned versions, audit retention and frontier model choice.

PriceHorizon resolves authenticated claims against current role and scope mappings. Each question uses the combined grants from its mapped claims. Vector credentials confine retrieval to authorized business-unit namespaces. Structured retrieval filters by authorized unit. To reopen a saved answer through Query, the service also matches the caller to the actor on the audit entry linked to that delivery. Acme AI support also requires the client's current installation permission at sign-in and for subsequent privileged actions. During an identity-provider outage the installation can authenticate a support operator locally with a vault credential. The same permission governs that session ([`specs/application/technical/identity-and-access.md § Platform admin access`](/specs/application/technical/identity-and-access.md#platform-admin-access)). [`§ Architecture Overview § Diagrams § Trust Boundaries`](#trust-boundaries) shows both support paths and the service credentials.

[`§ Architecture Overview § Layer-to-Architecture Mapping`](#layer-to-architecture-mapping) is the row-by-row proof. It ties each piece of the product-facing answer to the mechanism that produces it, and cites the full detail behind each mechanism from that mechanism's own file.

[`§ Architecture Overview § Diagrams § Layer Composition`](#layer-composition) renders this composition. [`§ Architecture Overview § Diagrams § Orchestration State Machine`](#orchestration-state-machine) renders the shape of a question's path through it. Both are for a reader who wants the picture before the proof.

The Web UI, Query Service, Materialization Service, Control Plane Service and Model Service run in separate application containers. Query and Materialization use the same Predict library in their own processes. Predict calls the Model Service inside the installation for versioned quantitative inference. Query also calls the Model Service during Simulate to evaluate positioning options with version-pinned share-response, volume and margin models, including when Query reuses a published forecast. Language-model calls use the model-call layer and its configured provider. The local Aspire host starts and connects the components. See [`specs/application/technical/project-structure.md § Project Structure`](/specs/application/technical/project-structure.md#project-structure) and [`specs/application/technical/project-structure.md § Project Structure § Contract Verification`](/specs/application/technical/project-structure.md#contract-verification).

### What Else These Services Run

Producing an answer is what the layers do, but it is not all these services run.

The materialization service checks published and live forecasts against their original target windows. It records a comparison once complete matching actuals arrive. [`specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check`](/specs/application/technical/materialization-service/forecast-materialization.md#realized-outcome-check) sets the verdict, signed error and pending or unevaluable dispositions.

The query service exposes one accuracy report across the administrator's permitted units. Each forecast appears once with its evidence and comparison status. The report counts committed answers and confirmed receipts separately by original question time, including before comparable actuals exist. A disconnect after commitment can leave one prepared answer and zero receipts. Only the first matching authenticated acknowledgement counts, and each count carries its own retention coverage ([`specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report`](/specs/application/technical/query-service/evidence-and-accuracy-reporting.md#bulk-evidence-and-accuracy-report)).

Distinct kinds of record are kept alongside the answer path, and they are never folded together. An audit log of who did what is application data, not telemetry. The audit log is committed transactionally with the action it records, so an action and its record are never separated. It is retained for at least a year. A Platform admin can raise that period per a client's contractual requirement, and no routine path can lower it. The client reads the audit log on the control plane, each role reading the entries it may see. The audit log is exportable to someone with no access to the product. The export carries the record of what happened but never the answer content the record references.

The application's own telemetry, the logs, traces and metrics of how a request executed, is the opposite in almost every respect. Telemetry is kept for weeks. It carries none of the protected content the answer path handles: no forecast values, no document content, no credential material, no raw IdP claims. A forwarding agent ships telemetry to whatever observability platform the client already runs. Where the client runs none, the forwarding agent ships it to a viewer shipped alongside PriceHorizon. PriceHorizon needs no connection outside the client's environment to ship telemetry. It never sends telemetry to anything Acme AI hosts, and never combines it with another customer's.

To trace a figure to its evidence, follow [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer`](/specs/application/technical/data-model.md#delivered-answer) to the delivery’s own observations and projections and [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](/specs/application/technical/data-model.md#effective-price-forecast) to the forecast’s pinned inputs and rationale.

The golden-question harness checks how Query Service answers apply declared rules. The Control Plane Service integration tests check support sign-in and access to pinned versions without running models ([`specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring`](/specs/application/technical/evaluation-and-monitoring.md#evaluation-and-monitoring), [`specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring § Support access integration tests`](/specs/application/technical/evaluation-and-monitoring.md#support-access-integration-tests)).

The upstream work feeding the grid may fail to resolve something confidently: a low-confidence product match, an unresolved source geography, or an ambiguous or incomplete document extraction. That item is flagged into a review queue for a Control plane admin rather than guessed at, before it ever reaches an answer ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item`](/specs/application/technical/data-model.md#review-queue-item)).

The product states guarantees: a repeatable answer, every number traced to a versioned source, qualitative context weighed in rather than appended afterward, and an answer that shows how it was built. Beneath them all sits a guardrail: flag uncertainty rather than guess. The guarantees and the guardrail are not another layer. Each is assembled from mechanisms this file names, and one file gathers how each is built ([`specs/application/technical/guarantees-mechanics.md § How the Guarantees Are Achieved Mechanically`](/specs/application/technical/guarantees-mechanics.md#how-the-guarantees-are-achieved-mechanically)).

Query and Control Plane expose one REST API with a shared authentication model and client libraries. The Model Service accepts HTTP calls inside the installation. The services follow [`specs/application/technical/rest-api-style-guide.md § REST API Style Guide`](/specs/application/technical/rest-api-style-guide.md#rest-api-style-guide).

### Diagrams

#### Layer Composition

```mermaid
---
config:
  layout: dagre
---
flowchart TD
    FOUND["Shared foundation<br/>structured database · vector database<br/>model registry · secrets vault<br/>governed glossary · federated identity"]

    subgraph Materialization["Materialization service: batch path"]
        KE["Knowledge embedding"]
        PCN["Predict computation"]
        GRID[("Materialized grid")]
        KE --> PCN --> GRID
    end

    subgraph QueryService["Query service: live path"]
        RET["Evidence retrieval"]
        PCL["Predict computation"]
        LOS["Layered output synthesis<br/>Position, Simulate, narrative rendering"]
        RET -->|"eligible live miss"| PCL --> LOS
        RET -->|"eligible live match"| LOS
    end

    subgraph ControlPlane["Control plane service"]
        CFG["Application-managed reference data<br/>and settings"]
    end

    MODEL["Model Service<br/>versioned quantitative inference"]
    PCN -->|"scheduled inference"| MODEL
    PCL -->|"live inference"| MODEL
    LOS -->|"candidate simulation"| MODEL
    DRILL["Drill-down: cross-cutting"]

    FOUND --> Materialization
    FOUND --> QueryService
    FOUND --> ControlPlane
    CFG -. "written only through<br/>the control plane" .-> FOUND
    GRID -. "grid lookup" .-> LOS
    DRILL -.- PCL
    DRILL -.- LOS
```

**Caption:** The foundation, the layers, and the services this file describes. Predict computation appears in more than one service because it is one layer run on different cadences. Scheduled and live Predict computations use the Model Service. Simulate also uses it when Query evaluates options against a published forecast. \
**Sources:**
  - [`specs/application/technical/control-plane-service/control-plane.md § Control Plane`](/specs/application/technical/control-plane-service/control-plane.md#control-plane)
  - [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation)
  - [`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema`](/specs/application/technical/data-model.md#vector-database-schema)
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Service boundaries`](/specs/application/technical/engineering-and-production-considerations.md#service-boundaries)
  - [`specs/application/technical/glossary-and-grounding.md § Guaranteed grounding`](/specs/application/technical/glossary-and-grounding.md#guaranteed-grounding)
  - [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated)
  - [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)
  - [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)
  - [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation)
  - [`specs/application/technical/project-structure.md § Project Structure`](/specs/application/technical/project-structure.md#project-structure)
  - [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval)
  - [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer)`](/specs/application/technical/query-service/layered-output-synthesis.md#layered-output-synthesis-producing-the-answer)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering`](/specs/application/technical/query-service/layered-output-synthesis.md#narrative-rendering)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine`](/specs/application/technical/query-service/layered-output-synthesis.md#positioning-engine)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine)
  - [`specs/application/technical/secrets-management.md § Secrets management`](/specs/application/technical/secrets-management.md#secrets-management)
  - [`§ Architecture Overview`](#architecture-overview)

#### Trust Boundaries

```mermaid
---
config:
  layout: dagre
---
flowchart TD
    USERS(["The customer's own people"]) --> IDP
    ACME(["Acme AI's own staff"]) -->|"an account<br/>the client provisions"| IDP
    ACME -.->|"local break-glass credentials,<br/>where the IdP cannot be reached"| VAULT
    subgraph ENV["The customer's own environment"]
        OPS(["Client infrastructure team"])
        IDP["The customer's own IdP"]
        subgraph INST["PriceHorizon installation"]
            MAP["Current role and scope mappings"]
            PERM["Installation support permission"]
            CHECK["Support authorization"]
            SUPPORT["Support and monitoring"]
            VAULT[("Secrets vault<br/>service and namespace credentials")]
            QS["Query service"]
            MS["Materialization service"]
            CP["Control plane service"]
            QUANT["Model Service"]
            SDB[("Structured database")]
            VDB[("Vector database<br/>one namespace per business unit")]
        end
    end
    IDP -->|"authenticated claims"| MAP
    MAP -->|"authorized units and roles"| QS
    MAP -->|"administrative grants"| CP
    OPS -->|"sets or withdraws"| PERM
    PERM -->|"current permission"| CHECK
    MAP -->|"mapped Platform admin role"| CHECK
    VAULT -.->|"emergency identity during IdP outage"| CHECK
    CHECK --> SUPPORT
    QS -->|"live prediction and simulation"| QUANT
    MS -->|"scheduled inference"| QUANT
    VAULT --> QS
    VAULT --> MS
    VAULT --> CP
    QS -->|"only the namespaces<br/>its credentials allow"| VDB
    QS -->|"unit reads filtered by grant"| SDB
    CP -->|"writes application-managed<br/>reference data and settings"| SDB
    QS -.-> GATE{"Connected installation,<br/>changes acknowledged and<br/>destination authorized now?"}
    MS -.-> GATE
    GATE -->|"true: permitted input only"| FRONT(["Frontier provider"])
    GATE -->|"false"| BLOCK(["No external call"])
```

**Caption:** The customer administers support permission inside its environment. The installation checks that permission on federated and emergency support access, including actions in existing sessions. Current mappings turn the identity provider's claims into roles and scope. Unit reads filter by authorized unit. Service credentials confine vector retrieval to authorized namespaces. The control plane writes application-managed reference data and settings. The client controls support permission and external model destinations. Both outbound services block dispatch in air-gapped installations, during reconciliation gaps or without permission for the exact call kind, provider and dated version. Platform admins govern installation logging and retention. \
**Sources:**
  - [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path)
  - [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization`](/specs/application/technical/control-plane-service/control-plane.md#external-call-authorization)
  - [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation)
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance)
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Service boundaries`](/specs/application/technical/engineering-and-production-considerations.md#service-boundaries)
  - [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated)
  - [`specs/application/technical/identity-and-access.md § Platform admin access`](/specs/application/technical/identity-and-access.md#platform-admin-access)
  - [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)
  - [`specs/application/technical/project-structure.md § Project Structure`](/specs/application/technical/project-structure.md#project-structure)
  - [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling`](/specs/application/technical/query-service/intent-and-retrieval.md#intent-parsing-and-decoupling)
  - [`specs/application/technical/secrets-management.md § Secrets management`](/specs/application/technical/secrets-management.md#secrets-management)
  - [`§ Architecture Overview`](#architecture-overview)

#### From Evidence to Answer

```mermaid
---
config:
  layout: dagre
---
flowchart TD
    MKT["Market data<br/>the competitor's syndicated data · Brand A's internal data"]
    TAX["Tax and macroeconomic data"]
    DOCS["Qualitative documents, by ingestion path<br/>regulatory filings · licensed third-party commentary<br/>internal analyst notes"]
    MKT --> SDB[("Structured database")]
    TAX --> SDB
    RECON["Reconciliation<br/>matches products and geographies<br/>to one reference,<br/>converts currency once"]
    SDB -.- RECON
    DOCS --> EXT["Extraction<br/>a document stating no driver event is skipped"]
    EXT -->|"complete Driver Signal"| VDB[("Vector database<br/>one namespace per business unit")]
    RECON -->|"flagged product or<br/>unresolved source geography"| RQ["Review queue"]
    EXT -->|"ambiguous<br/>or incomplete"| RQ
    RQ -->|"match settled"| SDB
    RQ -->|"extraction resolved"| VDB
    SDB --> PC["Predict computation"]
    VDB --> PC
    REG[("Model registry")] --> PC
    PC --> EPF["Computed effective price forecast<br/>and rationale"]
```

**Caption:** Where evidence comes from, what keeps unhelpful or incomplete evidence out of a forecast, where each kind is stored, and the forecast record its baseline, drivers and confidence open to. \
**Sources:**
  - [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](/specs/application/technical/data-model.md#effective-price-forecast)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Product and Geography Match`](/specs/application/technical/data-model.md#product-and-geography-match)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Review Queue Item`](/specs/application/technical/data-model.md#review-queue-item)
  - [`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema`](/specs/application/technical/data-model.md#vector-database-schema)
  - [`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal`](/specs/application/technical/data-model.md#driver-signal)
  - [`specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction`](/specs/application/technical/materialization-service/driver-signal-extraction.md#vector-and-semantic-mapping-with-structured-extraction)
  - [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation`](/specs/application/technical/materialization-service/reconciliation.md#product-and-geography-reconciliation)
  - [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization`](/specs/application/technical/materialization-service/reconciliation.md#currency-normalization)
  - [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review`](/specs/application/technical/materialization-service/reconciliation.md#source-geography-review)
  - [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)
  - [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation)

#### The Answer

```mermaid
---
config:
  layout: dagre
---
flowchart TD
    Q(["Question asked"]) -->|"intent parsing"| QI["Question Intent<br/>not stored in either database"]
    QI -->|"published, reused or newly computed"| EPF["Effective Price Forecast<br/>with its Rationale Record"]
    EPF -->|"positioning engine"| PC["Positioning Candidates<br/>inherit the forecast rationale"]
    PC -->|"eligible for simulation"| SO["Simulated Outcome per eligible candidate<br/>metric evidence and shared confidence rationale"]
    EPF -.->|"forecast reference"| PREP["Assemble completed stages<br/>with provenance, labels and order"]
    PC -.->|"candidate IDs and prices or reasons"| PREP
    SO -.->|"completed outcomes and evidence"| PREP
    PREP --> TX{"Shared commit succeeds?"}
    TX -->|"false"| FAIL(["No new delivery or forecast<br/>Existing forecasts preserved"])
    TX -->|"true"| BUNDLE["Stored together in the structured database<br/>Delivered Answer and provenance<br/>Question audit entry<br/>Any new live forecast and rationale"]
```

**Caption:** A forecast can support a full or partial answer. The structured database stores the Delivered Answer and its provenance together with the question audit entry and any new live forecast bundle in one commit. If the commit fails, no new delivery or forecast survives. \
**Sources:**
  - [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer`](/specs/application/technical/data-model.md#delivered-answer)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](/specs/application/technical/data-model.md#effective-price-forecast)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate`](/specs/application/technical/data-model.md#positioning-candidate)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Question Intent`](/specs/application/technical/data-model.md#question-intent)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)
  - [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome`](/specs/application/technical/data-model.md#simulated-outcome)
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance)
  - [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)
  - [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation)
  - [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling`](/specs/application/technical/query-service/intent-and-retrieval.md#intent-parsing-and-decoupling)
  - [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](/specs/application/technical/query-service/layered-output-synthesis.md#confidence-and-rationale-package-extended)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine`](/specs/application/technical/query-service/layered-output-synthesis.md#positioning-engine)
  - [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine)

#### Orchestration State Machine

```mermaid
---
config:
  layout: dagre
---
flowchart TD
    START(["Question asked"]) --> INTENT["Question intent"]
    INTENT -->|"no queryable unit"| DENIED(["Denied"])
    INTENT -->|"business unit unsettled,<br/>entities do not resolve uniquely,<br/>or the kind of decision is unsettled"| CLARIFY(["Clarifying question"])
    INTENT -->|"cannot complete"| PF(["No forecast; the answer<br/>says one could not be computed"])
    INTENT -->|"resolves"| LOOKUP["Retrieve forecast bundle"]
    LOOKUP -->|"published cell or eligible live match"| POSITION["Position"]
    LOOKUP -->|"eligible live key, no matching bundle"| PREDICT["Compute and stage forecast"]
    LOOKUP -->|"unavailable or retrieval fails"| PF
    PREDICT -->|"cannot complete"| PF
    PREDICT --> POSITION
    POSITION -->|"cannot complete"| POSF(["Forecast returned,<br/>labeled incomplete"])
    POSITION --> SIMULATE["Simulate"]
    SIMULATE -->|"cannot complete"| SIMF(["Forecast and options returned,<br/>labeled incomplete"])
    SIMULATE --> GROUP["Option consolidation"]
    GROUP -->|"grouped outcomes"| RENDER["Narrative rendering"]
    GROUP -->|"retries exhausted: individual outcomes"| RENDER
    RENDER --> AP(["Answer produced"])

    classDef stop fill:#f4f4f4,stroke:#777,color:#222
    classDef done fill:#e8f2e8,stroke:#4a7,color:#222
    class DENIED,CLARIFY,PF,POSF,SIMF stop
    class AP done
```

**Caption:** The Question run State Machine, collapsed to this file's own altitude. Each stage's internal states go unnamed here, as this file's prose leaves them. The full breakdown stays in the State Machine's States and Transitions tables. \
**Sources:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)

### Layer-to-Architecture Mapping

The seam between this file and the product's own Answer Engine domain ([`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do), [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit), [`specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business`](/specs/application/product/answer-engine/simulate.md#simulate-what-follows-for-the-business), [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage`](/specs/application/product/answer-engine/drill-down.md#drill-down-cross-cutting-available-at-every-stage), [`specs/application/product/answer-engine/decision-context.md § Decision Context`](/specs/application/product/answer-engine/decision-context.md#decision-context)). Every product-facing layer traces to one mechanism here. Nothing in the answer experience exists without a corresponding piece of this architecture. Predict's layers are typically served from the [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization) materialized grid. The live [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation) mechanism runs only for an eligible live key without a matching stored bundle. Narrowing to a grounded market preserves its own forecast. Only a request outside the grid with a grounded ancestor uses the parent route. Unsupported requests remain unavailable.

**Reference Key:** Product Layer \
**Required:** Stage, Technical Mechanism

| Product Layer | Stage | Technical Mechanism |
|---|---|---|
| Scorecard / heatmap | Predict | Scheduled forecasts come from [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization). For an eligible live request, reuse a matching bundle under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source). On a live miss run [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation). Retrieve Brand A’s current reference price separately for each delivery under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval). |
| Plain-language narrative | Predict, Position and Simulate | Narrative rendering ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering`](/specs/application/technical/query-service/layered-output-synthesis.md#narrative-rendering)), renders forecast prose from its rationale. The installation adds Position and Simulate clauses from the delivered member records and saves the exact assembled wording for audit |
| Geographic visualization | Predict | For each grounded market at the requested horizon, render the scheduled forecast or eligible reused or newly computed live result selected under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source) on the map ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer)`](/specs/application/technical/query-service/layered-output-synthesis.md#layered-output-synthesis-producing-the-answer)). Show supported estimates and labeled rate references from an available parent forecast below the grid ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics)) |
| Decomposition graph | Predict | Driver Attribution contribution breakdown ([`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution)), rendered as a driver chart, alongside the baseline and its evidence ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)). The graph is unavailable below the materialized grid's geography, where no causal signal was computed |
| Evidence view, per driver | Predict | driver_evidence in the Rationale Record ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)), populated during Driver Attribution ([`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution)) from the same Driver Signal or model source the computation used |
| Confidence, per reason | Predict, Position, Simulate | [`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package) records forecast components and conflicts in the Rationale Record ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)). [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](/specs/application/technical/query-service/layered-output-synthesis.md#confidence-and-rationale-package-extended) covers the copy on each Position candidate and the separate assessment on each Simulated Outcome. The simulation assessment carries components or the unavailable reasons and input issues. It carries no forecast conflicts. |
| Options frame | Position | Positioning engine ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine`](/specs/application/technical/query-service/layered-output-synthesis.md#positioning-engine)): fixed archetype rules applied to the Predict output and seeded by decision type ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetype seeds`](/specs/application/technical/query-service/layered-output-synthesis.md#archetype-seeds)). Inputs for the selected market are Brand A's current effective price at question time and the competitor's effective prices at forecast origin and target. Consolidation follows simulation ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation`](/specs/application/technical/query-service/layered-output-synthesis.md#option-consolidation)) |
| Outcome comparison | Simulate | Simulation engine ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine)): share, volume and margin models run once per eligible candidate. For these outcomes, category growth compares category units implied by brand volume and volume share with the comparable observed category volume, revenue calculated directly as price times volume |
| Drill-down, granularity within the grid | All | Resolve the narrower scope through the same selector as a direct question. Read its published cell. An eligible live request reuses its matching forecast and rationale or computes on a miss ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics)) |
| Drill-down, granularity below the grid | All | An available parent forecast can support a local estimate or supply a labeled rate for reference. An unavailable local figure carries its reason, including the parent's reason when its forecast is unavailable. Estimates have no local decomposition ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics)) |
| Drill-down, metric pivot | All | The pivot displays a previously computed metric from the retained outcome. A metric that requires new computation starts a new request with its own authorization check ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics)) |
| Decision context shown with every answer | All | [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Session context`](/specs/application/technical/query-service/intent-and-retrieval.md#session-context) accompanies each request. Resolve the authorized unit under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit`](/specs/application/technical/query-service/intent-and-retrieval.md#business-unit). Under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type`](/specs/application/technical/query-service/intent-and-retrieval.md#decision-type), clarify mixed cues before computation. An unambiguous cue overrides the session for this question alone. Return both resolved choices and use the decision to select [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetype seeds`](/specs/application/technical/query-service/layered-output-synthesis.md#archetype-seeds). |
