## Design Log Entry

A design's log records what happened in the design's work, an entry for each check of its work and each event of its workflow, so it shows the journey. The process drives the log's entries, and the log never drives the process. Each entry is appended as its event happens, and no rule places an entry before or after another so that a check can find it. The process reads earlier entries to decide which options are valid from where the work stands, as the design script's refusals, the version worked out from the log and the routing of the work read them. Entries are only appended: no entry's record of its event is edited, moved or inserted after it, and a change to the log's form reaches the log as it reaches every working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). Since each entry stands where its event happened, the log's order is what happened, and a rule reads it as it reads any record.

This section declares the log's form alone: what an entry means to a check or a state is stated where that check or state is. An entry holds values alone. Each entry is appended through the design script of the skill writing the design, by its `--log-entry`. The script counts the entry among its kind and stamps it with the UTC time of appending, so the timestamps stand in the order the entries were appended, and a check holds the entries' order to them. It stamps each entry with the version of the design its work read ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). A check's entry takes the version its report's Reading records, and the script refuses a version the log never held. An entry with no report takes the version as it is appended. So research handed off before a set of steers and handed back after it stands after the set's entry, at the version before the set. A round settled after a set stands at the version its reviewers read. A report whose Reading records no version, written before the Reading held one, is read at the version of the entry naming it.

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
| Effort | false | where its kind gives it | | "light", "medium", "high", "as the agent allows" | the reasoning effort supplied at launch, one of the levels [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) names, or `as the agent allows` where the agent manages effort internally, or where, for a builder's own check, no level it ran at is named |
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
| Diagnosis | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | the diagnosis the design reassessment recorded, the path of its file in the design's folder, sitting as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has a diagnosis sit |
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
| Call | false | where its kind gives it | | text | the call the user answered while the autopilot was enabled, at a stop or on the user's own word, named as exactly as the call itself: its kind, a value of The call in the table of [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls), a colon, and what it was made of, the key of each Finding it settles with the report holding it where the call is a finding's, or the part of the design or the state it was answered at otherwise |
| Activity | false | where its kind gives it | | text | one JavaScript Object Notation (JSON) object on one line. The object uses the keys defined in this section. Each reference identifies one occurrence. |
| Review Basis | false | false | none | text | the decision and fingerprint recorded by the script for a pre-apply reading, its validation, launch or joint agreement. Earlier entries keep their recorded form |

An audit run's report belongs to the audit's skill, and Audit Report names it even before the file exists. The design script takes Audit and Audit Report for each later event of a run from the request the event names. The one check report a run has is the triage the builder writes, which `audit-triaged` names. In earlier logs `audit-specs` and `verify-spec-implementation` remain triages with their original fields, numbering, report directories and Reads, and neither kind can be appended.

The kinds of entry, each with the fields it gives beside Entry, Timestamp and Design Version, the report it names, and when it is appended:

**Reference Key:** Kind \
**Required:** Fields, Report, Appended

