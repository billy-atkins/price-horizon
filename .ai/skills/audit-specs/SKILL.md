---
name: audit-specs
description: Audit the project against the rules that govern it by reading it. Use when a directory's summary may have fallen behind its files, when a capability's scenarios may not cover what it promises, when a rule may be stated twice or in the wrong file, when a citation may name a section that does not state the rule, when a number or a position may restate a list, when text may point at other text by direction, when a term may stray from the glossary, when a diagram may no longer match what it renders, when prose may hold what a construct should, when a file may sit in the wrong place, when drafting residue or prose needing a second read may remain, when an instruction may assume a particular agent, when a skill may have lost its form, when a rule may have no check, or after any change large enough that something restating it has gone stale. Reading audits, with a script that clears the mechanically decidable failures first.
---

# Auditing the specifications

The methodology and `specs/AGENTS.md` govern the files in Spec of Record's scope, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets. This skill checks that those rules held, and leaves the application's code to `.ai/skills/audit-spec-implementation/`. The checking splits into separate jobs.

A script decides whether a citation resolves, whether a front matter list is sorted and whether a fenced block is well-formed. Everything that has gone wrong here was a statement that resolved perfectly and was wrong anyway. A blueprint omitting the security control its own directory calls primary passes every mechanical check ever written.

The audits are the substance. The script is a pre-pass.

    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope                 # from the project root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --root <path>   # an explicit root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --sub-scope core-canon documentation  # only the findings in those sub-scopes' files
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates             # places for the reading audits that use them
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates --detail    # every Clear Prose candidate, not only their count for each file
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --pack-shares REPORT --sub-scope core-canon  # a full audit: list the judgments owed an answer and pack them into shares
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --pack-shares REPORT --sub-scope core-canon --base REVISION  # a targeted audit: the judgments the change since REVISION raises
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --join-answers REPORT       # take in the readers' answers, keep the good ones, write the report
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --show-share SHARE --piece 2  # for a share's reader: one piece of what it reads, the first unless named

## These audits assume an agent

Each audit asks what the files do not encode. A script cannot judge whether a summary is still true. A person can, but a person does it by sampling, with attention that degrades across a long directory. No one agent holds the whole of an audit either. So the reading is cut into judgments (`specs/methodology/glossary/glossary.md`). The judgments are shared among fresh readers, as `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has an audit run.

## Workflow

Whoever runs the audit follows this Workflow's steps. A reader follows its brief alone.

**Start from the entry point.** Read `specs/AGENTS.md`, then `specs/methodology/glossary/glossary.md`, as `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` has an agent load them. Open no directory of the audited files: the script finds them as `§ What the script checks` has them found.

**Fork on the kind of specification.** The Reads column of `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` names the scopes each audit reads. `specs/methodology/checks.md § Check` gives the values a check's Reads takes. `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets what each value takes in, and has an audit read a fixture file only where its Reads name `fixture-files`. A run is a targeted audit or a full audit, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has the two kinds. `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` says what each kind covers and which audits a run makes. What a run reads for each check is as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has it read. A run names no design, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has it.

**Run the pre-pass.** Run the skill's script with `--check-scope`. It reports what the files alone decide, as `§ What the script checks` has it, so the reading goes to what needs judgment. Add `--sub-scope` to have it report on those sub-scopes' files alone.

**Choose the report destination.** Use the caller's exact `REPORT` path. For a standalone run without one, choose a fresh Markdown file in this skill's scratch space, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` directs. For a design's audit, `REPORT` stands under `.ai/tmp/audit-specs/`, as `specs/methodology/working-files/design-log-entry.md § Design Log Entry` has it. The script keeps the run's files beside `REPORT`, so the report's place is the run's.

**Pack the reading.** Run the skill's script with `--pack-shares REPORT --sub-scope SCOPE ...`, naming each sub-scope the run is given. For a targeted audit, add `--base REVISION`, the revision its change runs from. In a design's apply, the design script's `--show-audit-choice` prints the revision. The script packs the judgments owed into shares beside the report, as `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has a pass packed. It owes a reader each judgment `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has owed an answer. It tells a good kept answer by `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]`. A targeted run's script reads its change as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against` has a run's change read. Leave unread what `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has whoever runs an audit leave unread.

