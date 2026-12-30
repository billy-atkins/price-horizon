## Parts of a Check's Report

A check's report records what a check of a design found, and how its findings were settled. It records too what the builder read, searched, traced and asked in the check. A report of research distinguishes the comparison of a change from a full assessment. So one agent's context never holds alone what a later step, a later round, a review or a new session needs. The design script checks each record against what it works out from the files.

**The reports the form reaches.** The form reaches every report a design's log entry names, and no other file. Each such report takes its parts from the table keyed by Part and its records from the same record types. The kinds table of [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) gives each entry's Report.

**Reference Key:** Report \
**Required:** Check

| Report | Check |
|---|---|
| review | the cold reviewer's examination of the design |
| builder | a Design, Refactor, Refine pass, a self-review or a judgment handed to a cold agent |
| audit triage | the builder's settlement of the audit findings |

Each kind says whose check a report records and which checks read it. [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) says who writes each part.

**A report written before the form.** It stands as it was written, and each record it holds is read under the form it was written with, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) has a working file read. Where the script can read none of a report's records, a check of the design's earlier reports takes no record from it.

**The counts.** A report holds no summary of its counts, since its log entry takes them from it.

**A part left out.** A part not required where it holds nothing is left out with its heading. So a round that found nothing passes.

A report's parts, in their order, each part's Holds citing the rule whose result it holds:

**Reference Key:** Part \
**Required:** Heading, Required, Holds

