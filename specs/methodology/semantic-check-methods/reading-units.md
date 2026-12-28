## Reading Units

An audit of the specs answers judgments ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Each row of the table gives a reading audit the unit one judgment is about, what is read with the unit and what finds it. A unit makes one judgment by itself, or one with each place Read With names, as its check's method has it judged. The audit skill's script finds each such place by what Found By names. Where Reads Changes is `true`, a targeted run also reads each unit its change wrote against the text the change replaced. The run determines which judgments are due under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read).

Where a row gives its unit as a unit of a file, the file is divided as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) divides a file. Some text gives no judgment of its own:
- A section whose own text is only the label its records stand under says nothing to judge. Each record is a unit. Where such a section is cited, it is read with its records. Any other cited section is read as its own text.
- A citation in an example's `Specimen` section or in its fenced block is there to be shown. No passage rests on it.

Of the project's root `AGENTS.md`, an audit reads only what Spec of Record adds to it, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file) has it. Every row naming that file means that part, whether as a unit or as the place read with one. A passage citing the file whole is read with that part.

**Reference Key:** Audit \
**Required:** Unit, Reads Changes

| Audit | Unit | Reads Changes | Read With | Found By |
|---|---|---|---|---|
| Directory summary currency | each file a directory's `index.md` summarizes or its `architecture.md` describes, code aside. In a targeted audit, each section of an `architecture.md` the change touched is a unit too | false | For a file, its row of its directory's `index.md` and the `architecture.md` describing it. For a section, each place saying the same as a passage the change touched in the section | For a file, its directory. For a section, the search by meaning, asked by each such passage in its own words, taking the first five places it finds outside the section |
| Counterpart currency | each product file and each technical file absent from all product lists | false | each technical file its `technical-specs` names | the product file's `technical-specs` list |
| Scenario coverage | each product file, including whether its examples of current behavior can occur | false | | |
| Where a rule lives | each unit of `AGENTS.md`, of [`specs/AGENTS.md`](/specs/AGENTS.md), of each spec and of each skill's files | false | each place saying the same as a passage of the unit, a place citing the unit among them | the search by meaning of [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope), asked by each passage of the unit in its own words, its first five places outside the unit. Further reading that reaches either side includes the pair, even when only the other side led to its discovery |
| Whether the home holds the fact | each cited section of a file in Spec of Record's scope. A path named to exclude it supplies no text for comparison. Of a file in scope cited whole, the parts saying what the passage citing it says | false | each passage citing it, a check's Enforces cell aside. In code, the passage is the unit of code the spec annotation covers | the search for citers. For a file cited whole, the search by meaning, asked by the citing passage in its own words and narrowed to the file. The units holding the first three places it finds make the cited side. Where it finds none, the whole file does |
| Ordinals and counts | each unit of each Markdown file among the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) of the scopes the audit's Reads name | false | | |
| Markup | each unit of each Markdown file among the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) of the scopes the audit's Reads name | false | | |
| Glossary terms | each unit of each Markdown file among the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) of the scopes the audit's Reads name, each entry of the glossary among them | false | | |
| Construct choice and form | each unit of every spec, of [`specs/AGENTS.md`](/specs/AGENTS.md) and of each skill's files, every form template aside, a skill's or the core canon's | false | | |
| Placement | each file of the specs and each optional authoring skill description in the application stack | false | for a file, its directory's `index.md` and, on the product side, the product `architecture.md`. For a description, the passages defining its terms across the stack, including earlier context for moved or removed definitions | files by directory and descriptions by the application stack document. Include surviving descriptions affected by a change on either side |
| Finished style | each unit of the specs and the documentation. For [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), each unit of both `AGENTS.md` files too. For [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why), each unit of both `AGENTS.md` files and of every skill too. For [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Where a Reference Sits`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#where-a-reference-sits), each unit of every skill too | false | | |
| Agent agnostic | each unit of both `AGENTS.md` files, of each registered skill, of the project's `.gitignore` and of each helper named in what Spec of Record adds to the root `AGENTS.md` | false | | |
| Skill form | each unit of [`specs/methodology/skills/registered-skills.md`](/specs/methodology/skills/registered-skills.md), of [`specs/methodology/skills/authoring-a-skill.md`](/specs/methodology/skills/authoring-a-skill.md), of each registered skill, of the code the skills share and of each file of the tests that is no fixture file. Each fixture of the fixture files, and the index of the fixture files. The states of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work). The steps of [`specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`](/specs/methodology/design-workflow/builders-steps.md#the-builders-steps). The Check Role records of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles). Each section a record section of `Script Checks` or `Semantic Checks` stands under | false | for a fixture, every test reading it, all together in one judgment and each test once whatever its cases | the tests reading a fixture, found as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has them found |
| Diagram currency | each diagram | false | each section its Sources list names, and its host | the diagram's Sources list |
| Principles held | each unit of every spec, of [`specs/AGENTS.md`](/specs/AGENTS.md), of each skill's files and of the code the skills share. Each check the audit makes reads those units by the Unit the check's record gives | true | | |
| Feedback received | each unit of every Markdown file of the methodology, of [`specs/AGENTS.md`](/specs/AGENTS.md) and of each skill, the tests' folder aside. Each check the audit makes reads those units by the Unit the check's record gives | false | | |

**Evidence for a result.** In Counterpart currency and Scenario coverage, follow the assigned claim to the passages needed to judge it. For a claim about current behavior, check the implementation, effective settings and any service contract the result depends on. Use supporting passages within the scope set by [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews).

Attach the additional places relied on to the judgment under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers). Where necessary evidence is missing or cannot be traced in the snapshot, leave that judgment open. The audit script decides whether to reuse an answer under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § When a Kept Answer Is Good`](/specs/methodology/working-files/check-evidence.md#when-a-kept-answer-is-good).

**A passage in code.** An annotation identifies a source. The code shows what the script does with it. Keep the annotation lines with the code they cover under [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code).

**A change to a script.** Read the caller's use of the changed or removed names in the share under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-targeted-audit-of-the-specs-lists). For a claim about what the script did, identify the case that exercises it. Leave the judgment open if the results cannot settle it, naming the missing evidence under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers).

**A skill's prose.** Finished style leaves a skill's prose to Skill form, as [`specs/methodology/semantic-check-methods/skill-form.md § Skill Form`](/specs/methodology/semantic-check-methods/skill-form.md#skill-form) has it read.

**A fixture many tests read.** The script groups the tests by file in the share. The reader may stop when at least one test accounts for each part of the fixture. Different tests can account for different parts. To conclude that a part is unused requires reading every test. Leave the answer open if the evidence needed exceeds [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share`](/specs/methodology/design-workflow/audit-assignment.md#the-limits-of-a-share).

[`specs/architecture.md`](/specs/architecture.md) describes the whole of [`specs/`](/specs), so it is read with every file beneath it, `specs/index.md` and `specs/application/index.md` among them.

**Readings of the current files.** The script classifies each judgment by the work its check requires. Change comparisons fall outside this choice. The questions about tests include every file under [`tests/spec-of-record/`](/tests/spec-of-record), fixtures and their index included. The questions about scripts include the code the skills share. An absent passage answers false to both questions about it.
- **Check.** The check of the judgment, or "another" for an unlisted check.
- **Cites from tests?** Whether the citing passage belongs to the tests.
- **Cites from script?** Whether the citing passage is in a skill's script.
- **Test unit?** Whether the unit belongs to the tests.
- **Script unit?** Whether the unit is in a skill's script.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check, Cites from tests?, Cites from script?, Test unit?, Script unit? \
**Input Values:**
  - Check: "Where a rule lives", "Whether the home holds the fact", "Skill form", "another"

| Check | Cites from tests? | Cites from script? | Test unit? | Script unit? | Reading |
|---|---|---|---|---|---|
| "Where a rule lives" | - | - | - | - | repeated rules |
| "Whether the home holds the fact" | true | - | - | - | tests and fixtures |
| "Whether the home holds the fact" | false | true | - | - | skill scripts |
| "Whether the home holds the fact" | false | false | - | - | citation support |
| "Skill form" | - | - | true | - | tests and fixtures |
| "Skill form" | - | - | false | true | skill scripts |
| "Skill form" | - | - | false | false | standard |
| "another" | - | - | - | - | standard |

Each reading beyond standard is a separate addition. A selection changes no unit, method, required companion or further reading arising from an included judgment. A match used to find a companion never proves the pair sound.

**The audit skill's view.** For the view in [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views), join this section's units to [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks) by Audit. Keep the checks in that file's order. The columns in order are Check (the Audit), Reads, Unit, Read With, Found By and Method (the path of the check's method). Check is the Reference Key. Required names Reads, Unit and Method.
