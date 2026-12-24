## What Spec of Record Governs

Spec of Record places each file it governs in one tree of scopes. Its root, `spec-of-record`, is the scope Spec of Record governs. Each other scope stands beneath the one its Parent names. A design declares as its Scope one of those [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) lets it declare. The tree's leaves are the sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) says which of them each audit is given. For each scope, the table gives the scope it stands beneath, what it holds and the paths it names:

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

A path naming a directory names each file beneath it, and no file is named by two scopes. A file lies in the scope naming it and in each scope above that one. The Scopes table names each path once, and every other text saying which files a scope holds cites it.

A file no scope names is outside the scope, and the methodology's rules do not reach it. A design may still change one, as [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) has it, and such a file lies in `other` among the design's sub-scopes, so no file a design changes goes unplaced. The methodology's rules, the rules of the methodology's files and of [`specs/AGENTS.md`](/specs/AGENTS.md), reach every file in scope but code and the fixture files. A rule reaches less only where its own text scopes it to something a file is not. No exemption granted elsewhere narrows a rule. Code is reached by the rules in [`specs/methodology/code.md`](/specs/methodology/code.md) and the rules that file cites for code, and by no other rule. A fixture file is reached by the rules [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) states for the tests and their fixtures, and by no other rule. The constitutional principles bind code and the fixture files as they bind every file in scope ([`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles)). A project's root `AGENTS.md` holds that project's own instructions, and the project sets what those instructions reach.

**What a reader names.** Each reader of the scope's files says what it reads: a search by its target, a script by the scopes it asks the scripts' listing for, a check by its Reads ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)), an audit by its Reads and its unit, and a design's work and its reviews by the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) and the reach the builder zooms out to from what the design writes ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](/specs/methodology/design-workflow/design-refactor-refine.md#the-zoom-out)). Where a reader names a scope, it names that scope's operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It also names each operative file that [`§ What Spec of Record Governs § A File Serving Several Sub-scopes`](#a-file-serving-several-sub-scopes) places in that scope, or in a sub-scope beneath it, for a run. So a reader of either kind of specs reads the root overviews.

**What reads a fixture file.** A file is a fixture file by standing under the fixtures' folder, [`tests/spec-of-record/fixtures/`](/tests/spec-of-record/fixtures), whatever its name, its size or what it holds, each a file of fixtures or the index of them ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)). The fixture files are named by a value of their own, `fixture-files`. So a search asked for no target reads none, and neither does a check or an audit naming a scope and not the fixture files. What a design of a Scope may change is another question, which [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) answers: a design of `canon-specs` may change the tests' folder whole, its fixture files among it.

### A File Serving Several Sub-scopes

A file that `specs` or `canon-specs` names lies in no sub-scope by its path. It lies in the sub-scopes of the files it serves, by the questions:
- **The file.** "an overview", a file `specs` names; "a test set's file", a file of a set of tests' folder under [`tests/spec-of-record/scripts/`](/tests/spec-of-record/scripts); "a fixture file", one a set's tests read; "another file of the tests", every other file `canon-specs` names, a fixture file no set's tests read among them, as the fixtures' index.
- **Read for.** "a design's change", where its sub-scopes are read for a design changing it; "a run", where an audit's run, targeted or full, reads the files of its sub-scopes.
- **The design's Scope.** The Scope of the design changing it, `null` for a run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file, Read for, The design's Scope \
**Input Values:**
  - The file: "an overview", "a test set's file", "a fixture file", "another file of the tests"
  - Read for: "a design's change", "a run"
  - The design's Scope: "canon-specs", "application-specs", "code", "documentation", "other", null

**Why:** An overview describes both kinds of specs, and `core-canon` is the stricter of their sub-scopes. A test set and its fixtures follow the files the set covers, so a change to the tests is audited with what they test.

| The file | Read for | The design's Scope | Sub-scopes |
|---|---|---|---|
| "an overview" | "a design's change" | "canon-specs" | `core-canon` |
| "an overview" | "a design's change" | "application-specs" | `application-specs` |
| "an overview" | "a design's change" | not("canon-specs", "application-specs") | `core-canon` |
| "an overview" | "a run" | - | `core-canon`, `application-specs` |
| "a test set's file" | - | - | each sub-scope holding a file its set's `conftest.py` names ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests)) |
| "a fixture file" | - | - | each sub-scope a set whose tests read it lies in |
| "another file of the tests" | - | - | each sub-scope any set lies in |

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

A directory's `index.md` says what each of the directory's files covers ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). So an agent reads a directory's `index.md` before working in that directory.

## The Methodology Governs Itself

The methodology is held to the rules it states:
- it has an `index.md`, and an `architecture.md` summarizing it;
- a rule that is a lookup is authored as a Decision Table ([`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table));
- its files meet the style rules they set.

It is dogfooding, the way a company uses its own product as its clients would: using it firsthand uncovers where it should improve.

The rules on acceptance scenarios and on `technical-specs` front matter scope themselves to product specs, so they do not reach the methodology. A methodology file has no product capability to prove and no technical counterpart to name. The rules in [`specs/methodology/code.md`](/specs/methodology/code.md) reach only code, so they do not reach the methodology either.
