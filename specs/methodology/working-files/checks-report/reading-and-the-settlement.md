## The Reading and the Settlement

A report's Reading holds what the check read, and its Settlement holds how the check ended and what became of its findings. The fields of each stand in the order their tables give.

### The Reading's Fields

Each field of a report's Reading:

**Reference Key:** Reading Field \
**Required:** Reports, Holds

| Reading Field | Reports | Holds |
|---|---|---|
| Design Version | every report | the version of the design the check read, from the design's header as the check began, written at 0.1.0 too, where the header leaves it out |
| Reviewer Readings | a review's | a list of [`specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading`](/specs/methodology/working-files/checks-report/reviewer-reading.md#reviewer-reading) records, one for each reviewer |
| Reads | any but a review's | the places the check read, or `none` where it read nothing |
| Research Scope | a report of research | `initial sweep` for every share of the first sweep, or `focused research`, copied from the brief |
| Assignments | a report of research | each directly assigned Place with its Goals, as the brief gives them, or `none` where the brief assigns a search alone |

Where research was assigned a search alone and the search gave no match, the report keeps the Search and leaves its Read Assessments out.

### The Settlement's Fields

Each field of a report's Settlement:

**Reference Key:** Settlement Field \
**Required:** Reports, Holds

| Settlement Field | Reports | Holds |
|---|---|---|
| Validated | every report, once it is validated | the report's stamp, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it written |
| Ending | each report [`specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed`](/specs/methodology/working-files/checks-report/check-ending.md#ending-statement-owed) has owe the statement, whether or not it holds a Finding. A report written before the statement was owed holds none | `its own settling`, or `decided` or `cut short`, a comma, and what ended the check in words, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) gives the ending |
| Earlier Reports | every report | places, `none` where the round's phase holds no report before it. A report of research handed off while a round is settled names that round's report too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research name it |
| Settling Reads | a review's | places, the builder's reading at settling, `none` where no Finding holds a mark |
| Settlements | each report holding a Finding | a list of [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) records |
