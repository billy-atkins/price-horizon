---
technical-specs:
  - specs/application/technical/architecture.md
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Simulate: what follows for the business

Each eligible Position option ([`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit)) shows the projections its inputs support for share, volume, category growth, revenue and margin. A missing input leaves the dependent figure unavailable with its reason. A measured zero remains visible. The outcomes are shown side by side. The trade-off between options is then visible before a decision is made.

A supported price includes zero. A resolved match requires reliable product and geography matches for the selected market. A missing match leaves a sourced Hold price visible. The competitor forecast price must apply to the selected market. A supported local estimate qualifies under [`specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows`](/specs/application/product/answer-engine/drill-down.md#what-a-granularity-drill-down-shows). A parent reference alone cannot supply the local price.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Candidate price supported?, Match resolved?, Market forecast price available?

| Candidate price supported? | Match resolved? | Market forecast price available? | Simulation eligibility |
|---|---|---|---|
| false | - | - | Keep the option without projections and explain the unavailable price |
| true | false | - | Show the price without projections and explain the unresolved match |
| true | true | false | Show the price without projections and explain the missing competitor forecast for the selected market |
| true | true | true | Simulate the candidate with its supported inputs |

A simulated outcome shows how much confidence the models that produced it support. The assessment uses the UTC date of the forecast's data snapshot. [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes) limits the score to the forecast's confidence.

The confidence figure opens the same way a forecast's confidence does, as [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes) requires. Opened, it shows how confident and how recently validated the models behind the outcome are, naming whichever model set each. It also shows whether the figure was held down to the forecast's own confidence. Changing the display from units to thousands leaves the confidence score and the models identified in its explanation unchanged when the interval and its calibration are expressed in the same new unit.

A margin-protecting option and a share-protecting option should look visibly different here. That difference is the point of this stage. Each outcome carries its own brief explanation of what is driving it.

Share is Brand A's share of category volume in the market and period asked about. Revenue is the candidate price times projected units. Zero units give zero revenue at a known price. Prices, projected results and the inputs explaining each candidate stay distinct.

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) and [`specs/application/product/architecture.md § Diagrams § From Evidence to Answer`](/specs/application/product/architecture.md#from-evidence-to-answer) render this.

### Confidence availability

All completed outcomes share one assessment. If any check fails, keep the projections visible and show every applicable reason in place of the score. Identify each affected model and version. A validation on the snapshot date qualifies. A later date fails only when the snapshot date is known and the comparison can be made.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** Snapshot date missing?, Forecast confidence missing?, No invoked versions?, Invalid interval?, Calibration unusable?, Validation date missing?, Validation after snapshot? \
**Why:** Several inputs can fail together, including different checks on one model version.

| Snapshot date missing? | Forecast confidence missing? | No invoked versions? | Invalid interval? | Calibration unusable? | Validation date missing? | Validation after snapshot? | Assessment or reason |
|---|---|---|---|---|---|---|---|
| true | - | - | - | - | - | - | Missing snapshot date |
| - | true | - | - | - | - | - | Missing forecast confidence |
| - | - | true | - | - | - | - | No model versions to assess |
| - | - | - | true | - | - | - | Missing or inverted uncertainty interval |
| - | - | - | - | true | - | - | Identify each missing or invalid calibration input and each coverage, unit or period mismatch |
| - | - | - | - | - | true | - | Missing validation date |
| - | - | - | - | - | - | true | Validation after the forecast snapshot |
| false | false | false | false | false | false | false | Show the shared score subject to the forecast ceiling |

### Category growth

Compare projected category units with observed category units for the comparable prior-year period in the same market. A usable share is positive and at most 100%. The reference must cover the same category and duration in comparable units.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Positive projected brand volume?, Usable volume share?, Positive comparable reference?

| Positive projected brand volume? | Usable volume share? | Positive comparable reference? | Category growth |
|---|---|---|---|
| false | - | - | Unavailable. Identify the missing or nonpositive volume |
| true | false | - | Unavailable. Identify the missing or unusable share |
| true | true | false | Unavailable. Identify the missing or unusable comparison period or volume |
| true | true | true | Show the percentage change and the units behind it |

### Test Scenarios

```gherkin
Scenario: Fully supported outcomes appear side by side.
  Given a Query user has generated positioning options for Competitor Brand's effective price in Texas in 6 months
  And all options have supported prices and complete model inputs
  And each has positive projected volume and a valid positive volume share with a positive comparable prior-year category volume
  When the options are simulated
  Then each option shows its own projected share, volume, category growth, revenue, and margin implications
  And all options' outcomes are shown side by side

Scenario: Different strategies produce visibly different outcomes.
  Given a Query user has generated Hold and Diverge as two of the positioning options for Competitor Brand's effective price in Texas in 6 months, for a brand pricing decision
  And their prices differ and the pinned share, volume and margin models project materially different values for the two prices
  When the options are simulated
  Then Hold's and Diverge's projected share, volume, and margin outcomes are visibly different from each other

Scenario: Simulated outcomes with valid calibration carry a confidence figure.
  Given a Query user has simulated outcomes for Competitor Brand's effective price in Texas in 6 months, for a brand pricing decision, across the Hold, Match, Close the Gap, and Diverge options
  And every invoked version has a usable interval and matching calibration and the parent forecast has a score
  And the snapshot date and every validation date are November 1 UTC
  When the outcomes are shown
  Then every outcome shows a confidence figure alongside its projected share, volume, category growth, revenue, and margin
  And that figure is the same for every option in this answer, since the same models produced all of them

Scenario: Each outcome carries its own driver explanation.
  Given a Query user has simulated outcomes for Competitor Brand's effective price in Texas in 6 months
  When the outcomes are shown
  Then each outcome includes its own brief explanation of what is driving it, not just its figures

Scenario: A simulated outcome's confidence opens to the reasons behind it.
  Given a Query user has simulated outcomes for positioning options against Competitor Brand's effective price in Texas in 6 months
  When the Query user opens one outcome's confidence figure
  Then the answer shows how confident, and how recently validated, the models behind that outcome are, naming whichever model set each
  And it shows whether the figure was held down to the forecast's own confidence
  And the Query user has not left the analysis to see it

Scenario: A user can trace category growth to comparable units.
  Given a candidate projects 120 brand units and a 20 percent volume share
  And the comparable prior-year category volume is 500 units
  When the Query user opens category growth
  Then the projection shows 600 category units and 20 percent growth
  And the explanation identifies the reference period and the candidate inputs

Scenario Outline: A historical volume must be positive and comparable.
  Given a Query user has a matched option priced at USD 9 per unit with 120 projected units and 20% volume share for June in Texas
  And the only historical reference for the same category in Texas is <reference>
  When the user opens the option’s projections
  Then category growth is unavailable because <reason>
  And the option still shows 120 units, 20% share and USD 1,080 in revenue

  Examples:
    | reference | reason |
    | zero units for June of the prior year | the historical volume is zero |
    | 500 units for the prior year's second quarter | the comparison period has a different duration |

Scenario: Missing historical category volume leaves other projections visible.
  Given a Query user has a candidate priced at 9 that projects 120 brand units and a 20 percent volume share
  And the selected geography has no comparable prior-year category volume in the pinned snapshot
  When the Query user opens category growth
  Then the answer identifies the missing historical reference and shows category growth as unavailable
  And it still shows 120 units and revenue of 1,080 in local currency

Scenario: Full market share supports growth but a share above 100% does not.
  Given two matched, priced options each project 120 brand units against 100 comparable prior-year category units
  And their projected volume shares are 100% and 101% respectively
  When a Query user compares category growth
  Then the first option shows 120 category units and 20% growth
  And the second shows 120 brand units but explains that its unusable share prevents a category growth figure

Scenario: Zero volume share cannot support an implied category total.
  Given a Query user has a simulation where the share model projects zero share and the volume model projects 120 brand units at a candidate price of 9
  When the Query user opens the simulation
  Then category growth is unavailable with the unusable share identified
  And the answer shows 120 projected units and revenue of 1,080 in local currency

Scenario: Changing the volume display unit preserves confidence.
  Given a Query user has two simulations that express the same volume interval and its calibration width in units and in thousands
  And the same model versions, rubric and parent forecast are used
  When the Query user compares the confidence explanations
  Then both show the same limiting models, component scores and final confidence

Scenario: A downstream score is capped by the forecast.
  Given an uncapped simulation score of 0.8 and a parent forecast score of 0.6
  When the Query user opens either candidate's confidence
  Then the displayed score is 0.6 and the explanation names the forecast ceiling

Scenario: Missing calibration leaves the projections visible.
  Given a Query user has a candidate with simulated volume of 120 units and the volume model has no registered calibration for its interval
  When the Query user opens the outcome
  Then the answer shows 120 units and identifies the volume model and missing calibration in place of a confidence figure

Scenario: A missing calibration version and a nonpositive width remain separate reasons.
  Given the volume model V2 projects 120 units with no calibration version and a reference width of zero
  When a Query user reopens the outcome
  Then the projection shows 120 units without a confidence score
  And the explanation names V2 and identifies both the missing calibration version and the nonpositive reference width

Scenario: A calibration reference differs from the model interval in several ways.
  Given the volume model V3 projects 120 units with a monthly interval in units at 90% coverage
  And its calibration reference is quarterly in cases at 95% coverage
  When a Query user opens the outcome
  Then the projection still shows 120 units without a confidence score
  And the explanation identifies the coverage, unit and period mismatches for V3

Scenario: Two failures in one model remain visible together.
  Given the volume model version V2 projects 120 units but its confidence interval is inverted and its validation date is missing
  When a Query user opens the outcome
  Then the 120 units remain visible without a confidence score
  And the explanation names V2 and both the invalid interval and missing validation date

Scenario: A later validation cannot support an earlier snapshot.
  Given the forecast snapshot is dated November 1 UTC and a model used for the outcome was validated on November 2 UTC
  When a Query user reopens the simulation on November 3
  Then the completed projections remain visible without a score
  And the explanation identifies the model and the validation after the snapshot

Scenario: No invoked model versions are available to assess.
  Given a retained simulation shows 120 units but its evidence identifies no invoked model versions
  And the forecast score and snapshot date are available
  When a Query user opens the outcome
  Then the 120 units remain visible without a simulation confidence score
  And the explanation says there are no model versions to assess

Scenario: A missing scoring date and a missing forecast score remain distinguishable.
  Given a retained simulation has neither the original snapshot date nor the parent forecast score
  When a Query user opens the outcome
  Then the explanation names both missing inputs and shows no simulation score

Scenario: A supported county estimate enables local projections.
  Given a Query user has a county Hold price of USD 9 per unit and resolved product and geography matches
  And the regional competitor forecast is USD 10 per unit
  And compatible county competitor revenue of USD 240 and volume of 20 units support a county estimate for the same window
  And all other inputs are available and Hold projects 100 units at a competitor price of USD 12 per unit
  When the user opens the county Hold option
  Then the explanation identifies the USD 12 per unit county estimate as the competitor input and shows its revenue and volume basis
  And Hold shows 100 projected units and USD 900 in projected revenue

Scenario: A regional reference alone cannot support local projections.
  Given a Query user has a local Hold price of USD 9 per unit and resolved product and geography matches
  And only the parent market has a competitor forecast and no supported local estimate exists
  When the user opens the local Hold option
  Then Hold shows USD 9 per unit without projections
  And the explanation identifies the missing local competitor forecast and labels the regional price as a parent reference

Scenario: A pending match blocks projections even when Hold has a price.
  Given Brand A has a sourced Hold price of USD 9 per unit and the competitor product match awaits review
  When a Query user compares the options
  Then Hold shows USD 9 per unit without projections and identifies the pending match

Scenario: An unavailable Match price leaves Hold available.
  Given Brand A starts at USD 9 per unit and the matched competitor starts at zero
  And all inputs for simulating Hold are available
  When a Query user compares Hold with Match
  Then Hold shows its projections at USD 9 per unit
  And Match shows no projections and explains that the competitor's starting price cannot support a percentage change

Scenario: A resolved zero-priced option still supports projections.
  Given a Query user has a matched Hold option priced at USD 0 per unit
  And the volume model projects 120 units for that option
  When the user opens the simulated outcomes
  Then Hold shows 120 projected units and USD 0 in revenue

Scenario: Zero volume leaves revenue known.
  Given the candidate price is USD 9 per unit and projected volume is zero units with a share of 0.2
  When a Query user compares outcomes
  Then projected revenue is USD 0
  And category growth is unavailable because zero units cannot establish the category total
```
