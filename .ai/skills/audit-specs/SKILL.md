---
name: audit-specs
description: Audit the project against the rules that govern it by reading it. Use when a directory's summary may have fallen behind its files, when a capability's scenarios may not cover what it promises, when a rule may be stated twice or in the wrong file, when a citation may name a section that does not state the rule, when a number or a position may restate a list, when text may point at other text by direction, when a term may stray from the glossary, when a diagram may no longer match what it renders, when prose may hold what a construct should, when a file may sit in the wrong place, when drafting residue or prose needing a second read may remain, when an instruction may assume a particular agent, when a skill or a working file's entry may have lost its form, when a rule may have no check, or after any change large enough that something restating it has gone stale. Reading audits, with a script that clears the mechanically decidable failures first.
---

# Auditing the specifications

The methodology and `specs/AGENTS.md` govern the files in Spec of Record's scope, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets. This skill reads no code. Checking that those rules held splits into separate jobs.

A script decides whether a citation resolves, whether a front matter list is sorted and whether a fenced block is well-formed. Everything that has gone wrong here was a statement that resolved perfectly and was wrong anyway. A blueprint omitting the security control its own directory calls primary passes every mechanical check ever written.

The audits are the substance. The script is a pre-pass.

    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope                 # from the project root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --root <path>   # an explicit root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --sub-scope core-canon documentation  # only the findings in those sub-scopes' files
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates             # places for the reading audits that use them
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates --detail    # every Clear Prose candidate, not only their count for each file
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-layout .ai/follow-ups.md  # the checks of a block of fields and of a blank line, for the Working-file form audit

Run the script first. It identifies mechanical findings quickly so the reading pass can focus on what needs judgment.

## These audits assume an agent

Each audit requires a judgment the files do not encode, often across a whole directory held in mind at once. A script cannot judge whether a summary is still true. A person can, but a person does it by sampling, with attention that degrades across a long directory. Reading a whole unit in one pass and holding it together is what makes a method this exhaustive worth writing down rather than aspiring to.

## Workflow

A run follows this Workflow's steps, and each audit follows the ones it needs.

**Start from the entry point.** Read `specs/AGENTS.md`, then `specs/methodology/glossary/glossary.md`, and a directory's `index.md` before working in the directory, as `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` and `specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope` have it.

**Fork on the kind of specification.** The Reads column of `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` names the scopes each audit reads, by the values `specs/methodology/checks.md § Check` gives a check's Reads: a scope of the tree, or `fixture-files` for the fixture files of the tests. `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets what each value takes in, and has an audit read a fixture file only where its Reads name `fixture-files`. A run is a targeted audit or a full audit, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has the two kinds. The script's `--base` takes the revision a targeted audit's change runs from, and its `--sub-scope` the sub-scopes a full audit is given, each a set of files, as `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` has each kind given what it covers. A run picks its audits as that section has it. What a run reads of each audit's unit is as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has it read. `--sub-scope` is the script's argument too: the script's pre-pass runs whole whatever the sub-scopes, and reports only what lies in their files, as `§ What the script checks` has it. A run names no design, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]` has an audit's agent given nothing of one.

**Choose the report destination.** Use the caller's exact `REPORT` path or, for a standalone run without one, choose a fresh Markdown file in this skill's scratch space as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` directs. For a design audit, `REPORT` belongs under `.ai/tmp/audit-specs/` per `specs/methodology/working-files/design-log-entry.md § Design Log Entry`.

**Establish coverage for the run.** Run the skill's script with `--prepare-assignment REPORT --base REVISION` for a targeted audit, or with `--prepare-assignment REPORT --sub-scope SCOPE ...` for a full audit, to prepare the inventory under `specs/methodology/working-files/check-evidence.md § Check Evidence`. A targeted run's script reads the change since the revision it is given, assigns each check what `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has it read, and keeps beside the report a copy of the files the run read, from which the next targeted run reads its change. Assign its readings under `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment`. Identify the expected cases and readings for the run under `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage`. For a design, keep the audit run and its assignment under the design’s own `audit-specs/` working subfolder. Set `SPEC_OF_RECORD_AUDIT_REPORT` to that report path for one invocation of the design script’s `--check-tests` with no file arguments. It verifies existing script results independently for the assigned revision, executes cases still due and writes the script portion of Case Results beside the report as `.cases.json`. Preserve those filenames and verification records when merging the results with the required offline grades. Run the applicable offline agent evals. Grade known cases as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Agent Evaluations` directs.

