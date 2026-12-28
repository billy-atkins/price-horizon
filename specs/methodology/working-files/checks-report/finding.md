## Finding

A Finding is what a check reports of the work, whatever its verdict. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) sorts it.

**What it bears on.** A Finding whose Verdict is a mark, as [`§ Verdicts`](#verdicts) gives the marks, names what it bears on in at least one of the fields Affected Goals, Affected Frame Outcomes, Affected Step Objectives and Broken Rules.

**The version its Names are read in.** Each Name resolves in the version its report read, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#name-binding) specifies for a goal or a step Objective. For a goal judgment, the Finding refers to the goal as it stood in the version reviewed. The script may know the earlier goals or the earlier frame only from the reviewer's account:
- Where the earlier goals are unavailable, the Goal Judgment naming the Finding supplies the goal's Name and wording. The report discloses the comparison, as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has it.
- Where the earlier frame is unavailable, the failed Frame Judgment and the Finding's evidence identify the affected frame part, as [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) has a finding identify it.

**A finding on a steer.** A Finding names no steer. A review judges the design, so a finding pressing on a steer names the part of the design carrying the steer's choice. [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has the builder settle such a finding.

**An audit's triage.** One Finding of a triage may stand for every finding of the audit run that one decision settles. [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts`](/specs/methodology/working-files/design-log-entry.md#what-a-check-counts) counts it as one.

The records sit in a report's Findings:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Findings \
**Reference Key:** Finding

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Finding | true | true | | text | the finding's key. Where a reviewer wrote the finding, the name of that reviewer's file stands before the key |
| Verdict | false | true | | [`§ Verdicts`](#verdicts) | its writer's word on it |
| Decision | false | where its Verdict is a mark | | text | the decision of the design it touches, in its writer's words |
| Affected Goals | false | false | none | text | the goals of the design it bears on, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a goal |
| Affected Frame Outcomes | false | false | none | text | the Frame Outcomes of the design it bears on, a list, one Frame Outcome's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name one |
| Affected Step Objectives | false | false | none | text | the step Objectives of the design it bears on, a list, one step Objective's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name one |
| Broken Rules | false | false | none | text | the rules of the canon that the work breaks and the finding shows broken, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Description | false | true | | text | the finding, or the observation |
| Evidence | false | where its Verdict is not a review observation | | a list of [`§ Report Evidence`](#report-evidence) | its evidence |
| Rationale | false | true | | text | what goes wrong in the work if it is left, or why it was dropped, set aside, set apart or found not caused |
| Possible Fix | false | where its Verdict is a mark | | [`§ Possible Fix`](#possible-fix) | its possible fix, in the form [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives it |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`§ Where a Finding Lies`](#where-a-finding-lies) | where it lies, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Audit Findings | false | where the report is an audit's triage and its Verdict is not a review observation | | text | the findings of the audit run's report it stands for, a list, each named as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#an-audit-runs-own-report) has a run's finding named |
| Lands On | false | false | none | text | the earlier change of the design's current major version it lands on, as its writer traces it, referred to as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has a Lands On refer to one |

## Report Evidence

A piece of a finding's evidence. The records sit in a Finding's Evidence:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Report Evidence Items \
**Reference Key:** Description

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | true | true | | text | the evidence, in its writer's words |
| Quoted Words | false | where the evidence quotes a file | | text | the words quoted, a list, one unbroken run of words to an item. Each item stands in double quotation marks. It gives the words as its Places hold them, markup and all. The design script finds them there, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Finding's Quoted Words`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-findings-quoted-words) has them found |
| Places | false | true | | text | the places it is drawn from, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |

## Possible Fix

A finding's possible fix, in a form [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives. Its record sits in a Finding's Possible Fix:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Possible Fixes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`§ Kinds of Fix`](#kinds-of-fix) | its form |
| Fix | false | where its Kind is `tactical fix` | | text | the tactical fix |
| Delivers | false | where its Kind is `design fix` or `step fix` | | text | what the fix of its Finding's Decision must deliver |

## Verdicts

A finding's verdict, held by a Finding and a Settlement. A verdict is a mark where its Mark is `true`:

**Reference Key:** Verdict \
**Required:** Mark, Counted In, Means

| Verdict | Mark | Counted In | Means |
|---|---|---|---|
| design flaw | true | Design Flaws | a design flaw, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| implementation flaw | true | Implementation Flaws | an implementation flaw, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| nit | true | Nits | a nit, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| dropped | false | Dropped | a finding [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) drops |
| set aside | false | none | a finding the user judged wrong, before the plan's approval or after it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) sets one aside |
| review observation | false | none | a review observation, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| not caused | false | none | an audit's finding the design did not cause |

## Where a Finding Lies

Where a finding over applied work lies, held by a Finding and a Settlement:

**Reference Key:** Lies In \
**Required:** Means

| Lies In | Means |
|---|---|
| the design plan | it lies in the design plan, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| the applied work | it lies in the applied work, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| handed on | it is handed on, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |

## Kinds of Fix

A fix's kind, held by a Possible Fix and a Proposed Change. [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells each from the others:

**Reference Key:** Kind \
**Required:** Means

| Kind | Means |
|---|---|
| design fix | a design fix, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| step fix | a step fix, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| tactical fix | a tactical fix, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
