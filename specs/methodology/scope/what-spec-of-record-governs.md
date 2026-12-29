## What Spec of Record Governs

Spec of Record places each file it governs in one tree of scopes. Its root, `spec-of-record`, is the scope Spec of Record governs. Each other scope stands beneath the one its Parent names. A design declares as its Scope one of those [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) lets it declare. The tree's leaves are the sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) says which of them each audit is given. [`§ What Spec of Record Governs § Scopes`](#scopes) gives each scope, with the scope it stands beneath, what it holds and the paths it names.

A path naming a directory names each file beneath it. No file is named by two scopes. A file lies in the scope naming it and in each scope above that one. [`§ What Spec of Record Governs § Scopes`](#scopes) names each path once. Every other text saying which files a scope holds cites it.

A file no scope names is outside the scope. A design may still change one, as [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) has it. Such a file lies in `other` among the design's sub-scopes. No file a design changes then goes unplaced. A project's root `AGENTS.md` holds that project's own instructions, and the project sets what those instructions reach. [`§ What Spec of Record Governs § The Rules That Reach a File`](#the-rules-that-reach-a-file) says which of the methodology's rules reach each file.

**What a reader names.** Each reader of the scope's files says what it reads:

**Reference Key:** Reader \
**Required:** Names

| Reader | Names |
|---|---|
| a search | its target |
| a script | the scopes whose files it reads |
| a check | its Reads ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)) |
| an audit | its Reads and its unit |
| a design's work, and its reviews | the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) |
| the builder zooming out from what the design writes | the reach [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](/specs/methodology/design-workflow/design-refactor-refine.md#the-zoom-out) gives |

Where a reader names a scope, it names that scope's operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It also names each operative file that [`§ What Spec of Record Governs § A File Serving Several Sub-scopes`](#a-file-serving-several-sub-scopes) places in that scope, or in a sub-scope beneath it, for a run. So a reader of either kind of specs reads the root overviews.

**What reads a fixture file.** The fixture files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are named by a value of their own, `fixture-files`. So a search asked for no target reads none, and neither does a check or an audit naming a scope and not the fixture files. What a design may change is another question. [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) answers it for each Scope. A design of `canon-specs`, for one, may change the fixture files.

### Scope

A Scope ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ What Spec of Record Governs § Scopes`](#scopes):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Scopes \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the scope's name, by which a design, a check or a script names it |
| Parent | false | false | none | [`§ What Spec of Record Governs § Scopes`](#scopes) | the scope it stands beneath. It is none for the tree's root |
| Holds | false | true | | text | what the scope's files are |
| Named By | false | false | none | text | the paths the scope names, as a list. An item gives a path, or cites the section giving the paths. It is none for a scope naming no path of its own |

### Scopes

**Records:**
  - **Name:** spec-of-record \
    **Holds:** every file of the scopes beneath it

  - **Name:** specs \
    **Parent:** spec-of-record \
    **Holds:** the specifications, and the overviews describing both their kinds \
    **Named By:**
      - `specs/index.md`
      - [`specs/architecture.md`](/specs/architecture.md)
      - each other file under [`specs/`](/specs) that no scope beneath it names

  - **Name:** canon-specs \
    **Parent:** specs \
    **Holds:** the canon: the methodology, the skills applying it, and the tests of the skills' scripts, their fixture files among them ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests)) \
    **Named By:**
      - [`tests/spec-of-record/`](/tests/spec-of-record)

  - **Name:** core-canon \
    **Parent:** canon-specs \
    **Holds:** the methodology, its entry point among it \
    **Named By:**
      - [`specs/AGENTS.md`](/specs/AGENTS.md)
      - [`specs/methodology/`](/specs/methodology)

  - **Name:** skills \
    **Parent:** canon-specs \
    **Holds:** the procedures that apply the methodology's rules, and the code their scripts share \
    **Named By:**
      - each registered skill's directory ([`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills))
      - [`.ai/skills/lib/spec-of-record/`](/.ai/skills/lib/spec-of-record)

  - **Name:** application-specs \
    **Parent:** specs \
    **Holds:** the application specifications \
    **Named By:**
      - [`specs/application/`](/specs/application)

  - **Name:** code \
    **Parent:** spec-of-record \
    **Holds:** the application's code, governed code and the wiring connecting it \
    **Named By:**
      - the code roots the technical specs' stack names, less the files and directories its exclusions match ([`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack))

  - **Name:** documentation \
    **Parent:** spec-of-record \
    **Holds:** the project's README and its guides \
    **Named By:**
      - `README.md` at the project's root
      - [`docs/`](/docs)

  - **Name:** working-files \
    **Parent:** spec-of-record \
    **Holds:** the working files \
    **Named By:**
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)

  - **Name:** other \
    **Parent:** spec-of-record \
    **Holds:** a project's own instructions to an agent, its root `AGENTS.md` file ([`specs/methodology/external-references.md § External References [Name: AGENTS.md]`](/specs/methodology/external-references.md#external-references)) \
    **Named By:**
      - `AGENTS.md` at the project's root

