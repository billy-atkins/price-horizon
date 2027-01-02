---
name: audit-specs
description: Audit the specs and the skills that govern them. Use after a change or to check current files. Check summaries, scenarios, citations, rule ownership, constructs, diagrams, placement, wording and coverage. The script checks the files first. Readers judge the remaining questions.
---

# Auditing the specifications

The methodology and `specs/AGENTS.md` govern the files in Spec of Record's scope, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets. This skill checks that those rules held, and leaves the application's code to `.ai/skills/audit-spec-implementation/`. The checking splits into separate jobs.

A script decides whether a reference resolves, whether a front matter list is sorted and whether a fenced block is well-formed. Everything that has gone wrong here was a statement that resolved perfectly and was wrong anyway. A blueprint omitting the security control its own directory calls primary passes every mechanical check ever written.

The audits are the substance. The script is a pre-pass.

    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope                 # from the project root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --root <path>   # an explicit root
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope --sub-scope core-canon documentation  # only the findings in those sub-scopes' files
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates             # places for the reading audits that use them
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --list-candidates --detail    # every Clear Prose candidate, not only their count for each file
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --pack-shares REPORT --sub-scope core-canon  # Standard on the core canon
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --pack-shares REPORT --sub-scope core-canon --base REVISION  # a targeted audit: the judgments the change since REVISION raises
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --join-answers REPORT       # take in the readers' answers, keep the good ones, write the report
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --show-share SHARE --piece 2  # for a share's reader: one piece of what it reads, the first unless named
    python -B .ai/skills/audit-specs/scripts/audit-specs.py --show-share SHARE --piece-stream  # one piece number per line for one reader

## These audits assume an agent

Each audit asks what the files do not encode. A script cannot judge whether a summary is still true. A person can, but a person does it by sampling, with attention that degrades across a long directory. No one agent holds the whole of an audit either. So the reading is cut into judgments (`specs/methodology/glossary/glossary.md`). The judgments are shared among fresh readers, as `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has an audit run.

## Workflow

Whoever runs the audit follows this Workflow's steps. A reader follows its brief alone.

**Start from the entry point.** Read `specs/AGENTS.md`, then `specs/methodology/glossary/glossary.md`, as `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` has an agent load them. From here to the run's end, leave unread what `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has whoever runs an audit leave unread. The script finds the audited files, as `§ What the script checks` has them found.

**Settle the request.** Use `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` to choose the default for the caller. Show the file boundary under `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`. Present the readings separately under `specs/methodology/semantic-check-methods/reading-units.md § Reading Units`. Offer each applicable addition and Select all. Explain any requested addition that has no work. For a release, offer `--depth deep --include index-descriptions architecture` to check both kinds of summary. For a baseline assembled in batches, recommend repeated rules because different batches can assign the same decision to different places.

**Choose additional readings.** Explain the coverage of the selected run under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`.

**Reference Key:** Addition \
**Required:** Risk

| Addition | Risk |
|---|---|
| `repeated-rules` | Different places give the same rule conflicting answers |
| `citation-support` | A cited section omits the fact attributed to it |
| `index-descriptions` | A directory or fixture index sends a reader to the wrong source |
| `architecture` | An overview contradicts its sources or omits a major relationship |
| `skill-scripts` | A script diverges from the rule it implements |
| `tests-and-fixtures` | Tests or their fixtures give misleading evidence |

**Run the pre-pass.** Run `--check-scope` with the `--sub-scope` options for this run under `§ What the script checks`. This leaves the readers free to judge what the files alone cannot decide.

**Choose the report destination.** Choose `REPORT` under `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`. For a design, use the path recorded under `specs/methodology/working-files/design-log-entry.md § Design Log Entry`.

**Pack the reading.** For a design, use the dispatch arguments in `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Running the Owed Audits`. For repair verification, keep earlier findings with the caller under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`.

