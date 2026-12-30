## Design Log Entry

A design's log records what happened in the design's work, an entry for each check of its work and each event of its workflow, so it shows the journey. The process drives the log's entries, and the log never drives the process. When an entry is appended is as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it. No rule places an entry before or after another so that a check can find it. The process reads earlier entries to decide which options are valid from where the work stands, as the design script's refusals, the version worked out from the log and the routing of the work read them. Entries are only appended: no entry's record of its event is edited, moved or inserted after it, and a change to the log's form reaches the log as it reaches every working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form)). Since each entry stands where its event happened, the log's order is what happened, and a rule reads it as it reads any record.

This section declares the log's form, and what the design script reads from the log to launch a review, admit an audit and credit one. What an entry means to any other check or state is stated where that check or state is. An entry holds values alone. Each entry is appended through the design script of the skill writing the design, by its `--log-entry`. The script numbers entries within each kind. It stamps each entry with the UTC time of appending. It checks that the timestamps follow the log's order. It stamps each entry with the version of the design its work read ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). A check's entry takes the version its report's Reading records. The script refuses a version the log never held. An entry with no report takes the version as it is appended. So research handed off before a set of steers and handed back after it stands after the set's entry, at the version before the set. A round settled after a set stands at the version its reviewers read. A report whose Reading records no version, written before the Reading held one, is read at the version of the entry naming it.

