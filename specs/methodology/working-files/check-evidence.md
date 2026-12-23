## Check Evidence

A record accounts for one required judgment for the revision and scope named by the report. The inventory supplies the required judgments before results are reconciled. The applied self-review carries the common records in a Check Evidence Records section. A pre-apply review has its own existing evidence requirements. The builder keeps its own checks under Builder Checks. A common evidence record can be referenced from that report without duplicating the judgment.

Before the reading, its coordinator records the revision, scope and required judgments in the report's Check Inventory. Each judgment identifies its governing method, the places due and each required comparison. The completed records refer to the same identifiers. An assignment across several readers keeps one inventory. A builder coordinating its own check takes each return in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The coordinator reconciles every return against it, including comparisons spanning assignments. A conflicting return or an open judgment requires further reading.

For an applied self-review and each of its passes, the design script's `--prepare-assignment` prepares the assignment from the units [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives the reading, with the pairs a comparing reading owes. The builder records the required judgments for those units and comparisons as [`§ Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](#script-checks) has it. For an audit, the audit script derives the initial assignment from the selected scope, source relationships and declared cases. Its coordinator adds any comparisons the reading methods require beyond those identified by the script.

Before an audit or applied self-review starts, save its assignment beside the report. Replace the report’s final extension with `.assignment.json`. The file holds the same revision, scope and judgments as the planned inventory. Give scope membership its own judgment named `Scope membership`. Keep the assignment with the report so the checker can identify an omitted unit even when all readers omitted it from their returns.