**Establish the script cases.** The packing lists the script cases the run owes, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage` has them owed. Set `SPEC_OF_RECORD_AUDIT_REPORT` to the report path for one invocation of the design script's `--check-tests` with no file arguments. It takes the cases from that list, verifies existing script results independently for the audited revision, executes cases still due and writes Case Results beside the report as `.cases.json`. Preserve those filenames and verification records, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Case Result` has a case's result kept. Take in a failing case as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Start a reader for each share.** Start a fresh cold agent for each share with the brief `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Reader's Brief` holds, as that section has a reader started. Start no more readers at once than `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share` allows.

**A reader makes each reading as the methodology has it made.** Whoever runs the audit applies no method: each reader's brief sends it to its methods. A reader applies the common reading rules in `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`. It compares a summary with its source as `specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source` has it. It judges each judgment of its share by its check's method, over the unit and the place the share hands it. `specs/methodology/semantic-check-methods/reading-units.md § Reading Units` gives each check its unit.

The methods a share names:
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

**Join the answers.** Once every reader of the pass has ended, run `--join-answers REPORT`, which keeps the answers that pass `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`. Where it packs shares again, start a reader for each and join again, until the passes end as `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has them end. Each join takes in what the readers wrote since the last one. So run it once more where a reader wrote after the run ended. Once a file the run read has changed, the script refuses to join the ended run, and a run of its own is packed over the files as they stand. It refuses a run another version of the script packed the same way.

**Hand the report on.** The script writes `REPORT` as the run ends, in the parts `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` gives it. It checks the report by `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]`. Write no part of it yourself. In a design's apply, the builder takes the report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Where the report names judgments unanswered, the audit is unfinished, and the builder brings it to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit` has it brought. Where the user has the audit start again, add `--afresh` to `--pack-shares`, so no kept answer is taken as good.

## The audits

Every reading check an audit of the specs makes, with what it reads, what one judgment is about, what is read with it and where its method stands. The table is a view the script writes from `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` and `specs/methodology/semantic-check-methods/reading-units.md § Reading Units`, which stay the homes of what it holds.

**Reference Key:** Check \
**Required:** Reads, Unit, Method

| Check | Reads | Unit | Read With | Found By | Method |
|---|---|---|---|---|---|
| Directory summary currency | `canon-specs`, `application-specs` | each file a directory's `index.md` summarizes or its `architecture.md` describes, code aside. In a targeted audit, each section of an `architecture.md` the change touched is a unit too | For a file, its row of its directory's `index.md` and the `architecture.md` describing it. For a section, each place saying the same as a passage the change touched in the section | For a file, its directory. For a section, the search by meaning, asked by each such passage in its own words, taking the first five places it finds outside the section | `specs/methodology/semantic-check-methods/directory-summary-currency.md` |
| Counterpart currency | `application-specs` | each product file, and each technical file no product file's `technical-specs` names | each technical file its `technical-specs` names | the product file's `technical-specs` list | `specs/methodology/semantic-check-methods/counterpart-currency.md` |
| Scenario coverage | `application-specs` | each product file |  |  | `specs/methodology/semantic-check-methods/scenario-coverage.md` |
| Where a rule lives | `canon-specs`, `application-specs`, `other` | each unit of `AGENTS.md`, of `specs/AGENTS.md`, of each spec and of each skill's files | each place saying the same as a passage of the unit, a place citing the unit among them | the search by meaning of `.ai/skills/search-spec-of-record-scope/`, asked by each passage of the unit in its own words, its first five places outside the unit. A pair is one judgment, whichever of its sides the search was asked by | `specs/methodology/semantic-check-methods/where-a-rule-lives.md` |
| Whether the home holds the fact | `canon-specs`, `application-specs` | each cited section. Of a file cited whole, the parts saying what the passage citing it says | each passage citing it, a check's Enforces cell aside. In code, the passage is the unit of code the spec annotation covers | the search for citers. For a file cited whole, the search by meaning, asked by the citing passage in its own words and narrowed to the file. The units holding the first three places it finds make the cited side. Where it finds none, the whole file does | `specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md` |
| Ordinals and counts | `canon-specs`, `application-specs`, `documentation` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name |  |  | `specs/methodology/semantic-check-methods/ordinals-and-counts.md` |
| Markup | `canon-specs`, `application-specs`, `documentation`, `other` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name |  |  | `specs/methodology/semantic-check-methods/markup.md` |
| Glossary terms | `canon-specs`, `application-specs`, `documentation` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name, each entry of the glossary among them |  |  | `specs/methodology/semantic-check-methods/glossary-terms.md` |
| Construct choice and form | `canon-specs`, `application-specs` | each unit of every spec, of `specs/AGENTS.md` and of each skill's files, every form template aside, a skill's or the core canon's |  |  | `specs/methodology/semantic-check-methods/construct-choice-and-form.md` |
| Placement | `canon-specs`, `application-specs` | each file of the specs | its directory's `index.md`, and, for a file of the product side, the product `architecture.md` | the file's directory | `specs/methodology/semantic-check-methods/placement.md` |
| Finished style | `canon-specs`, `application-specs`, `documentation`, `other` | each unit of the specs and the documentation. For `specs/methodology/spec-style/clear-prose.md § Clear Prose`, each unit of both `AGENTS.md` files too. For `specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`, each unit of both `AGENTS.md` files and of every skill too. For `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Where a Citation Sits`, each unit of every skill too |  |  | `specs/methodology/semantic-check-methods/finished-style.md` |
| Agent agnostic | `canon-specs`, `other` | each unit of both `AGENTS.md` files, of each registered skill, of the project's `.gitignore` and of the helpers that what Spec of Record adds to the root `AGENTS.md` names |  |  | `specs/methodology/semantic-check-methods/agent-agnostic.md` |
| Skill form | `canon-specs`, `fixture-files` | each unit of `specs/methodology/skills/registered-skills.md`, of `specs/methodology/skills/authoring-a-skill.md`, of each registered skill, of the code the skills share and of each file of the tests that is no fixture file. Each fixture of the fixture files, and the index of the fixture files. The states of `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`. The steps of `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`. The Check Role records of `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`. Each section a record section of `Script Checks` or `Semantic Checks` stands under | for a fixture, every test reading it, all together in one judgment and each test once whatever its cases | the tests reading a fixture, found as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` has them found | `specs/methodology/semantic-check-methods/skill-form.md` |
| Diagram currency | `canon-specs`, `application-specs` | each diagram | each section its Sources list names, and its host | the diagram's Sources list | `specs/methodology/semantic-check-methods/diagram-currency.md` |
| Principles held | `canon-specs`, `application-specs` | each unit of every spec, of `specs/AGENTS.md`, of each skill's files and of the code the skills share. Each check the audit makes reads those units by the Unit the check's record gives |  |  | `specs/methodology/semantic-check-methods/principles-held.md` |
| Feedback received | `canon-specs` | each unit of every Markdown file of the methodology, of `specs/AGENTS.md` and of each skill, the tests' folder aside. Each check the audit makes reads those units by the Unit the check's record gives |  |  | `specs/methodology/semantic-check-methods/feedback-received.md` |

## The report

In a design's apply, the builder takes in the run's findings, and its review observations with them, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. It triages the findings against the design's changes, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit read.

A report carries the warnings the script listed for the run's files, and each candidate examined and declined, in the parts `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` gives it. A warning is what `specs/methodology/modeling-constructs.md § Constructs § Constraint` has a rule kept by nothing listed as, and is never a finding. A declined candidate had the shape of a defect and turned out not to be one, and the report holds the reason it failed the test. This record is neither padding nor optional. The expensive half of an audit is arriving at the judgment that something suspicious is correct. A report that keeps only the findings throws that half away, so the next run pays for it again and may reach the opposite answer. Declining a candidate in writing is also what makes an over-eager audit reviewable: a reader can check a rejection as easily as a finding.

A report's review observations (`specs/methodology/glossary/glossary.md`) are what a reader noticed beyond its share. They stand in the report's `## Review Observations` part, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` has the report hold them. A run in a design's apply has the builder's triage hold each as `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report` has a run's review observations held. The builder sifts each as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a review observation sifted.

