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

A targeted code audit's assignment fixes the parts of the change each check reads. It also fixes which changed sources of its assigned checks the auditor must assess. The assignment identifies any earlier report supplied under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given). Use the form of Accounted By in [`§ Check Evidence § Check Inventory`](#check-inventory). Whether a reading of a unit is assigned to the targeted run is decided by the questions:
- **Full code audit settled?** Whether a full code audit of the same apply stands settled, its attempt settled as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) gives an attempt its state.
- **File unchanged since?** Whether the unit's file is unchanged since the full code audit read it.
- **Against what it replaced?** Whether the reading is of a change against what it replaced.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Full code audit settled?, File unchanged since?, Against what it replaced? \
**Annotations:** Why

| Full code audit settled? | File unchanged since? | Against what it replaced? | The Reading | Why |
|---|---|---|---|---|
| false | - | - | assigned to the targeted run | |
| true | false | - | assigned to the targeted run | |
| true | true | true | assigned to the targeted run | A full code audit never reads a change against what it replaced. |
| true | true | false | accounted for by the full code audit's report | The full code audit judged the file whole. |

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

The reader writes to the answers file for its share. After finishing each file in the share, the reader appends the answers for that file. This preserves the work if the reader stops early. Each line holds one JSON object. Its keys are lowercase. Each line's `kind` key names its kind:

**Reference Key:** Kind \
**Required:** Says

