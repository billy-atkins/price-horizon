## What Spec of Record Governs

Spec of Record places each file it governs in one tree of scopes. Its root, `spec-of-record`, is the scope Spec of Record governs. Each other scope stands beneath the one its Parent names. A design declares as its Scope one of those [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) lets it declare. The tree's leaves are the sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) says which of them each audit is given. Each scope, with the scope it stands beneath, what it holds and the paths it names:

**Table Name:** Scopes \
**Reference Key:** Scope \
**Required:** Parent, Holds

| Scope | Parent | Holds | Named By |
|---|---|---|---|
| `spec-of-record` | none | every file of the scopes beneath it | |
| `specs` | `spec-of-record` | the specifications, and the overviews describing both their kinds | `specs/index.md`, [`specs/architecture.md`](/specs/architecture.md), and each other file under [`specs/`](/specs) that no scope beneath it names |
| `canon-specs` | `specs` | the canon: the methodology, the skills applying it, and the tests of the skills' scripts, their fixture files among them ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests)) | [`tests/spec-of-record/`](/tests/spec-of-record) |
| `core-canon` | `canon-specs` | the methodology, its entry point among it | [`specs/AGENTS.md`](/specs/AGENTS.md) and [`specs/methodology/`](/specs/methodology) |
| `skills` | `canon-specs` | the procedures that apply the methodology's rules, and the code their scripts share | each registered skill's directory ([`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills)) and [`.ai/skills/lib/`](/.ai/skills/lib) |
| `application-specs` | `specs` | the application specifications | [`specs/application/`](/specs/application) |
| `code` | `spec-of-record` | the application's code, governed code and the wiring connecting it | the code roots the technical specs' stack names ([`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)) |
| `documentation` | `spec-of-record` | the project's README and its guides | `README.md` at the project's root, and [`docs/`](/docs) |
| `working-files` | `spec-of-record` | the working files | [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) |
| `other` | `spec-of-record` | a project's own instructions to an agent, its root AGENTS.md file ([`specs/methodology/external-references.md § External References [Name: AGENTS.md]`](/specs/methodology/external-references.md#external-references)) | `AGENTS.md` at the project's root |

A path naming a directory names each file beneath it. No file is named by two scopes. A file lies in the scope naming it and in each scope above that one. The Scopes table names each path once. Every other text saying which files a scope holds cites it.

A file no scope names is outside the scope. A design may still change one, as [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) has it. Such a file lies in `other` among the design's sub-scopes, so no file a design changes goes unplaced. A project's root `AGENTS.md` holds that project's own instructions, and the project sets what those instructions reach. [`§ What Spec of Record Governs § The Rules That Reach a File`](#the-rules-that-reach-a-file) says which of the methodology's rules reach each file.

