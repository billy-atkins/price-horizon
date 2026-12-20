## Check Evidence

A record accounts for one required judgment of an audit for the revision and scope named by the report. The inventory supplies the required judgments before results are reconciled. The check evidence is an audit's alone: the builder's self-review makes none of the reading audits' judgments, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) has them.

Before the reading, its coordinator records the revision, scope and required judgments in the report's Check Inventory. Each judgment identifies its governing method, the places due and each required comparison. The completed records refer to the same identifiers. An assignment across several readers keeps one inventory. A builder coordinating its own check takes each return in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The coordinator reconciles every return against it, including comparisons spanning assignments. A conflicting return or an open judgment requires further reading.

The audit script derives the initial assignment from the selected scope, source relationships and declared cases. Its coordinator adds any comparisons the reading methods require beyond those identified by the script.

Before the reading starts, save the audit's assignment beside the report. Replace the report’s final extension with `.assignment.json`. The file holds the same revision, scope and judgments as the planned inventory. Give scope membership its own judgment named `Scope membership`. Keep the assignment with the report so the checker can identify an omitted unit even when all readers omitted it from their returns.

Encode the assignment and the report’s inventory under [`§ Check Evidence § Check Inventory`](#check-inventory). The audit report records completed cases under [`§ Check Evidence § Case Results`](#case-results). Keep each referenced result file beside the report through acceptance.

The evidence record lists unit identifiers in Required Evidence and Examined as JSON arrays. When the method identifies no applicable units, record empty arrays and explain the scope and source used to establish that result. Any unit independently identified for that method remains due.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Evidence Records \
**Reference Key:** Judgment

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Judgment | yes | yes | | text | the applicable check and unit, including any relationship across units the method requires |
| Required By | no | yes | | text | the rule and scope that make this judgment due |
| Required Evidence | no | yes | | text | the individual places and comparisons due for this judgment, identified from the applicable method and scope |
| Examined | no | yes | | text | the required places actually examined and comparisons actually made, identified on the same basis, or none |
| Result | no | yes | | "satisfied", "finding", "open" | the disposition of the required judgment |
| Basis | no | yes | | text | the evidence supporting the judgment, or what still needs examination or decision |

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

### Check Inventory

The report’s `## Check Inventory` holds a fenced JSON object. Encode the field names in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Inventories \
**Reference Key:** Revision, Scope

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Revision | no | yes | | text | hexadecimal SHA-256 digest of the operative and fixture files in path order, including the follow-up file when the reading covers it. Each UTF-8 path and its content are preceded by their respective eight-byte big-endian lengths. UTF-8 text without a null byte uses LF endings |
| Scope | no | yes | | text | JSON array of the selected sub-scopes of a full audit, or the places of the change a targeted run reads, sorted by name. A full specification audit started without sub-scopes includes `working-files` |
| Base Revision | no | in a targeted run's assignment only | | text | the revision the run's change is read from, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has the change read: the last commit's id for a design's first run, and the Revision a design's last targeted run read for each later run |
| Judgments | no | yes | | text | JSON object mapping each prescribed reading’s table name to the distinct units and comparisons it requires. Additional judgments use distinct keys |
| Cases | no | in an audit’s independent assignment only | | text | JSON object mapping each judgment to its case identities under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation`](/specs/methodology/skills/authoring-a-skill.md#audit-coverage-reconciliation) |

### Case Results

The audit report’s `## Case Results` holds a fenced JSON object. Its `revision` is the inventory’s revision. Its `cases` object holds one entry per case identity. Each identity is the object key. Its value holds the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Audit Case Results \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | yes | yes | | text | the runner’s `classname::name` for a script case or the declared identity for an offline eval |
| Status | no | yes | | "passed", "failed" | completed outcome on the audited revision or a script pass verified for that revision |
| Evidence | no | yes | | text | filename of the original runner result or graded trial beside the report |
| Verification | no | no | none | text | filename beside the report of the proof required for a reused script pass |

The assignment, inventory and report must agree on the audited revision and scope. For a new execution, set pytest’s `junit_suite_name` to the execution revision and use [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) for the JUnit XML results. Preserve the original XML without editing its suite name.

For reuse, verify the registered runner’s original result, its digest, execution revision, case identity, passing status and recorded inputs. Bind that evidence to the current assignment and recompute the relevant inputs on the audited revision. Check for later failures or unfinished attempts even when the revision label is unchanged. Require a new execution wherever verification fails. A stale assignment requires a new assignment. Offline evals still use JSON grades on the audited revision under [`§ Check Evidence § Graded Trial`](#graded-trial).

### Graded Trial

The trial file identifies its `revision`. Its `cases` object holds each grade under its identity, with the remaining fields in lowercase.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Graded Trials \
**Reference Key:** Identity

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Identity | yes | yes | | text | stable identity from the offline eval declaration |
| Status | no | yes | | "passed", "failed" | grade on the audited revision |
| Basis | no | yes | | text | the observed evidence supporting the grade under the case’s criteria |
