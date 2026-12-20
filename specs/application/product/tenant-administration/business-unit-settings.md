---
technical-specs:
  - specs/application/technical/control-plane-service/control-plane.md
  - specs/application/technical/data-model.md
  - specs/application/technical/materialization-service/forecast-materialization.md
  - specs/application/technical/model-registry.md
  - specs/application/technical/predict-computation.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Business Unit Settings

A Control plane admin ([`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles)) sets how their own business unit's answers come out, without Acme AI being paged for it. Each threshold is set within bounds Acme AI provides as defaults.

The stable-price threshold is a share of today's price. Use the movement test for the forecast and for each individual signal's weighted price effect. A driver can combine several signals. Its combined amount does not decide whether an individual signal disagrees.

A Control plane admin sets the unit's materiality thresholds for comparing simulated options. [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Option group membership`](/specs/application/product/answer-engine/position.md#option-group-membership) determines which options appear together. See [`§ Business Unit Settings § Materiality units`](#materiality-units) for the unit of each threshold.

The admin can also rename how the positioning options are labeled for their own analysts, without changing the rule each option stands for ([`specs/application/product/answer-engine/position.md § Position: where Brand A should sit § The Strategies`](/specs/application/product/answer-engine/position.md#the-strategies)).

A Control plane admin can request a new publication for the business unit. A failed refresh leaves the preceding publication in effect. Stored forecasts retain their original stable-price threshold, including when a new answer uses one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Setting changed, Scheduled forecast?

| Setting changed | Scheduled forecast? | First use of the change |
|---|---|---|
| "Materiality thresholds" | - | Next answer |
| "Option labels" | - | Next answer |
| "Stable-price threshold" | false | Next forecast computed on request |
| "Stable-price threshold" | true | Next successful publication computed with the new setting |

Changes to these settings appear in the business unit's own audit record ([`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility)). The forecasting mechanism these settings tune stays with Acme AI, as [`specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management`](/specs/application/product/tenant-administration/reference-data-management.md#reference-data-management) describes. Each business unit's settings are its own, per [`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#deployment-topology).

### Materiality units

Compare the absolute difference between two projected values using the unit for that measure.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Measure \
**Input Values:**
  - Measure: "share", "relative price index", "price gap", "volume", "category growth", "revenue", "margin"

| Measure | Threshold unit |
|---|---|
| "share" | Percentage points |
| "relative price index" | Index points |
| "price gap", "volume", "category growth", "revenue", "margin" | Percentage of the larger absolute value in the pair |

### Stable price or movement

Compare the absolute amount of the change with the configured share of the starting price. A move takes the direction of the change.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Change is zero?, Starting price is positive?, Below threshold?

| Change is zero? | Starting price is positive? | Below threshold? | Result |
|---|---|---|---|
| true | - | - | Stable |
| false | false | - | Move |
| false | true | true | Stable |
| false | true | false | Move, including equality |

### Disagreement with the baseline

Compare each signal that affects a driver within the forecast period with the baseline. Keep the signal in its driver's correction in every case. A flag limits confidence.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Individual weighted effect counts as a move?, Baseline stable?, Signal moves against the baseline?

| Individual weighted effect counts as a move? | Baseline stable? | Signal moves against the baseline? | Disagreement |
|---|---|---|---|
| false | - | - | No flag |
| true | true | - | Flag |
| true | false | true | Flag |
| true | false | false | No flag |

### Test Scenarios

```gherkin
Scenario: A stable-price threshold change waits for a scheduled forecast's next computation.
  Given Competitor Brand's scheduled forecast for Texas in 6 months shows a 0.8% move as an increase
  And a Control plane admin for North America Snacks has since raised the stable-price threshold from 0.5% to 1% of today's price
  When a Query user in North America Snacks asks where Competitor Brand's effective price will be in Texas in 6 months, before that forecast is computed again
  Then the answer still shows the 0.8% move as an increase

Scenario: An unsuccessful refresh keeps the published threshold in effect.
  Given North America Snacks has a six-month Texas forecast for Competitor Brand showing a 0.8% increase at a 0.5% stable-price threshold
  And the unit's Control plane admin raises the threshold to 1%
  When the requested refresh fails and a Query user asks for that forecast
  Then the answer still shows the 0.8% move as an increase

Scenario: Computing scheduled forecasts again applies a stable-price threshold change.
  Given a Control plane admin for North America Snacks has raised the stable-price threshold from 0.5% to 1% of today's price
  And Competitor Brand's scheduled forecast for Texas in 6 months shows a 0.8% move as an increase, with the data behind it unchanged since
  When the admin asks for North America Snacks' scheduled forecasts to be computed again, and that run completes
  Then that forecast shows Competitor Brand's price as stable

Scenario: A forecast built when asked applies a stable-price threshold change at once.
  Given a Control plane admin for North America Snacks has raised the stable-price threshold from 0.5% to 1% of today's price
  And Competitor Brand's forecast for Texas in 9 months, outside the standard horizons, points to a 0.8% move
  When a Query user in North America Snacks asks where Competitor Brand's effective price will be in Texas in 9 months
  Then the answer shows Competitor Brand's price as stable

Scenario: Disagreeing evidence below the stable-price threshold enters the forecast without being flagged.
  Given North America Snacks' stable-price threshold has been 1% of today's price since before Competitor Brand's forecast for Texas in 6 months was last computed
  And Competitor Brand's baseline in Texas for the next 6 months is stable
  And a documented tax increase taking effect within those 6 months contributes a correction of 0.7% of today's price
  When a Query user in North America Snacks asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the tax increase's correction is part of the forecast
  And it is not flagged as a disagreement holding the confidence score down

Scenario: An accepted threshold edit reaches the next answer and can be traced to its author.
  Given North America Snacks uses a simulated-share materiality threshold of 1 point
  And the next question concerns a promotion
  And Close the Gap and Match are adjacent in absolute price-gap order and differ by exactly 2 points of share, with every configured measure available and all other differences within their thresholds
  And Hold differs from both by more than 2 points of share
  When its Control plane admin Dana raises the threshold to 2 points within the permitted bounds at 14:00 UTC
  Then the next answer groups Close the Gap and Match together
  And the unit's audit detail shows Dana changed its simulated-share threshold from 1 point to 2 points at 14:00 UTC

Scenario: The gap limit uses the larger gap and the index limit uses points.
  Given North America Snacks uses a price-gap limit of 1% and a relative price index limit of 1 point
  And a promotion compares Brand A at USD 198 with a competitor moving from USD 99 to USD 100
  And all other simulated measures are available and within their limits
  When a Query user opens the positioning options
  Then Hold stands alone with a USD 98 gap
  And Close the Gap and Match appear together with gaps of USD 99 and USD 100 and indices of 199 and 200

Scenario: A tighter index limit separates the same pair despite an acceptable gap.
  Given North America Snacks uses a price-gap limit of 1% and a relative price index limit of 1 point
  And a promotion compares Brand A at USD 198 with a competitor moving from USD 99 to USD 100
  And all other simulated measures are available and within their limits
  When its Control plane admin reduces the index limit to 0.75 points
  Then the next answer to that question shows Hold, Close the Gap and Match separately
  And the index difference between Close the Gap and Match is 1 point

Scenario: A threshold cannot be set outside the bounds Acme AI provides.
  Given Acme AI's default bounds allow North America Snacks' materiality threshold for simulated share to be no more than 2 points
  When a Control plane admin for North America Snacks tries to set it to 3 points
  Then the change is refused
  And the threshold stays at its previous value

Scenario: Renaming an option's label leaves the rule behind it unchanged.
  Given a Control plane admin for North America Snacks renames the Close the Gap option to "Narrow the Spread" for their own analysts
  When a Query user in North America Snacks asks where Competitor Brand's effective price will be in Texas in 6 months and receives positioning options
  Then the option appears as "Narrow the Spread"
  And its price still splits the difference between Hold and Match, as Close the Gap does

Scenario: Two small signals move the forecast without triggering a conflict.
  Given the threshold is 1% and the baseline move is zero
  And two in-period signals for the same driver each raise the price by 0.7% after weighting
  When a Query user opens the forecast
  Then the driver adds 1.4% of the starting price and neither signal is flagged

Scenario: Only the opposing signal disagrees with a rising baseline.
  Given today's price is USD 20 and the threshold is 1% with a baseline increase of USD 1
  And two in-period signals have weighted effects of plus USD 0.30 and minus USD 0.40
  When a Query user opens the forecast
  Then both effects contribute to the forecast
  And only the USD 0.40 decrease is flagged as a disagreement

Scenario: An unchanged price stays stable even at zero.
  Given the starting price is USD 0 and the forecast change is USD 0
  When a Query user opens the forecast
  Then the price is shown as stable

Scenario: A disagreement at the threshold enters the forecast and limits confidence.
  Given the Texas starting price is USD 20 with a baseline move of USD 0 and a threshold of 1%
  And the only correction is a weighted tax increase of USD 0.20 per unit within the horizon
  And confidence before the conflict ceiling is 0.80 and the ceiling is 0.60
  When a Query user opens the forecast
  Then the forecast increases by USD 0.20 per unit and identifies the tax disagreement
  And the confidence score is 0.60

Scenario: A zero starting price still permits a conflict.
  Given the Texas price starts at USD 0 with a stable baseline
  And a tax filing supplies the only correction of USD 0.20 per unit after weighting within the horizon
  When a Query user opens the forecast
  Then the forecast shows an increase of USD 0.20 per unit
  And the explanation identifies the conflict and the applicable confidence ceiling
```