| Kind | Fields | Report | Appended |
|---|---|---|---|
| `design-refactor-refine` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity | the builder's own report | as the pass ends. The script names its report and records the plan digest for the self-review that follows. Earlier entries without Activity remain readable |
| `self-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity, Review Basis | the builder's own report | as the self-review ends. The script names the report as subject and records the reviewed proposal basis before agreement or the preceding pass’s verified plan digest for steps. Over applied work record the passing stamp or the verified failure receipt identifier prefixed by failed. A failure counts as a pass attempt but cannot qualify a launch. Earlier entries without Activity remain readable |
| `handed-off-judgment` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped | the builder's own report | as the settling of a judgment the builder handed off ends: for research, as the builder takes its Read Assessments in; for one settled with a round, as the round's settling ends ([`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)) |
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
| `step-back` | Running Work | none | as the step back is reached, the user's calls on the work then running made, whatever the user then decides there |
| `design-reassessment` | Cause, Decision, Diagnosis | none | as the design reassessment is made, so it starts the major version the design is then worked in. One chosen at the step back is appended as the diagnosis is recorded in diagnosing, before the rebuild's goals are agreed. One made for a changed foundation is appended by the design script's action freeing the design, as that action removes each name of a finished or gone design from its Depends On Designs |
| `reassessment` | Decision, Cuts Short, Running Work | none | none is appended: an old log's entry, read under the fields it was written with, starting a major version where its Decision is other than `go on`, as [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has it |
| `another-round` | none | none | as the user requests another adversarial round before approval |
| `passes-choice` | Choice | none | as the user chooses to keep revising, gives feedback at the choice, or chooses to accept the last pass's fixes as good enough |
| `apply` | none | none | as applying begins |
| `direct-edit` | Places, Activity | none | when the authorized edit is made, naming the authorization and the place or places actually edited |
| `audit-bypass` | Audit | none | as the user gives the word bypassing that audit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given, one entry for each audit bypassed |
| `autopilot-enabled` | Words | none | as the user enables the autopilot, once the goals and the frame of the design's current major version are agreed |
| `autopilot-disabled` | Words | none | as the user disables the autopilot. A design reassessment, which disables it as [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling) has it, takes none, its `design-reassessment` entry standing for it |
| `autopilot-user-answer` | Call | none | as the autopilot stops the work for the user at a call, whether the call has no action in the autopilot's table or its action cannot be taken within the goals and the frame, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call stop the work, or as the user answers on the user's own word, while the autopilot is enabled, a call its table answers |
| `history-started` | Activity | none | at the first use of this form, identifying the last earlier entry or none and the established progress at that boundary |
| `frame-agreed` | Review Basis | none | as the user agrees to the current goals and frame together, including renewed agreement |
| `drafting-finished` | none | none | at the end of drafting, after the builder's checks and any choice of review settings |
| `frame-invalidated` | Activity | none | as a send-back requires changed goals or framing, naming the cause before the return to in-progress |
| `dependencies-cleared` | Activity | none | as freeing removes dependencies before agreement on goals, naming each removed dependency |
| `review-settings` | Activity | none | as review settings are chosen, naming the requested model and effort for each phase |
| `review-started` | Activity, Model, Effort, Review Basis | none | before dispatch, naming the coming review entry as subject. The script supplies the qualifying self-review Entry and its checked revision as value, in that order, only after [`§ Design Log Entry § Script Checks [Name: activity-evidence-complete]`](#script-checks) succeeds |
| `review-stopped` | Activity | none | as a review ends without a report, identifying the launch |
| `validation-passed` | Activity, Review Basis | none | as a validation review succeeds, identifying the purpose and the attempt |
| `validation-failed` | Activity | none | as a validation review fails, identifying the purpose and the attempt |
| `validation-interrupted` | Activity | none | on recovery of an attempt that ended without a result, identifying its purpose and attempt |
| `plan-declined` | none | none | as the user declines the plan |
| `step-back-choice` | Activity | none | as the user answers the step back, naming its Entry and the choice `design reassessment`, `approved` or `steer` |
| `apply-authorized` | none | none | as the user authorizes applying an approved plan, including when the same answer approves the plan |
| `result-reviewed` | Activity | none | as the user answers a review of the applied result, naming the apply and the answer `approved`, `another round` or `feedback` |
| `feedback-received` | Activity | none | as each piece of feedback on the applied result arrives, holding the user's words even when its treatment waits |
| `feedback-resolved` | Activity | none | as a piece of feedback is taken up or released on return from the apply, naming its receipt and disposition |
| `commit-authorized` | Activity | none | as the user gives permission to commit, identifying the apply and the full Git tree ID offered |
| `commit-failed` | Activity | none | as an attempted commit fails, naming the authorization |
| `committed` | Activity | none | as the commit succeeds, naming the authorization and the full commit ID whose tree was authorized |
| `applied-without-commit` | Activity | none | as the user accepts the settled result in a project without version control, identifying the apply |
| `abandonment-chosen` | none | none | as the user abandons the design |
| `abandoned` | none | none | as the design becomes abandoned |
| `handoff-chosen` | Activity | none | before the write, naming the work as subject and the chosen destination as value. A follow-up choice binds that decision to the prior and approved revisions without retaining the item. A completed write must match the approved entry, its work and its source. A child design update must add the identifying text of the work. |
| `design-spawned` | Activity | none | as the builder records a new linked design, identifying its name and the decision |
| `follow-up-logged` | Activity | none | as the builder logs a follow-up, identifying the follow-up and the decision |
| `handoff-updated` | Activity | none | as the builder places the work in an existing design or follow-up, identifying its destination and the decision |
| `summary-returned` | Activity | none | as a summary for an index returns, identifying the subject |
| `observation-triaged` | Activity | none | as the user triages or changes the triage of an observation, identifying it and the choice |
| `edit-reverted` | Activity | none | as an accidental user edit is undone, identifying the affected places |
| `review-requested` | Activity | none | as a further post-apply review is requested, identifying the apply |
| `audit-repeated` | Activity | none | as a further audit is chosen, identifying the previous attempt |
| `finding-decided` | Activity | none | as a finding is decided, identifying the report, finding and answer |
| `change-authorized` | Activity | none | for each independently authorized edit, naming its apply and places, even when one answer grants several permissions |
| `branch-authorized` | Activity | none | as the user authorizes a new branch, giving its name as subject and the full base commit ID as value |
| `branch-created` | Activity | none | as the branch is created, naming the authorization and giving the new branch name and its starting commit ID in that order |
| `work-discarded` | Activity | none | as work is discarded on send-back or abandonment, identifying the decision and the affected edits |
| `work-retained` | Activity | none | as work is retained on send-back or abandonment, identifying the decision and the affected edits |
| `review-lapse-decided` | Activity | none | when the user personally chooses how to proceed after acknowledgement. Name that acknowledgement as subject and record the user's words and choice of repeat or continue in that order. Record any separate approval or request by its own kind |
| `review-lapse-acknowledged` | Activity | none | when the user acknowledges a review that ran without a proven start. Name the review Entry as subject and quote the acknowledgement as value. This acknowledgement alone leaves the decision pending |

So the log alone tells which calls the autopilot settled: each call settled after an `autopilot-enabled` entry and before the next `autopilot-disabled` or `design-reassessment` entry is the autopilot's, but for each call an `autopilot-user-answer` entry names, which the user answered.

Every Activity identifies its subject by `subject`, a nonempty string. For a reference to a log entry, use its full Entry. For a reference outside the log, use the recorded key of the subject, qualified by its report or design where needed. For an activity with no separate record, use the work it concerns. An answer, outcome, disposition, choice, revision, list of places or other detail required beside the subject in Appended is held in `value`. A single detail is a string, several are a list of strings in the order given. Encode line breaks inside strings. Feedback uses the current apply as its subject and the original words as its value. A resolution names the receipt as its subject. For an action tied to a decision, use the authorizing Entry as subject and its result as value. For a decision applying to one attempt or apply, use that attempt or apply as subject and the answer as value. A decision and its execution have separate identities even where one answer authorizes several actions. A reference to a decision or request must resolve to the corresponding earlier occurrence for the same work. The script supplies the evidence for each self-review and launch from the work it checks. An acknowledgement belongs to one returned review and cannot stand in for its launch or its outcome.

The subject of `history-started` is the last earlier Entry or `none`. Its value gives agreement and drafting in that order, each `yes`, `no` or `unknown`, followed by the evidence for the two readings. At creation both answers are `no`. At conversion read only what the earlier form establishes. Read old evidence in order. An approval establishes both at approval. A reset withdraws them, and a send-back whose reach cannot be established leaves them uncertain. A settled check stamped against a complete draft proves only what was required before that check began. A current agreement or approval cannot be inferred from the presence of written text. A revision alone establishes neither completion nor continuing agreement. Report any uncertainty to the builder before relying on the fact. Renew agreement or finish drafting where the work needs a fact that cannot be recovered. Preserve the boundary on every later reading ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)).

