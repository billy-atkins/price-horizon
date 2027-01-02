## Who Writes Each Part

A report is written by more than one hand. Each hand writes only its own parts, and no hand changes a record another wrote. The table identifies who writes each part.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kind of report, Part \
**Annotations:** What Each Hand Writes \
**Input Values:**
  - Kind of report: "a review's", "research", "another handed-off judgment's", "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage"

| Kind of report | Part | Written by | What Each Hand Writes |
|---|---|---|---|
| - | "Script Output" | the design script | the whole part, as the report is validated |
| - | "Causes" | the builder | |
| - | "Settlement" | the builder, then the design script | the design script writes the Validated field as the report is validated, and the builder writes the rest |
| - | "Hand-back" | the design script | the whole part, as the builder takes the report up |
| "a review's" | "Searches" | the cold agent, then the builder | the builder adds its own Searches after the cold agent's |
| "a review's" | not("Script Output", "Causes", "Settlement", "Hand-back", "Searches") | the cold agent | |
| "research", "another handed-off judgment's" | not("Script Output", "Causes", "Settlement", "Hand-back") | the cold agent | |
| "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage" | not("Script Output", "Causes", "Settlement", "Hand-back") | the builder | |

The Reading's Design Version is written with the rest of the Reading, by the agent that read the design's header. The builder never writes it at settling, and `--log-entry` never writes it as the entry is appended. Either can come after a set of steers has raised the version.

The design script checks each part while the hand that wrote it holds the report, as [`§ Who Writes Each Part § Which Action Checks a Part`](#which-action-checks-a-part) has each part checked.

**Once a report is taken up.** No check reads a part the cold agent wrote against the design or the files again. The part stands as it was taken up, held only to the fingerprint the take-up wrote of it ([`specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/rule-checks/parts-of-a-checks-report.md#script-checks)). `--check-settled-report` and `--stamp-settled-report` confirm that the part still matches it. A check of the builder's parts reads a cold agent's records for what they hold, as a Settlement names the Findings it settles, and holds those records to nothing.

The builder changes files after the take-up. While settling, it records decisions under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). A fix can write a searched phrase somewhere new. A change to the design can remove a goal, a Frame Outcome or a step Objective a Finding names. So no later change refuses a part that was right as it was taken up, and no taken-up report is left with the builder unable to be settled. A report goes back to its cold agent only as [`§ Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) returns one.

**Research read together.** The research binding the design is still read together after its take-up, at the checks [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § The Research Read Together`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-research-read-together) names. That reading is no check of a research report. It refuses no research report and returns none.

### Which Action Checks a Part

[`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) says what the design script checks of each part. Which of its actions checks a part is decided by which hand wrote the part:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - Written by: [`§ Who Writes Each Part`](#who-writes-each-part)

**Conditions:** Written by \
**Input Values:**
  - Written by: "the cold agent", "the builder", "the design script", "the builder, then the design script", "the cold agent, then the builder"

| Written by | Checked by |
|---|---|
| "the cold agent" | `--check-handed-back`, as the cold agent hands the report back, and `--take-up-report`, which runs that check again as the builder takes the report up |
| "the builder", "the design script", "the builder, then the design script" | `--check-settled-report`, each time it is run, and `--stamp-settled-report` |
| "the cold agent, then the builder" | the actions checking the cold agent's parts, for what the cold agent wrote, and the actions checking the builder's, for what the builder added |

No one hand writes the order of a report's parts, so each of those actions checks it.

Each action checking a cold agent's part reads the part against the design and the files as they then stand.

### The Report's Workflow

A check's report moves from its first writing to its entry in the design's log. The machine says who holds the report in each state, and what moves it on:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| being written | its first hand writes its parts: the cold agent of a review or of a judgment handed off, or the builder of a report it writes alone | true | false |
| handed back | the cold agent's check passed, and the builder has yet to take the report up | false | false |
| with the builder | the builder took the report up, and writes its parts | false | false |
| settled | the report's validation passed, and its stamp is current | false | false |
| unsuccessful | a pass proving the fixes is complete with a flaw found, and its failure receipt stands in place of a stamp | false | false |
| entered | the report's entry is appended | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| being written | handed back | `--check-handed-back` reports no problem | independent author? |
| being written | settled | `--stamp-settled-report` stamps the report | not(independent author?) |
| being written | unsuccessful | `--stamp-settled-report` records the unsuccessful pass | the report is of a pass proving the fixes, and a Settlement of it marks a design flaw or an implementation flaw |
| unsuccessful | entered | `--log-entry` appends the unsuccessful pass | the failure receipt still matches the report and the files the pass read |
| handed back | with the builder | `--take-up-report` reports no problem | none |
| handed back | being written | `--take-up-report` reports a problem | none |
| with the builder | settled | `--stamp-settled-report` stamps the report | none |
| settled | being written | the report, or a file its stamp takes in, changes | not(independent author?) |
| settled | with the builder | the report, or a file its stamp takes in, changes | independent author? |
| settled | entered | `--log-entry` appends the report's entry | the report's stamp is current |
| with the builder | being written | the design script returns the report to its cold agent, clearing every part the builder and the take-up wrote | a part the cold agent wrote no longer matches the fingerprint the take-up wrote of it |

**Taking a report up.** Each action checks the parts [`§ Who Writes Each Part § Which Action Checks a Part`](#which-action-checks-a-part) gives it. `--check-handed-back` refuses any part the cold agent does not write. `--take-up-report`, where its check passes, writes the report's Hand-back. The Hand-back holds a fingerprint of each part the cold agent wrote. For a report of research, it holds too the evidence [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict) has the take-up keep. The builder's own Searches after a review's Searches stand outside the fingerprint. `--stamp-settled-report` stamps the report as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report stamped.

**An unsuccessful pass.** A pass proving the fixes can be complete and still find a design flaw or an implementation flaw. `--stamp-settled-report` then writes no stamp, since the fixes are not proven. It writes a failure receipt beside the report, a hash of the report and of the files the pass read. A later check compares the receipt with both, and so tells that neither has changed since the pass. The pass is then recorded as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) has an unsuccessful pass recorded.

**A report sent back.** The design script returns a report to its cold agent with what the check reports. So the builder never edits or strips a cold part. The cold agent puts the refused part right and hands the report back. `--take-up-report` then reads it as a report newly handed back, so a research share so returned binds once it is taken up again. Where the agent in use cannot continue a report that goes back, its check is run again with the same brief.

**A report refused for the builder's own parts.** The builder takes a refusal of its report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. A report refused for a fault in the builder's own parts stays with the builder. The builder puts right what was refused, and leaves the rest of the report as it stands. So the cold agent's parts stand, and so does each Settlement not refused.

### Facts

**Records:**
  - **Name:** independent author? \
    **Type:** boolean \
    **Means:** whether a cold agent writes part of the report. It stays fixed through rechecks
