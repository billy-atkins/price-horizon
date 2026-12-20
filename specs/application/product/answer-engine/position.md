---
technical-specs:
  - specs/application/technical/architecture.md
  - specs/application/technical/data-model.md
  - specs/application/technical/materialization-service/reconciliation.md
  - specs/application/technical/model-registry.md
  - specs/application/technical/predict-computation.md
  - specs/application/technical/query-service/intent-and-retrieval.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Position: where Brand A should sit

Position gives the Query user named options at the requested level of detail. Each explains the trade-off and leaves the choice to the user. Each carries the forecast's confidence and rationale unchanged. Opening the score shows the forecast's reasons under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes).

Compare each candidate's effective price with the forecast effective price for the same market and period under [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do). The gap is the absolute difference in that market's currency. Keep each country's gap in its own currency. The unitless index is the candidate price divided by the competitor forecast, times 100. Above 100 indicates a premium. Below 100 indicates a discount. A price of 9 against 10 gives a gap of 1 and an index of 90. A price of 11 gives the same gap and an index of 110.

A price is usable when present and nonnegative. Keep a supported Hold price even when a percentage move cannot be calculated. Each unavailable figure shows the reason, including a product or geographic match still under review.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Match resolved?, Candidate usable?, Forecast usable?, Forecast zero?

| Match resolved? | Candidate usable? | Forecast usable? | Forecast zero? | Available comparison |
|---|---|---|---|---|
| false | - | - | - | Neither figure |
| true | false | - | - | Neither figure |
| true | true | false | - | Neither figure |
| true | true | true | true | Gap only |
| true | true | true | false | Gap and index |