### A File Serving Several Sub-scopes

A file that `specs` or `canon-specs` names lies in no sub-scope by its path. It lies in the sub-scopes of the files it serves.

**The file.** The kind of file it is, one of:
- "an overview", for a file `specs` names;
- "a test set's file", for a file in the folder of a set of tests under [`tests/spec-of-record/scripts/`](/tests/spec-of-record/scripts);
- "a fixture file", for a fixture file a set's tests read;
- "another file of the tests", for every other file `canon-specs` names, such as the fixtures' index or a fixture file no set's tests read.

**Read for.** What its sub-scopes are read for, one of:
- "a design's change", for a design changing the file;
- "a run", for any audit of the specs. Its choice of judgments leaves the sub-scopes of each file unchanged.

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
| "a fixture file" | - | - | the fixture file takes the union of the sub-scopes of all test sets that read it | Changing a shared input can affect tests in any of those sets. |
| "another file of the tests" | - | - | each sub-scope any set lies in | |

### The Rules That Reach a File

Which of the methodology rules ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) reach a file depends on what the file is. No exemption granted elsewhere narrows a rule. [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) gives the constitutional principles.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file \
**Input Values:**
  - The file: "a file no scope names", "code", "a fixture file", "the project's root AGENTS.md", "any other file in scope"

| The file | The Rules That Reach It |
|---|---|
| "a file no scope names" | none |
| "code" | the constitutional principles, the rules in [`specs/methodology/code.md`](/specs/methodology/code.md) and the rules that file cites for code |
| "a fixture file" | the constitutional principles, and the rules [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) states for the tests and their fixtures |
| "the project's root AGENTS.md" | every rule that would reach any other file in scope, for what Spec of Record adds to the file. None reaches the rest of the file |
| "any other file in scope" | every rule, but one whose own text scopes it to something the file is not |

**What Spec of Record adds to the root `AGENTS.md`.** Adopting Spec of Record adds one section to the project's root `AGENTS.md`, titled `Spec of Record`. The section names [`specs/AGENTS.md`](/specs/AGENTS.md) as the entry point to Spec of Record. An agent starting from the root file then finds it. Adopting only adds to the file. It never has the project reformat, reorder or reword what the file already holds. Many projects use Spec of Record, and one may come to it with a root `AGENTS.md` it has long worked by. Spec of Record is the authority for itself and for what it explicitly governs. It is not the project's root authority, and the rest of the file is the project's own. So a check or an audit reading the root `AGENTS.md` reads that section with the sections beneath it, and nothing else of the file.

#### Script Checks

**Records:**
  - **Name:** added-section-stands \
    **Tests:** the project's root `AGENTS.md` holds the section Spec of Record adds to it, under the title this section gives it. A project with no root `AGENTS.md` is not reported \
    **Reads:**
      - `other`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

## The Shape of the Scope

This tree shows the paths named in [`§ What Spec of Record Governs § Scopes`](#scopes).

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
    ├── product/               what people and external systems can rely on
    └── technical/             how it is made true
.ai/
└── skills/
    ├── <skill-name>/          a registered skill: SKILL.md, its entry point, references/ and scripts/
    └── lib/spec-of-record/    the code the registered skills' scripts share
tests/
└── spec-of-record/            the tests of the skills' scripts, with the runner's settings
    ├── scripts/               the tests' code, and what runs and compares with it
    └── fixtures/              the fixture files the tests read, and their index
```

The tree:
- names each of the methodology's files and folders, since every task depends on the rules they hold.
- draws each folder of the methodology by its name alone, whatever laid it out. The folder's `index.md` lists its files.
- draws a directory's overview only where one stands ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)).
- stops at `product/` and `technical/`. Their files grow with the product.
- leaves out the working files. [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) names them.
- leaves out the code. Each project keeps its code where it chooses.

A directory's `index.md` describes each of the directory's files, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has it.

## The Methodology Governs Itself

The methodology is held to the rules it states:
- it has an `index.md`, and an `architecture.md` summarizing it;
- a rule that is a lookup is authored as a Decision Table ([`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table));
- its files meet the style rules they set.

It is dogfooding, the way a company uses its own product as its clients would. Using it firsthand uncovers where it should improve.

Some rules scope themselves to something a methodology file is not, so they do not reach the methodology:

**Reference Key:** Rules \
**Required:** Reach Only, Why

| Rules | Reach Only | Why |
|---|---|---|
| [`specs/methodology/acceptance-scenarios.md § Acceptance Scenarios`](/specs/methodology/acceptance-scenarios.md#acceptance-scenarios) | product specs | A methodology file has no product capability to prove. |
| [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) | product specs | A methodology file has no technical counterpart to name. |
| [`specs/methodology/code.md`](/specs/methodology/code.md) | code | A methodology file holds no code. |
