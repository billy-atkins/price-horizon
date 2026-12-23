## Parts of a Check's Report

A check's report records what a check of a design found and how its findings were settled, what the builder's own work in the check read, searched, traced and asked, and, for research, how each area the cold agent doing it read bears on the design. So nothing a later step, a later round, a review or a session taking the design up fresh needs lies in one agent's context alone, and the design script checks each record against what it works out from the files. This section gives a report's parts, and each part holding records cites the section giving their form. The form reaches every report a design's log entry names. It reaches no audit run's own report, which keeps its own skill's form and folder, and no file a log entry does not name. Whatever its skill's form, an audit run's report holds its review observations under a `## Review Observations` part, `none` where it noticed none, each as a review's report holds a Finding, its Verdict a review observation. So the builder's triage of the run names that report in its Reads, and holds each of its review observations as a Finding of its own, under the key the run's report gives it. A report is one of these, the Report its entry's row of [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)'s kinds table gives:
- a review's report, recording a cold reviewer's check of the design;
- the builder's own report, recording its Design, Refactor, Refine pass, its self-review, or a judgment it handed off to a cold agent;
- the builder's triage of an audit, holding each audit finding it settles.

These tell whose check a report records and which checks read it, never who writes a part, which [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) gives for every kind of report. Each takes its parts from one table and its records from the same record types. A report holds these parts, in this order, each part's Holds citing the rule whose result it holds. A part not required where it holds nothing is left out with its heading, so a round that found nothing passes. A report holds no summary of its counts, since its log entry takes them from it:

**Reference Key:** Part \
**Required:** Heading, Required, Holds