In a targeted run, assess each assigned rule comparison before extending the reading. Compare both versions independently under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`. Record the decision and its basis under `specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`. Keep ordinary judgments due. Account for each additional place examined against the changed obligation alone.

**Make each reading as the methodology has it made.** Apply the common reading rules in `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`. Compare a summary with its source as `specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source` has it, and look for replaced wording as `specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording` has it. Read the material selected for each audit as `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` directs. Take each unit as `specs/methodology/semantic-check-methods/reading-units.md § Reading Units` defines it. Report what a targeted run meets as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` bounds its findings and its review observations.

Apply the cited methods to the selected units.
- `specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`
- `specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency`
- `specs/methodology/semantic-check-methods/scenario-coverage.md § Scenario Coverage`
- `specs/methodology/semantic-check-methods/where-a-rule-lives.md § Where a Rule Lives`
- `specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`
- `specs/methodology/semantic-check-methods/ordinals-and-counts.md § Ordinals and Counts`
- `specs/methodology/semantic-check-methods/markup.md § Markup`
- `specs/methodology/semantic-check-methods/glossary-terms.md § Glossary Terms`
- `specs/methodology/semantic-check-methods/construct-choice-and-form.md § Construct Choice and Form`
- `specs/methodology/semantic-check-methods/placement.md § Placement`
- `specs/methodology/semantic-check-methods/finished-style.md § Finished Style`
- `specs/methodology/semantic-check-methods/agent-agnostic.md § Agent Agnostic`
- `specs/methodology/semantic-check-methods/skill-form.md § Skill Form`
- `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`
- `specs/methodology/semantic-check-methods/principles-held.md § Principles Held`
- `specs/methodology/semantic-check-methods/feedback-received.md § Feedback Received`

**Reconcile the evidence.** Apply `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage § Audit Coverage Reconciliation` to the cases and readings for this revision when reporting coverage.

**Check the saved report.** Write `REPORT` under `§ The report`. Run `--check-report REPORT` with the same sub-scopes as `--prepare-assignment REPORT` under `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]`. Follow `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` for any gap and for hand-back.

## The audits

Use `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` for the applicable rules and `specs/methodology/semantic-check-methods/reading-units.md § Reading Units` for each audit unit.

## The report

A run states the unit it covered and gives a verdict on it: current, current with named fixes, or drifted. A run in a design's apply reports its findings as any run does. The builder takes them in, and the run's review observations with them, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. It triages the findings against the design's changes, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit read. Each finding is a row, in the shape this section gives for its kind of defect.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Defect

| Defect | Row |
|---|---|
| A summary disagrees with what it summarizes | the file, the claim, the source, and which compression distortion it is |
| A required thing is absent, or sits on the wrong side | the location, the rule it breaks, and what is missing or misplaced |
| A rule has two homes | both statements, the home chosen, and, where it was hoisted, the usages that forced its height |
| Any other rule broken | the location, the rule it breaks, and what is wrong |

A report carries the warnings the script listed for its unit, under a heading of their own. Each warning is a rule the specs record as kept by nothing. A warning is listed, and is never a finding. A report also carries what was examined and declined: the candidate that had the shape of a defect and turned out not to be one, with the reason it failed the test. This record is neither padding nor optional. The expensive half of an audit is arriving at the judgment that something suspicious is correct. A report that keeps only the findings throws that half away, so the next run pays for it again and may reach the opposite answer. Declining a candidate in writing is also what makes an over-eager audit reviewable: a reader can check a rejection as easily as a finding.

A report carries its review observations (`specs/methodology/glossary/glossary.md`) apart from its findings and uncounted: what the auditor noticed beyond the audits it ran. They stand in the report's `## Review Observations` part, as `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report` has an audit run's report hold them. A run in a design's apply has the builder's triage hold each as a finding of its own and sift it, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a review observation sifted.

