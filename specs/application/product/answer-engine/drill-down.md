---
technical-specs:
  - specs/application/technical/architecture.md
  - specs/application/technical/data-model.md
  - specs/application/technical/materialization-service/forecast-materialization.md
  - specs/application/technical/materialization-service/reconciliation.md
  - specs/application/technical/query-service/intent-and-retrieval.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Drill-down: cross-cutting, available at every stage

Drill-down has independent axes. A user can move along either one without leaving the analysis:
- **Granularity.** Country to state or province to major metro. These levels match how the competitor's own pricing data is reported.
- **Metric.** Price is the default lens. A user can pivot the same drill-down to volume, margin, or share without asking the question again.

Throughout every stage ([`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do), [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit), [`specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business`](/specs/application/product/answer-engine/simulate.md#simulate-what-follows-for-the-business)), the narrative layer gives a fluent explanation of numbers that already exist. It does not generate new ones. That distinction keeps the answer defensible in front of a retailer or a CFO.

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) renders this.

### What a granularity drill-down shows

Reported coverage includes the markets that licensed and ingested competitor data both reports and reliably identifies. Finer Brand A data alone cannot extend it. A missing Brand A match leaves competitor coverage intact. A matched Position or Simulate value also requires reliable product and geography alignment at the selected level. When alignment is unresolved, the answer shows the available sourced facts and explains which dependent value is unavailable. Below reported coverage, the parent is the nearest grounded market. The local basis for allocating a quantity is a supported weight for that location. For a rate, the basis is a set of compatible local components. The answer labels a local estimate as an estimate and identifies its basis. It has no separate numeric confidence score or driver decomposition. A parent price forecast can be available while the requested parent measure is missing. The user can still inspect the forecast and its evidence.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within reported coverage?, Attribution computed?, Parent forecast available?, Additive quantity?, Local basis available?, Parent measure available? \
**Why:** The graph explains the selected measure. A computed driver effect of zero is still an attribution. A metric pivot can show a measure without attribution while the original forecast and its explanation remain accessible.

| Within reported coverage? | Attribution computed? | Parent forecast available? | Additive quantity? | Local basis available? | Parent measure available? | Figure shown | Decomposition graph |
|---|---|---|---|---|---|---|---|
| true | true | - | - | - | - | The forecast and evidence for the selected market, as on a direct question | Available |
| true | false | - | - | - | - | The forecast and evidence for the selected market, as on a direct question | Unavailable |
| false | - | false | - | - | - | Local forecast unavailable, with the reason the parent forecast is unavailable | Unavailable |
| false | - | true | true | true | true | Estimated local quantity in its original unit, with the parent observation and dated allocation weight | Unavailable |
| false | - | true | true | false | - | Local quantity unavailable, with the missing allocation basis identified | Unavailable |
| false | - | true | false | true | - | Estimated local rate in its own unit, with the components used to calculate it | Unavailable |
| false | - | true | false | false | true | Local rate unavailable. Identify the missing or incompatible local inputs. Show the parent rate labeled with its market and unit. | Unavailable |
| false | - | true | true | true | false | Local quantity unavailable. Explain why there is no parent quantity to allocate. | Unavailable |
| false | - | true | false | false | false | Explain the missing local inputs and why the parent rate is unavailable. Show no rate reference. | Unavailable |

[`specs/application/product/architecture.md § Diagrams § From Evidence to Answer`](/specs/application/product/architecture.md#from-evidence-to-answer) shows when the user receives a local estimate or a regional reference.

### Test Scenarios

```gherkin
Scenario: Finer Brand A observations cannot establish competitor coverage.
  Given a Query user has county observations for Brand A in Travis County
  And Competitor Brand is reported only for Texas with no compatible local price components
  When the user drills down to Travis County for the competitor price
  Then the county price is unavailable and the Texas price is labeled as a regional reference
  And Brand A’s county observation does not appear as a competitor forecast

Scenario: Drilling down within the licensed range stays consistent and keeps the decomposition graph.
  Given a Query user has an existing Predict answer for Competitor Brand's effective price in Texas in 6 months, at the state or province granularity
  And the published metro price forecast includes computed driver attribution
  When the Query user drills down to major metro, within that same licensed range
  Then the answer uses the published metro forecast and evidence a direct question would retrieve
  And the decomposition graph remains available

Scenario: A metro forecast survives a missing Brand A geography.
  Given the licensed competitor observations reliably identify Austin and a six-month price forecast of USD 10 per unit is eligible for publication there
  And Brand A has a matching product but its geography resolves only to Texas
  When the forecasts are published and a Query user asks for Austin directly and drills down from Texas to Austin
  Then both routes show the same Austin price of USD 10 per unit and its sources
  And the answer explains the missing geography match and withholds the local gap, index and dependent simulations

Scenario: A reported metro measure has no driver attribution.
  Given a Query user has an Austin simulation for June 2027 with a Hold projection of 1,200 units without volume attribution
  And the Austin price graph shows a computed competitor strategy correction of USD 0 per unit
  When the user pivots to volume
  Then Hold shows 1,200 units for Austin in June 2027 without a volume decomposition graph
  And the Austin price graph, including the zero strategy correction and its evidence, remains accessible

Scenario: A Query user compares margin and share without repeating the question.
  Given an Austin simulation for June 2027 projects margin impacts of USD 400 for Hold and USD 300 for Match
  And Brand A's projected category volume shares are 12 percent for Hold and 14 percent for Match
  When a Query user pivots from price to margin
  Then the Austin results for June 2027 show USD 400 for Hold and USD 300 for Match
  When the user pivots to share without re-asking the question
  Then the Austin results for June 2027 show 12 percent for Hold and 14 percent for Match

Scenario: A metro price cannot supply missing volume or share.
  Given Austin is the nearest grounded market for a county below coverage
  And Austin has a competitor price forecast of USD 10 per unit for June 2027
  And a missing Brand A geography match prevents Austin volume and share projections
  And the county has a supported allocation weight of 0.1 but no compatible inputs for share
  When a Query user requests projected county volume
  Then the answer explains why there is no Austin volume to allocate and gives no county volume
  When the user pivots to share
  Then the answer explains the missing local inputs and Austin projection and shows neither county share nor a regional share reference
  And the Austin competitor price of USD 10 per unit and its source remain accessible

Scenario: A supported local allocation opens to its source.
  Given a grounded metro volume of 1,000 units and a supported county retail-footprint weight of 0.1
  When a Query user drills down to the county volume
  Then the estimate is 100 units and opens to the metro observation and the dated weight
  And the estimate label and its evidence explain its basis without a separate county confidence score or driver decomposition

Scenario: A county volume is unavailable without an allocation weight.
  Given a Query user sees a grounded metro volume of 1,000 units and no supported weight for the county
  When the user drills down to the county volume
  Then the county volume is unavailable and the answer identifies the missing county allocation weight

Scenario: A county inherits the reason its parent forecast is unavailable.
  Given a Query user asks for a nine-month forecast for Loving County below reported coverage
  And Texas is its nearest grounded market and cannot supply that forecast because model support for nine months is unknown
  When the user opens the county result
  Then the answer explains that the Texas forecast is unavailable for that reason
  And the county result contains neither a local estimate nor a regional reference

Scenario: Pivoting the metric does not require re-asking the question.
  Given a Query user has an existing Predict answer for Competitor Brand's effective price in Texas in 6 months
  When the Query user pivots the metric from price to volume
  Then the same drill-down is re-projected onto volume without needing to re-ask the question

Scenario: A state price is the nearest available reference.
  Given Texas has a sourced price and no metro or compatible local price inputs cover Loving County
  When the Query user asks for the county price
  Then the answer identifies the price as the Texas reference and marks the county price unavailable

Scenario: A share of regional population cannot establish a county price.
  Given a Query user sees a regional price of USD 10 per unit and the county has 10 percent of the regional population
  When the Query user asks for the county price
  Then the answer labels USD 10 per unit as the regional reference and the county price as unavailable
  When compatible county revenue of USD 240 and volume of 20 units are available for the same window
  Then the county estimate is USD 12 per unit and opens to the two local inputs

Scenario: A local competitor price remains visible while the comparison lacks a reliable match.
  Given a Query user has a sourced metro competitor forecast price of USD 10 per unit and the Brand A product match at that level is unresolved
  When they open the metro drill-down in Predict, Position and Simulate
  Then the local price opens to its source, and any regional reference is labeled with its region
  And the answer explains the missing match and withholds the local gap, index and dependent simulation figures
  And the narrative at each stage uses only numbers already shown for that stage and scope
  When the metro match is resolved, the aligned Brand A Hold price is USD 8 per unit and the required simulation inputs are available
  Then Hold shows a gap of USD 2 per unit and an index of 80, and the simulation narrative uses the resulting local candidate figures
```
