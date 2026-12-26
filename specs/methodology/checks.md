## Check

A check a skill makes is a test of the files, of the code or of a design against a rule. It is a script check or a semantic check ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), under [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest). A candidate list ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) belongs to the semantic check it guides. A reading audit of [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) makes the semantic checks of the rules it enforces, over its unit.

Each check a skill makes of a rule the core canon states is a record of one of this type's two concrete types, by how it is made: a [`§ Script Check`](#script-check) or a [`§ Semantic Check`](#semantic-check). The record type holds those checks, and no other. What takes no Check record:
- The step applying an operating rule that leaves no trace. The step is that rule's check, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Checks a Rule`](/specs/methodology/scope/rules-and-skills.md#what-checks-a-rule) has it.
- The user's check. It is the workflow's steps in which the user reviews the work and approves it or says what should change.
- The check a skill makes of a rule it keeps. The rule names that check beside it, in the skill, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has it.
- A Check Role record ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Role`](/specs/methodology/design-workflow/design-refactor-refine.md#check-role)). It says who makes a check, where a Check record says what one tests.

**Where a check stands.** A check's records stand in a record section of its type under the section stating the rule it enforces, placed as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) places any fact. So a reader of the rule finds its checks there. What the checks standing under a section enforce between them is as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section`](/specs/methodology/scope/rules-and-skills.md#what-covers-a-section) has it. A check holding several rules is split first, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-case-to-a-sentence) has a sentence split. A check left reading several places enforces the rule they share. It stands under that rule's own section. Until a check moves into a record, its entry stands in the table used by the workflows that run it.

**What a record leaves out.** No field of a check states when it runs, how it is made or what it enforces. Its type says how it is made, and the section it stands under says what it enforces. When it runs is stated where it runs, by a citation of its record. A state of the design workflow cites it so, or a skill's step, or the Runs of a Check Role record ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)). Where any of them runs an action that makes many checks, it names the action alone. The action's checks are then the records whose Carried Out By names it, and each of its checks that still has a table entry. Those of a design script's `--check-work` are the ones the Carried Out By field says it runs. Until a check's table entry moves into a record, a state or a step running that one check names the entry. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) decides from its type the scope a check runs over a design's work.

**What a check reads.** A check's Reads names scopes of the tree of scopes, and the check reads the files of the scopes it names. A reading audit names the scopes it reads the same way, in its Reads. [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) sets what each value takes in: a scope names its operative files, and the fixture files take a value of their own. So a check reads a fixture file only where its Reads holds `fixture-files`. No check and no audit names `fixture-files` to judge a fixture by a rule for a spec. A fixture is governed as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture) has it. A check can read fixtures to verify the tests, to judge a changed file under the constitutional principles, or to identify the revision covered by a report. Skill form reads a fixture by the tests' own rule.

Check is an abstract record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), whose fields every check's record gives first:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Checks \
**Modifier:** Abstract \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the check's name, by which a citation names its record |
| Tests | false | true | | text | what holds where the check passes, in a sentence, saying which of its section's rules it holds to |
| Reads | false | true | | text | the scopes the check reads, as a list. An item is a scope [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#scopes) names, or `fixture-files`, for the fixture files of the tests |
| Carried Out By | false | true | | text | the skills carrying the check out over their own units, as a list. An item is the skill's directory, then its script's flag, or the step or the reading of the skill that does so. A design script's `--check-work` is never one. It runs the checks over a design's work, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) has them run |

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
| Candidates | false | false | none | text | the scripts listing places for the check's reading, as a list. An item is the skill's directory, then its script's flag |

## The Areas of Checking

Each check falls in an area of checking ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), named by what it guards. A software engineer knows each by its analog. Linked By gives where each area's link to what it checks is held, so no check's record restates it.

**Reference Key:** Area \
**Required:** Guards, Analog, Linked By

| Area | Guards | Analog | Linked By |
|---|---|---|---|
| Document form | the shape of a file's text: its Markdown, headings, blank lines, fields and citations | inbound payload checks, of a schema and of what is required | the form's declaration, which its checks stand under. See example [`specs/methodology/examples/check/area-of-checking/document-form.md § Document Form § Example of checking the form of a due date`](/specs/methodology/examples/check/area-of-checking/document-form.md#example-of-checking-the-form-of-a-due-date). |
| Model semantics | that each construct's instance, a table and a record section among them, is sound, complete, unambiguous and well typed | business rules | the construct's definition, which its checks stand under. See example [`specs/methodology/examples/check/area-of-checking/model-semantics.md § Model Semantics § Example of checking the complete rota`](/specs/methodology/examples/check/area-of-checking/model-semantics.md#example-of-checking-the-complete-rota). See example [`specs/methodology/examples/check/area-of-checking/model-semantics.md § Model Semantics § Example of a missing Monday shift`](/specs/methodology/examples/check/area-of-checking/model-semantics.md#example-of-a-missing-monday-shift). |
| Content meaning | that what the specs say is true, placed once, current and readable | a data-quality audit | the rule the check reads for, which it stands under. See example [`specs/methodology/examples/check/area-of-checking/content-meaning.md § Content Meaning § Example of matching headings and captions to their content`](/specs/methodology/examples/check/area-of-checking/content-meaning.md#example-of-matching-headings-and-captions-to-their-content). |
| Workflow integrity | that a design moves through its work validly | a state machine's guards | the state or the transition it guards. See example [`specs/methodology/examples/check/area-of-checking/workflow-integrity.md § Workflow Integrity § Example of checking whether a design is ready for approval`](/specs/methodology/examples/check/area-of-checking/workflow-integrity.md#example-of-checking-whether-a-design-is-ready-for-approval). |
| Implementation conformance | that code, or a skill's script, carries out what the canon or the specs state | contract tests | the spec annotation on the code, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#citing-from-code) has one written. See example [`specs/methodology/examples/check/area-of-checking/implementation-conformance.md § Implementation Conformance § Example of finding a unit without a spec reference`](/specs/methodology/examples/check/area-of-checking/implementation-conformance.md#example-of-finding-a-unit-without-a-spec-reference). |
| System integrity | that the method holds together and keeps its bounds, every rule checked and nothing kept that should not be | security checks and configuration drift | the rule it keeps, which its checks stand under, such as coverage, the skills registry or what version control holds. See example [`specs/methodology/examples/check/area-of-checking/system-integrity.md § System Integrity § Example of finding tracked scratch files`](/specs/methodology/examples/check/area-of-checking/system-integrity.md#example-of-finding-tracked-scratch-files). |

The reviews are no area of checking. They judge the work as a whole, as QA sign-off and engineers reviewing a pull request do. They run the areas' checks over a scope and own none.

**A check's area.** A check's area is the area of the rule it holds to. Its place names that rule's section, as an open question's place gives its subject ([`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question)). A rule's area is what the rule guards, so one section may hold checks of several areas. No area takes a type of its own. A check that takes no Check record, as [`§ Check`](#check) tells one, falls in no area.

**Worked examples.** The directory of worked examples holds a rule of each area in its section, with its checks standing under it, written whole as a file would hold it: [`specs/methodology/examples/check/area-of-checking/`](/specs/methodology/examples/check/area-of-checking).
