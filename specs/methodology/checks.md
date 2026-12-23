## Check

A check a skill makes is a test of the files, of the code or of a design against a rule. It is a script check or a semantic check ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), under [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest). A candidate list decides nothing, so it is no check of its own: it belongs to the semantic check it guides. A reading audit of [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) makes the semantic checks of the rules it enforces, over its unit.

Each check a skill makes of a rule the core canon states is a record of one of this type's two concrete types, by how it is made: a [`§ Script Check`](#script-check) or a [`§ Semantic Check`](#semantic-check). The record type holds those checks, and no other. A core-canon operating rule's check is the step applying it, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has it. The user's check is the workflow's steps in which the user reviews the work and approves it or says what should change. Neither is a script check or a semantic check, so neither takes a Check record. The check a skill makes of a rule it keeps takes no Check record either: the rule names it beside it, in the skill, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has it. A Check Role record ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Role`](/specs/methodology/design-workflow/design-refactor-refine.md#check-role)) is no Check record either, since a Check record says what a check tests.

**Where a check stands.** A check's records stand in a record section of its type under the section stating the rule it enforces, placed as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) places any fact. Its Tests says which of the section's rules it holds to, so a reader of the rule finds its checks there. What the checks standing under a section enforce between them is [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills)'s to say. A check holding several rules is split first, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-case-to-a-sentence) has a sentence split. A check left reading several places enforces the rule they share, and stands under that rule's own section. Until a check moves into a record, its entry stands in the table used by the workflows that run it.

**What a record leaves out.** No field of a check states when it runs, how it is made or what it enforces. Its type says how it is made, and the section it stands under says what it enforces. Carried Out By names what carries the check out over a skill's own units, never where a design's work runs it. Where it runs is stated where it runs: a state of the design workflow, a skill's step or the Runs of a Check Role record ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)) running the check cites its record. Until a check's table entry moves into a record, a state or a step running it names that entry. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) decides from its type the scope a check runs over a design's work.

**What a check reads.** A check's Reads names scopes of the tree of scopes, and the check reads the files of the scopes it names. A reading audit names the scopes it reads the same way, in its Reads. [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) sets what each value takes in: a scope names its operative files, and the fixture files take a value of their own. So a check reads a fixture file only where its Reads holds `fixture-files`. No check and no audit names `fixture-files` to judge a fixture by a rule for a spec, since a fixture states nothing and may break such a rule on purpose, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture) has a fixture governed. A check can read fixtures to verify the tests, to judge a changed file under the constitutional principles, or to identify the revision covered by a report. Skill form reads a fixture by the tests' own rule.

**A check's reach.** A code reading audit declares its check reach ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) in its row of [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks). A targeted code audit then reads each check only as far as a change can breach it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each read. The reach it declares is a Reach of this section's table keyed by Reach. A code reading audit whose checks differ in how far they read declares the widest of them, the one the table gives as wider than each other. A semantic check's record declares none. A reading audit of the specs declares none either: what is read with its unit is as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives it.

**Reference Key:** Reach

| Reach | Wider Than |
|---|---|
| `local` | |
| `compared` | `local` |
| `canon-wide` | `local`, `compared` |

Check is an abstract record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), whose fields every check's record gives first:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Checks \
**Modifier:** Abstract \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the check's name, by which a citation names its record |
| Tests | false | true | | text | what holds where the check passes, in a sentence, saying which of its section's rules it holds to |
| Reads | false | true | | text | a list, the scopes the check reads, each item a scope the Scopes table of [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) names, for the operative files that section has a reader of that scope read, `working-files` for the working files, a design document among them; or `fixture-files`, for the fixture files of the tests, which no scope's name takes in |
| Carried Out By | false | true | | text | a list, an item to each skill carrying the check out over its own units: the skill's directory, then its script's flag, or the step or the reading of the skill doing so; never a design script's `--check-work`, which runs the checks over a design's work as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) has them run |

### Script Checks

**Records:**
  - **Name:** audit-check-declares-its-reach \
    **Tests:** each reading audit of [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) declares in its row a Reach of this section's table keyed by Reach \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

## Script Check

Script Check is the record type of a script check ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Its records stand as [`§ Check`](#check) places a check's records, and give the fields that type declares, adding none.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ Check` \
**Plural Name:** Script Checks

## Semantic Check

