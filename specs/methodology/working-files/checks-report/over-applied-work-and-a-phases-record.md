## Over Applied Work, and a Phase's Record

**Over an apply.** A report lies over an apply where its entry stands after that `apply` entry and before the next `entered` entry.

**Over applied work.** A report lies over applied work where its entry stands after the design's last `apply` entry, with no `entered` entry after that.

**Of the current major version.** A report is of the design's current major version where the entry naming it holds that major version ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

**The reports a line of fixes is read through.** A line of fixes is read through each of the design's own reports of its current major version, whether or not the report still binds. So the line runs on across a send-back and a later apply.

### Which Reports Bind

Only a design's own reports can bind that design. Neither a commit nor a steer releases it from a binding report. The following questions determine which reports bind the design:
- **Of the current major version?** Whether the report is of the design's current major version.
- **Cut short?** Whether the report's check was cut short. The report's Ending says so, as [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) has it stated. A report owing no statement, or written before the statement was owed, was cut short where the Cuts Short of a `reassessment` or `steer` entry names its entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)).
- **Over an apply?** Whether the report lies over an apply.
- **Replaced by a later apply?** Whether a `post-apply-review` entry stands after an `apply` entry later than the one it lies over.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Of the current major version?, Cut short?, Over an apply?, Replaced by a later apply? \
**Annotations:** Why

| Of the current major version? | Cut short? | Over an apply? | Replaced by a later apply? | Binds the Design | Why |
|---|---|---|---|---|---|
| false | - | - | - | false | the reading concerns an earlier agreement |
| true | true | - | - | false | |
| true | false | true | true | false | the next apply's writing replaced what it read |
| true | false | true | false | true | |
| true | false | false | - | true | |

**A report that does not bind.** It stays in the design's folder while the design is worked, and is read as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports § How an Earlier Report Is Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-earlier-report-is-read) has it read. Archiving the design deletes its folder ([`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)). The design's log still names its reports and its diagnoses as history, which nothing reads.

### A Phase's Record

A phase's record is the reports binding the design whose entries stand in the phase. The reports of its review entries and of each `handed-off-judgment` entry are among them. The Misses of the phase are the ones its record holds.

**Where a phase starts.** It is decided by the answers to the questions:
- **The review.** Which review's phase it is.
- **Restarted?** Whether any entry restarts the phase under [`§ Over Applied Work, and a Phase's Record § A Phase's Record § Restarting Entries`](#restarting-entries).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The review, Restarted? \
**Input Values:**
  - The review: "an independent review", "a post-apply review"

| The review | Restarted? | The phase starts |
|---|---|---|
| "an independent review" | false | at the log's start |
| "an independent review" | true | after the last restarting entry |
| "a post-apply review" | - | after the design's last `apply` entry |

**A report over an apply the design was sent back from.** It joins the record of no phase after the send-back. The builder's self-review before the plan's next approval reads it for the findings it carries, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has a carried finding checked.

**The runs.** No phase bounds a run. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) says which runs carry across a send-back and what sets a run back.

#### Restarting Entries

**Starts a major version?** The reassessment starts a new major version under [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version).

**Sent back?** The entry's Reason is a send-back under [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: entry reason]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Entry, Starts a major version?, Sent back? \
**Input Values:**
  - Entry: "reassessment", "entered", "other"

| Entry | Starts a major version? | Sent back? | Restarts the phase |
|---|---|---|---|
| "reassessment" | true | - | yes |
| "reassessment" | false | - | no |
| "entered" | - | true | yes |
| "entered" | - | false | no |
| "other" | - | - | no |

#### A Self-Review That Follows a Round's Change

Use the phase's latest review before the self-review. An intervening self-review is one logged between them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Latest review proposed a change?, Intervening self-review?

| Latest review proposed a change? | Intervening self-review? | Follows the change? |
|---|---|---|
| false | - | false |
| true | true | false |
| true | false | true |
