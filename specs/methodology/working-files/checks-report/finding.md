## Finding

A finding a check reports, of any verdict, its records in a report's Findings. A Finding may hold a mark as its Verdict and be anchored in the design plan. Such a Finding names the parts of the design plan it bears on in its Affected Goals, its Affected Frame Outcomes and its Affected Step Objectives. Each Name resolves in the version its report read, a goal or step Objective as [`specs/methodology/working-files/design-goal.md § Design Goal § Name Binding`](/specs/methodology/working-files/design-goal.md#name-binding) specifies. For a goal judgment, the Finding refers to the goal as it stood in the version reviewed. When the earlier frame is known only from the reviewer's account, a failed Frame Judgment and the Finding's keyed evidence together identify the affected Frame Outcome in that version. Where the original goal set is unavailable, the Goal Judgment that cites the Finding supplies the goal's Name and wording, as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has the comparison disclosed. A Finding showing the work's breach cites each rule the work breaks in its Broken Rules, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) sorts a finding. A Finding names no steer. A review judges the design, so a finding pressing on a steer names the part of the design carrying the steer's choice. At settling, the builder takes the finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It then finds the steers behind the parts the finding names ([`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer)). A triage's Finding may stand for the audit rows one decision settles, and is counted once:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Findings \
**Reference Key:** Finding

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Finding | true | true | | text | its key, its reviewer's file's name before it |
| Verdict | false | true | | [`§ Verdicts`](#verdicts) | its writer's word on it |
| Decision | false | where its Verdict is a mark | | text | the decision of the design it touches, in its writer's words |
| Affected Goals | false | false | none | text | the goals of the design it bears on, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name a goal |
| Affected Frame Outcomes | false | false | none | text | the Frame Outcomes of the design it bears on, a list, one Frame Outcome's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name one |
| Affected Step Objectives | false | false | none | text | the step Objectives of the design it bears on, a list, one step Objective's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name one |
| Broken Rules | false | false | none | text | the rules of the canon the work's breach it shows breaks, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Description | false | true | | text | the finding, or the observation |
| Evidence | false | where its Verdict is not a review observation | | a list of [`§ Report Evidence`](#report-evidence) | its evidence |
| Rationale | false | true | | text | what goes wrong in the work if it is left, or why it was dropped, set aside, set apart or found not caused |
| Possible Fix | false | where its Verdict is a mark | | [`§ Possible Fix`](#possible-fix) | its possible fix, in the form [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives it |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`§ Where a Finding Lies`](#where-a-finding-lies) | where it lies, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Lands On | false | false | none | text | the earlier change of the design's current major version it lands on, as its writer traces it, cited as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has a Lands On cite one |

## Report Evidence

A piece of a finding's evidence, its records in a Finding's Evidence:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Report Evidence Items \
**Reference Key:** Description

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | true | true | | text | the evidence, the words quoted among it |
| Places | false | true | | text | the places it is drawn from, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |

## Possible Fix

A finding's possible fix, in one of the two forms [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives, its record in a Finding's Possible Fix:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Possible Fixes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`§ Kinds of Fix`](#kinds-of-fix) | its form |
| Fix | false | where its Kind is tactical fix | | text | the tactical fix |
| Delivers | false | where its Kind is design fix or step fix | | text | what the fix of its Finding's Decision must deliver |

## Verdicts

A finding's verdict, held by a Finding and a Settlement:

**Reference Key:** Verdict \
**Required:** Counted In, Means

| Verdict | Counted In | Means |
|---|---|---|
| design flaw | Design Flaws | a design flaw, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| implementation flaw | Implementation Flaws | an implementation flaw, as the glossary defines one |
| nit | Nits | a nit, as the glossary defines one |
| dropped | Dropped | a finding [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) drops |
| set aside | none | a finding the user judged wrong, before the plan's approval or after it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) sets one aside |
| review observation | none | a review observation, as the glossary defines one |
| not caused | none | an audit's finding the design did not cause |

## Where a Finding Lies

Where a finding over applied work lies, held by a Finding and a Settlement:

**Reference Key:** Lies In \
**Required:** Means

| Lies In | Means |
|---|---|
| the design plan | it lies in the design plan, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| the applied work | it lies in the applied work, as that section places a finding |
| handed on | the frame hands it on, or it lies in a file the design's Scope does not let it change, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has each handed on |

## Kinds of Fix

A fix's kind, held by a Possible Fix and a Proposed Change:

**Reference Key:** Kind \
**Required:** Means

| Kind | Means |
|---|---|
| design fix | a design fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, the decision of the goals or the frame it changes revised whole |
| step fix | a step fix, as that section tells one, the decision of the step it changes revised whole |
| tactical fix | a tactical fix, as that section tells one, made at every place its defect stands |
