## Who Writes Each Part

A report is written by more than one hand, each writing only its own parts, and no hand changes a record another wrote. Which hand writes each part of each kind of report:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kind of report, Part \
**Input Values:**
  - Kind of report: "a review's", "research", "another handed-off judgment's", "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage"

| Kind of report | Part | Written by |
|---|---|---|
| - | "Script Output" | the design script, as the report is validated |
| - | "Causes" | the builder |
| - | "Settlement" | the builder, but for its Validated field, which the design script writes as the report is validated |
| - | "Hand-back" | the design script, as the builder takes the report up |
| "a review's" | "Searches" | the cold reviewer, the builder adding its own after the reviewer's |
| "a review's" | not("Script Output", "Causes", "Settlement", "Hand-back", "Searches") | the cold agent |
| "research", "another handed-off judgment's" | not("Script Output", "Causes", "Settlement", "Hand-back") | the cold agent |
| "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage" | not("Script Output", "Causes", "Settlement", "Hand-back") | the builder |

The Reading's Design Version is written by the agent that read the design's header, with the rest of the Reading, never by the builder at settling nor by `--log-entry` as the entry is appended, since either can come after a set of steers has raised the version.

The design script checks each part while the hand that wrote it holds the report, as [`§ Who Writes Each Part § Which Action Checks a Part`](#which-action-checks-a-part) has each part checked.

Once the builder takes a report up, no check reads a part its cold agent wrote against the design or the files again. The part stands as it was taken up, held only to the fingerprint the take-up wrote of it ([`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)), which `--check-settled-report` and `--stamp-settled-report` confirm. A check of the builder's parts reads a cold agent's records for what they hold, as a Settlement names the Findings it settles, and holds those records to nothing. The builder changes files after the take-up, the design document while settling among them. A fix can write a searched phrase somewhere new, and a change to the design can remove a goal, a Frame Outcome or a step Objective a Finding names. So no later change refuses a part that was right as it was taken up, no taken-up report is left with the builder unable to be settled, and a report goes back to its cold agent only as [`§ Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) returns one.

The research binding the design is still read together as a report is validated, the report of each entry [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) names. That reading is no check of a research report: it refuses no research report and returns none.

### Which Action Checks a Part

Which action of the design script checks a part of a report turns on whose part it is. What it checks of a report is [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks)'s to say:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Written by \
**Input Values:**
  - Written by: "a cold agent", "the builder", "no one hand"

| Written by | Checked by |
|---|---|
| "a cold agent" | `--check-handed-back`, as the cold agent hands the report back, and `--take-up-report`, which runs that check again as the builder takes the report up |
| "the builder" | `--check-settled-report`, each time it is run, and `--stamp-settled-report`, which runs that check before it stamps |
| "no one hand" | each of those actions |

The part no one hand wrote is the order of a report's parts. In a report the builder writes alone, every other part is the builder's. In a report a cold agent wrote, the builder's parts are the Causes, the Settlement and, in a review's report, each Search the builder adds after the reviewer's. The two actions checking a cold agent's part each read it against the design and the files as they then stand: its form and its layout, the form of each value holding places, each key it cites, each part of the design a Finding names, each place its Reads hold and each cause it names for assessing an area again where the report holds Read Assessments, and each Search it recorded, read as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has a cold agent's Search read at each.

### The Report's Workflow

The fact independent author? holds when a cold agent writes part of the report. It stays fixed through rechecks.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| being written | its first hand writes its parts: the cold agent of a review or of a judgment handed off, or the builder of a report it writes alone | true | false |
| handed back | the cold agent's check passed, and the builder has yet to take the report up | false | false |
| with the builder | the builder took the report up, and writes its parts | false | false |
| settled | the report's validation passed, and its stamp is current | false | false |
| unsuccessful | a completed pass proving fixes has a counted finding and a verified failure receipt, without approval | false | false |
| entered | the report's entry is appended | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| being written | handed back | `--check-handed-back` reports no problem | independent author? |
| being written | settled | `--stamp-settled-report` stamps the report | not(independent author?) |
| being written | unsuccessful | `--stamp-settled-report` records the unsuccessful pass | a pass proving fixes has a counted finding |
| unsuccessful | entered | `--log-entry` appends the unsuccessful pass | the failure receipt matches the report and inputs |
| handed back | with the builder | `--take-up-report` reports no problem | none |
| handed back | being written | `--take-up-report` reports a problem | none |
| with the builder | settled | `--stamp-settled-report` stamps the report | none |
| settled | being written | the report, or a file its stamp takes in, changes | not(independent author?) |
| settled | with the builder | the report, or a file its stamp takes in, changes | independent author? |
| settled | entered | `--log-entry` appends the report's entry | the report's stamp is current |
| with the builder | being written | the design script returns the report to its cold agent, clearing every part the builder and the take-up wrote | a part the cold agent wrote no longer matches the fingerprint the take-up wrote of it |

Each action checks the parts [`§ Who Writes Each Part`](#who-writes-each-part) gives it. `--check-handed-back` holds the cold agent's parts to everything the design script checks of them, and refuses any other part the report holds. `--take-up-report` runs that check again and, where it passes, writes the report's Hand-back part, a fingerprint of each part the cold agent wrote. `--check-settled-report` holds the builder's parts to everything the design script checks of them, a report the builder writes alone in every part. It confirms that each part the cold agent wrote still matches its fingerprint, the builder's own Searches after a review's Searches aside, and checks nothing else of such a part. `--stamp-settled-report` makes each check `--check-settled-report` makes and stamps the report where they pass, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report stamped.

A report goes back to its cold agent as [`§ Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) moves it, with what the check reports. So the builder never edits or strips a cold part. The builder takes a refusal of its report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. A report refused for a fault in the builder's own parts stays with the builder, who leaves the cold parts and the settlement as they stand and puts the builder's own parts right. Where the agent in use cannot continue a report that goes back, its check is run again with the same brief. The cold agent puts the refused part right and hands the report back, and `--take-up-report` reads it as a report newly handed back, so a research share so returned binds once it is taken up again.