For a standalone run, use `--pack-shares REPORT --sub-scope SCOPE ...`. Get any comparison base under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`. Choose the additional arguments by these questions.
- **Run.** The reading the caller chose.
- **All additions?** Whether the caller selected all additions together.
- **Verifies repairs?** Whether the caller requested a comparison with an earlier report.
- **Earlier revision available?** Whether the script can recover the earlier report's revision.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Run, All additions?, Verifies repairs?, Earlier revision available? \
**Input Values:**
  - Run: "Standard", "Deep", "Targeted"

| Run | All additions? | Verifies repairs? | Earlier revision available? | Additional arguments |
|---|---|---|---|---|
| "Standard" | - | - | - | `--depth standard` |
| "Deep" | true | - | - | `--depth deep --all` |
| "Deep" | false | - | - | `--depth deep` with `--include KEY` for each chosen addition |
| "Targeted" | - | false | - | `--base REVISION` |
| "Targeted" | - | true | true | `--verify EARLIER_REPORT` |
| "Targeted" | - | true | false | `--base REVISION --verify EARLIER_REPORT` with the user's chosen known base |

On recovery, retain the original report reference, its evidence identity and the resolved base. For a current reading chosen in place of an unavailable comparison, identify the gap. Run the passes under `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`. The script checks each delivery and return under `specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks`.

**Measure preparation and delivery.** While preparation or joining runs, the script reports the active phase, elapsed seconds and work counts every 15 seconds. It writes these updates to standard error. For timing diagnostics, set `SPEC_OF_RECORD_AUDIT_TIMINGS` to a dedicated JSON Lines file in the audit scratch directory. The script appends one record per operation with counts, elapsed time and process CPU time in nanoseconds. Phases include nested work. Process time excludes search workers. It also appends the periodic observations to the same path with `.progress.jsonl` added, so an interruption leaves the last observed phase available. Leave the variable unset for progress on standard error alone.

**If preparation cannot read a file.** Take in the refusal under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Follow `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` for the incomplete attempt. In a design, return the interruption to the caller for the retry decision. Use a fresh report path for a retry.

**Establish the script cases.** The packing lists the script cases the run owes, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage` has them owed. Set `SPEC_OF_RECORD_AUDIT_REPORT` to the report path for one invocation of the design script's `--check-tests` with no file arguments. The design script reads the case list from that run's packing. It verifies earlier results for this revision and runs the outstanding cases. It writes Case Results beside the report as `.cases.json`. Preserve those filenames and verification records, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Case Result` has a case's result kept. Take in a failing case as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Start a reader for each share.** Start a fresh cold agent for each share with the brief `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Reader's Brief` holds, as that section has a reader started. Start no more readers at once than `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share` allows.

**A reader makes each reading as the methodology has it made.** Each reader's brief sends it to its methods. A reader applies the common reading rules in `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`. It compares a summary with its source as `specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source` has it. It judges each judgment of its share by its check's method, over the unit and the place the share hands it. `specs/methodology/semantic-check-methods/reading-units.md § Reading Units` gives each check its unit.

The methods a share names:
- `specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`
- `specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions`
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

**Join the answers.** Once every reader of the pass has ended, run `--join-answers REPORT`. Where it packs shares again, start a reader for each and join again, until the passes end as `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` has them end. Each join takes in what the readers wrote since the last one. So run it once more where a reader wrote after the run ended. Take in a refusal to join as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Follow `§ Workflow § A Refused Join` to determine when the run needs fresh preparation.

**Hand the report on.** The script writes `REPORT` as the run ends, in the parts `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` gives it. Write no part of it yourself. In a design's apply, the builder takes the report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Where the report names judgments unanswered, the audit is unfinished, and the builder brings it to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit` has it brought. For a standalone run the user chooses to start again, add `--afresh` to `--pack-shares`, so no kept answer is taken as good.

**After repairs.** Offer verification of the changed work against the preserved state. Follow `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report` for what it establishes. After the independent reading, give the caller the comparison. A builder receives it under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. A finding never authorizes an edit by itself. Keep the earlier evidence for as long as a comparison or decision needs it.

### A Refused Join

`--join-answers` checks the packing format, inventory, revision and freshness of the run. It verifies the delivery of each share with new answers. For an ended run it also checks whether the same judgments remain outstanding. In Join the answers, check the proposed recovery against the reason the script reports before starting another run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reason \
**Input Values:**
  - Reason: "incompatible packing format", "changed or incomplete evidence", "answers predate the fresh attempt", "changed delivery"

| Reason | Action |
|---|---|
| "incompatible packing format" | pack a run with the current script |
| "changed or incomplete evidence" | restore complete inputs and pack a run over the current files |
| "answers predate the fresh attempt" | use the fresh attempt |
| "changed delivery" | prepare a new run with intact shares |

## The audits

Every reading check an audit of the specs makes, with what it reads, what one judgment is about, what is read with it and where its method stands. The table is a view the script writes from `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` and `specs/methodology/semantic-check-methods/reading-units.md § Reading Units`, which stay the homes of what it holds.

**Reference Key:** Check \
**Required:** Reads, Unit, Method

