## Check Evidence

A Check Evidence Record is the account of one required judgment. It lets a reader tell what a check read from what it left out.

Where a check accounts for the judgments it owes is as [`§ Check Evidence § Where a Check Accounts`](#where-a-check-accounts) has it. An audit of the specs holds no assignment. An applied self-review's records stand in its report's `Check Evidence Records` section. A review or a builder's check may refer to a common evidence record without repeating its judgment.

A code audit and an applied self-review each have an assignment. It holds the check's inventory as [`§ Check Evidence § Check Inventory`](#check-inventory) has one fixed, with the fields that section gives an assignment alone, encoded the same way. The script action preparing the assignment saves it beside the report, under the report's name with `.assignment.json` in place of the final extension. It writes the inventory into the report too. The assignment stays with the report. So the script checking the report can find an omitted unit even when all readers omitted it from their returns.

Each judgment identifies its governing method, the places due and each required comparison. Scope membership is a judgment of its own, named `Scope membership`. The completed records refer to the same identifiers.

For an applied self-review and each of its passes, the design script's `--prepare-assignment` takes the judgments from the units [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives the reading, with the pairs a comparing reading owes. For the code audit, its script derives them from the selected scope, source relationships and declared cases. The code audit's coordinator adds to the assignment and the inventory any comparison the reading methods require beyond those the script identified.

An assignment across several readers keeps one inventory. A builder coordinating its own check takes each return in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The coordinator reconciles every return against the inventory, including comparisons spanning assignments. A conflicting return or an open judgment requires further reading.

An audit's report records its completed cases as [`§ Check Evidence § Audit Case Result`](#audit-case-result) has them. Keep each referenced result file beside the report through acceptance.

The evidence record lists unit identifiers in Required Evidence and Examined as JSON arrays. When the method identifies no applicable units, record empty arrays and explain the scope and source used to establish that result. Any unit independently identified for that method remains due.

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

### What a Targeted Code Audit Is Assigned

A targeted code audit's assignment fixes the parts of the change each check reads. It also fixes which changed sources of its assigned checks the auditor must assess. Its script is given the report of a full code audit of the same apply, where one stands settled. The assignment names that report as [`§ Check Evidence § Check Inventory`](#check-inventory) has its Accounted By name one. Whether a reading of a unit is assigned to the targeted run is decided by the questions:
- **Full code audit settled?** Whether a full code audit of the same apply stands settled, its attempt settled as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) gives an attempt its state.
- **File unchanged since?** Whether the unit's file is unchanged since the full audit read it.
- **Against what it replaced?** Whether the reading is of a change against what it replaced.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Full code audit settled?, File unchanged since?, Against what it replaced? \
**Annotations:** Why

| Full code audit settled? | File unchanged since? | Against what it replaced? | The Reading | Why |
|---|---|---|---|---|
| false | - | - | assigned to the targeted run | |
| true | false | - | assigned to the targeted run | |
| true | true | true | assigned to the targeted run | A full audit never reads a change against what it replaced. |
| true | true | false | accounted for by the full audit's report | The full audit judged the file whole. |