A direct edit takes one unused authorization for the same apply and the same places. Its Activity names the authorizing Entry as subject. Places holds the result. Two permissions for the same place remain distinguishable by Entry. A repeated action takes its own permission. A permission alone requires no execution. Direct edits before conversion keep their original fields.

An actual validation reserves an attempt identifier and purpose before it starts. The validator establishes its result by durably recording the identifier, purpose and outcome before returning, displaying a result or making a successful stamp visible. The log takes the purpose as subject and the identifier as value. Recovery records a saved outcome once, even when the entry was written before the interruption. Only a reservation without a result and without a live writer establishes an interruption. A retry takes a fresh identifier. When recording fails the builder receives the failure and resumes the pending work before another action. Diagnostic readings outside validation do not count.

An entry falls due when the work establishing its occurrence completes. The writer checks the resulting state before releasing it. At resumption, validation and archival, reconcile that state with surviving evidence. Compare only evidence belonging to the design and later than conversion. At conversion keep the identities already present for linked designs, follow-ups, outstanding reports and the current revision. A child naming its parent establishes the corresponding handoff. Verify the work and source in the live follow-up’s [`specs/methodology/working-files/follow-up.md § A Follow-up [Part: Body]`](/specs/methodology/working-files/follow-up.md#a-follow-up). A placement at a new or existing destination needs its own decision and verified write. A choice alone proves no write. For a follow-up, compare the written entry with the authorized result for that decision before recording the placement. Retain only evidence identifying the decision and destination, never a copy of the entry. Later removal leaves the witnessed placement valid. A returned report establishes that a review ran. It cannot prove when it started or whether the prerequisites held. Reconcile its assignment under [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before treating the absence of a start as an unresolved lapse. A saved validation result proves the outcome for its attempt. A terminal status proves the corresponding finish, with a commit required only for work under version control. A commit for this work identifies the accepted revision and must match its authorization. A recorded execution requires its own authorization wherever the action requires one.

Use the identity of the source occurrence across witnesses. Count it once even when both a report and a later action establish it. Compare each witnessed occurrence with its own entry before evidence is removed or overwritten. If either identity or timing cannot be established, report uncertainty separately from omissions. A pending action or a historical record alone cannot establish a new omission.

### Readiness for Review

The builder runs `--check-activities` before changing work. The script checks a launch through `--log-entry` before dispatch. It refuses an attempted revision entry or launch during a required stop without writing anything. Read the history up to that action. Use the two consecutive counts and limits in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts). Apply [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](/specs/methodology/design-workflow/design-refactor-refine.md#a-run-at-its-length) to the round that completed a run. Use the approval that ended that round, never an approval of an earlier round. A stop stays due through interruption, a send-back or a new request. A step back resets only the runs that brought it about. It leaves the answer due until the user chooses a route, including abandonment. Only the user's choice at that stop permits the corresponding route. Recording reports, the choice and the work of diagnosis stays possible.

For a proposal, use its Review Basis and require successful validation of the same complete reading before launch. Retained steps are outside that reading. For a plan, take the latest settled self-review of the steps in this phase. The script captures the plan at the end of the Design, Refactor, Refine pass, before the self-review begins. The builder reads that revision. Its digest covers the design's header, goals, frame, steps and other design text as read, excluding the Status, Version and Validated header fields and the entire Design Log Entries section. Use [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp) for that digest. Compare the live plan with that pass at self-review stamping, append and launch. A missing baseline, intervening revision or new phase sends the work back through the pass and self-review. Even an edit before stamping requires another reading. For applied work, use [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks), including any later passes it accepts. Record an unsuccessful pass against its verified receipt and count it once under the existing pass limit. An older success cannot cover it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stop due or unanswered?, Launch?, Current self-review?

| Stop due or unanswered? | Launch? | Current self-review? | Action |
|---|---|---|---|
| true | - | - | stop for the user's decision |
| false | false | - | allow revision |
| false | true | false | refuse dispatch and return to the missing reading |
| false | true | true | record the start before dispatch |

A retry needs its own start. The script refuses a launch for an assignment whose report already exists. A stopped attempt proves nothing about a retry. A later edit cannot invalidate an earlier start. A review already run keeps its report and actual outcome. Where its start is missing or unearned, bring the lapse to the user before further review, approval or completion, even if no further round follows. Wait for both the acknowledgement and the user's subsequent choice, even across interruption or under autopilot. A repeat requires a new eligible launch in its phase. A pending post-apply repeat waits through a send-back and is due again when the next apply begins. Continuing retains the result. Neither choice supplies a missing reading, grants approval or clears a stop. No automatic approval may answer either call. Treat unknown earlier evidence as unknown. Do not invent starts or rewrite earlier logs.

### Admission of an Audit Request

For a well-formed request of a named audit type, `--log-entry` checks whether the request can start a new attempt.
- **Applying?** Is the design in an apply?
- **Pending?** Does this type already have an unanswered request, a completion awaiting the user's choice on its unanswered judgments, or a completion awaiting triage in this apply?
- **Open?** Has the apply remained open to new runs without a set of steers closing?
- **Valid path?** Does Audit Report name a file under the designated audit directory without a path alias?
- **Available?** Are the report and its assignment unused across requests and absent on disk, with no file in the way?
- **Scope covered?** Does the request include every required sub-scope? Code alone has no sub-scope choice and meets this condition.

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

The fact judgments unanswered? holds when the `audit-completed` entry gives an Unanswered above zero. A code audit's entry gives no Unanswered, and the fact is false for it. The fact audit choice is the Audit Choice the `audit-unfinished-call` entry gives.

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

### Audit Credit

`--check-audits` decides, for each type of audit the design owes, whether the type has its credit for the commit. It reads the type's records in the log since the last apply entry: an explicit bypass, a historical triage and the attempts, targeted and full. A historical triage provides its own scope and report.
- **Decision.** What governs this type? The latest of the type's records governs. It is "missing" where the log holds none. It is "bypass" for an explicit bypass. It is "settled" for a historical triage. For an attempt, targeted or full, it is the attempt's state, as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives an attempt its state. An attempt that freeing the design ended belongs to a former apply, so its two states at exit are no Decision.
- **Scope covered?** Does the settled scope cover the scope required today?
- **Current evidence?** Does the type's evidence stand for the current revision? For the code audit, it stands where the type's targeted runs join from where the design's change starts to the current revision and the last run's saved report meets [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) for the current revision and its assigned scope. Each of those runs holds complete evidence for the revision it read. That section gives what a targeted code run is assigned where a full code audit of the same apply stands, and that audit stands settled with its own evidence complete. For the audit of the specs, it stands where each judgment is accounted for that a targeted audit lists for the design's whole change, up to the current revision, over the required sub-scopes. Where a design's change starts is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) gives a first run its base. `--check-audits` makes that list itself, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a targeted audit's judgments listed, and reads no run's own list. A judgment is accounted for where that section has it owed no answer. It is also accounted for where it stands with its text unchanged among the unanswered judgments of a report the user accepted.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Decision, Scope covered?, Current evidence? \
**Input Values:**
  - Decision: "missing", "bypass", "requested", "returned unfinished", "set aside", "returned", "failed", "interrupted", "settled"

