## A Design's Reviews

A design's Scope ([`specs/methodology/working-files/main.md § A Design Document § The Scope a Design Declares`](/specs/methodology/working-files/main.md#the-scope-a-design-declares)) sizes its reviews and its audit, whatever files its steps name. The effort they take grows with what a flaw in the design would cost where the review can find it: its decisions before the apply, and its text after it. Each Scope gives the effort this table names, which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has a review run at, by the answer to the question:
- **After the apply?** True for a review or an audit reading the applied work, and false for an adversarial round.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope, After the apply?

| Scope | After the apply? | Effort |
|---|---|---|
| `canon-specs` | false | medium |
| `canon-specs` | true | high |
| `application-specs` | - | medium |
| `code` | - | medium |
| `documentation` | - | light |
| `other` | - | medium |

A flaw in the canon is reproduced in every spec written under it. A mint's engraving plate works the same way: a flaw in it is reproduced on every banknote it prints. Like the plate's, the canon's flaw is reproduced only once the canon is put to use, at the commit. Before the commit, the post-apply review and the audit read a canon change's text. Before the apply, no text carrying the change yet exists, so a review judges its decisions and catches a wrong one before any text is written for it. A flaw in the documentation reaches no file beyond it. A flaw in the application specifications reaches the code built from them, and a flaw in code reaches what it runs, so each takes the middle effort. What another file reaches is not known in advance, so it takes the middle effort too.

A run of [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) is given one or more sub-scopes, the leaves of the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)) but `code`, which is [`.ai/skills/verify-spec-implementation/`](/.ai/skills/verify-spec-implementation)'s. A run given sub-scopes covers the files the tree places in them for a run, and those alone. A run the user starts with no sub-scope is the full run, covering every such sub-scope, `working-files` among them. No audit reads a design document: the working files a run covers are those an audit's unit names.

A run covers scopes, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check's Reads name them: each scope a sub-scope it covers lies in, for its operative files, and `fixture-files` where it covers a sub-scope a fixture file lies in. Of the semantic checks whose Carried Out By names [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), a run reads each whose Reads holds a scope it covers, a check another skill carries out being that skill's to run. It reads each reading audit whose Reads names a scope it covers, over each of the audit's units that holds a file it covers, reading beyond those files only as the unit needs to judge them. So a run covering a sub-scope a fixture file lies in reads that fixture file, and only by the checks and the audits that name `fixture-files`. Its script's checks run over the whole of the skill's scope, and the run reports only the findings lying in the files it covers.

### The Sub-scopes a Design Settles

The settled sub-scopes determine the inventory for the audit under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence).

Every design settles the sub-scopes of its audit at the apply. The settling gives its required sub-scopes and its default, as [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](#the-sub-scopes-of-a-designs-audit) has them. The user keeps the default, drops any sub-scope but a required one, or adds any sub-scope. The builder brings the user the choice in this form, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation brought:
- **Changed.** Each sub-scope holding a file the design changed, with the count of its files that changed, never the files themselves.
- **Required sub-scopes.** The required sub-scopes, which the user cannot drop.
- **Options.** Lettered, each written as "Required + " the sub-scopes it adds to the required sub-scopes, or "Required only". Option A adds every sub-scope the default holds beyond the required sub-scopes, and is tagged "(Default)". Option B adds none. Where the default holds two or more such sub-scopes, each further letter adds one of them alone. Where the default holds no sub-scope beyond the required sub-scopes, the one option is A, "Required only". The option the builder recommends is tagged "(Recommended)".
- **Why.** The builder's reason for what it recommends, an option or letters combined.

The user answers with a letter, or with letters after B combined, and may name any other sub-scope to add.

#### The Sub-scopes of a Design's Audit

A design's files are the files its steps' What names and, once its apply has begun, the files its apply changed, its changes read as [`specs/methodology/working-files/main.md § A Design Document § Applying and Committing`](/specs/methodology/working-files/main.md#applying-and-committing) has them read. A change its work did not make is not among them. The design's sub-scopes are those the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)) gives its files for a design's change under the design's Scope. They decide its default audit. The questions ask of the design's files that a leaf names by its path:
- **Core canon changed?** Whether `core-canon` names one of them.
- **Skills changed?** Whether `skills` names one.
- **Application specs changed?** Whether `application-specs` names one.
- **Documentation changed?** Whether `documentation` names one.
- **Other files changed?** Whether one lies in `other` for the design's change, as the tree has a file no scope names lie there.

Each row names one of the design's sub-scopes and the sub-scopes downstream of it. The core canon's rules govern every file of every other sub-scope, and it reaches each of them but the application specs. A canon change edits none of the application specs, as [`specs/methodology/working-files/main.md § A Design Document § A Change Needing Both Kinds`](/specs/methodology/working-files/main.md#a-change-needing-both-kinds) has it. The audit assesses a canon change's impact on them in a run of its own given `application-specs`. That run is made once the canon changes are complete, so it reads many changes together. The skills reach the core canon, since the core canon cites the skills' steps.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** Core canon changed?, Skills changed?, Application specs changed?, Documentation changed?, Other files changed? \
**Why:** A design may change files of several sub-scopes at once. Written Unique, the table would need a row for each mix of changed sub-scopes. Under Collect, a design changing the skills and the application specs takes `skills`, `core-canon` and `application-specs` from two rows.

| Core canon changed? | Skills changed? | Application specs changed? | Documentation changed? | Other files changed? | Sub-scopes |
|---|---|---|---|---|---|
| true | - | - | - | - | `core-canon`, `skills`, `documentation`, `other` |
| - | true | - | - | - | `skills`, `core-canon` |
| - | - | true | - | - | `application-specs` |
| - | - | - | true | - | `documentation` |
| - | - | - | - | true | `other` |

The default is the sub-scopes of every row the design matches. To them it adds the sub-scopes the tree gives, for the design's change, each file of the design's that a scope above the leaves names, as an overview or a file of the tests. Such a file serves those sub-scopes and adds them alone, none downstream of them. Where no row matches and the design changes no such file, the default is empty. The required sub-scopes are the design's sub-scopes. The design script reads them and shows the choice by its `--show-audit-choice`, and the builder brings that showing, never a choice assembled by hand.

Settled sub-scopes leaving out a required sub-scope are refused, whether the user or the autopilot settled them, as [`specs/methodology/working-files/main.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/main.md#script-checks) has them refused. The audit is an [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) run given the settled sub-scopes. Where the user settles none, the design runs no audit of the specs, and settling no sub-scope never means the full run. A design that changed code also runs [`.ai/skills/verify-spec-implementation/`](/.ai/skills/verify-spec-implementation)'s full run. The user settles the audit's sub-scopes at the state [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) gives.