| Part | Heading | Required | Holds |
|---|---|---|---|
| Title | `# Check's Report`, with the fields Design, Entry, Stopped At, Goal Comparison and Frame Comparison as owed | true | Design and Entry identify the report. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) gives its other title fields |
| Reading | `## Reading`, with the fields [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) gives | true | what the check read, each file read fresh as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh) has it, in a review's passes as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) orders them |
| Goal Judgments | `## Goal Judgments`, a record section of Goal Judgments | where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires goal judgments | the wording, both answers and the reason for the directional judgment of every goal, as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has a judgment made |
| Frame Judgments | `## Frame Judgments`, a record section of Frame Judgments | where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires frame judgments | the wording, answer and reason for every case, principle and Frame Outcome, as [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) has a judgment made |
| Findings | `## Findings`, a record section of Findings ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)) | where the check found anything | each finding, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) and the audit's settling in [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) have one reported |
| Searches | `## Searches`, a record section of Searches ([`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search)) | where a search was run | each search the builder or a reviewer ran for its own check, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) has a fact's home sought and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has a tactical fix made at every place its defect stands, and each search a cold agent ran doing research, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research done |
| Read Assessments | `## Read Assessments`, a record section of Read Assessments ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment)) | where research assessed at least one area | each area the cold agent doing the research assessed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research assessed |
| Traces | `## Traces`, a record section of Traces ([`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace)) | where the builder traced a mechanism | each trace, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a mechanism traced and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) has its test asked |
| Check Inventory | `## Check Inventory`, text | for an applied self-review | the revision, scope and independently identified judgments under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Check Evidence Records | `## Check Evidence Records`, a record section of Check Evidence Records | for an applied self-review | judgments made over the applied change under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Builder Checks | `## Builder Checks`, a record section of Builder Checks ([`specs/methodology/working-files/checks-report/builder-check.md § Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#builder-check)) | where the builder made a check of its own | each check only the builder makes, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded |
| Delivery Records | `## Delivery Records`, a record section of Delivery Records | for an applied self-review, a pass proving the fixes aside | where the applied work delivers each goal, step Objective and Frame Outcome of the design, as [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has each recorded |
| Hand-back | `## Hand-back`, text | once the builder takes up a report a cold agent wrote | a fingerprint of each part the cold agent wrote and, for a research report, the content of each verifiable source area at take-up, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has the builder take a report up |
| Script Output | `## Script Output`, text | where the report is a self-review's | the output of the design script's checks the self-review runs for its phase, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) gives them, and, over applied work, the digest of each unit its stamp takes in, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has them written, all written by `--stamp-settled-report` as the report is validated |
| Causes | `## Causes`, a record section of Causes ([`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)) | where the report's Ending is `its own settling` and the round is one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) settles at its causes and a finding it settles, its own or a handed-off judgment's settled with it, takes a mark | the round's causes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has them stated |
| Settlement | `## Settlement`, with the fields [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) gives | once the report is validated | how the check ended, where the report owes the statement, the earlier reports read and the builder's reading at settling, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-the-earlier-reports) and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) have them read before grouping, and how each finding was settled, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) and [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) have it recorded |

**A report not in the form.** A report not in the form keeps the form it was written in, and a check reading the design's earlier reports reads one not in the form as holding no records.

### Script Checks

**Records:**
  - **Name:** report-stamped-only-where-its-checks-pass \
    **Tests:** a settled report is stamped only where every check of it the design script makes passes, the tests of a self-review over applied work run and passing among them, and a report holding a stamp is cleared of it where they no longer pass, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report stamped \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** cold-parts-kept \
    **Tests:** a report a cold agent wrote holds, as it is handed back, no part the builder or the design script writes; and, once the builder takes it up, a Hand-back holding a fingerprint of each part the cold agent wrote, each such part still matching it, the builder's own Searches after a review's Searches aside, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has each hand write only its own parts \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** report-in-its-form \
    **Tests:** each report a check's entry names holds the parts required by its kind, phase and stopping point in their order, with the fields and records their form gives them. An applied self-review's report, a pass proving the fixes aside, holds a Delivery Record naming a place for each goal, step Objective and Frame Outcome of the design. Each judgment of a goal or frame part holds the wording, required answers, reason and comparison basis [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** findings-anchored-in-the-design \
    **Tests:** each Finding whose Verdict is a mark, in a report a check's entry names, names in its Affected Goals, Affected Frame Outcomes or Affected Step Objectives what it bears on, each Name resolved as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) requires, or cites in its Broken Rules the rules it breaks, as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name what it bears on \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** report-laid-out \
    **Tests:** each report a check's entry names is laid out as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) and [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) have a block of fields laid out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** findings-settled-once \
    **Tests:** each Finding of a report a check's entry names is settled by exactly one Settlement \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** audit-observations-carried \
    **Tests:** the settled report check applies during validation before stamping and when checking the triage for entry. Reads names the audit report being settled. While that report stands, it must have a `## Review Observations` part containing `none` or records in a Finding's form. The triage carries every review observation as a Finding with its original key \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** settlements-justified \
    **Tests:** each Settlement of a report a check's entry names holds its two indicators as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) reads them: its Justifying Goals and Justifying Rules as its Required By names them, each goal one the design holds, its Required By naming the goals where its User Decision is `approved under its goal` and naming none where it is `fix approved`, at whatever order it stands. Where its Verdict is a review observation, it holds its Sift and no Fix Authority, unless it departs from its writer's mark on a Finding it settles: then its Fix Authority is the user's, and it holds the User Decision; a kept Sift names in its Kept As, for each Finding it settles, a record of the design's Observations whose Source names that Finding. Where its Verdict is dropped, it holds no Fix Authority. Otherwise it holds its Fix Authority, the user's wherever the report shows the call the user's, with the User Decision it holds \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** orders-follow-their-lineage \
    **Tests:** each Settlement and each Changed Place of a report a check's entry names states the order its lineage gives, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) works it out, each Settles naming findings its change settles, and each Follows naming a place of its own change \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** recorded-judgments-name-eligible-reports \
    **Tests:** on recheck of an entered review, its recorded judgment keys have the order given by [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) and each identifies a distinct eligible report under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** report-keys-name-records \
    **Tests:** each key a report cites names a record a report of the design's current major version holds, each Lands On a Cause or a Settlement, and each Settlement's Carried By names a step the design holds, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** departures-reasoned \
    **Tests:** each Settlement of a report a check's entry names holds its Departure Reason wherever it departs from a finding it settles in Verdict, in Lies In or in Lands On, a verdict its Confirmed By's research confirmed being no departure, and holds a Confirmed By naming a research report wherever it settles a finding its writer marked a design flaw as another verdict on the builder's authority, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) finds a departure and a confirmation \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** searches-cover-their-matches \
    **Tests:** each Search a report holds whose Kind gives every place covers in its Places each place the search it records gives, each place counting as its citation alone, run asking for exact where its Exact is `true` and as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it run: the builder's own as its report is checked, and one a cold agent recorded, research's among them, as its report is handed back and as it is taken up, and by no check after the take-up; each Search in a report of research whose Kind gives every place is one the search can run whose term or passage reduces to some word, and one whose citation names a place and whose paths each hold a file; each Search of the Kind "terms" holds, written or read as its default, the Exact the table of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search) gives its kind of search, a Search being a round's tactical fix's where a Proposed Change that is a tactical fix names it or it is the Search of "current-fixture-files" standing beside one so named, research's where it stands in a report of research, and otherwise the builder's, a reviewer's or another cold agent's own; each Search of the Kind "meaning" holds no more Places than its Ranking Part spans, and `none` only where its Ranking Part is `none`; each Search's Snapshot is in the form of a snapshot code; and each Search's Goals name goals the design holds, or hold `none` alone for research navigation or where the Search is a reviewer's, stands in the report of an audit's triage, or is named by a tactical fix each of whose settled Findings names no goal. Only a research lookup may declare Navigation true. In research it is true exactly when Goals holds `none`. At hand-back and take-up verify each research request against its result under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search). A research search by meaning must give a positive start and count. Its Ranking Part and ordered Places must agree with the returned positions in that window, including an empty result. Reject a search used for evidence with Navigation true \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** reads-assessed \
    **Tests:** each directly assigned place outside the design has a verdict for every assigned goal, with each exact Area and goal appearing once and only within its assignment \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** area-reassessments-name-their-cause \
    **Tests:** each replacement for an exact Area and goal cites a qualifying cause that postdates the earlier judgment for that pair \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** research-covers-its-matches \
    **Tests:** each place outside the design reached for a goal by an evidence search or its current replay has an effective verdict for that question across direct assignments, searches and shares. Each newly reached citer of a changing area has the same coverage for the affected goals. Navigation contributes neither matches requiring assessment nor proof of coverage. A missing or uncertain basis leaves a gap. \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** goals-searched-over-the-sweeps-bound \
    **Tests:** among the research binding a design, read together where [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it read, each goal the design holds is named in the Goals of Searches of the Kind "terms" whose Target is "current-operative-files", or "committed-operative-files" with no Commit, and whose Narrowed To together leave no file of the sweep's bound out, so that every such file is searched for the goal, and in the Goals of Searches of the Kind "meaning" of those Targets whose Narrowed To together leave no file of the sweep's bound out, so that each is ranked over every such file, a Search of the Kind "meaning" counting as searching only the files its Places hold, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has each goal searched, the sweep's bound being the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives over the operative files the last commit holds, or those standing where the project is under no version control, the user's choice read as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it read, a Target logged under an earlier name read as the table of earlier names gives it, no Search run, and a Search logged before a Search held a Kind counting for nothing \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** traces-name-their-paths \
    **Tests:** a self-review's report holds a Trace of each mechanism and path established for that review, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Trace Obligations at Review Time`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#trace-obligations-at-review-time) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** builder-checks-required \
    **Tests:** a self-review's report holds each Builder Check required of it, covering each item it is required for, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** reads-cover-the-misses \
    **Tests:** a self-review's report following a round's change covers in its Reads each place a Miss of the phase names, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** earlier-reports-listed \
    **Tests:** a round's settlement lists in its Earlier Reports each report of the phase's record before the round, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** settling-reads-cover-the-evidence \
    **Tests:** a round's settlement covers each place the Evidence of a Finding whose Verdict is a mark names, by its Settling Reads or by the Area of a Read Assessment in the report of a handed-off judgment the design's log names, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** tactical-fixes-cover-their-searches \
    **Tests:** a Proposed Change that is a tactical fix names a Search whose Kind gives every place, whose Target is "current-operative-files" with no Narrowed To in a report over applied work, a Search of "current-fixture-files" standing beside it where a step's What names a fixture file or a directory holding one, and "working-files" with the design document among its Narrowed To in any other, and covers in its Places each place those Searches found, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** places-in-their-form \
    **Tests:** each value holding places in a report a check's entry names is in the form [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) gives it, and each place it holds resolves as that section has a place resolve. The actions reading the cold agent's parts refuse a place there that does not resolve, as the report is handed back and as it is taken up, since no check after the take-up reads those parts against the files again ([`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part)). The actions reading the builder's parts refuse one in them, as the settlement is checked and as it is stamped. A report cut short is refused for no place it cites \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
