---
technical-specs:
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/materialization-service/forecast-materialization.md
  - specs/application/technical/model-registry.md
  - specs/application/technical/predict-computation.md
  - specs/application/technical/query-service/evidence-and-accuracy-reporting.md
  - specs/application/technical/rest-api-style-guide.md
---

## Tracking Forecast Accuracy

An administrator reading a report over several pages sees the forecasts in the order and state they had when the report opened. New forecasts and later changes to existing forecasts appear on a fresh report. Reopening the report uses current access and retained records.

Each forecast shows its original dates and evidence. A scored forecast contributes once to model accuracy even if no one requested it or several answers reused it. Pending and unevaluable forecasts remain visible with their reasons. A known signed error alone does not count as a verdict. The comparison informs model tuning and never grades or flags the answer a user acted on.

A Platform admin sees the forecasts across the installation, the driver signals each used, and any recorded verdict and signed error. A Control plane admin reviews a selected unit for which they have access. A Control plane admin with multiple grants reviews each unit separately. For a discussion with the asker, access to the retained question, committed forecast and receipt status follows [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility).

For both roles, a commitment establishes that PriceHorizon prepared a response. Only a matching client acknowledgement establishes use under [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification). For the same set of questions count each committed delivery once and each confirmed delivery once, even after repeated acknowledgements. Attribute both to the original question date. A later acknowledgement can update that date’s totals on a fresh report. A scheduled forecast can have no deliveries.

For the requested question dates, split each retained total between the certified period and earlier retained activity. Limit each period to those dates. A history is complete when it covers the entire request without a gap. Apply the incomplete count label and limits on interpreting a zero from [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification). Extending retention cannot restore removed evidence.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Question history complete?, Receipt history complete?

| Question history complete? | Receipt history complete? | Certified commitment period | Certified confirmation period |
|---|---|---|---|
| true | true | Requested dates | Requested dates |
| true | false | Requested dates | Dates with continuous receipt history |
| false | true | Dates with continuous question history | Dates with continuous question history |
| false | false | Dates with continuous question history | Intersection of both continuous histories within the request |

The pattern across all business units is the feedback Acme AI tunes the platform's archetype rules, model versions, and weighting rubrics against. Acme AI delivers that tuning through the next application or model release. The pattern is diagnostic input to that engineering work. It is not a conversation with any Query user. [`specs/application/product/identity-and-access/using-and-administering-kept-apart.md § Using and Administering Kept Apart`](/specs/application/product/identity-and-access/using-and-administering-kept-apart.md#using-and-administering-kept-apart) keeps the same separation between using the product and administering it.

A Control plane admin who suspects a problem with PriceHorizon can escalate the pattern to a Platform admin. The Platform admin inspects the same records for that unit in the installation’s accuracy view.

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) renders this.

### Continuing a report

When an administrator requests the next page, PriceHorizon checks whether the original report can continue.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Current permission?, Valid next-page link?, Same effective scope?, Original report still available?

| Current permission? | Valid next-page link? | Same effective scope? | Original report still available? | Result for the reviewer |
|---|---|---|---|---|
| false | - | - | - | Access is denied. No report rows appear. |
| true | false | - | - | The link is invalid. No report rows appear. |
| true | true | false | - | The report stops because access changed. Start again with the current scope. |
| true | true | true | false | The report stops because the original records can no longer be retained. Start again with retained records. |
| true | true | true | true | The next page preserves the original order and state. |

### When a comparison is possible

Use the original terms and target period before interpreting a move. Preserve the reason when there is no verdict.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Original terms recoverable?, Target interval resolved?, Period ended?, Comparable actuals complete?

| Original terms recoverable? | Target interval resolved? | Period ended? | Comparable actuals complete? | Result |
|---|---|---|---|---|
| false | - | - | - | Unevaluable because the original terms are unavailable |
| true | false | - | - | Unevaluable because the target interval is ambiguous |
| true | true | false | - | Pending the end of the period |
| true | true | true | false | Pending comparable observations |
| true | true | true | true | Compare the observed move with the original forecast |

