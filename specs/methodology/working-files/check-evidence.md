## Check Evidence

An audit of the specs accounts for its judgments by the answers it keeps, as [`§ Check Evidence § Kept Answer`](#kept-answer) has them. It holds no assignment and no Check Evidence Record. [`§ Check Evidence § Check Inventory`](#check-inventory) says what it takes of an inventory, and its report records its cases as [`§ Check Evidence § Case Results`](#case-results) has them.

The applied self-review and the code audit account for each required judgment in a record, for the revision and scope the report names. The applied self-review carries the common records in a Check Evidence Records section. A pre-apply review keeps the evidence its report's form asks of it. The builder keeps its own checks as [`specs/methodology/working-files/checks-report/builder-check.md § Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#builder-check) has them. Either may refer to a common evidence record without repeating its judgment.

Before an applied self-review's or a code audit's reading, its coordinator records the revision, scope and required judgments in the report's Check Inventory. Each judgment identifies its governing method, the places due and each required comparison. The completed records refer to the same identifiers. An assignment across several readers keeps one inventory. A builder coordinating its own check takes each return in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The coordinator reconciles every return against the inventory, including comparisons spanning assignments. A conflicting return or an open judgment requires further reading.

For an applied self-review and each of its passes, the design script's `--prepare-assignment` prepares the assignment from the units [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives the reading, with the pairs a comparing reading owes. The builder records the required judgments for those units and comparisons as [`§ Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](#script-checks) has it. For the code audit, its script derives the initial assignment from the selected scope, source relationships and declared cases. Its coordinator adds any comparisons the reading methods require beyond those identified by the script.

Before a code audit or an applied self-review starts, save its assignment beside the report. Replace the report's final extension with `.assignment.json`. The file holds the same revision, scope and judgments as the planned inventory. Give scope membership its own judgment named `Scope membership`. Keep the assignment with the report so the checker can identify an omitted unit even when all readers omitted it from their returns.

Encode the assignment and the report's inventory under [`§ Check Evidence § Check Inventory`](#check-inventory). The audit report records completed cases under [`§ Check Evidence § Case Results`](#case-results). Keep each referenced result file beside the report through acceptance.

The evidence record lists unit identifiers in Required Evidence and Examined as JSON arrays. When the method identifies no applicable units, record empty arrays and explain the scope and source used to establish that result. Any unit independently identified for that method remains due.

For a targeted code audit, the assignment fixes the parts of the change each check reads. It also fixes which changed sources of its assigned checks the auditor must assess. Where a full code audit of the same apply stands settled, the script is given that audit's report. A file unchanged since the full audit read it was judged whole by that audit. So the assignment names the full audit's report as accounting for the units of each such file. Of those units it assigns the targeted run only each reading of a change against what it replaced, which a full audit never makes. A unit of any other file is assigned as it is where no full audit stands. The auditor records the additional reading that follows from each comparison in [`§ Check Evidence § Check Inventory`](#check-inventory). Acceptance requires both the original judgments and the additional coverage for the same revision. The saved assignment remains independent of the auditor's answers.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Evidence Records \
**Reference Key:** Judgment

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Judgment | true | true | | text | the applicable check and unit, including any relationship across units the method requires |
| Required By | false | true | | text | the rule and scope that make this judgment due |
| Required Evidence | false | true | | text | the individual places and comparisons due for this judgment, identified from the applicable method and scope |
| Examined | false | true | | text | the required places examined and the comparisons made, identified on the same basis, or none |
| Result | false | true | | "satisfied", "finding", "open" | the disposition of the required judgment |
| Basis | false | true | | text | the evidence supporting the judgment, or what still needs examination or decision |

### Audit Hand-Back

An audit's report goes to the caller's exact repository-relative report path. For a standalone run without a supplied path, choose a fresh Markdown file in the skill's scratch space. Preserve earlier reports and assignments under [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file).

An audit of the specs is handed back with the report its script writes, as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has it written. The code audit is handed back by this section's decision. If its assignment's preparation fails, stop and tell the caller why. Save the report and its evidence at the assigned destination. Run the skill's `--check-report` under [`§ Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](#script-checks). Use the result to decide whether to return the report.
- **Same revision?** Does the assignment still cover the revision being audited?
- **Check passed?** Did the saved report pass the check against its assignment, regardless of findings?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same revision?, Check passed? \
**Why:** A report cannot establish coverage of a different revision even when its inventory is complete.

| Same revision? | Check passed? | Action |
|---|---|---|
| false | - | end the attempt and notify the caller. Obtain a fresh assignment for a new run |
| true | false | correct the gaps against the original assignment and repeat the check |
| true | true | confirm hand-back to the caller |

Tell a standalone user the report path. If work stops before hand-back, report the stop or failure to the caller.

#### A Reader's Answers

A reader of an audit of the specs writes its answers to its answers file, adding to the file as it finishes each file of its share. So what a reader answered before it ran short, stopped or failed is kept. The file is text, one JSON object to a line with lowercase keys. Each line's `kind` key names its kind:

**Reference Key:** Kind \
**Required:** Keys, Holds

| Kind | Keys | Holds |
|---|---|---|
| `satisfied` | `check`, `file`, `except` | one line for a check over a file of the share, the file the share lists its judgments under: the line says every judgment of that check over that file in the share is satisfied. Its `except` is an array naming the judgments the line leaves out, empty where it leaves none out. The script expands the line to the judgments it covers, so what a reader writes for satisfied judgments does not grow with their number |
| `answer` | `judgment`, `result`, `basis` | a finding, or a judgment the reader cannot close: its `judgment` is the name the share gives the judgment, and its `result` is `finding` or `open`. For a finding, its `basis` is the Basis [`§ Check Evidence § Kept Answer`](#kept-answer) gives. For an `open` answer, its `basis` says what kept the reader from judging it either way |
| `candidate` | `candidate`, `judgment`, `reason` | a candidate the script gave, by the name the share gives it, answered: the judgment whose finding it is, by the name the share gives it, or null with the reason it is declined |
| `observation` | `place`, `text` | anything else the reader noticed, a breach it met outside its share among it, kept as a review observation |
| `further` | `check`, `searches`, `reason` | reading the reader says is owed beyond its share. Its `check` names a check of the share. The line may also hold a `judgment` key naming the judgment the reading follows from, by the name the share gives it. A line holding no `judgment` key follows from each section's comparison of its check in the share. Where the share holds no such comparison of that check, the line follows from each judgment of its check there. A section's comparison is the reading [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule) gives a changed section. Its `searches` is `"all"` or an array of searches. For a section's comparison, `"all"` reaches every passage the share lists as depending on the section. A search reaches, of those passages, each one a match of the search lies in. For any other judgment, `"all"` reaches every place the check governs in the run's sub-scopes. A search reaches each place it matches there. Each search is an object whose `kind` and `query` keys give the Kind and Query of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). A search is over the current operative files, the only Target its `target` key may give. Its `reason` says why the reading is owed |

A judgment an `except` names and no `answer` line answers is unanswered. So is one a reader answers `open`: the reader could not judge it either way, and its Basis goes into the report with it. So is a judgment of the share that no line reaches, and one whose line the script's check refuses. So is every judgment over a file while a candidate the share lists for that file has no `candidate` line: the script keeps no answer over that file. A candidate is a place the script asked the reader to look at. While one has no answer, nothing shows the reader read the file whole. The script keeps a `further` line as [`§ Check Evidence § Kept Answer`](#kept-answer) has one kept. The judgments the line names are listed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has them listed.

#### An Audit's Report

The audit skill's script writes the one report of an audit of the specs as its run ends. It writes the report from the kept answers and the readers' files, and from nothing whoever runs the audit says. The report's parts, each named by the field or the heading the script writes, in the order it writes them:

**Reference Key:** Part \
**Required:** Holds

| Part | Holds |
|---|---|
| Revision, Scope, Base Revision | the fields opening the report: the Revision the run read, as [`§ Check Evidence § Check Inventory`](#check-inventory) gives an audit its Revision, the sub-scopes the run covered and, for a targeted run alone, the Base Revision its change is read from |
| `## Findings` | each judgment of the audit's list whose good answer is a finding, with its Basis, or `none` |
| `## Script Checks` | each finding the script's own checks report in the run's sub-scopes, or `none`. Its `### Warnings` holds each warning those checks list there, or `none` |
| `## Candidates Declined` | each candidate a reader declined, with its reason, or `none` |
| `## Review Observations` | each `observation` line of a reader's answers file, held as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has an audit run's report hold a review observation. Its text is the Description, and its place is named in the Rationale |
| `## Unanswered Judgments` | each judgment of the audit's list owed an answer as the run ends, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed, named by its check, its unit and the place read with it, with its fingerprint and why no answer passed. The reason is that none was written, that the script's check refused its line, or that its reader left it open, given with the reader's Basis. `none` where no judgment is owed an answer |
| `## Measurements` | the count of judgments on the list, the readers the run started, the judgments each answered and left, and each answer the script's check refused, with why |
| `## Case Results` | the script cases the audit owes, as [`§ Check Evidence § Case Results`](#case-results) has them, or `none recorded` where the run holds none |

What follows a report naming unanswered judgments is the user's to choose, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has the choice.

### Script Checks

**Records:**
  - **Name:** audit-report-matches-assignment \
    **Tests:** the code audit's saved report supplies the required evidence for its independent assignment at the selected scope and revision, including the declared Examined identifiers for each judgment \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) `--check-report`

  - **Name:** applied-evidence-holds-its-units \
    **Tests:** as an applied self-review's or a pass's report is checked and stamped, its evidence answers each judgment its independent assignment gives the units it owes, and the stamped report keeps for each unit the digest it had as the reading read it, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it, so a change made since the reading read a unit, its own settling's fix or an edit, is the next reading's \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`, `--stamp-settled-report`

  - **Name:** applied-assignment-owes-its-units \
    **Tests:** the independent assignment of an applied self-review, and of each of its passes, owes the judgments and comparisons of the units of its reading's work and of no other unit, the work and its units as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives them \
    **Reads:**
      - `spec-of-record`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--prepare-assignment`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--prepare-assignment`

  - **Name:** kept-answer-good-only-on-its-text \
    **Tests:** as an audit of the specs is packed, a kept answer counts for a judgment on its list only where it is good, as [`§ Check Evidence § Kept Answer`](#kept-answer) has an answer good \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`

  - **Name:** audit-report-accounts-for-every-judgment \
    **Tests:** the report of an audit of the specs accounts for each judgment of the audit's list once, as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has the report written. A judgment whose good kept answer is a finding stands among the report's Findings. A judgment owed an answer as the run ends stands among the report's Unanswered Judgments. Every other judgment is owed no answer, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed, and the report names no such judgment \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** reader-answers-in-their-form \
    **Tests:** as a reader's answers file is taken in, a line is kept only where it is in the form [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers) gives. The line is one JSON object of a kind that section gives and holds that kind's keys. It names a check, a file, a judgment or a candidate of the reader's own share. An `answer` line holds a Basis. No line answering a judgment over a file is kept while a candidate the share lists for that file has no `candidate` line. Each line refused is reported with why \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

### Check Inventory

The report's `## Check Inventory` holds a fenced JSON object. Encode the field names in lowercase. An applied self-review's report and a code audit's hold one. The report of an audit of the specs holds none, and takes from this section only the Revision its case results name.

In a targeted code audit's assignment, Judgments includes a distinct comparison for each assigned check and changed source identified under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule). The assigned identifier pairs the check with the source and identifies the edited spans on both sides, with an absent side for an addition or deletion. The auditor explains in that judgment's Basis what changed for each obligation and why the selected population covers every possible case or why no additional work is due.

Before examining additional places, record in Impacts the reading selected under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule). Give each comparison one entry. An empty array records no affected obligation. Give each affected obligation one element naming it in `requirement`. Encode the full population as `"all"` in `searches`. Encode a bounded population, even one with zero matches, as an array in `searches` holding one or more complete searches, each giving the Kind, Query and Target of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). Use the current operative files and, where applicable, current fixtures. Give each search as an object with lowercase keys. Use the default matching for a term. Cover the relevant targets in full. A ranked result cannot establish coverage.

Within each element, `examined` lists the distinct places read for that requirement, using the search's place citations or, for `"all"`, the check's ordinary unit identifiers. The checker reproduces the population from the check's units or the union of the searches. Restrict the results to that check's assigned scope. Examine each remaining match, including those that turn out to be inapplicable. An empty result needs a reason in Basis. Any missing examination leaves the judgment open.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Inventories \
**Reference Key:** Revision, Scope

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Revision | false | true | | text | For an audit, the hexadecimal SHA-256 digest of the operative and fixture files in path order, each UTF-8 path and its content preceded by their respective eight-byte big-endian lengths, UTF-8 text without a null byte using LF endings. For an applied self-review and each of its passes, a JSON object keyed by each of its units' citations. Each unit's value is its digest as its assignment was prepared: the first sixteen hexadecimal digits of the SHA-256 of its text. A unit no longer standing has null |
| Scope | false | true | | text | JSON array holding `code` for a full code audit, the places of the change a targeted run reads, or the files holding the units assigned to an applied self-review or pass, sorted by name |
| Base Revision | false | in a targeted run's assignment only | | text | the revision the run's change is read from, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) has the change read |
| Accounted By | false | in a targeted code run's assignment where a full code audit of the same apply stands settled only | | text | the report of that full code audit, which accounts for the units the assignment leaves it |
| Judgments | false | true | | text | JSON object mapping each prescribed reading's table name to the distinct units and comparisons it requires. Additional judgments use distinct keys |
| Cases | false | in a code audit's independent assignment only | | text | JSON object mapping each judgment to its case identities under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation`](/specs/methodology/skills/authoring-a-skill.md#audit-coverage-reconciliation) |
| Impacts | false | in the report of a targeted code audit with assigned rule comparisons | | text | JSON object keyed by the assigned comparison identifiers, with the affected requirements, searches and places examined as this section specifies |

### Case Results

An audit report's `## Case Results` holds a fenced JSON object. Its `revision` is the Revision [`§ Check Evidence § Check Inventory`](#check-inventory) gives an audit. Its `cases` object holds one entry per case identity. Each identity is the object key. Its value holds the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Audit Case Results \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | true | true | | text | the runner's `classname::name` for a script case or, in a code audit's report, the declared identity for an offline eval |
| Status | false | true | | "passed", "failed" | completed outcome on the audited revision or a script pass verified for that revision |
| Evidence | false | true | | text | filename beside the report of the original runner result or, in a code audit's report, of the graded trial |
| Verification | false | false | none | text | filename beside the report of the proof required for a reused script pass |

A new execution sets pytest's `junit_suite_name` to the execution revision and gives its JUnit XML results as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) has a run give them. The original XML is preserved, its suite name unedited. A script pass of an earlier execution is reused as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Result Reuse`](/specs/methodology/skills/authoring-a-skill.md#test-result-reuse) has a pass reused, and Verification names its proof.

A code audit's assignment, inventory and report must agree on the audited revision and scope, and a stale assignment requires a new one. A code audit's offline evals are graded on the audited revision under [`§ Check Evidence § Graded Trial`](#graded-trial).

### Graded Trial

A code audit grades each offline eval it runs in a trial file. The trial file identifies its `revision`. Its `cases` object holds each grade under its identity, with the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Graded Trials \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | true | true | | text | stable identity from the offline eval declaration |
| Status | false | true | | "passed", "failed" | grade on the audited revision |
| Basis | false | true | | text | the observed evidence supporting the grade under the case's criteria |

### Kept Answer

An answer is good for as long as the text it was given on is unchanged. The audit skill's script keeps every answer it accepts to a judgment of an audit of the specs, a finding as much as a satisfied one, with a fingerprint of that text. An audit of the specs owes its readers the judgments on its list that [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has owed an answer, and no others. So an audit that stopped loses nothing, an audit after a fix answers only the judgments whose text the fix changed, and a later audit only those whose text changed since.

**The fingerprint.** A judgment's fingerprint is the hexadecimal SHA-256 digest of its texts, joined in order:
- the unit's text;
- the text read with the unit. For a pair, it is the text of the place read with the unit. For a unit read with its earlier text or with what its change replaced, it is that text as the revision held it. For any other judgment, it is empty;
- the text of the check's method;
- the text of each section the check's row cites in Enforces, in the row's order, each taken with the sections beneath it.

A cited section read as one side of a pair is its own text, with no section beneath it. Each text is UTF-8 with LF endings, preceded by its eight-byte big-endian length. The fingerprint is made from the text and from no path, revision or date. So an answer is good in every working copy of the project holding the same text.

**A good answer.** A kept answer is good where its Fingerprint is the fingerprint of its judgment as the files stand. A place newly read with a unit is a new judgment. It leaves the answers of the unit's other judgments good.

**An earlier finding.** A breach whose answer is good still stands. The report holds it as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has a finding held.

**Where the answers are kept.** The kept answers stand in the audit skill's scratch space, which [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) gives a skill. They stand in the main project's copy of it, which every worktree of the project shares. An answer is kept under its Fingerprint, so a newer answer given on the same text replaces it, and an answer whose text stands in no working copy is never read. Where the user has an audit run again from the start, that run takes no kept answer as good, and each answer it is given replaces the one kept.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Kept Answers \
**Reference Key:** Fingerprint

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Fingerprint | true | true | | text | the fingerprint of the text the answer was given on |
| Judgment | false | true | | text | the check, the unit and, for a pair, the place read with it, each place by its citation |
| Result | false | true | | "satisfied", "finding" | the reader's answer: the unit meets the check or breaches it |
| Basis | false | unless Result is "satisfied" | | text | for a finding, the rule broken, the place breaking it and the evidence |
| Further | false | false | none | text | each `further` line its reader wrote following from the judgment, a list, one line's check and searches to an item, as [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers) gives the line |