| Part | Heading | Required | Holds |
|---|---|---|---|
| Title | `# Check's Report`, with the fields Design, Entry, Stopped At, Goal Comparison and Frame Comparison as owed | true | Design holds the design's Name. Entry names the log entry naming the report, by its kind, a hyphen and its count. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) gives the other fields |
| Reading | `## Reading`, with the fields [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) gives | true | what the check read. Each file is read fresh, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh) has it read. A review's passes read in the order [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives them |
| Goal Judgments | `## Goal Judgments`, a record section of Goal Judgments | where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires goal judgments | the wording, both answers and the reason for the directional judgment of every goal, as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has a judgment made |
| Frame Judgments | `## Frame Judgments`, a record section of Frame Judgments | where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires frame judgments | the wording, answer and reason for every case, principle and Frame Outcome, as [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) has a judgment made |
| Findings | `## Findings`, a record section of Findings ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)) | where the check found anything | each finding. A reviewer reports one as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review) has it reported. It weighs one as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) has it weighed. An audit's triage holds one as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has it held |
| Searches | `## Searches`, a record section of Searches ([`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search)) | where a search was run | each search the builder or a reviewer ran for its own check, and each a cold agent ran doing research. A search seeks a fact's home, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) has one sought. It finds every place a tactical fix's defect stands, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has the fix made. A cold agent makes research's searches as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has them made |
| Change Comparisons | `## Change Comparisons`, a record section of Change Comparisons ([`§ Parts of a Check's Report § Change Comparison`](#change-comparison)) | where the builder asked for a comparison and a cold agent made it | each comparison of the assigned change, including the search for questions the recorded answers omit, under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research) |
| Read Assessments | `## Read Assessments`, a record section of Read Assessments ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment)) | where research assessed at least one area | each area the cold agent doing the research assessed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research assessed |
| Traces | `## Traces`, a record section of Traces ([`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace)) | where whoever made the check traced a mechanism | each trace. A mechanism is traced as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has it traced. Whether the design's goals and frame cover it is asked as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) has it asked |
| Check Inventory | `## Check Inventory`, text | for an applied self-review | the revision, scope and independently identified judgments under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Check Evidence Records | `## Check Evidence Records`, a record section of Check Evidence Records | for an applied self-review | judgments made over the applied change under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Builder Checks | `## Builder Checks`, a record section of Builder Checks ([`specs/methodology/working-files/checks-report/builder-check.md § Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#builder-check)) | where the builder made a check of its own | each check only the builder makes, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded |
| Delivery Records | `## Delivery Records`, a record section of Delivery Records | where [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has the builder write them | where the applied work delivers each goal, step Objective and Frame Outcome of the design, as [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has each recorded |
| Hand-back | `## Hand-back`, text | once the builder takes up a report a cold agent wrote | what the take-up keeps of the report, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it write the part |
| Script Output | `## Script Output`, text | where the report is a self-review's | what the design script's checks gave, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-reviews-script-checks) has the part hold it. Over applied work, it holds the digest of each unit too, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has them written |
| Causes | `## Causes`, a record section of Causes ([`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)) | where [`§ Parts of a Check's Report § When a Report Holds Causes`](#when-a-report-holds-causes) requires them | the round's causes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has them stated |
| Settlement | `## Settlement`, with the fields [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) gives | once the report is validated | how the check ended, where the report owes the statement. The earlier reports are read as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-the-earlier-reports) has them read. The builder reads at settling as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) has it read. Each finding is justified as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has it justified. Its settling is recorded as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has it recorded. Each call is made as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives it. After the plan's approval, a finding is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it settled |

### Change Comparison

A comparison weighs a change against an earlier answer. A cold agent makes one only where the builder asks for it, and records it in the research report's Change Comparisons. Each assignment identifies the question, its goal and the area it concerns. A comparison about discovery covers a goal in the assigned area even where the reader finds no new question. The script gives each assignment a key and binds it to the inputs under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict). A comparison that calls for a reading leaves that reading due under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Change Comparisons \
**Reference Key:** Comparison

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Comparison | true | true | | text | the key of the assignment for this question on this change |
| Goal | false | true | | text | the goal the question concerns |
| Area | false | true | | text | the assigned place, as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) gives a place |
| Source | false | true | | text | the original report, area and goal, the answer reference where one was assigned, and the last verified comparison if any, or `none` for discovery |
| Change | false | true | | text | the identity of the verified change, including both states and the entire set of edits considered together |
| Result | false | true | | "stands", "reread", "first reading", "no reading" | the reading due under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research) |
| Questions | false | when the result calls for a first or fresh reading | | a list of [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#question-for-reading) | the distinct questions the reading must answer, one to a record |
| Interrupted Questions | false | in a report written while a change interrupted an assignment, and in none since | | a list of [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#interrupted-question) | how each earlier question is accounted for on the new inputs |
| Reason | false | true | | text | why the change has this effect on the question or raises no question, with the grounds in the compared inputs |

Discovery covers new questions in old passages as well as new places. The reader distinguishes a new question from another wording of an earlier one. Compare each earlier answer separately under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research). A decision applies to the state examined. The take-up protects the comparison under [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part).

#### Question for Reading

A question sits in one comparison's Questions. Its key within the comparison distinguishes claims even where their goal and area coincide. A reference to one question gives the comparison report's entry, the comparison key and the question key in that order. Each current reference receives one answer. For a new verdict name the reference under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Questions for Reading \
**Reference Key:** Question

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Question | true | true | | text | a distinct key within the comparison |
| Place | false | true | | text | the place of the claim as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) names it |
| Claim | false | true | | text | what the reader must establish about the claim for the goal |

#### Interrupted Question

The script keeps an unfinished assignment and its returns when inputs change. An edit undoes none of it. A comparison not yet returned is the exception, and is asked for again. The questions still open stay open as they were assigned, and a return answers them on the files as they then stand. Interrupted Questions records stand in reports written while a change interrupted an assignment, and are read as they were written. Such a reader resumed under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research). A comparison that was never returned was repeated.

The script supplied the interrupted questions, including returned parts of an incomplete replacement. The reader accounted for each earlier claim once. A completed first answer stood on its own.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Interrupted Questions \
**Reference Key:** Earlier

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Earlier | true | true | | text | the full earlier question reference under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#question-for-reading) or the direct assignment key |
| Current | false | true | | text | the corresponding question keys of this comparison, one per item, or `none` where the question falls away or the original answer stands |
| Retained | false | true | | text | the protected return for Earlier and the one current key it answers, or `none` |
| Reason | false | true | | text | why the current questions cover this claim or why it no longer needs reading. For a retained return, why the changes since that return leave its answer and grounds intact |

##### Retaining a Partial Answer

A report may answer only some of the questions assigned. Each answer it gives stands like any other finished answer, under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands). The questions without one stay due as they were assigned.

A replacement interrupted by a change was judged otherwise, and the reports of one are read as they were written. The script reads them by the rules of this section.