| Kind | Says |
|---|---|
| `satisfied` | every judgment other than candidate equivalence the share holds of one check over one file is satisfied, but for those the line leaves out. The script expands the line to the judgments it covers. So what a reader writes for satisfied judgments does not grow with their number |
| `answer` | a finding, an open judgment or a satisfied judgment at one named location of a group |
| `relationship` | one candidate-equivalence judgment identified by `judgment`, its `result` of `same`, `different` or `open`, and the reader's `basis` for that decision |
| `candidate` | what the reader made of one candidate the script gave |
| `observation` | anything else the reader noticed, a breach it met outside its share among it. It is kept as a review observation |
| `further` | reading is owed beyond the share, reaching what [`§ Check Evidence § Audit Hand-Back § A Reader's Answers § What a Further Line Reaches`](#what-a-further-line-reaches) has it reach |
| `support` | material evidence the reader used beyond the judgment's assigned inputs |

A line names each judgment and each candidate by the name its share gives it. For candidate equivalence, give exactly one `relationship` line for the assigned pair. The script keeps the basis with the decision. It gives the dependent reader the established relationship and the evidence for the pair. The earlier reader's reasoning and findings stay out of the new assignment.

**One reading at several locations.** Use the group's name for a shared answer under [`§ Check Evidence § Kept Answer § A Shared Answer`](#a-shared-answer). For separate answers, use the location names in the share. A group named `J1`, for example, can have locations `J1.1` and `J1.2`. Name additional evidence in a `support` line. Attach support, candidates and further reading to the location they concern. The script judges coverage at each location under [`§ Check Evidence § Audit Hand-Back § A Reader's Answers § An Unanswered Judgment`](#an-unanswered-judgment).

The keys each kind of line holds beside `kind`:

**Reference Key:** Kind, Key \
**Required:** Required, Holds

| Kind | Key | Required | Holds |
|---|---|---|---|
| `satisfied` | `check` | true | the check |
| `satisfied` | `file` | true | the file, as the share lists the check's judgments under it |
| `satisfied` | `except` | true | an array naming the judgments the line leaves out, empty where it leaves none out |
| `relationship` | `judgment` | true | the pair's local judgment name |
| `relationship` | `result` | true | `same`, `different` or `open` |
| `relationship` | `basis` | true | the evidence for that decision or the reason the pair remains open |
| `answer` | `judgment` | true | the judgment, group or individual location named in the share |
| `answer` | `result` | true | `finding` or `open`, or `satisfied` for one named location of a group. Use `open` where the reader cannot close the judgment |
| `answer` | `basis` | for `finding` or `open` | for a finding, the Basis [`§ Check Evidence § Kept Answer`](#kept-answer) gives. For an `open` answer, what kept the reader from judging it either way |
| `candidate` | `candidate` | true | the candidate |
| `candidate` | `judgment` | true | the judgment whose finding the candidate is. For a declined candidate, null |
| `candidate` | `reason` | where `judgment` is null | why the candidate is declined |
| `observation` | `place` | true | where the reader noticed it |
| `observation` | `text` | true | what the reader noticed |
| `further` | `check` | true | a check of the share |
| `further` | `judgment` | false | the judgment of that check the reading follows from |
| `further` | `searches` | true | `"all"`, or an array of searches. Each search is an object whose `kind` and `query` keys give the Kind and Query of [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search). A search is over the current operative files, the only Target its `target` key may give |
| `further` | `reason` | true | why the reading is owed |
| `support` | `judgment` | true | the judgment whose conclusion relies on the evidence |
| `support` | `places` | true | a nonempty array of citations resolving in the audited snapshot |

The script checks that each named check, file, judgment and candidate belongs to the share. It requires a known kind for each search. It resolves each dependency in the audited snapshot. It identifies every judgment affected by an invalid search or unresolved dependency and leaves it unanswered.

The script keeps a `further` line as [`§ Check Evidence § Kept Answer`](#kept-answer) has one kept. The judgments the line reaches are listed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has them listed.

##### An Unanswered Judgment

Whether a reader answered a judgment of its share is decided by the questions:
- **Separate location?** Has the reader named an individual location in the group?
- **Direct answer?** For candidate equivalence, is there exactly one valid `relationship` line for the pair, with no conflicting answer? For every other judgment, does an accepted `answer` line name the judgment itself, using the location's name for an individual judgment?
- **Shared coverage?** For candidate equivalence, always false. For other judgments, does an accepted answer name the group or does a `satisfied` line cover the judgment's check and file without excluding it in `except`?
- **Left open?** Does the applicable `relationship` or `answer` line give `open`?
- **Candidates answered?** Does every candidate the share lists for the judgment's file have a `candidate` line?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Separate location?, Direct answer?, Shared coverage?, Left open?, Candidates answered?

| Separate location? | Direct answer? | Shared coverage? | Left open? | Candidates answered? | The Judgment |
|---|---|---|---|---|---|
| - | - | - | - | false | unanswered |
| - | true | - | true | true | unanswered |
| - | true | - | false | true | answered |
| true | false | - | - | true | unanswered |
| false | false | false | - | true | unanswered |
| false | false | true | true | true | unanswered |
| false | false | true | false | true | answered |

##### Answering a Changed Source Comparison

For a changed source compared on behalf of its citing passages, the reader answers according to whether the evidence suffices to complete the comparison and whether a claim could be affected.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Complete?, Claim at risk?

| Complete? | Claim at risk? | Answer |
|---|---|---|
| false | - | `open` |
| true | false | `satisfied` |
| true | true | `satisfied` and `further` |

On the `further` line give the comparison's judgment, the reason and a complete search or `"all"`. The script refuses a citation finding on the comparison itself and leaves it unanswered even if a file-wide answer covers it. Each affected pair receives its own judgment.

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

Eligible places are those the check governs in the selected sub-scopes. The script finds them afresh with each required companion. A search that fails or cannot establish its limits leaves the judgment open until the script accounts for every eligible place. The following questions decide which places the line reaches.
- **Follows a section's comparison?** Whether the judgment it follows from is a section's comparison.
- **Searches.** Whether the line's `searches` is `"all"` or an array.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Follows a section's comparison?, Searches \
**Input Values:**
  - Searches: "all", "an array"

| Follows a section's comparison? | Searches | Reaches |
|---|---|---|
| true | "all" | every eligible passage the share lists as depending on the section |
| true | "an array" | each eligible passage the share lists as depending on the section that matches a search |
| false | "all" | every eligible place |
| false | "an array" | each eligible place that matches a search |

#### An Audit's Report

The script writes the report from the request, case results and readers' answers. For a repair, show which earlier findings the current evidence settles. Leave an uncertain match for the builder in a design or the user outside it. The report has these parts in order.

**Reference Key:** Part \
**Required:** Holds

| Part | Holds |
|---|---|
| Revision, Scope, Base Revision | the fields opening the report: the Revision the run read, as [`§ Check Evidence § Check Inventory`](#check-inventory) gives an audit its Revision, the sub-scopes the run covered and, for a targeted run alone, the Base Revision its change is read from |
| Coverage | the request, its effective readings, the catalog and their versions, additions selected, omitted and inapplicable, and the files each sub-scope contributes. For each file distinguish what was examined, what was outside the request and what was assigned but unanswered. Evidence read only for another subject stays distinct. Name unresolved discovery or scope gaps. A coverage gap with unknown membership prevents a complete result even if the known list is empty |
| `## Findings` | one list item per judgment whose good answer is a finding, or `none`. The item holds the judgment in bold followed by the full Basis. Continuation lines belong to that item and are indented four spaces beyond the start of the item's text so a quoted fence cannot hide the next section. A finding stands as [`§ Check Evidence § Kept Answer`](#kept-answer) has differing answers stand. Where readers differed on a finding, its entry says that they did |
| `## Script Checks` | one list item per script finding in the selected sub-scopes, or `none`. Each item gives the location, rule and full message. Indent each continuation four spaces beyond the start of the item's text, including continuations of warnings. Quoted fences, items and headings stay within the message. The separate `### Warnings` subsection lists the warnings or `none` |
| `## Candidates Declined` | each candidate a reader declined, with its reason, or `none` |
| `## Review Observations` | each `observation` line of a reader's answers file, held as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has an audit run's report hold a review observation. Its text is the Description, and its place is named in the Rationale |
| `## Unanswered Judgments` | each judgment of the audit's list owed an answer as the run ends, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed. Each is named by its check, its unit and the place read with it. Its fingerprint and the reason no answer passed stand beside it. The reason is that none was written, that the script's check refused its line, or that its reader left it open, given with the reader's Basis. `none` where no judgment is owed an answer |
| `## Measurements` | Count each judgment at each place it represents. The counts answered by readers, reused, covered and unanswered must sum to that total. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) determines coverage. Count distinct questions once each. For each reader give the judgments answered and left open. List each refused answer with its reason. Report repeated source and method input, preparation and retrieval times, elapsed time, retries and oversized work. Give input and output, including observed cache reads and writes. Label estimates. Mark missing measurements unknown |
| Repair results | the status of each earlier finding and any gaps in the comparison |
| `## Case Results` | the script cases the audit owes, as [`§ Check Evidence § Audit Case Result`](#audit-case-result) has them, or `none recorded` where the run holds none |

The script prepares the run by reading the required files and establishing the complete list of judgments. It retries temporary access failures briefly. If preparation remains incomplete, the script keeps the known evidence in place. It reports the failed operation, affected paths and reasons. The dispatcher takes in the failure under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). The dispatcher starts no reader for that attempt. The attempt cannot support a completed hand-back. Once access returns, the dispatcher starts a new attempt with the agreed inputs. For a complete list with unanswered judgments [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) governs what the user can accept. Acceptance preserves every named gap.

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
    **Tests:** a kept finding or satisfied answer counts only under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § When a Kept Answer Is Good`](/specs/methodology/working-files/check-evidence.md#when-a-kept-answer-is-good). \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`, `--join-answers`

  - **Name:** audit-report-accounts-for-every-judgment \
    **Tests:** the report accounts for the verified list of judgments exactly once across reader answers, reused answers, coverage by other judgments and unanswered entries, with all findings, gaps and repair dispositions documented under [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** reader-answers-in-their-form \
    **Tests:** the script accepts only lines in the form for their kind and share under [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers), reports the reason for each refusal and credits only judgments answered under [`§ Check Evidence § Audit Hand-Back § A Reader's Answers § An Unanswered Judgment`](#an-unanswered-judgment) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** shares-cover-owed-questions \
    **Tests:** each outstanding judgment that fits has exactly one assignment per pass with its evidence from the assigned revision under [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share`](/specs/methodology/design-workflow/audit-assignment.md#a-share) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`, `--show-share`, `--join-answers`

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

The audit script keeps each finding and each satisfied answer it accepts, with a fingerprint of the judgment. Readers answer the judgments due under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read). An interrupted audit can leave judgments due even when the files have not changed.

**One question at many places.** Record a shared answer under [`§ Check Evidence § Kept Answer § A Shared Answer`](#a-shared-answer) at each location with its evidence. A finding or unresolved judgment at one location leaves the others undecided.

**Answers that differ.** No reader's answer is overwritten by another's, whichever share or run either came from. Where two answers to one fingerprint differ, the finding stands. A finding dropped for a satisfied answer would be lost with nobody told. A reader changing its answers file changes its answer.

**A new place.** A place newly read with a unit is a new judgment. It leaves the answers of the unit's other judgments good.

**An earlier finding.** A breach whose answer is good still stands. The report holds it as [`§ Check Evidence § Audit Hand-Back § An Audit's Report`](#an-audits-report) has a finding held.

**Where the answers are kept.** The kept answers stand in the audit skill's scratch space, which [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space`](/specs/methodology/working-files/kinds-of-working-file.md#a-skills-scratch-space) gives a skill. They stand in the main project's copy of it, which every worktree of the project shares. An answer is kept under its Fingerprint and its Share, so an answer whose text stands in no working copy is never read. In a run the user has made again from the start, each answer given is kept beside those kept before. No kept answer is ever deleted.

The script resolves each good answer's further readings against that answer's own evidence, even where another answer supplies the reported verdict. A further judgment needs one answer at each location. For each location the script keeps the originating answer and its `further` line for every request reaching that location. The judgment remains due there while any such request stands.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Kept Answers \
**Reference Key:** Fingerprint, Share

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Fingerprint | false | true | | text | the versioned fingerprint of the question |
| Share | false | true | | text | the share whose reader gave the answer, by its file's path |
| Judgment | false | true | | text | the check, the unit and, for a pair, the place read with it, each place by its Spec of Record address |
| Result | false | true | | "satisfied", "finding" | a resolved relationship counts as satisfied. For other judgments the unit meets the check or breaches it |
| Relationship | false | for candidate equivalence | | "same", "different" | the decision on the exact pair |
| Basis | false | for a finding or a relationship | | text | the evidence for the relationship or, for a finding, the rule broken, the place breaking it and the evidence |
| Further | false | false | none | text | each `further` line its reader wrote following from the judgment, a list, one line's check and searches to an item, as [`§ Check Evidence § Audit Hand-Back § A Reader's Answers`](#a-readers-answers) gives the line |
| Support | false | for answers under the current form | | text | the additional places relied on and their snapshot evidence, or an explicit empty list. Preserve sufficient evidence to check each place and its role again |

#### A Shared Answer

A reader can give one answer for several locations when they ask the same question and the answer holds at each. The table tests:
- **Same check?** Do all locations use the same check?
- **Same evidence?** Does the same material support the answer at each location?
- **Same context?** Do the passages have the same meaning in their surroundings?
- **Same conclusion?** Does the reader reach the same conclusion at each location?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same check?, Same evidence?, Same context?, Same conclusion? \
**Default Output:** answer each location separately \
**Why:** A difference at one location can change the basis for the answer there.

| Same check? | Same evidence? | Same context? | Same conclusion? | Answer |
|---|---|---|---|---|
| true | true | true | true | one answer may serve the group |

#### When a Kept Answer Is Good

Before considering a dependent answer, establish that its prerequisite holds under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Reading a Check`](/specs/methodology/semantic-check-methods/reading-units.md#reading-a-check). Only an applicable judgment can use a kept answer.

Whether a run takes a kept answer as good is decided by the questions:
- **Kept before a fresh start?** Whether the user had the run made again from the start, and the answer was kept before that run.
- **Fingerprint matches?** Does the saved fingerprint match the one the script computes for this judgment from the current snapshot?
- **Support matches?** Does every place in Support resolve to the same evidence in the same role as when the reader used it?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kept before a fresh start?, Fingerprint matches?, Support matches?

| Kept before a fresh start? | Fingerprint matches? | Support matches? | Good? |
|---|---|---|---|
| true | - | - | false |
| false | false | - | false |
| false | true | false | false |
| false | true | true | true |

#### The Text Read With a Unit

For [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Script References`](/specs/methodology/semantic-check-methods/reading-units.md#script-references), bind the answer to the original source text, the passage or passages, the selected ranges and the path and content of each supporting entry script. A change to that evidence requires a fresh answer.

The script fingerprints the check and the judgment's role, the locations, the unit's text, its companion evidence, the method and the rules enforced, in that order. It uses a version marker first. A line range identifies the file independently of incidental shifts in line numbers. For Finished style on a unit alone, the location identifies the applicable scopes, file extension and section. These establish which wording rules apply. Moving the same text without changing any of them leaves the wording question unchanged. For a fixture comparison, include the test addresses in the locations.

For a packaged judgment, bind the fingerprint to the reading classification and the assigned group, family, checks, method and prerequisite. For candidate equivalence and its dependent judgments, include the revision and the original pair's identity. For each dependent judgment include the prerequisite judgment's fingerprint too. This identifies the evidence behind the decision. The decision itself governs applicability before reuse.

The script normalizes line endings to LF and encodes text in UTF-8. It prefixes each value with its byte length. It prefixes each list with its item count. Both prefixes use eight bytes in big-endian order. This keeps distinct items distinguishable even when their text contains line breaks. The fingerprint is the SHA-256 digest of that sequence.

The text a fingerprint takes in beside the unit's is decided by the kind of judgment. Where that is a unit's text as a revision held it, and the unit's file held no unit of that name then, the text is the whole file's as the revision held it. Where the revision held no such file, the text is empty. A file's text outside its sections is read as the revision held that text, whatever lines it stood on.

The judgment determines the companion evidence:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The judgment \
**Input Values:**
  - The judgment: "a pair", "a unit read with its earlier text", "a unit read with what its change replaced", "a cited section compared for the passages depending on it", "a fixture read with its tests", "any other"

| The judgment | The Text Read With the Unit |
|---|---|
| "a pair" | the text of the place read with the unit |
| "a unit read with its earlier text", "a unit read with what its change replaced" | that text as the revision held it |
| "a cited section compared for the passages depending on it" | the marker `, for the passages depending on it`, the section's earlier text, then each dependent passage's address and text as separate items. Retain both full revisions when shared lines appear once |
| "a fixture read with its tests" | each test reading the fixture as a separate text item, in citation order |
| "any other" | empty |
