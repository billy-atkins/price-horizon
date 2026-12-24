## Over Applied Work, and a Phase's Record

**Over an apply.** A report lies over an apply where its entry stands after that `apply` entry and before the next `entered` entry.

**Over applied work.** A report lies over applied work where its entry stands after the design's last `apply` entry, with no `entered` entry after that.

**Of the current major version.** A report is of the design's current major version where the entry naming it holds that major version ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

**The reports a design is held to.** A design is held to its own reports of its current major version. They give its findings, the lineage of its fixes, its phase's record and its runs. Another design's reports never bind it. Neither a commit nor a steer unbinds one of its own. A line of fixes is read through every report of the current major version, so it runs on across a send-back and a later apply.

### Which Reports Bind

A report's findings bind the design while what it read stands. Whether they do is decided by the report's answers to the questions:
- **Of the current major version?** Whether the report is of the design's current major version.
- **Cut short?** Whether the report's check was cut short. The report's Ending says so, as [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) has it stated. A report owing no statement, or written before the statement was owed, was cut short where the Cuts Short of a `reassessment` or `steer` entry names its entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)).
- **Over an apply?** Whether the report lies over an apply.
- **Replaced by a later apply?** Whether a `post-apply-review` entry stands after an `apply` entry later than the one it lies over.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Of the current major version?, Cut short?, Over an apply?, Replaced by a later apply? \
**Annotations:** Why

| Of the current major version? | Cut short? | Over an apply? | Replaced by a later apply? | Binds the Design | Why |
|---|---|---|---|---|---|
| false | - | - | - | false | a design reassessment starts a major version, and the design the report read is made afresh |
| true | true | - | - | false | |
| true | false | true | true | false | the next apply's writing replaced what it read |
| true | false | true | false | true | |
| true | false | false | - | true | |

**A report that does not bind.** A report whose check was cut short is kept as history. Every report that does not bind the design stays in the design's folder while the design is worked, as the record of how the design came to be. It is read as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-the-earlier-reports) has it read. Archiving the design deletes its folder ([`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)). The design's log still names its reports and its diagnoses as history, which nothing reads.

### A Phase's Record

A phase's record is the reports binding the design whose entries stand in the phase. The reports of its review entries and of each `handed-off-judgment` entry are among them. The Misses of the phase are the ones its record holds.

**Where an adversarial review's phase starts.** It starts at the log's start, or after the later of these entries where the log holds one:
- the design's last `design-reassessment` entry;
- its last `entered` entry whose Reason is a send-back's: `sent back`, `sent back for a dependency` or `sent back to the step back`.

**Where a post-apply review's phase starts.** It starts after the design's last `apply` entry.

**A report over an apply the design was sent back from.** It joins the record of no phase after the send-back. The builder's self-review before the plan's next approval reads it for the findings it carries, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has a carried finding checked.

**The runs.** No phase bounds a run. An adversarial round counts in the runs across a send-back. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) says what sets a run back.

**A self-review that follows a round's change.** A self-review follows one where the last review entry of its phase before it names a report holding a Proposed Change. That review entry stands after the design's last `self-review` entry.
