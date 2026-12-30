## The Technical Stack

The technical specs hold one stack document, `stack.md`, at their root. Where it holds more than one file unit, it is laid out as a folder named for it ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). It says what the system is built with, what it relies on, and where its code lives. So each technology, and how the system uses it, has one home. A technical spec relying on a technology cites the stack document rather than introducing the technology where it is used ([`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)). The stack document holds a table of the system's parts and a table of what they rely on. It gives each technology in them with its version.

**The parts.** The table of the parts has one row for each part of the system: a user interface and a backend, say, or a single service. A part is usually the projects a workspace builds together, or one project alone, with its tests. Projects of two parts may share a workspace. Tests that start the whole system may be a part of their own. Write the table's paths and patterns from the project root in backticks. A code root is never the project root itself. The specs and the working files then stay outside the application's code. A code root never sits under another code root. No file is then the code of two parts. A check locates the application's code by [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes [Name: code]`](/specs/methodology/scope/what-spec-of-record-governs.md#scopes). A file that is not the application's code, one at an excluded path among them, is no concern of [`specs/methodology/code.md`](/specs/methodology/code.md)'s rules. The table's Reference Key is Part. Its Required names every other column but Excluded, so a value left out of a part's row is reported. A part with no code root would otherwise leave its code unchecked. A part with nothing to name in another required column, as one built on no framework, writes `none` there. The table's columns, in order:

**Reference Key:** Column \
**Required:** Holds

| Column | Holds |
|---|---|
| Part | the part |
| Language | the language it is written in, its name opening the cell, even where another part is written in it too |
| Framework | the framework it builds on, and the libraries that shape how its code is written. A client library for a service the part reaches is no framework |
| Build Tool | the tools that build it, its lint tools and any tool generating files among them |
| Test Framework | the framework its tests are written in, the executable copies of the acceptance scenarios among them ([`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests)). For a user interface, that may be a browser automation framework such as Playwright or Selenium |
| Code Roots | the directories holding its code, its tests' directories among them, and each file of its code standing outside them, such as a `Dockerfile` at the project root |
| Excluded | paths and patterns for material under the code roots that the application does not own, such as vendored code and files a tool generates. Name the tool in the stack |

**How exclusions match.** Prefer a project-relative pattern when the same output occurs in several places or can recur as the project grows. One pattern then covers new components without another stack edit. Use a literal path for a single exception. Keep the match narrow enough to retain the application's own files.

Separate names with `/`. Match case exactly. A literal entry names a file or a directory. A directory match leaves out its entire tree, with or without a final slash. Within a name `*` matches zero or more characters. A whole `**` between names or at the start spans zero or more directories. A final `/**` names the tree below the preceding path. Every other character is literal. The same rule applies to a name beginning with a dot. An entry applies only under the declared code roots. A path matching any entry is excluded, whether or not version control tracks it.

See example [`§ The Technical Stack § Example of matching exclusions`](#example-of-matching-exclusions).

**What the parts rely on.** The table of what the parts rely on is headed Technology, Kind and Purpose. It has one row for each technology the parts use in every environment, beyond the parts' own code. Each row says what the system uses the technology for. The technologies it holds:
- each database, with the purpose it serves, the core application's data or reporting, say;
- each cache, such as Redis or Memcached;
- each queue or stream;
- any other service of that kind.

A technology only some environments use is stated in those environments instead ([`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments)).

### Example of matching exclusions

#### Example Introductions

**Records:**
  - **Name:** matching-exclusions \
    **Purpose:** Example to follow \
    **Expected Behavior:** Match any depth with a whole double star between names and one directory with a single star there.

#### Specimen

`services/**/output/` covers both `services/output/` and `services/east/payments/output/`. The entry `services/*/build-*.json` covers `services/east/build-index.json` and leaves `services/east/payments/build-index.json` in scope.

### Project authoring skills

A project that chooses independent skills for writing code or configuration lists them in the stack under `Authoring Skills`. A project that chooses none leaves the section out. The project owns the skills and their instructions. Skills registered under [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills) do not belong in this list.

Give each skill one row in the whole stack. Declare `Skill` as the table's Reference Key. Declare `Use When` as Required. Use these columns in order.

**Reference Key:** Column \
**Required:** Holds

| Column | Holds |
|---|---|
| Skill | the name of the skill's folder under [`.ai/skills/`](/.ai/skills), in backticks. The name identifies the skill without a link to its instructions |
| Use When | the tasks the skill guides, including the parts or technologies that distinguish the tasks. Describe the work in terms a reader can recognize from the specs before any file exists |

Use the same terms for the same parts, technologies and tasks throughout the stack. When two tasks use the same technology, say what distinguishes the work. Give all the uses of one skill together. Several skills can apply to the same task. Describe which testing tasks each skill covers. A skill may guide both implementation and tests. Keep the procedure in the skill.

When writing or revising the stack and before relying on its choices, run `--show-authoring-skills` through the design skill in use. It reports the source and intended work of each choice and checks its identity under [`§ The Technical Stack § Project authoring skills § Script Checks [Name: independent-authoring-skill]`](#script-checks). Take in the report under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Correct errors in recording the project's choice. The action neither selects tasks nor runs skills.

The specs govern the work. A skill cannot extend the approved plan. For each task, including tests in a separate part, decide how to proceed from these questions.
- **Unresolved choice?** Is a choice affecting the task unclear, unavailable or in conflict with another instruction?
- **Matching skill?** Does any skill's stated use cover the task?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Unresolved choice?, Matching skill?

| Unresolved choice? | Matching skill? | Action |
|---|---|---|
| true | - | Identify the task and the issue. Leave the affected decision to the user |
| false | true | The planner and writer read and follow every matching skill |
| false | false | Proceed as usual |

#### Script Checks

**Records:**
  - **Name:** independent-authoring-skill \
    **Tests:** Each entry under [`§ The Technical Stack § Project authoring skills`](#project-authoring-skills) has a nonempty `Use When` value. Its `Skill` is unique across the stack and identifies one direct child of [`.ai/skills/`](/.ai/skills) with readable instructions and no registration in the current registry. \
    **Reads:**
      - `application-specs`
      - `core-canon`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-authoring-skills`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-authoring-skills`
