---
name: verify-spec-implementation
description: Check that code truthfully carries out the application specs governing it. Use after implement-specs has written code and made its self-review, as the audit in a design changing code's apply, or whenever the code may have drifted from its specs. Its script first checks every app-spec annotation in the application's code, and lists the spec sections no code cites and the files citing none; then a cold reading judges whether each unit does what it cites and whether unannotated code is wiring, and reads the technical overview's account of the code against the code. It reports what it finds and changes nothing.
---

# Verifying the code against its specs

This skill is to code what `audit-specs` is to the specs. It is the independent check that runs once the builder's self-review is done, never the builder reading its own work. This skill reads. It does not run the project's tests, which a project runs as its own pipeline sets. A run is the skill's full run over every code root, the same whether or not a design came before it, and it names no design, as `specs/AGENTS.md § Design, Refactor, Refine § An Audit` has an audit.

## Workflow

Each step applying a rule carries its point-of-use citation (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`). The script is `scripts/verify-spec-implementation.py`, the only one this skill runs. Run it from the project root, as `python .ai/skills/verify-spec-implementation/scripts/verify-spec-implementation.py --check-annotations`. Its `--help` gives its actions.

### Start from the entry point

Read `specs/AGENTS.md` and `specs/methodology/glossary/glossary.md` before any step. Descend only as far as a step needs, per `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`.

### Find the application's code

Read the code roots the technical specs' stack document, `stack.md` or the files of a folder named for it, names, per `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`. `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` has those roots hold the application's code. The script reads them the same way. A project with no stack document, or with none naming a code root, has no code this skill can find. Present that to the user as a gap in the specs, and verify nothing.

### Run the script first

`scripts/verify-spec-implementation.py --check-annotations` reports each annotation in the code roots that does not follow `specs/methodology/code.md § Citing the Specs From Code`, or the form `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code` gives it:
- a malformed line;
- a citation naming no section or file that exists;
- a citation of anything but a product or technical spec;
- a list out of order.

It also reports a code root the stack names that does not exist, read from the stack as `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` has a code root named. `--list-candidates` lists the spec sections no annotation cites and the files in the code roots carrying none. These are places for the reading to look, and the list decides nothing.

### Stop at annotations out of sync

Where the script's findings show existing annotations out of sync with the specs, read them against `specs/methodology/code.md § Changing Code`. That section says when they stop the work and how the work resumes. Here the stop comes before any reading. Present the findings to the user for triage, and verify nothing further until the user's fix is applied. Then run the script again. A run reads every annotation alike. Where it runs in a design changing code's apply, the builder, reading the report against the design's changes, tells the annotations that design wrote from existing ones, and settles their findings as `§ Workflow § Report, and settle as an audit` says.

### Read the code against its specs

Make this reading as `specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs` has it made. It reads each annotated unit against the sections the unit cites, each file the script lists as citing no spec, each section the script lists as cited by no code, and the code's spelling. Report each breach of American English you find, as `specs/AGENTS.md § Design, Refactor, Refine § An Audit` has an audit report a rule reaching only what a change writes.

### Read the technical overview against the code

Make this reading as `specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code` has it made. Report what the overview says that the code does not bear out.

### Report, and settle as an audit

Write the report to `.ai/tmp/verify-spec-implementation/`, one file per run, clearing an earlier report of the same scope, per `specs/methodology/working-files/main.md § The Working Files`. Name each finding with its file, its line, what it fails, and the rule or spec it fails. Report what you noticed beyond the checks you ran as review observations (`specs/methodology/glossary/glossary.md`), apart from the findings and uncounted, in the report's `## Review Observations` part, as `specs/methodology/working-files/main.md § A Check's Report` has an audit run's report hold them. A run in a design changing code's apply reports its findings as any run does. Its report is the builder's, who triages each finding against the design's changes, as `specs/AGENTS.md § Design, Refactor, Refine § An Audit` has an audit read, and settles it with the user by `specs/methodology/working-files/main.md § A Design Document § Changes After Approval`, applying `specs/AGENTS.md § Design, Refactor, Refine § Settling a Round § The Test` where that section applies it. A finding the design did not cause is sorted as not caused by `specs/AGENTS.md § Design, Refactor, Refine § Settling a Round § The Test`, which drops none, and goes to the user by the rows of `specs/methodology/working-files/main.md § A Design Document § Changes After Approval` settling a finding not caused. The builder's triage holds each review observation as a finding of its own and sifts it, as `specs/AGENTS.md § Design, Refactor, Refine § Who Decides` has a review observation sifted.

## The checks

Each check names the section it enforces (`specs/methodology/scope/rules-and-skills.md § Rules and Skills`).

**Reference Key:** Check \
**Required:** How, Enforces

| Check | How | Enforces |
|---|---|---|
| Annotations | `--check-annotations`, then reading | `specs/methodology/code.md § Citing the Specs From Code` |
| Governed code and wiring | reading, from `--list-candidates` | `specs/methodology/code.md § Governed Code and Wiring Code` |
| Tests | reading | `specs/methodology/code.md § Tests` |
| American English in code | reading the code in every code root | `specs/methodology/code.md § Changing Code` |
| Revise, Never Patch | reading the code in every code root, by `specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]` | `specs/AGENTS.md § Constitutional Principles § Revise, Never Patch` |
| The technical overview's account of the code | reading | `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views` |
