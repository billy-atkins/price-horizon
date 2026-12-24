## Design Log Entry

A design's log records what happened in the design's work, an entry for each check of its work and each event of its workflow, so it shows the journey. The process drives the log's entries, and the log never drives the process. Each entry is appended as its event happens, and no rule places an entry before or after another so that a check can find it. The process reads earlier entries to decide which options are valid from where the work stands, as the design script's refusals, the version worked out from the log and the routing of the work read them. Entries are only appended: no entry's record of its event is edited, moved or inserted after it, and a change to the log's form reaches the log as it reaches every working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). Since each entry stands where its event happened, the log's order is what happened, and a rule reads it as it reads any record.

This section declares the log's form, and what the design script reads from the log to launch a review, admit an audit and credit one. What an entry means to any other check or state is stated where that check or state is. An entry holds values alone. Each entry is appended through the design script of the skill writing the design, by its `--log-entry`. The script counts the entry among its kind and stamps it with the UTC time of appending, so the timestamps stand in the order the entries were appended, and a check holds the entries' order to them. It stamps each entry with the version of the design its work read ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). A check's entry takes the version its report's Reading records, and the script refuses a version the log never held. An entry with no report takes the version as it is appended. So research handed off before a set of steers and handed back after it stands after the set's entry, at the version before the set. A round settled after a set stands at the version its reviewers read. A report whose Reading records no version, written before the Reading held one, is read at the version of the entry naming it.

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
| Dropped | false | where its kind gives it | | text | the count of findings its report holds dropped, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding dropped and [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) has them counted, a whole number |
| Led To | false | where its kind gives it | | text | the state the work went into as the check's settling ended, whatever took it there |
| Settled Judgments | false | where its kind gives it | | text | the entry keys of the handed-off judgments settled with this review round ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)), in numeric order, separated by semicolons, or `none` |
| Reason | false | where its kind gives it | | text | why the design entered in-progress, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: entry reason]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Approval | false | where its kind gives it | | "approved", "approved and apply" | the user's approval of the plan |
| Cause | false | where its kind gives it | | text | what caused the design reassessment, written in one of two forms. For a changed foundation it is `changed foundation:`, then each design the design was freed from, by the name its Depends On Designs held, followed by `finished` or `gone`, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a name of each read, separated by semicolons, as `changed foundation: {design} finished; {design} gone`. For one chosen at the step back it is `step back:`, then what brought the design to the step back, one of `a run of flaws`, `a run of send-backs`, `passes that did not converge` and `the user's word`, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the step back reached. An entry appended before the entry held a Cause holds none, stands as it was written, and is read as one chosen at the step back |
| Decision | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | what the user decided at the step back, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: design reassessment]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Diagnosis | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | the diagnosis the design reassessment recorded, the path of its file in the design's folder, sitting as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has a diagnosis sit |
| Places | false | where its kind gives it | | text | where the edit lies, each a path, its section after it where the edit lies in one, separated by semicolons |
| Steering Decision | false | where its kind gives it | | text | the Name of each Steering Decision ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)) of the set of steers it logs, separated by semicolons |
| Cuts Short | false | false | none | text | an old log's field, which no entry appended holds: in a log written before a check's report stated how it ended, the Entry of each check a `steer` or `reassessment` entry cut short, read only for a report holding no such statement ([`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement)) |
| Running Work | false | false | none | text | each researcher and reviewer still working as the set closed or the step back was reached, and the user's call on it, `stopped` or `continued`, or `cut short` where a run reaching its length cut it short, separated by semicolons: a check named by the Entry it takes, and work stopped before it handed anything back by its kind and its brief |
| Choice | false | where its kind gives it | | "keep revising", "feedback", "good enough" | the user's choice after passes that did not converge, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| Settled Sub-scopes | false | where its kind gives it, in an audit's entry only where the audit is of the specs | | text | each sub-scope settled for the audit, targeted or full, by the user, a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given, separated by semicolons |
| Audit Kind | false | where its kind gives it | | "targeted", "full" | the kind of run the request commissions, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has an audit's kind. An entry appended before the entry held an Audit Kind holds none, stands as it was written, and is read as a full audit's |
| Audit | false | where its kind gives it | | "specs", "code" | which audit the event concerns |
| Audit Report | false | where its kind gives it | | text | the repository-relative path chosen under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), spelled identically throughout the run. A specs path starts with `.ai/tmp/audit-specs/`. A code path starts with `.ai/tmp/audit-spec-implementation/` |
| Request | false | where its kind gives it | | text | the Entry of the request for this run, such as `audit-requested-1` |
| Unanswered | false | where its kind gives it, in an audit's entry only where its Audit is `specs` | | text | the count of judgments the audit's report names as unanswered, a whole number, which the design script takes from the report |
| Audit Choice | false | where its kind gives it | | "accept", "answer the rest", "start again" | the user's choice on an audit handed back with judgments unanswered, a Choice of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) |
| Words | false | where its kind gives it | | text | the user's words enabling or disabling the autopilot, quoted |
| Call | false | where its kind gives it | | text | the call the user answered while the autopilot was enabled, written as its kind, a colon and what it was made of. Its kind is a value of The call in the table of [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls). A finding's call is made of the key of each Finding it settles, with the report holding it. Any other call is made of the part of the design or the state it was answered at |
| Activity | false | where its kind gives it | | text | what the entry's event was about, one JavaScript Object Notation (JSON) object on one line, written as [`§ Design Log Entry § What an Activity Records`](#what-an-activity-records) has it |
| Review Basis | false | false | none | text | the decision and fingerprint recorded by the script for a pre-apply reading, its validation, launch or joint agreement. Earlier entries keep their recorded form |

An audit run's report belongs to the audit's skill, and Audit Report names it even before the file exists. The design script takes Audit and Audit Report for each later event of a run from the request the event names. The one check report a run has is the triage the builder writes, which `audit-triaged` names. In earlier logs `audit-specs` and `verify-spec-implementation` remain triages with their original fields, numbering, report directories and Reads, and neither kind can be appended.

The kinds table gives each kind of entry the fields it holds beside Entry, Timestamp and Design Version, the report it names and when it is appended:

**Reference Key:** Kind \
**Required:** Fields, Report, Appended

| Kind | Fields | Report | Appended |
|---|---|---|---|
| `design-refactor-refine` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity | the builder's own report | as the pass ends |
| `self-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity, Review Basis | the builder's own report | as the self-review ends |
| `handed-off-judgment` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped | the builder's own report | as the settling of a judgment the builder handed off ends. For research, that is as the builder takes its Read Assessments in. For a judgment settled with a round, it is as the round's settling ends ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)) |
| `adversarial-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments | a review's report | as the round's settling ends |
| `post-apply-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments | a review's report | as the round's settling ends |
| `audit-requested` | Audit, Audit Report, Audit Kind, Settled Sub-scopes | none | when the builder commissions one run, with its destination chosen, before dispatch or assignment preparation |
| `audit-completed` | Audit, Audit Report, Request, Unanswered | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-completed` |
| `audit-failed` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-failed` |
| `audit-interrupted` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-interrupted` |
| `audit-unfinished-call` | Audit, Audit Report, Request, Audit Choice | none | as the user chooses what follows an audit handed back with judgments unanswered, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has the choice |
| `audit-triaged` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Audit, Audit Report, Request | the builder's triage of an audit | as the builder finishes settling the completed run |
| `entered` | Reason | none | as the design enters in-progress |
| `goals-agreed` | none | none | as the user agrees to the goals of a major version |
| `plan-change` | none | none | as the builder's revision of the steps at drafting or changing ends, before its Design, Refactor, Refine pass and its self-review |
| `plan-approval` | Approval | none | as the user approves the plan |
| `steer` | Steering Decision, Running Work | none | as the set of steers closes ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)) |
| `user-edit` | Places | none | in any state of the apply, or while the design is sent back with its changes kept, as the user confirms the edit intended |
| `step-back` | Running Work | none | as the step back is reached, once the user's calls on the work then running are made, whatever the user then decides there |
| `design-reassessment` | Cause, Decision, Diagnosis | none | as the design reassessment is made, so it starts the major version the design is then worked in. One chosen at the step back is appended as the diagnosis is recorded, before the rebuild's goals are agreed. One made for a changed foundation is appended as the design is freed, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has it appended |
| `reassessment` | Decision, Cuts Short, Running Work | none | none is appended: an old log's entry, read under the fields it was written with, starting a major version where its Decision is other than `go on`, as [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has it |
| `another-round` | none | none | as the user requests another adversarial round before approval |
| `passes-choice` | Choice | none | as the user chooses to keep revising, gives feedback at the choice, or chooses to accept the last pass's fixes as good enough |
| `apply` | none | none | as applying begins |
| `direct-edit` | Places, Activity | none | when the authorized edit is made |
| `audit-bypass` | Audit | none | as the user gives the word bypassing that audit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given, one entry for each audit bypassed |
| `autopilot-enabled` | Words | none | as the user enables the autopilot ([`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling)) |
| `autopilot-disabled` | Words | none | as the user disables the autopilot. A design reassessment, which disables it as [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling) has it, takes none, its `design-reassessment` entry standing for it |
| `autopilot-user-answer` | Call | none | as the autopilot stops the work for the user at a call, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call stop the work. It is appended too as the user, on the user's own word, answers a call the autopilot could have settled |
| `history-started` | Activity | none | at the first use of an entry holding an Activity |
| `frame-agreed` | Review Basis | none | as the user agrees to the current goals and frame together, including renewed agreement |
| `drafting-finished` | none | none | at the end of drafting, after the builder's checks and any choice of review settings |
| `frame-invalidated` | Activity | none | as a send-back requires changed goals or framing, before the return to in-progress |
| `dependencies-cleared` | Activity | none | as freeing removes dependencies before agreement on goals |
| `review-settings` | Activity | none | as review settings are chosen |
| `review-started` | Activity, Model, Effort, Review Basis | none | before dispatch, once [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) allows the launch |
| `review-stopped` | Activity | none | as a review ends without a report |
| `validation-passed` | Activity, Review Basis | none | as a validation review succeeds |
| `validation-failed` | Activity | none | as a validation review fails |
| `validation-interrupted` | Activity | none | on recovery of an attempt that ended without a result |
| `plan-declined` | none | none | as the user declines the plan |
| `step-back-choice` | Activity | none | as the user answers the step back |
| `apply-authorized` | none | none | as the user authorizes applying an approved plan, including when the same answer approves the plan |
| `result-reviewed` | Activity | none | as the user answers a review of the applied result |
| `feedback-received` | Activity | none | as each piece of feedback on the applied result arrives, even when its treatment waits |
| `feedback-resolved` | Activity | none | as a piece of feedback is taken up, or released on return from the apply |
| `commit-authorized` | Activity | none | as the user gives permission to commit |
| `commit-failed` | Activity | none | as an attempted commit fails |
| `committed` | Activity | none | as the commit succeeds |
| `applied-without-commit` | Activity | none | as the user accepts the settled result in a project without version control |
| `abandonment-chosen` | none | none | as the user abandons the design |
| `abandoned` | none | none | as the design becomes abandoned |
| `handoff-chosen` | Activity | none | as the destination of work the design hands on is chosen, before the work is written there |
| `design-spawned` | Activity | none | as the builder records a new linked design |
| `follow-up-logged` | Activity | none | as the builder logs a follow-up |
| `handoff-updated` | Activity | none | as the builder places the work in an existing design or follow-up |
| `summary-returned` | Activity | none | as a summary for an index returns |
| `observation-triaged` | Activity | none | as the user triages an observation or changes its triage |
| `edit-reverted` | Activity | none | as an accidental user edit is undone |
| `review-requested` | Activity | none | as a further post-apply review is requested |
| `audit-repeated` | Activity | none | as a further audit is chosen |
| `finding-decided` | Activity | none | as a finding is decided |
| `change-authorized` | Activity | none | as the user authorizes an edit, one entry for each edit even when one answer grants several permissions |
| `branch-authorized` | Activity | none | as the user authorizes a new branch |
| `branch-created` | Activity | none | as the branch is created |
| `work-discarded` | Activity | none | as work is discarded on send-back or abandonment |
| `work-retained` | Activity | none | as work is retained on send-back or abandonment |
| `review-lapse-decided` | Activity | none | when the user personally chooses how to proceed after acknowledging a lapse. Any separate approval or request is recorded by its own kind |
| `review-lapse-acknowledged` | Activity | none | when the user acknowledges a review that ran without a proven start. The decision stays pending |

