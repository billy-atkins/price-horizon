## Builder Check

A Builder Check is a check only the builder makes. Its records sit in a report's Builder Checks:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Builder Checks \
**Reference Key:** Check

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Check | true | true | | text | its key |
| Kind | false | true | | [`§ Kinds of Builder Check`](#kinds-of-builder-check) | which check it is |
| Construct | false | where its Kind is `construct choice` | | "Decision Table", "State Machine", "none" | the construct each section its Places Checked refers to holds, or `none` where they hold another form |
| Places Checked | false | true | | text | what it was made of, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written. Where [`§ Kinds of Builder Check`](#kinds-of-builder-check) requires the check for each of several items, the list refers to the item this one is made for |
| Result | false | true | | text | what it found. For a miss's question, it is the question with the answer the work gave it |

## Kinds of Builder Check

A kind of Builder Check that no self-review owes keeps its row, so that a report holding one can still be read. Each kind has the builder do what its Means says, in the self-reviews its Required gives:

**Reference Key:** Check Kind \
**Required:** Means, Required

| Check Kind | Means | Required |
|---|---|---|
| steers against the user's messages | The builder checks each steer's quoted words and its decision against every message of the user's it still holds | in every self-review |
| linked work | The builder checks that the work the design hands on is placed. That work is each item of the design's Out of Scope that hands work on, and each item of its Impact on the Application Specs. [`§ Kinds of Builder Check § Evidence of a Placement`](#evidence-of-a-placement) gives the evidence it reads for each | in every self-review |
| user edit | The builder checks an edit named by a `user-edit` entry against the design and the rest of the applied work. It brings the user each concern with its recommendation. An Objective the edit leaves unmet is such a concern. The user keeps the edit or has it adjusted. The builder takes that answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in | in every self-review, for each `user-edit` entry since the design's last `self-review` entry, referring to its places |
| worked case | The builder works a case through the change as made. For a design fix or a step fix, it explains which decision failed, how that decision changed and why the revision resolves the cause across the cases the decision governs. A passing example alone leaves the check unfinished | in the first self-review covering each change, a final or carried fix included. It refers to each Cause holding a Proposed Change and each settled implementation flaw. One case may answer several of them where it names and answers each |
| miss's question | The builder asks the work a question a Miss names, and records the answer the work gives. The answer shows what the builder's reading lacked | in every self-review of a phase holding a Miss that names a question. It is owed for each Question a Miss of the phase names, referring to its Cause |
| construct choice | The builder lists each passage of the applied work that a construct could hold, with the form [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) gives it. Each check refers to the sections holding one construct, which its Construct names. Where none of the work falls in the files [`specs/methodology/modeling-constructs.md § Purpose`](/specs/methodology/modeling-constructs.md#purpose) sets the constructs for, the check holds the work's places and states that none falls in them | in no self-review. One that a report holds is read as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Trace Obligations at Review Time`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#trace-obligations-at-review-time) has it read |
| differential test | The builder compares a changed skill entry point or shared implementation with the last commit, on the same inputs, which the builder chooses. The comparison is an ephemeral differential test ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It is owed for an implementation standing on either side of the change. A test module, test setup or a fixture owes no comparison of its own | in a self-review over applied work, for each changed script, referring to it. A pass proving fixes owes it for each such script its Reads cover |
| purpose re-evaluation | The builder reads each place the design's Purpose refers to against the files as they stand, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the Purpose read before goals are proposed. It records what evidence shaped the initial proposal, how it established the reach of any claim about a set, what remains uncertain and how it corrected any unsupported claim | in the first self-review of each major version. The first is the one with no `self-review` entry before it since the version began. The first agreement on goals or a later increase under [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) marks the boundary. A local correction preserves the current version. The Builder Check's Places Checked cover each reference to a file that the Purpose holds as the report is validated |
| diagnosis answered | For each root cause and retained flaw under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment), including a fixed one, explain the responsible decision, its effects, what still stands and the original and related cases demonstrating the correction. Identify what remains to be shown in the steps | before the first independent reading after the diagnosis and again for work deferred to the steps until a complete independent reading of those steps. A stopped attempt or a proposal alone cannot discharge step evidence |
| carried finding | The builder accounts for a finding carried as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) requires. For the proposal, it checks what the rebuilt goals and frame resolve, and identifies what remains for the steps. For the plan, it checks the complete resolution, every deferred obligation included | in every self-review after a send-back and before the plan's next approval, for each carried Finding, referring to it. A Finding of a report over the apply sent back is carried where its Settlement gives Lies In `the design plan` or holds a Carried By. The check is owed while that report binds the design ([`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#which-reports-bind)) |
| cycle's changes | The builder traces each line a Refactor and Refine cycle's changes show, as [`.ai/skills/design-specs/`](/.ai/skills/design-specs) has a cycle trace them | where a cycle's changes are traced, referring to each place `--show-refactor-and-refine-of-existing-specs` lists |
| step at frame change | one answer per original step. Use the frame-change Entry, two hyphens and the step name as Check. Refer to that Entry in Places Checked. Explain why the step stands, changes or is removed | at the first self-review after a decision changes the goals or frame. Include unfinished and subsequently removed steps. An inventory of zero requires no answer |
| applied issue | Identify one unresolved issue, what the files revealed and what changed. Refer to its settling log Entry in Places Checked. Use that Entry, two hyphens and the one-based position in its retained findings in original Finding order as Check. Begin Result with `verified` and the evidence specific to that issue or `open` and the uncertainty. Only verified evidence discharges the issue | at the applied self-review and each completed pass following Apply at a step back, for every issue due under [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement). The script matches the source pair against the report accepted at append, including a completed unsuccessful pass authenticated by its failure receipt |

### Evidence of a Placement

The evidence the builder reads that a piece of handed-on work is placed is decided by the questions:
- **Placed In.** Where the work was placed. Another design is one spawned for the work, or one that stood already, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has work go to the design this one was spawned from.
- **Still on the list?** Whether the follow-up holding the work still stands in the list of follow-ups.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Placed In, Still on the list? \
**Input Values:**
  - Placed In: "another design", "a follow-up"

| Placed In | Still on the list? | Evidence |
|---|---|---|
| "another design" | - | what `--show-design` shows of that design |
| "a follow-up" | true | the follow-up's entry |
| "a follow-up" | false | the witnessed handoff, verified as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it |

[`§ Kinds of Builder Check § What Another Design Decides`](#what-another-design-decides) has the builder read another design by its showing alone. The builder never restores an entry removed from the list. The lineage of a spawned design is checked as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has the workstack checked. That a follow-up names the design it came from is checked as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § The Evidence a Log Is Reconciled With`](/specs/methodology/working-files/design-log-entry.md#the-evidence-a-log-is-reconciled-with) has its handoff checked.

### What Another Design Decides

A builder opens no design but the one it is working. It learns what another design decides from the design script's `--show-design`, which shows that design's header and its goals. The builder takes in what the showing reports as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

The showing may name a field of the other design as missing or not valid. The builder then treats that design as old and suspect, and goes on with its own. It leaves the other design as it stands, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) has a working file wait for the builder who next takes it up.
