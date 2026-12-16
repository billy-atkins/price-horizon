## Layered Output Synthesis (producing the answer)

This layer turns the evidence from [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do) into the scorecard, narrative, map and driver breakdown. [`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution) supplies the forecast move, its range and the driver contributions. [`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package) supplies the confidence score and structured rationale. Position and Simulate use these forecast records in their own calculations.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) renders this.

### Price gap and relative price index, defined

Price gap is the absolute difference between Brand A's price and the competitor's forecast price, in currency terms, at whatever geography and horizon the query specifies. Both sides are always the same geography's own price, in that geography's own resolved currency ([`specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § Geography`](/specs/application/technical/data-model.md#geography)). A cross-currency price gap never occurs. The comparison is never made across geographies.

Relative price index is the same comparison expressed as a ratio: Brand A's price divided by the competitor's price, times 100. A value above 100 means Brand A sits at a premium, and a value below 100 means Brand A sits at a discount. Relative price index carries no currency at all. A ratio of two same-currency figures cancels the unit. This is a property of the number, not a feature built on it. Nothing in this design compares one geography's relative price index against another's.

Both sides of the comparison are effective price, not list price. Comparing Brand A's list price against the competitor's forecast effective price would compare two different things, after all the work spent decomposing the competitor's side. Price gap and relative price index are both Position-stage outputs. The positioning engine computes both once per positioning candidate. Neither is then an asserted number. Both belong in the governed glossary alongside effective price. The plain-language rendering of both, for a business reader, is in [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit).

Report the comparison when the product and geography match is resolved. For example, 9 against 10 and 11 against 10 both yield a gap of 1. Their indices are 90 and 110. The treatment of a comparison awaiting review follows [`specs/application/technical/materialization-service/reconciliation.md § Open Questions [Name: Flagged Matches]`](/specs/application/technical/materialization-service/reconciliation.md#open-questions).

### Positioning engine

The positioning engine takes the Predict output (the competitor's forecast move, its direction, confidence) together with the resolved origin effective prices, selected market and decision type. From them, the engine generates a bounded set of named Positioning Candidates ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Positioning Candidate`](/specs/application/technical/data-model.md#positioning-candidate)). The engine scores each candidate for price gap and relative price index at the granularity the query specifies. The candidate set is small and named, not the output of an optimizer picking a single "best" answer. The candidates are framed for the user's judgment, not decided for the user. Position returns the individual seeds. Simulate checks the eligibility of each seed before Option Consolidation compares their outcomes. Each member retains its own price, results and evidence even when it shares a displayed group.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

#### Archetypes

Use the competitor's percentage change from origin to target. Match preserves Brand A's starting index. Diverge moves one further increment of the same size, measured on Brand A's starting price, in the direction of its existing premium or discount. At parity its price coincides with Match. A zero move yields the current price for every eligible strategy.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** strategy name \
**Computed:** candidate price

| strategy name | candidate price |
|---|---|
| "Hold" | if own price = null or own price < 0 then null else own price |
| "Match" | if own price = null or own price < 0 or match resolved? != true or competitor start = null or competitor start <= 0 or competitor target = null or competitor target < 0 then null else own price * competitor target / competitor start |
| "Close the Gap" | if own price = null or own price < 0 or match resolved? != true or competitor start = null or competitor start <= 0 or competitor target = null or competitor target < 0 then null else (own price + own price * competitor target / competitor start) / 2 |
| "Diverge" | if own price = null or own price < 0 or match resolved? != true or competitor start = null or competitor start <= 0 or competitor target = null or competitor target < 0 then null else max([0, own price * competitor target / competitor start + (if own price > competitor start then 1 else if own price < competitor start then -1 else 0) * own price * abs(competitor target - competitor start) / competitor start]) |

Prices are calculated before display rounding. The engine requires a resolved match and a positive competitor starting price before it evaluates a percentage-based strategy. Brand A's current price and the target price must be present and nonnegative. When the target is zero, Match and Close the Gap remain price calculations. A zero target allows a currency gap but leaves the relative index unavailable. A missing input, an invalid price or an unresolved match suppresses each dependent value and identifies the reason. An independently available Hold price remains visible. A match still in review follows [`specs/application/technical/materialization-service/reconciliation.md § Open Questions [Name: Flagged Matches]`](/specs/application/technical/materialization-service/reconciliation.md#open-questions). No unavailable comparison is used to merge two options. Candidate metrics use the resulting effective price and the selected competitor forecast for the same geography, currency and horizon.

#### Archetype seeds

The decision type the Question Intent carries ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Question Intent`](/specs/application/technical/data-model.md#question-intent)) decides which archetypes are generated as candidates, before any simulation runs:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Decision type \
**Annotations:** The Decision It Is, Why \
**Input Values:**
  - Decision type: "Strategic", "Tactical"

| Decision type | Seeded candidates | The Decision It Is | Why |
|---|---|---|---|
| Strategic | Hold, Match, Close the Gap, Diverge | a brand pricing decision on list price or price position | |
| Tactical | Hold, Match, Close the Gap | a retailer or promotional decision | Diverge moves the brand's price position, which a retailer or promotional decision does not own. |

### Option Consolidation

Apply the business unit's pinned materiality settings after every eligible candidate has its outcome. Seed order resolves equal gaps. Place unavailable gaps last. In the field vector, express share as percentage points. The model's volume-share fraction of 0.2 is 20 points. Convert compared quantities to the same unit. Use absolute point differences for share and relative price index. Use the configured relative tolerance times the larger absolute value for a relative field. A pair at the threshold qualifies. For every configured measure, both members must supply a value. A missing value keeps the candidates separate even if every other difference is zero. The provisional defaults are in [`§ Open Questions [Name: Default Materiality Thresholds]`](#open-questions).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - ordered candidates
  - comparison rules

**Output:**
  - visible groups

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)

| Step | Action |
|---|---|
| 1 | Set visible groups to [] |
| 2 | For each candidate of ordered candidates, by candidate.rank ascending: steps 3 to 5 |
| 3 | Set previous members to if count(visible groups) = 0 then [] else visible groups[-1] |
| 4 | Set pair comparable? to count(previous members) > 0 and (every member in previous members satisfies (every rule in comparison rules satisfies (member.values[rule.slot] != null and candidate.values[rule.slot] != null and abs(member.values[rule.slot] - candidate.values[rule.slot]) <= (if rule.relative then rule.limit * max([abs(member.values[rule.slot]), abs(candidate.values[rule.slot])]) else rule.limit)))) |
| 5 | Set visible groups to if pair comparable? and (count(visible groups) > 1 or candidate.rank < count(ordered candidates)) then append(remove(visible groups, count(visible groups)), append(previous members, candidate)) else append(visible groups, [candidate]) |
| 6 | End |

Each displayed group carries its ordered member IDs, their delivered strategy labels and their original prices and outcome metrics. A member ID is the stable canonical archetype code scoped to this delivery. Show a common value once when it is identical. Where group members differ, show their labeled values on inspection. A group never averages away a difference or acquires a synthetic candidate price. A tied pair retained at the two-choice floor explicitly shows its equal results. A missing comparison keeps its candidate separate. If simulation fails before outcomes can be delivered, show the positioned candidates individually, in seed order, and record that Simulate is unavailable. The grouping pass reads the settings described in [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings).

#### A choice, never one option

A completed strategic or tactical presentation retains at least two options even when all candidates give the same outcome.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
**Table Name:** Choice Floor

| Constraint | Applies To | Enforced By |
|---|---|---|
| count(visible groups) >= 2 | after [`§ Layered Output Synthesis (producing the answer) § Option Consolidation`](#option-consolidation) | [`§ Layered Output Synthesis (producing the answer) § Option Consolidation [Step: 5]`](#option-consolidation) |

### Simulation engine

A seed with no resulting price remains visible with its comparison status and reason. Skip its price-dependent calls and leave its outcome absent. A known zero candidate price remains eligible. Missing comparison inputs such as last year's category volume do not prevent independent projections. Only actual calls supply versions for the shared assessment.

For each eligible candidate, pin the forecast, category, market, period, business-unit settings, model versions and input snapshot. Run the registered share-response, volume and margin models for that candidate with its resulting price and the market and cost inputs declared by the pinned model versions. Save each call's inputs, unit, version and result under that candidate's identity. The share used here is volume share. Convert a percentage output to a fraction and convert physical volumes to a common per-unit basis before doing arithmetic. Margin is the registered margin model's margin result with its declared unit. Report that unit alongside its value.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - candidate price
  - unit volume
  - unit share
  - reference category volume

**Output:**
  - projected category units
  - category volume growth
  - projected revenue

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)

| Step | Action |
|---|---|
| 1 | Set projected category units to if unit share = null or unit share <= 0 or unit share > 1 or unit volume = null or unit volume <= 0 then null else unit volume / unit share |
| 2 | Set category volume growth to if projected category units = null or reference category volume = null or reference category volume <= 0 then null else 100 * (projected category units - reference category volume) / reference category volume |
| 3 | Set projected revenue to if candidate price = null or unit volume = null or unit volume < 0 then null else candidate price * unit volume |
| 4 | End |

Use actual historical total category volume from the pinned snapshot for the comparable prior-year period. The projection and its reference must have the same category coverage, geography, unit and seasonal duration. If that comparison is unavailable, record the missing input on category growth. Zero projected brand units and a positive volume share are incompatible. Mark implied category units and growth unavailable with that reason. A valid zero volume still yields zero revenue at a known price. An unavailable dependency affects only the outputs that require it. A delivery whose simulation stage fails as a whole follows the Question run's existing failure path. Calls for different candidates may run in parallel. Their identities and evidence stay attached to the correct outcomes.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

Each model call identifies these inputs.
- The question's business unit, brand, category, geography, forecast version and target period
- The candidate ID and per-unit price
- The competitor forecast effective price
- The versioned demand, promotion and cost inputs required by that model's registry entry

Share returns Brand A's fraction of category units. Volume returns Brand A units. Margin returns margin on the declared basis. Snapshot and call references travel with each result. A grouped answer exposes these same member records.

### Confidence and rationale package, extended

The Rationale Record ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)) described in [`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package) for the Predict output attaches to every Position option. Each option carries that same record, copied individually rather than recomputed. Positioning applies a fixed archetype rule to the forecast. It therefore introduces no new source of uncertainty the Predict-stage packaging could have missed. The candidate inherits forecast confidence. Its availability separately reflects whether the matched prices support the calculation. If the underlying Predict confidence is low, every option downstream carries that same flag rather than presenting false certainty at a later stage.

Each Simulated Outcome carries the rationale computed for its question. The share-response, volume and margin models run for each eligible candidate. Their versions, confidence intervals and validation dates are shared across the question. The live simulation stage therefore computes the rationale once and attaches it to every outcome. The model registry supplies the inputs ([`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry)). A Query user can open the rationale from any outcome ([`specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business`](/specs/application/product/answer-engine/simulate.md#simulate-what-follows-for-the-business)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - model registry entries
  - scoring date
  - retrieval trace
  - simulate confidence weighting rubric
  - parent confidence score

**Output:**
  - rationale on every Simulated Outcome

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)

| Step | Action |
|---|---|
| 1 | Set confidence input issues to flatten(for entry in model registry entries return [if entry.confidence_interval_lower = null then [{name: entry.name, version: entry.version, reason: "missing lower endpoint"}] else [], if entry.confidence_interval_upper = null then [{name: entry.name, version: entry.version, reason: "missing upper endpoint"}] else [], if entry.confidence_interval_lower != null and entry.confidence_interval_upper != null and entry.confidence_interval_upper < entry.confidence_interval_lower then [{name: entry.name, version: entry.version, reason: "inverted interval"}] else [], if entry.calibration version = null then [{name: entry.name, version: entry.version, reason: "missing calibration version"}] else [], if entry.reference width = null then [{name: entry.name, version: entry.version, reason: "missing reference width"}] else [], if entry.reference width != null and entry.reference width <= 0 then [{name: entry.name, version: entry.version, reason: "nonpositive reference width"}] else [], if entry.coverage = null then [{name: entry.name, version: entry.version, reason: "missing interval coverage"}] else [], if entry.reference coverage = null then [{name: entry.name, version: entry.version, reason: "missing reference coverage"}] else [], if entry.coverage != null and (entry.coverage <= 0 or entry.coverage > 1) then [{name: entry.name, version: entry.version, reason: "invalid interval coverage"}] else [], if entry.reference coverage != null and (entry.reference coverage <= 0 or entry.reference coverage > 1) then [{name: entry.name, version: entry.version, reason: "invalid reference coverage"}] else [], if entry.coverage != null and entry.reference coverage != null and entry.coverage != entry.reference coverage then [{name: entry.name, version: entry.version, reason: "coverage mismatch"}] else [], if entry.interval unit = null then [{name: entry.name, version: entry.version, reason: "missing interval unit"}] else [], if entry.reference unit = null then [{name: entry.name, version: entry.version, reason: "missing reference unit"}] else [], if entry.interval unit != null and entry.reference unit != null and entry.interval unit != entry.reference unit then [{name: entry.name, version: entry.version, reason: "unit mismatch"}] else [], if entry.interval period = null then [{name: entry.name, version: entry.version, reason: "missing interval period"}] else [], if entry.reference period = null then [{name: entry.name, version: entry.version, reason: "missing reference period"}] else [], if entry.interval period != null and entry.reference period != null and entry.interval period != entry.reference period then [{name: entry.name, version: entry.version, reason: "period mismatch"}] else [], if entry.last_validated = null then [{name: entry.name, version: entry.version, reason: "missing validation date"}] else [], if entry.last_validated != null and scoring date != null and entry.last_validated > scoring date then [{name: entry.name, version: entry.version, reason: "validation postdates scoring date"}] else []]) |
| 2 | If count(model registry entries) = 0 or scoring date = null or parent confidence score = null or count(confidence input issues) > 0, Go to step 15; otherwise, continue |
| 3 | Set model confidence scores to for entry in model registry entries return model confidence score((entry.confidence_interval_upper - entry.confidence_interval_lower) / entry.reference width) |
| 4 | Set model freshness scores to for entry in model registry entries return model freshness score(entry.last_validated, scoring date) |
| 5 | Set model confidence component to min(model confidence scores) |
| 6 | Set model freshness component to min(model freshness scores) |
| 7 | Set simulate confidence weights to {model confidence: simulate confidence weighting rubric.model confidence, model freshness: simulate confidence weighting rubric.model freshness} |
| 8 | Set Simulate confidence score to model confidence component * simulate confidence weights.model confidence + model freshness component * simulate confidence weights.model freshness |
| 9 | Set cap lowered? to Simulate confidence score > parent confidence score |
| 10 | Set Simulate confidence score to min(Simulate confidence score, parent confidence score) |
| 11 | Set limiting confidence models to model registry entries[model confidence score((item.confidence_interval_upper - item.confidence_interval_lower) / item.reference width) = model confidence component] |
| 12 | Set limiting freshness models to model registry entries[model freshness score(item.last_validated, scoring date) = model freshness component] |
| 13 | Set rationale on every Simulated Outcome to {scoring date: scoring date, checked entries: model registry entries, parent score: parent confidence score, scoring rubric: simulate confidence weighting rubric, unavailable reason: [], input issues: [], confidence_score: Simulate confidence score, confidence_components: {model confidence: model confidence component, model freshness: model freshness component, confidence evidence: limiting confidence models, freshness evidence: limiting freshness models, cap lowered: cap lowered?}, retrieval_trace: retrieval trace} |
| 14 | End |
| 15 | Set rationale on every Simulated Outcome to {scoring date: scoring date, checked entries: model registry entries, parent score: parent confidence score, scoring rubric: simulate confidence weighting rubric, unavailable reason: concatenate(if count(model registry entries) = 0 then ["no invoked model versions"] else [], if scoring date = null then ["missing scoring date"] else [], if parent confidence score = null then ["missing parent confidence"] else [], if count(confidence input issues) > 0 then ["model evidence unavailable"] else []), input issues: confidence input issues, confidence_score: null, confidence_components: null, retrieval_trace: retrieval trace} |
| 16 | End |

This Rationale Record carries none of the Predict computation's own fields ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)). category_growth and revenue inherit this same confidence_score by construction. Both derive from the same models' outputs rather than from a model call of their own ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Simulation engine`](/specs/application/technical/query-service/layered-output-synthesis.md#simulation-engine)). Simulate uses the validation dates of the models it invoked. The treatment of validation dates in Predict is governed by [`specs/application/technical/model-registry.md § Open Questions [Name: Model Freshness in Predict]`](/specs/application/technical/model-registry.md#open-questions).

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) renders this.

Each invoked model version supplies a positive calibration reference width from a fixed validation population at the same coverage probability as its declared interval. Both widths use the same output unit and aggregation period. Divide the interval width by that model's reference width before scoring. Changing the representation from units to thousands scales both widths together. The calibration version, reference width, unit, interval endpoints, coverage and scoring-rubric version are evidence for the answer. Retain the input values used by each check, including absent values and the original validation date. Preserve the invoked name and version even if the registry lacks the requested evidence. Use the UTC date of the forecast's pinned data snapshot for Simulate. Replay reads the retained assessment and its original evidence. All candidates retain their individual model-call traces.

#### A Simulated Outcome's ceiling

A Constraint on the Algorithm's output:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
**Why:** A downstream figure can never look more certain than the forecast it is built on.

| Constraint | Applies To | Enforced By |
|---|---|---|
| rationale on every Simulated Outcome.confidence_score = null or rationale on every Simulated Outcome.confidence_score <= parent confidence score | after [`§ Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended`](#confidence-and-rationale-package-extended) | [`§ Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended [Step: 10]`](#confidence-and-rationale-package-extended) and [`§ Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended [Step: 15]`](#confidence-and-rationale-package-extended) |

[`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package)'s flagged-conflict ceiling applies the same discipline one stage earlier.

### Narrative rendering

If Position or Simulate fails, assemble the completed figures and evidence with fixed labels for the missing stages under [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior). Skip the narrative call. After Simulate completes, render the delivered stage records on demand. Predict supplies its forecast and rationale. Position supplies the delivered groups and their candidate prices, comparisons, trade-offs and inherited forecast evidence. Simulate supplies each member's outcomes, call inputs and outputs, derived arithmetic and shared confidence evidence. A forecast-wide claim identifies the forecast or forecast rationale and field. A candidate claim identifies its delivery-scoped candidate and field. A group claim identifies its displayed group and the contributing members and fields. A derived value leads back to its inputs and versions. Restrict the renderer to this projection of the delivered records. If a value is unavailable, state its recorded reason.

Save the exact rendered wording, displayed order, membership and delivered labels on the Delivered Answer under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes). Reopening a past answer reads these records. A fresh answer may regenerate the prose from its own pinned figures.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) renders this.

The rendering call uses the input defined in [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry). The installation composes the Position and Simulate clauses locally from the delivered fields and evidence references, then saves the assembled wording. After exhausted grouping retries it delivers candidates individually in canonical seed order with their prices or reasons and any completed outcomes and records why grouping was unavailable. Save the grouping status and any failure reason on the [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer`](/specs/application/technical/data-model.md#delivered-answer) independently of narrative success. If rendering exhausts retries, save the labeled figures, evidence links and fallback wording in the same delivered order.

### Drill-down mechanics

Drill-down runs along independent axes, the ones [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage`](/specs/application/product/answer-engine/drill-down.md#drill-down-cross-cutting-available-at-every-stage) promises. Each new request checks current authorization and resolves its scope. A pivot within an already delivered answer uses its retained records:
- **Granularity change, within the grid.** Resolve the narrower request through [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval`](/specs/application/technical/query-service/intent-and-retrieval.md#parallel-evidence-retrieval). A scheduled cell reads its stored forecast and rationale. A supported live key reuses a matching stored bundle. A supported live key with no stored match computes its bundle once. Retain the competitor forecast and its evidence when the Brand A product or geography match is unresolved. Explain which dependent comparisons and simulations cannot run for that scope.
- **Granularity change, below the grid.** Resolve the nearest grounded parent through the forecast selector. An unavailable parent forecast leaves the local forecast unavailable with the same reason. With an available parent forecast, select the figure and evidence by measure type and available local inputs.
- **Metric pivot.** It re-projects the existing output onto a different metric field (price to volume to margin to share). If that metric was already computed as part of the Simulated Outcome, the pivot is a display-only operation with no new model call. For a measure requiring a new computation, resolve and authorize a new request for the selected scope. Show a decomposition graph only for a measure with computed attribution. Preserve access to the original price explanation when the selected measure has no attribution.

For an additive quantity a valid allocation weight is a relevant, versioned population or retail-footprint weight for the local geography. For a derived price, share or growth rate, compatible local components cover the same product, population and measurement window, agree on units and currency where applicable, and have a positive denominator. The parent measure is available only when the parent result contains a sourced value for the requested metric, period and applicable option.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Additive quantity?, Valid allocation weight?, Compatible local components?, Parent measure available? \
**Annotations:** Unit

| Additive quantity? | Valid allocation weight? | Compatible local components? | Parent measure available? | Figure and evidence | Unit |
|---|---|---|---|---|---|
| true | true | - | true | Allocate the parent quantity using the dated weight, in the quantity's original unit. Show both sources. | Physical volume keeps its physical unit. A monetary amount keeps its currency. |
| true | false | - | - | Mark the local quantity unavailable and identify the missing allocation basis. | |
| false | - | true | - | Compute the local rate from the compatible components, in the rate's own unit, and show their sources. | A price is in currency per unit. A share or growth rate is in its own ratio or percentage unit. |
| false | - | false | true | Mark the local rate unavailable. Identify the missing or incompatible local inputs. Label the parent reference with its market and the unit of that rate, such as USD per unit or percent. | |
| true | true | - | false | Mark the quantity unavailable and explain why the parent quantity is missing. Keep the competitor forecast accessible. | |
| false | - | false | false | Explain why the local rate and parent rate are unavailable. Keep the competitor forecast accessible. | |

Label a local estimate and show the basis for judging it. [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows`](/specs/application/product/answer-engine/drill-down.md#what-a-granularity-drill-down-shows) governs the estimate label and the limits on confidence and decomposition.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) renders this.

## Facts

**Records:**
  - **Name:** confidence input issues \
    **Type:** list<context<name: string, version: string, reason: string>> \
    **Means:** one issue for each failed check on each invoked model version. A usable version adds no issues. Display each recorded reason on inspection and replay

  - **Name:** model registry entries \
    **Type:** list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>> \
    **Means:** the distinct name/version pairs actually used for this question, joined from the per-candidate call trace to the pinned registry entries. Keep each invoked pair even when its registry evidence is missing. Missing evidence fields are null

  - **Name:** simulate confidence weighting rubric \
    **Type:** context<version: string, model confidence: number, model freshness: number> \
    **Means:** the versioned rubric's weights for Simulate's model-confidence and model-freshness components

  - **Name:** parent confidence score \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the parent Positioning Candidate's confidence score, inherited from its forecast, which caps every Simulated Outcome

  - **Name:** model confidence score \
    **Type:** function<number> -> number \
    **Means:** the pinned rubric's common score for a dimensionless interval width, using the same versioned scoring bands for every model

  - **Name:** model confidence scores \
    **Type:** list<number> \
    **Initial Value:** [] \
    **Means:** the confidence-interval-width score for each simulation model

  - **Name:** scoring date \
    **Type:** date \
    **May Be Absent:** Yes \
    **Means:** UTC calendar date of computed_at on the forecast's pinned Data Vintage, retained on the simulation confidence evidence and used again at replay

  - **Name:** model freshness score \
    **Type:** function<date, date> -> number \
    **Means:** the pinned rubric's score for elapsed calendar days from the validation date to the scoring date, each in UTC

  - **Name:** model freshness scores \
    **Type:** list<number> \
    **Initial Value:** [] \
    **Means:** the freshness score for each simulation model

  - **Name:** model confidence component \
    **Type:** number \
    **Means:** the lowest confidence-interval-width score among the simulation models

  - **Name:** model freshness component \
    **Type:** number \
    **Means:** the lowest freshness score among the simulation models

  - **Name:** simulate confidence weights \
    **Type:** context<model confidence: number, model freshness: number> \
    **Means:** the two component weights read from the simulate confidence weighting rubric

  - **Name:** Simulate confidence score \
    **Type:** number \
    **Means:** the completed confidence score for Simulate

  - **Name:** limiting confidence models \
    **Type:** list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>> \
    **Means:** all pinned registry entries tied for the minimum confidence score for this question

  - **Name:** limiting freshness models \
    **Type:** list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>> \
    **Means:** all pinned registry entries tied for the minimum freshness score for this question

  - **Name:** cap lowered? \
    **Type:** boolean \
    **Means:** whether the parent forecast's confidence score lowered Simulate's score

  - **Name:** confidence components \
    **Type:** context<model confidence: number, model freshness: number, confidence evidence: list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>>, freshness evidence: list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>>, cap lowered: boolean> \
    **Means:** each minimum, every versioned model tied for it and whether the candidate confidence capped the result

  - **Name:** retrieval trace \
    **Type:** list<context<candidate: string, name: string, version: string, inputs: context>> \
    **Means:** each actual candidate call, identified by candidate, model, version and supplied input values

  - **Name:** rationale on every Simulated Outcome \
    **Type:** context<scoring date: date, checked entries: list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>>, parent score: number, scoring rubric: context<version: string, model confidence: number, model freshness: number>, unavailable reason: list<string>, input issues: list<context<name: string, version: string, reason: string>>, confidence_score: number, confidence_components: context<model confidence: number, model freshness: number, confidence evidence: list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>>, freshness evidence: list<context<name: string, version: string, confidence_interval_lower: number, confidence_interval_upper: number, reference width: number, interval unit: string, calibration version: string, coverage: number, reference coverage: number, reference unit: string, interval period: string, reference period: string, last_validated: date>>, cap lowered: boolean>, retrieval_trace: list<context<candidate: string, name: string, version: string, inputs: context>>> \
    **Means:** the shared rationale with the limiting registry entries and all actual candidate calls. The scoring date, score and components can be null. Retain the original registry inputs and parent score alongside the trace for replay

  - **Name:** match resolved? \
    **Type:** boolean \
    **Means:** true only if both product and geography match the candidate to the competitor at the selected level. An unresolved or missing match is false

  - **Name:** strategy name \
    **Type:** string \
    **Values:** "Hold", "Match", "Close the Gap", "Diverge" \
    **Means:** the strategy of the seeded candidate

  - **Name:** own price \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** Brand A's effective price per unit at the forecast origin in the selected geography

  - **Name:** competitor start \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the competitor's effective price at that same origin in the same currency and per-unit basis

  - **Name:** competitor target \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the forecast target effective price on the selected forecast, including its signed move

  - **Name:** candidate price \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the candidate's full-precision effective price per unit. It is unavailable if a required input is unavailable

  - **Name:** unit volume \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the projected number of Brand A units for this candidate and target period in the pinned volume unit

  - **Name:** unit share \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** projected Brand A volume divided by total category volume, a fraction in (0,1] for a valid category projection

  - **Name:** reference category volume \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** positive historical category units in the comparable prior-year period of the same length, seasonal alignment, category, geography and unit, from the pinned snapshot

  - **Name:** projected category units \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the implied target-period units for the whole category. It is null when its inputs are unavailable

  - **Name:** category volume growth \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** percentage change in physical category volume relative to the comparable historical period. It is null when unavailable

  - **Name:** projected revenue \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** candidate effective price per unit times projected units on the same unit basis, in local currency for the period

  - **Name:** ordered candidates \
    **Type:** list<context<id: string, rank: number, values: list<number>>> \
    **Means:** positioned and simulated candidates sorted by ascending absolute price gap, unavailable gaps last, then the canonical Hold, Match, Close the Gap, Diverge order. A candidate's rank is its one-based position in this sorted list

  - **Name:** comparison rules \
    **Type:** list<context<slot: number, relative: boolean, limit: number>> \
    **Means:** the pinned materiality settings for price gap, relative price index, share in percentage points, physical volume, category growth in percent, revenue and margin in its declared unit, one slot per field in that order. An absolute rule's limit is in points. A relative rule's limit is a fraction

  - **Name:** visible groups \
    **Type:** list<list<context<id: string, rank: number, values: list<number>>>> \
    **Means:** ordered, nonempty groups of original ordered candidates shown on delivery

  - **Name:** previous members \
    **Type:** list<context<id: string, rank: number, values: list<number>>> \
    **Means:** the last visible group before the next candidate is considered. It is an empty list at the start

  - **Name:** pair comparable? \
    **Type:** boolean \
    **Means:** whether the candidate and every member of the last group have all required values within their field thresholds

## Open Questions

**Records:**
  - **Name:** Default Materiality Thresholds \
    **Open Question:** What default materiality threshold, and what bounds, does Acme AI provide for each decision-facing field of a positioning option, until real data calibrates them? \
    **Provisional Answer:** The default threshold is 1 point for share and for relative_price_index. For every other decision-facing field (price_gap, volume, category_growth, revenue and margin), the default threshold is 1% of the larger magnitude of the two values compared. A Control plane admin may set each anywhere from zero to twice its default. A field whose two values are identical never keeps a pair apart. Its delta of zero is at or under any threshold. \
    **Impacts:** [`§ Layered Output Synthesis (producing the answer) § Option Consolidation [Step: 4]`](#option-consolidation), and the false-choice failure mode that section avoids; options with essentially the same outcome shown as one ([`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit)); the bounds a Control plane admin sets each threshold within ([`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings)); and the control plane's self-service bounds for materiality thresholds ([`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path)).