The auditor records the additional reading that follows from each comparison in [`§ Check Evidence § Check Inventory`](#check-inventory). Acceptance requires both the original judgments and the additional coverage for the same revision. The saved assignment remains independent of the auditor's answers.

### Where a Check Accounts

Where a check accounts for the judgments it owes is decided by which check it is. A pass of an applied self-review accounts as the self-review does.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The check \
**Input Values:**
  - The check: "an audit of the specs", "the code audit", "an applied self-review", "a self-review before the apply", "a Design, Refactor, Refine pass", "a handed-off judgment", "the adversarial review", "a post-apply review", "the builder's triage of an audit", "a check only the builder makes"

| The check | Accounts In |
|---|---|
| "an audit of the specs" | the answers it keeps, as [`§ Check Evidence § Kept Answer`](#kept-answer) has them |
| "the code audit", "an applied self-review" | a Check Evidence Record for each required judgment, for the revision and scope its report names |
| "a self-review before the apply", "a Design, Refactor, Refine pass", "a handed-off judgment", "the adversarial review", "a post-apply review", "the builder's triage of an audit" | the evidence its report's form asks of it ([`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)) |
| "a check only the builder makes" | a record of [`specs/methodology/working-files/checks-report/builder-check.md § Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#builder-check) |

### Audit Hand-Back

An audit's report goes to the caller's exact repository-relative report path. For a standalone run without a supplied path, choose a fresh Markdown file in the skill's scratch space. Preserve earlier reports and assignments under [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space`](/specs/methodology/working-files/kinds-of-working-file.md#a-skills-scratch-space).

An audit of the specs is handed back with the report its script writes, as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has it written. The code audit is handed back by this section's decision. If its assignment's preparation fails, stop and tell the caller why. Save the report and its evidence at the assigned destination. Run the skill's `--check-report` under [`§ Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](#script-checks). Use the result to decide whether to return the report.
- **Same revision?** Does the assignment still cover the revision being audited?
- **Check passed?** Did the saved report pass the check against its assignment, regardless of findings?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same revision?, Check passed? \
**Annotations:** Why

| Same revision? | Check passed? | Action | Why |
|---|---|---|---|
| false | - | end the attempt and notify the caller. Obtain a fresh assignment for a new run | A report cannot establish coverage of a different revision even when its inventory is complete. |
| true | false | correct the gaps against the original assignment and repeat the check | |
| true | true | confirm hand-back to the caller | |

Tell a standalone user the report path. If work stops before hand-back, report the stop or failure to the caller.

#### A Reader's Answers

A reader of an audit of the specs writes its answers to its answers file, adding to the file as it finishes each file of its share. So what a reader answered before it ran short, stopped or failed is kept. The file is text, one JSON object to a line with lowercase keys. Each line's `kind` key names its kind:

**Reference Key:** Kind \
**Required:** Says

| Kind | Says |
|---|---|
| `satisfied` | every judgment the share holds of one check over one file is satisfied, but for those the line leaves out. The script expands the line to the judgments it covers. So what a reader writes for satisfied judgments does not grow with their number |
| `answer` | one judgment is a finding, or is one the reader cannot close |
| `candidate` | what the reader made of one candidate the script gave |
| `observation` | anything else the reader noticed, a breach it met outside its share among it. It is kept as a review observation |
| `further` | reading is owed beyond the share, reaching what [`§ Check Evidence § Audit Hand-Back § A Reader's Answers § What a Further Line Reaches`](#what-a-further-line-reaches) has it reach |

A line names each judgment and each candidate by the name its share gives it. The keys each kind of line holds beside `kind`:

**Reference Key:** Kind, Key \
**Required:** Required, Holds

| Kind | Key | Required | Holds |
|---|---|---|---|
| `satisfied` | `check` | true | the check |
| `satisfied` | `file` | true | the file, as the share lists the check's judgments under it |
| `satisfied` | `except` | true | an array naming the judgments the line leaves out, empty where it leaves none out |
| `answer` | `judgment` | true | the judgment |
| `answer` | `result` | true | `finding` or `open`. It is `open` where the reader cannot close the judgment |
| `answer` | `basis` | true | for a finding, the Basis [`§ Check Evidence § Kept Answer`](#kept-answer) gives. For an `open` answer, what kept the reader from judging it either way |
| `candidate` | `candidate` | true | the candidate |
| `candidate` | `judgment` | true | the judgment whose finding the candidate is. For a declined candidate, null |
| `candidate` | `reason` | where `judgment` is null | why the candidate is declined |
| `observation` | `place` | true | where the reader noticed it |
| `observation` | `text` | true | what the reader noticed |
| `further` | `check` | true | a check of the share |
| `further` | `judgment` | false | the judgment of that check the reading follows from |
| `further` | `searches` | true | `"all"`, or an array of searches. Each search is an object whose `kind` and `query` keys give the Kind and Query of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). A search is over the current operative files, the only Target its `target` key may give |
| `further` | `reason` | true | why the reading is owed |

The script keeps a `further` line as [`§ Check Evidence § Kept Answer`](#kept-answer) has one kept. The judgments the line reaches are listed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has them listed.

##### An Unanswered Judgment

Whether a reader answered a judgment of its share is decided by the questions:
- **Covered by a line?** Whether a line the script's check accepts covers the judgment: an `answer` line naming it, or a `satisfied` line whose `except` does not.
- **Left open?** Whether the line covering it answers `open`, so the reader could not judge it either way.
- **Candidates answered?** Whether each candidate the share lists for the judgment's file has a `candidate` line. A candidate is a place the script asked the reader to look at. While one has no answer, nothing shows the reader read the file whole, and the script keeps no answer over that file.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Covered by a line?, Left open?, Candidates answered?

| Covered by a line? | Left open? | Candidates answered? | The Judgment |
|---|---|---|---|
| false | - | - | unanswered |
| true | true | - | unanswered |
| true | false | false | unanswered |
| true | false | true | answered |

##### What a Further Line Follows From

A section's comparison is the reading [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule) gives a changed section. A `further` line follows from one or more judgments of the share. Which ones is decided by the questions:
- **Names a judgment?** Whether the line holds a `judgment` key.
- **Section compared?** Whether the share holds a section's comparison of the line's check.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Names a judgment?, Section compared?

| Names a judgment? | Section compared? | Follows From |
|---|---|---|
| true | - | the judgment named |
| false | true | each section's comparison of the line's check in the share |
| false | false | each judgment of the line's check in the share |

##### What a Further Line Reaches

What a `further` line reaches is decided by the questions:
- **Follows a section's comparison?** Whether the judgment it follows from is a section's comparison.
- **Searches.** Whether the line's `searches` is `"all"` or an array.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Follows a section's comparison?, Searches \
**Input Values:**
  - Searches: "all", "an array"

| Follows a section's comparison? | Searches | Reaches |
|---|---|---|
| true | "all" | every passage the share lists as depending on the section |
| true | "an array" | each passage the share lists as depending on the section that holds a match of a search |
| false | "all" | every place the check governs in the run's sub-scopes |
| false | "an array" | each place a search matches in the run's sub-scopes |

#### An Audit's Report

The audit skill's script writes the one report of an audit of the specs as its run ends. It writes the report from the kept answers and the readers' files, and from nothing whoever runs the audit says. The report's parts, each named by the field or the heading the script writes, in the order it writes them:

**Reference Key:** Part \
**Required:** Holds

| Part | Holds |
|---|---|
| Revision, Scope, Base Revision | the fields opening the report: the Revision the run read, as [`§ Check Evidence § Check Inventory`](#check-inventory) gives an audit its Revision, the sub-scopes the run covered and, for a targeted run alone, the Base Revision its change is read from |
| `## Findings` | each judgment of the audit's list whose good answer is a finding, with its Basis, or `none`. A finding stands as [`§ Check Evidence § Kept Answer`](#kept-answer) has differing answers stand. Where readers differed on a finding, its entry says that they did |
| `## Script Checks` | each finding the script's own checks report in the run's sub-scopes, or `none`. Its `### Warnings` holds each warning those checks list there, or `none` |
| `## Candidates Declined` | each candidate a reader declined, with its reason, or `none` |
| `## Review Observations` | each `observation` line of a reader's answers file, held as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has an audit run's report hold a review observation. Its text is the Description, and its place is named in the Rationale |
| `## Unanswered Judgments` | each judgment of the audit's list owed an answer as the run ends, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed. Each is named by its check, its unit and the place read with it. Its fingerprint and the reason no answer passed stand beside it. The reason is that none was written, that the script's check refused its line, or that its reader left it open, given with the reader's Basis. `none` where no judgment is owed an answer |
| `## Measurements` | the count of judgments on the list. Of those, the count answered by the run's readers, the count answered by an answer kept before, the count covered by good answers to other judgments, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment covered, and the count unanswered. These counts add up to the list. The readers the run started, the judgments each answered and left, and each answer the script's check refused, with why. A judgment is counted at each place it stands for |
| `## Case Results` | the script cases the audit owes, as [`§ Check Evidence § Audit Case Result`](#audit-case-result) has them, or `none recorded` where the run holds none |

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
    **Tests:** the evidence in an applied self-review's or a pass's report answers each judgment its independent assignment gives the units it owes. The stamped report keeps for each unit the digest the unit had as the reading read it, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`, `--stamp-settled-report`

  - **Name:** applied-assignment-owes-its-units \
    **Tests:** the independent assignment of an applied self-review or a pass owes the judgments and comparisons of each unit [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives the reading, and of no other unit \
    **Reads:**
      - `spec-of-record`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--prepare-assignment`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--prepare-assignment`

  - **Name:** kept-answer-good-only-on-its-text \
    **Tests:** a kept answer counts for a judgment on the list of an audit of the specs only where it is good, as [`§ Check Evidence § Kept Answer`](#kept-answer) has an answer good \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`, `--join-answers`

  - **Name:** audit-report-accounts-for-every-judgment \
    **Tests:** the report of an audit of the specs accounts for each judgment of the audit's list once, as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has the report written. A judgment whose good kept answer is a finding stands under the report's `## Findings`. A judgment owed an answer as the run ends stands under the report's `## Unanswered Judgments`. Every other judgment is owed no answer, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed, and the report names no such judgment \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** reader-answers-in-their-form \
    **Tests:** each line kept from a reader's answers file is in the form [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers) gives its kind, with each check, file, judgment and candidate it names one of the reader's own share. No line answering a judgment over a file is kept while a candidate of that file is unanswered, and each line refused is reported with why \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

### Check Inventory

A Check Inventory is the list of the judgments a check owes for one revision and scope, fixed before the check's reading starts. A code audit's report and an applied self-review's hold one, under `## Check Inventory`, as a fenced JSON object with its field names in lowercase. The report of an audit of the specs holds none.

In a targeted code audit's assignment, Judgments holds a distinct comparison for each assigned check and changed source. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule) identifies those sources. The assigned identifier pairs the check with the source. It names the edited spans on both sides, with an absent side for an addition or deletion. In that judgment's Basis the auditor explains what changed for each requirement. It also explains why the selected population covers every possible case, or why no additional work is due.

Before examining additional places, record in Impacts the reading [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule) selects. An empty array records that a comparison affects no requirement.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Inventories \
**Reference Key:** Revision, Scope

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Revision | false | true | | text | For an audit, it is the hexadecimal SHA-256 digest of the operative and fixture files in path order. Each file gives its UTF-8 path, then its content. Each of the two is preceded by its length, eight bytes, big-endian. UTF-8 text without a null byte is read with LF endings. For an applied self-review and each of its passes, it is a JSON object keyed by the Spec of Record address of each of its units. Each unit's value is its digest as its assignment was prepared, made as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp § The Digest a Unit Takes`](/specs/methodology/working-files/checks-report/reports-stamp.md#the-digest-a-unit-takes) has one made. A unit no longer standing has null |
| Scope | false | true | | text | JSON array, sorted by name, of what this section's table gives the check |
| Base Revision | false | in a targeted run's assignment only | | text | the revision the run's change is read from, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) has the change read |
| Accounted By | false | in a targeted code run's assignment where a full code audit of the same apply stands settled only | | text | the report of that full code audit, which accounts for the units the assignment leaves it |
| Judgments | false | true | | text | JSON object mapping each prescribed reading's table name to the distinct units and comparisons it requires. Additional judgments use distinct keys |
| Cases | false | in a code audit's independent assignment only | | text | JSON object mapping each judgment to its case identities under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation`](/specs/methodology/skills/authoring-a-skill.md#audit-coverage-reconciliation) |
| Impacts | false | in the report of a targeted code audit with assigned rule comparisons | | text | JSON object keyed by the assigned comparison identifiers, each value an array of [`§ Check Evidence § Check Inventory § Affected Requirement`](#affected-requirement) records |

What an inventory's Scope holds, by the check:

**Reference Key:** Check \
**Required:** Scope Holds

| Check | Scope Holds |
|---|---|
| a full code audit | `code` |
| a targeted code audit | the places of the change the run reads |
| an applied self-review or a pass of one | the files holding the units assigned to it |

#### Affected Requirement

An Affected Requirement is one requirement a changed rule affects, with the reading made for it. It is an element of an Impacts array. It is a JSON object with its field names in lowercase. The code audit's script works out the population again from the check's units or the union of the searches, within the check's assigned scope. The auditor examines each match there, including those that turn out to be inapplicable. An empty result needs a reason in the judgment's Basis. Any missing examination leaves the judgment open.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Affected Requirements \
**Reference Key:** Requirement

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Requirement | true | true | | text | the requirement the changed rule affects |
| Searches | false | true | | text | the population to read. The full population is `"all"`. A bounded one, even with zero matches, is an array of one or more complete searches. Each search is an object whose lowercase keys give the Kind, Query and Target of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). Its Target is the current operative files or, where applicable, the current fixtures. A term uses the default matching. The searches cover the relevant targets in full, which no ranked search does, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has it |
| Examined | false | true | | text | an array of the distinct places read for the requirement. For searches, each is named by the Spec of Record address the search gives the place. For `"all"`, each is named by the check's ordinary unit identifier |

### Audit Case Result

An audit report's `## Case Results` holds a fenced JSON object. Its `revision` is the Revision [`§ Check Evidence § Check Inventory`](#check-inventory) gives an audit. Its `cases` object holds one entry per case identity. Each identity is the object key. Its value holds the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Audit Case Results \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | true | true | | text | the case's identity. For a script case, it is the runner's `classname::name`. For an offline eval, which only a code audit's report holds, it is the identity its declaration gives |
| Status | false | true | | "passed", "failed" | completed outcome on the audited revision or a script pass verified for that revision |
| Evidence | false | true | | text | a filename beside the report. For a script case, it is the original runner result. For an offline eval, it is the graded trial |
| Verification | false | where Evidence is reused from a script pass of an earlier execution | | text | a filename beside the report. It is the proof that the pass may be reused |

A new execution sets pytest's `junit_suite_name` to the execution revision and gives its JUnit XML results as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) has a run give them. The original XML is preserved, its suite name unedited. A script pass of an earlier execution is reused as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Result Reuse`](/specs/methodology/skills/authoring-a-skill.md#test-result-reuse) has a pass reused.

A code audit's offline evals are graded on the audited revision under [`§ Check Evidence § Graded Trial`](#graded-trial).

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

A kept answer is a reader's answer to one judgment of an audit of the specs, kept for later audits to use. The audit skill's script keeps every answer it accepts, a finding as much as a satisfied one. With each it keeps a fingerprint of the text the answer was given on. An audit of the specs owes its readers the judgments on its list that [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has owed an answer, and no others. So an audit that stopped loses nothing. An audit after a fix, or at any later time, answers only the judgments whose text changed since.

**The fingerprint.** A judgment's fingerprint is the hexadecimal SHA-256 digest of its texts, joined in order:
- the unit's text;
- the text read with the unit, as [`§ Check Evidence § Kept Answer § The Text Read With a Unit`](#the-text-read-with-a-unit) gives it;
- the text of the check's method;
- the text of each section the check's row cites in Enforces, in the row's order, each taken with the sections beneath it.

A cited section read as one side of a pair is read as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) has it, with no section beneath it. Each text is UTF-8 with LF endings, preceded by its eight-byte big-endian length. The fingerprint is made from the text and from no path, revision or date. So one answer serves every working copy of the project holding the same text.

**One question at many places.** Judgments with one fingerprint ask one question, since a reader would read the same texts for each of them. So one reader answers it once, for every place it stands for. A finding is reported at each of those places. A satisfied answer closes them all.

**Answers that differ.** No reader's answer is overwritten by another's, whichever share or run either came from. Where two answers to one fingerprint differ, the finding stands. A finding dropped for a satisfied answer would be lost with nobody told. A reader changing its own answers file changes its own answer.

**A new place.** A place newly read with a unit is a new judgment. It leaves the answers of the unit's other judgments good.

**An earlier finding.** A breach whose answer is good still stands. The report holds it as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has a finding held.

**Where the answers are kept.** The kept answers stand in the audit skill's scratch space, which [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space`](/specs/methodology/working-files/kinds-of-working-file.md#a-skills-scratch-space) gives a skill. They stand in the main project's copy of it, which every worktree of the project shares. An answer is kept under its Fingerprint and its Share, so an answer whose text stands in no working copy is never read. In a run the user has made again from the start, each answer given is kept beside those kept before. No kept answer is ever deleted.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Kept Answers \
**Reference Key:** Fingerprint, Share

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Fingerprint | false | true | | text | the fingerprint of the text the answer was given on |
| Share | false | true | | text | the share whose reader gave the answer, by its file's path |
| Judgment | false | true | | text | the check, the unit and, for a pair, the place read with it, each place by its Spec of Record address |
| Result | false | true | | "satisfied", "finding" | the reader's answer: the unit meets the check or breaches it |
| Basis | false | unless Result is "satisfied" | | text | for a finding, the rule broken, the place breaking it and the evidence |
| Further | false | false | none | text | each `further` line its reader wrote following from the judgment, a list, one line's check and searches to an item, as [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers) gives the line |

#### When a Kept Answer Is Good

Whether a run takes a kept answer as good is decided by the questions:
- **Kept before a fresh start?** Whether the user had the run made again from the start, and the answer was kept before that run.
- **Fingerprint matches?** Whether the answer's Fingerprint is the fingerprint of its judgment as the files stand.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kept before a fresh start?, Fingerprint matches?

| Kept before a fresh start? | Fingerprint matches? | Good? |
|---|---|---|
| true | - | false |
| false | true | true |
| false | false | false |

#### The Text Read With a Unit

The text a fingerprint takes in beside the unit's is decided by the kind of judgment. Where that is a unit's text as a revision held it, and the unit's file held no unit of that name then, the text is the whole file's as the revision held it. Where the revision held no such file, the text is empty. A file's text outside its sections is read as the revision held that text, whatever lines it stood on.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The judgment \
**Input Values:**
  - The judgment: "a pair", "a unit read with its earlier text", "a unit read with what its change replaced", "a cited section compared for the passages depending on it", "a fixture read with its tests", "any other"

| The judgment | The Text Read With the Unit |
|---|---|
| "a pair" | the text of the place read with the unit |
| "a unit read with its earlier text", "a unit read with what its change replaced" | that text as the revision held it |
| "a cited section compared for the passages depending on it" | the words `, for the passages depending on it`, a line feed, then the section's earlier text as the revision held it. So this comparison and one of the same section as a check's rule never share a fingerprint |
| "a fixture read with its tests" | the text of every test reading the fixture, in the order of the tests' Spec of Record addresses, joined by line feeds |
| "any other" | empty |