Semantic Check is the record type of a semantic check ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) says how each semantic check that more than one skill needs is made. Its records stand as [`§ Check`](#check) places a check's records, and give the fields that type declares, then its own:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ Check` \
**Plural Name:** Semantic Checks

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Unit | false | true | | text | what the check reads at a time |
| Candidates | false | false | none | text | a list, an item to each script listing places for the check's reading: the skill's directory, then its script's flag |

## The Areas of Checking

Each check falls in an area of checking ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), named by what it guards. A software engineer knows each by its analog. Linked By gives where each area's link to what it checks is held, so no check's record restates it. A check of a form stands under the form's declaration, a check of a construct under the construct's definition, and a check of a rule it reads for or keeps under that rule. A workflow integrity check is linked by the state or the transition it guards, the state or the step running it citing its record. An implementation conformance check is linked by the annotation, held where the unit it marks starts.

**Reference Key:** Area \
**Required:** Guards, Analog, Linked By

| Area | Guards | Analog | Linked By |
|---|---|---|---|
| Document form | the shape of a file's text: its Markdown, headings, blank lines, fields and citations | inbound payload checks, of a schema and of what is required | the form's declaration. See example [`specs/methodology/examples/check/area-of-checking/document-form.md § Document Form § Example of checking the form of a due date`](/specs/methodology/examples/check/area-of-checking/document-form.md#example-of-checking-the-form-of-a-due-date). |
| Model semantics | that each construct's instance, a table and a record section among them, is sound, complete, unambiguous and well typed | business rules | the construct's definition. See example [`specs/methodology/examples/check/area-of-checking/model-semantics.md § Model Semantics § Example of checking the complete rota`](/specs/methodology/examples/check/area-of-checking/model-semantics.md#example-of-checking-the-complete-rota). See example [`specs/methodology/examples/check/area-of-checking/model-semantics.md § Model Semantics § Example of a missing Monday shift`](/specs/methodology/examples/check/area-of-checking/model-semantics.md#example-of-a-missing-monday-shift). |
| Content meaning | that what the specs say is true, placed once, current and readable | a data-quality audit | the rules the check reads for. See example [`specs/methodology/examples/check/area-of-checking/content-meaning.md § Content Meaning § Example of matching headings and captions to their content`](/specs/methodology/examples/check/area-of-checking/content-meaning.md#example-of-matching-headings-and-captions-to-their-content). |
| Workflow integrity | that a design moves through its work validly | a state machine's guards | the state or the transition it guards. See example [`specs/methodology/examples/check/area-of-checking/workflow-integrity.md § Workflow Integrity § Example of checking whether a design is ready for approval`](/specs/methodology/examples/check/area-of-checking/workflow-integrity.md#example-of-checking-whether-a-design-is-ready-for-approval). |
| Implementation conformance | that code, or a skill's script, carries out what the canon or the specs state | contract tests | the annotation, `@app-spec` from a code unit to the application spec it carries out and `@canon-spec` from a skill's script unit to the canon's check it carries out, held where the unit starts. See example [`specs/methodology/examples/check/area-of-checking/implementation-conformance.md § Implementation Conformance § Example of finding a unit without a spec reference`](/specs/methodology/examples/check/area-of-checking/implementation-conformance.md#example-of-finding-a-unit-without-a-spec-reference). |
| System integrity | that the method holds together and keeps its bounds, every rule checked and nothing kept that should not be | security checks and configuration drift | the rule it keeps: coverage, the skills registry, what version control holds. See example [`specs/methodology/examples/check/area-of-checking/system-integrity.md § System Integrity § Example of finding tracked scratch files`](/specs/methodology/examples/check/area-of-checking/system-integrity.md#example-of-finding-tracked-scratch-files). |
| Reviews | the work as a whole, by judgment | QA sign-off, and engineers reviewing a pull request | their brief, running the areas' checks over a scope and owning none |

The Reviews row names no area of checking. The reviews are judgment gates: they run the areas' checks over a scope, and own none.

**A check's area.** A check's area is the area of the rule it holds to. Its place names that rule's section, as an open question's place gives its subject ([`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question)). A rule's area is what the rule guards, so one section may hold checks of several areas. No area takes a type of its own. A core-canon operating rule carried out by a step stands apart: it is a step, and no check. So does the check a skill names beside a rule it keeps, which falls in no area, since no record holds it.

**Worked examples.** A rule of each area in its section, with its checks standing under it, written whole as a file would hold it, is in [`specs/methodology/examples/check/area-of-checking/`](/specs/methodology/examples/check/area-of-checking).