Encode the assignment and the report’s inventory under [`§ Check Evidence § Check Inventory`](#check-inventory). The audit report records completed cases under [`§ Check Evidence § Case Results`](#case-results). Keep each referenced result file beside the report through acceptance.

The evidence record lists unit identifiers in Required Evidence and Examined as JSON arrays. When the method identifies no applicable units, record empty arrays and explain the scope and source used to establish that result. Any unit independently identified for that method remains due.

For a targeted audit, the assignment fixes which changed sources of its assigned checks the auditor must assess. The auditor records the additional reading that follows from each comparison in [`§ Check Evidence § Check Inventory`](#check-inventory). Acceptance requires both the original judgments and the additional coverage for the same revision. The saved assignment remains independent of the auditor's answers.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Evidence Records \
**Reference Key:** Judgment

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Judgment | true | true | | text | the applicable check and unit, including any relationship across units the method requires |
| Required By | false | true | | text | the rule and scope that make this judgment due |
| Required Evidence | false | true | | text | the individual places and comparisons due for this judgment, identified from the applicable method and scope |
| Examined | false | true | | text | the required places actually examined and comparisons actually made, identified on the same basis, or none |
| Result | false | true | | "satisfied", "finding", "open" | the disposition of the required judgment |
| Basis | false | true | | text | the evidence supporting the judgment, or what still needs examination or decision |

### Audit Hand-Back

The auditor uses the caller's exact repository-relative report path. For a standalone run without a supplied path, choose a fresh Markdown file in the skill's scratch space. Preserve earlier reports and assignments under [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file).

If assignment preparation fails, stop and tell the caller why. Save the report and its evidence at the assigned destination. Run the skill's `--check-report` under [`§ Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](#script-checks). Use the result to decide whether to return the report.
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

### Script Checks

**Records:**
  - **Name:** audit-report-matches-assignment \
    **Tests:** the saved audit report supplies the required evidence for its independent assignment at the selected scope and revision, including the declared Examined identifiers for each judgment \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-report`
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

### Check Inventory

The report’s `## Check Inventory` holds a fenced JSON object. Encode the field names in lowercase.

In a targeted assignment, Judgments includes a distinct comparison for each assigned check and changed source identified under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule). The assigned identifier pairs the check with the source and identifies the edited spans on both sides, with an absent side for an addition or deletion. The auditor explains in that judgment's Basis what changed for each obligation and why the selected population covers every possible case or why no additional work is due.

Before examining additional places, record in Impacts the reading selected under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](/specs/methodology/design-workflow/design-refactor-refine.md#additional-reading-for-a-changed-rule). Give each comparison one entry. An empty array records no affected obligation. Give each affected obligation one element naming it in `requirement`. Encode the full population as `"all"` in `searches`. Encode a bounded population, even one with zero matches, as an array in `searches` holding one or more complete searches, each giving the Kind, Query and Target of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). Use the current operative files and, where applicable, current fixtures. Give each search as an object with lowercase keys. Use the default matching for a term. Cover the relevant targets in full. A ranked result cannot establish coverage.

Within each element, `examined` lists the distinct places read for that requirement, using the search's place citations or, for `"all"`, the check's ordinary unit identifiers. The checker reproduces the population from the check's units or the union of the searches. Restrict the results to that check's assigned scope. Examine each remaining match, including those that turn out to be inapplicable. An empty result needs a reason in Basis. Any missing examination leaves the judgment open.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Inventories \
**Reference Key:** Revision, Scope

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Revision | false | true | | text | For an audit, the hexadecimal SHA-256 digest of the operative and fixture files in path order, including the follow-up file when the reading covers it, each UTF-8 path and its content preceded by their respective eight-byte big-endian lengths, UTF-8 text without a null byte using LF endings. For an applied self-review and each of its passes, a JSON object keyed by each of its units' citations. Each unit's value is its digest as its assignment was prepared: the first sixteen hexadecimal digits of the SHA-256 of its text. A unit no longer standing has null |
| Scope | false | true | | text | JSON array of the selected sub-scopes of a full audit, the places of the change a targeted run reads, or the files holding the units assigned to an applied self-review or pass, sorted by name. A full specification audit started without sub-scopes includes `working-files` |
| Base Revision | false | in a targeted run's assignment only | | text | the revision the run's change is read from, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has the change read: the last commit's id for a design's first run, and the Revision a design's last targeted run read for each later run |
| Judgments | false | true | | text | JSON object mapping each prescribed reading’s table name to the distinct units and comparisons it requires. Additional judgments use distinct keys |
| Cases | false | in an audit’s independent assignment only | | text | JSON object mapping each judgment to its case identities under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation`](/specs/methodology/skills/authoring-a-skill.md#audit-coverage-reconciliation) |
| Impacts | false | in the report of a targeted audit with assigned rule comparisons | | text | JSON object keyed by the assigned comparison identifiers, with the affected requirements, searches and places examined as this section specifies |

### Case Results

The audit report’s `## Case Results` holds a fenced JSON object. Its `revision` is the inventory’s revision. Its `cases` object holds one entry per case identity. Each identity is the object key. Its value holds the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Audit Case Results \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | true | true | | text | the runner’s `classname::name` for a script case or the declared identity for an offline eval |
| Status | false | true | | "passed", "failed" | completed outcome on the audited revision or a script pass verified for that revision |
| Evidence | false | true | | text | filename of the original runner result or graded trial beside the report |
| Verification | false | false | none | text | filename beside the report of the proof required for a reused script pass |

The assignment, inventory and report must agree on the audited revision and scope. For a new execution, set pytest’s `junit_suite_name` to the execution revision and use [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) for the JUnit XML results. Preserve the original XML without editing its suite name.

For reuse, verify the registered runner’s original result, its digest, execution revision, case identity, passing status and recorded inputs. Bind that evidence to the current assignment and recompute the relevant inputs on the audited revision. Check for later failures or unfinished attempts even when the revision label is unchanged. Require a new execution wherever verification fails. A stale assignment requires a new assignment. Offline evals still use JSON grades on the audited revision under [`§ Check Evidence § Graded Trial`](#graded-trial).

### Graded Trial

The trial file identifies its `revision`. Its `cases` object holds each grade under its identity, with the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Graded Trials \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | true | true | | text | stable identity from the offline eval declaration |
| Status | false | true | | "passed", "failed" | grade on the audited revision |
| Basis | false | true | | text | the observed evidence supporting the grade under the case’s criteria |