Keep the shares, the answers files and the case evidence beside the report. Preserve its evidence under `specs/methodology/working-files/check-evidence.md § Check Evidence`. The kept answers stand in this skill's scratch space in the main project, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer` has them kept. Clear a superseded report, and its evidence with it, only once no work needs the run, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space` has a skill clean its stale output.

In a design's apply, its builder settles each finding as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit's findings settled. Outside a design's apply, a finding becomes a design document (`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`) rather than an edit. The design goes through the Design, Refactor, Refine process (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`). `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits` says when a small finding may be applied directly instead. `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` says what becomes of a fault an audit missed.

## Running one

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` covers who reads an audit's findings, how their evidence is judged and how they are triaged. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]` says who makes an audit and what each reader is given. `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` says who runs one. The user settles the sub-scopes of a design's audit, targeted or full, as `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles` has them settled.

## Scoping a run

A run chooses no unit. The script lists the run's judgments, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has them listed.

## What the script checks

The script checks the conditions in `specs/methodology/audit-script-checks.md § Audit Script Checks`.

**The script's scope.** The pre-pass, `--check-scope`, reads the operative files (`specs/methodology/glossary/glossary.md`) that `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` names, the application's code and the tests' folder aside. These files are the script's scope. The shared listing of operative files finds the Markdown among them. It takes each spec that the index tables name, from `specs/index.md` down, and each Markdown file of the other places the scope names. The pre-pass also reads the code of each registered skill and the code the skills share. One check reads the project's `.gitignore`: the check that keeps the working files out of version control.

**Candidates.** `--list-candidates` lists places to read for these audits:
- Ordinals and counts
- Markup
- Glossary terms
- Counterpart currency
- Construct choice and form
- Finished style
- Agent agnostic
- Skill form

