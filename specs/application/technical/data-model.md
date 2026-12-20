## Core Data Model

### Harmonized quantitative foundation

Syndicated retail data (pricing, volume, share), internal POS and trade history, elasticity models, tax and regulatory tables, and macroeconomic indicators land in a single harmonized environment, versioned and timestamped. Every metric has one canonical definition and one source of truth. This environment is a structured database, the counterpart to the vector database. It offers exact keys, joins, and aggregation, not semantic search. Nearly everything in this file other than the Driver Signal needs those. Exchange rates are ingested here too, as one more macroeconomic indicator. Each Data Vintage ([`§ Core Data Model § Reference and Master Data § Data Vintage`](#data-vintage)) captures them the same way it captures every other input. [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization`](/specs/application/technical/materialization-service/reconciliation.md#currency-normalization) states where and how a rate is used.

This file gathers in one place the structures that the query service, the materialization service, and the control plane reference. Each is defined in prose where it is first produced. This file is their one home, so a later reference cites a field here instead of restating it. Several structures nest inside others. A Positioning Candidate carries its own Rationale Record. It also carries a Simulated Outcome if eligible and simulation completes. A Simulated Outcome carries its own Rationale Record in turn, and so does an Effective Price Forecast.

Field tables define the stored data. Event routing belongs to [`specs/application/technical/predict-computation.md § Predict Computation § Signal route`](/specs/application/technical/predict-computation.md#signal-route), unit resolution to [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit`](/specs/application/technical/query-service/intent-and-retrieval.md#business-unit), and candidate grouping to [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation`](/specs/application/technical/query-service/layered-output-synthesis.md#option-consolidation).

These structures live in separate stores. The Driver Signal lives in the vector database ([`§ Core Data Model § Vector Database Schema`](#vector-database-schema)). The vector database is partitioned into one namespace per business unit, keyed by the Business Unit's stable code. A query against it is scoped by the namespace the connection reaches, not by a filter applied after the fact to a shared index. Every other structure lives in the structured database this section describes: Signal Routing Rule, Rationale Record, Positioning Candidate, Simulated Outcome, Product and Geography Match, Effective Price Forecast, Realized Outcome, Answer Provenance, Delivered Answer, and Review Queue Item. These need exact-key lookups and aggregation rather than similarity search. A Rationale Record cites Driver Signals by reference instead of duplicating them, and that reference is the one place the two stores meet. The Question Intent is the exception to both stores. Each request resolves its own authorized intent. A short-lived cache may reuse the parsing result under the isolation rules in [`specs/application/technical/guarantees-mechanics.md § How the Guarantees Are Achieved Mechanically`](/specs/application/technical/guarantees-mechanics.md#how-the-guarantees-are-achieved-mechanically), and neither store persists it.

Business Unit, Geography and Competitor each have a sequential integer id for structured joins and a stable code for cross-store references. The vector store uses the code because it cannot join against the structured database. The code also identifies the entity to readers. Each entity's code field specifies how to choose that code.

A shared domain reference code contains only uppercase letters, digits, and hyphens. It holds no whitespace and nothing that would need URL encoding. That lets it go straight into a path segment, a query parameter, an API response, or a log line without transformation. These shared domain reference codes are validated and normalized to uppercase at entry. A code locks at its first use by ingested data. First use means the first reference to the entity the code names, from a structured-database foreign key or a vector-store Driver Signal. The code locks because the vector database has no cheap way to cascade a code change across every chunk that already carries the code. In the structured database, only the reference table's row would need to change.

The structured database is a star schema. The Effective Price Forecast is the fact, and Business Unit, Geography, and Competitor are dimensions. This section's surrogate-id-plus-code pattern is what a dimension table is for. Geography stays a star rather than snowflaking into separate Country, State, and Metro tables. A self-referencing parent within the one table supports the country-to-state-to-metro rollup the drill-down needs. It avoids the extra joins a fully normalized hierarchy would add to every query. For an analytical workload, minimizing joins matters more than the storage a snowflake schema would save. The Rationale Record does not flatten into the fact row. Its variable-length fields belong in related tables hung off the fact by foreign key. Horizon is a plain fact attribute, not a dimension. It has only a few fixed values. The data snapshot a forecast was computed against is a small dimension of its own. A Data Vintage table records when each data snapshot was taken and which source data refresh it holds. Many facts share one vintage, and repeating that metadata on every row would be pure redundancy.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition), [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries), [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

### Relational storage conventions

The [`specs/application/technical/database-table-style-guide.md`](/specs/application/technical/database-table-style-guide.md) governs the SQL representation of the structured records in the Core Data Model. The aggregate boundaries determine where its stamps belong. Mutable master data, crosswalks, configuration and review items carry creation and latest-update attribution. Immutable revisions, scored outcomes and audit events retain creation provenance. A stored component shares its owning record's attribution unless its contract gives it an independent write. A forecast's origin and target dates describe calendar days. A source occurrence, computation, receipt or activation keeps its own time and source.

Row writer attribution follows [`specs/application/technical/database-table-style-guide.md § Audit stamps`](/specs/application/technical/database-table-style-guide.md#audit-stamps). Domain event attribution, including a deployment principal, a mapped role or a fixed system identity, follows [`§ Core Data Model § Audit Log § Audit Log Entry § Audit attribution`](#audit-attribution).

The forecast owns its retained rationale. A delivery owns its candidates, their retained copies of the forecast rationale and their optional simulated outcomes, and its answer provenance. Candidate identifiers are unique within the owning delivery and remain meaningful across retries of that delivery. An absent simulated outcome records unavailability. It never defaults its metrics to zero. The receipt is the mutable part of an otherwise retained delivery. Question Intent is request-local. Driver Signal uses the vector-store contract.

The product match and geography crosswalk use source identities in their reconciliation scope. A source product identifier need not be a local product foreign key. A missing counterpart and an unknown matcher version retain the distinct meanings of their fields. Glossary aliases reference an existing governed term and business unit. A unit and spelling resolve to at most one term under the glossary's matching rules. Claim mapping retains separate uniqueness for unit and installation grants.

Materialization owns the retained publication, queued or missed run state and pending outcome-check disposition under [`specs/application/technical/materialization-service/forecast-materialization.md`](/specs/application/technical/materialization-service/forecast-materialization.md). The control plane owns logging expiry and the routing checkpoint under [`specs/application/technical/control-plane-service/control-plane.md`](/specs/application/technical/control-plane-service/control-plane.md). Connector bindings retain opaque references under [`specs/application/technical/secrets-management.md`](/specs/application/technical/secrets-management.md). Release activation and audit retention follow [`specs/application/technical/engineering-and-production-considerations.md`](/specs/application/technical/engineering-and-production-considerations.md). These contracts establish what must survive a restart. Their physical layouts remain open. The issuer and subject used for row attribution come from [`specs/application/technical/identity-and-access.md § Writer identity`](/specs/application/technical/identity-and-access.md#writer-identity).

#### Relationship and query verification

Exercise the parent lookup and deletion path for each fixed-target relationship. Reject a missing required parent, a cross-unit link where the relation is scoped, and a deletion that would invalidate retained evidence. Check existing indexes and their leading columns before proposing additional coverage for either path. For a unit's pinned competitor-label lookup, evaluate the equality filters on unit and competitor and the effective version ordering. For a scored outcome, exercise two writers for the same forecast and verify both observe a single immutable result. For a delivery, verify its public resource ID resolves to the same row after the first accepted receipt and an identical retry.

For the competitor-label lookup, compare the existing index with one that includes the returned label. Evaluate both using the same unit, competitor and version bindings under [`specs/application/technical/database-table-style-guide.md § Uniqueness and performance indexes`](/specs/application/technical/database-table-style-guide.md#uniqueness-and-performance-indexes).

### Vector Database Schema

The one entity stored in the vector database, embedding and structured fields together. It is stored there because retrieving it needs semantic search.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) render this.

#### Driver Signal

Produced by extraction in [`specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction`](/specs/application/technical/materialization-service/driver-signal-extraction.md#vector-and-semantic-mapping-with-structured-extraction), zero or more per ingested qualitative document. A Driver Signal is the durable record behind the qualitative guarantee ([`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes)).

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| signal_id | Stable identifier of one extracted event within the business-unit namespace. Assign once at ingestion and preserve on retry and replay. Events from the same source chunk have distinct identifiers. Use the namespace and signal_id as the durable signal reference. |
| source_type | One of the bounded types: regulatory filing, licensed third-party commentary, or internal analyst note. The ingestion path the document arrived through sets it |
| credibility_tier | Derived directly from source_type, in the order [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do) states, and never judged per document |
| driver_category | One of the qualitative drivers Driver Attribution scores: tax, competitor plans, input costs, or discretionary spending. Elasticity has no qualitative counterpart |
| entity_type | Competitor or Business Unit, identifying the code space used by entity |
| entity | Code of the entity identified by entity_type |
| product_scope | The products covered by the source for this event. Where the source names brands, record their resolved brand codes. Where the source says it covers the entire competitor portfolio or business-unit market, record that coverage explicitly. An unresolved scope is held for review |
| geography | The location the signal concerns, by code |
| business_unit | The Business Unit code this signal is scoped to. Retrieval then never crosses business units sharing one installation |
| event_type | A bounded value within the driver category. Each value has a declared `routes_to` value in [`§ Core Data Model § Pipeline and Answer Artifacts § Signal Routing Rule`](#signal-routing-rule) |
| direction | Increase, decrease, or neutral, as the source document states it |
| magnitude | A reported numeric value or bracket, including an explicit zero. Only a product launch or capacity change sized by the response model can lack a reported magnitude. Preserve that absence separately from zero. [`specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction`](/specs/application/technical/materialization-service/driver-signal-extraction.md#vector-and-semantic-mapping-with-structured-extraction) holds back from forecasts a signal lacking what it needs to be sized |
| reported_unit | The source unit for a reported amount or bracket, including whether the change is in percentage points or currency per unit |
| measurement_basis | The documented base and its source for converting a direct effect to the forecast currency per unit. A direct rate without the applicable base cannot be sized and goes to review |
| effective_date | When the event takes effect, distinct from the document's publish date |
| extraction_confidence | How confident the extraction step is that it parsed the document correctly, separate from credibility_tier |
| extraction_model_version | The version of the driver signal extraction model that produced this record |
| source_citation | A pointer to the underlying chunk in the vector database, the evidence behind the rationale trace |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) renders this.

### Reference and Master Data

The control plane exposes the editable reference data and aliases listed in [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path). The pipeline records its own snapshots of the inputs it uses.

#### Business Unit

A reference table, not a per-instance record, with one row per business unit the installation hosts.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated integer primary key for local joins |
| code | A short code assigned at registration and locked at first use under the foundation's code rule. Renaming a unit preserves its locked code. A retired code cannot be reused. It is the natural key in the vector database and anywhere legibility matters |
| name | Display name |

[`§ Core Data Model § Reference and Master Data § IdP Claim Mapping`](#idp-claim-mapping) records which IdP claims map to this business unit, and with what role. That mapping is not a field here. One business unit can have several claims mapping to it at different roles.

#### Geography

A reference table, with one row per geography the harmonized foundation or the materialized grid references. Every price, price gap, and revenue figure computed at a geography is denominated in that geography's resolved currency. [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization`](/specs/application/technical/materialization-service/reconciliation.md#currency-normalization) converts any input reported in another currency, once. Queries and reports keep figures in each geography's resolved currency. Across geographies with different currencies, the report shows separate figures and omits a combined total.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated integer primary key |
| code | ISO 3166-1 for a country. ISO 3166-2 for a state or province. A unique stable assigned code for each metro and county |
| name | Display name |
| currency | ISO 4217 currency code. A geography with a value here resolves to that value. A geography with no value here resolves to its nearest ancestor's. The Geography table rejects a row with a null parent_geography_id and a null currency on insert or update. The walk up the hierarchy then always terminates. In the ordinary case, a whole country shares one currency, set once at the country row and inherited by everything beneath it. The rare country that uses more than one currency across its regions overrides it at whichever level needs one. [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics) states how a below-grid drill-down allocation's currency is set |
| parent_geography_id | Self-referencing foreign key. A county references its containing metro where one is mapped and otherwise its state. A metro references its state. A state references its country. A country has no parent |

#### Competitor

A reference table, with one row per competitor in scope for any business unit.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated integer primary key |
| code | A public ticker symbol where the competitor has one. An assigned code where it has none |
| name | Shared canonical name and display fallback for units without a local label |

#### Business unit competitor label

The versioned association has a composite key of business unit, competitor and effective configuration version. Both references use the integer keys of their respective parents. There is at most one effective label for each unit and competitor at a given unit configuration version. Resolve the version pinned by the request. This label supplies the unit's competitor name after the rename described in [`specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management`](/specs/application/product/tenant-administration/reference-data-management.md#reference-data-management).

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| business_unit_id / competitor_id | Foreign keys identifying the unit and its shared competitor. The label covers every tracked brand of that competitor in this unit |
| effective configuration version | The unit revision at which this value takes effect. A later revision supersedes it for new requests |
| display label | The unit's displayed name. If the unit has never supplied a label, use the canonical competitor name |

#### Tracked brand membership

The governed reference set identifies the brands each business unit tracks. A membership revision is an immutable set for one unit. Resolve the revision effective at the run's start. Retain its identifier on the publication.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| business_unit_id / revision | The unit and revision owning this set. Effective intervals for successive revisions in one unit are disjoint, with an inclusive UTC start and exclusive end |
| competitor_id / brand_code | The unit, revision, competitor reference and stable brand code form the composite membership key. Removing the pair from a later revision preserves earlier membership |

#### Entity Alias

Source names and codes can resolve to an existing Competitor, Business Unit or Geography. The crosswalk associates each alias with the reference row that owns the entity's stable identity.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| alias_text | The name or code as it appears in a specific source, not yet resolved |
| entity_type | Competitor, Business Unit or Geography, the reference table that contains the target row |
| entity_id | Required integer target key interpreted with entity_type. The writer validates the row in the selected table within the authorized scope. A single database foreign key cannot select a table by entity_type |
| source_channel | The ingestion channel or source type that uses this alias, where known |
| business_unit_id | Required for a Geography correction. Identifies the unit whose future input may resolve through this alias. Competitor and Business Unit aliases retain their existing scope. |

The geographic lookup key consists of the authorized business unit, source channel and incoming alias text. An unspecified channel matches only an unspecified channel. Canonical codes retain precedence. An alias lookup requires the captured unit and matches its complete key. A lookup in one unit cannot use another unit's mapping. [`§ Core Data Model § Reference and Master Data § Geography correction registration`](#geography-correction-registration) defines registration.

Target retirement preserves the referenced row. Serialize alias creation and target deletion so that a referenced target cannot be physically removed while any alias still resolves to it. A Geography correction requires an existing business unit through its separate integer foreign key. Concurrent registrations enforce the geographic lookup key even when source_channel is null.

Adding an alias leaves the reference row, its code, indexed signals, materialized cells and retained deliveries intact. A rebrand preserves the competitor's history under the same identity. The display name can change independently. The source spelling in alias_text can contain spaces, punctuation or mixed case. The canonical code follows [`§ Core Data Model § Harmonized quantitative foundation`](#harmonized-quantitative-foundation).

#### Geography correction registration

Register a corrected code against an existing geography under the administrator's authorized unit. Enforce [`specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management § Geography registration`](/specs/application/product/tenant-administration/reference-data-management.md#geography-registration). Apply the decision atomically, including when two registrations race for the same geographic lookup key in [`§ Core Data Model § Reference and Master Data § Entity Alias`](#entity-alias).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Shadows another canonical geography code?, Current mapping \
**Input Values:**
  - Current mapping: "absent", "same target", "different target"

| Shadows another canonical geography code? | Current mapping | Registration result |
|---|---|---|
| true | - | Reject the correction |
| false | "absent" | Register the geography for this key |
| false | "same target" | Return the existing mapping |
| false | "different target" | Reject the correction and keep the original mapping |

#### Glossary Term

This installation-wide table holds one entry per governed term. [`specs/application/technical/glossary-and-grounding.md § Guaranteed grounding`](/specs/application/technical/glossary-and-grounding.md#guaranteed-grounding) specifies how a question resolves those terms.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated integer reference-table primary key |
| term | Unique governed lookup name: effective price, price gap, relative price index, category growth, and the rest of the governed vocabulary |
| resolves_to | The schema field or model endpoint this term maps to |

The governed vocabulary has no contract for a numeric application enum.

Adding a term here is an application release. It changes the governed vocabulary itself. A business unit's alternate phrasing for a term already declared here belongs in [`§ Core Data Model § Reference and Master Data § Glossary Alias`](#glossary-alias) instead, never in a new row of this table.

#### Glossary Alias

A many-to-one crosswalk: several aliases can resolve to one Glossary Term. It follows the same reconciliation pattern as Entity Alias, applied to business vocabulary instead of entity names.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| alias_text | The phrasing as it appears in a business unit's usage, not yet resolved |
| term_id | Required integer foreign key to Glossary Term. Resolve a governed name to the local key when loading an alias across environments. |
| business_unit_id | Foreign key to Business Unit. An alias is scoped to the business unit that registered it, unlike the governed term itself |

#### Data Vintage

A dimension, with one row per data snapshot the pipeline has ever computed against. [`§ Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](#effective-price-forecast), [`§ Core Data Model § Pipeline and Answer Artifacts § Realized Outcome`](#realized-outcome), and [`§ Core Data Model § Pipeline and Answer Artifacts § Answer Provenance`](#answer-provenance) reference it.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated bigint primary key |
| computed_at | When this data snapshot was taken |
| source_data_snapshot | The identifier of the underlying competitor data refresh this vintage was computed against |

#### IdP Claim Mapping

For a grant with a business unit, require a unique (claim value, role, business unit) and a null installation permission. For a grant with null business unit, require a unique (claim value, role, installation permission), treating two absent permissions as equal. Two distinct authorized installation permissions can coexist. An absent permission conveys no permission by default. The installation creation grant confers no unit role.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| claim_value | The claim or group value the client's IdP asserts |
| business_unit_id | Foreign key to Business Unit. Null for installation-scoped grants ([`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated), [`specs/application/technical/identity-and-access.md § Platform admin access`](/specs/application/technical/identity-and-access.md#platform-admin-access)) |
| role | One of the roles in [`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles). Stored values are query_user, control_plane_admin, identity_admin, or platform_admin |
| installation_permission | For a unit creation grant, register_business_unit with control_plane_admin and a null business_unit_id. Absent for ordinary unit grants |

Identity admin is the role that can edit this table. An Identity admin claim is scoped as [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated) states. Self-service management of that claim belongs to the client's identity team, not to any single business unit's data steward.

Each claim needs a mapping for each unit it grants access to. Combine the person’s claims under [`specs/application/product/identity-and-access/identity-administration.md § Identity Administration`](/specs/application/product/identity-and-access/identity-administration.md#identity-administration). Even access to every existing unit excludes a newly created unit until a mapping grants access under [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated).

### Pipeline and Answer Artifacts

Structures the query and materialization services produce as they compute and package an answer. Each is defined in prose where it is first produced, and gathered here for its canonical field list.

#### Signal Routing Rule

Declared as a governed table, not per-instance data, with one entry per bounded event type in the [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Event Type Taxonomy`](/specs/application/product/answer-engine/predict.md#event-type-taxonomy). The product section is the complete membership and routing contract. This schema states only the fields each stored rule carries.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated integer reference-table primary key |
| event_type | Unique governed lookup key. The bounded name of an event type declared in the [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Event Type Taxonomy`](/specs/application/product/answer-engine/predict.md#event-type-taxonomy) |
| driver_category | The category declared for this event type in the product taxonomy |
| routes_to | The single consumer assigned to this event type in the product taxonomy |

#### Rationale Record

Produced by the confidence and rationale package ([`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package)) for the Predict output. Composition varies from there, as [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](/specs/application/technical/query-service/layered-output-synthesis.md#confidence-and-rationale-package-extended) sets out. A Positioning Candidate's record is that same one. A Simulated Outcome has a record of its own. That record never carries driver_contribution_breakdown, driver_evidence, baseline, baseline_evidence or conflicts. Those fields are specific to the Predict computation and have no equivalent for a model-based simulation output. A Simulated Outcome's confidence_components follow the extended package. Predict and Position share the components of the Predict package.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| retrieval_trace | What was pulled, from where, and as of when, for every input this answer depended on |
| driver_contribution_breakdown | The full per-driver breakdown from Driver Attribution, covering every driver, not only the largest. These are the values the decomposition graph renders. Each contribution is in the resolved currency of the forecast's geography |
| driver_evidence | For each driver retain the signals and model calls actually used, even when its net contribution is zero. Elasticity records its model and version. Competitor plans with a qualifying trigger records the trigger and the response model that sized it. Without a trigger it records no call and explains the absence. Keep the original signed amount from each model or conversion alongside its rounded effect. For a reported zero, zero model estimate, zero rubric weight or offsetting effects, retain the references, signed effects and weight that explain the result. |
| confidence_score | The overall confidence attached to this answer or candidate |
| scoring_date | For a forecast, the UTC calendar date its original Predict calculation began. For a Simulated Outcome, the scoring date its own confidence calculation used. An unavailable original date remains unknown. |
| unavailable_reason | For a Simulated Outcome, the list of all reasons the shared score is unavailable. Empty after successful scoring. |
| input_issues | For a Simulated Outcome, one entry per failed check with model name, version and reason. Keep the original values and missing inputs with the validation evidence for each version. The list is empty when no model check fails and remains readable without a confidence score. On both scoring paths the rationale retains the full checked registry entries, the parent score or its absence, and the scoring rubric version and weights. |
| low_confidence_warning | The forecast's retained warning decision under [`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package § Forecast confidence warning`](/specs/application/technical/predict-computation.md#forecast-confidence-warning). A Positioning Candidate inherits its forecast's assessment. |
| confidence_warning_threshold | The comparison value from the forecast's pinned scoring rubric, saved with the final score and the corresponding rubric version |
| confidence_components | Predict records the applicability, score, effective weight and supporting evidence for each component. For a forecast using qualitative signals, the evidence identifies the lowest-tier contributing sources, the snapshot and signal dates used for freshness, and any flagged conflicts. With no contributing signals, the record identifies snapshot freshness as the sole basis of the score and carries the reason "No qualitative signals contributed" for the two inapplicable components. A Positioning Candidate inherits this record. An unscored Simulated Outcome has no component scores. A scored Simulated Outcome identifies the models that determined model confidence and model freshness and records whether the parent candidate's score lowered its score. |
| baseline | The baseline move and its direction, from [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast [Step: 5]`](/specs/application/technical/predict-computation.md#baseline-forecast) and [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast [Step: 6]`](/specs/application/technical/predict-computation.md#baseline-forecast), in the resolved currency of the forecast's geography. The baseline and driver_contribution_breakdown together sum to the forecast's move |
| baseline_evidence | What the baseline was built from, which a Query user sees on opening the baseline ([`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do)). It holds the pinned component history, forecast window, list-price and promotional-depth model versions and validation dates, and the baseline Driver Signals. For the rebate and surcharge, it identifies the applicable term or the dated observation carried forward and the per-unit amount used |
| conflicts | Each conflict [`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution) flagged: the baseline's direction, the disagreeing Driver Signal and the individually rounded weighted effect used to flag it. The driver_contribution_breakdown holds the aggregated contributions used in the forecast. Empty when none was flagged |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

#### Question Intent

Produced by intent parsing and decoupling ([`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling`](/specs/application/technical/query-service/intent-and-retrieval.md#intent-parsing-and-decoupling)).

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| metric | The quantity the question is about, price by default |
| business_unit | Resolved by the Decision Table in [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit`](/specs/application/technical/query-service/intent-and-retrieval.md#business-unit) |
| entities | The competitor and brand the question concerns, resolved against the glossary, by code once resolved |
| geography | The location scope of the question, by code once resolved |
| horizon | The time window the forecast is asked for |
| decision_type | Strategic or tactical, settled by [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type`](/specs/application/technical/query-service/intent-and-retrieval.md#decision-type) from the question's decision words or the kind of decision the request carries. It decides which archetypes the positioning engine seeds |
| granularity | The geographic or metric level implied by the question, validated against the glossary before anything executes |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) renders this.

#### Positioning Candidate

The positioning engine ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine`](/specs/application/technical/query-service/layered-output-synthesis.md#positioning-engine)) produces one candidate per eligible strategy. Its effective price, available gap and index and inherited forecast rationale implement [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit). The candidate retains its identity through [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation`](/specs/application/technical/query-service/layered-output-synthesis.md#option-consolidation).

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| archetype | Hold, Match, Close the Gap, or Diverge |
| candidate_id | Stable within this Delivered Answer and equal to the canonical archetype code (Hold, Match, Close the Gap, or Diverge), once per seed. All membership, call and evidence references use this code scoped by the delivery ID, including when simulation is unavailable. Display labels are recorded separately |
| comparison_status | For each price or comparison, its availability and reason, including an unresolved product or geography match or an unusable price base. Available values are calculated before presentation rounding |
| resulting_effective_price | Brand A's price under this archetype's rule, at the query's geography and horizon, in that geography's resolved currency |
| price_gap | Absolute difference in the geography's currency when the comparison is available |
| relative_price_index | Unitless candidate index when the forecast denominator supports it |
| rationale | Forecast Rationale Record attached unchanged so the reader can inspect the original confidence and drivers on the candidate ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](/specs/application/technical/query-service/layered-output-synthesis.md#confidence-and-rationale-package-extended)) |
| simulated_outcome | A Simulated Outcome specific to this candidate. Leave it null for every candidate ineligible under [`specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business`](/specs/application/product/answer-engine/simulate.md#simulate-what-follows-for-the-business). Preserve the missing price or unresolved match reason in comparison_status even when other candidates finish. Also null when simulation did not complete for this answer, the outcome [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run [States.State: simulate_failed]`](/specs/application/technical/engineering-and-production-considerations.md#question-run). The forecast and this candidate still stand on their own in that case |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) renders this.

#### Simulated Outcome

The outcome records the measures shown under [`specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business`](/specs/application/product/answer-engine/simulate.md#simulate-what-follows-for-the-business). The simulation engine produces one outcome per eligible candidate ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine)). Calls for different candidates may run in parallel.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| share | Projected Brand A volume share, expressed as a fraction of category units in the candidate's market and target period, from the pinned share-response model |
| volume | Projected Brand A physical units for this candidate and target period, from the pinned volume model |
| category_growth | Percent change in total category units from the comparable prior-year category volume. An available figure carries the projected brand volume, volume-share fraction, implied category units and reference vintage, market, period and physical unit. An unavailable figure carries an unavailable reason in their place. |
| metric_evidence | For each projected field, the candidate ID, value, availability, unit, period and referenced source inputs or versioned model call. For a derived figure preserve the input values and the derivation. For a model output preserve the pinned model version, inputs and output |
| revenue | Projected revenue in the resolved currency of the query’s geography, calculated by [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine [Step: 3]`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine) |
| margin | Projected margin impact, from the margin model |
| rationale | A Rationale Record scoped to Simulate, computed by [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](/specs/application/technical/query-service/layered-output-synthesis.md#confidence-and-rationale-package-extended) |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) renders this.

#### Product and Geography Match

Produced by reconciliation ([`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation`](/specs/application/technical/materialization-service/reconciliation.md#product-and-geography-reconciliation)). The two are related but distinct structures.

**Table Name:** Product Match \
**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| competitor_product_id | The competitor's own product identifier, as reported in syndicated data |
| brand_a_product_id | Brand A's corresponding internal product identifier. Nullable when no counterpart exists, the whitespace case |
| match_confidence | Null for a whitespace result. Otherwise records how confident the match is. A low-confidence match is flagged for review rather than forced through |
| match_method | Structured attribute matching or semantic matching when a counterpart was found. Null for a whitespace result |
| status | Disposition returned by the product-matching algorithm in [`specs/application/technical/materialization-service/reconciliation.md`](/specs/application/technical/materialization-service/reconciliation.md). A whitespace result retains its source product and has no matched counterpart |
| matcher_version | Registry version returned by the semantic matcher for this result. Structured and whitespace results have no semantic version. A legacy semantic result without version evidence reports unknown. |

**Table Name:** Geography Crosswalk \
**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| business_unit_id | Required integer foreign key to the unit whose source observations use this mapping |
| source_channel | Provider supplying the regional code within this unit |
| source_region_code | The provider's regional code within that source |
| geography_id | Required integer foreign key to the Geography reference table entry the source region normalizes to. [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Geography normalization`](/specs/application/technical/materialization-service/reconciliation.md#geography-normalization) determines which competitor markets qualify for the forecast grid. |

Only a resolved mapping supplies a crosswalk row. Until resolution retain the reported code and observation identity under [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review`](/specs/application/technical/materialization-service/reconciliation.md#source-geography-review). Apply [`§ Core Data Model § Reference and Master Data § Geography correction registration`](#geography-correction-registration) to each registration attempt.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) renders this.

#### Effective Price Forecast

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id / publication_id | Generated bigint forecast key and its publication reference. These identify the immutable forecast and the manifest that supplied its membership, vintage and model pins |
| competitor_id / business_unit_id | Foreign keys to the Competitor and Business Unit reference tables. Both belong to the exact lookup key |
| brand_code | For a live forecast, the brand Question Intent resolved. For a batch forecast, the scheduled cell's brand. Include this code in the stored key, lookup, and repeatability trace. It keeps two grid cells differing only by brand distinct |
| geography_id | Foreign key to the grounded geography whose prices this forecast models. An estimate allocated to a finer geography references the forecast for the grounded parent |
| horizon | Supported horizon actually computed at the pinned vintage. A scheduled cell takes its horizon from the publication manifest. An eligible live miss uses the resolved horizon of the question |
| computed_via | Origin of computation, batch or live. Retained deliveries identify which questions used the forecast |
| origin_date / target_date / window_start / window_end | Dates resolved by [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-period). Both batch and live forecasts preserve the exact interval |
| measurement_basis | Effective-price series, metric, resolved currency, physical unit, period aggregation and pinned observation calendar used for that interval |
| data_vintage_id | Foreign key to the Data Vintage dimension ([`§ Core Data Model § Reference and Master Data § Data Vintage`](#data-vintage)), the data snapshot this forecast was computed against |
| application_version | Same meaning as in Answer Provenance ([`§ Core Data Model § Pipeline and Answer Artifacts § Answer Provenance`](#answer-provenance)). A batch row captures it once, at materialization time. A live row records the version captured for the resolved question under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval). It is never updated afterward, the same non-mutation discipline applied to the forecast itself |
| forecast_model_versions | The complete map of Predict model names to versions pinned for the grid publication, including conditional models. The publication and each live or scheduled forecast store the same map. It is the model component of the exact lookup and uniqueness key |
| model_versions | Same meaning as in Answer Provenance ([`§ Core Data Model § Pipeline and Answer Artifacts § Answer Provenance`](#answer-provenance)), captured when this row is produced. This is the execution trace. Scoped to only the forecasting and driver attribution models this row's Predict computation invoked |
| business_unit_configuration_version | Same meaning as in Answer Provenance ([`§ Core Data Model § Pipeline and Answer Artifacts § Answer Provenance`](#answer-provenance)), taken from the batch manifest for a scheduled cell or from the question capture under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval) for a live forecast. A stale cell, batch or live, can then report the configuration version it was produced under, instead of silently reflecting whatever configuration is current when it is later read |
| forecast | Direction of the effective price move, and the move itself, signed. The size of the move is its magnitude. Magnitude is denominated in geography_id's resolved currency ([`§ Core Data Model § Reference and Master Data § Geography`](#geography)), already normalized in [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Currency normalization`](/specs/application/technical/materialization-service/reconciliation.md#currency-normalization), whatever currency the underlying data feed originally reported |
| confidence_interval_lower / confidence_interval_upper | Lower and upper bounds on the forecast move, expressed in the geography's resolved currency. Driver Attribution places the forecasting models' combined offsets around the move ([`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution [Step: 11]`](/specs/application/technical/predict-computation.md#driver-attribution)). The attached Rationale Record explains the forecast's confidence score ([`§ Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](#rationale-record)). |
| starting_effective_price | The competitor's current effective price this forecast's move starts from, as [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast [Step: 5]`](/specs/application/technical/predict-computation.md#baseline-forecast) takes it, in geography_id's resolved currency. It is kept so the realized move can be measured from the same start |
| dead_zone_threshold | The stable-price threshold in [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings) from the configuration version recorded for this forecast, the one [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast [Step: 6]`](/specs/application/technical/predict-computation.md#baseline-forecast) applied. It is kept so this forecast is always judged by that threshold |
| rationale | A Rationale Record for this forecast, retrieved as a lookup rather than recomputed for any query landing inside the grid |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

#### Delivered Answer

The query service commits each Delivered Answer with its question audit entry, provenance and any new forecast bundle under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance). The delivery links to the selected forecast, including on an exact live hit or a published result. It preserves the stages completed for this question. [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run) determines the outcome. [`§ Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries`](#question-outcomes-and-deliveries) determines whether that outcome carries a delivery.

[`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility) uses this record to show the committed answer and its receipt status to the authorized administrator.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated bigint primary key |
| resource_id | Required unique immutable UUIDv4 for this answer, exposed as `resourceId` under the [`specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries`](/specs/application/technical/rest-api-style-guide.md#requests-and-retries) identity convention |
| effective_price_forecast_id | Bigint foreign key to the Effective Price Forecast ([`§ Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](#effective-price-forecast)) this answer was built on. Always populated. A Delivered Answer exists only once Predict has completed |
| brand_a_price_observation | The question’s own Brand A price as displayed, currency, unit, observation date and immutable source reference, or the recorded reason the price was unavailable. Retain this independently of candidates and narrative, including on forecast reuse. Absence on a legacy delivery means unknown evidence |
| positioning_candidates | The set of Positioning Candidates ([`§ Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate`](#positioning-candidate)) generated, each already carrying its own Rationale Record per the Positioning Candidate definition. A candidate's `simulated_outcome` field is null when the outcome was [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run [States.State: simulate_failed]`](/specs/application/technical/engineering-and-production-considerations.md#question-run). This whole field is empty when the outcome was [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run [States.State: position_failed]`](/specs/application/technical/engineering-and-production-considerations.md#question-run) |
| decision_type | The kind of decision this answer was given for, the session's or the question's. It is shown with the answer under [`specs/application/product/answer-engine/decision-context.md § Decision Context`](/specs/application/product/answer-engine/decision-context.md#decision-context) and is the one the answer's candidates were seeded by |
| client_received_at | First accepted authenticated receipt for this delivery. Nullable timestamptz. Under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance), a null time means unconfirmed, including for historical deliveries. Repetition preserves the first receipt time and produced_at. [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification) uses this time to verify receipt |
| requested_geography_id / allocation_basis | Foreign key to the originally requested Geography, including a county. Retain the grounded parent, and the basis for each local quantity or ratio. Preserve numerator, denominator, sources and units for estimated rates, and identify values shown solely as parent references. Mark an unknown legacy scope unavailable |
| submitted_question | The text the Query user submitted for this delivery. The linked `question_asked` audit entry supplies the original actor and business unit used by [`specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer`](/specs/application/technical/identity-and-access.md#reopening-a-retained-answer) to check Query access. Purge the text with that answer. For an older delivery without this field, show that the original wording is unavailable |
| rendered_narrative | Exact assembled wording with the missing-stage labels or fallback text specified by [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior) |
| grouping_status | Recorded result of option consolidation for this delivery, independent of narration |
| grouping_failure_reason | Reason recorded on retries_exhausted independently of rendered wording. Null otherwise. [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior) governs what the unit's Control plane admin sees on reopening |
| displayed_options | The ordered groups actually delivered. Each group holds its ordered candidate IDs and the strategy labels shown at delivery. Each member refers to the immutable delivered candidate and its outcome where available. Predict-only deliveries store an empty list. Deliveries with Position and unavailable Simulate store individually labeled candidates in their delivered order |
| narrative_evidence | Each delivered numeric claim identifies its source record and field and retains the wording shown. A forecast claim references the forecast or its rationale. A candidate claim references its delivery-scoped candidate ID. A group claim references the displayed group and contributing member IDs. Forecast-only claims require no candidate. Stored figures stay in the candidate, outcome and rationale records |
| application_version | This delivery's own Answer Provenance ([`§ Core Data Model § Pipeline and Answer Artifacts § Answer Provenance`](#answer-provenance)), captured directly when this row is produced |
| model_versions | Versions of numeric models invoked for this delivery, including simulation calls. A stored forecast adds no Predict invocation. The application version identifies the positioning rules |
| language_model_versions | Same Answer Provenance capture: every language model this delivery called |
| business_unit_configuration_version | Same Answer Provenance capture |
| data_vintage_id | Same Answer Provenance capture: the Data Vintage ([`§ Core Data Model § Reference and Master Data § Data Vintage`](#data-vintage)) used for this delivery’s fresh computation |
| produced_at | When this row was created |

Under [`specs/application/technical/guarantees-mechanics.md § How the Guarantees Are Achieved Mechanically`](/specs/application/technical/guarantees-mechanics.md#how-the-guarantees-are-achieved-mechanically), compare numeric results at matching inputs and pins. A fresh question has its own delivery identity, timestamps, receipt and wording. Reopening reads the saved answer. Even when two requests race for the same live key, both committed deliveries reference the winner and preserve only downstream results based on that winner.

Use the evidence retained for this delivery when reporting grouping history under [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior). A successful result can consist entirely of individual options.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Grouping history captured?, Simulate completed?, Grouping succeeded?

| Grouping history captured? | Simulate completed? | Grouping succeeded? | Grouping status |
|---|---|---|---|
| false | - | - | Unknown |
| true | false | - | not_attempted |
| true | true | true | succeeded |
| true | true | false | retries_exhausted |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) renders this.

#### Realized Outcome

The immutable scored comparison is produced by [`specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check`](/specs/application/technical/materialization-service/forecast-materialization.md#realized-outcome-check). After a check, pending and unevaluable comparisons use the separately retained check disposition. Its optional signed error records a known difference even when no verdict can be assigned. Where an older disposition has no recorded error, that value is unknown. [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy) displays the verdict for a scored comparison. It displays the reason when a forecast cannot be evaluated. Before the first check, [`specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Initial comparison`](/specs/application/technical/query-service/evidence-and-accuracy-reporting.md#initial-comparison) supplies the report state without creating a check record.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| effective_price_forecast_id | Required unique bigint foreign key to the forecast. Concurrent insertions return the stored winner |
| window_start / window_end / source_references | Compared interval and the observations used from the selected actuals vintage |
| actual_effective_price / realized_move | Observed price on the forecast's measurement basis and its difference from the original starting price |
| forecast_error | The forecast's move less the realized move, both measured from the forecast's starting_effective_price, in the same resolved currency as the forecast it evaluates. It is not an absolute value. An over-forecast and an under-forecast can then be told apart |
| verdict | Right, Right direction, or Wrong, set by [`specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check`](/specs/application/technical/materialization-service/forecast-materialization.md#realized-outcome-check) |
| realized_data_vintage_id | Foreign key to the Data Vintage the actual figure came from, distinct from the vintage the original forecast used |
| computed_at | When this comparison was computed |

#### Answer Provenance

Read the two records together under [`specs/application/technical/guarantees-mechanics.md § How the Guarantees Are Achieved Mechanically`](/specs/application/technical/guarantees-mechanics.md#how-the-guarantees-are-achieved-mechanically). The forecast selected by [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source) keeps its original application, model and configuration versions, data vintage, scoring date and confidence on both published and exact live reuse. Each Delivered Answer records its own orchestration, settings, data and actual calls. Position and Simulate use the versions current for this question when reached. A live miss records the new forecast's provenance when computed.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| application_version | The orchestration and logic version that produced this answer |
| model_versions | The version of every model invoked whose output is part of the numeric-determinism contract, one entry per model called. The narrative rendering model's version is recorded in language_model_versions instead. That model's prose is not required to be identical across calls |
| language_model_versions | The provider and dated version of each language model that served this answer, one entry per kind of call it made, reasoning over the question and narrative rendering among them ([`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#frontier-models)). Each is Acme AI's own hosted model or a frontier provider's ([`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)). Kept apart from model_versions. These calls' output is not part of the numeric-determinism contract. Kept apart, the record shows which model served an answer without making its prose a repeatability promise |
| business_unit_configuration_version | The version of this business unit's settings that shape an answer, keyed by business unit code for legibility in an audit trail, and raised as [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance) describes. The installation-wide governed vocabulary and archetype rules change only with application_version ([`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path)) |
| data_vintage_id | Foreign key to the Data Vintage dimension ([`§ Core Data Model § Reference and Master Data § Data Vintage`](#data-vintage)), the snapshot used by the computation this record describes |

#### Review Queue Item

A review item is a mutable entity with a generated bigint primary key. Only a permitted transition changes its state and update stamp. A durable review item identifies a low-confidence product match, an observation awaiting geography resolution or an ambiguous or incomplete document extraction ([`specs/application/technical/materialization-service/driver-signal-extraction.md § Vector and semantic mapping, with structured extraction`](/specs/application/technical/materialization-service/driver-signal-extraction.md#vector-and-semantic-mapping-with-structured-extraction)). These are the cases [`specs/application/product/tenant-administration/review-queues.md`](/specs/application/product/tenant-administration/review-queues.md) commits to the client reviewing. For unresolved geographies, [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review`](/specs/application/technical/materialization-service/reconciliation.md#source-geography-review) defines the evidence key, the permitted resolution, and the effect on future computations. A conflicting registration makes no transition. Users see low confidence directly under [`specs/application/technical/guarantees-mechanics.md § How the Guarantees Are Achieved Mechanically`](/specs/application/technical/guarantees-mechanics.md#how-the-guarantees-are-achieved-mechanically).

Enforce one item per unit, review kind and evidence key, including concurrent delivery. For a product match use the source, competitor product identifier and data vintage. For an extraction use the source document revision and event location within that revision. For geography use the source observation key in [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Source geography review`](/specs/application/technical/materialization-service/reconciliation.md#source-geography-review). Redelivery returns the existing item without changing its state or stamp.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| flagged | The producer found an uncertain product match, an unresolved source geography, or an ambiguous or incomplete extraction. The item awaits its unit reviewer. | true | false |
| under_review | A Control plane admin has opened the item | false | false |
| resolved | A reviewer has confirmed the underlying record needed no change, corrected it, or supplied the figure it was missing. The record is used | false | true |
| dismissed | A reviewer has found the underlying record cannot be made usable, such as an incomplete extraction whose missing fact no source states. The record stays unused | false | true |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| flagged | under_review | A Control plane admin opens the item |
| under_review | resolved | The reviewer confirms the product match |
| under_review | resolved | The reviewer confirms the source geography |
| under_review | resolved | The reviewer confirms the extraction |
| under_review | resolved | The reviewer successfully corrects the product mapping |
| under_review | resolved | The reviewer successfully registers the geography correction |
| under_review | resolved | The reviewer corrects the extraction |
| under_review | resolved | The reviewer supplies the missing figure |
| under_review | dismissed | The reviewer dismisses an unusable product match |
| under_review | dismissed | The reviewer dismisses an unusable geography observation |
| under_review | dismissed | The reviewer dismisses an unusable extraction |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) renders this.

### Audit Log

#### Audit Log Entry

The audit log records
- Acme AI's Platform admin access against an installation, whether through a federated claim or break-glass credentials;
- a Query user's question;
- a Control plane admin's or an Identity admin's change to what they govern;
- an elected installation release applied by either a named Platform admin or the client infrastructure team;
- a completed retention purge for the installation, including a scan that removed no entries;
- an installation's record of its effective external model destinations ([`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)).

All are governed the same way, per [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance). Break-glass retrieval also has its own vault-native audit trail ([`specs/application/technical/secrets-management.md § Secrets management`](/specs/application/technical/secrets-management.md#secrets-management)). Platform admin actions include accessing the application logs and traces that [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance) describes separately.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| id | Generated bigint primary key |
| actor | Event actor, independent of the row writer. The identity selected by [`§ Core Data Model § Audit Log § Audit Log Entry § Audit attribution`](#audit-attribution). |
| actor_role | The responsible role paired with actor by [`§ Core Data Model § Audit Log § Audit Log Entry § Audit attribution`](#audit-attribution). |
| purge_run_id | The installation's durable string identifier for a completed `retention_purge`. Require it on every new purge entry and enforce uniqueness among recorded run identifiers. Other actions leave it null. Preserve a historical run identifier only when supported by the original completion evidence. A missing historical link stays null and cannot be inferred from the event ID or cutoff. |
| purge_cutoff | The UTC cutoff applied by this `retention_purge` run ([`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge`](/specs/application/technical/engineering-and-production-considerations.md#audit-log-purge)). Reports read the greatest applied cutoff and retained activity at one consistent snapshot |
| action_type | Allowed actions include only onboarding, upgrade, diagnostic support session, diagnostic log access, pinned_versions_viewed, accuracy_report_viewed, question_asked, configuration_changed, retention_purge, frontier_models_changed. pinned_versions_viewed is a Platform admin's read of the installation's pinned versions ([`specs/application/technical/control-plane-service/control-plane.md § Control Plane`](/specs/application/technical/control-plane-service/control-plane.md#control-plane)). accuracy_report_viewed records a Platform admin’s read of the installation report under [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy). frontier_models_changed is an installation's record of a change to effective call kinds, providers or dated versions, or its first provider-qualified baseline after migration ([`specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § Routing revision history`](/specs/application/technical/control-plane-service/control-plane.md#routing-revision-history)). |
| business_unit_id | Business Unit foreign key or null as determined by [`§ Core Data Model § Audit Log § Audit Log Entry § Audit scope`](#audit-scope) |
| occurred_at | When the action took place |
| outcome | Result under [`§ Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries`](#question-outcomes-and-deliveries) |
| delivered_answer_id | Nullable foreign key under [`§ Core Data Model § Audit Log § Audit Log Entry § Question outcomes and deliveries`](#question-outcomes-and-deliveries) |
| changed_field | Configuration surface from [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path) when applicable under [`§ Core Data Model § Audit Log § Audit Log Entry § Recorded changes`](#recorded-changes) |
| previous_value / new_value | Comparable values or null under [`§ Core Data Model § Audit Log § Audit Log Entry § Recorded changes`](#recorded-changes) |
| upgrade_attempt_id | For an upgrade, the installation's unique identifier of the elected deployment attempt. At most one terminal upgrade entry per attempt. Absent on legacy entries and other actions. |
| upgrade_versions | For a successful upgrade, the observed application version and the complete effective model pins keyed by model or call kind, with provider-qualified external versions. Captured once at activation for [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades). Absent for failures, other actions and historical entries where the versions were never captured. Show uncaptured versions as unknown without inferring them from current pins. |
| routing_revision | Installation configuration revision acknowledged by this frontier_models_changed entry. Unique within the installation. Absent on legacy entries and other actions. |

##### Audit attribution

Choose the responsible identity independently of the process that writes the row. For emergency support the authorized access path supplies the local break-glass identity.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Action type, Upgrade operator, Question denied for lack of Query user access?

| Action type | Upgrade operator | Question denied for lack of Query user access? | actor | actor_role |
|---|---|---|---|---|
| upgrade | Acme AI | - | Authenticated named Platform admin | platform_admin |
| upgrade | Client infrastructure | - | Authenticated client deployment principal | client_infrastructure |
| retention_purge | - | - | Fixed system identity | platform_admin |
| frontier_models_changed | - | - | Fixed system identity | client_infrastructure |
| question_asked | - | true | Authenticated identity | null |
| question_asked | - | false | Authenticated identity | Mapped role used for the request |
| accuracy_report_viewed | - | - | Authenticated named Platform admin | platform_admin |
| "onboarding", "diagnostic support session", "diagnostic log access", "pinned_versions_viewed", "configuration_changed" | - | - | Identity asserted by the authorized access path | Role used for the action |

##### Question outcomes and deliveries

Use the terminal state from [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run) to record each question’s outcome, even when no answer is delivered ([`specs/application/product/logging-and-traceability.md § Logging and Traceability § Audit Log`](/specs/application/product/logging-and-traceability.md#audit-log)). A link identifies the [`§ Core Data Model § Pipeline and Answer Artifacts § Delivered Answer`](#delivered-answer) committed with this entry. Receipt is recorded separately.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Question asked?, Terminal state \
**Computed:** outcome, delivered_answer_id

| Question asked? | Terminal state | outcome | delivered_answer_id |
|---|---|---|---|
| true | "answer_produced", "position_failed", "simulate_failed" | terminal state | committed delivery key |
| true | "query_denied", "clarification_needed", "predict_failed" | terminal state | null |
| false | - | action result | null |

##### Audit scope

For an IdP claim mapping, collect the distinct scopes of the grants present before or after the edit. A grant naming a business unit contributes that unit. A grant with a null unit contributes the installation. An absent grant contributes nothing. A move between a unit and the installation therefore creates two entries. For other actions use the scope of the action, including the resolved unit for a question. A denial before resolution has no unit. A Platform admin’s accuracy report read covers the installation and has no unit.

For a mapping edit apply the decision once per distinct scope.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Mapping edit?, Scope

| Mapping edit? | Scope | Entries for this event | business_unit_id |
|---|---|---|---|
| true | Business unit | One for that unit | That unit |
| true | Installation | One for the installation | null |
| false | One unit | One | That unit |
| false | No unit | One | null |

##### Recorded changes

Use comparable strings for captured values. For each mapping entry show only the grant values in its scope. When a grant moves, the old scope has no new value and the new scope has no previous value. A null business_unit_id identifies the installation scope for a mapping entry. Exclude credential values from recorded changes under [`specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections`](/specs/application/product/tenant-administration/data-source-connections.md#data-source-connections). Store the credentials under [`specs/application/technical/secrets-management.md § Secrets management`](/specs/application/technical/secrets-management.md#secrets-management).

Store the route tuples and prior evidence defined in [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes`](/specs/application/technical/control-plane-service/control-plane.md#external-model-routing-changes). Preserve the distinction between an empty set and an unknown set.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Action type, Setting

| Action type | Setting | changed_field | previous_value / new_value |
|---|---|---|---|
| configuration_changed | Data source credentials | Edited setting | Both null |
| configuration_changed | IdP claim mapping | Edited setting | Scoped mapping before and after |
| configuration_changed | Other | Edited setting | Setting before and after |
| frontier_models_changed | - | null | Prior and effective routing |
| "onboarding", "upgrade", "diagnostic support session", "diagnostic log access", "pinned_versions_viewed", "accuracy_report_viewed", "question_asked", "retention_purge" | - | null | Both null |

## Facts

**Records:**
  - **Name:** terminal state \
    **Type:** string \
    **Means:** the question run's actual terminal state

  - **Name:** committed delivery key \
    **Type:** number \
    **Means:** the primary key of the Delivered Answer committed with the question

  - **Name:** action result \
    **Type:** string \
    **Means:** the recorded success or failure of the non-question action
