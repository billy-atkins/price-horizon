## A Design's Reviews

A design's Scope ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)) sizes its reviews and its audit, whatever files its steps name. The effort they take grows with what a flaw in the design would cost where the review can find it: its decisions before the apply, and its text after it. Each Scope gives its reviews and its audit an effort, which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has a review run at. The effort is decided by the answer to the question:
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

An audit of [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), targeted or full, is given one or more sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). No audit is given `code`, which is [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s. No audit is given `working-files`, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has no audit read a working file. An audit covers the files the tree places in its sub-scopes for a run, and those alone: its readers are given no judgment of a file lying outside them, the further reading a comparison names among them, and it reports no finding lying outside them. An audit the user starts with no sub-scope covers every sub-scope an audit of the specs is given. A targeted audit is given the revision its change runs from too. It reads from the change as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has a targeted run read.

A run covers scopes, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check's Reads name them: each scope a sub-scope it covers lies in, for its operative files, and `fixture-files` where it covers a sub-scope a fixture file lies in. Of the semantic checks whose Carried Out By names [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), a run reads each whose Reads holds a scope it covers, a check another skill carries out being that skill's to run. A run makes each reading audit whose Reads names a scope it covers. What a full audit and a targeted audit read for each is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind read. A run reads a fixture file as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. A run's script's checks run over what [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) gives a script check. What a targeted audit reports a breach as is decided as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has it decided.

### The Sub-scopes a Design Settles

The settled sub-scopes bound an audit's list of judgments, a targeted audit's as a full audit's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind list them. The code audit is given no sub-scope, and its inventory is as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has it.

A design settles the sub-scopes of each audit of the specs it takes at the apply, a targeted audit's the same way as a full audit's and in the one call that settles which audit to run, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the call brought. The settling gives its required sub-scopes and the further sub-scopes offered beside them, as [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](#the-sub-scopes-of-a-designs-audit) has them. The user keeps the default or adds further sub-scopes, and never drops a required one. The builder brings the user the choice as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation brought. The choice shows:
- **Changed.** Each sub-scope holding a file the design changed, with the count of its files that changed, never the files themselves.
- **Required sub-scopes.** The required sub-scopes.
- **Options.** Lettered, each written as "Required + " the sub-scopes it adds to the required sub-scopes, or "Required only". Option A is "Required only", and is tagged "(Default)". Where further sub-scopes are offered, option B adds every one of them, and where two or more are offered, each further letter adds one of them alone. Where none is offered, the one option is A. The option the builder recommends is tagged "(Recommended)".
- **Why.** The builder's reason for what it recommends, an option or letters combined.

The user answers with a letter, or with letters after B combined, and may name any other sub-scope to add.

#### The Sub-scopes of a Design's Audit

A design's files are the files its steps' What names and, once its apply has begun, the files its apply changed, its changes read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. A change its work did not make is not among them. The design's sub-scopes are those the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)) gives its files for a design's change under the design's Scope. They are its required sub-scopes, and the default of its audit, targeted or full. The questions ask of the design's files that a leaf names by its path:
- **Core canon changed?** Whether `core-canon` names one of them.
- **Skills changed?** Whether `skills` names one.
- **Application specs changed?** Whether `application-specs` names one.
- **Documentation changed?** Whether `documentation` names one.
- **Other files changed?** Whether one lies in `other` for the design's change, as the tree has a file no scope names lie there.

Each row names one of the design's sub-scopes and the sub-scopes downstream of it. The core canon's rules govern every file of every other sub-scope, and it reaches each of them but the application specs. A canon change edits none of the application specs, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. The audit assesses a canon change's impact on them in a run of its own given `application-specs`. That run is made once the canon changes are complete, so it reads many changes together. The skills reach the core canon, since the core canon cites the skills' steps.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** Core canon changed?, Skills changed?, Application specs changed?, Documentation changed?, Other files changed? \
**Why:** A design may change files of several sub-scopes at once. Written Unique, the table would need a row for each mix of changed sub-scopes. Under Collect, a design changing the skills and the documentation takes `skills`, `core-canon` and `documentation` from two rows.

| Core canon changed? | Skills changed? | Application specs changed? | Documentation changed? | Other files changed? | Sub-scopes |
|---|---|---|---|---|---|
| true | - | - | - | - | `core-canon`, `skills`, `documentation`, `other` |
| - | true | - | - | - | `skills`, `core-canon` |
| - | - | true | - | - | `application-specs` |
| - | - | - | true | - | `documentation` |
| - | - | - | - | true | `other` |

The further sub-scopes offered are those of every row the design matches beyond the required sub-scopes. Where the design has no sub-scope, the default is empty. The design script reads them and shows the choice by its `--show-audit-choice`, and the builder brings that showing, never a choice assembled by hand.

Settled sub-scopes leaving out a required sub-scope are refused, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/design-log-entry.md#script-checks) has them refused. An audit of the specs is given the settled sub-scopes, and settling none never means an audit over every sub-scope. A design that changed code takes its code audit, [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s run, targeted or full as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has it.