## Forecast materialization

The Predict computation in [`specs/application/technical/predict-computation.md § Predict Computation`](/specs/application/technical/predict-computation.md#predict-computation) does not wait for a question to be asked. It produces the prepared forecast that [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do) describes a question retrieving. The computation runs nightly, whenever the underlying competitor data refreshes, or on demand when a control plane admin triggers it for their own business unit. Each run covers a grid of competitor, brand, geography, and horizon, with horizons of 1, 3, 6, and 12 months. For each combination, the run computes and stores an Effective Price Forecast ([`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](/specs/application/technical/data-model.md#effective-price-forecast)): the forecast and its rationale together, as facts. A rendered sentence about those facts is not stored here. [`specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering`](/specs/application/technical/query-service/layered-output-synthesis.md#narrative-rendering) produces it separately.

For each tracked competitor brand, publish only the markets grounded for that brand under [`specs/application/technical/materialization-service/reconciliation.md § Product and Geography Reconciliation § Geography normalization`](/specs/application/technical/materialization-service/reconciliation.md#geography-normalization). A reliably mapped competitor metro qualifies even when Brand A's data resolves only to the state. Apply the competitor coverage boundary in [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows`](/specs/application/product/answer-engine/drill-down.md#what-a-granularity-drill-down-shows) even where Brand A sales reach individual stores.

For each run, read one effective revision of [`specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § Tracked brand membership`](/specs/application/technical/data-model.md#tracked-brand-membership) and pin the reconciled markets, standard horizons, data vintage, full forecast model map, business-unit configuration and application version in an immutable publication manifest. Stage the forecast and rationale for each required key under the run ID. Capture the current publication identifier as the expected predecessor, including an absent identifier on first publication. Apply [`§ Forecast materialization § Publication decision`](#publication-decision) in one transaction. Readers capture one published manifest per request.

Apply retirement under [`specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management`](/specs/application/product/tenant-administration/reference-data-management.md#reference-data-management). After the switch, reject new requests for the retired competitor both on and off the grid. Earlier forecasts and deliveries remain addressable by identifier.

Materializing the full grid eagerly, rather than computing narrower slices on demand, trades infrastructure cost for response time by design. The primary user is a time-constrained executive, who reacts to a slow or clunky tool by switching to a competing one, not by tolerating it. For that user, a search-box-fast answer across the whole grid a business unit tracks matters more than the compute spent on combinations a given query never touches. Storage and compute are the cheaper side of that trade.

The forecast's configuration version identifies the threshold used at computation under [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings). See [`specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Effective Price Forecast`](/specs/application/technical/data-model.md#effective-price-forecast).

Use [`§ Forecast materialization § Unit refresh`](#unit-refresh) for each unit independently. The durable workflow in [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Orchestration`](/specs/application/technical/engineering-and-production-considerations.md#orchestration) owns scheduling and restart.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § The Answer`](/specs/application/technical/architecture.md#the-answer) render this.

### Publication decision

Compare the expected predecessor with the unit's current identifier at the switch. Two absent identifiers match. A retained publication stays readable until the switch succeeds. With no current publication the unit remains unavailable. Staged rows are private to the run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Predecessor matches?, One supported window per key?, Every bundle complete?

| Predecessor matches? | One supported window per key? | Every bundle complete? | Publication result |
|---|---|---|---|
| false | - | - | Superseded, leave the current publication unchanged |
| true | false | - | Failed, leave the current publication unchanged |
| true | true | false | Failed, leave the current publication unchanged |
| true | true | true | Publish the complete manifest and its bundles together |

A Control plane admin's on-demand run is the one [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings) describes.

### Unit refresh

Serialize transitions for each business unit. Retain the active run identity, pinned inputs, waiting request and covered trigger interval across worker restarts. Commit a run's disposition and promotion of waiting work together. Only the active identity can finish. A promoted run takes the latest inputs when it starts.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| idle | No active or waiting run | Yes | No |
| running | One active run with pinned inputs | No | No |
| waiting | One active run and one request covering all later triggers so far | No | No |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| idle | running | A refresh is requested |
| running | waiting | A refresh is requested |
| running | idle | The active run finishes |
| waiting | running | The active run finishes |

**Table Name:** Trigger Classes

| Member | Class |
|---|---|
| An uncovered scheduled tick falls due | A refresh is requested |
| The unit receives refreshed data | A refresh is requested |
| A Control plane admin requests a run | A refresh is requested |
| The scheduler submits a catch-up request | A refresh is requested |
| The active run publishes | The active run finishes |
| The active run fails | The active run finishes |
| The active run is superseded | The active run finishes |

Further requests while waiting extend the waiting interval without starting another run.

On restart resume the retained state. Resume interrupted work under its original run identity. Reconcile due ticks against recorded coverage, including work already active or waiting. Submit one catch-up request for the uncovered interval and record its bounds, covering run and disposition. A late tick already covered requires no work.

### Forecast period

Persist the origin date, horizon, target date, measurement basis, inclusive window start and exclusive end with both scheduled and live forecasts. Resolve a relative month horizon by adding calendar months to the UTC date of the data vintage, clipping to the destination month's last day. Preserve the requested unit for other supported horizons. The target measurement interval is the single declared observation period for that forecast's effective-price series that contains the target date. Use the pinned source calendar and price basis for that series. An ambiguous or unsupported basis makes that forecast unavailable. Do not average prices over the whole lead time. A daily series with a March 1 origin and a six-month horizon has window [September 1, September 2); a monthly series has [September 1, October 1). Both computation and comparison take those exact boundaries.

## Realized outcome check

On each materialization cadence, check every successfully published batch forecast and committed live forecast, including forecasts with no deliveries. Retain the scheduled cutoff. Process missed cutoffs in order, oldest first, before advancing to the current one. A late invocation uses its original cutoff. A retry resumes the earliest unfinished cutoff.

Apply [`§ Realized outcome check § Comparison eligibility`](#comparison-eligibility) using the original terms. Recover a legacy interval only from the pinned grid key or question, vintage and measurement calendar. Select the first complete comparable actuals vintage available by the cutoff in ingestion order, breaking ties by immutable vintage ID. Require the same unit, competitor brand, geography, currency, physical unit, price basis and interval. Reconstruct the observation with Predict's period aggregation and net components. Reconsider pending forecasts at the next cutoff.

Apply [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Reading the verdict`](/specs/application/product/accuracy-governance.md#reading-the-verdict) with the forecast's original threshold. At a zero starting price an in-band observation can still be judged. An out-of-band nonzero move has no percentage direction at that base.

Only a scored result creates a Realized Outcome. In one transaction insert against a unique forecast ID, recording the compared window, observed effective price, actuals vintage and source references, move, error and verdict. A concurrent or retried check returns the winning stored result. Later observations cannot rewrite it. For each unscored forecast, atomically retain the latest check's cutoff, state, reason and any signed error returned by the comparison, separately from the immutable forecast. The signed error is null when the comparison could not establish it. An older check cannot replace a newer disposition. A scored outcome takes precedence over every unscored check. Report the recorded reason and any known error with the state. An unscored check supplies no verdict and does not enter the accuracy denominator.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - movement direction: [`specs/application/technical/predict-computation.md § Facts [Name: movement direction]`](/specs/application/technical/predict-computation.md#facts)
  - forecast comparison
  - observation eligibility
  - observed price
  - existing comparison

**Output:**
  - comparison result

**Runs When:**
  - the scheduled outcome-check job considers one persisted forecast

| Step | Action |
|---|---|
| 1 | If existing comparison != null, Set comparison result to existing comparison, End; otherwise, continue |
| 2 | If observation eligibility.state != "ready", Set comparison result to {state: observation eligibility.state, reason: observation eligibility.reason, move: null, error: null, verdict: null}, End; otherwise, continue |
| 3 | Set actual move to observed price - forecast comparison.start |
| 4 | If forecast comparison.start = 0 and actual move != 0 and (actual move < forecast comparison.lower or actual move > forecast comparison.upper), Set comparison result to {state: "unevaluable", reason: "zero starting price prevents direction comparison", move: actual move, error: forecast comparison.move - actual move, verdict: null}, End; otherwise, continue |
| 5 | Set signed error to forecast comparison.move - actual move |
| 6 | Set actual direction to movement direction(actual move, forecast comparison.start, forecast comparison.threshold) |
| 7 | Set comparison result to {state: "scored", reason: null, move: actual move, error: signed error, verdict: if forecast comparison.lower <= actual move and actual move <= forecast comparison.upper then "Right" else if forecast comparison.direction = actual direction then "Right direction" else "Wrong"} |
| 8 | End |

Accumulated Realized Outcomes supply evidence for evaluating the driver weights in [`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution). They also inform evaluation of the confidence weights in [`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package). Acme AI uses the outcomes to train and validate the competitor price-response model. [`§ Open Questions [Name: Recalibration]`](#open-questions) records how Acme AI responds to that evidence.

### Comparison eligibility

Resolve the observation state for each forecast without an existing outcome, using the check's captured cutoff under [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § When a comparison is possible`](/specs/application/product/accuracy-governance.md#when-a-comparison-is-possible).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Original terms recoverable?, Single target window?, Window closed?, Comparable actuals available? \
**Computed:** Observation eligibility

| Original terms recoverable? | Single target window? | Window closed? | Comparable actuals available? | Observation eligibility |
|---|---|---|---|---|
| false | - | - | - | {state: "unevaluable", reason: "original comparison terms unavailable"} |
| true | false | - | - | {state: "unevaluable", reason: "original target window unresolved"} |
| true | true | false | - | {state: "pending period", reason: "target window still open"} |
| true | true | true | false | {state: "pending actuals", reason: "comparable observations incomplete"} |
| true | true | true | true | {state: "ready", reason: null} |

## Facts

**Records:**
  - **Name:** original terms recoverable? \
    **Type:** boolean \
    **Means:** whether the forecast's original price, move, band, direction, threshold and price basis can be established from pinned evidence

  - **Name:** single target window? \
    **Type:** boolean \
    **Means:** whether the forecast's stored interval identifies exactly one target window. For a legacy forecast with no stored interval, it is whether the original vintage, horizon and measurement calendar identify exactly one target window.

  - **Name:** window closed? \
    **Type:** boolean \
    **Means:** whether the exclusive end is at or before the captured check cutoff

  - **Name:** comparable actuals available? \
    **Type:** boolean \
    **Means:** whether an eligible vintage at the cutoff provides complete matching observations for the entire window

  - **Name:** forecast comparison \
    **Type:** context<start: number, move: number, lower: number, upper: number, direction: string, threshold: number> \
    **Means:** the original forecast's starting effective price, predicted move, inclusive move bounds, predicted direction and original fractional stable-price threshold

  - **Name:** observation eligibility \
    **Type:** context<state: string, reason: string> \
    **Means:** the comparison disposition and its reason from the eligibility decision at the pinned cutoff

  - **Name:** observed price \
    **Type:** number \
    **May Be Absent:** Yes \
    **Means:** the comparable effective price for the whole target window from the selected actuals vintage. It is present whenever it is ready.

  - **Name:** actual move \
    **Type:** number \
    **Means:** observed effective price minus the forecast's starting price

  - **Name:** signed error \
    **Type:** number \
    **Means:** forecast move minus actual move

  - **Name:** actual direction \
    **Type:** string \
    **Values:** "stable", "increase", "decrease" \
    **Means:** realized direction under the original threshold

  - **Name:** existing comparison \
    **Type:** context<state: string, reason: string, move: number, error: number, verdict: string> \
    **May Be Absent:** Yes \
    **Means:** the immutable scored result already stored for this forecast ID. It is null when no scored result is stored.

  - **Name:** comparison result \
    **Type:** context<state: string, reason: string, move: number, error: number, verdict: string> \
    **Means:** the comparison disposition. Where the forecast was scored, it also carries the numerical values. Where a zero starting price left a move's direction uncompared, it also carries the actual move and the forecast's error.

## Open Questions

**Records:**
  - **Name:** Recalibration \
    **Open Question:** What trend in Realized Outcomes counts as drift worth acting on, and how are the driver attribution weighting rubric, the confidence scoring weighting rubric, and the competitor price-response model recalibrated against them, once enough Realized Outcomes have accumulated to judge? \
    **Provisional Answer:** No trend in Realized Outcomes is defined as drift. Nothing is recalibrated automatically. Acme AI judges the pattern a Platform admin sees across business units. Each rubric and model stays at the version the installation pins until a model release replaces it. \
    **Impacts:** what accumulated Realized Outcomes are for, in [`§ Realized outcome check`](#realized-outcome-check); the competitor price-response model's training and validation, in [`specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution`](/specs/application/technical/predict-computation.md#driver-attribution); the declared confidence scoring rubric ([`specs/application/technical/predict-computation.md § Predict Computation § Confidence and rationale package`](/specs/application/technical/predict-computation.md#confidence-and-rationale-package)); a recalibrated model reaching a customer without an application upgrade ([`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations`](/specs/application/technical/engineering-and-production-considerations.md#engineering-and-production-considerations)); drift monitoring's watch on the trend in forecast_error ([`specs/application/technical/evaluation-and-monitoring.md § Evaluation and monitoring`](/specs/application/technical/evaluation-and-monitoring.md#evaluation-and-monitoring)); and how the pattern a Platform admin sees reaches the platform ([`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy)).
