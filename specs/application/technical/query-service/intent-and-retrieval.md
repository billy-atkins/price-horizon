## Dynamic Retrieval and Weighting (when the question is asked)

This is the part of the live path that only the query service runs: handling an incoming question and fanning out its retrieval calls. The query and materialization services share the baseline forecast, triangulation, driver attribution and confidence calculations in [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation). The materialization service's batch path runs the identical computation without ever parsing a question or constructing a Question Intent. The batch path iterates a configured grid instead.

### Intent parsing and decoupling

The incoming question is parsed into a Question Intent ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Question Intent`](/specs/application/technical/data-model.md#question-intent)): business unit, metric (price), entities (Competitor Brand, Brand A), geography (Texas), horizon (6 months), implied granularity, and decision type (the session's, strategic). Business unit is resolved first. Which glossary and competitor set apply depends on it ([`§ Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Business unit`](#business-unit)). Decision type is resolved last ([`§ Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision type`](#decision-type)).

Once its business unit is resolved, the rest of the plan is validated against that business unit's glossary before anything executes. An unresolvable entity stops the pipeline and asks for clarification instead of proceeding on a guess. Resolving the business unit follows the same rule.

Each request resolves the units in which the current mappings grant the authenticated person the Query user role. A greeting or clarification offers only those units. After unit selection, retrieval uses only the selected unit.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

#### Business unit

The Decision Table uses the queryable units identified through [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated). Count each such unit once. Match the question's entities against only those glossaries. Accept a session unit only if it still belongs to that set. An unsettled unit requires clarification before retrieval ([`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Business units granted, Resolves against one glossary?, Session business unit granted? \
**Computed:** Business unit

| Name | Business units granted | Resolves against one glossary? | Session business unit granted? | Business unit |
|---|---|---|---|---|
| No Business Unit | 0 | - | - | "denied" |
| One Business Unit | 1 | - | - | granted business unit |
| Glossary | >= 2 | true | - | glossary business unit |
| Session | >= 2 | false | true | session business unit |
| Unsettled | >= 2 | false | false | "unsettled" |

#### Decision type