Save the report at the exact `REPORT` path supplied by the caller. Keep the assignment and case evidence beside it. Preserve its evidence under `specs/methodology/working-files/check-evidence.md § Check Evidence`. Before handing the report on, run `--check-report REPORT` under `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]` with the sub-scopes, if any, used for `--prepare-assignment REPORT`. Correct any reported gap against the existing assignment and rerun the check. Clear a superseded report for the same unit and its evidence together once their run is no longer needed. That earlier report is stale output, which a skill cleans as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` has it. A design's later targeted run supersedes none of its earlier ones, whose evidence the commit reads, as `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]` has it read. A targeted run's kept copy goes with its evidence.

A finding in a working file's form is put right as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` has the file changed. In a design's apply, its builder settles each other finding as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit's findings settled. Outside a design's apply, any other finding becomes a design document (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`) rather than an edit. The design goes through the Design, Refactor, Refine process (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`). `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits` says when a small finding may be applied directly instead.

## Running one

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` covers who reads an audit's findings, how their quoted evidence is confirmed and how they are triaged. Who runs an audit and what the audit reads are as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]` has them: a cold agent given nothing but this skill's name and, in a design's apply, for a targeted audit the revision its change runs from, as its `--base`, and for a full audit the sub-scopes the user settled, as its `--sub-scope`. The user settles a full audit's sub-scopes as `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles` has them settled. All of it applies. Here, an audit run by the content's own author costs a confident sweep that misses the section the author forgot existed.

## Scoping a run

Choose the unit in `specs/methodology/semantic-check-methods/reading-units.md § Reading Units`.

## What the script checks

The script checks the conditions in `specs/methodology/audit-script-checks.md § Audit Script Checks`.