###### Eligibility of a Partial Answer

Retention was decided for each return separately. Support was verified only where the return's own evidence survived every intervening change. Any doubt about the effect counted as a failure to verify.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same question?, Verified support? \
**Default Output:** false

| Same question? | Verified support? | May retain? |
|---|---|---|
| true | true | true |

A question without a retained answer needed a new reading. A checked successor took the place of the interrupted assignment, and its references replaced the earlier demands together. Its protected inputs name the predecessor, its last verified basis and the intervening changes.

### When a Report Holds Causes

Whether a report holds the Causes part is decided by its answers to the questions:
- **Its own settling?** Whether the report's Ending is `its own settling`. A report owing no Ending answers false.
- **Settled at its causes?** Whether the round is one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) settles at its causes.
- **A finding takes a mark?** Whether a finding the round settles takes a mark. The finding may be the round's own, or one of a handed-off judgment settled with it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Its own settling?, Settled at its causes?, A finding takes a mark?

| Its own settling? | Settled at its causes? | A finding takes a mark? | Causes |
|---|---|---|---|
| true | true | true | required |
| true | true | false | none |
| true | false | - | none |
| false | - | - | none |

### An Audit Run's Own Report

An audit report takes the form its skill specifies. Its destination follows [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`](/specs/methodology/working-files/check-evidence.md#audit-hand-back). It holds its review observations under a `## Review Observations` part. Each observation is written as a review's report holds a Finding ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)), its Verdict a review observation. The part holds `none` where the run noticed none.

The triage's Reads identify the completed run's report as the only audit report being settled. Keep that report available until the triage is logged. The triage holds each review observation under its own key with its Verdict still a review observation. Each finding of the run has one Finding of its own in the triage. Its Audit Finding identifies the source within that report. The claim and evidence belong to the source. The builder takes the report in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) and records only the judgment in the triage. Several Findings may share a [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement).

Number the findings of each kind separately in report order, starting at one. For a specification audit, locate each finding in [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report). For a code audit, use the records defined in [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence). Take the Prefix from the row for that source. Append the number in decimal without leading zeros, then `@` and the SHA-256 digest of the run's report in lowercase hexadecimal. Take the UTF-8 text with line endings normalized to LF and final line breaks removed. The check supplies the complete references for missing findings. If the report changes before logging, take in the new report under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) and judge the findings afresh. A later version of the report cannot establish what an earlier triage judged. Even identical entries have different numbers.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Held in \
**Annotations:** Evidence \
**Input Values:**
  - Held in: "the Findings of an audit of the specs", "the Script Checks part of an audit of the specs", "a Check Evidence Record of the code audit, its Result a finding"

| Held in | Prefix | Evidence |
|---|---|---|
| "the Findings of an audit of the specs" | `reader-` | the judgment and its full Basis, including any disagreement |
| "the Script Checks part of an audit of the specs" | `script-` | the location, rule and complete message of the finding, excluding the Warnings subsection |
| "a Check Evidence Record of the code audit, its Result a finding" | `code-` | the judgment with its Basis, evidence examined and the reported breach it supports |

### Script Checks

