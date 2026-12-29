## The Reading and the Settlement

A report's Reading holds what the check read, and its Settlement holds how the check ended and what became of its findings. The fields of each stand in the order their tables give.

### The Reading's Fields

Each field of a report's Reading:

**Reference Key:** Field \
**Required:** Required, Values, Holds

| Field | Required | Default Value | Values | Holds |
|---|---|---|---|---|
| Design Version | true | | text | the version of the design the check read, as the design's header gave it when the check began. Where the header leaves the version out, the field holds `0.1.0`, the version [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has such a header mean |
| Reviewer Readings | where the report is a review's | | a list of [`specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading`](/specs/methodology/working-files/checks-report/reviewer-reading.md#reviewer-reading) | what each reviewer read, one record to a reviewer |
| Reads | where the report is no review's | | text | the Spec of Record addresses of the places the check read, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written, or `none` where it read nothing. A report of research names here the places it judged. A passage read only in support stands in the Context of the verdict it supports. Such a report holds no folder among its Reads, since a folder is read file by file |
| Research Scope | where the report is one of research | | "initial sweep", "focused research" | the scope the brief gives, written without quotes or backticks. Every share of the first sweep holds `initial sweep` |
| Assignments | where the report is one of research | | a list of [`§ The Reading and the Settlement § Research Assignment`](#research-assignment) | one record per directly assigned place, or `none` for searches alone |

### Research Assignment

A research assignment identifies the reading due at one place. A full reading assigned at a place that already holds a finished answer for the goal is the builder's choice to have it read again, under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands). The script checks the return under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assignments \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the assigned place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) gives it. It may be a folder, or a place holding no text to read |
| Goals | false | true | | text | the distinct goal names for this place, one per item |
| Comparison Only | false | where the builder asks focused research for a comparison alone for any goal | | text | the names of those goals from Goals, one per item |

### The Settlement's Fields

Each field of a report's Settlement:

**Reference Key:** Field \
**Required:** Required, Values, Holds

| Field | Required | Default Value | Values | Holds |
|---|---|---|---|---|
| Validated | once the report is validated | | text | the report's stamp, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it written |
| Ending | where [`specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed`](/specs/methodology/working-files/checks-report/check-ending.md#ending-statement-owed) has the report owe the statement, whether or not it holds a Finding | | text | the ending [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) gives: `its own settling`, `decided` or `cut short`. After `decided` or `cut short` stand a comma and what ended the check, in words |
| Earlier Reports | true | | text | the Spec of Record addresses of the reports the round's phase holds before it, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written, or `none` where it holds none. A report of research handed off while a round is settled names that round's report too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research name it |
| Settling Reads | where the report is a review's | | text | the Spec of Record addresses of the places the builder read at settling, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written, or `none` where no Finding holds a mark |
| Settlements | where the report holds a Finding | | a list of [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) | how each finding was settled |
