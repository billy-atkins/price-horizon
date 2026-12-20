---
technical-specs:
  - specs/application/technical/architecture.md
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/glossary-and-grounding.md
  - specs/application/technical/materialization-service/driver-signal-extraction.md
  - specs/application/technical/materialization-service/forecast-materialization.md
  - specs/application/technical/model-registry.md
  - specs/application/technical/predict-computation.md
  - specs/application/technical/query-service/intent-and-retrieval.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Predict: what will the competitor do

Effective price is the net price realized per unit over the period asked about: list price minus trade promotions and rebates, plus any surcharges. It is neither the list price nor the shelf price. A competitor's effective price can therefore move significantly from one month to the next while its sticker price stays the same, because a bigger promotion moved it. Predict forecasts this number.

The forecast gives the direction and size of the competitor's likely move in effective price. It is built from a baseline and a set of corrections, and the answer keeps both visible, as [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes) requires. The baseline is the move the competitor's own price trend and usual promotional calendar point to by the horizon, adjusted for any price change or promotion the competitor has already announced. Each driver in the decomposition graph then adds a correction, sized by the evidence behind it and by the driver's weight in a versioned weighting rubric. The forecast is exactly the baseline plus those corrections. The decomposition graph shows each one. The chart then accounts for how the number was built instead of explaining it afterward. The baseline opens to what it was built from: the price history as of when it was taken, the forecasting models that carried it forward and when each was last validated, and any announcement that adjusted it.

