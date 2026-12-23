## Trace

A Trace records the builder's judgment of coverage before the apply and the paths it traces through the applied mechanism afterward. Its records sit in a report's Traces:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Traces \
**Reference Key:** Trace

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Trace | true | true | | text | its key |
| Mechanism | false | true | | text | the mechanism traced or asked of, cited by the section holding it, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Outcome | false | where the report is a self-review's before the apply, unless a `plan-approval` entry of the phase stands before it with no `another-round` entry after it | | [`§ Mechanism Outcomes`](#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives it, asked of a mechanism the steps change, from the steps' What and Objectives, with no rows |
| Paths | false | where the report lies over applied work | | a list of [`§ Trace Path`](#trace-path) | each path traced through the text the apply wrote |

## Trace Path

A path of a traced mechanism, its records in a Trace's Paths:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Trace Paths \
**Reference Key:** Path

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Path | true | true | | text | the path, named by its row's or its transition's cells where the mechanism is a Decision Table or a State Machine, and otherwise by the route it takes |
| Result | false | true | | text | what the path does, and whether it upholds what its check judges the mechanism against, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a path judged after the apply |

## Mechanism Outcomes

The outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives, held by a Trace and a Cause:

**Reference Key:** Outcome \
**Required:** Means

| Outcome | Means |
|---|---|
| cover the mechanism | the Trace or Cause records that the mechanism is covered |
| miss the mechanism, a design flaw | the Trace or Cause records a gap that requires design-flaw triage |
| not asked | the coverage test does not apply to this case |