A design's log sits in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Log Entries \
**Reference Key:** Entry

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Entry | true | true | | text | its kind, one of this section's kinds table, a hyphen and its count among its kind from 1, as `adversarial-review-2` |
| Timestamp | false | true | | text | the UTC time it was appended, as [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp) writes a timestamp |
| Design Version | false | false | 0.1.0 | text | the version of the design its work read, written as [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has a version written |
| Model | false | where its kind gives it | | text | the model supplied at launch, or an indication that the agent managed model selection |
| Effort | false | where its kind gives it | | "light", "medium", "high", "as the agent allows" | the reasoning effort supplied at launch, one of the levels [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) names. It is `as the agent allows` where the agent manages effort internally. A builder's own check that names no level it ran at takes that value too |
| Design Flaws | false | where its kind gives it | | text | the count of design flaws the check found, a whole number |
| Implementation Flaws | false | where its kind gives it | | text | the count of implementation flaws the check found, a whole number |
| Nits | false | where its kind gives it | | text | the count of nits the check found, a whole number |
| Report Digests | false | when accepting reports in the new form | | text | one SHA-256 digest of the exact accepted text per report in acceptance order, the check first and then each Settled Judgment in order. Use UTF-8 and LF. Record alongside the existing proof without changing its Activity value |
| Dropped | false | where its kind gives it | | text | the count of findings its report holds dropped, a whole number, as [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) has them counted |
| Led To | false | where its kind gives it | | text | the state the work went into as the check's settling ended, whatever took it there |
| Settled Judgments | false | where its kind gives it | | text | the entry keys of the handed-off judgments settled with this review round ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)), in numeric order, separated by semicolons, or `none` |
| Reason | false | where its kind gives it | | text | why the design entered in-progress, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: entry reason]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Approval | false | where its kind gives it | | "approved", "approved and apply" | the user's approval of the plan |
| Cause | false | where its kind gives it | | text | what caused the design reassessment. For a changed foundation use the prefix `changed foundation:`. Pair each design name under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) with `finished` or `gone`, separated from the name by a space. Separate complete pairs with semicolons. For one chosen at the step back it is `step back:`, then what brought the design to the step back, one of `a run of flaws`, `a run of send-backs`, `passes that did not converge` and `the user's word`, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the step back reached. Older reassessments without Cause count as step backs. They require no diagnosis |
| Reach | false | for a new design reassessment following a step back | | "within agreement", "agreement changes" | the outcome of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment) recorded after diagnosis. A changed foundation has no Reach. An earlier reassessment with no Reach retains its historical effect |
| Decision | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | what the user decided at the step back, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: design reassessment]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Diagnosis | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | the diagnosis the design reassessment recorded, the path of its file in the design's folder, sitting as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has a diagnosis sit |
| Places | false | where its kind gives it | | text | the Spec of Record address of each file or section the edit lies in, separated by semicolons |
| Frame Changes | false | on a steer or direct frame invalidation in the inventory form | | text | semicolon-separated Entry names of all pending changes in occurrence order, or `none` for an unchanged proposal. Each material decision accounts for at least one occurrence under its name. No reference can be missing, duplicated, unrelated, reordered or reused |
| Steering Decision | false | where its kind gives it | | text | the Name of each Steering Decision ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)) of the set of steers it logs, separated by semicolons |
| Cuts Short | false | false | none | text | an old log's field, which no entry appended holds: in a log written before a check's report stated how it ended, the Entry of each check a `steer` or `reassessment` entry cut short, read only for a report holding no such statement ([`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement)) |
| Running Work | false | false | none | text | each researcher and reviewer still working as the set closed or the step back was reached, separated by semicolons. Each is given with what became of it, `stopped` or `continued`, or `cut short` where a run reached its length. A check is named by the Entry it takes. Work stopped before it handed anything back is named by its kind and its brief |
| Choice | false | where its kind gives it | | "keep revising", "feedback", "good enough" | the user's choice after passes that did not converge, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| Settled Sub-scopes | false | where its kind gives it, in an audit's entry only where the audit is of the specs | | text | each sub-scope settled by the user for the audit, a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given, separated by semicolons |
| Audit Kind | false | where its kind gives it | | "targeted", "standard", "deep", "full" | the requested run under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit). |
| Requested Readings | false | on a new specifications request | | text | the reading catalog version and the exact set of additions, sorted by their catalog keys. Standard and targeted have no additions. Deep requires a nonempty set after expanding a request for all. Preserve the user's original selection separately from what proves applicable |
| Selected Runs | false | on a new specifications request | | text | the selection or the reference to it, as [`§ Design Log Entry § Admission of an Audit Request`](#admission-of-an-audit-request) has it |
| Audit Inputs | false | on a new specifications request | | text | identity of the audited revision, the settled sub-scopes, base for targeted work and any prior evidence named for comparison |
| Audit | false | where its kind gives it | | "specs", "code" | which audit the event concerns |
| Audit Report | false | where its kind gives it | | text | the repository-relative path of the run's report, the destination [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given) gives the run, spelled identically throughout the run. A specs path starts with `.ai/tmp/audit-specs/`. A code path starts with `.ai/tmp/audit-spec-implementation/` |
| Request | false | where its kind gives it | | text | the Entry of the request for this run, such as `audit-requested-1` |
| Unanswered | false | where its kind gives it, in an audit's entry only where its Audit is `specs` | | text | the count of judgments the audit's report names as unanswered, a whole number, which the design script takes from the report |
| Audit Choice | false | where its kind gives it | | "accept", "answer the rest", "start again" | the user's choice on an audit handed back with judgments unanswered, a Choice of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) |
| Words | false | where its kind gives it | | text | the user's words enabling or disabling the autopilot, quoted |
| Call | false | where its kind gives it | | text | the call the user answered while the autopilot was enabled, written as its kind, a colon and what it was made of. Its kind is a value of The call in the table of [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls). A finding's call is made of the key of each Finding it settles, with the report holding it. Any other call is made of the part of the design or the state it was answered at |
| Activity | false | where its kind gives it | | text | what the entry's event was about, one JavaScript Object Notation (JSON) object on one line, written as [`§ Design Log Entry § What an Activity Records`](#what-an-activity-records) has it |
| Review Basis | false | false | none | text | the decision and fingerprint recorded by the script for a pre-apply reading, its validation, launch or joint agreement. Earlier entries keep their recorded form |

The audit skill owns the report at the requested destination. For later events the design script takes Audit and Audit Report from the request. The builder records triage in `audit-triaged`.

**The evidence retained at acceptance.** The script takes the counts, version, proof and Report Digests from the same report contents. Each accompanying judgment has its own key and digest. For an unsuccessful pass the logged proof must match the verified failure receipt. An incomplete attempt earns no entry.

The builder keeps the accepted reports and proofs in the design's report folder. On recovery the script checks each against the evidence retained at acceptance, independently of later edits to the work. An earlier report without a recorded digest requires its original verification inputs, including accompanying judgments and applied files. Where evidence is missing, altered or insufficient, the builder reconciles the record before Apply. Unchecked contents cannot establish a historical digest.

**Earlier records.** The script reads `audit-specs` and `verify-spec-implementation` as historical triages with their original fields, numbering, report folders and Reads. It appends neither kind. An audit recorded before Audit Kind was exhaustive. A specifications request for `full` keeps that meaning. A request without Selected Runs establishes one run with only the inputs its evidence proves. The script never infers an earlier choice from the current catalog.

The kinds table gives each kind of entry the fields it holds beside Entry, Timestamp and Design Version, the report it names and when it is appended:

**Reference Key:** Kind \
**Required:** Fields, Report, Appended

| Kind | Fields | Report | Appended |
|---|---|---|---|
| `design-refactor-refine` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity, Report Digests | the builder's own report | as the pass ends |
| `self-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity, Review Basis, Report Digests | the builder's own report | as the self-review ends |
| `handed-off-judgment` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Report Digests | the builder's own report | as the settling of a judgment the builder handed off ends. For research, that is as the builder takes its Read Assessments in. For a judgment settled with a round, it is as the round's settling ends ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)) |
| `adversarial-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments, Report Digests | a review's report | as the round's settling ends |
| `post-apply-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments, Report Digests | a review's report | as the round's settling ends |
| `audit-requested` | Audit, Audit Report, Audit Kind, Settled Sub-scopes, Requested Readings, Selected Runs, Audit Inputs | none | when the builder commissions one run, with its destination chosen, before dispatch or assignment preparation |
| `audit-completed` | Audit, Audit Report, Request, Unanswered | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-completed` |
| `audit-failed` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-failed` |
| `audit-interrupted` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-interrupted` |
| `audit-unfinished-call` | Audit, Audit Report, Request, Audit Choice | none | as the user chooses what follows an audit handed back with judgments unanswered, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has the choice |
| `audit-triaged` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Audit, Audit Report, Request, Report Digests | the builder's triage of an audit | as the builder finishes settling the completed run |
| `entered` | Reason | none | as the design enters in-progress |
| `goals-agreed` | none | none | as the user agrees to the goals of a major version |
| `plan-change` | none | none | as the builder's revision of the steps at drafting or changing ends, before its Design, Refactor, Refine pass and its self-review |
| `plan-approval` | Approval | none | as the user approves the plan |
| `steer` | Steering Decision, Running Work, Frame Changes | none | as the set of steers closes ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)) |
| `user-edit` | Places | none | in any state of the apply, or while the design is sent back with its changes kept, as the user confirms the edit intended |
| `step-back` | Running Work | none | as the step back is reached, once the user's calls on the work then running are made, whatever the user then decides there |
| `design-reassessment` | Cause, Decision, Diagnosis, Reach | none | at a step back, when the builder records the diagnosis and before acting on its conclusions. For a changed foundation, as the design is freed under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) |
| `reassessment` | Decision, Cuts Short, Running Work | none | none is appended: an old log's entry, read under the fields it was written with, starting a major version where its Decision is other than `go on`, as [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has it |
| `another-round` | none | none | as the user requests another adversarial round before approval |
| `passes-choice` | Choice | none | as the user chooses to keep revising, gives feedback at the choice, or chooses to accept the last pass's fixes as good enough |
| `apply` | none | none | as applying begins |
| `direct-edit` | Places, Activity | none | as the builder makes the authorized edit |
| `audit-bypass` | Audit | none | as the user gives the word bypassing that audit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given, one entry for each audit bypassed |
| `autopilot-enabled` | Words | none | as the user enables the autopilot ([`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling)) |
| `autopilot-disabled` | Words | none | as the user disables the autopilot. A design reassessment starting a new major version, which disables it as [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling) has it, takes none, its `design-reassessment` entry standing for it |
| `autopilot-user-answer` | Call | none | as the autopilot stops the work for the user at a call, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call stop the work. It is appended too as the user, on the user's own word, answers a call the autopilot could have settled |
| `history-started` | Activity | none | at the first use of an entry holding an Activity |
| `frame-agreed` | Review Basis | none | as the user agrees to the current goals and frame together, including renewed agreement |
| `drafting-finished` | none | none | at the end of drafting, after the builder's checks and any choice of review settings |
| `inventory-started` | Activity | none | once before the first write using the new inventory form, independently of history-started. Earlier decisions retain their original requirements. Never infer a missing original inventory for an open set. Resolve any uncertainty before closing it |
| `frame-change` | Activity | none | when the user decides a change to the goals or frame or a direct send-back requires one, before editing. A proposal alone creates no entry. Preserve pending changes through restart |
| `frame-invalidated` | Activity, Frame Changes | none | as a send-back requires changed goals or framing, before the return to in-progress |
| `dependencies-cleared` | Activity | none | as the design is freed before its goals are agreed, where [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has the freeing append it |
| `review-settings` | Activity | none | as the user chooses the settings of the reviews |
| `review-started` | Activity, Model, Effort, Review Basis | none | before dispatch, once [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) allows the launch |
| `review-stopped` | Activity | none | as a review ends without a report |
| `validation-passed` | Activity, Review Basis | none | as a validation review succeeds |
| `validation-failed` | Activity | none | as a validation review fails |
| `validation-interrupted` | Activity | none | on recovery of an attempt that ended without a result |
| `plan-declined` | none | none | as the user declines the plan |
| `applied-reading` | Activity | none | at the start of each self-review after a step-back Apply, before reading any files. Its place in the append-only log fixes the issues due. A retry of the same reading keeps its Entry. A fresh attempt supersedes an unfinished start without settling its issues |
| `step-back-choice` | Activity | none | as the user answers the step back |
| `apply-authorized` | none | none | as the user authorizes applying an approved plan, including when the same answer approves the plan |
| `result-reviewed` | Activity | none | as the user answers a review of the applied result |
| `feedback-received` | Activity | none | as each piece of feedback on the applied result arrives, even when its treatment waits |
| `feedback-resolved` | Activity | none | as the builder takes up a piece of feedback, or releases it on return from the apply |
| `commit-authorized` | Activity | none | as the user gives permission to commit |
| `commit-failed` | Activity | none | as an attempted commit fails |
| `committed` | Activity | none | as the commit succeeds |
| `applied-without-commit` | Activity | none | as the user accepts the settled result in a project without version control |
| `abandonment-chosen` | none | none | as the user abandons the design |
| `abandoned` | none | none | as the design becomes abandoned |
| `handoff-chosen` | Activity | none | as the user chooses the destination of work the design hands on, before the work is written there |
| `design-spawned` | Activity | none | as the builder records a new linked design |
| `follow-up-logged` | Activity | none | as the builder logs a follow-up |
| `handoff-updated` | Activity | none | as the builder places the work in an existing design or follow-up |
| `summary-returned` | Activity | none | as a summary for an index returns |
| `observation-triaged` | Activity | none | as the user triages an observation or changes its triage |
| `edit-reverted` | Activity | none | as the builder undoes an accidental user edit |
| `review-requested` | Activity | none | as the user requests a further post-apply review |
| `audit-repeated` | Activity | none | as the user chooses a further audit |
| `finding-decided` | Activity | none | as the user decides a finding the builder brought |
| `change-authorized` | Activity | none | as the user authorizes an edit, one entry for each edit even when one answer grants several permissions |
| `branch-authorized` | Activity | none | as the user authorizes a new branch |
| `branch-created` | Activity | none | as the builder creates the branch |
| `work-discarded` | Activity | none | as the builder discards work on send-back or abandonment |
| `work-retained` | Activity | none | as the builder retains work on send-back or abandonment |
| `review-lapse-decided` | Activity | none | when the user personally chooses how to proceed after acknowledging a lapse. Any separate approval or request is recorded by its own kind |
| `review-lapse-acknowledged` | Activity | none | when the user acknowledges a review that ran without a proven start. The decision stays pending |

The log identifies who answered each call. While the autopilot is enabled under [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling § The Autopilot on a Design`](/specs/methodology/autopilot.md#the-autopilot-on-a-design), it answers unless an `autopilot-user-answer` entry identifies the user's decision.

A `history-started` entry marks where the current form begins in a log and records what stood there. Its value gives whether the goals and frame are agreed, then whether the steps are drafted, each `yes`, `no` or `unknown`. The evidence for both answers follows, then the current revision and the identity of each linked design, follow-up and outstanding report already present. At a design's creation both answers are `no`. At the conversion of an earlier log, they are what [`§ Design Log Entry § What an Earlier Log Establishes`](#what-an-earlier-log-establishes) gives. A script reading the log later keeps this boundary ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form)).

A validation reserves an attempt identifier and its purpose before it starts. The validator durably records the identifier, purpose and outcome before it returns, displays a result or makes a successful stamp visible. That record establishes the result. What recovery makes of a reservation no entry answers is as [`§ Design Log Entry § Recovering a Validation`](#recovering-a-validation) has it. A retry takes a fresh identifier. `--log-entry` appends no entry while a validation of the design runs, or while an ended one still has no entry of its outcome. When recording fails, the builder takes the failure in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, and finishes the pending work before another action. Diagnostic readings outside validation do not count.

### Recovering a Validation

A validation can stop between reserving its attempt and appending the attempt's entry. The next validation of the design first recovers each attempt so reserved. What recovery does with one is decided by the questions:
- **Still running?** Whether the process that reserved the attempt is still running its validation.
- **Outcome saved?** Whether the attempt's outcome was durably recorded.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Still running?, Outcome saved?

| Still running? | Outcome saved? | Recovery |
|---|---|---|
| true | - | waits for that validation to end |
| false | true | sees that the log holds the entry of that outcome once, appending it only where it is missing |
| false | false | appends a `validation-interrupted` entry |

### What an Earlier Log Establishes

What a log written in an earlier form establishes is whether the goals and frame are agreed and whether the steps are drafted. It is worked out entry by entry. The script reads the entries in the order they were written. Both answers start as `unknown`, and each entry sets or keeps them. Text standing in the design establishes no agreement and no approval. A revision alone establishes neither completion nor continuing agreement. A settled review proves only what was required before it began. What an entry does to the answers is decided by the questions:
- **The entry.** What the entry records.
- **Proves what stands?** Whether an adversarial review read a complete draft, and began after every earlier entry of a design reassessment, a send-back or a set of steers changing the goals or the frame. Where the log does not show both, the answer is false.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The entry, Proves what stands? \
**Annotations:** Why \
**Input Values:**
  - The entry: "a design reassessment", "a set of steers changing the goals or the frame", "a send-back", "an enabling of the autopilot", "a plan's approval", "an apply", "an adversarial review", "any other"

| The entry | Proves what stands? | Goals and Frame Agreed | Steps Drafted | Why |
|---|---|---|---|---|
| "a design reassessment", "a set of steers changing the goals or the frame" | - | `no` | `no` | Either withdraws what was agreed. |
| "a send-back" | - | `unknown` | `unknown` | An earlier log does not say how far the send-back reached. |
| "an enabling of the autopilot" | - | `yes` | as it stood | The autopilot is enabled only on agreed goals and an agreed frame. |
| "a plan's approval", "an apply" | - | `yes` | `yes` | Each was made only on a complete draft for an agreed frame. |
| "an adversarial review" | true | `yes` | `yes` | |
| "an adversarial review" | false | as it stood | as it stood | A review can settle after an entry withdrew what it read. |
| "any other" | - | as it stood | as it stood | |

The script reports any uncertainty to the builder. The builder takes the report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before relying on the fact. It renews agreement or finishes drafting where the work needs a fact that cannot be recovered.

### The Evidence a Log Is Reconciled With

At resumption, validation and archival, the script reconciles the log with the evidence that survives. It compares only evidence that belongs to the design and is later than conversion.

**Reference Key:** Evidence \
**Required:** Establishes

| Evidence | Establishes |
|---|---|
| a child design naming its parent | the corresponding handoff |
| a returned report | that a review ran. It cannot prove when the review started or whether the prerequisites held. The script reconciles its assignment under [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before it treats the absence of a start as an unresolved lapse |
| a saved validation result | the outcome for its attempt |
| a terminal status | the corresponding finish. Work under version control needs a commit too |
| a commit for this work | the accepted revision, which must match its authorization |

A placement at a new or existing destination needs its own decision and its own verified write. A choice alone proves no write. The script compares the destination as it stood at the choice with the destination as written. An update of a child design adds the text identifying the work. A follow-up's entry matches the text approved for that decision, and names the work and the source design in its [`specs/methodology/working-files/follow-up.md § A Follow-up [Part: Body]`](/specs/methodology/working-files/follow-up.md#a-follow-up). What the record of a handoff keeps of a follow-up is set by [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up). A placement the evidence established stays valid after its destination is removed. As work is handed on, the builder checks the history of the design handing it off and that of the design receiving it.

The script identifies an occurrence the same way in every piece of evidence. It counts the occurrence once, even when both a report and a later action establish it. It compares each occurrence the evidence establishes with its own entry before evidence is removed or overwritten. Where either identity or timing cannot be established, the script reports the uncertainty separately from omissions. A pending action or a historical record alone cannot establish a new omission.

### What an Activity Records

An Activity's `subject`, a nonempty string, identifies one occurrence as [`§ Design Log Entry § What an Activity Records § How a Subject Is Identified`](#how-a-subject-is-identified) has it. Its `value` holds the details its kind gives. A single detail is a string. Several are a list of nonempty strings, in the order the kind gives them. Line breaks inside a string are encoded.

A decision and its execution are recorded apart, even where one answer authorizes several actions. An execution uses up the authorization its subject names. An action repeated takes an authorization of its own. A failed commit leaves its authorization unused. An authorization alone requires no execution. A direct edit is made in the apply its authorization names. Its Places are the places that authorization gives. Two authorizations for the same place remain distinguishable by Entry.

The script writes the whole Activity of `history-started`, `design-refactor-refine`, `self-review`, `dependencies-cleared` and each validation, and the value of `review-started`. An entry of `design-refactor-refine`, `self-review` or `direct-edit` appended before its kind held an Activity stands as it was written.

**Reference Key:** Entry Kind \
**Required:** Subject, Value

| Entry Kind | Subject | Value |
|---|---|---|
| `design-refactor-refine` | its own Entry | the plan digest, as [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) has it taken |
| `self-review` | its own Entry | the value [`§ Design Log Entry § What an Activity Records § What a Self-Review's Activity Holds`](#what-a-self-reviews-activity-holds) gives |
| `direct-edit` | the `change-authorized` Entry | none |
| `history-started` | the last earlier Entry, or `none` | the readings [`§ Design Log Entry`](#design-log-entry) has it record |
| `frame-invalidated` | the cause of the direct send-back | none |
| `dependencies-cleared` | the design freed | each dependency removed |
| `review-settings` | the work under review | the model and effort requested for each phase |
| `review-started` | the coming review's Entry | the qualifying self-review's Entry, then the revision it checked |
| `review-stopped` | the `review-started` Entry | none |
| `validation-passed` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `validation-failed` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `validation-interrupted` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `step-back-choice` | the `step-back` Entry | Reassess takes `design reassessment`. A set of steers takes `steer`. Approval alone takes `approved`. Apply takes the value defined in this section |
| `result-reviewed` | the current `apply` Entry | the user's answer, `approved`, `another round` or `feedback` |
| `feedback-received` | the current `apply` Entry | the user's words |
| `feedback-resolved` | the `feedback-received` Entry | what became of the feedback |
| `commit-authorized` | the current `apply` Entry | the full Git tree ID offered |
| `commit-failed` | the `commit-authorized` Entry | none |
| `committed` | the `commit-authorized` Entry | the full commit ID, whose tree is the one authorized |
| `applied-without-commit` | the current `apply` Entry | none |
| `handoff-chosen` | the work handed on | the one destination chosen |
| `design-spawned` | the `handoff-chosen` Entry | the destination chosen, which is the new design |
| `follow-up-logged` | the `handoff-chosen` Entry | the destination chosen, which is the follow-up's name |
| `handoff-updated` | the `handoff-chosen` Entry | the destination chosen, which is the design or follow-up updated |
| `summary-returned` | what the summary covers | none |
| `observation-triaged` | the observation | the triage the user chose |
| `edit-reverted` | the edit undone | the places affected |
| `review-requested` | the current `apply` Entry | none |
| `audit-repeated` | the previous attempt's `audit-requested` Entry | none |
| `finding-decided` | the finding's key, qualified by its report | the answer |
| `change-authorized` | the current `apply` Entry | the places the edit may change |
| `branch-authorized` | the branch's name | the full ID of its base commit |
| `branch-created` | the `branch-authorized` Entry | the branch's name, then the full ID of its starting commit |
| `work-discarded` | the decision to send back or abandon | the edits affected |
| `work-retained` | the decision to send back or abandon | the edits affected |
| `review-lapse-acknowledged` | the lapsed review's Entry | the user's acknowledgement, quoted |
| `review-lapse-decided` | the `review-lapse-acknowledged` Entry | the user's words, then `repeat` or `continue` |
| `applied-reading` | the intended self-review Entry | the Entry of the step-back choice authorizing Apply |
| `frame-change` | the stable Steering Decision Name or direct send-back cause | a list with the count and each step name then present in order. Include unfinished steps. With no steps the list contains only the string zero written as `0` |
| `inventory-started` | the immediately preceding Entry or `none` | none |

**The Apply value.** The value is `apply` for an empty issue set. Otherwise the list starts with `apply`. Append each issue's report path, Finding key, state and reason in that order. For `open`, explain the uncertainty. For `verified`, give the evidence. [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) identifies the issues.

#### How a Subject Is Identified

How an Activity names its subject, or a destination its value holds, is decided by the questions:
- **Written out by its kind?** Whether [`§ Design Log Entry § What an Activity Records`](#what-an-activity-records) gives what to write in so many words, as it does a validation's purpose or a branch's name.
- **A log entry?** Whether it is an entry of the log. An earlier occurrence of the same work is one.
- **A destination design?** Whether it is a design chosen as the destination of work handed off.
- **Has a key of its own?** Whether it has a record outside the log, and so a recorded key.
- **Key identifies it alone?** Whether that key identifies it without its report or its design.
- **In the same plans folder?** Whether the design chosen stands in the plans folder of the design handing off the work.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Written out by its kind?, A log entry?, A destination design?, Has a key of its own?, Key identifies it alone?, In the same plans folder?

| Written out by its kind? | A log entry? | A destination design? | Has a key of its own? | Key identifies it alone? | In the same plans folder? | Named By |
|---|---|---|---|---|---|---|
| true | - | - | - | - | - | what its kind gives |
| false | true | - | - | - | - | its full Entry |
| false | false | true | - | - | true | its name alone, as the header of the design handing off the work names designs |
| false | false | true | - | - | false | its folder, then its name, as the header of the design handing off the work names designs |
| false | false | false | true | true | - | its recorded key |
| false | false | false | true | false | - | its recorded key, qualified by its report or design |
| false | false | false | false | - | - | the work it concerns |

#### What a Self-Review's Activity Holds

The value of a `self-review` entry's Activity is decided by the questions:
- **The work read.** What the self-review read.
- **Pass succeeded?** Whether the self-review's pass over the work succeeded.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The work read, Pass succeeded? \
**Input Values:**
  - The work read: "a proposal", "the steps", "applied work"

| The work read | Pass succeeded? | The Value |
|---|---|---|
| "a proposal" | - | the entry's Review Basis |
| "the steps" | - | the plan digest of the Design, Refactor, Refine pass before it |
| "applied work" | true | the report's stamp |
| "applied work" | false | `failed:` and the identifier in the pass's failure receipt |

### Readiness for Review

The builder runs `--check-activities` before changing work. The script checks an attempted revision entry or launch through `--log-entry`, a launch before its dispatch, and writes nothing where it refuses one. The builder takes what either action reports in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The script refuses a launch of a review whose earlier launch is still out, with neither its report's entry nor a `review-stopped` entry appended since. What the script does with a revision or any other launch is decided by the questions:
- **Stop due or unanswered?** Whether the history up to that action holds a step back that is due, or one the user has not answered.
- **Launch?** Whether the action launches a review, rather than recording a revision.
- **Lapse undecided?** Whether a review of the design has lapsed and the user has not yet acknowledged the lapse, or not yet chosen how to proceed.
- **Already reported?** Whether the report the launch's assignment would write already exists.
- **Current self-review?** Whether the latest self-review of this phase qualifies the launch, as [`§ Design Log Entry § Readiness for Review § What Qualifies a Launch`](#what-qualifies-a-launch) has one qualify.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stop due or unanswered?, Launch?, Lapse undecided?, Already reported?, Current self-review?

| Stop due or unanswered? | Launch? | Lapse undecided? | Already reported? | Current self-review? | Action |
|---|---|---|---|---|---|
| true | - | - | - | - | stop for the user's decision |
| false | false | - | - | - | allow revision |
| false | true | true | - | - | refuse dispatch until the user decides the lapse |
| false | true | false | true | - | refuse dispatch of an assignment already reported |
| false | true | false | false | false | refuse dispatch and return to the missing reading |
| false | true | false | false | true | record the start before dispatch |

**A stop.** The script finds a stop from the consecutive design flaw rounds, implementation flaw rounds and send-backs, each held to its run length, in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts). It applies [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](/specs/methodology/design-workflow/design-refactor-refine.md#a-run-at-its-length) to the round that completed a run, reading the approval that ended that round and never the approval of an earlier one. A stop stays due through interruption, a send-back or a new request. A step back leaves its answer due until the user chooses a route, including abandonment. Only the user's choice at that stop permits the corresponding route. Reports, the choice and the work of diagnosis can still be recorded.

**A launch and its lapse.** A retry needs its own start. A stopped attempt proves nothing about a retry. A later edit cannot invalidate an earlier start. A review already run keeps its report and actual outcome. Where its start is missing or unearned, the review has lapsed. The builder brings the lapse to the user before further review, approval or completion, even if no further round follows. It waits for the acknowledgement and then for the user's choice, even across interruption. Neither is the autopilot's to give, as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has it. An acknowledgement belongs to one returned review and stands for neither its launch nor its outcome. A repeat requires a new eligible launch in its phase. A pending post-apply repeat waits through a send-back and is due again when the next apply begins. Continuing retains the result. Neither choice supplies a missing reading, grants approval or clears a stop. Unknown earlier evidence stays unknown. No start is invented for it, and no earlier log is rewritten.

#### What Qualifies a Launch

When a self-review qualifies the launch of the review that follows is decided by the work it read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The work \
**Input Values:**
  - The work: "a proposal", "a plan", "applied work"

| The work | Qualifies Where |
|---|---|
| "a proposal" | it read the current Review Basis, and a successful validation of the same reading followed it. Retained steps are outside that reading |
| "a plan" | it read the steps as they stand, by the plan digest, and a successful validation of the same reading followed it |
| "applied work" | its reading stands, as [`§ Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](#when-a-reading-of-the-applied-work-stands) has one stand |

**Before the apply.** A missing plan digest, a revision since the self-review or a new phase sends the work back through the Design, Refactor, Refine pass and the self-review. An edit before stamping also requires a fresh reading. After a diagnosis, validation and launch require a reading that answers it even when agreement survives.

**The plan digest.** The script takes the plan digest at the end of the Design, Refactor, Refine pass, before the self-review begins. The builder reads that revision. The script compares the live plan with the digest as the self-review is stamped, as its entry is appended and at launch. The digest covers the design's header, goals, frame, steps and other design text as read. It leaves out the Status, Version and Validated header fields and the entire Design Log Entries section. It is a content hash, made as [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp) makes a stamp's.

**An unsuccessful pass.** An unsuccessful pass over applied work is recorded against its verified failure receipt. The pass takes one entry. An identical retry adds nothing. Changed evidence for the same attempt is refused. The pass counts in the run of passes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a run counted. An older success cannot stand in for it.

#### When a Reading of the Applied Work Stands

A post-apply review and the commit each wait on a self-review whose reading of the applied work still stands. Whether one stands is decided by the questions:
- **Successful latest self-review since the apply?** Whether the latest self-review after the last apply has a passing stamp. A verified failure receipt records the findings alone. It cannot make that reading stand, even when no unit has changed or the user accepts the fixes.
- **Unit changed since?** Whether a unit of the work has changed since the last such self-review read it, by the builder's fix or the user's edit. The stamped report keeps what the self-review read, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it.
- **Accepted as good enough?** Whether a later `passes-choice` entry accepts that self-review's fixes as good enough and its report's stamp still holds the work.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Successful latest self-review since the apply?, Unit changed since?, Accepted as good enough?

| Successful latest self-review since the apply? | Unit changed since? | Accepted as good enough? | Stands? |
|---|---|---|---|
| false | - | - | false |
| true | false | - | true |
| true | true | true | true |
| true | true | false | false |

Where no reading stands, the script reports a missing or unsuccessful reading or names each changed unit and writes nothing.

### Admission of an Audit Request

**A choice for specifications.** The script records the ordered selection in Selected Runs on its first request. Each item of `runs` holds its reading, sub-scopes, revision and comparison inputs. In a replacement authorized by the user, `replaces` names the original selection's first Entry.

A continuation or retry references the selection by `first`, the Entry of its first request, and `position`, the run's index starting at zero. Advance one position after triage. Retry an unsettled position at the same index. The script recovers the outstanding position from the log.

**Admission.** On replay the script uses the facts at admission without consulting today's files. It decides each request from these facts:
- **Applying?** Is the design in an apply?
- **Pending?** Does this type already have an attempt in this apply in no terminal state, as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives an attempt its state?
- **Open?** May the apply still start a new attempt, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a closing set of steers end new attempts?
- **Valid path?** Does Audit Report name a file under the designated audit directory without a path alias?
- **Available?** Are the report and its assignment unused across requests and absent on disk, with no file in the way?
- **Scope covered?** Does the request include every sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) requires? Code alone has no sub-scope choice and meets this condition.
- **Selection matches?** Is the choice available for this audit with every addition known? The request must match the due position or an authorized new selection. The revision and comparison inputs must agree with that selection. The selection includes additions even where no work applies.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Applying?, Pending?, Open?, Valid path?, Available?, Selection matches?, Scope covered? \
**Why:** The first refusal identifies the prerequisite to resolve. Until the apply permits a request, a new destination is of no use. An unavailable destination cannot receive even a valid selection. Only an established selection gives the scope to check. A refusal leaves the log unchanged.

| Applying? | Pending? | Open? | Valid path? | Available? | Selection matches? | Scope covered? | Disposition |
|---|---|---|---|---|---|---|---|
| false | - | - | - | - | - | - | refuse outside an apply |
| - | true | - | - | - | - | - | refuse overlapping attempts |
| - | - | false | - | - | - | - | refuse after a set of steers closes |
| - | - | - | false | - | - | - | refuse the path |
| - | - | - | - | false | - | - | refuse the unavailable destination |
| - | - | - | - | - | false | - | refuse the selection or inputs |
| - | - | - | - | - | - | false | refuse the incomplete scope |
| - | - | - | - | - | - | - | append the request |

### An Audit Attempt

An `audit-requested` entry starts one attempt. Read its state from the subsequent entries naming that request in log order. Each retry starts a separate attempt. Neither a bypass nor a change to the evidence rewrites a recorded outcome.

**A hand-back and its request.** The builder takes in the returned report under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). The script compares its scope, readings, revision and comparison base with the request. For an earlier request it checks the evidence required at admission. Unreadable or mismatched evidence leaves the request open. Triage uses the requested scope.

The Scope of a code audit is the one [`specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`](/specs/methodology/working-files/check-evidence.md#check-inventory) gives its Audit Kind. A targeted code request names no individual places for comparison.

**A fresh start.** Pack a retry afresh when the user chose `start again` under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit). A failed or interrupted attempt passes its packing choice to its retry. With `answer the rest` reuse eligible answers only from the position's last fresh start onward. The script verifies the choice and the boundary against the recorded attempts.

**A code audit's complete report.** A code audit's `audit-completed` entry is recorded only once its report holds its review observations, its Check Inventory, its Case Results, and a Check Evidence Record for each judgment that inventory lists. A report holding its starting inventory alone was never answered, so it completes no audit.

**A bypass while an attempt stands.** While an attempt stands in a state that is not terminal, the apply ends only by the design being freed, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has one freed. An attempt that is requested or returned bars a bypass of its audit. An attempt returned unfinished bars none. As the builder brings the user the choice on such an attempt, the user may bypass the audit instead, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a bypass offered. A bypass needs no request. The script reads the log for the order and the identities of its events alone. So no file an earlier run wrote need remain.

Whether an audit was returned unfinished, and what the user chose for it, are the facts [`§ Design Log Entry § Facts`](#facts) declares.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Protocol:** true \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| requested | the outcome is unknown | true | false |
| returned unfinished | the report names unanswered judgments and awaits the user's choice | false | false |
| returned | the report awaits triage | false | false |
| settled | the completed attempt has a triage | false | true |
| failed | the attempt ended in failure | false | true |
| interrupted | the attempt ended by a confirmed stop | false | true |
| set aside | the user had the audit run again, or bypassed it | false | true |
| unanswered at exit | the outcome remains unknown in the former apply | false | true |
| returned at exit | the former apply retains the completion without a triage | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| requested | returned | the builder records `audit-completed` | not(judgments unanswered?) |
| requested | returned unfinished | the builder records `audit-completed` | judgments unanswered? |
| returned unfinished | returned | the builder records `audit-unfinished-call` | audit choice = "accept" |
| returned unfinished | set aside | the builder records `audit-unfinished-call` | audit choice = "answer the rest" |
| returned unfinished | set aside | the builder records `audit-unfinished-call` | audit choice = "start again" |
| returned unfinished | set aside | the builder records `audit-bypass` for the audit | none |
| returned unfinished | returned at exit | the builder frees the design | none |
| requested | failed | the builder records `audit-failed` | none |
| requested | interrupted | the builder records `audit-interrupted` | none |
| requested | unanswered at exit | the builder frees the design | none |
| returned | settled | the builder records `audit-triaged` | none |
| returned | returned at exit | the builder frees the design | none |

### Facts

**Records:**
  - **Name:** judgments unanswered? \
    **Type:** boolean \
    **Means:** whether the `audit-completed` entry gives an Unanswered above zero. A code audit's entry gives no Unanswered, and the fact is false for it

  - **Name:** audit choice \
    **Type:** string \
    **Values:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) \
    **Means:** the Audit Choice the `audit-unfinished-call` entry gives

### Audit Credit

For each audit type the design owes, `--check-audits` decides credit for the commit. It reads the records of that type since the last apply began. Freeing the design ends that apply. States at exit therefore supply no decision in a later apply. Determine the files the design changed under [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing). For a committed design the script checks the record of completion against the commit's authorization and revision. Later revisions create no debt for that design.

The script asks these questions:
- **Decision.** What is the latest decision of this type? Use the state of the latest attempt under [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt). A later bypass supersedes that attempt. A historical triage stands as settled with its recorded scope and report. With no decision use "missing".
- **Another position due?** Does the settled run leave a selected position without an attempt?
- **Scope covered?** Does the settled scope cover the scope required today?
- **Current evidence?** Does the type's evidence stand for the current revision?

The code audit's evidence stands where every condition holds:
- Each targeted run's Base Revision is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) gives that run.
- The last targeted run's Revision is the current revision.
- The last run's saved report meets [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) for the current revision and its assigned scope.
- Each earlier run holds complete evidence for the revision it read.
- A full code audit that a run leaves judgments to is settled, with its own evidence complete.

For specifications, test the design's whole change under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-targeted-audit-of-the-specs-lists). Use [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Coverage by Other Judgments`](/specs/methodology/design-workflow/design-refactor-refine.md#coverage-by-other-judgments) to credit evidence across runs.

An unanswered judgment counts toward commit credit only while its current fingerprint matches an unanswered judgment in a report the user accepted under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit). Acceptance leaves the gap on the report. It supplies no answer for reuse.

Where an owed type has no credit, `--check-audits` names each judgment still owed an answer, and any outstanding selection, even where the change itself needs no further answers. The builder takes in the result under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback).

A committed design owes no audit credit for the current revision. Only its record of completion is held, which matches the commit's authorization and the revision the commit made.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Decision, Another position due?, Scope covered?, Current evidence? \
**Input Values:**
  - Decision: "missing", "bypass", "requested", "returned unfinished", "set aside", "returned", "failed", "interrupted", "settled"

**Why:** The questions a change raises determine what remains due, independently of how a run was commissioned. The whole-change list can be reused for identical inputs while further obligations and answers remain subject to fresh evaluation. A code audit keeps its separate chain of revisions and depends on a settled full code audit only as [`specs/methodology/working-files/check-evidence.md § Check Evidence § What a Targeted Code Audit Is Assigned`](/specs/methodology/working-files/check-evidence.md#what-a-targeted-code-audit-is-assigned) permits.

| Decision | Another position due? | Scope covered? | Current evidence? | Result |
|---|---|---|---|---|
| "missing" | - | - | - | no credit, next required run needed |
| "bypass" | - | - | - | credit for this type |
| "requested" | - | - | - | no credit, outcome unknown |
| "returned unfinished" | - | - | - | no credit, awaiting the user's choice |
| "set aside" | - | - | - | no credit, the run the user chose is needed |
| "returned" | - | - | - | no credit, awaiting triage |
| "failed", "interrupted" | - | - | - | no credit, awaiting a retry decision |
| "settled" | true | - | - | no credit, next selected run needed |
| "settled" | false | false | - | no credit, a run over the scope required today is needed |
| "settled" | false | true | false | no credit, a targeted run of what is owed is needed |
| "settled" | false | true | true | credit for this type |

### The Report an Entry Names

A check's entry names its report, in the design's folder as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has it. The report takes the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives it.

### What a Check Counts

Each count of a check's entry is taken from its report, never given by the builder. Each finding the report holds is counted once, by the verdict of the Settlement settling it ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) gives each verdict its count. A finding is dropped as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has one dropped. A reviewer's own drop that the builder upholds counts in Dropped. The builder gives a finding of its own pass, self-review or handed-off judgment one of the same verdicts.

### Script Checks

**Records:**
  - **Name:** counts-taken-from-the-report \
    **Tests:** each check entry derives its counts under [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) from the same accepted reports as its version, proof and digests under [`§ Design Log Entry`](#design-log-entry) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** entry-at-the-version-read \
    **Tests:** a check's entry is stamped at the version its report's Reading records, a version the log held by the time the entry is appended, and an entry with no report at the version as it is appended, as [`§ Design Log Entry`](#design-log-entry) has an entry stamped \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`

  - **Name:** sub-scopes-named \
    **Tests:** each sub-scope an entry's Settled Sub-scopes holds, taken one at a time, is a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given \
    **Reads:**
      - `core-canon`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`

  - **Name:** settled-sub-scopes-keep-what-changed \
    **Tests:** each specifications request covers the sub-scopes required under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) and matches the returned evidence under [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-audit-choice`, `--log-entry`, `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-audit-choice`, `--log-entry`, `--check-audits`

  - **Name:** audits-run-or-bypassed \
    **Tests:** each audit due under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) for the apply has credit under [`§ Design Log Entry § Audit Credit`](#audit-credit) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-audits`

  - **Name:** post-apply-review-started-after-the-self-review \
    **Tests:** a post-apply review's cold agent starts only while a reading of the applied work stands, as [`§ Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](#when-a-reading-of-the-applied-work-stands) has one stand \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`, `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`, `--log-entry`

  - **Name:** commit-offered-after-the-last-reading \
    **Tests:** the work a commit is offered for, or made of, is work a reading stands over, as [`§ Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](#when-a-reading-of-the-applied-work-stands) has one stand. So no change reaches the commit unread, an edit the user did not mention among them \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** status-a-state-of-a-design \
    **Tests:** a design's own Status is a state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lists. No action writes the document of a design whose Status is no state, as that section has it. The workstack lists each such design as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has it listed \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-names`, `--free-design`, `--log-entry`, `--stamp-validation`, `--show-workstack`, `--check-workstack`, `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-names`, `--free-design`, `--log-entry`, `--stamp-validation`, `--show-workstack`, `--check-workstack`, `--check-design`

  - **Name:** entry-names-a-stamped-report \
    **Tests:** a check's entry is appended only where its report has a current stamp, or is a completed unsuccessful pass proving the fixes with a flaw found and a verified failure receipt, as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it. An unsuccessful pass has one entry, as [`§ Design Log Entry § Readiness for Review § What Qualifies a Launch`](#what-qualifies-a-launch) has it recorded \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** autopilot-entries-where-the-log-allows \
    **Tests:** each autopilot entry is permitted from the state immediately before it under [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling § The Autopilot on a Design`](/specs/methodology/autopilot.md#the-autopilot-on-a-design) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** activity-evidence-complete \
    **Tests:** each activity meets the prerequisites in force at its position in the log on append and replay. After Reassess, the script checks the order of diagnosis and dependent actions under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment). Each decision accounts for the original inventories. Recovery verifies the accepted reports and proofs under [`§ Design Log Entry`](#design-log-entry). After Apply at a step back each reading answers the issues due under [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Issues Due at a Reading`](/specs/methodology/working-files/checks-report/settlement.md#issues-due-at-a-reading). Each entry's Activity takes the subject and value [`§ Design Log Entry § What an Activity Records`](#what-an-activity-records) gives its kind. A joint agreement on the goals and the frame, and an approval the builder offers, follow the readings [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § A Settled Round`](/specs/methodology/design-workflow/design-refactor-refine.md#a-settled-round) has them wait on. An approval the user initiates is given only where a plan stands, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) has it. Each revision and launch is one [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) allows. A self-review of a plan is stamped, and its entry appended, only while the plan is the one its last pass read. A returned review is reconciled at its original start even after an edit or a send-back. A conversion preserves the milestones [`§ Design Log Entry § What an Earlier Log Establishes`](#what-an-earlier-log-establishes) gives the earlier log. Each occurrence the surviving evidence establishes has its entry, as [`§ Design Log Entry § The Evidence a Log Is Reconciled With`](#the-evidence-a-log-is-reconciled-with) has the two reconciled. The log contains each saved validation outcome once. No entry is appended while [`§ Design Log Entry`](#design-log-entry) has a validation bar one. A successful `--check-activities` reports the state and leaves the files unchanged \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-activities`, `--check-design`, `--stamp-validation`, `--stamp-settled-report`, `--check-self-review`, `--archive-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-activities`, `--check-design`, `--stamp-validation`, `--stamp-settled-report`, `--check-self-review`, `--archive-design`

  - **Name:** audit-events-identify-one-run \
    **Tests:** a request is admitted only as [`§ Design Log Entry § Admission of an Audit Request`](#admission-of-an-audit-request) has it. The events of each request stand only in the order [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives. A response names the audit and the report its request names. A response recording a completed hand-back names a report that exists, a code audit's being complete as that section has one complete. Triage reads that exact report. While an attempt stands in a state that is not terminal, its apply ends only by the design being freed. No audit is bypassed while an attempt of it bars the bypass, as that section has it. A triage entry of an older kind is read and never appended, as [`§ Design Log Entry`](#design-log-entry) has it \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`, `--check-settled-report`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`, `--check-settled-report`, `--stamp-settled-report`

  - **Name:** unfinished-audit-has-the-users-choice \
    **Tests:** each `audit-completed` entry of an audit of the specs holds as its Unanswered the count its report names. Where that count is above zero, no `audit-triaged` entry names that `audit-completed` entry's Request and the run earns no credit, until an `audit-unfinished-call` entry naming that Request holds the Audit Choice `accept`. The choice is the user's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-validation`

### When an Entry Is Appended

When a design returns to in-progress, its `entered` entry closes the prior apply. Record one new `apply` when application begins again. On recovery within an active apply, resume its existing entry.
**Pending changes.** The script keeps each inventory until the deciding steer or invalidation accounts for the entire set. The builder can record another inventory while the set is open. Until it closes, the prior agreement cannot support a new agreement, completion of drafting, enabling autopilot, review launch, plan approval, authority to apply or application.

**A reading after Apply at a step back.** The report's Reads cite the latest unused `applied-reading` Entry for the current choice and intended self-review. Its stamp or verified failure receipt covers that reference. An older, absent or reused start cannot identify the reading.

Each entry is appended when [`§ Design Log Entry`](#design-log-entry)'s kinds table has it appended, at the skill's step where its event ends. It is never appended in a sweep of the log after the work. The builder checks what the log then holds with `--check-activities` before it changes any further work, as [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) has that action run.

A check's entry is appended by the step running the check, as its settling ends with its report in hand. `--log-entry` appends it only where the report stands as [`§ Design Log Entry § The Report an Entry Names`](#the-report-an-entry-names) has it. The report must also be one that its workflow lets move to the workflow's state `entered`, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it. A report needs a stamp or, for an unsuccessful pass, a failure receipt. The entry for an unsuccessful pass grants no approval. The builder takes each refusal of an entry in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

**What the appending reads.** Appending an entry reads the design's header, log and steering decisions. It reads the design's kept observations, whatever the entry, and refuses every entry while one of them fails [`specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]`](/specs/methodology/working-files/kept-observation.md#script-checks). Of a check's report, it reads the counts, the version in the Reading, and the stamp or the failure receipt. For a review round it also selects the eligible judgments under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round). It reads the candidate reports to identify the judgments and research. It verifies the stamp against the selected contents. For a nonempty selection it records the corresponding keys. For an empty selection it records `none`. For each other file the stamp covers, the appending reads its contents to verify the hash. The other refusals kept with the appending read only what bears on that entry. So a design whose other parts do not parse still takes an entry. Appending runs no test.

**A check's entry and the goals.** No check's entry is appended before the `goals-agreed` entry of its major version, since no check's report stands before the agreement of the goals it is judged against ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

**A check the work moves on from.** The work can move on while a check runs or is settled, as by the user's approval, a set of steers, a send-back, the step back or a design reassessment. On return the builder takes in the report under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). It still settles each of the check's findings in its report before the check's entry is appended. Each Settlement says what became of its findings ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). Where the report owes the statement, its Settlement states how the check ended ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). Each returned report therefore has an entry. No stop by itself yields a check report or a check entry. Work stopped before it handed anything back shows in the log through the Running Work of the `steer` or `step-back` entry. A review stopped so has its `review-stopped` entry too. An approval given at the step back is a `plan-approval` entry after the `step-back` entry.

**The Review Basis.** Which work a review reads is set by the decision at launch, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review) has it. The script records the Review Basis it computes for that work. A proposal's basis covers the entire Purpose, the goals, the frame with its supporting assessments, and the decisions defining its reach. A plan's basis covers the agreed proposal and the steps. For agreement, the commitments are the agreed account in the Purpose, goals, exclusions, application impact, scope cases, Approach and Frame Outcomes, including the grounds they state. The script compares the contents of the agreed sections independently of their titles. It can verify an earlier decision against the unchanged account before a clarification. The builder and reviewer judge continuity under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § When the Agreement Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#when-the-agreement-stands). For the effect of new evidence on agreement see [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work). The first agreement takes the reviewed proposal's basis. Reaffirming an unchanged agreement consumes no new reading. The script uses the same basis through self-review, successful validation and independent review. It checks the launch when a report returns. So a later change cannot give an earlier reading credit for work it never judged.

**Agreement and approval.** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) sets when the user first agrees to the goals and releases the sweep. When a new joint agreement on the goals and the frame, or the builder's offer of a plan's approval, goes to the user is decided by [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § A Settled Round`](/specs/methodology/design-workflow/design-refactor-refine.md#a-settled-round). An approval the user initiates follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval). Earlier entries establish the milestones they recorded. They supply no review of a new revision.

#### Script Checks

**Records:**
  - **Name:** goals-agreed-before-checks \
    **Tests:** no check's entry stands before a `goals-agreed` entry of its major version, as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`