Most of that evidence exists before anyone asks. As documents arrive, the system reads the facts in them that bear on price, such as a tax change or a competitor's stated plan. It tags each fact with how credible its type of source is, and records it. A regulator's filing ranks above licensed third-party commentary. Licensed third-party commentary ranks above an internal analyst note. See [`§ Predict: what will the competitor do § Evidence admission`](#evidence-admission) for the conditions on using a fact.

An event specific to one brand affects only that brand. A source explicitly covering several brands can affect each of them during its effective period.

For each tracked competitor brand and grounded market, a business unit publishes forecasts at 1, 3, 6 and 12 months. A question at one of those horizons reads its published forecast. For another lead time, such as nine months, the result depends on the target period, model support and availability of a matching forecast. The required models are those that forecast list price and promotional depth for the published data.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** One target observation period?, Support known for both models?, Both support the requested horizon?, Matching forecast available?, Calculation succeeded?

| One target observation period? | Support known for both models? | Both support the requested horizon? | Matching forecast available? | Calculation succeeded? | What the Query user sees |
|---|---|---|---|---|---|
| false | - | - | - | - | Forecast unavailable because the target period cannot be resolved |
| true | false | - | - | - | Forecast unavailable because support cannot be verified for a required model |
| true | true | false | - | - | Forecast unavailable because a required model excludes this lead time |
| true | true | true | true | - | A matching forecast |
| true | true | true | false | true | A forecast calculated for this request |
| true | true | true | false | false | Forecast unavailable, with the reason the calculation failed |

Outside the grid, [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows`](/specs/application/product/answer-engine/drill-down.md#what-a-granularity-drill-down-shows) determines whether the answer shows a local estimate, a regional reference or a reason the figure is unavailable. An untracked brand or a unit awaiting publication receives the reason. Positioning, simulation and the plain-language account are produced when the question is asked.

The confidence band is a range around the forecast. Its width comes from the uncertainty each of the underlying list-price and promotional-depth models carries. The confidence score is a separate reading of the evidence behind the forecast. It weighs how credible the weakest source is. Better sources never average away one poorly sourced fact. It also weighs how current the data is, and whether the evidence agrees with itself. The score uses the evidence available to the forecast.

The two can diverge. A forecast can sit inside a narrow band and still carry a lower confidence score, when the models are precise but a driver rests on a weakly sourced or stale fact. The confidence score opens to each of its reasons, as [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes) requires. Here each reason opens to its evidence: the weakest source itself, how old the data is and when each fact took effect, and any disagreement big enough to count as a price move. Classify the movement of each signal’s weighted effect under [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Stable price or movement`](/specs/application/product/tenant-administration/business-unit-settings.md#stable-price-or-movement). Determine whether that movement conflicts with the baseline under [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings § Disagreement with the baseline`](/specs/application/product/tenant-administration/business-unit-settings.md#disagreement-with-the-baseline). When a signal conflicts with the baseline, the answer names both sides and explains how the conflict limits confidence.

**Reference Key:** Layer \
**Required:** What It Shows

| Layer | What It Shows |
|---|---|
| Scorecard / heatmap | Competitor Brand's probabilistic price forecast, with a confidence band around it and a confidence score beside it, and Brand A's current price retrieved separately for each delivery with its source, including when Position fails. Predict shows this price only as a reference. Position supplies the price gap and relative price index under [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit) |
| Plain-language narrative | The expected impact and its KPI implications in business language, with the rationale behind the forecast, not just a score |
| Geographic visualization | A map from country to state or province to major metro, matching how the competitor's own pricing data is reported, showing how the top-line figure breaks down by region |
| Decomposition graph | The baseline and a chart of the underlying drivers (the competitor's own demand sensitivity, input cost, competitor strategy, consumer spending trends, and tax), with how much each contributes to the forecast |

Predict shows the current and forecast effective price per unit in the local currency of the forecast geography. A Query user viewing another market sees that market's currency.

A Query user can open each driver in the decomposition graph, and each qualitative fact the narrative names, to see the evidence behind it without leaving the analysis. Most show the qualitative document behind them: its source type, what it states, how credible that kind of source is, and when it took effect. Demand sensitivity has no document behind it. It is estimated, not reported. Opening it shows the model that produced the estimate and when that model was last validated. Competitor strategy shows both the document and the model that turned it into a magnitude, when a qualifying competitor plan contributes. A zero contribution opens to its cause and the evidence available for it. Here the sourcing guarantee ([`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes)) becomes visible to a Query user instead of only being asserted. The answer's own lineage ([`specs/application/product/logging-and-traceability.md § Logging and Traceability § Answer Lineage`](/specs/application/product/logging-and-traceability.md#answer-lineage)) refers to this same evidence view.

Explain a zero under [`§ Predict: what will the competitor do § Zero contributions`](#zero-contributions).

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) and [`specs/application/product/architecture.md § Diagrams § From Evidence to Answer`](/specs/application/product/architecture.md#from-evidence-to-answer) render this.

### Evidence admission

An event needs a clear governed type, effective date, direction and resolved product scope. Only competitor product launches and capacity changes require a price-response estimate from the model of past reactions. A reported quantity cannot replace that estimate. An estimate of zero counts. In this table, inability to size an event means insufficient evidence. An operational model failure follows the Predict failure rules.

For a direct rate the source must document the conversion base per unit, such as the taxable amount for a tax rate. For a stated range use the midpoint and show the range.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Event details clear?, Response estimate required?, Response model can size event?, Required conversion basis missing?, Reported amount available?

| Event details clear? | Response estimate required? | Response model can size event? | Required conversion basis missing? | Reported amount available? | Use in the forecast |
|---|---|---|---|---|---|
| false | - | - | - | - | Withhold for review |
| true | true | false | - | - | Withhold for review |
| true | true | true | - | - | Use the response estimate |
| true | false | - | true | - | Withhold the rate for review |
| true | false | - | false | false | Withhold for review |
| true | false | - | false | true | Use the reported amount |

### Forecast confidence score

For weighted evidence, multiply each component score by its effective weight and add the products. A flagged disagreement requires a contributing signal.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Qualitative signal contributes?, Disagreement flagged?

| Qualitative signal contributes? | Disagreement flagged? | Confidence score |
|---|---|---|
| false | - | Snapshot freshness alone. Mark source credibility and agreement inapplicable |
| true | false | Weighted evidence score |
| true | true | The lower of the weighted evidence score and the configured conflict ceiling |

### Event Type Taxonomy

The governed event types form a closed set. Every event type is declared here exactly once, with its driver category and its single downstream consumer. An event outside this set is sent to the review queue rather than being classified at runtime.

**Table Name:** Event Type Taxonomy \
**Reference Key:** Event Type \
**Required:** Driver Category, Route

| Event Type | Driver Category | Route |
|---|---|---|
| announced price change | competitor plans | Baseline |
| promotional calendar change | competitor plans | Baseline |
| product launch | competitor plans | Driver Attribution |
| capacity change | competitor plans | Driver Attribution |
| rate change | tax | Driver Attribution |
| tax change | tax | Driver Attribution |
| input cost change | input costs | Driver Attribution |
| discretionary spending change | discretionary spending | Driver Attribution |

### Zero contributions

For a zero contribution, show every explanation that applies. A weight of zero counts only when the driver has evidence. A rounded zero includes a nonzero effect that rounds to zero before weighting. Show the original signed amount, the signed effect before weighting and any model that supplied them. For a rounded zero, identify whether rounding occurred before or after weighting.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** No qualifying signal for a signal-driven driver?, Zero reported or modeled effect?, Nonzero effects cancel?, Evidence given zero weight?, Rounding produces zero? \
**Why:** A recorded zero effect and a zero weight can coexist. Both explain the result.

| No qualifying signal for a signal-driven driver? | Zero reported or modeled effect? | Nonzero effects cancel? | Evidence given zero weight? | Rounding produces zero? | Explanation |
|---|---|---|---|---|---|
| true | - | - | - | - | Identify the missing signal and show no unsupported model estimate |
| - | true | - | - | - | Show the zero effect with its source or model evidence |
| - | - | true | - | - | Show the offsetting signed effects and their sources |
| - | - | - | true | - | Show the effective weight and the evidence it applies to |
| - | - | - | - | true | Show the signed amount and weight and explain rounding |

### Test Scenarios

```gherkin
Scenario: A sized competitor plan outside the governed event types awaits review.
  Given the unit's Control plane admin has a competitor filing that announces a distribution contract change with a stated price effect of USD 0.20 per unit
  And the evidence identifies the competitor, geography and effective date, but the plan fits none of the accepted competitor-plan event types
  When a Control plane admin opens the unit's review queue
  Then the event is awaiting review and contributes nothing to the forecast

Scenario: A resolvable question returns a confidence-scored forecast.
  Given a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  And the competitor reports US pricing by state and by major metro in Texas
  When the question is answered
  Then the answer includes a forecast direction and magnitude for Competitor Brand's effective price, a confidence score, and a plain-language rationale stating what is driving the forecast
  And the answer includes a confidence band around the forecast
  And a map shows how the forecast breaks down from the United States through Texas to the major metros where the competitor reports prices
  And the answer includes a decomposition of the named drivers behind the forecast

Scenario: A confidence band and a confidence score can diverge without contradicting each other.
  Given a Query user has a Predict answer for Competitor Brand's effective price in Texas in 6 months, where the underlying list-price and promotional-depth models are both precise but the only fact behind input cost comes from an internal analyst note
  When the answer is shown
  Then the confidence band is narrow, reflecting the underlying models' own precision
  And the confidence score is lower, reflecting that weakly sourced fact
  And the answer shows both without flagging either as an error

Scenario: The forecast moves with effective price, not list price, when only promotional depth changes.
  Given Competitor Brand's list price in Texas is not expected to change within the 6-month horizon, but a promotional depth change is documented within it
  And the current published six-month Texas forecast for Competitor Brand included the promotional change in its baseline inputs
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the forecast reflects the promotional depth change even though list price itself is unchanged
  And opening the baseline shows the promotional change as what adjusted it, not a list price change

Scenario: A document-backed driver's evidence can be viewed without leaving the analysis.
  Given a Query user has a Predict answer for Competitor Brand's effective price in Texas in 6 months, with a tax change named as a contributing driver
  When the Query user opens the evidence behind that driver
  Then the answer shows the kind of source it came from, what it states, how credible that kind of source is, and when it took effect
  And the Query user has not left the analysis to see it

Scenario: A model-backed driver shows which model produced it, not a document that does not exist.
  Given a Query user has a Predict answer for Competitor Brand's effective price in Texas in 6 months, with demand sensitivity named as a contributing driver
  When the Query user opens the evidence behind that driver
  Then the answer names the model that produced it and when it was last validated
  And no document citation is shown, since none exists for this driver

Scenario: The forecast is exactly its baseline plus each driver's correction.
  Given a Query user has a Predict answer for Competitor Brand's effective price in Texas in 6 months
  When the answer is shown
  Then the decomposition graph shows the baseline and each driver's correction
  And the baseline plus those corrections equals the forecast move

Scenario: The baseline opens to what it was built from.
  Given Competitor Brand has announced a list price increase in Texas taking effect within 6 months
  And the current published six-month Texas forecast for Competitor Brand used that eligible announcement for the baseline
  When a Query user opens the baseline behind a Predict answer for Competitor Brand's effective price in Texas in 6 months
  Then the answer shows the price history the baseline was carried forward from, and as of when
  And it names the forecasting models that carried it forward, and when each was last validated
  And it shows the announcement that adjusted the baseline

Scenario: A supported nine-month forecast is built on a miss.
  Given a Query user selects tracked Competitor Brand in grounded Texas and asks for its effective price in nine months
  And the published list-price and promotional-depth models both support nine months, the target falls in one observation period, and no matching forecast exists
  When the forecast calculation succeeds
  Then the answer includes the Texas forecast, confidence score, decomposition graph and evidence behind each driver

Scenario: The requested lead time exceeds a required model's support.
  Given a Query user asks for tracked Competitor Brand in grounded Texas at eighteen months with one target period
  And both published models support every standard horizon
  And the list-price model supports eighteen months and the promotional-depth model excludes eighteen months
  When the user opens the answer
  Then the forecast is unavailable because the promotional-depth model excludes eighteen months

Scenario: Unknown model support prevents a new forecast.
  Given a Query user asks for tracked Competitor Brand in grounded Texas at nine months with one target period
  And the published promotional-depth model has no support declaration
  When the user asks again with an otherwise matching stored forecast available
  Then the answer explains that support for the promotional-depth model cannot be verified

Scenario: An ambiguous observation period prevents a forecast.
  Given a Query user asks for tracked Competitor Brand in grounded Texas at nine months and both required models support it
  When two observation periods match the target and the publication cannot resolve one
  Then the answer explains that the target observation period cannot be resolved

Scenario: The confidence score opens to the reasons behind it, naming the weakest source.
  Given the facts behind a Predict answer for Competitor Brand's effective price in Texas in 6 months come from a regulatory filing and from an internal analyst note
  When the Query user opens the confidence score
  Then source credibility reflects the internal analyst note, and names it
  And the answer shows how current the data is and whether the evidence agrees
  And each of those reasons can be opened to the evidence behind it without leaving the analysis

Scenario: A stated range is used at its midpoint and shown as the range.
  Given a Query user's evidence includes a Texas filing raising the snacks tax by 1 to 2 percentage points within six months and a documented taxable base of USD 20 per unit
  And the current published six-month Texas forecast for Competitor Brand admitted the filing with that taxable base
  When a Query user opens the tax driver behind a Predict answer for Competitor Brand's effective price in Texas in 6 months
  Then it shows the range the filing states
  And the driver evidence shows a midpoint increase of 1.5 percentage points and an effect of +USD 0.30 per unit before weighting

Scenario: A tax change with no stated size is held out of the forecast.
  Given a Query user's unit has a filing that says the Texas sales tax on snacks will rise within six months and gives no rate
  And the current published six-month Texas forecast for Competitor Brand processed the filing with no other evidence of the rate
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the tax driver shows no contribution from the filing
  When the unit's Control plane admin opens the review queue
  Then the filing is awaiting a usable rate

Scenario: A stated tax rate without a usable conversion stays in review.
  Given a Query user's unit has a filing that gives the applicable in-horizon Texas tax rate while the taxable base per unit is unavailable
  And the current published six-month Texas forecast for Competitor Brand processed the filing without a conversion basis
  When a Query user opens the forecast rationale
  Then the forecast shows no contribution from the filing
  When the unit's Control plane admin opens the review item
  Then the item identifies the missing taxable base per unit

Scenario: Evidence that disagrees holds the confidence score down, and is shown rather than averaged away.
  Given Competitor Brand's baseline in Texas is stable and a documented tax increase takes effect within six months
  And the tax signal alone raises the price by 4% after weighting against a stable-price threshold of 2%
  And the current published six-month Texas forecast for Competitor Brand used this weighted signal and threshold
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then opening the confidence score shows the disagreement as a reason it is held down
  And it names the tax document on one side and the stable baseline on the other

Scenario: A flagged tax correction limits confidence and explains the business effect.
  Given a Texas tax correction raises the competitor forecast by USD 0.20 per unit from an unchanged baseline of USD 10
  And the correction is flagged and the weighted score is 0.80 with a conflict ceiling of 0.60
  And Brand A's current price is USD 10 per unit
  When a Query user opens the forecast
  Then the score is 0.60 and the explanation identifies the ceiling
  And the narrative explains that Brand A would be USD 0.20 per unit cheaper if its price stays unchanged

Scenario: A reported capacity increase cannot supply a missing price estimate.
  Given a document reports a 10% capacity increase for Competitor Brand's product in Texas taking effect next month
  And the model of past reactions lacks enough detail to estimate the price effect
  And the next scheduled run includes that event in its pinned inputs for Competitor Brand in Texas
  When that run publishes the six-month forecast and a Query user opens it
  Then the unit's extraction review queue contains one item for that event
  And that publication excludes the event from the price correction and confidence score

Scenario: A competitor's product launch is used without a stated size.
  Given a document records Competitor Brand's launch of a new product in Texas taking effect within 6 months, without stating any price effect
  And the published six-month Texas forecast admitted that launch and used a nonzero estimate from the pinned competitor price-response model
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then competitor strategy contributes a correction sized by the model of Competitor Brand's past reactions
  And opening that driver shows both the document and the model

Scenario: A contributing source changes confidence for scheduled forecasts.
  Given a Query user compares two independent forecasts for tracked brand X in Texas at six months
  And both use the November 1, 2026 structured snapshot, November 3 UTC scoring date, and identical model, settings and rubric versions
  And each is produced by a separate scheduled run and read from its published cell with effective freshness 0.80
  And the first has no qualitative contribution while the second has one eligible agreeing licensed source with credibility 0.60 and agreement 1.00
  And the rubric weights credibility, freshness and agreement at 0.50, 0.30 and 0.20
  When the Query user opens each forecast's confidence explanation
  Then the first scores 0.80 and marks source credibility and agreement inapplicable
  And the second scores 0.74 and identifies the licensed source

Scenario: A contributing source changes confidence for live forecasts.
  Given a Query user compares two independent forecasts for tracked brand X in Texas at nine months
  And both use the November 1, 2026 structured snapshot, November 3 UTC scoring date, and identical model, settings and rubric versions
  And each is produced by a separate supported live request that misses its exact forecast key with effective freshness 0.80
  And the first has no qualitative contribution while the second has one eligible agreeing licensed source with credibility 0.60 and agreement 1.00
  And the rubric weights credibility, freshness and agreement at 0.50, 0.30 and 0.20
  When the Query user opens each forecast's confidence explanation
  Then the first scores 0.80 and marks source credibility and agreement inapplicable
  And the second scores 0.74 and identifies the licensed source

Scenario: The evidence view distinguishes all three source ranks.
  Given three forecasts each rely on one signal for the same tax increase in Texas
  And the first cites a regulatory filing, the second licensed commentary and the third an internal analyst note
  And the signals have the same timing, amount and taxable base
  When the Query user opens each source's credibility assessment
  Then the filing ranks above the commentary and the commentary ranks above the note

Scenario: A spending driver with no qualifying signal explains its zero.
  Given no spending signal qualifies for the competitor, geography and forecast window
  When the Query user opens the zero spending contribution
  Then the explanation identifies the missing signal

Scenario: Measured spending effects can cancel.
  Given two qualifying spending signals with equal and opposite signed effects and a nonzero driver weight
  When the Query user opens the zero spending contribution
  Then both signed effects and both source citations are visible
  And the explanation attributes the zero to their cancellation

Scenario: Competitor plans have no contribution without a qualifying signal.
  Given an available competitor-response model and no competitor-plans signal for the question
  When the Query user opens competitor plans in the decomposition
  Then its contribution is zero and the explanation identifies the missing signal
  And the evidence view attributes no estimate to the model for that driver

Scenario: Brand A's current price is a reference in Predict.
  Given two questions with identical competitor evidence and forecast versions
  And only Brand A's current reference price differs
  When the Query user compares the Predict scorecards
  Then each shows its own Brand A reference price alongside the same competitor forecast
  And neither Predict scorecard reports a computed price gap or relative price index

Scenario: A reused forecast keeps the reference for each delivery when Position fails.
  Given a Query user received a Texas forecast alongside Brand A’s current price of USD 4 per unit
  And a new observation puts Brand A’s Texas price at USD 5 per unit
  When the user receives the same competitor forecast again and Position exhausts its retries
  Then the partial answer shows USD 5 per unit with its source
  And reopening the earlier answer shows USD 4 per unit with the original source

Scenario: A brand-specific promotion does not alter a sibling brand's forecast.
  Given a competitor sells two brands in the same market
  And it announces deeper promotions only for the first brand
  And the selected six-month publication evaluated the announcement for both brands in its effective period
  When the Query user opens each brand's baseline evidence for that period
  Then only the first brand's baseline cites the promotion
  When a replacement publication uses a later announcement explicitly covering both brands
  And the user opens both replacement baselines for its effective period
  Then both baselines cite that later announcement

Scenario: Scheduled forecasts remain available when fresh computation is unavailable.
  Given the business unit published forecasts for two tracked competitors, their two brands each, two geographies and the 1-, 3-, 6- and 12-month horizons
  And the forecast models are temporarily unavailable after publication
  When the Query user asks about each of those 32 combinations
  Then each answer shows the selected brand's published forecast and confidence
  And its baseline opens to the evidence from that publication

Scenario: A supported live forecast remains reusable during a model outage.
  Given the Query user received a committed nine-month forecast whose published baseline models both declare support for nine months
  And the original publication is still current and the requested target period and basis are unchanged
  And the published data, models, application and applicable settings have stayed the same
  When the forecast models become unavailable and the user repeats the question
  Then the nine-month forecast and its original rationale are still available
  And a first nine-month question for another tracked brand with no stored forecast identifies the model outage as the reason no forecast could be produced

Scenario: Equal and opposite effects remain visible in a published forecast.
  Given a Query user has a published forecast where two eligible signals for the same driver contribute +0.20 and -0.20 per unit after weighting
  When the Query user opens that driver's evidence for the published forecast
  Then its net contribution is zero and both signals, their signed effects and the applied weight are shown
  And retrieving that forecast again identifies the same sources and model versions

Scenario: A scheduled drill-down remains available when live Predict is offline.
  Given the active publication contains a state forecast and a metro forecast with its own evidence
  And live Predict is unavailable
  When a Query user drills from the state to the metro and then asks for the same metro directly
  Then both responses show the same published metro forecast and evidence

Scenario: A request before first publication explains the wait.
  Given the North America Snacks unit has never published forecasts
  When an authorized Query user asks for the six-month Texas price for brand X
  Then the answer explains that the unit awaits its first publication and gives no forecast

Scenario: A known brand can be outside the tracked set.
  Given North America Snacks has published forecasts for brand X but does not track the known brand Y
  When a Query user asks for brand Y's six-month Texas price
  Then the answer identifies Y as untracked and gives no forecast

Scenario: Currency follows the market.
  Given the six-month forecasts for brand X cover Texas in USD and Ontario in CAD
  When a Query user switches from Texas to Ontario
  Then both current and forecast prices change from USD per unit to CAD per unit

Scenario: A measured zero keeps its source.
  Given an eligible spending report records a change of USD 0 per unit and the spending weight is 0.4
  And the report is the only spending input for the Texas forecast
  When a Query user opens its zero spending contribution
  Then the explanation shows the measured zero and the report that supplied it

Scenario: A measured zero and a zero weight both explain the contribution.
  Given the only Texas spending report measures USD 0 per unit and the spending weight is zero
  When a Query user opens the zero spending contribution
  Then the explanation identifies both the measured zero with its report and the zero weight

Scenario: A response model estimates no change.
  Given the only competitor plan is an eligible Texas launch and the response model returns USD 0 per unit
  And the competitor plans weight is 0.5
  When a Query user opens the zero correction
  Then the launch document and the model that estimated zero are both available

Scenario: A zero weight leaves the measured effect visible.
  Given the only qualifying Texas input cost signal is USD 0.20 per unit with a weight of zero
  When a Query user opens the zero input cost correction
  Then the explanation shows the source, the USD 0.20 effect and the zero weight

Scenario: Reopening distinguishes a rounded response from a model estimate of zero.
  Given a product launch is the only competitor plans signal and its driver weight is 1
  And the response model returned USD 0.0000004 per unit for one forecast and exactly zero for another
  And the first effect rounds to zero at six decimal places before the weight is applied
  When a Query user reopens both forecasts
  Then the first shows USD 0.0000004 per unit and explains that it rounded to zero before weighting
  And the second shows the model estimate of zero without attributing it to rounding

Scenario: A small weighted correction can round to zero.
  Given the only Texas spending effect is USD 0.000001 per unit with a weight of 0.1
  And the effect survives six-decimal rounding before weighting but its weighted value of USD 0.0000001 rounds to zero
  When a Query user opens its zero contribution
  Then the explanation shows the effect and weight and identifies rounding after weighting as the cause
```