**Why:** An answer is good for the text it was given on, whichever audit asked for it, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer good. So a full audit's answers count toward the commit as a targeted audit's do, and no judgment is read twice for the sake of the audit's kind. A settled attempt keeps its place in the log when the audited files change, and only the judgments the change touched or newly raises are owed. Every targeted run of the specs and `--check-audits` list the same change, the design's whole change from where it starts. So an answer any run was given is good for the commit's list while its text stands, and no run's list has to be joined to another's. A code audit keeps no answer to a single judgment, and a full code audit reads no change against what it replaced. So the commit rests on a targeted code run, whatever full code audit stands. `--check-audits` builds the list of the specs' judgments once for a revision. Building the list makes every search that pairs a unit with another place. Those searches take minutes over a large project, and `--check-audits` runs many times in an apply. While the list stands, `--check-audits` still adds the further reading a reader names, and still reads each listed judgment's answer against the files. One case goes unchecked. A change to how units are paired can add a judgment to a list while that revision stands, and `--check-audits` does not see it.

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

The script identifies the review from the work at launch. Initial agreement on goals allows research. Until joint agreement the proposal comprises the problem, goals, frame with its supporting assessments and the decisions defining its reach. A plan reading includes the agreed proposal and the steps. The script records the Review Basis it computes for the decision in hand. It uses that same basis through self-review, successful validation and independent review. It checks the launch when a report returns, so a later change cannot give an earlier reading credit for work it never judged.