**Mechanical pre-pass.** The pre-pass covers the operative files (`specs/methodology/glossary/glossary.md`) that `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` names, code aside. Those files are the root `AGENTS.md`, the documentation, every file under `specs/`, found by one walk of the index tables from `specs/index.md` down, and each skill that `specs/methodology/skills/registered-skills.md` registers: its `SKILL.md`, its references and its scripts, with the code the skills' scripts share under `.ai/skills/lib/`. The documentation is `README.md` and the files under `docs/`. Code is aside, since the skill does not read it. The pre-pass takes its Markdown files from the shared listing of operative files. What the files alone decide of the fixture files, and of the tests' folder, is checked by the `--check-tests` of `.ai/skills/design-specs/` and `.ai/skills/implement-specs/`, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run` has those checks made. The working files are no operative files either. They are aside because they legitimately carry citations to things since moved or removed, and the script's pre-pass reads none of them. The Working-file form audit reads `.ai/follow-ups.md` instead, and runs the checks `specs/methodology/modeling-constructs.md § Fields` gives a block of fields and the check `specs/methodology/spec-style/markdown.md § Blank Lines` gives a blank line over it in its own run alone. `.ai/skills/design-specs/` and `.ai/skills/implement-specs/` check the plans they write. The saved report and assignment in `.ai/tmp/` are inputs to `--check-report`. The reports a design's log names are read instead by the `--check-handed-back`, `--take-up-report`, `--check-settled-report` and `--stamp-settled-report` of `.ai/skills/design-specs/` and `.ai/skills/implement-specs/`, as `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks` has them checked. The check keeping the working files out of version control reads the project's `.gitignore`. `--list-candidates` lists places for the Ordinals and counts audit, the Markup audit, the Glossary terms audit, the Construct choice and form audit, the Finished style audit and the Agent agnostic audit to read. For the Skill form audit, it lists a registered skill's script importing a module that is neither in the standard library, nor one of the skill's own helpers, nor the code the skills share. It also lists a skill's long sentence of chained clauses, and a path into the application specs in a skill. An audit whose unit names the script's scope for a full run uses this scope. The candidates print apart from the findings, since a list of places to read decides nothing (`specs/methodology/scope/rules-and-skills.md § Rules and Skills`).

**A run's sub-scopes.** Given `--sub-scope` with one or more of the sub-scopes `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` has a full audit given, `--check-scope` reports only the findings and warnings lying in those sub-scopes' files, and `--list-candidates` lists only the candidates lying in them, each file placed as the tree places it for a run. Its checks still run over the whole of the script's scope. A file inside the selected sub-scopes can contain a broken citation to a file outside them. Given no sub-scope, it reports every finding, warning and candidate.

## What is deliberately not audited

**Read scenario coverage for meaning.** Apply the scenario coverage reading to these judgments under `specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`. See example `§ What is deliberately not audited § Example of treating every heading as a capability`. See example `§ What is deliberately not audited § Example of requiring an actor in every Given`.

**Migration fidelity gets no audit.** Comparing a migration's source statements against their rewritten destinations is exactly this kind of work. Yet migrations are rare enough that a written method would be exercised about once, and one exercise is not enough to generalize a method from. Brief the comparison directly when a migration happens.

### Example of treating every heading as a capability

#### Example Introductions

**Records:**
  - **Name:** treating-every-heading-as-a-capability \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Determine which sections make a capability promise. \
    **Warning Sign:** It reports overviews and definitions as missing scenarios. \
    **Consequence:** The reported headings make no promises requiring scenarios.

#### Specimen

A check requires a Test Scenarios child on every product heading.

### Example of requiring an actor in every Given

#### Example Introductions

**Records:**
  - **Name:** requiring-an-actor-in-every-given \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Read the complete scenario and judge whether it needs an actor. \
    **Warning Sign:** A system-state scenario has no actor and another names its role in the Then. \
    **Consequence:** Both legitimate scenarios can be reported as faulty.

#### Specimen

A check requires the Given to name a defined role.

## Traps worth knowing

**Lineages start below the file's title.** `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation` states this. See example `§ Traps worth knowing § Example of including the file title in a section address`.

**Not every backtick span containing a section token is a citation.** A rule that discusses the token, or shows a forbidden heading form as an example, mentions the token rather than using it. The script treats only a span in one of the citation shapes as a citation:

See example `§ Traps worth knowing § Example of recognizing a citation span`.

The script leaves every other span alone. Before it looks for a token outside a span, it strips every inline span. This skill's own documentation tripped that check on its first run. That is the most direct evidence available that the distinction is needed.

A finding of the picture against its sources takes the report row for a summary that disagrees with what it summarizes. A finding of the Sources list takes the row for a required thing that is absent or sits on the wrong side.

A finding of a description in the index, or of a fixture's Holds, that does not say what it describes takes the report row for a summary that disagrees with what it summarizes. Every other finding of a test or a fixture takes the row for any other rule broken.

**A fenced block's content is set aside unless a check's row says it reads the block.** A citation shown inside a fenced block is an illustration, and the citation checks do not read it. A check reads inside a fence only where its row in `specs/methodology/audit-script-checks.md § Audit Script Checks` says so: the rows on a `gherkin` block, a `mermaid` block, the scope's tree and a `markdown` block, which is read as a file of its own, as `specs/methodology/spec-style/markdown.md § Markdown` has it.

**A mermaid block does not begin with `flowchart`.** Look for the declaration before the first node. See example `§ Traps worth knowing § Example of checking just the first line of a diagram`.

### Example of including the file title in a section address

#### Example Introductions

**Records:**
  - **Name:** including-the-file-title-in-a-section-address \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Start the section lineage below the file title. \
    **Warning Sign:** Every same-file citation failed together. \
    **Consequence:** Reviewers saw many broken links where one parser assumption was wrong.

#### Specimen

The original parser built every lineage from the level-one title.

### Example of recognizing a citation span

#### Example Introductions

**Records:**
  - **Name:** recognizing-a-citation-span \
    **Purpose:** Example to follow \
    **Expected Behavior:** Accept the supported citation shapes.

#### Specimen

```
§ Title
path/to/file.md § Title
§ Title [Key: value]
path/to/file.md § Title [Key: value; Key: value]
```

### Example of checking just the first line of a diagram

#### Example Introductions

**Records:**
  - **Name:** checking-just-the-first-line-of-a-diagram \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Allow front matter before the flowchart declaration. \
    **Warning Sign:** The parser examines only the first line. \
    **Consequence:** Valid diagrams fail its check.

#### Specimen

A valid diagram starts with a config block. A checker requires flowchart on its first line.
