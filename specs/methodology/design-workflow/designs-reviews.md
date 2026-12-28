## A Design's Reviews

A design's Scope ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)) sizes its reviews and its audit, whatever files its steps name. The effort a review or an audit takes grows with the cost of the flaws it can find. Before the apply, a review can find a flaw in the design's decisions. After the apply, a review or an audit can find a flaw in the text. Each Scope gives its reviews and its audit a default effort. The user may choose another, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has the effort chosen. The question the table asks beside the Scope:
- **After the apply?** True for a review or an audit reading the applied work, and false for an adversarial round.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope, After the apply? \
**Annotations:** Why

| Scope | After the apply? | Effort | Why |
|---|---|---|---|
| `canon-specs` | false | medium | No text carrying the change exists yet. The review judges the change's decisions, and catches a wrong one before any text is written for it |
| `canon-specs` | true | high | A flaw in the canon is reproduced in every spec written under it. A flaw in a mint's engraving plate is reproduced on every banknote in the same way. The canon is put to use at the commit, so the reading after the apply is the last one before the flaw spreads |
| `application-specs` | - | medium | A flaw reaches the code built from the specs |
| `code` | - | medium | A flaw reaches what the code runs |
| `documentation` | - | light | A flaw reaches no file beyond the documentation |
| `other` | - | medium | What another file reaches is not known in advance |

[`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) makes an audit of the specs, targeted or full. The audit is given one or more sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). No audit is given `code`, which is [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s. No audit is given `working-files`, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has no audit read a working file. An audit covers the files [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#a-file-serving-several-sub-scopes) places in its sub-scopes for a run, and no other file. Its readers are given no judgment of a file outside the sub-scopes, even where a comparison names that file for further reading. The audit reports no finding in a file outside the sub-scopes. An audit the user starts with no sub-scope covers every sub-scope an audit of the specs is given. What else a targeted audit is given is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given) has it. A targeted audit reads from the change as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has a targeted run read.

A run covers scopes, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check's Reads name them. It covers each scope that one of its sub-scopes lies in, for the scope's operative files. It covers `fixture-files` where a fixture file lies in one of its sub-scopes. Of the semantic checks whose Carried Out By names [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), a run reads each whose Reads holds a scope the run covers. A check another skill carries out is that skill's to run. A run makes each reading audit whose Reads names a scope the run covers. What a full audit and a targeted audit read for each is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind read. A run reads a fixture file as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. A run's script's checks run over what [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) gives a script check. What a targeted audit reports a breach as is decided as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has it decided.

### The Sub-scopes a Design Settles

The settled sub-scopes bound an audit's list of judgments, a targeted audit's as a full audit's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind list them. The code audit is given no sub-scope, and its inventory is as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has it.

A design settles the sub-scopes of each audit of the specs it takes at the apply. A targeted audit's are settled the same way as a full audit's. The user settles them in the one call that settles which audit to run, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the call brought. The settling gives the audit's required sub-scopes and the further sub-scopes offered beside them, as [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](#the-sub-scopes-of-a-designs-audit) has them. The user keeps the default or adds further sub-scopes, and never drops a required one. The builder brings the user the choice as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation brought. The choice shows:
- **Changed.** Each sub-scope holding a file the design changed, with the count of its files that changed, never the files themselves.
- **Required sub-scopes.** The required sub-scopes.
- **Options.** The lettered options [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Options Shown`](#the-options-shown) gives. The option the builder recommends is tagged "(Recommended)".
- **Why.** The builder's reason for what it recommends, an option or letters combined.

The user answers with a letter, or with letters after B combined, and may name any other sub-scope to add.

#### The Options Shown

Option A is always shown. It is "Required only", the required sub-scopes alone, and is tagged "(Default)". Each other option is written as "Required + " and the sub-scopes it adds. Which others are shown is decided by the fact:
- **Further sub-scopes offered.** How many sub-scopes [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](#the-sub-scopes-of-a-designs-audit) offers beside the required ones.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Further sub-scopes offered

| Further sub-scopes offered | Options Beside A |
|---|---|
| 0 | none |
| 1 | option B, adding the sub-scope offered |
| > 1 | option B, adding every sub-scope offered, and a further letter for each sub-scope offered, adding it alone |

#### The Sub-scopes of a Design's Audit

A design's files are the files its steps' What names and, once its apply has begun, the files its apply changed, its changes read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. A change its work did not make is not among them. The design's sub-scopes are those the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)) gives its files for a design's change under the design's Scope. They are its required sub-scopes, and the default of its audit, targeted or full. The questions ask of the design's files that a leaf names by its path, and of those no scope names:
- **Core canon changed?** Whether `core-canon` names one of them.
- **Skills changed?** Whether `skills` names one.
- **Application specs changed?** Whether `application-specs` names one.
- **Documentation changed?** Whether `documentation` names one.
- **Other files changed?** Whether `other` names one, or no scope names one. The tree has a file no scope names lie in `other` for the design's change.

Each row names one of the design's sub-scopes and the sub-scopes downstream of it. A canon change's impact on the application specs is assessed in a run of its own given `application-specs`. That run is made once the canon changes are complete, so it reads many changes together.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** Core canon changed?, Skills changed?, Application specs changed?, Documentation changed?, Other files changed? \
**Annotations:** Why \
**Why:** A design may change files of several sub-scopes at once. Written Unique, the table would need a row for each mix of changed sub-scopes. Under Collect, a design changing the skills and the documentation takes `skills`, `core-canon` and `documentation` from two rows.

| Core canon changed? | Skills changed? | Application specs changed? | Documentation changed? | Other files changed? | Sub-scopes | Why |
|---|---|---|---|---|---|---|
| true | - | - | - | - | `core-canon`, `skills`, `documentation`, `other` | The core canon's rules govern every file of every other sub-scope. The application specs are left out, since a canon change edits none of them, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it |
| - | true | - | - | - | `skills`, `core-canon` | The core canon refers to the skills' steps |
| - | - | true | - | - | `application-specs` | |
| - | - | - | true | - | `documentation` | |
| - | - | - | - | true | `other` | |

The further sub-scopes offered are those of every row the design matches beyond the required sub-scopes. Where the design has no sub-scope, the default is empty. The design script reads the required sub-scopes and the further ones, and shows the choice by its `--show-audit-choice`. The builder brings that showing, never a choice assembled by hand.

Settled sub-scopes leaving out a required sub-scope are refused, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/design-log-entry.md#script-checks) has them refused. An audit of the specs is given the settled sub-scopes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given) has it. Settling none never means an audit over every sub-scope. A design that changed code takes its code audit, [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s run, targeted or full as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has it.