**Records:**
  - **Name:** report-stamped-only-where-its-checks-pass \
    **Tests:** a settled report is stamped only where it passes every check the design script makes of it. For a self-review over applied work, the tests' run is one of those checks. Where a check fails, a stamp the report holds is cleared, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it cleared \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** cold-parts-kept \
    **Tests:** each part of a report is written by the hand [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) gives it. A report handed back holds no part the builder or the design script writes. A report taken up holds a Hand-back whose fingerprint of each part the cold agent wrote still matches that part. [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) says what the fingerprint leaves out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-in-its-form \
    **Tests:** each report a check's entry names holds, in their order, the parts its kind, phase and stopping point require, with the fields and records their form gives them. The report holds a Delivery Record and a judgment of a goal or a frame part wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has one checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** findings-anchored-in-the-design \
    **Tests:** each Finding whose Verdict is a mark, in a report a check's entry names, names what it bears on, the parts of the design plan or the rules the work breaks, as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name them \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-laid-out \
    **Tests:** each block of fields in a report a check's entry names is laid out as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has a block laid out. Each blank line falls where [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) has one fall \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** findings-settled-once \
    **Tests:** each Finding of a report a check's entry names is settled as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Every Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-every-report) has it settled once \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** audit-observations-carried \
    **Tests:** an audit's triage names in its Reads the audit report it settles. The triage carries every review observation of that report, as [`§ Parts of a Check's Report § An Audit Run's Own Report`](#an-audit-runs-own-report) has the triage hold them. Check both while that section requires the report to remain available \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** audit-findings-carried \
    **Tests:** during the retention period in [`§ Parts of a Check's Report § An Audit Run's Own Report`](#an-audit-runs-own-report), check that each finding in the run has exactly one corresponding Finding in the triage. Each Audit Finding identifies its source as that section requires. The triage supplies no second description or evidence for it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** settlements-justified \
    **Tests:** each Settlement of a report a check's entry names holds the Justifying Goals and the Justifying Rules its Required By names, and each goal is one the design holds, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has them checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** fixes-on-their-authority \
    **Tests:** each Settlement of a report a check's entry names holds the user's Fix Authority wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement § When a Report Shows the Call the User's`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#when-a-report-shows-the-call-the-users) has the call shown to be the user's. Its Fix Authority and its User Decision stand only as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has each stand \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** observations-sifted \
    **Tests:** each Settlement of a review observation, in a report a check's entry names, holds its Sift. Each kept Sift names the records keeping its findings, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has them named \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** orders-follow-their-lineage \
    **Tests:** each Settlement and each Changed Place of a report a check's entry names states the order its lineage gives, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § The Order a Lineage Gives`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-order-a-lineage-gives) works it out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** recorded-judgments-name-eligible-reports \
    **Tests:** the judgment keys an entered review records stand in the order [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) gives them. Each names a distinct report the round could take, as [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) has a round take one \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-keys-name-records \
    **Tests:** each key a report refers to, a Lands On and a Carried By among them, names a record [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Every Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-every-report) lets such a key name \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** departures-reasoned \
    **Tests:** each Settlement of a report a check's entry names holds its Departure Reason and its Confirmed By wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has one checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** searches-cover-their-matches \
    **Tests:** each Search a report holds agrees with what its search gives, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has a Search held. Its fields hold what [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search) has them hold \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** reads-assessed \
    **Tests:** the report fulfills its reading and comparison assignments under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** area-reassessments-name-their-cause \
    **Tests:** each answer has the evidence and attribution its role requires under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** research-covers-its-matches \
    **Tests:** the binding research accounts for all questions due under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § Coverage of Research's Matches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#coverage-of-researchs-matches) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** goals-searched-over-the-sweeps-bound \
    **Tests:** among the research binding a design, each goal the design holds is searched over the sweep's bound by terms, and asked over it by meaning, by the Searches [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Which Searches Count Toward a Goal`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#which-searches-count-toward-a-goal) counts toward the goal \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** traces-name-their-paths \
    **Tests:** a self-review's report holds a Trace of each mechanism and path established for that review, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Trace Obligations at Review Time`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#trace-obligations-at-review-time) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** builder-checks-required \
    **Tests:** a self-review's report holds each Builder Check required of it, covering each item it is required for, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** reads-cover-the-misses \
    **Tests:** a self-review's report following a round's change covers in its Reads each place a Miss of the phase names, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** earlier-reports-listed \
    **Tests:** a round's settlement lists in its Earlier Reports each report of the phase's record before the round, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** settling-reads-cover-the-evidence \
    **Tests:** each place the evidence of a marked Finding names is covered by the round's settling, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Round's Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-rounds-settlement) has it covered \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** tactical-fixes-cover-their-searches \
    **Tests:** each Proposed Change that is a tactical fix names the Searches [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#a-tactical-fixs-searches) requires of it, and covers in its Places each place they found \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** quoted-words-stand-at-their-places \
    **Tests:** each item of a Finding's Quoted Words stands at one of the Places beside it, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Finding's Quoted Words`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-findings-quoted-words) has it found \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** places-in-their-form \
    **Tests:** each value holding places in a report a check's entry names is written as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has one written. Each place in it resolves as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places § Whether a Place Resolves`](/specs/methodology/working-files/value-holding-places.md#whether-a-place-resolves) has it resolve \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
