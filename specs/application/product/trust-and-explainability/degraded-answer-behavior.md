---
technical-specs:
  - specs/application/technical/architecture.md
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Degraded Answer Behavior

If the system cannot record the question and any resulting answer, it saves and shows no answer. Tell the Query user that the forecast could not be computed and invite them to try again.

For a successfully recorded forecast request that reaches a result or a calculation failure, use the last completed stage. A published forecast or an exact match to a stored live forecast counts as completed. Never substitute stale or placeholder figures for unavailable results. With each completed forecast show confidence and rationale. Keep the evidence for every displayed figure. Preserve the exact wording, labels, order and results for reopening under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes).

Position and Simulate failures end the answer before grouping or narration. After simulation, grouping and narration each have their own retry limit. Successful grouping may produce only single options. When grouping exhausts its retries, tell the Query user that grouping is unavailable and keep the individual options with their original labels in the order listed in [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Options by Kind of Decision`](/specs/application/product/answer-engine/position.md#options-by-kind-of-decision). This notice survives narration failure.

When a business unit’s Control plane admin opens a retained answer under [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility), the admin can tell whether grouping was skipped, succeeded or exhausted its retries and can see the recorded reason for exhaustion even if narration failed. Where older records lack that evidence, show that the grouping history is unknown.

[`specs/application/product/architecture.md § Diagrams § When an Answer Falls Short`](/specs/application/product/architecture.md#when-an-answer-falls-short) renders this.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Last completed stage, Grouping succeeded?, Narrative succeeded?

| Last completed stage | Grouping succeeded? | Narrative succeeded? | Response | Missing stages |
|---|---|---|---|---|
| None | - | - | Say the forecast could not be computed and invite retry without saving an answer | Predict, Position and Simulate |
| Predict | - | - | Save and show the forecast with missing stages labeled | Position and Simulate |
| Position | - | - | Save and show the forecast and individual options in the order listed in [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit § Options by Kind of Decision`](/specs/application/product/answer-engine/position.md#options-by-kind-of-decision) with the missing stage labeled | Simulate |
| Simulate | true | true | Save and show the narrative and figures with completed groups | None |
| Simulate | true | false | Save and show labeled figures with completed groups and fallback text | None |
| Simulate | false | true | Save and show the narrative and figures with individual options | None |
| Simulate | false | false | Save and show labeled figures with individual options and fallback text | None |

### Test Scenarios

```gherkin
Scenario: A forecast that cannot be computed at all is reported honestly, not silently backfilled.
  Given the system cannot compute Competitor Brand's effective price forecast in Texas in 6 months after exhausting its retries
  When a Query user asks the question
  Then the answer states that a forecast could not be computed
  And no stale or placeholder figure is shown in its place
  And the Query user is told to try again
  And there is no saved answer to acknowledge

Scenario: A completed forecast is still shown even when positioning cannot be completed.
  Given Competitor Brand's effective price forecast in Texas in 6 months has been computed, but positioning cannot be completed after exhausting its retries
  When a Query user asks the question
  Then the answer shows the completed forecast, its confidence score, and its rationale
  And the answer is clearly labeled as missing Position and Simulate
  And the saved forecast is available without generating a narrative

Scenario: A completed forecast and positioning are still shown even when simulation cannot be completed.
  Given Competitor Brand's effective price forecast and positioning options in Texas in 6 months have both been computed, but simulation cannot be completed after exhausting its retries
  When a Query user asks the question
  Then the answer shows the completed forecast and positioning options
  And the answer is clearly labeled as missing Simulate
  And reopening shows those options without simulated outcomes or figures from a prior answer

Scenario: Narrative failure leaves the completed figures and their evidence available.
  Given Predict, Position and Simulate have completed for a North America Snacks Query user
  When narrative generation exhausts its retries
  Then the user sees the labeled forecast, confidence, options and simulated outcomes and can open the evidence behind their figures
  And the unit's Control plane admin reopening that delivery sees the same fallback text and figures

Scenario: A completed forecast cannot be recorded.
  Given a North America Snacks Query user asks for Competitor Brand's effective price in Texas in 6 months
  And the forecast completes at $4.20
  When the system cannot record the question and answer
  Then the user sees a notice that the forecast could not be computed and is asked to try again
  And no forecast is displayed and no answer is saved or available to acknowledge

Scenario: An eligible published forecast survives failure of positioning.
  Given a North America Snacks Query user asks for Competitor Brand's effective price in Texas in 6 months
  And the question selects a published forecast of $4.20
  When positioning exhausts its retries
  Then the user sees $4.20 with its original confidence and rationale
  And the saved answer identifies Position and Simulate as missing

Scenario: A reused live forecast survives a later failure.
  Given a Query user's nine-month Texas question exactly matches a committed live forecast of USD 4.20
  When the user repeats the question and positioning exhausts its retries
  Then the saved answer shows USD 4.20 with the original confidence, rationale and evidence
  And it identifies Position and Simulate as missing

Scenario: Narration explains the completed groups.
  Given both brands remain at USD 10 and the tactical strategies have equal prices and complete identical simulated outcomes of 120 units each
  And grouping combined Hold and Match and left Close the Gap separate
  When narration succeeds and the Query user reopens the delivered answer
  Then the narrative reports 120 units for each choice
  And the first group opens to Hold and Match with their own figures and evidence
  And the second choice shows Close the Gap with its evidence

Scenario: Narration succeeds after grouping times out.
  Given a simulation for a retailer or promotional decision projects 120 units for Hold, 115 for Match and 118 for Close the Gap
  And every grouping attempt times out
  When narration succeeds and the Query user reopens the delivered answer
  Then the user sees the saved narrative and a notice that grouping was unavailable
  And Hold, Match and Close the Gap appear separately in that order with 120, 115 and 118 units respectively and the evidence for each projection

Scenario: The grouping notice survives narration failure.
  Given a tactical simulation produced projections for Hold, Match and Close the Gap
  And grouping and narration both exhausted their retries
  When the Query user opens the delivered answer
  Then the user sees the grouping-unavailable notice alongside the fallback text
  And the three labeled projections and their evidence remain available in the original strategy order

Scenario: Failed grouping and narration preserve the individual options.
  Given a North America Snacks Query user receives simulated options for Brand A in Texas at $4.00, $4.40 and $4.20 in that seed order
  And grouping exhausted its retries because each grouping attempt timed out
  And narration exhausted its retries
  When the unit's Control plane admin reopens the answer
  Then the admin sees $4.00, $4.40 and $4.20 in order with the original labels, simulated results, evidence and fallback text
  And the admin sees that grouping exhausted its retries because of the timeout

Scenario: Successful grouping can leave only individual options.
  Given a North America Snacks Query user receives simulated options for Brand A in Texas at $4.00, $4.40 and $4.20 in seed order
  And the competitor moves from $5.00 to $5.50 and all three projections differ beyond the configured limit
  And grouping succeeded with one candidate per group in ascending gap order
  And narration exhausted its retries
  When the unit's Control plane admin reopens the answer
  Then the admin sees $4.40, $4.20 and $4.00 in order with the original labels, simulated results, evidence and fallback text
  And the admin sees successful grouping without a grouping failure reason

Scenario: Simulation failure leaves grouping marked as skipped.
  Given a North America Snacks Query user's Texas promotion question produced Hold at USD 4.00, Match at USD 4.40 and Close the Gap at USD 4.20
  And simulation failed before any outcome was available
  When the unit's Control plane admin reopens the answer
  Then the admin sees Hold, Match and Close the Gap in that order with their prices and no simulated outcomes
  And the answer identifies Simulate as missing and grouping as skipped

Scenario: Missing historical evidence leaves grouping unknown.
  Given an older North America Snacks answer shows individual options for Brand A in Texas at $4.10 and $4.30
  And the retained answer has no grouping history
  When the unit's Control plane admin reopens the answer
  Then the admin sees the original options and an unknown grouping status
  And no grouping failure reason is inferred from the individual options
```