The candidates print apart from the findings. A candidate list decides nothing (`specs/methodology/glossary/glossary.md`).

**A run's sub-scopes.** Given `--sub-scope` with one or more of the sub-scopes `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` has an audit given, `--check-scope` reports only the findings and warnings lying in those sub-scopes' files, and `--list-candidates` lists only the candidates lying in them, each file placed as the tree places it for a run. Its checks still run over the whole of the script's scope, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has a script check read. A file inside the selected sub-scopes can contain a broken citation to a file outside them. Given no sub-scope, it reports every finding, warning and candidate.

### Which Script Checks a File

The pre-pass reads no working file, as `specs/methodology/scope/rules-and-skills.md § Rules and Skills` has no audit read one. Which script checks a file is decided by the kind of file it is. A specs audit's working file is a share, an answers file, the kept answers or a report no design's log names.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file \
**Input Values:**
  - The file: "a file of the script's scope", "the application's code", "a fixture file or another file of the tests' folder", "a design's plan", "a report a design's log names", "a specs audit's working file", "a code audit's report no design's log names", "the follow-up list", "a survey's brief", "any other working file"

| The file | Checked By |
|---|---|
| "a file of the script's scope" | this skill's `--check-scope` |
| "the application's code" | the script of `.ai/skills/audit-spec-implementation/` |
| "a fixture file or another file of the tests' folder" | the `--check-tests` of `.ai/skills/design-specs/` and `.ai/skills/implement-specs/`, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run` has those checks made |
| "a design's plan" | the script of the skill that writes it, `.ai/skills/design-specs/` or `.ai/skills/implement-specs/` |
| "a report a design's log names" | the `--check-handed-back`, `--take-up-report`, `--check-settled-report` and `--stamp-settled-report` of `.ai/skills/design-specs/` and `.ai/skills/implement-specs/`, as `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks` has a report checked |
| "a specs audit's working file" | this skill's `--join-answers` |
| "a code audit's report no design's log names" | the `--check-report` of `.ai/skills/audit-spec-implementation/` |
| "the follow-up list" | the `--check-follow-ups` of `.ai/skills/manage-follow-ups/` |
| "a survey's brief" | the `--check-brief` of `.ai/skills/survey-project-for-specs/` |
| "any other working file" | no script |

## What is deliberately not audited

**Scenario coverage by script.** No script checks which sections need scenarios, or whether a scenario's Given needs an actor. Each turns on what the text means, which `specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest` leaves to an agent. The Scenario coverage audit reads for both. See example `§ What is deliberately not audited § Example of treating every heading as a capability`. See example `§ What is deliberately not audited § Example of requiring an actor in every Given`.

**Migration fidelity.** No audit compares a migration's source statements with the statements they were rewritten as. Migrations are rare enough that a written method would be exercised about once, and one exercise is not enough to generalize a method from. Brief the comparison directly when a migration happens.

### Example of treating every heading as a capability

#### Example Introductions

**Records:**
  - **Name:** treating-every-heading-as-a-capability \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Determine which sections make a capability promise. \
    **Warning Sign:** It reports overviews and definitions as missing scenarios. \
    **Consequence:** The reported headings make no promises requiring scenarios.

#### Specimen

A check requires a `Test Scenarios` child on every product heading.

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

**Not every backtick span containing a section token is a citation.** A rule that discusses the token, or shows a forbidden heading form as an example, mentions the token rather than using it. The script treats a span as a citation only where it takes a form `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation` gives. See example `§ Traps worth knowing § Example of recognizing a citation span`.

The script leaves every other span alone. Before it looks for a token outside a span, it strips every inline span. This skill's own documentation tripped that check on its first run. That is the most direct evidence available that the distinction is needed.

**A fenced block's content is set aside unless a check's row says it reads the block.** The rows are those of `specs/methodology/audit-script-checks.md § Audit Script Checks`. A citation shown inside a fenced block is an illustration, and the citation checks do not read it. A `markdown` block is read as `specs/methodology/spec-style/markdown.md § Markdown` has it read.

**A mermaid block does not begin with `flowchart`.** Front matter opens it, as `specs/methodology/diagrams.md § Diagrams` has a diagram's source name its layout engine. Look for the declaration before the first node. See example `§ Traps worth knowing § Example of checking just the first line of a diagram`.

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
    **Expected Behavior:** Read a span as a citation only where it takes a citation's form.

#### Specimen

The span naming a file and a section is a citation. The span holding the token alone mentions it:

```text
A parcel is priced as `path/to/file.md § Parcel Rate` has it.
A heading never holds the token ` § `.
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

A valid diagram starts with a config block. A checker requires `flowchart` on its first line.
