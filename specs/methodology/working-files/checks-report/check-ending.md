## Ending Statement Owed

Which kinds of report state in their Settlement how their check ended is decided by the kind of check. A report that states none is read for whether it binds as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#which-reports-bind) has it read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage", "a self-review", "a Design, Refactor, Refine pass"

| Check | Owes the statement? |
|---|---|
| "a review's round", "a research share", "another handed-off judgment", "the audit's triage" | true |
| "a self-review", "a Design, Refactor, Refine pass" | false |

## Check Ending

At settlement, use the kind of check and the event that ended it to select the row. The row gives the ending, the change and its Causes, whether the report binds and where each finding goes, including nits.

**A judgment settled with a round.** It takes its round's ending, as [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) has it settled. So another handed-off judgment in this section's table is one settled on its own.

**Who ends a check.** At a set's close, the builder stops or continues each check, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has it decided. At the step back, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a check stopped, continued or cut short.

**A changed foundation.** A design reassessment for a changed foundation waits on no call of the user's. It reaches every check of the design whose settling has not ended as the design is freed: one still running, one handed back and not yet taken up, and one being settled. The builder stops each researcher and reviewer still working as it frees the design.

**A design abandoned.** The user may abandon a design in any state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets it be abandoned from. The abandonment reaches every check of the design whose settling has not ended, a check the user continued at the step back among them. The builder stops each researcher and reviewer still working as the design is abandoned. It takes in no report of such a check, whether handed back already or arriving late.

**A set at the step back.** A set of steers may close at the step back, in place of the decision the user makes there. The table asks whether one does.

**Findings at a stop.** The builder recommends what to do with open work under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back § Open Work at the Step Back`](/specs/methodology/design-workflow/design-refactor-refine.md#open-work-at-the-step-back). [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) accounts for issues in the approved plan and any interrupted checks. A late hand-back supplies evidence only for what it read. A stopped check earns no completion credit.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check, Ended by, A set closing at the step back? \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage"
  - Ended by: "its own settling", "a set ending the round, its settling continued", "the plan's approval", "a set's close, the check stopped", "the step back, the check stopped", "a run's length", "a design reassessment chosen at the step back", "a design reassessment for a changed foundation", "the user abandoning the design", "explicit application"

| Check | Ended by | A set closing at the step back? | Ending | Change made | Causes | Binds? | Findings go to |
|---|---|---|---|---|---|---|---|
| "a review's round" | "its own settling" | - | its own settling | its own | as the Causes part of [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has them | true | its own change |
| "a review's round" | "a set ending the round, its settling continued" | - | decided | none | none | true | the set's change |
| "a review's round" | "the plan's approval" | - | decided | none | none | true | the approved plan when writing is deferred |
| - | "explicit application" | - | decided | none | none | true | the applied readings, limited to accepted evidence. An unfinished check earns no pass |
| "a research share", "another handed-off judgment", "the audit's triage" | "its own settling" | - | its own settling | none | none | true | its own settlement |
| - | "a set's close, the check stopped" | - | cut short | none | none | false | the set's change |
| - | "the step back, the check stopped", "a run's length" | true | cut short | none | none | false | the set's change |
| - | "the step back, the check stopped", "a run's length" | false | cut short | none | none | false | the decision at the step back |
| - | "a design reassessment chosen at the step back" | - | cut short | none | none | false | the diagnosis |
| - | "a design reassessment for a changed foundation" | - | cut short | none | none | false | nowhere |
| "a research share", "another handed-off judgment", "the audit's triage" | "a set ending the round, its settling continued", "the plan's approval" | - | no such ending | none | none | false | nowhere |
| - | "the user abandoning the design" | - | cut short | none | none | false | nowhere, none of them settled |