| Check | Reads | Unit | Read With | Found By | Method |
|---|---|---|---|---|---|
| Directory summary currency | `canon-specs`, `application-specs` | each file a directory's `architecture.md` describes, code aside | the `architecture.md` describing it | the directory tree | `specs/methodology/semantic-check-methods/directory-summary-currency.md` |
| Index descriptions | `canon-specs`, `application-specs`, `fixture-files` | each file or subdirectory an index describes, a subdirectory by its own index | its row in the directory index | the directory and the fixture index tables | `specs/methodology/semantic-check-methods/index-descriptions.md` |
| Counterpart currency | `application-specs` | each product file and each technical file absent from all product lists | each counterpart identified by either file | the product file's `technical-specs` list and the technical file's product reference | `specs/methodology/semantic-check-methods/counterpart-currency.md` |
| Scenario coverage | `application-specs` | each product file, including whether its examples of current behavior can occur |  |  | `specs/methodology/semantic-check-methods/scenario-coverage.md` |
| Where a rule lives | `canon-specs`, `application-specs`, `other` | each unit of `AGENTS.md`, of `specs/AGENTS.md`, of each spec and of each skill's files | each place saying the same as a passage of the unit, a place citing the unit among them | the search by meaning of `.ai/skills/search-spec-of-record-scope/`, asked by each passage of the unit in its own words, its first five places outside the unit. Further reading that reaches either side includes the pair, even when only the other side led to its discovery | `specs/methodology/semantic-check-methods/where-a-rule-lives.md` |
| Whether the home holds the fact | `canon-specs`, `application-specs` | each cited section of a file in Spec of Record's scope. A path named to exclude it supplies no text for comparison. Of a file in scope cited whole, the parts saying what the passage citing it says | each passage citing it, a check's Enforces cell aside. In code, the passage is the unit of code the spec annotation covers | the search for citers. For a whole file, use `specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Script References` | `specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md` |
| Ordinals and counts | `canon-specs`, `application-specs`, `documentation` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name |  |  | `specs/methodology/semantic-check-methods/ordinals-and-counts.md` |
| Markup | `canon-specs`, `application-specs`, `documentation`, `other` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name |  |  | `specs/methodology/semantic-check-methods/markup.md` |
| Glossary terms | `canon-specs`, `application-specs`, `documentation` | each unit of each Markdown file among the operative files (`specs/methodology/glossary/glossary.md`) of the scopes the audit's Reads name, each entry of the glossary among them |  |  | `specs/methodology/semantic-check-methods/glossary-terms.md` |
| Construct choice and form | `canon-specs`, `application-specs` | each unit of every spec, of `specs/AGENTS.md` and of each skill's files, every form template aside, a skill's or the core canon's |  |  | `specs/methodology/semantic-check-methods/construct-choice-and-form.md` |
| Placement | `canon-specs`, `application-specs` | each file of the specs except a directory index, and each optional authoring skill description in the application stack | for a file, its directory's `index.md` and, on the product side, the product `architecture.md`. For a description, the passages defining its terms across the stack, including earlier context for moved or removed definitions | files by directory and descriptions by the application stack document. Include surviving descriptions affected by a change on either side | `specs/methodology/semantic-check-methods/placement.md` |
| Finished style | `canon-specs`, `application-specs`, `documentation`, `other` | each unit of the specs and the documentation. For `specs/methodology/spec-style/clear-prose.md § Clear Prose`, each unit of both `AGENTS.md` files too. For `specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`, each unit of both `AGENTS.md` files and of every skill too. For `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Where a Reference Sits`, each unit of every skill too |  |  | `specs/methodology/semantic-check-methods/finished-style.md` |
| Agent agnostic | `canon-specs`, `other` | each unit of both `AGENTS.md` files, of each registered skill, of the project's `.gitignore` and of each helper named in what Spec of Record adds to the root `AGENTS.md` |  |  | `specs/methodology/semantic-check-methods/agent-agnostic.md` |
| Skill form | `canon-specs`, `fixture-files` | each unit of `specs/methodology/skills/registered-skills.md`, of `specs/methodology/skills/authoring-a-skill.md`, of each registered skill, of the code the skills share and of each test file outside the fixtures folder. Each fixture of the fixture files. The states of `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`. The steps of `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`. The Check Role records of `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`. Each section with a Check Reference and the checks it identifies | for a fixture, every test reading it, all together in one judgment and each test once whatever its cases | the tests reading a fixture, found as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` has them found | `specs/methodology/semantic-check-methods/skill-form.md` |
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

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` covers who reads an audit's findings, how their evidence is judged and how they are triaged. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]` says who makes an audit and what each reader is given. `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run` says who runs one.

