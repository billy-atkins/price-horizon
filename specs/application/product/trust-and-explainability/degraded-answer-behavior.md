---
technical-specs:
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/query-service/layered-output-synthesis.md
---

## Degraded Answer Behavior

If the system cannot record the question and any resulting answer, it saves and shows no answer. Tell the Query user that the forecast could not be computed and invite them to try again.

For a successfully recorded forecast request that reaches a result or a calculation failure, use the last completed stage. A published forecast or an exact match to a stored live forecast counts as completed. Never substitute stale or placeholder figures for unavailable results. With each completed forecast show confidence and rationale. Keep the evidence for every displayed figure. Preserve the exact wording, labels, order and results for reopening under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes).

Position and Simulate failures end the answer before grouping or narration. After simulation, grouping and narration each have their own retry limit. Individual options after grouping failure retain their original strategy labels in seed order. Successful grouping may itself produce only single options.

When a business unit’s Control plane admin opens a retained answer under [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility), the admin can tell whether grouping was skipped, succeeded or exhausted its retries and can see the recorded reason for exhaustion even if narration failed. Where older records lack that evidence, show that the grouping history is unknown.

[`specs/application/product/architecture.md § Diagrams § When an Answer Falls Short`](/specs/application/product/architecture.md#when-an-answer-falls-short) renders this.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Last completed stage, Grouping succeeded?, Narrative succeeded?

| Last completed stage | Grouping succeeded? | Narrative succeeded? | Response | Missing stages |
|---|---|---|---|---|
| None | - | - | Say the forecast could not be computed and invite retry without saving an answer | Predict, Position and Simulate |
| Predict | - | - | Save and show the forecast with missing stages labeled | Position and Simulate |
| Position | - | - | Save and show the forecast and individual options with the missing stage labeled | Simulate |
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

Scenario: Failed grouping and narration preserve the individual options.
  Given a North America Snacks Query user receives simulated options for Brand A in Texas at $4.10 and $4.30 in that seed order
  And grouping exhausted its retries because each grouping attempt timed out
  And narration exhausted its retries
  When the unit's Control plane admin reopens the answer
  Then the admin sees $4.10 followed by $4.30 with the original labels, simulated results, evidence and fallback text
  And the admin sees that grouping exhausted its retries because of the timeout

Scenario: Successful grouping can leave the same individual options.
  Given a North America Snacks Query user receives simulated options for Brand A in Texas at $4.10 and $4.30
  And grouping succeeded with one candidate per group in that order
  And narration exhausted its retries
  When the unit's Control plane admin reopens the answer
  Then the admin sees $4.10 followed by $4.30 with the original labels, simulated results, evidence and fallback text
  And the admin sees successful grouping without a grouping failure reason

Scenario: Simulation failure leaves grouping marked as skipped.
  Given a North America Snacks Query user received positioning options for Brand A in Texas at $4.10 and $4.30
  And simulation failed before either option had an outcome
  When the unit's Control plane admin reopens the answer
  Then the admin sees both options labeled as missing Simulate
  And the grouping history shows that grouping was skipped

Scenario: Missing historical evidence leaves grouping unknown.
  Given an older North America Snacks answer shows individual options for Brand A in Texas at $4.10 and $4.30
  And the retained answer has no grouping history
  When the unit's Control plane admin reopens the answer
  Then the admin sees the original options and an unknown grouping status
  And no grouping failure reason is inferred from the individual options
```