See [`§ Position: where Brand A should sit § Option group membership`](#option-group-membership) for the choices shown after simulation.

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer), [`specs/application/product/architecture.md § Diagrams § From Evidence to Answer`](/specs/application/product/architecture.md#from-evidence-to-answer) and [`specs/application/product/architecture.md § Diagrams § When an Answer Falls Short`](/specs/application/product/architecture.md#when-an-answer-falls-short) render this.

### Option group membership

After simulation, consider options in ascending absolute gap order, placing unavailable gaps last. Break ties in the order of [`§ Position: where Brand A should sit § Options by Kind of Decision`](#options-by-kind-of-decision). The first option starts a group. Each subsequent option can join only the last group formed. An earlier pairing stands even if a later neighbor could also have qualified.

Compare the new option with every member of that group using the measures set under [`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings). A complete comparison has both values for every configured measure in every pair. The limit includes equality. A merge leaves a choice when at least two groups would remain counting each unprocessed option separately.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Comparisons complete?, All differences within limits?, Merge leaves a choice?

| Comparisons complete? | All differences within limits? | Merge leaves a choice? | Placement |
|---|---|---|---|
| false | - | - | Start a new group |
| true | false | - | Start a new group |
| true | true | false | Start a new group |
| true | true | true | Join the last group |

Open a group to see its members and their prices and outcomes. Reopening a delivered answer preserves membership, order, labels and figures even after the unit changes thresholds or renames a strategy. If grouping fails, [`specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior`](/specs/application/product/trust-and-explainability/degraded-answer-behavior.md#degraded-answer-behavior) preserves the completed results.

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) shows the minimum choice count and access to member figures.

### Test Scenarios

```gherkin
Scenario: A price gap and relative price index compare net price, not sticker price.
  Given a Query user has a Predict forecast for Competitor Brand's effective price in Texas in 6 months
  And a promotion is currently running on Brand A's price
  When the positioning options are generated
  Then each option's price gap and relative price index are computed against actual net price paid, not sticker price

Scenario: Position inherits Predict's confidence rather than computing its own.
  Given a Query user has a Predict forecast for Competitor Brand's effective price in Texas in 6 months, flagged as low-confidence
  When the positioning options are generated
  Then every option carries that same low-confidence flag and the identical rationale, not a freshly computed score of its own
  And opening an option's confidence shows the same reasons the forecast's does

Scenario: Each option carries its own trade-off explanation.
  Given a Query user has generated positioning options for Competitor Brand's effective price in Texas in 6 months
  When the options are shown
  Then each option includes its own brief explanation of the trade-off it represents, not just its price gap and relative price index

Scenario: Options with the same outcome are consolidated, but never down to one.
  Given a Query user has a brand pricing decision where the competitor price stays unchanged and all four candidates have identical prices and complete, identical projected outcomes
  When the Query user opens the positioning choices
  Then Hold, Match and Close the Gap appear as members of the first option in that order
  And Diverge appears separately with its equal figures as the second option

Scenario: Two matching neighbors cannot pull a nonmatching pair into one group.
  Given a Query user has four eligible candidates A, B, C and D in increasing absolute price-gap order
  And their projected shares are 18%, 19%, 20% and 23% with a one-point threshold
  And every other required measure is available and within its threshold
  When the Query user opens the positioning choices
  Then A and B appear together, C appears separately, and D appears separately
  And opening the first group identifies A and B and their individual delivered figures

Scenario: Choices kept at the floor can have equal outcomes.
  Given a Query user has four eligible strategies with the same price and identical simulated figures
  When the Query user inspects the two displayed choices
  Then the figures are equal and all four original strategy labels and their member prices are accessible

Scenario: Missing growth alone prevents a merge.
  Given a retailer or promotional answer with both brands staying at USD 10 and all three strategy prices at USD 10
  And the unit compares category growth but the prior-year category volume is unavailable
  And all other configured measures are present and identical across the three options
  When the Query user opens the options
  Then Hold, Match and Close the Gap appear separately in that order with their available figures
  And each shows why category growth is unavailable

Scenario: The system frames the choice without making it.
  Given a Query user has generated positioning options for Competitor Brand's effective price in Texas in 6 months
  When the options are shown
  Then no option is marked as the system's own recommendation
  And the choice among the options is left to the Query user

Scenario: Only the price gap carries the geography's local currency when compared with the relative price index.
  Given a Query user has Predict forecasts for Competitor Brand's effective price in both Texas, in US dollars, and Ontario, in Canadian dollars, within the same business unit
  When the Query user generates positioning options for the Ontario forecast
  Then each option's price gap is expressed in Canadian dollars
  And no figure from the Texas forecast, in US dollars, is blended into it
  And each option's relative price index is a plain ratio, with no currency attached at all

Scenario: A discount and an equal premium have different indices.
  Given two candidate prices of 9 and 11 in local currency against the same competitor forecast of 10
  When the Query user opens the positioned prices
  Then both gaps are 1 and the indices are 90 and 110 respectively

Scenario: A reused competitor forecast keeps today's Hold price.
  Given an earlier delivery showed Hold at USD 9 against a competitor forecast of USD 10
  And Brand A's current effective price is now USD 10
  When a Query user asks a new question using that same competitor forecast
  Then Hold shows USD 10 with a gap of zero and an index of 100
  And reopening the earlier delivery still shows USD 9 with a gap of USD 1 and an index of 90

Scenario: A flagged comparison remains unavailable.
  Given the product match for a proposed price comparison awaits review
  And Brand A’s independently sourced current price is USD 9 per unit
  And the competitor price moves from USD 10 to USD 11 in the forecast
  When a Query user opens Position for a brand pricing decision
  Then the price gap and relative price index show that the match awaits review
  And Hold shows USD 9 per unit
  And Match, Close the Gap and Diverge each withhold the strategy price because the match awaits review

Scenario: A negative current price cannot support a candidate.
  Given Brand A’s current effective price is reported as USD -1 per unit
  And the matched competitor starts at USD 10 per unit with a forecast of USD 11 per unit
  When a Query user opens Position for a brand pricing decision
  Then each strategy shows its price as unavailable because Brand A’s current price is negative
  And no option shows a gap or relative price index

Scenario: The original grouping survives a settings change.
  Given a delivered retailer or promotional answer grouped Hold and Match at USD 10.00 each ahead of Close the Gap at USD 10.00
  And a Control plane admin later renamed Hold and tightened the thresholds
  When an authorized reader reopens the original answer
  Then the first group still lists Hold at USD 10.00 followed by Match at USD 10.00
  And Close the Gap remains the second choice

Scenario: A unit label identifies the original strategy.
  Given a Control plane admin has named Close the Gap "Narrow the Spread" for North America Snacks
  When a Query user opens the members of a group containing Close the Gap in a new answer for that unit
  Then the member appears as "Narrow the Spread" with the price and trade-off for Close the Gap

Scenario: The requested geography supplies the positioned comparison.
  Given a resolved state comparison with a candidate price of 12 against 10
  And the same candidate at a grounded metro has a price of 12 against 11
  When a Query user drills down to that metro
  Then the option shows the metro gap of 1 in its local currency and identifies its metro forecast

Scenario: Failure to group completed outcomes preserves each result.
  Given a Query user's simulation completed for all three retailer or promotional options and grouping retries were exhausted
  When the Query user opens the delivered answer
  Then it shows Hold, Match and Close the Gap separately in that order with their completed projections
  And it identifies grouping as unavailable

Scenario: A zero target preserves the gap and withholds the index.
  Given a Query user has a forecast where Brand A starts at 9 and a resolved competitor starts at 10 and is forecast to reach zero
  When the Query user opens Hold
  Then its price is 9 and its currency gap is 9
  And the index is unavailable because the target denominator is zero

Scenario: Unavailable comparisons follow the priced option.
  Given a retailer or promotional question with Brand A at USD 9 and a matched competitor starting at zero with a forecast of USD 10
  When the Query user opens the options after simulation
  Then Hold comes first with a gap of USD 1 and an index of 90
  And Match followed by Close the Gap shows neither a gap nor an index because neither strategy has a price

Scenario: A missing local forecast withholds both comparisons.
  Given a Query user opens a local market with a known Hold price of USD 9 and a resolved match
  And the local competitor price starts at USD 10
  And only the parent market has a competitor price forecast and no supported local estimate exists
  When the user opens Position for a local brand pricing decision
  Then the user sees USD 9 and the parent reference identified separately
  And both the local gap and index are unavailable because the local competitor forecast is missing
  And Match, Close the Gap and Diverge each withhold the strategy price because the local competitor forecast is missing

Scenario: A missing Brand A price leaves even Hold unpriced.
  Given Brand A has no current effective price in Texas
  And the matched competitor's effective price in Texas is forecast to move from USD 10 to USD 11
  When a Query user asks for brand pricing positioning in Texas
  Then Hold, Match, Close the Gap and Diverge each identify the missing Brand A price
  And none shows a strategy price, gap or index

Scenario: A zero starting competitor price leaves the independent Hold price visible.
  Given a Query user has a forecast where Brand A starts at 9 and the matched competitor starts at zero and is forecast to reach 10
  When the Query user opens a brand pricing positioning answer
  Then Hold shows 9 with a gap of 1 and an index of 90
  And Match, Close the Gap and Diverge each withhold the strategy price and explain that the starting competitor price cannot support a percentage move
```

### Options by Kind of Decision

Use the decision resolved under [`specs/application/product/answer-engine/decision-context.md § Decision Context`](/specs/application/product/answer-engine/decision-context.md#decision-context), including any clarification for this question. The horizon can change the projected outcomes and their grouping. It leaves the eligible strategies unchanged. The listed order is the seed order for each decision.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kind of decision \
**Annotations:** Why \
**Input Values:**
  - Kind of decision: "A brand pricing decision, on list price or price position", "A retailer or promotional decision"

| Kind of decision | Eligible options | Why |
|---|---|---|
| A brand pricing decision, on list price or price position | Hold, Match, Close the Gap, and Diverge | |
| A retailer or promotional decision | Hold, Match, and Close the Gap | Diverge moves the brand's price position, which a retailer or promotional decision does not own. |

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) renders this.

#### Test Scenarios

```gherkin
Scenario: A brand pricing decision shows the full set of positioning options.
  Given a Query user has a Predict forecast for Competitor Brand's effective price in Texas in 6 months
  And the decision is a brand pricing decision for Brand A
  And the eligible options have materially different outcomes
  When the positioning options are generated
  Then the answer shows the full set: Hold, Match, Close the Gap, and Diverge

Scenario: A retailer or promotional decision excludes Diverge.
  Given a Query user has a Predict forecast for Competitor Brand's effective price in Texas in 6 months
  And the decision is a retailer or promotional decision for Brand A
  And the eligible options have materially different outcomes
  When the positioning options are generated
  Then the answer shows three options: Hold, Match, and Close the Gap
  And Diverge is not offered

Scenario: A short horizon keeps every eligible brand pricing option.
  Given a Query user has a Predict forecast for Competitor Brand's effective price in Texas in 1 month
  And the decision is a brand pricing decision for Brand A
  And the eligible options have materially different outcomes
  When the positioning options are generated
  Then the answer shows the full set: Hold, Match, Close the Gap, and Diverge
```

### Strategy price availability

On a new question, Brand A starts at today's effective price even when the competitor forecast was computed earlier. The competitor starts at the effective price recorded at the selected forecast's origin. A percentage move requires a positive starting price for the competitor. A price unavailable under these rules leaves the strategy visible with its reason.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Own price usable?, Hold?, Match resolved?, Competitor start positive?, Forecast target usable?

| Own price usable? | Hold? | Match resolved? | Competitor start positive? | Forecast target usable? | Strategy price |
|---|---|---|---|---|---|
| false | - | - | - | - | Unavailable |
| true | true | - | - | - | Available |
| true | false | false | - | - | Unavailable |
| true | false | true | false | - | Unavailable |
| true | false | true | true | false | Unavailable |
| true | false | true | true | true | Available |

### The Strategies

For each option with a price under [`§ Position: where Brand A should sit § Strategy price availability`](#strategy-price-availability), apply the strategy to Brand A's starting price.

**Reference Key:** Option \
**Required:** Brand A Price Move

| Option | Brand A Price Move |
|---|---|
| Hold | Stay at today's price, regardless of what the competitor does |
| Match | Move by the same percentage the competitor is expected to move, preserving the starting index when the competitor target is positive |
| Close the Gap | Split the difference: half the percentage change between Hold and Match |
| Diverge | Move from Match by the magnitude of the competitor's percentage change applied to Brand A's starting price, in the direction determined by the starting prices |

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Starting position, Move exceeds Match price?

| Starting position | Move exceeds Match price? | Diverge price |
|---|---|---|
| Discount | true | Zero |
| Discount | false | Match less the move |
| Parity | - | Match |
| Premium | - | Match plus the move |

A business unit may show its own labels for these options, each still standing for the same strategy ([`specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings`](/specs/application/product/tenant-administration/business-unit-settings.md#business-unit-settings)).

[`specs/application/product/architecture.md § Diagrams § The Answer`](/specs/application/product/architecture.md#the-answer) renders this.

#### Test Scenarios

```gherkin
Scenario: Hold keeps Brand A at today's price.
  Given a Query user has a brand pricing decision for Brand A, whose effective price in Texas is $4.00, and a Predict forecast that Competitor Brand's effective price in Texas rises 2% in 6 months
  And no two of the positioning options would produce essentially the same outcome
  When the positioning options are generated
  Then the Hold option prices Brand A at $4.00

Scenario: Match follows the move on the selected forecast.
  Given Brand A's current Texas price is USD 4.00
  And the selected six-month forecast moves the competitor from USD 5.00 to USD 5.10
  When the Query user inspects Match
  Then the candidate price is USD 4.08
  And the index remains 80 against the forecast target

Scenario: Close the Gap splits the difference between Hold and Match.
  Given a Query user has a brand pricing decision for Brand A, whose effective price in Texas is $4.00, and a Predict forecast that Competitor Brand's effective price in Texas rises 2% in 6 months
  And no two of the positioning options would produce essentially the same outcome
  When the positioning options are generated
  Then the Close the Gap option prices Brand A at $4.04

Scenario: At parity Diverge has the same price as Match.
  Given both brands start at 10 and the competitor is forecast to reach 11
  When a Query user asks a brand pricing question
  Then Match and Diverge each have a candidate price of 11 before grouping

Scenario: Diverge increases a starting premium.
  Given Brand A's current Texas price is USD 6.00
  And the selected six-month forecast moves the competitor from USD 5.00 to USD 5.10
  When the Query user inspects the brand pricing choices
  Then Diverge shows USD 6.24 compared with USD 6.12 for Match
  And its index exceeds the starting index of 120

Scenario: Diverge deepens a discount above the floor.
  Given Brand A starts at USD 8 and the competitor moves from USD 10 to USD 11
  When a Query user opens the strategic options
  Then Match shows USD 8.80 and Diverge shows USD 8.00 after subtracting USD 0.80

Scenario: Deepening a strategic discount reaches the zero price floor.
  Given a Query user is evaluating a strategic discount, Brand A starts at 8 and its competitor at 10, and the competitor's forecast price is 2 in the same local currency per unit
  When they open Diverge, whose uncapped price is −4.80 against a Match price of 1.60
  Then Diverge shows a price of 0, an absolute gap of 2 and a relative price index of 0
```