## Scoping a run

A run chooses no unit. The script lists the run's judgments, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has them listed.

## What the script checks

For the selected sub-scopes, the scope check lists the path and physical line count of each script above the threshold in `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill [Report: Long scripts]`. This information has no effect on findings, warnings or exit status.

The script checks the conditions in `specs/methodology/audit-script-checks.md § Audit Script Checks`.

**The script's scope.** The pre-pass, `--check-scope`, reads the operative files (`specs/methodology/glossary/glossary.md`) that `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` names, the application's code and the tests' folder aside. These files are the script's scope. The shared listing of operative files finds the Markdown among them. It takes each spec that the index tables name, from `specs/index.md` down, and each Markdown file of the other places the scope names. The pre-pass also reads the code of each registered skill and the code the skills share. One check reads the project's `.gitignore`: the check that keeps the working files out of version control.

**Reusing the file checks.** The pre-pass runs the checks afresh and saves the findings and warnings before filtering the display. When joining answers, `--join-answers` always checks the Git ignore rules. It decides whether to use the saved file checks by these questions.
- **Record intact?** Whether the saved record has the expected form and its contents match its receipt.
- **Files match?** Whether the paths and contents of all files the checks can read match the saved inputs.
- **Tracked paths match?** Whether version control tracks the same paths.
- **Checker matches?** Whether the checker is unchanged.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Record intact?, Files match?, Tracked paths match?, Checker matches? \
**Default Output:** rerun the file checks

| Record intact? | Files match? | Tracked paths match? | Checker matches? | File checks |
|---|---|---|---|---|
| true | true | true | true | use the saved findings and warnings |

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

**A run's sub-scopes.** Given `--sub-scope` with one or more of the sub-scopes `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` has an audit given, `--check-scope` reports only the findings and warnings lying in those sub-scopes' files. `--list-candidates` then lists only the candidates lying in them. Which sub-scope a file lies in is as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes` places it for a run. The script's checks still run over the whole of the script's scope, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has a script check read. A file inside the selected sub-scopes can contain a broken reference to a file outside them. Given no sub-scope, it reports every finding, warning and candidate.

**Files outside the script's scope.** The pre-pass reads no working file, as `specs/methodology/scope/rules-and-skills.md § Rules and Skills` has no audit read one. `--join-answers` checks the working files of a specs audit itself: its shares, its answers files, the kept answers and its report. What checks every other file is as `specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Checks a Rule` has it. For the tests' folder, its fixture files among them, it is as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run` has it.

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

**Lineages start below the file's title.** `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference` states this. See example `§ Traps worth knowing § Example of including the file title in a section's Spec of Record address`.

**Not every backtick span containing a section token is a Spec of Record address.** A rule that discusses the token, or shows a forbidden heading form as an example, mentions the token rather than using it. The script treats a span as a Spec of Record address only where it takes a form `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form` gives. See example `§ Traps worth knowing § Example of recognizing a Spec of Record address span`.

The script leaves every other span alone. Before it looks for a token outside a span, it strips every inline span. This skill's own documentation tripped that check on its first run. That is the most direct evidence available that the distinction is needed.

**A fenced block's content.** The script sets it aside unless a check's row in `specs/methodology/audit-script-checks.md § Audit Script Checks` says the check reads the block. A Spec of Record address shown inside a fenced block is an illustration, and the checks of references do not read it. A `markdown` block is read as `specs/methodology/spec-style/markdown.md § Markdown` has it read.

**A `mermaid` block's opening.** The block does not begin with `flowchart`. Front matter opens it, as `specs/methodology/diagrams.md § Diagrams` has a diagram's source name its layout engine. Look for the declaration before the first node. See example `§ Traps worth knowing § Example of checking just the first line of a diagram`.

### Example of including the file title in a section's Spec of Record address

#### Example Introductions

**Records:**
  - **Name:** including-the-file-title-in-a-sections-spec-of-record-address \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Start the section lineage below the file title. \
    **Warning Sign:** Every same-file reference failed together. \
    **Consequence:** Reviewers saw many broken links where one parser assumption was wrong.

#### Specimen

The original parser built every lineage from the level-one title.

### Example of recognizing a Spec of Record address span

#### Example Introductions

**Records:**
  - **Name:** recognizing-a-spec-of-record-address-span \
    **Purpose:** Example to follow \
    **Expected Behavior:** Read a span as a Spec of Record address only where it takes the form of one.

#### Specimen

The span naming a file and a section is a Spec of Record address. The span holding the token alone mentions it:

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
