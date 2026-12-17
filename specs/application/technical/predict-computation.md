## Predict Computation

Predict computation is the mechanism that turns retrieved evidence into a forecast effective price, a driver-by-driver correction, and a confidence score. The materialization service and the query service both invoke this same computation. The materialization service invokes it in batch, across the configured grid ([`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)). The query service invokes the same computation when [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval § Forecast source`](/specs/application/technical/query-service/intent-and-retrieval.md#forecast-source) selects a live miss.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition), [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

### Signal route

For both scheduled and live forecasts, apply [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Evidence admission`](/specs/application/product/answer-engine/predict.md#evidence-admission) to each eligible signal before routing. For a competitor launch or capacity change, obtain the price-response estimate from the pinned model even when the document reports a quantity. If the evidence is insufficient, use the unit's existing extraction review queue and withhold the signal from routing, conflict checks and confidence scoring. Preserve the review disposition for repeated evidence. If the model fails to run, the calculation fails. Retain a successful estimate, including zero, as the value of `competitor price response` for this signal throughout the calculation.

Each admitted Driver Signal feeds exactly one downstream consumer, which its event type decides. For reported effects the consumer applies the direction and uses the midpoint of a bracket. [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path) decides who may change the routing rule. The complete membership is the closed set in the [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Event Type Taxonomy`](/specs/application/product/answer-engine/predict.md#event-type-taxonomy). This table applies the route.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** States a fact about what is forecast? \
**Why:** A signal feeding both consumers would have its effect on the forecast counted twice: once in the baseline and again in the correction.

| States a fact about what is forecast? | routes_to |
|---|---|
| true | Baseline, the baseline forecast Algorithm ([`§ Predict Computation § Baseline forecast`](#baseline-forecast)) |
| false | Driver Attribution |

### Baseline forecast

Forecast materialization in [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization) computes the baseline across its configured grid. A live lookup miss runs the same baseline calculation. The baseline is an Algorithm. Both the scheduled cell and the live caller resolve rebate and surcharge separately from the same pinned commercial terms and dated observations. Each supplies the amount and evidence used for each adjustment. The list-price and promotional-depth projections use the trend-and-seasonality baseline and the promotional depth cadence model, each a registered forecasting model documented in [`specs/application/technical/model-registry.md § Model registry`](/specs/application/technical/model-registry.md#model-registry), with its own declared confidence interval and last-validated date.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - component price observations
  - rebate at horizon
  - surcharge at horizon
  - forecast window
  - current effective price
  - signals routed here
  - dead-zone threshold

**Output:**
  - baseline forecast effective price
  - baseline move
  - baseline direction
  - baseline interval offsets

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)
  - [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)

| Step | Action | Why |
|---|---|---|
| 1 | Set net commercial adjustment to surcharge at horizon - rebate at horizon | |
| 2 | Set baseline list price to trend and seasonality forecast(component price observations, forecast window, signals routed here[item.event_type = "announced price change"]) | |
| 3 | Set promotional depth to promotional depth cadence forecast(component price observations, forecast window, signals routed here[item.event_type = "promotional calendar change"]) | |
| 4 | Set baseline forecast effective price to baseline list price.forecast list price - promotional depth.promotional depth + net commercial adjustment | |
| 5 | Set baseline move to baseline forecast effective price - current effective price | |
| 6 | Set baseline direction to movement direction(baseline move, current effective price, dead-zone threshold) | |
| 7 | Set baseline interval offsets to {lower bound offset: baseline list price.lower bound offset + promotional depth.upper bound offset, upper bound offset: baseline list price.upper bound offset + promotional depth.lower bound offset} | Promotional depth is a deduction from the list price: the deepest promotion gives the lowest net price, and the shallowest the highest. Rebate and surcharge are fixed for this calculation, and add no uncertainty to it. Both models' offsets are in the forecast geography's resolved currency. Neither model's registry entry declares its underlying distribution. Summing the offsets assumes none, and bounds the combined uncertainty conservatively, where a statistical convolution would need a distribution neither model declares. |
| 8 | End | |

A business unit's own dead-zone threshold is set as [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings) describes.

### Triangulation and conflict checks

The Driver Signal records ([`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal`](/specs/application/technical/data-model.md#driver-signal)) retrieved alongside the baseline are read by their structured fields, not as raw text re-interpreted on the spot. Triangulation finds each retrieved Driver Signal that is routed to Driver Attribution and takes effect inside the horizon. [`§ Predict Computation § Driver Attribution [Step: 12]`](#driver-attribution) classifies conflicts for the selected signals. Each flagged conflict is recorded with the baseline's direction and the disagreeing signal. A Query user sees it on opening the confidence score ([`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do)). Smaller and agreeing signals still enter their driver's aggregate, shown in the decomposition graph.

### Driver Attribution

Driver Attribution is an Algorithm that computes the correction and sizes each signal triangulation found. It draws on every Driver Signal ([`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal`](/specs/application/technical/data-model.md#driver-signal)) routed here rather than to the baseline.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - signals routed here
  - baseline
  - driver attribution weighting rubric
  - triangulated signals
  - current effective price
  - dead-zone threshold

**Output:**
  - forecast move
  - forecast direction
  - forecast magnitude
  - forecast band
  - driver contributions
  - flagged conflicts

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)
  - [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)

| Step | Action |
|---|---|
| 1 | For each signal of signals routed here, in any order, gathering sized signal into sized signals: steps 2 to 3 |
| 2 | Set signed effect to if signal.driver_category = "competitor plans" then competitor price response(signal) else signal.reported magnitudes[1] * signal.currency factors[1] |
| 3 | Set sized signal to {signal: signal, effect: signed effect, contribution: weighted per-unit contribution(signed effect, driver weight(driver attribution weighting rubric, signal.driver_category))} |
| 4 | For each driver of ["elasticity", "input costs", "discretionary spending", "competitor plans", "tax"], in any order, gathering driver contribution into driver contributions: steps 5 to 6 |
| 5 | Set magnitude to if driver = "elasticity" then elasticity estimate(current effective price) else if count(sized signals[item.signal.driver_category = driver]) = 0 then 0 else sum(for sized in sized signals[item.signal.driver_category = driver] return sized.effect) |
| 6 | Set driver contribution to {contribution: weighted per-unit contribution(magnitude, driver weight(driver attribution weighting rubric, driver)), magnitude: magnitude, driver: driver} |
| 7 | Set total correction to sum(for contribution in driver contributions return contribution.contribution) |
| 8 | Set forecast move to baseline.move + total correction |
| 9 | Set forecast direction to movement direction(forecast move, current effective price, dead-zone threshold) |
| 10 | Set forecast magnitude to abs(forecast move) |
| 11 | Set forecast band to {lower: forecast move - baseline.interval offsets.lower bound offset, upper: forecast move + baseline.interval offsets.upper bound offset} |
| 12 | Set flagged conflicts to for sized in sized signals[list contains(triangulated signals, item.signal) and movement direction(item.contribution, current effective price, dead-zone threshold) != "stable" and movement direction(item.contribution, current effective price, dead-zone threshold) != baseline.direction] return {baseline direction: baseline.direction, signal: sized.signal, contribution: sized.contribution} |
| 13 | End |

Before running the calculation, resolve each signal under [`§ Predict Computation § Driver Attribution § Sizing a signal`](#sizing-a-signal).

Store the pinned component observations, terms and model versions with the baseline. Before summing a driver's corrections, retain each signal reference, model version when used, signed effect and effective weight. Capture the signed amount from each model call or conversion at its original precision before assigning the six-decimal signed effect. Keep both amounts in the rationale. These records explain a zero total from offsetting effects.

Each conflict records the signal's individually weighted, six-decimal effect used to test its direction and size against the baseline. For each driver, sum the retained signed effects, then weight the sum and round the contribution to six decimals. Thus independently rounded signal amounts can sum to a different value from the recorded driver contribution. The baseline move plus the driver contributions reconciles to the published forecast move. The pinned rubric identifies the weights used.

Elasticity's magnitude always comes from the named model alone. No document ever backs it. Competitor plans is different. The competitor price-response model estimates how this competitor has historically reacted to comparable triggers, trained and validated against [`specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check`](/specs/application/technical/materialization-service/forecast-materialization.md#realized-outcome-check) rather than asserted. Its recalibration is [`specs/application/technical/materialization-service/forecast-materialization.md § Open Questions [Name: Recalibration]`](/specs/application/technical/materialization-service/forecast-materialization.md#open-questions)'s subject. The model translates a Driver Signal's trigger into a magnitude. Without a signal to translate, it estimates no magnitude. A qualifying trigger and the model together explain the effect, including an estimate of zero. Without a trigger the driver contributes zero and no model runs for it. For a given driver, driver_evidence ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)) records a signal, a model, both together, or neither. The evidence a Query user sees for a driver ([`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do)) is therefore the same source the computation used, never a description assembled after the fact.

#### Sizing a signal

Take the signed midpoint of a reported range before conversion. Retain the source range, unit and pinned evidence for the conversion basis. Express each effect in the forecast currency per unit. A usable basis includes any exchange rate required to reach that currency. Driver weights are dimensionless and apply once to the monetary effects.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Sizing source, Reported unit, Usable basis?

| Sizing source | Reported unit | Usable basis? | Effect or conversion factor |
|---|---|---|---|
| "response model" | - | - | Use the competitor price response directly |
| "report" | "forecast currency per unit" | - | Factor 1 |
| "report" | "percentage points" | true | Documented monetary base per unit in forecast currency divided by 100 |
| "report" | "foreign currency per unit" | true | Pinned reconciliation exchange rate |
| "report" | "other" | true | Documented factor into forecast currency per unit |
| "report" | not("forecast currency per unit") | false | Withhold the signal for review before sizing |

### Confidence and rationale package

Rationale here means a Rationale Record ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Rationale Record`](/specs/application/technical/data-model.md#rationale-record)), the structured fields it defines rather than prose. With those fields, the answer can show how the number was built and why its confidence sits where it does. Nothing reaches the output layer unaccompanied by this record. confidence_score is a declared, versioned formula rather than a learned model, as the driver attribution weighting rubric is. The initial installation has no labeled outcome history for calibration. A declared formula is also explainable to a customer questioning a number, in a way a trained model is not. An Algorithm computes confidence_score.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - Driver Signals used in this answer
  - forecast scoring date
  - snapshot date
  - Rationale Record's conflicts
  - confidence scoring weighting rubric

**Output:**
  - confidence score
  - source credibility score
  - data freshness score
  - triangulation agreement score
  - confidence component weights

**Runs When:**
  - [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration § Question run`](/specs/application/technical/engineering-and-production-considerations.md#question-run)
  - [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-materialization)

| Step | Action |
|---|---|
| 1 | Set source credibility score to if count(Driver Signals used in this answer) = 0 then null else source credibility(Driver Signals used in this answer) |
| 2 | Set data freshness score to if count(Driver Signals used in this answer) = 0 then data freshness(forecast scoring date - snapshot date) else min(data freshness(forecast scoring date - snapshot date), data freshness signals(Driver Signals used in this answer, forecast scoring date)) |
| 3 | Set triangulation agreement score to if count(Driver Signals used in this answer) = 0 then null else triangulation agreement(Rationale Record's conflicts) |
| 4 | Set confidence component weights to if count(Driver Signals used in this answer) = 0 then {source credibility: 0, data freshness: 1, triangulation agreement: 0} else {source credibility: confidence scoring weighting rubric.source credibility, data freshness: confidence scoring weighting rubric.data freshness, triangulation agreement: confidence scoring weighting rubric.triangulation agreement} |
| 5 | Set confidence score to if count(Driver Signals used in this answer) = 0 then data freshness score else source credibility score * confidence component weights.source credibility + data freshness score * confidence component weights.data freshness + triangulation agreement score * confidence component weights.triangulation agreement |
| 6 | Set confidence score to if count(Rationale Record's conflicts) > 0 then min(confidence score, confidence scoring weighting rubric.flagged conflict ceiling) else confidence score |
| 7 | End |

Capture the UTC date once when a scheduled or live calculation begins. Retain that date with the snapshot and signal dates used for freshness. A published cell, exact live match or reopened delivery returns the recorded score. An older forecast whose original calculation date cannot be established keeps its recorded score and shows the date as unknown.

Each scoring rubric version pins its component mappings as well as its weights and ceiling. Save the contributing lowest-credibility sources, freshness dates, conflicts, component applicability, effective weights and any ceiling adjustment with the score. When only snapshot freshness applies, retain its date and record why the other components have zero weight.

Baseline evidence retains model validation dates. Their role in scoring follows [`specs/application/technical/model-registry.md § Open Questions [Name: Model Freshness in Predict]`](/specs/application/technical/model-registry.md#open-questions).

A scheduled cell or matching live bundle returns the stored forecast and rationale. A supported live miss stages the completed forecast and rationale together for Position. Its answer transaction publishes them under the captured key ([`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance)). Committed forecasts from either origin enter [`specs/application/technical/materialization-service/forecast-materialization.md § Realized outcome check`](/specs/application/technical/materialization-service/forecast-materialization.md#realized-outcome-check) and [`specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report`](/specs/application/technical/query-service/evidence-and-accuracy-reporting.md#bulk-evidence-and-accuracy-report). A question that receives either bundle records its own Delivered Answer. Rendering draws on the facts selected for this question ([`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer)`](/specs/application/technical/query-service/layered-output-synthesis.md#layered-output-synthesis-producing-the-answer)).

#### Forecast confidence warning

Apply the pinned confidence rubric to the final score after any conflict ceiling. Store the threshold, rubric version and warning with the forecast rationale for both scheduled and live forecasts.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Confidence score \
**Computed:** Low confidence warning?

| Confidence score | Low confidence warning? |
|---|---|
| < confidence scoring weighting rubric.warning threshold | true |
| >= confidence scoring weighting rubric.warning threshold | false |

Show the warning with the forecast figures even when the narrative is unavailable. Reopening a delivery reads [`§ Predict Computation § Confidence and rationale package § Historical warning assessment`](#historical-warning-assessment).

#### Historical warning assessment

A Query user reopening a forecast receives the assessment its original evidence supports. Recovery uses the final score and the threshold from that forecast's own rubric version. This is the historical assessment shown to the user under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Assessment retained?, Original score and threshold recoverable?

| Assessment retained? | Original score and threshold recoverable? | Assessment shown |
|---|---|---|
| true | - | Retained assessment |
| false | true | Result of [`§ Predict Computation § Confidence and rationale package § Forecast confidence warning`](#forecast-confidence-warning) on the original inputs |
| false | false | Historical assessment unavailable. Identify the missing original score, threshold or both. |

#### A flagged conflict's ceiling

A Constraint on the packaging Algorithm's output:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
**Why:** A flagged conflict is a real disagreement with the baseline, surfaced to the Query user. Without the ceiling, other, unrelated inputs that happen to score well could outweigh it in the confidence score. Triangulation surfaces a conflict rather than averaging it away for the same reason ([`§ Predict Computation § Triangulation and conflict checks`](#triangulation-and-conflict-checks)).

| Constraint | Applies To | Enforced By |
|---|---|---|
| count(Rationale Record's conflicts) = 0 or confidence score <= confidence scoring weighting rubric.flagged conflict ceiling | after [`§ Predict Computation § Confidence and rationale package`](#confidence-and-rationale-package) | [`§ Predict Computation § Confidence and rationale package [Step: 6]`](#confidence-and-rationale-package) |

## Facts

**Records:**
  - **Name:** States a fact about what is forecast? \
    **Type:** boolean \
    **Means:** whether the event states a fact about the competitor's own list price or promotional depth rather than requiring inference about how the event translates into a price effect

  - **Name:** forecast window \
    **Type:** context<start date: date, end date: date> \
    **Means:** the immutable target interval resolved from the pinned data vintage, horizon and observation calendar by [`specs/application/technical/materialization-service/forecast-materialization.md § Forecast materialization § Forecast period`](/specs/application/technical/materialization-service/forecast-materialization.md#forecast-period)

  - **Name:** component price observations \
    **Type:** list<context<effective date: date, list price: number, promotional depth: number, rebate: number, surcharge: number, currency: string>> \
    **Means:** separately observed per-unit amounts on the same dates and currency, pinned to the data vintage. Equal historical net prices need not have equal components

  - **Name:** rebate at horizon \
    **Type:** number \
    **Means:** the rebate per unit in the period from terms known at the data vintage. Where a future term is unspecified, it is the latest observed per-unit rebate

  - **Name:** surcharge at horizon \
    **Type:** number \
    **Means:** the surcharge per unit in the period from terms known at the data vintage. Where a future term is unspecified, it is the latest observed per-unit surcharge

  - **Name:** net commercial adjustment \
    **Type:** number \
    **Means:** surcharge less rebate per unit for the target period

  - **Name:** current effective price \
    **Type:** number \
    **Means:** the competitor's current effective price in the forecast geography's resolved currency

  - **Name:** signals routed here \
    **Type:** list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>> \
    **Means:** the routed Driver Signals, each retaining its durable record reference in the business unit namespace and source_citation pointing to the supporting chunk. Sizing and conflict records carry that same signal. Entity type and code identify the subject. For a direct effect the singleton currency factors list stores resolved currency per unit per reported unit. A model-sized trigger needs no conversion factor. A stated magnitude is a singleton list containing its signed value, including [0]. A qualifying competitor-plan trigger with no magnitude has an empty list. Only the model-sized route admits that absence. Other unsized events remain in review.

  - **Name:** movement direction \
    **Type:** function<number, number, number> -> string \
    **Derivation:** function(move amount, starting price, threshold share) if move amount = 0 then "stable" else if starting price > 0 and abs(move amount) < threshold share * starting price then "stable" else if move amount > 0 then "increase" else "decrease" \
    **Means:** direction of a signed effective price move at the unit's threshold under [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Stable price or movement`](/specs/application/product/tenant-administration/business-unit-settings.md#stable-price-or-movement)

  - **Name:** dead-zone threshold \
    **Type:** number \
    **Unit:** ratio \
    **Means:** the business unit's dead-zone threshold as a share of current effective price

  - **Name:** baseline list price \
    **Type:** context<forecast list price: number, lower bound offset: number, upper bound offset: number> \
    **Means:** the trend-and-seasonality baseline model's forecast list price and declared offsets

  - **Name:** promotional depth \
    **Type:** context<promotional depth: number, lower bound offset: number, upper bound offset: number> \
    **Means:** the promotional-depth cadence model's forecast depth and declared offsets

  - **Name:** trend and seasonality forecast \
    **Type:** function<list<context<effective date: date, list price: number, promotional depth: number, rebate: number, surcharge: number, currency: string>>, context<start date: date, end date: date>, list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>>> -> context<forecast list price: number, lower bound offset: number, upper bound offset: number> \
    **Means:** the trend-and-seasonality baseline model's forecast and declared offsets

  - **Name:** promotional depth cadence forecast \
    **Type:** function<list<context<effective date: date, list price: number, promotional depth: number, rebate: number, surcharge: number, currency: string>>, context<start date: date, end date: date>, list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>>> -> context<promotional depth: number, lower bound offset: number, upper bound offset: number> \
    **Means:** the promotional-depth cadence model's forecast and declared offsets

  - **Name:** baseline forecast effective price \
    **Type:** number \
    **Means:** the baseline's forecast effective price at the horizon

  - **Name:** baseline move \
    **Type:** number \
    **Means:** the baseline forecast effective price less current effective price

  - **Name:** baseline direction \
    **Type:** string \
    **Values:** "increase", "decrease", "stable" \
    **Means:** the direction of the baseline move under the dead-zone test

  - **Name:** baseline interval offsets \
    **Type:** context<lower bound offset: number, upper bound offset: number> \
    **Means:** the independently summed lower and upper offsets from the two forecasting models

  - **Name:** baseline \
    **Type:** context<move: number, direction: string, interval offsets: context<lower bound offset: number, upper bound offset: number>> \
    **Means:** the completed baseline passed to Driver Attribution

  - **Name:** driver attribution weighting rubric \
    **Type:** context<version: string, entries: list<context<driver: string, weight: number>>> \
    **Means:** the pinned attribution version and exactly one numeric weight for each named driver

  - **Name:** driver weight \
    **Type:** function<context<version: string, entries: list<context<driver: string, weight: number>>>, string> -> number \
    **Derivation:** function(rubric, driver name) rubric.entries[item.driver = driver name][1].weight \
    **Means:** the unique weight for the given driver in the supplied attribution rubric

  - **Name:** elasticity estimate \
    **Type:** function<number> -> number \
    **Means:** the elasticity model's estimate for the current effective price

  - **Name:** competitor price response \
    **Type:** function<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>> -> number \
    **Means:** the model's signed price effect for one competitor-plan event, including an event with no stated magnitude

  - **Name:** weighted per-unit contribution \
    **Type:** function<number, number> -> number \
    **Decimal Places:** 6 \
    **Derivation:** function(effect, weight) effect * weight \
    **Means:** the signed weighted effect in the geography's local currency per unit, rounded half even

  - **Name:** signed effect \
    **Type:** number \
    **Decimal Places:** 6 \
    **Means:** the signal's signed price effect in market currency per unit, rounded half even before storage and weighting

  - **Name:** sized signal \
    **Type:** context<signal: context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>, effect: number, contribution: number> \
    **Means:** one routed signal with its signed effect and weighted contribution

  - **Name:** sized signals \
    **Type:** list<context<signal: context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>, effect: number, contribution: number>> \
    **Means:** the effects and contributions gathered for this forecast

  - **Name:** magnitude \
    **Type:** number \
    **Means:** the magnitude retrieved or estimated for the current driver

  - **Name:** driver contribution \
    **Type:** context<driver: string, magnitude: number, contribution: number> \
    **Means:** the current driver, its magnitude, and its magnitude times its rubric weight

  - **Name:** driver contributions \
    **Type:** list<context<driver: string, magnitude: number, contribution: number>> \
    **Initial Value:** [] \
    **Means:** each driver's magnitude and weighted contribution

  - **Name:** total correction \
    **Type:** number \
    **Means:** the sum of all driver contributions

  - **Name:** forecast move \
    **Type:** number \
    **Means:** the baseline move plus the total correction

  - **Name:** forecast direction \
    **Type:** string \
    **Values:** "increase", "decrease", "stable" \
    **Means:** the direction of the completed forecast under the dead-zone test

  - **Name:** forecast magnitude \
    **Type:** number \
    **Means:** the absolute size of the forecast move

  - **Name:** forecast band \
    **Type:** context<lower: number, upper: number> \
    **Means:** the completed forecast's baseline interval offsets placed around its move

  - **Name:** triangulated signals \
    **Type:** list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>> \
    **Means:** the signals selected by triangulation for conflict checking

  - **Name:** flagged conflicts \
    **Type:** list<context<baseline direction: string, signal: context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>, contribution: number>> \
    **Initial Value:** [] \
    **Means:** each conflict recorded with the baseline's direction, the disagreeing signal and its individually rounded weighted effect used in the conflict test

  - **Name:** Driver Signals used in this answer \
    **Type:** list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>> \
    **Means:** every Driver Signal whose evidence contributes to the answer

  - **Name:** forecast scoring date \
    **Type:** date \
    **Means:** UTC calendar date of the original forecast calculation, captured once for that calculation

  - **Name:** snapshot date \
    **Type:** date \
    **Means:** UTC calendar date of the pinned Data Vintage's computed_at

  - **Name:** Rationale Record's conflicts \
    **Type:** list<context<baseline direction: string, signal: context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>, contribution: number>> \
    **Means:** the conflicts already recorded in the Rationale Record

  - **Name:** confidence scoring weighting rubric \
    **Type:** context<source credibility: number, data freshness: number, triangulation agreement: number, flagged conflict ceiling: number, warning threshold: number> \
    **Means:** the versioned rubric that weights the confidence components and supplies the flagged-conflict ceiling and a warning threshold on the final score's scale

  - **Name:** source credibility \
    **Type:** function<list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>>> -> number \
    **Means:** the rubric's score for the lowest credibility tier among a set of Driver Signals

  - **Name:** data freshness \
    **Type:** function<days and time duration> -> number \
    **Means:** the rubric's score for a snapshot's age

  - **Name:** data freshness signals \
    **Type:** function<list<context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>>, date> -> number \
    **Means:** the pinned rubric's freshness score for the contributing signals, using their effective dates and the forecast scoring date

  - **Name:** triangulation agreement \
    **Type:** function<list<context<baseline direction: string, signal: context<signal reference: string, source_citation: string, entity type: string, entity code: string, reported unit: string, currency factors: list<number>, driver_category: string, event_type: string, direction: string, reported magnitudes: list<number>, effective_date: date, source_type: string, extraction_model_version: string, credibility_tier: string>, contribution: number>>> -> number \
    **Means:** the rubric's full score when no conflict is present. It is the rubric's reduced score when one is present

  - **Name:** source credibility score \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the rubric score for the weakest contributing source. It is absent when no Driver Signal contributed

  - **Name:** data freshness score \
    **Type:** number \
    **Means:** the score for data freshness under the rubric's declared staleness bands

  - **Name:** triangulation agreement score \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the agreement score for a forecast using Driver Signals. It is absent when none contributed

  - **Name:** confidence component weights \
    **Type:** context<source credibility: number, data freshness: number, triangulation agreement: number> \
    **Means:** the effective weights applied to this forecast under the confidence calculation

  - **Name:** confidence score \
    **Type:** number \
    **Means:** the completed confidence score

  - **Name:** low confidence warning? \
    **Type:** boolean \
    **Means:** whether the final forecast score is strictly below the warning threshold pinned to the forecast
