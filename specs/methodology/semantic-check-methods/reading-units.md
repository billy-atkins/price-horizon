## Reading Units

An audit of the specs answers judgments ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Each row of the table gives a reading audit the unit one judgment is about, what is read with the unit and what finds it. A unit makes one judgment by itself, or one with each place Read With names, as its check's method has it judged. The audit skill's script finds each such place by what Found By names.

Where a row gives its unit as a unit of a file, the file is divided as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) divides a file.

**Reference Key:** Audit \
**Required:** Unit

| Audit | Unit | Read With | Found By |
|---|---|---|---|
| Directory summary currency | each file a directory's `index.md` summarizes or its `architecture.md` describes, code aside. In a targeted audit, each section of an `architecture.md` the change touched is a unit too | For a file, its row of its directory's `index.md` and the `architecture.md` describing it. For a section, each place saying the same as a passage the change touched in the section | For a file, its directory. For a section, the search by meaning, asked by each such passage in its own words, taking the first five places it finds outside the section |
| Counterpart currency | each product file, and each technical file no product file's `technical-specs` names | each technical file its `technical-specs` names | the product file's `technical-specs` list |
| Scenario coverage | each product file | | |
| Where a rule lives | each unit of `AGENTS.md`, of [`specs/AGENTS.md`](/specs/AGENTS.md), of each spec and of each skill's files | each place saying the same as a passage of the unit, a place citing the unit among them | the search by meaning of [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope), asked by each passage of the unit in its own words, its first five places outside the unit. A pair is one judgment, whichever of its sides the search was asked by |
| Whether the home holds the fact | each cited section, its own text. Of a file cited whole, the parts saying what the passage citing it says | each passage citing it, a check's Enforces cell aside | the search for citers. For a file cited whole, the search by meaning, asked by the citing passage in its own words and narrowed to the file. The units holding the first three places it finds make the cited side. Where it finds none, the whole file does |
| Ordinals and counts | each unit of each file in the script's scope | | |
| Markup | each unit of each file in the script's scope | | |
| Glossary terms | each unit of each file in the script's scope, each entry of the glossary among them | | |
| Construct choice and form | each unit of every spec, of [`specs/AGENTS.md`](/specs/AGENTS.md) and of each skill's files, every form template aside, a skill's or the core canon's | | |
| Placement | each file of the specs | its directory's `index.md`, and, for a file of the product side, the product `architecture.md` | the file's directory |
| Finished style | each unit of the specs and the documentation, and, for [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), of both `AGENTS.md` files, and, for [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why), of both `AGENTS.md` files and every skill, and, for where a citation sits, of every skill | | |
| Agent agnostic | each unit of both `AGENTS.md` files, of each registered skill, of the project's `.gitignore` and of the helpers the root `AGENTS.md` names | | |
| Skill form | each unit of [`specs/methodology/skills/registered-skills.md`](/specs/methodology/skills/registered-skills.md), of [`specs/methodology/skills/authoring-a-skill.md`](/specs/methodology/skills/authoring-a-skill.md), of each registered skill, of the code the skills share and of each file of the tests that is no fixture file, each fixture file and the index of the fixture files, the states of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work), the Check Role records of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), and each section a record section of `Script Checks` or `Semantic Checks` stands under | for a fixture file, each test reading its fixtures | the tests reading a fixture, found as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has them found |
| Diagram currency | each diagram | each section its Sources list names, and its host | the diagram's Sources list |
| Principles held | each unit of every spec, of [`specs/AGENTS.md`](/specs/AGENTS.md) and of each skill's files, each check it makes reading them by the Unit its record gives | | |
| Feedback received | each unit of every Markdown file of the methodology, of [`specs/AGENTS.md`](/specs/AGENTS.md) and of each skill, the tests' folder aside, each check it makes reading them by the Unit its record gives | | |

[`specs/architecture.md`](/specs/architecture.md) describes the whole of [`specs/`](/specs), so it is read with every file beneath it, `specs/index.md` and `specs/application/index.md` among them.