The log alone tells which calls the autopilot settled. Each call settled after an `autopilot-enabled` entry and before the next `autopilot-disabled` or `design-reassessment` entry is the autopilot's. A call an `autopilot-user-answer` entry names is the exception, which the user answered.

A `history-started` entry marks where the current form begins in a log and records what stood there. Its value gives whether the goals and frame are agreed, then whether the steps are drafted, each `yes`, `no` or `unknown`. The evidence for the two readings follows, then the current revision and the identity of each linked design, follow-up and outstanding report already present. At a design's creation both answers are `no`. At the conversion of an earlier log, the script reads only what the earlier form establishes, in the order it was written:
- An approval establishes both at approval.
- A reset withdraws both.
- A send-back whose reach cannot be established leaves both uncertain.
- A settled check stamped against a complete draft proves only what was required before that check began.
- The presence of written text establishes no agreement and no approval.
- A revision alone establishes neither completion nor continuing agreement.

The script reports any uncertainty to the builder. The builder takes the report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before relying on the fact. It renews agreement or finishes drafting where the work needs a fact that cannot be recovered. Every later reading preserves the boundary ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)).

A validation reserves an attempt identifier and its purpose before it starts. The validator durably records the identifier, purpose and outcome before it returns, displays a result or makes a successful stamp visible. That record establishes the result. Recovery records a saved outcome once, even when the entry was written before the interruption. Only a reservation without a result and without a live writer establishes an interruption. A retry takes a fresh identifier. When recording fails, the builder takes the failure in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, and finishes the pending work before another action. Diagnostic readings outside validation do not count.

