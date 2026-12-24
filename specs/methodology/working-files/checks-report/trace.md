## Trace

A Trace records what the builder judged of one mechanism the design changes. Before the apply, it holds whether the design's goals and frame cover the mechanism. After the apply, it holds the paths the builder traced through the mechanism as applied. The records sit in a report's Traces:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Traces \
**Reference Key:** Trace

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Trace | true | true | | text | its key |
| Mechanism | false | true | | text | the mechanism traced or asked of, cited by the section holding it, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Outcome | false | where [`§ Trace § When a Trace Holds an Outcome`](#when-a-trace-holds-an-outcome) requires it | | [`§ Mechanism Outcomes`](#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives the mechanism. It is judged from the What and the Objectives of the steps that change the mechanism |
| Paths | false | where the report lies over applied work | | a list of [`§ Trace Path`](#trace-path) | each path traced through the text the apply wrote |

### When a Trace Holds an Outcome

Whether a Trace holds an Outcome is decided by its report's answers to the questions:
- **A self-review before the apply?** Whether the report is that of a self-review made before the apply.
- **The plan approved?** Whether a `plan-approval` entry of the phase stands before the report's entry, with no `another-round` entry after the approval.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A self-review before the apply?, The plan approved?

| A self-review before the apply? | The plan approved? | Outcome |
|---|---|---|
| true | false | required |
| true | true | none |
| false | - | none |

## Trace Path

A Trace Path is one path through a traced mechanism, with what it does. The records sit in a Trace's Paths:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Trace Paths \
**Reference Key:** Path

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Path | true | true | | text | the path's name. A path of a Decision Table is named by its row's cells. A path of a State Machine is named by its transition's cells. Any other path is named by the route it takes |
| Result | false | true | | text | what the path does, and whether it upholds what its check judges the mechanism against, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a path judged after the apply |

## Mechanism Outcomes

Each outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives, held by a Trace and a Cause:

**Reference Key:** Outcome \
**Required:** Means

| Outcome | Means |
|---|---|
| cover the mechanism | the Trace or Cause records that the mechanism is covered |
| miss the mechanism, a design flaw | the Trace or Cause records a gap that requires design-flaw triage |
| not asked | the coverage test does not apply to this case |
