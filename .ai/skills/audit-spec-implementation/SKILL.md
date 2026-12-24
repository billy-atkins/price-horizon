---
name: audit-spec-implementation
description: Check that code truthfully carries out the application specs governing it. Use after implement-specs has written code and made its self-review, as the audit in a design changing code's apply, or whenever the code may have drifted from its specs. Its script first checks every app-spec annotation in the application's code, and lists the spec sections no code cites and the files citing none; then a cold reading judges whether each unit does what it cites and whether unannotated code is wiring, and reads the technical overview's account of the code against the code. It reports what it finds and changes nothing.
---

# Auditing the code against its specs

This skill is to code what `audit-specs` is to the specs. It is the independent check that runs once the builder's self-review is done, never the builder reading its own work. The project runs its application tests as its own pipeline sets. The auditor runs each offline eval declared for the code audit and grades the outcome under `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Agent Evaluations`. It records the trial under `specs/methodology/working-files/check-evidence.md § Check Evidence § Graded Trial`. A run is targeted or full, and is given no design, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit.

## Workflow

Each step applying a rule carries its point-of-use citation (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`). The script is `scripts/audit-spec-implementation.py`, the only one this skill runs. Run it from the project root, as `python .ai/skills/audit-spec-implementation/scripts/audit-spec-implementation.py --check-annotations`. Its `--help` gives its actions.

### Start from the entry point

Read `specs/AGENTS.md` and `specs/methodology/glossary/glossary.md` before any step. Descend only as far as a step needs, per `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`.

### Find the application's code

Run `--check-annotations`. It reads the application's code roots from the technical specs' stack document, where `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` has them named. Those roots hold the application's code, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` has it.

Where it reports no stack file naming a code root, the project has no code this skill can find. Present that to the user as a gap in the specs, and tell the caller why the audit cannot proceed. `§ Workflow § Run the script first` says what else it reports.

### Run the script first

Use the caller's exact `REPORT` path or, for a standalone run without one, choose a fresh Markdown file in this skill's scratch space as `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` directs. For a design audit, `REPORT` belongs under `.ai/tmp/audit-spec-implementation/` per `specs/methodology/working-files/design-log-entry.md § Design Log Entry`.

Run `--prepare-assignment REPORT` to prepare the inventory under `specs/methodology/working-files/check-evidence.md § Check Evidence`. For a targeted code audit add `--base REVISION`, and the assignment uses the change since that revision. Where you are given a full code audit's report, add `--full-run FULL_REPORT` too. The assignment then leaves that audit the units it names it as accounting for, as `specs/methodology/working-files/check-evidence.md § Check Evidence` has a targeted code run assigned. Handle preparation failure under `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`. Assign the inventory's readings under `specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment`.

In a targeted run, assess each assigned rule comparison before extending the reading. Compare both versions independently under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`. Record the decision and its basis under `specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`. Keep each judgment the assignment holds due. Account for each additional place examined against the changed obligation alone.

`--check-annotations` holds each annotation in the code roots to `specs/methodology/code.md § Citing the Specs From Code`. It holds the annotation's form to `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code`. What it reports of an annotation:
- a malformed line;
- a citation naming no section or file that exists;
- a citation of anything but a product or technical spec;
- a list out of order.

It also reports a code root the stack names that does not exist, read from the stack as `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` has a code root named. `--list-candidates` lists the spec sections no annotation cites and the files in the code roots carrying none. The reading takes both as `specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs` has a candidate list taken.

### Stop at annotations out of sync

Where the script's findings show existing annotations out of sync with the specs, read them against `specs/methodology/code.md § Changing Code`. Follow that section for the pause and resumption. Tell the caller when reading pauses. If correction changes the revision, obtain a fresh assignment under `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` before restarting the annotation check. A run reads every annotation alike. Where it runs in a design changing code's apply, the builder takes the report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Reading it against the design's changes, the builder tells the annotations that design wrote from existing ones, and settles their findings as `§ Workflow § Report, and settle as an audit` says.

### Read the code against its specs

Make this reading as `specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs` has it made, over what the assignment gives you and the lists `--list-candidates` prints. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` says what a targeted run reports a breach it meets as.

### Read the technical overview against the code

Make this reading as `specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code` has it made.

### Report, and settle as an audit

Write the report at `REPORT`. Run `--check-report REPORT` under `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]`. Follow `specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back` for any gap and for hand-back.

Name in each finding the rule or spec it breaks and the place breaking it, as `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check` has a finding name both. A place in code is its file and its line.

Report what you noticed beyond the checks you ran as review observations (`specs/methodology/glossary/glossary.md`), apart from the findings and uncounted, in the report's `## Review Observations` part, as `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report` has an audit run's report hold them.

A run in a design changing code's apply reports its findings as any run does. Its report is the builder's, who takes it in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The builder triages each finding against the design's changes, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit read. It settles each with the user by `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`, applying `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test` where that section applies it. A finding the design did not cause is sorted as not caused by `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`, which drops none. It goes to the user by the rows of `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval` settling a finding not caused. The builder's triage holds each review observation as `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report` has the triage hold it. The builder sifts each as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a review observation sifted.

## The checks

Read `specs/methodology/code-reading-checks.md § Code Reading Checks` for each check, how it is made and which rules it enforces.
