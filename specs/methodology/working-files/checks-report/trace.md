## Trace

A Trace records what a check judged of one mechanism the design changes. It can hold whether the design's goals and frame cover the mechanism, as its Outcome, and what each path through the mechanism as applied does, as its Paths. Whoever made the check writes it, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has a report's parts written. The records sit in a report's Traces:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Traces \
**Reference Key:** Trace

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Trace | true | true | | text | its key |
| Mechanism | false | true | | text | the mechanism traced or asked of, referred to by the Spec of Record address of the section holding it, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Outcome | false | where [`§ Trace § When a Trace Holds an Outcome`](#when-a-trace-holds-an-outcome) requires it | | [`§ Mechanism Outcomes`](#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives the mechanism |
| Paths | false | where the report lies over applied work | | a list of [`§ Trace Path`](#trace-path) | each path traced through the text the apply wrote |

### When a Trace Holds an Outcome

Whether a Trace holds an Outcome is decided by its report's answers to the questions:
- **A self-review before the apply?** Whether the report is that of a self-review made before the apply.
- **The plan approved?** Whether a `plan-approval` entry of the phase stands before the report's entry, with no `another-round` entry after the approval. The frame the Outcome judges freezes at that approval ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A self-review before the apply?, The plan approved? \
**Annotations:** Why

| A self-review before the apply? | The plan approved? | Outcome | Why |
|---|---|---|---|
| true | false | required | |
| true | true | none | the user approved the plan with its goals and its frame |
| false | - | none | |

## Trace Path

A Trace Path is one path through a traced mechanism, with what it does. The records sit in a Trace's Paths:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Trace Paths \
**Reference Key:** Path

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Path | true | true | | text | the path's name, as [`§ Trace Path § How a Path Is Named`](#how-a-path-is-named) gives it |
| Result | false | true | | text | what the path does, and whether it upholds what its check judges the mechanism against, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a path judged after the apply |

### How a Path Is Named

Where a path's name is made of cells, commas separate them. For a Decision Table, compare the row's condition cells with those of the other rows. Identical conditions need the action to distinguish the rows.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The mechanism, Another row has the same conditions? \
**Input Values:**
  - The mechanism: "a Decision Table", "a State Machine", "any other"

| The mechanism | Another row has the same conditions? | Named by |
|---|---|---|
| "a Decision Table" | false | the condition cells of its row |
| "a Decision Table" | true | every cell of its row |
| "a State Machine" | - | every cell of its transition |
| "any other" | - | the route it takes |

## Mechanism Outcomes

Each outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives, held by a Trace and a Cause:

**Reference Key:** Outcome \
**Required:** Means

| Outcome | Means |
|---|---|
| cover the mechanism | the Trace or Cause records that the mechanism is covered |
| miss the mechanism, a design flaw | the Trace or Cause records a gap that requires design-flaw triage |
| not asked | the coverage test does not apply to this case |