Validate the plan before resolving the decision. Apply the clarification and session rules in [`specs/application/product/answer-engine/decision-context.md § Decision Context`](/specs/application/product/answer-engine/decision-context.md#decision-context). The positioning engine seeds its candidates by it ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Positioning engine § Archetype seeds`](/specs/application/technical/query-service/layered-output-synthesis.md#archetype-seeds)). `A kind of decision for this question alone?` reads true where the request carries one, which is the answer to an earlier clarification about it. Use the fixed [`§ Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling § Decision cues`](#decision-cues) for Brand A’s own decision. A cue never depends on a competitor’s pricing, a retailer’s name or the forecast horizon. A decision word itself requires no glossary clarification. A cue condition is true when at least one qualifying word of that kind occurs.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A kind of decision for this question alone?, A tactical cue?, A strategic cue?, A session kind of decision? \
**Computed:** Decision type

| A kind of decision for this question alone? | A tactical cue? | A strategic cue? | A session kind of decision? | Decision type |
|---|---|---|---|---|
| true | - | - | - | question kind of decision |
| false | true | false | - | "Tactical" |
| false | false | true | - | "Strategic" |
| false | false | false | true | session kind of decision |
| false | false | false | false | "unsettled" |
| false | true | true | - | "unsettled" |

#### Decision cues

The vocabulary is common to all units. Count grammatical variants, including promotional and promotions for promotion. Classify each matching expression independently.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Expression

| Expression | Cue |
|---|---|
| "promotion", "promo", "retailer", "retail account" | Tactical |
| "list price", "price position", "brand-wide", "national price" | Strategic |

### Session context

A question request carries the session's business unit and kind of decision, where set. After a clarification about a question that used decision words of both kinds, the request also carries the kind of decision chosen for that question alone. The app keeps a Query user's session choices from sign-in to sign-out, as [`specs/application/product/answer-engine/decision-context.md § Decision Context`](/specs/application/product/answer-engine/decision-context.md#decision-context) describes. The app sends the selections with each question. The service checks the saved unit against current query access before using it. An API caller sends them itself. A clarifying question names what it asks for, so the app knows what to keep. A clarifying question asked because the request carried no business unit or kind of decision is answered as a session choice, which the app keeps. One asked because the question used both kinds is answered for that question alone. Either way, the app resends the original question with the answer, and nothing was computed before it. Every answer returns the business unit and kind of decision it was given for, which is what the app shows.

### Parallel evidence retrieval

Once authorization and intent resolution succeed, capture the resolved unit's current publication, applicable settings, configuration version and running application version together before selecting a forecast. A clarification defers capture until the question is resolved. Later settings changes apply to subsequent captures. Keep the original calculation versions of any reused forecast. Use the [`§ Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](#forecast-source) decision to select the market and forecast. A missing scheduled row or failed read follows the retry and failure transitions in [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run). A unit awaiting its first publication receives the specific reason, with no forecast or delivery created.

For a live lookup, match unit, competitor, brand, geography, horizon, metric, resolved period and basis, publication ID, data vintage, complete forecast model map, application and business-unit configuration versions. Look up committed forecasts by this unique key. The model call trace records only invoked versions. On either path retrieve Brand A's current price and margin targets. Keep that price observation with this delivery under [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer [Field: brand_a_price_observation]`](/specs/application/technical/data-model.md#delivered-answer), even if Position fails. Positioning uses the selected forecast and the positioning settings captured for this question. Show the forecast's origin and target window from its immutable record on each delivery.

An eligible live miss starts the reads in [`§ Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live forecast inputs`](#live-forecast-inputs). A published or reused forecast skips these reads.

When a live question requires a search of the qualitative corpus, the Query Service builds the same search text for every question with the same live key. Serialize the resolved competitor, brand, geography, metric and target period in that order using their canonical codes and dates. It embeds that text inside the installation with the model used to embed the corpus ([`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)). The search stays within the resolved business unit's namespace and reads the complete candidate set at the pinned publication and vintage. Similarity may order retrieval but cannot exclude a candidate. Apply eligibility to the full set and process eligible signals in stable signal identifier order so wording cannot change the evidence or numeric result under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes).

Both paths screen candidates under [`§ Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Signal eligibility`](#signal-eligibility).

The forecast algorithms call their models when they consume these inputs. Confidence packaging stages the complete forecast and rationale for this request under the pinned key before Position starts. The answer transaction makes the live bundle reusable under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance). Brand A's current price is retrieved as a reference point, not modeled or converted into a price gap or relative price index at this stage.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) renders this.

#### Forecast source

Resolve each authorized request against its captured publication. A drill-down uses the same selector as a direct question for the narrower market, as [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows`](/specs/application/product/answer-engine/drill-down.md#what-a-granularity-drill-down-shows) requires. Check coverage for the requested competitor brand under [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Geography normalization`](/specs/application/technical/materialization-service/reconciliation.md#geography-normalization). A missing Brand A match does not trigger a parent lookup. For a below-grid request, run this same selection at the nearest grounded ancestor. If its forecast is unavailable, return the reason. Its forecast, when available, supplies the basis for [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics`](/specs/application/technical/query-service/layered-output-synthesis.md#drill-down-mechanics). For a rejected request, return the reason given by the forecast lookup result. Identify the target window or the affected published model and requested lead time so the user can see which check failed. Reopening a retained delivery retrieves its original forecast by identity. An exact eligible live match fulfills the reuse promise in [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Publication available?, Tracked brand?, Requested market grounded?, Grounded ancestor?, Scheduled horizon?, One observation window?, Support declarations known?, Lead time supported?, Exact live match? \
**Computed:** Lookup result

| Publication available? | Tracked brand? | Requested market grounded? | Grounded ancestor? | Scheduled horizon? | One observation window? | Support declarations known? | Lead time supported? | Exact live match? | Lookup result |
|---|---|---|---|---|---|---|---|---|---|
| false | - | - | - | - | - | - | - | - | "awaiting publication" |
| true | false | - | - | - | - | - | - | - | "untracked" |
| true | true | false | false | - | - | - | - | - | "no grounded market" |
| true | true | false | true | - | - | - | - | - | "use grounded parent" |
| true | true | true | - | true | - | - | - | - | "published cell" |
| true | true | true | - | false | false | - | - | - | "unresolved observation window" |
| true | true | true | - | false | true | false | - | - | "unknown model support" |
| true | true | true | - | false | true | true | false | - | "unsupported lead time" |
| true | true | true | - | false | true | true | true | true | "stored live" |
| true | true | true | - | false | true | true | true | false | "compute live" |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) shows how a published cell, an exact live match and a newly computed forecast reach synthesis. [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) shows how a selected forecast enters the answer.

#### Live forecast inputs

On an eligible live miss, use the captured forecast key for each read. The relational store returns the dated list prices, promotional depths, rebates and surcharges for the pinned vintage. Its separate terms read returns the rebate and surcharge terms effective in the target period and known at that vintage. The vector store returns candidate signals within the authorized unit.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § DAG` \
**Runs When:** an eligible live request misses the committed forecast lookup

| Task | Work | Depends On |
|---|---|---|
| read observations | none, leaving observations read succeeded? | none |
| read commercial terms | none, leaving terms read succeeded? | none |
| read signal candidates | none, leaving signals read succeeded? | none |
| complete input reads | [`§ Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Live input readiness`](#live-input-readiness) | read observations, read commercial terms, read signal candidates |

Each store read ends when its store returns a result or reports failure for this attempt. A successful empty result is distinct from a failed read. If live inputs are not ready, skip computation and staging for this attempt. Retry the failed read under [`specs/application/technical/engineering-and-production-considerations.md § Open Questions [Name: Retry Policy]`](/specs/application/technical/engineering-and-production-considerations.md#open-questions). On exhaustion, follow the retrieval failure transition in [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run). For scheduled and live forecasts, select the rebate under [`specs/application/technical/predict-computation.md § Facts [Name: rebate at horizon]`](/specs/application/technical/predict-computation.md#facts). For both forecast paths, select the surcharge under [`specs/application/technical/predict-computation.md § Facts [Name: surcharge at horizon]`](/specs/application/technical/predict-computation.md#facts). Retain the observation date and source for each carried amount.

#### Live input readiness

Decide whether the captured inputs can pass to live computation on this attempt.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Observations read succeeded?, Terms read succeeded?, Signals read succeeded? \
**Computed:** live inputs ready?

| Observations read succeeded? | Terms read succeeded? | Signals read succeeded? | live inputs ready? |
|---|---|---|---|
| false | - | - | false |
| true | false | - | false |
| true | true | false | false |
| true | true | true | true |

#### Signal eligibility

Match a Competitor code to the requested competitor and a Business Unit code to the resolved unit. Apply [`§ Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Product coverage`](#product-coverage) to each candidate on both scheduled and live paths. Only eligible signals enter [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Event Type Taxonomy`](/specs/application/product/answer-engine/predict.md#event-type-taxonomy).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Unit matches?, Geography applies?, Effective window applies?, Product matches?, Entity type, Entity code matches?

| Unit matches? | Geography applies? | Effective window applies? | Product matches? | Entity type | Entity code matches? | Eligibility |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | Exclude |
| true | false | - | - | - | - | Exclude |
| true | true | false | - | - | - | Exclude |
| true | true | true | false | - | - | Exclude |
| true | true | true | true | - | false | Exclude |
| true | true | true | true | "Competitor" | true | Include for the requested competitor |
| true | true | true | true | "Business Unit" | true | Include for the resolved business unit |

#### Product coverage

Use the recorded scope of the source for the requested brand and market.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope resolved?, Brand in recorded set?, Applicable portfolio explicitly covered?, Applicable market explicitly covered?

| Scope resolved? | Brand in recorded set? | Applicable portfolio explicitly covered? | Applicable market explicitly covered? | Product matches? |
|---|---|---|---|---|
| false | - | - | - | false |
| true | true | - | - | true |
| true | false | true | - | true |
| true | false | false | true | true |
| true | false | false | false | false |

## Facts

**Records:**
  - **Name:** IdP-asserted access \
    **Type:** list<context<business_unit: string, role: string>> \
    **Means:** the effective business-unit and role pairs for the authenticated claims under the current mappings

  - **Name:** question entities \
    **Type:** list<string> \
    **Means:** the brand and competitor named in the question

  - **Name:** business units granted \
    **Type:** number \
    **Means:** the number of distinct units where those pairs grant the Query user role

  - **Name:** granted business unit \
    **Type:** string \
    **May Be Absent:** true \
    **Means:** the sole queryable business unit when exactly one qualifies

  - **Name:** glossary business unit \
    **Type:** string \
    **May Be Absent:** true \
    **Means:** the unique queryable business unit whose glossary resolves the question's brand or competitor, where exactly one does

  - **Name:** resolves against one glossary? \
    **Type:** boolean \
    **Means:** whether exactly one queryable unit's glossary resolves the brand or competitor

  - **Name:** session business unit granted? \
    **Type:** boolean \
    **Means:** whether the request's session unit still belongs to the set of queryable units

  - **Name:** business unit \
    **Type:** string \
    **Means:** the selected queryable unit. It is "denied" when no unit grants the Query user role. It is "unsettled" when clarification is needed.

  - **Name:** a kind of decision for this question alone? \
    **Type:** boolean \
    **Means:** whether the request carries a kind of decision chosen for this question alone

  - **Name:** a tactical cue? \
    **Type:** boolean \
    **Means:** whether a tactical decision word describes Brand A's own decision

  - **Name:** a strategic cue? \
    **Type:** boolean \
    **Means:** whether a strategic decision word describes Brand A's own decision

  - **Name:** a session kind of decision? \
    **Type:** boolean \
    **Means:** whether the request carries a kind of decision for the session

  - **Name:** session business unit \
    **Type:** string \
    **May Be Absent:** true \
    **Means:** the business unit chosen for the session, where one has been chosen

  - **Name:** question kind of decision \
    **Type:** string \
    **Values:** "Strategic", "Tactical" \
    **May Be Absent:** true \
    **Means:** the kind of decision chosen for this question alone, where one has been chosen

  - **Name:** session kind of decision \
    **Type:** string \
    **Values:** "Strategic", "Tactical" \
    **May Be Absent:** true \
    **Means:** the kind of decision chosen for the session, where one has been chosen

  - **Name:** decision type \
    **Type:** string \
    **Values:** "Strategic", "Tactical", "unsettled" \
    **Means:** the kind of decision the question is given for. It is `unsettled` when clarification is needed.

  - **Name:** publication available? \
    **Type:** boolean \
    **Means:** whether the unit has published a complete grid

  - **Name:** tracked brand? \
    **Type:** boolean \
    **Means:** whether the selected competitor and brand belong to the captured published membership

  - **Name:** requested market grounded? \
    **Type:** boolean \
    **Means:** whether the requested market itself belongs to the captured publication's reconciled grid for the requested competitor brand

  - **Name:** grounded ancestor? \
    **Type:** boolean \
    **Means:** whether a strict ancestor of the requested market in the reconciled geography hierarchy belongs to that grid

  - **Name:** scheduled horizon? \
    **Type:** boolean \
    **Means:** whether the requested lead time belongs to the captured publication's schedule, regardless of whether its cell can be read

  - **Name:** one observation window? \
    **Type:** boolean \
    **Means:** whether the requested lead time resolves to exactly one supported observation period for the published series and price basis

  - **Name:** support declarations known? \
    **Type:** boolean \
    **Means:** whether each horizon-consuming forecast call in [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast`](/specs/application/technical/predict-computation.md#baseline-forecast) has an identifiable published model version with a readable declaration under [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)

  - **Name:** lead time supported? \
    **Type:** boolean \
    **Means:** whether the requested lead time belongs to every required version's declared set after normalization within the same duration family

  - **Name:** exact live match? \
    **Type:** boolean \
    **Means:** whether a committed live forecast and rationale match the complete pinned key

  - **Name:** lookup result \
    **Type:** string \
    **Means:** the selected route and availability decision for this resolved request

  - **Name:** observations read succeeded? \
    **Type:** boolean \
    **Means:** the relational store returned a successful observation result for this attempt

  - **Name:** terms read succeeded? \
    **Type:** boolean \
    **Means:** the relational store returned a successful terms result for this attempt, including an empty result

  - **Name:** signals read succeeded? \
    **Type:** boolean \
    **Means:** the vector store returned a successful signal result for this attempt, including no matches

  - **Name:** live inputs ready? \
    **Type:** boolean \
    **Means:** all required reads for this live attempt succeeded
