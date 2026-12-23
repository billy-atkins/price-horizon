## Reading Units

What a check reads in each kind of audit is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it read. Where that has a check read the whole of its sub-scopes, each audit reads one unit at a time, the unit this table gives it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Audit

| Audit | Unit |
|---|---|
| Directory summary currency | the tree rooted at a directory owning an `architecture.md`, and what its overview describes beyond its directory, code aside, plus each `index.md` beneath it |
| Counterpart currency | per product file, and each technical file no product file's `technical-specs` names |
| Scenario coverage | per product file |
| Where a rule lives | per unit: `AGENTS.md`, [`specs/AGENTS.md`](/specs/AGENTS.md), [`specs/architecture.md`](/specs/architecture.md), [`specs/methodology/`](/specs/methodology), [`specs/application/product/`](/specs/application/product), [`specs/application/technical/`](/specs/application/technical), each skill's files |
| Whether the home holds the fact | per cited section, taking every citation into it in one pass |
| Ordinals and counts | everything in the script's scope |
| Markup | everything in the script's scope |
| Glossary terms | everything in the script's scope, the glossary among it |
| Construct choice and form | every spec, [`specs/AGENTS.md`](/specs/AGENTS.md), and each skill's files, every form template aside, a skill's or the core canon's |
| Placement | per directory, its `index.md` and every file in it, with the product `architecture.md` for the product side |
| Finished style | the specs and the documentation, and, for [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), both `AGENTS.md` files, and, for [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why), both `AGENTS.md` files and every skill, and, for where a citation sits, every skill |
| Agent agnostic | both `AGENTS.md` files, each registered skill, the project's `.gitignore`, and the helpers the root `AGENTS.md` names |
| Skill form | [`specs/methodology/skills/registered-skills.md`](/specs/methodology/skills/registered-skills.md), [`specs/methodology/skills/authoring-a-skill.md`](/specs/methodology/skills/authoring-a-skill.md), each registered skill, the code the skills share, each file of the tests that is no fixture file, each fixture file with the tests reading its fixtures and the index of the fixture files, the states of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work), the Check Role records of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), and each section a record section of `Script Checks` or `Semantic Checks` stands under |
| Working-file form | the follow-up file defined in [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) |
| Diagram currency | per diagram, with every section its Sources list names |
| Principles held | every spec, [`specs/AGENTS.md`](/specs/AGENTS.md) and each skill's files, each check it makes reading them by the Unit its record gives |
| Feedback received | every Markdown file of the methodology, [`specs/AGENTS.md`](/specs/AGENTS.md) and each skill, the tests' folder aside, each check it makes reading them by the Unit its record gives |

[`specs/architecture.md`](/specs/architecture.md) roots the tree over the whole of [`specs/`](/specs), so a directory summary run over it reaches `specs/index.md` and `specs/application/index.md`. `specs/index.md` sits above every other architecture-rooted tree, and `specs/application/index.md` above the application's.