A new joint agreement or an offer of approval requires a completed independent reading of the current work. A stopped reading, an interrupted settlement or a change to the reviewed work leaves the decision open. An approval initiated by the user follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval). Earlier entries establish the milestones they recorded. They supply no review of a new revision.

Each entry is appended when [`§ Design Log Entry`](#design-log-entry)'s kinds table has it appended, at the skill's step where its event ends, never in a sweep of the log after the work. A check's entry is appended by the step running the check, as its settling ends with its report in hand. A report a cold agent wrote is taken up and settled as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it, and the design script checks each report with `--stamp-settled-report` before its entry is appended ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)). The builder takes each refusal of an entry in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The design script's `--log-entry` refuses a check's entry whose report does not stand where [`§ Design Log Entry § The Report an Entry Names`](#the-report-an-entry-names) has it. A check needs a current stamp except for a completed unsuccessful pass proving fixes. That pass requires a counted finding and a failure receipt matching the original report and inputs. Logging it grants no approval.

**What the appending reads.** Appending an entry reads the design's header, log and steering decisions. It reads the counts and the version in the Reading. It verifies the failure receipt for a completed unsuccessful pass proving fixes. For other checks it verifies the stamp. For a review round it also selects the eligible judgments under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round). It reads the candidate reports to identify the judgments and research. It uses the same selected contents to verify the stamp and records the corresponding keys, or `none` for an empty selection. For each other file the stamp covers, the appending reads its contents to verify the hash. The other refusals kept with the appending read only what bears on that entry, so a design whose other parts do not parse still takes one. Appending runs no test.

No check's entry is appended before the `goals-agreed` entry of its major version, since no check's report stands before the agreement of the goals it is judged against ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). Whatever moves the work on while a check runs or is settled, the user's approval, a set of steers, a send-back, the step back or a design reassessment among them, the builder settles each of the check's findings in its report before the check's entry is appended. Each Settlement says what became of its findings ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). Where the report owes the statement, its Settlement states how the check ended ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). The entry's Led To is the state the work went into. So every check that handed back a report has its entry, and no entry is appended while its report holds a finding it does not settle. No stop by itself yields a check report or a check entry. For work stopped by a set or at the step back, the Running Work of the set's `steer` entry or of the `step-back` entry records the call, or the cut a run's length made, so the log shows the work ran and was stopped. The `step-back` entry is appended as the step back is reached, whatever the user then decides there, so an approval given at the step back is a `plan-approval` entry after it.