**What a reader names.** Each reader of the scope's files says what it reads:
- A search names its target.
- A script names the scopes it asks the scripts' listing for.
- A check names its Reads ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)).
- An audit names its Reads and its unit.
- A design's work, and its reviews, are bounded by the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).
- From what the design writes, the builder also zooms out to the reach [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](/specs/methodology/design-workflow/design-refactor-refine.md#the-zoom-out) gives.

Where a reader names a scope, it names that scope's operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It also names each operative file that [`§ What Spec of Record Governs § A File Serving Several Sub-scopes`](#a-file-serving-several-sub-scopes) places in that scope, or in a sub-scope beneath it, for a run. So a reader of either kind of specs reads the root overviews.

**What reads a fixture file.** The fixture files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are named by a value of their own, `fixture-files`. So a search asked for no target reads none, and neither does a check or an audit naming a scope and not the fixture files. What a design of a Scope may change is another question, which [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) answers: a design of `canon-specs` may change the tests' folder whole, its fixture files among it.

### A File Serving Several Sub-scopes

A file that `specs` or `canon-specs` names lies in no sub-scope by its path. It lies in the sub-scopes of the files it serves.

**The file.** The kind of file it is, one of:
- "an overview", for a file `specs` names;
- "a test set's file", for a file in the folder of a set of tests under [`tests/spec-of-record/scripts/`](/tests/spec-of-record/scripts);
- "a fixture file", for a fixture file a set's tests read;
- "another file of the tests", for every other file `canon-specs` names, such as the fixtures' index or a fixture file no set's tests read.

**Read for.** What its sub-scopes are read for, one of:
- "a design's change", for a design changing the file;
- "a run", for an audit's run, targeted or full, reading the files of its sub-scopes.

**The design's Scope.** The Scope of the design changing it, `null` for a run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file, Read for, The design's Scope \
**Annotations:** Why \
**Input Values:**
  - The file: "an overview", "a test set's file", "a fixture file", "another file of the tests"
  - Read for: "a design's change", "a run"
  - The design's Scope: "canon-specs", "application-specs", "code", "documentation", "other", null

| The file | Read for | The design's Scope | Sub-scopes | Why |
|---|---|---|---|---|
| "an overview" | "a design's change" | "canon-specs" | `core-canon` | |
| "an overview" | "a design's change" | "application-specs" | `application-specs` | |
| "an overview" | "a design's change" | not("canon-specs", "application-specs") | `core-canon` | It is the stricter of the two sub-scopes an overview describes. |
| "an overview" | "a run" | - | `core-canon`, `application-specs` | An overview describes both kinds of specs. |
| "a test set's file" | - | - | each sub-scope holding a file its set's `conftest.py` names ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests)) | A change to the tests is audited with what they test. |
| "a fixture file" | - | - | each sub-scope a set whose tests read it lies in | A fixture follows the files its set covers. |
| "another file of the tests" | - | - | each sub-scope any set lies in | |

### The Rules That Reach a File

The methodology's rules are the rules of the methodology's files and of [`specs/AGENTS.md`](/specs/AGENTS.md). Which of them reach a file depends on what the file is. No exemption granted elsewhere narrows a rule. [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) gives the constitutional principles.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file \
**Input Values:**
  - The file: "a file no scope names", "code", "a fixture file", "any other file in scope"

| The file | The Rules That Reach It |
|---|---|
| "a file no scope names" | none |
| "code" | the constitutional principles, the rules in [`specs/methodology/code.md`](/specs/methodology/code.md) and the rules that file cites for code |
| "a fixture file" | the constitutional principles, and the rules [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) states for the tests and their fixtures |
| "any other file in scope" | every rule, but one whose own text scopes it to something the file is not |

## The Shape of the Scope

```
AGENTS.md                      the project's own instructions, pointing to specs/AGENTS.md
README.md                      the project's documentation, read first
docs/                          its guides
specs/
├── AGENTS.md                  the entry point to Spec of Record
├── index.md                   in every directory under specs/: what it holds
├── architecture.md            the overview of the specifications as a whole
├── methodology/               the rules for writing specs, and for the code the specs govern
│   ├── index.md
│   ├── architecture.md
│   ├── acceptance-scenarios.md
│   ├── autopilot.md
│   ├── audit-script-checks.md
│   ├── checks.md
│   ├── code-reading-checks.md
│   ├── code.md
│   ├── design-workflow/
│   ├── diagrams.md
│   ├── examples/
│   ├── expressions.md
│   ├── external-references.md
│   ├── glossary/
│   ├── modeling-constructs.md
│   ├── scope/
│   ├── semantic-check-methods/
│   ├── skills/
│   ├── sourcing-and-citation/
│   ├── spec-placement/
│   ├── spec-style/
│   └── working-files/
└── application/               the product being specified
    ├── index.md
    ├── product/               what a user can rely on
    └── technical/             how it is made true
.ai/
└── skills/
    ├── <skill-name>/          a registered skill: SKILL.md, its entry point, references/ and scripts/
    └── lib/                   the code the registered skills' scripts share
tests/
└── spec-of-record/            the tests of the skills' scripts, with the runner's settings
    ├── scripts/               the tests' code, and what runs and compares with it
    └── fixtures/              the fixture files the tests read, and their index
```

The tree:
- names the methodology's files and folders, since they hold the rules every task depends on, and describes none of them;
- draws each folder of the methodology by its name alone, whatever laid it out, leaving its files to the folder's own `index.md`;
- draws a directory's overview only where one stands ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail));
- stops at `product/` and `technical/`, whose files grow with the product;
- leaves the working files to [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file), which names them;
- does not draw code, which sits wherever a project keeps it.

A directory's `index.md` describes each of the directory's files, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has it.

## The Methodology Governs Itself

The methodology is held to the rules it states:
- it has an `index.md`, and an `architecture.md` summarizing it;
- a rule that is a lookup is authored as a Decision Table ([`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table));
- its files meet the style rules they set.

It is dogfooding, the way a company uses its own product as its clients would. Using it firsthand uncovers where it should improve.

Some rules scope themselves to something else, so they do not reach the methodology. The rules on acceptance scenarios scope themselves to product specs ([`specs/methodology/acceptance-scenarios.md § Acceptance Scenarios`](/specs/methodology/acceptance-scenarios.md#acceptance-scenarios)). A methodology file has no product capability to prove. The rules on `technical-specs` front matter scope themselves to product specs too ([`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability)). A methodology file has no technical counterpart to name. The rules in [`specs/methodology/code.md`](/specs/methodology/code.md) reach only code.