An entry falls due when the work establishing its occurrence completes. The builder checks the resulting state before leaving that work. At resumption, validation and archival, the script reconciles the log with the evidence that survives. It compares only evidence that belongs to the design and is later than conversion:
- A child design naming its parent establishes the corresponding handoff.
- A returned report establishes that a review ran. It cannot prove when the review started or whether the prerequisites held. The script reconciles its assignment under [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before it treats the absence of a start as an unresolved lapse.
- A saved validation result proves the outcome for its attempt.
- A terminal status proves the corresponding finish. Work under version control needs a commit too.
- A commit for this work identifies the accepted revision and must match its authorization.
- A recorded execution requires its own authorization wherever the action requires one.

A placement at a new or existing destination needs its own decision and its own verified write. A choice alone proves no write. The script compares the destination as it stood at the choice with the destination as written. An update of a child design adds the text identifying the work. A follow-up's entry matches the text approved for that decision, and names the work and the source design in its [`specs/methodology/working-files/follow-up.md § A Follow-up [Part: Body]`](/specs/methodology/working-files/follow-up.md#a-follow-up). What the record of a handoff keeps of a follow-up is set by [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up). Later removal leaves the witnessed placement valid. As work is handed on, the builder checks the history of the design handing it off and that of the design receiving it.

The script identifies a source occurrence the same way across every witness. It counts the occurrence once, even when both a report and a later action establish it. It compares each witnessed occurrence with its own entry before evidence is removed or overwritten. Where either identity or timing cannot be established, the script reports the uncertainty separately from omissions. A pending action or a historical record alone cannot establish a new omission.

### What an Activity Records

An Activity's `subject`, a nonempty string, identifies one occurrence. Its `value` holds the details its kind gives. A single detail is a string. Several are a list of nonempty strings, in the order the kind gives them. Line breaks inside a string are encoded.

A log entry is identified by its full Entry, an earlier occurrence of the same work. A subject outside the log is identified by its recorded key, qualified by its report or design where the key alone does not identify it. A subject with no separate record is identified by the work it concerns. A destination that is a design is named as the design handing off the work names designs in its own header, by name alone in the same plans folder and with the folder before the name in another.

A decision and its execution are recorded apart, even where one answer authorizes several actions. An execution's subject is the Entry authorizing it, and it uses that authorization up. An action repeated takes an authorization of its own. A failed commit leaves its authorization unused. An authorization alone requires no execution. A direct edit is made in the apply its authorization names, and its Places are the places that authorization gives. Two authorizations for the same place remain distinguishable by Entry.

The script writes the whole Activity of `history-started`, `design-refactor-refine`, `self-review`, `dependencies-cleared` and each validation, and the value of `review-started`. An entry of `design-refactor-refine`, `self-review` or `direct-edit` appended before its kind held an Activity stands as it was written.

**Reference Key:** Entry Kind \
**Required:** Subject, Value

| Entry Kind | Subject | Value |
|---|---|---|
| `design-refactor-refine` | its own Entry | the plan digest, as [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) has it taken |
| `self-review` | its own Entry | for a proposal, its Review Basis. For the steps, the plan digest of the pass before it. For applied work, the report's stamp. For an unsuccessful pass over applied work, `failed:` and the identifier in its failure receipt |
| `direct-edit` | the `change-authorized` Entry | none |
| `history-started` | the last earlier Entry, or `none` | the readings [`§ Design Log Entry`](#design-log-entry) has it record |
| `frame-invalidated` | the cause of the send-back | none |
| `dependencies-cleared` | the design freed | each dependency removed |
| `review-settings` | the work under review | the model and effort requested for each phase |
| `review-started` | the coming review's Entry | the qualifying self-review's Entry, then the revision it checked |
| `review-stopped` | the `review-started` Entry | none |
| `validation-passed` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `validation-failed` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `validation-interrupted` | the validation's purpose, `review` or `approval` | the attempt's identifier |
| `step-back-choice` | the `step-back` Entry | the user's choice, `design reassessment`, `approved` or `steer` |
| `result-reviewed` | the current `apply` Entry | the user's answer, `approved`, `another round` or `feedback` |
| `feedback-received` | the current `apply` Entry | the user's words |
| `feedback-resolved` | the `feedback-received` Entry | what became of the feedback |
| `commit-authorized` | the current `apply` Entry | the full Git tree ID offered |
| `commit-failed` | the `commit-authorized` Entry | none |
| `committed` | the `commit-authorized` Entry | the full commit ID, whose tree is the one authorized |
| `applied-without-commit` | the current `apply` Entry | none |
| `handoff-chosen` | the work handed on | the one destination chosen |
| `design-spawned` | the `handoff-chosen` Entry | the new design, the destination chosen |
| `follow-up-logged` | the `handoff-chosen` Entry | the follow-up's name, the destination chosen |
| `handoff-updated` | the `handoff-chosen` Entry | the design or follow-up updated, the destination chosen |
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

### Readiness for Review

The builder runs `--check-activities` before changing work. The script checks an attempted revision entry or launch through `--log-entry`, a launch before its dispatch, and writes nothing where it refuses one. The builder takes what either action reports in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. What the script does with a revision or a launch is decided by the following questions:
- **Stop due or unanswered?** Whether the history up to that action holds a step back that is due, or one the user has not answered.
- **Launch?** Whether the action launches a review, rather than recording a revision.
- **Current self-review?** Whether the latest self-review of this phase qualifies the launch.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stop due or unanswered?, Launch?, Current self-review?

| Stop due or unanswered? | Launch? | Current self-review? | Action |
|---|---|---|---|
| true | - | - | stop for the user's decision |
| false | false | - | allow revision |
| false | true | false | refuse dispatch and return to the missing reading |
| false | true | true | record the start before dispatch |

**A stop.** The script finds a stop from the consecutive design flaw rounds, implementation flaw rounds and send-backs, each held to its run length, in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts). It applies [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](/specs/methodology/design-workflow/design-refactor-refine.md#a-run-at-its-length) to the round that completed a run, reading the approval that ended that round and never the approval of an earlier one. A stop stays due through interruption, a send-back or a new request. A step back leaves its answer due until the user chooses a route, including abandonment. Only the user's choice at that stop permits the corresponding route. Reports, the choice and the work of diagnosis can still be recorded.

**What qualifies a launch.** A self-review qualifies a launch by the work it read:
- For a proposal, it read the current Review Basis. Retained steps are outside that reading.
- For a plan, it read the steps as they stand. The script takes the plan digest at the end of the Design, Refactor, Refine pass, before the self-review begins, and the builder reads that revision. The script compares the live plan with that digest as the self-review is stamped, as its entry is appended and at launch.
- For applied work, its reading stands as [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks) has a reading stand, including any later passes that check accepts.

Before the apply, a successful validation of the same reading must also follow the self-review. A missing baseline, a revision since or a new phase sends the work back through the pass and the self-review. Even an edit before stamping requires another reading. An unsuccessful pass over applied work is recorded against its verified failure receipt. It counts once under the pass limit and qualifies no launch, and an older success cannot cover it.

The plan digest covers the design's header, goals, frame, steps and other design text as read. It leaves out the Status, Version and Validated header fields and the entire Design Log Entries section. Its form is a stamp's ([`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp)).

**A launch and its lapse.** A retry needs its own start. The script refuses a launch for an assignment whose report already exists. A stopped attempt proves nothing about a retry. A later edit cannot invalidate an earlier start. A review already run keeps its report and actual outcome. Where its start is missing or unearned, the review has lapsed. The builder brings the lapse to the user before further review, approval or completion, even if no further round follows. It waits for the acknowledgement and then for the user's choice, even across interruption. Neither is the autopilot's to give, as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has it. An acknowledgement belongs to one returned review and stands for neither its launch nor its outcome. A repeat requires a new eligible launch in its phase. A pending post-apply repeat waits through a send-back and is due again when the next apply begins. Continuing retains the result. Neither choice supplies a missing reading, grants approval or clears a stop. Unknown earlier evidence stays unknown. No start is invented for it, and no earlier log is rewritten.

### Admission of an Audit Request

For a well-formed request of a named audit type, `--log-entry` checks whether the request can start a new attempt.
- **Applying?** Is the design in an apply?
- **Pending?** Does this type already have an attempt in this apply in no terminal state, as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives an attempt its state?
- **Open?** Has the apply remained open to new runs without a set of steers closing?
- **Valid path?** Does Audit Report name a file under the designated audit directory without a path alias?
- **Available?** Are the report and its assignment unused across requests and absent on disk, with no file in the way?
- **Scope covered?** Does the request include every sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) requires? Code alone has no sub-scope choice and meets this condition.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Applying?, Pending?, Open?, Valid path?, Available?, Scope covered? \
**Why:** Only an accepted request can start a history. A refused request must leave any earlier attempt intact.

| Applying? | Pending? | Open? | Valid path? | Available? | Scope covered? | Disposition |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | refuse outside an apply |
| true | true | - | - | - | - | refuse overlapping attempts |
| true | false | false | - | - | - | refuse after a set of steers closes |
| true | false | true | false | - | - | refuse the path |
| true | false | true | true | false | - | refuse the unavailable destination |
| true | false | true | true | true | false | refuse the incomplete scope |
| true | false | true | true | true | true | append the request |

### An Audit Attempt

An `audit-requested` entry starts one attempt. Read its state from the subsequent entries naming that request in log order. Freeing the design ends each attempt still outstanding in the apply, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has a design freed. Each retry starts a separate history. Neither a bypass nor a change to the evidence rewrites a recorded outcome.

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
| set aside | the user had the audit run again | false | true |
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
    **Values:** "accept", "answer the rest", "start again" \
    **Means:** the Audit Choice the `audit-unfinished-call` entry gives

### Audit Credit

`--check-audits` decides, for each type of audit the design owes, whether the type has its credit for the commit. It reads the type's records in the log since the last apply entry: an explicit bypass, a historical triage and the attempts, targeted and full. A historical triage provides its own scope and report.
- **Decision.** What governs this type? The latest of the type's records governs. It is "missing" where the log holds none. It is "bypass" for an explicit bypass. It is "settled" for a historical triage. For an attempt, targeted or full, it is the attempt's state, as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives an attempt its state. An attempt that freeing the design ended belongs to a former apply, so its two states at exit are no Decision.
- **Scope covered?** Does the settled scope cover the scope required today?
- **Current evidence?** Does the type's evidence stand for the current revision?

The code audit's evidence stands where all of these hold:
- The type's targeted runs join. The first run's Base Revision is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) gives a first run. Each later run's Base Revision is the Revision the run before it read. The last run's Revision is the current revision.
- The last run's saved report meets [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) for the current revision and its assigned scope.
- Each earlier run holds complete evidence for the revision it read.
- A full code audit that a run leaves judgments to is settled, with its own evidence complete.

The specs audit's evidence stands where every judgment owed for the design's whole change is accounted for. The change starts where [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) has a first run's change start, and ends at the current revision. `--check-audits` lists its judgments over the required sub-scopes itself, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a targeted audit's judgments listed. It reads no run's own list. A judgment is accounted for where that section has it owed no answer. It is also accounted for where it stands, its text unchanged, among the unanswered judgments of a report the user accepted.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Decision, Scope covered?, Current evidence? \
**Input Values:**
  - Decision: "missing", "bypass", "requested", "returned unfinished", "set aside", "returned", "failed", "interrupted", "settled"

**Why:** An answer is good for the text it was given on, whichever audit asked for it, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer good. So a full audit's answers count toward the commit as a targeted audit's do, and no judgment is read twice for the sake of the audit's kind. A settled attempt keeps its place in the log when the audited files change, and only the judgments the change touched or newly raises are owed. Every targeted run of the specs and `--check-audits` list the same change, so no run's list has to be joined to another's. A code audit keeps no answer to a single judgment, and a full code audit reads no change against what it replaced. So the commit rests on a targeted code run, whatever full code audit stands. `--check-audits` builds the list of the specs' judgments once for a revision. Building the list makes every search that pairs a unit with another place. Those searches take minutes over a large project, and `--check-audits` runs many times in an apply. While the list stands, `--check-audits` still adds the further reading a reader names, and still reads each listed judgment's answer against the files.

| Decision | Scope covered? | Current evidence? | Result |
|---|---|---|---|
| "missing" | - | - | no credit, first run needed |
| "bypass" | - | - | credit for this type |
| "requested" | - | - | no credit, outcome unknown |
| "returned unfinished" | - | - | no credit, awaiting the user's choice |
| "set aside" | - | - | no credit, the run the user chose is needed |
| "returned" | - | - | no credit, awaiting triage |
| "failed", "interrupted" | - | - | no credit, awaiting a retry decision |
| "settled" | false | - | no credit, a run over the scope required today is needed |
| "settled" | true | false | no credit, a targeted run of what is owed is needed |
| "settled" | true | true | credit for this type |

### When an Entry Is Appended

Each entry is appended when [`§ Design Log Entry`](#design-log-entry)'s kinds table has it appended, at the skill's step where its event ends, never in a sweep of the log after the work. A check's entry is appended by the step running the check, as its settling ends with its report in hand. `--log-entry` appends it only where the report stands as [`§ Design Log Entry § The Report an Entry Names`](#the-report-an-entry-names) has it, and only in a move to entered that [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) allows. So a report is stamped first, or is an unsuccessful pass with its failure receipt, whose entry grants no approval. The builder takes each refusal of an entry in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

**What the appending reads.** Appending an entry reads the design's header, log and steering decisions. It reads the design's kept observations, whatever the entry, as [`specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]`](/specs/methodology/working-files/kept-observation.md#script-checks) has them read. Of a check's report, it reads the counts, the version in the Reading, and the stamp or the failure receipt. For a review round it also selects the eligible judgments under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round). It reads the candidate reports to identify the judgments and research. It uses the same selected contents to verify the stamp and records the corresponding keys, or `none` for an empty selection. For each other file the stamp covers, the appending reads its contents to verify the hash. The other refusals kept with the appending read only what bears on that entry. So a design whose other parts do not parse still takes an entry. Appending runs no test.

**A check's entry and the goals.** No check's entry is appended before the `goals-agreed` entry of its major version, since no check's report stands before the agreement of the goals it is judged against ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

**A check the work moves on from.** The work can move on while a check runs or is settled, as by the user's approval, a set of steers, a send-back, the step back or a design reassessment. The builder still settles each of the check's findings in its report before the check's entry is appended. Each Settlement says what became of its findings ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). Where the report owes the statement, its Settlement states how the check ended ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). So every check that handed back a report has its entry, and no entry is appended while its report holds a finding it does not settle. No stop by itself yields a check report or a check entry. Work stopped before it handed anything back shows in the log through the Running Work of the `steer` or `step-back` entry alone. An approval given at the step back is a `plan-approval` entry after the `step-back` entry.

**The Review Basis.** The script identifies the review from the work at launch. Until joint agreement, the work is the proposal. It comprises the problem, the goals, the frame with its supporting assessments, and the decisions defining its reach. A plan's reading includes the agreed proposal and the steps. The script records the Review Basis it computes for the decision in hand. It uses that same basis through self-review, successful validation and independent review. It checks the launch when a report returns, so a later change cannot give an earlier reading credit for work it never judged.

**Agreement and approval.** Agreement on the goals alone comes before research and requires no review. When a new joint agreement on the goals and the frame, or the builder's offer of a plan's approval, goes to the user is decided by [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § A Settled Round`](/specs/methodology/design-workflow/design-refactor-refine.md#a-settled-round). An approval the user initiates follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval). Earlier entries establish the milestones they recorded. They supply no review of a new revision.

### The Report an Entry Names

A check's entry names its report, in the design's folder as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has it. The report takes the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives it.

### What a Check Counts

Each count of a check's entry is taken from its report, never given by the builder. Each finding the report holds is counted once, by the verdict of the Settlement settling it ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) gives each verdict its count. A reviewer's own drop that the builder upholds counts in Dropped. The builder gives a finding of its own pass, self-review or handed-off judgment one of the same verdicts. Each of those entries gives the Model and Effort [`§ Design Log Entry`](#design-log-entry) defines.

### Script Checks

**Records:**
  - **Name:** counts-taken-from-the-report \
    **Tests:** each count of a check's entry is the count its report gives, each finding counted once by the verdict of the Settlement settling it, as [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** goals-agreed-before-checks \
    **Tests:** no check's entry stands before a `goals-agreed` entry of its major version, as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it: `--log-entry` refuses such an entry as it is appended, and the validation review reads the order over the whole log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** entry-at-the-version-read \
    **Tests:** a check's entry is stamped at the version its report's Reading records, a version the log held by the time the entry is appended, and an entry with no report at the version as it is appended, as [`§ Design Log Entry`](#design-log-entry) has an entry stamped \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** sub-scopes-named \
    **Tests:** each sub-scope an entry's Settled Sub-scopes holds, taken one at a time, is a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given: `--log-entry` refuses an entry naming anything else as it is appended, and the design's check reads the whole log \
    **Reads:**
      - `core-canon`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** settled-sub-scopes-keep-what-changed \
    **Tests:** sub-scopes settled for a design's audit of the specs, targeted or full, hold each of the design's sub-scopes, read as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) has them read, whoever settles them. Both `--show-audit-choice` and `--log-entry` at a specs request refuse a choice that drops a required sub-scope. At hand-back, if an assignment exists, `--log-entry` requires its scope to match the request exactly. For specs the assignment must name the settled sub-scopes. For code it must name code alone. An unreadable or mismatched scope leaves the request open. At triage the scope is the request's. The scope required today is checked again at the commit. \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-audit-choice`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-audit-choice`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** audits-run-or-bypassed \
    **Tests:** each audit the design owes since the last apply has its credit, as [`§ Design Log Entry § Audit Credit`](#audit-credit) has it, or an explicit `audit-bypass` entry naming it. This holds before the builder brings the user the commit or, where the project has no version control, before the design becomes applied. The design owes the specs audit where it changed a file lying in a sub-scope for which [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) gives a run of that audit. The design owes the code audit as that section gives a design changing code its code audit. The design's changes are read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. Where an owed audit has neither its credit nor a bypass entry, `--check-audits` refuses the design. It names each judgment still owed an answer, or the audit where none has run. After commit only the record of completion is checked against the authorization and resulting revision \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-audits`

  - **Name:** post-apply-review-started-after-the-self-review \
    **Tests:** a post-apply review's cold agent starts only while a reading of the applied work stands. That reading is a `self-review` entry after the design's last `apply` entry. It stands where no unit of the work has changed since that self-review read it, whether by the builder's fix or the user's edit, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has the stamped report keep what it read. It stands too where a later `passes-choice` entry accepts the self-review's fixes as good enough and the report's stamp still holds the work. Where no reading stands, `--check-self-review` reports the design, naming the rule and each changed unit, and writes nothing. It judges only a review about to start, never one a log already records. No other action reads the order \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** commit-offered-after-the-last-reading \
    **Tests:** at awaiting the commit, a reading of the applied work stands as [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks) has a reading stand. This holds before the builder shows the user the work for the commit, and again as it acts on the user's approval of the commit. So no change reaches the commit unread, an edit the user did not mention among them. Where no reading stands, `--check-self-review` reports the design, naming the rule and each changed unit, and writes nothing. It judges only a commit about to be offered or made, never one a log already records \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** status-a-state-of-a-design \
    **Tests:** a design's own Status is a state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lists. The first check run on a design, before any other act on it, reports a Status that is missing or is no state. It names that Status and the states, beside each name it reports, and writes nothing. While the Status stands so, every action writing the design document refuses the design, naming the Status, and writes nothing. The workstack lists each such design apart, naming its Status, and never among the designs ready to work \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-names`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--free-design`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-validation`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-workstack`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-names`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--free-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-workstack`

  - **Name:** entry-names-a-stamped-report \
    **Tests:** a check's entry is appended only where its report has a current stamp, or is a completed unsuccessful pass proving fixes with a counted finding and a verified failure receipt, as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it. Such a pass is logged once. The appending makes no other check of the report than the refusals the canon keeps with it, the entry's version read from the report's Reading among them, and runs no test \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** autopilot-entries-where-the-log-allows \
    **Tests:** each autopilot entry is appended with its fields only where the log allows it, as [`§ Design Log Entry`](#design-log-entry)'s kinds table has it appended. The autopilot is enabled from an `autopilot-enabled` entry until the next `autopilot-disabled` or `design-reassessment` entry. `--log-entry` refuses an `autopilot-enabled` entry standing without agreement to the current frame or while the autopilot is enabled. It refuses an `autopilot-disabled` or `autopilot-user-answer` entry while the autopilot is not enabled \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** activity-evidence-complete \
    **Tests:** each activity follows the prerequisites for the work and decision it names, on recording, resumption, validation and archival. Each entry's Activity takes the subject and value [`§ Design Log Entry § What an Activity Records`](#what-an-activity-records) gives its kind. Each agreement and approval follows the readings [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it wait on. A design reassessment chosen at the step back has its `design-reassessment` entry before the rebuild's goals are agreed. Each revision and launch is one [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) allows. A returned review is reconciled at its original start even after an edit or a send-back. A conversion preserves the milestones it evidenced, each witnessed occurrence has its entry, and recovery records a saved validation outcome once, as [`§ Design Log Entry`](#design-log-entry) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-activities`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-activities`, `--check-design`, `--stamp-validation`

  - **Name:** audit-events-identify-one-run \
    **Tests:** `--log-entry` admits a request only as [`§ Design Log Entry § Admission of an Audit Request`](#admission-of-an-audit-request) has it, and accepts the events of each request only in the order [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives. A response naming another audit or another report than its request names is refused. A response recording a completed hand-back names a report that exists, and triage reads that exact report. While a request has no response, its audit is not bypassed and its apply does not end, except by freeing the design. A bypass needs no request. The script reads the log for its order and its identities alone, so no file an earlier run wrote need remain. A triage entry of an older kind is read and refused as a new entry, as [`§ Design Log Entry`](#design-log-entry) has it \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** unfinished-audit-has-the-users-choice \
    **Tests:** each `audit-completed` entry of an audit of the specs holds as its Unanswered the count its report names. Where that count is above zero, no `audit-triaged` entry names that `audit-completed` entry's Request and the run earns no credit, until an `audit-unfinished-call` entry naming that Request holds the Audit Choice `accept`. The choice is the user's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`