### The Report an Entry Names

A check's entry names its report, in the design's folder as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has it. The report takes the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives it.

### What a Check Counts

Each count of a check's entry is taken from its report, never given by the builder. Each finding the report holds is counted once, by the verdict of the Settlement settling it ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)), in the count [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) gives that verdict, a reviewer's own drop the builder upholds counted in Dropped. The builder marks what its own Design, Refactor, Refine pass, self-review and handed-off judgment found as a review's findings are marked, and appends each entry with its Model and Effort as defined in [`§ Design Log Entry`](#design-log-entry).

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
    **Tests:** before the builder brings the user the commit, or, where the project has no version control, before the design becomes applied, each audit the design owes since the last apply has its credit or an explicit `audit-bypass` entry naming it. The design owes the specs audit where it changed a file lying in a sub-scope for which [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) gives a run of that audit. The design owes the code audit as that section gives a design changing code its code audit. The design's changes are read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. An owed audit has its credit as [`§ Design Log Entry § Audit Credit`](#audit-credit) has it. The code audit's targeted runs' changes join: the first run's Base Revision is what [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) gives a first run, each later run's Base Revision is the Revision the run before it read, and the last run's Revision is the revision committed. `--check-audits` refuses a design holding neither for an owed audit, naming each judgment still owed an answer, or the audit where none has run. After commit only the record of completion is checked against the authorization and resulting revision \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-audits`

  - **Name:** post-apply-review-started-after-the-self-review \
    **Tests:** before the builder starts a post-apply review's cold agent, the design's log, after its last `apply` entry, holds a `self-review` entry whose reading still stands: either no unit of the work has changed since that self-review read it, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has its stamped report keep what it read, or a `passes-choice` entry after it accepts its fixes as good enough and its stamp still holds the work. `--check-self-review` reports a design whose log holds no such entry, or whose work holds a unit changed since it was read, the builder's fix or the user's edit, as a problem, naming the rule and each such unit, and writes nothing; no other action reads the order, and the check judges only a review about to start, never one a log already records, and rewrites no log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** commit-offered-after-the-last-reading \
    **Tests:** before the builder, at awaiting the commit, shows the user the work for the commit, and again as it acts on the user's approval of the commit, a `self-review` entry after the design's last `apply` entry still stands, as [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks) has a reading stand, so no edit of the user's, said or unsaid, nor any other change, reaches the commit unread: `--check-self-review` reports a design whose work holds such a unit as a problem, naming the rule and each such unit, and writes nothing; it judges only a commit about to be offered or made, never one a log already records, and rewrites no log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** status-a-state-of-a-design \
    **Tests:** a design's own Status is a state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lists: the first check run on a design, before any other act on it, reports a Status that is missing or is no state, naming it and the states, beside each name it reports, and writes nothing; and while the Status stands so, every action writing the design document refuses it, naming the Status, and writes nothing, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) has such a design's Status brought to the user; and the workstack lists each design whose Status stands so apart, naming its Status, and never among the designs ready to work \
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
    **Tests:** a completed unsuccessful pass proving fixes may be logged once with a verified failure record and a counted finding. This grants no approval. Every other check entry requires its current report stamp, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report stamped, and the appending makes no other check of the report than the refusals the canon keeps with it, the entry's version read from the report's Reading among them, and runs no test \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** autopilot-entries-where-the-log-allows \
    **Tests:** each autopilot entry is appended with its fields only where the log allows it, the autopilot enabled from an `autopilot-enabled` entry until the next `autopilot-disabled` or `design-reassessment` entry, as [`§ Design Log Entry`](#design-log-entry)'s kinds table has them appended: `--log-entry` refuses an `autopilot-enabled` entry standing without agreement to the current frame or while the autopilot is enabled, and an `autopilot-disabled` or `autopilot-user-answer` entry while it is not \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** activity-evidence-complete \
    **Tests:** on recording, resumption, validation and archival, each activity follows the prerequisites for the work and decision it names. Initial agreement on goals precedes research and requires no review. Joint agreement on the goals and frame follows a complete self-review and independent round on the current proposal. Every builder offer of plan approval follows both readings of its steps. A prior stage, superseded reading or unfinished round supplies neither. Conversion preserves the milestones evidenced at conversion under [`§ Design Log Entry`](#design-log-entry). Enforce [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before revision and dispatch. Reconcile a returned review at its original start even after an edit or a send-back \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-activities`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-activities`

  - **Name:** audit-events-identify-one-run \
    **Tests:** at dispatch `--log-entry` checks [`§ Design Log Entry § Admission of an Audit Request`](#admission-of-an-audit-request). The script checks the order of events for each request under [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt). A response naming another audit or another report than its request names is refused. A response recording a completed hand-back names a report that exists, and triage reads that exact report. While a request has no response, its audit is not bypassed and its apply does not end, except by freeing the design. Freeing the design, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has a design freed, ends each of the apply's attempts as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) has an attempt ended. No attempt of that apply earns credit in the next one. A bypass needs no request, and it changes nothing the log holds of earlier runs. The script reads the log for its order and its identities alone, so no file an earlier run wrote need remain. A triage entry of an older kind is read and never written. \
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