### Reading the verdict

The signed error is the predicted move minus the observed move in the same units. With comparable actuals, the report judges the observed move against the forecast's original band, direction and stable-price threshold. Both ends of the band count as inside. Outside the band, an unchanged price is stable. A nonzero move from a zero starting price has no percentage direction. For a defined direction, classify the observed move from the forecast’s starting price using its original stable-price threshold. Compare that direction with the one stored for the forecast. Later settings changes leave the original judgment intact.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Observed move inside original band?, Observed direction defined?, Direction matches forecast?

| Observed move inside original band? | Observed direction defined? | Direction matches forecast? | What the report shows |
|---|---|---|---|
| true | - | - | Right |
| false | false | - | No verdict. The report explains that the zero starting price prevents a direction comparison. |
| false | true | true | Right direction |
| false | true | false | Wrong |

### Test Scenarios

```gherkin

Scenario: A Control plane admin distinguishes missing prices from an ambiguous forecast period.
  Given one forecast for the unit covers September and its price observations stop on September 29
  And an older forecast has its original comparison terms but no evidence identifying a single target interval
  When the Control plane admin opens the report after September ends
  Then the September forecast is pending because comparable observations are incomplete
  And the older forecast is unevaluable because its original target window cannot be resolved
  And neither forecast has a verdict

Scenario: A forecast is checked against what actually happened once its horizon passes.
  Given a forecast for Competitor Brand's effective price in Texas at a 6-month horizon
  When that 6-month horizon passes and Competitor Brand's actual effective price in Texas is observed
  Then the forecast is checked against that actual price

Scenario: A forecast whose actual price lands inside its confidence band is Right.
  Given a forecast that Competitor Brand's effective price in Texas will rise 3% in 6 months, with a confidence band of a 2% to 4% rise
  When the horizon passes and Competitor Brand's actual effective price in Texas has risen 2.5%
  Then the forecast's verdict is Right
  And how far off it was is shown alongside

Scenario: A forecast that missed its band but called the direction is Right direction.
  Given a forecast that Competitor Brand's effective price in Texas will rise 3% in 6 months, with a confidence band of a 2% to 4% rise
  When the horizon passes and the actual price has risen 6%
  Then the forecast's verdict is Right direction

Scenario: A forecast that missed its band and the direction is Wrong.
  Given a forecast that Competitor Brand's effective price in Texas will rise 3% in 6 months, with a confidence band of a 2% to 4% rise
  When the horizon passes and the actual price has fallen 1%
  Then the forecast's verdict is Wrong

Scenario: A forecast of a stable price is Right direction when the price leaves its band but stays within the stable-price threshold.
  Given North America Snacks' stable-price threshold is 0.5% of today's price, and a forecast that Competitor Brand's effective price in Texas will stay stable over 6 months, with a confidence band of a 0.2% fall to a 0.2% rise
  When the horizon passes and the actual price has risen 0.4%
  Then the forecast's verdict is Right direction

Scenario: A forecast is judged by the stable-price threshold in effect when it was made.
  Given North America Snacks' stable-price threshold was 0.5% of today's price when a forecast that Competitor Brand's effective price in Texas will rise 2% in 6 months was made, with a confidence band of a 1.5% to 2.5% rise
  And a Control plane admin for North America Snacks has since raised the stable-price threshold to 1% of today's price
  When the horizon passes and the actual price has risen 0.8%
  Then the forecast's verdict is Right direction

Scenario: Checking a forecast against what happened tracks model drift, not the executive's past decision.
  Given a forecast for Competitor Brand's effective price in Texas at a 6-month horizon has been checked against the actual price once the horizon passed
  When that check finds a difference between the forecast and the actual price
  Then the difference is tracked as a signal of whether the underlying models are drifting
  And no grade or flag is attached to the answer the executive already acted on

Scenario: A Platform admin reviews evidence and accuracy in bulk across every business unit an installation hosts.
  Given a Platform admin has a September forecast for North America Snacks that used a Texas tax filing and a September forecast for Europe Beverages that used a German input-cost bulletin
  And the Texas price move is inside its forecast band while the German forecast still lacks complete comparable prices
  When the admin opens the installation's September forecast report
  Then the North America Snacks row shows the Texas filing and the verdict Right
  And the Europe Beverages row shows the German bulletin and a pending comparison because the prices are incomplete

Scenario: A Control plane admin's escalation gives a Platform admin the same business unit's evidence.
  Given a Control plane admin reviewing North America Snacks in bulk suspects the platform itself, not their own business unit, is behind a pattern they are seeing
  When the Control plane admin escalates to a Platform admin
  Then the Platform admin looks at North America Snacks' own evidence and accuracy inside the view they already have, the same records the Control plane admin was looking at

Scenario: A Control plane admin reviews forecast evidence and accuracy in bulk for their own business unit.
  Given the Control plane admin for North America Snacks has forecasts and driver signals to review, including forecasts whose horizons have passed
  When a Control plane admin reviews North America Snacks in bulk
  Then the Control plane admin sees the unit's driver signals and forecasts, with each recorded verdict or reason a verdict is unavailable
  And this view is not limited to a single forecast

Scenario: A Control plane admin follows up on one delivery of a reused forecast.
  Given the Control plane admin for North America Snacks can see deliveries of the same scheduled forecast to its Query users Maya and Luis
  And another forecast has no deliveries during the fully retained interval
  When their Control plane admin opens Luis's delivery in the report
  Then the report shows two forecasts with delivery counts of two and zero
  And the admin can identify Luis's question and raise that prediction with Luis
  And the detail contains only activity for North America Snacks

Scenario: A zero starting price can yield a known error without a verdict.
  Given a Control plane admin has two retained forecasts with a starting price of zero and a predicted move of 2
  And the original band for each move is 1 to 3 in local currency per unit
  When comparable actuals show moves of 2 and 4 respectively
  Then the first forecast is Right with signed error zero
  And the second has signed error −2 and explains that the zero starting price prevents a direction verdict

Scenario: The predicted increase exceeds the observed increase.
  Given a Control plane admin reviews a forecast of a price increase of 4 currency units
  When the observed increase for that period is 2 currency units
  Then the report shows a signed error of +2 currency units

Scenario: Receipt status follows the selected delivery.
  Given a Control plane admin sees two committed deliveries of the same forecast in the unit
  And the client has acknowledged only the first delivery
  When the Control plane admin opens the second delivery
  Then its receipt is unconfirmed
  When the client acknowledges that delivery and the Control plane admin opens it again
  Then the second delivery shows confirmed receipt

Scenario: A changed next-page link cannot return records.
  Given a Control plane admin opened a North America Snacks report with another page available
  And access and retention remain unchanged
  When the admin presents the next-page link with an altered continuation token
  Then the report identifies the link as invalid and shows no rows

Scenario: An open report preserves both forecast order and scoring state.
  Given a Control plane admin has opened the first page of a report ordered by forecast date
  And the Texas forecast on the second page was pending when the report opened
  And the Texas forecast has since been scored Right and a new forecast would now appear on page one
  When the admin reads the remaining pages with the same access while the records are retained
  Then each forecast from the original report appears once in its original order
  And the second page still shows the Texas forecast as pending
  And a fresh report shows both the new forecast and the Right verdict for Texas

Scenario Outline: A scope change stops an open report before record availability is considered.
  Given a Platform admin can still read reports but the installation's set of business units has changed since page one
  And the original records are <availability>
  When the admin follows the original next-page link
  Then the admin receives no rows and learns that the scope changed
  And a fresh report uses the current scope

  Examples:
    | availability |
    | still retained |
    | no longer retained |

Scenario: A change in access stops an open report.
  Given a Platform admin has opened an accuracy report under the installation's support permission
  When the client withdraws that permission before the admin requests another page
  Then the admin receives no further report rows
  And opening a fresh report also requires current permission

Scenario: An expired report cannot serve a retained copy of a removed record.
  Given an authorized Control plane admin has opened a report for the unit
  When retention removes a record needed for the original report before the admin continues
  Then the open report stops and returns no further rows
  And it tells the admin to start again with retained records
  And a fresh report includes only records still retained for the admin's permitted unit

Scenario: The period has not ended and another forecast lacks its original terms.
  Given a Control plane admin for North America Snacks reviews September forecasts on September 20
  And the Texas forecast covers all of September and the Ohio forecast has lost its original comparison terms
  When the admin opens the report
  Then the Texas forecast is pending the end of September
  And the Ohio forecast is unevaluable because the original terms are unavailable
  And neither contributes a verdict

Scenario: Both edges of a rising price band count as inside.
  Given North America Snacks forecasts a 3% rise from $100 in Texas, Ohio and Maine with a 2% to 4% band and a 0.5% stable threshold
  When complete actual prices are $102 in Texas, $104 in Ohio and $100 in Maine
  Then the Control plane admin sees Right for Texas and Ohio
  And the unchanged Maine price is stable and the rising prediction is Wrong

Scenario: Reusing a forecast adds activity without changing its accuracy weight.
  Given Query users Maya and Luis received separate committed answers for the same North America Snacks forecast on May 20
  And only Maya's client acknowledged its answer, twice on June 1
  And this scored forecast and a scored published forecast with no deliveries are the only forecasts in scope
  When a Platform admin reviews May on June 2 with complete history
  Then the reused forecast shows two commitments and one confirmation in May
  And the unused forecast shows zero commitments and zero confirmations
  And each forecast contributes once to accuracy

Scenario: A unit review respects each grant and the selected unit.
  Given a Control plane admin holds separate grants for North America Snacks and Europe Beverages
  When the admin selects Europe Beverages
  Then the report contains only Europe Beverages forecasts and permitted question activity

Scenario: Receipt evidence starts later than the questions.
  Given North America Snacks has retained every May question and receipt history starts on May 15
  And two answers were committed on May 20 and one was acknowledged
  And no other answer was committed in May
  When the Control plane admin opens the May report
  Then two commitments cover all of May
  And the May confirmation total is one retained only, with one in the certified May 15 through May 31 period and none earlier

Scenario: A late receipt confirms a question before continuous receipt coverage.
  Given North America Snacks retained every May question and started recording receipts on May 15
  And its only May delivery was for a May 10 question acknowledged on June 1
  When its Control plane admin opens May on June 2
  Then May shows one commitment with complete coverage
  And May shows one confirmation retained only, with zero in the certified May 15 through May 31 period and one earlier

Scenario: A purge leaves commitments for only part of the month.
  Given North America Snacks retained questions continuously from May 15 after a purge and receipts throughout May
  And two May 20 commitments survive with one matching receipt and no other May deliveries remain
  When the Platform admin reviews May
  Then both totals are labeled retained only and certified from May 15 through May 31
  And the certified period contains two commitments and one confirmation
  And neither earlier zero establishes inactivity before May 15

Scenario: Both histories start during the requested month.
  Given North America Snacks has continuous question history from May 10 and continuous receipt history from May 15
  And the only retained deliveries are for questions on May 12 and May 20, both acknowledged on May 21
  When the unit's Control plane admin reviews May
  Then commitment coverage starts May 10 and includes both deliveries
  And confirmation coverage starts May 15 with one certified confirmation and one earlier confirmation
  And both totals show "retained only"

Scenario: Extending retention cannot restore history.
  Given a purge removed all April questions and their deliveries in North America Snacks
  And the installation later extended retention
  When the Platform admin reviews April
  Then both counts show zero retained only with no certified period
  And the report does not establish inactivity
```
