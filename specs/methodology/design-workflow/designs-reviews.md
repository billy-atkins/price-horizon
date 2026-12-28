## A Design's Reviews

A design's Scope ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)) sizes its reviews and its audit, whatever files its steps name. The effort a review or an audit takes grows with the cost of the flaws it can find. Before the apply, a review can find a flaw in the design's decisions. After the apply, a review or an audit can find a flaw in the text. Each Scope gives its reviews and its audit a default effort. The user may choose another, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has the effort chosen. The question the table asks beside the Scope:
- **After the apply?** True for a review or an audit reading the applied work, and false for an adversarial round.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope, After the apply? \
**Annotations:** Why \
**Input Values:**
  - Scope: "canon-specs", "application-specs", "code", "documentation", "other"

| Scope | After the apply? | Effort | Why |
|---|---|---|---|
| "canon-specs" | false | medium | No text carrying the change exists yet. The review judges the change's decisions, and catches a wrong one before any text is written for it |
| "canon-specs" | true | high | A flaw in the canon is reproduced in every spec written under it. A flaw in a mint's engraving plate is reproduced on every banknote in the same way. The canon is put to use at the commit, so the reading after the apply is the last one before the flaw spreads |
| "application-specs" | - | medium | A flaw reaches the code built from the specs |
| "code" | - | medium | A flaw reaches what the code runs |
| "documentation" | - | light | A flaw reaches no file beyond the documentation |
| "other" | - | medium | What another file reaches is not known in advance |

An audit of the specs is given one or more sub-scopes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It excludes `code`. It excludes `working-files`, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has no audit read a working file. Only files assigned to the selected sub-scopes for a run fall within the audit. For files serving several sub-scopes apply [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#a-file-serving-several-sub-scopes). A judgment about a selected place includes all its required evidence, wherever that evidence lies. Reading an outside file for that purpose gives no separate judgment of that file. The audit reports no finding in a file outside the sub-scopes. An audit the user starts with no sub-scope covers every sub-scope an audit of the specs is given. What else a targeted audit is given is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given) has it.

A run covers scopes, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check's Reads name them. It covers each scope that one of its sub-scopes lies in, for the scope's operative files. It covers `fixture-files` where a fixture file lies in one of its sub-scopes. Of the semantic checks whose Carried Out By names [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), a run considers each whose Reads holds a scope the run covers. A check another skill carries out is that skill's to run. A run considers each reading audit whose Reads names a scope the run covers. What each run reads is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind read. A run reads a fixture file as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. A run's script's checks run over what [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) gives a script check. Classify breaches in a targeted audit under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit).

### The Sub-scopes a Design Settles

The settled sub-scopes bound an audit's list of judgments at every depth, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each kind list them. The code audit is given no sub-scope, and its inventory is as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has it.

The choice of files is independent of the readings in [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units). Present the specifications options at the call in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). Use the required and further sub-scopes from [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](#the-sub-scopes-of-a-designs-audit). Make the recommendation under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides). The choice shows:
- **Reading.** Recommend Targeted because it checks the effects of the apply, including comparisons that current files alone cannot establish. Offer Standard or Deep alone or alongside Targeted. Explain which additions apply and the option of selecting them all. Show which comparisons would still need evidence of the change. Keep the readings separate from the letters for sub-scopes.
- **Changed.** Each sub-scope holding a file the design changed, with the count of its files that changed, never the files themselves.
- **Required sub-scopes.** The required sub-scopes.
- **Options.** The lettered options [`§ A Design's Reviews § The Sub-scopes a Design Settles § The Options Shown`](#the-options-shown) gives. The option the builder recommends is tagged "(Recommended)".
- **Why.** The builder's reason for what it recommends, an option or letters combined.

Take in the user's answer under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). The user can choose a single letter, combine letters after B or name another eligible sub-scope to add.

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

Each step's What names files of the design. Once the apply begins, include files changed by the design under [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing). Exclude changes made outside the design. Find each file in [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#scopes). For a file serving several sub-scopes, use the assignment for the design's Scope under [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#a-file-serving-several-sub-scopes). Of those sub-scopes, only the ones eligible under [`§ A Design's Reviews`](#a-designs-reviews) are required for a specifications audit. Together they form its default. The questions cover the design's files named by a leaf's path and those no scope names:
- **Core canon changed?** Whether `core-canon` names one of them.
- **Skills changed?** Whether `skills` names one.
- **Application specs changed?** Whether `application-specs` names one.
- **Documentation changed?** Whether `documentation` names one.
- **Other files changed?** Whether `other` names one, or no scope names one.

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

Offer the eligible sub-scopes from every matching row beyond the required ones. An empty required set gives an empty default. The design script presents the choice with `--show-audit-choice`. The builder takes in the script's result under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Bring the script's options to the user without assembling them by hand.

The script refuses a choice missing any required sub-scope under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/design-log-entry.md#script-checks). An empty choice never requests every sub-scope. Supply the selection under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given). A design that changed code also takes the code audit under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit).
