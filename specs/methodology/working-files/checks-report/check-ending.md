## Ending Statement Owed

Which kinds of report state in their Settlement how their check ended is decided by the kind of check. A report that states none is read for whether it binds as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has it read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage", "a self-review", "a Design, Refactor, Refine pass"

| Check | Owes the statement? |
|---|---|
| "a review's round", "a research share", "another handed-off judgment", "the audit's triage" | true |
| "a self-review", "a Design, Refactor, Refine pass" | false |

## Check Ending

What a check's ending decides is read as the check is settled: how the check ended, the change it makes, its Causes, whether it binds and where its findings go, its nits among them. It is decided by the kind of check and by what ended it.

**A judgment settled with a round.** It takes its round's ending, as [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) has it settled. So another handed-off judgment in this section's table is one settled on its own.

**Who ends a check.** At a set's close, the user stops or continues each check, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has the call made. At the step back, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a check stopped, continued or cut short.

**A changed foundation.** A design reassessment for a changed foundation waits on no call of the user's. It cuts short every check of the design whose settling has not ended as the design is freed: one still running, one handed back and not yet taken up, and one being settled. The builder stops each researcher and reviewer still working as it frees the design.

**A design abandoned.** The user may abandon a design in any state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets it be abandoned from. That cuts short every check of the design whose settling has not ended, a check the user continued at the step back among them. The builder stops each researcher and reviewer still working as the design is abandoned. Nothing of such a check is taken in or settled, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Check Continued at the Step Back`](/specs/methodology/design-workflow/design-refactor-refine.md#a-check-continued-at-the-step-back) has it for a check so continued.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check, Ended by \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage"
  - Ended by: "its own settling", "a set ending the round, its settling continued", "the plan's approval", "a set's close, the check stopped", "the step back, the check stopped", "a run's length", "a design reassessment chosen at the step back", "a design reassessment for a changed foundation", "the user abandoning the design"

| Check | Ended by | Ending | Change made | Causes | Binds? | Findings go to |
|---|---|---|---|---|---|---|
| "a review's round" | "its own settling" | its own settling | its own | as the Causes part of [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has them | true | its own change |
| "a review's round" | "a set ending the round, its settling continued" | decided | none | none | true | the set's change |
| "a review's round" | "the plan's approval" | decided | none | none | true | the approved plan |
| "a research share", "another handed-off judgment", "the audit's triage" | "its own settling" | its own settling | none | none | true | its own settlement |
| - | "a set's close, the check stopped" | cut short | none | none | false | the set's change |
| - | "the step back, the check stopped" | cut short | none | none | false | what the user decides at the step back, or the set's change where a set of steers closes there instead |
| - | "a run's length" | cut short | none | none | false | what the user decides at the step back, or the set's change where a set of steers closes there instead |
| - | "a design reassessment chosen at the step back" | cut short | none | none | false | the diagnosis |
| - | "a design reassessment for a changed foundation" | cut short | none | none | false | nowhere |
| "a research share", "another handed-off judgment", "the audit's triage" | "a set ending the round, its settling continued", "the plan's approval" | no such ending | none | none | false | nowhere |
| - | "the user abandoning the design" | cut short | none | none | false | nowhere, none of them settled |
