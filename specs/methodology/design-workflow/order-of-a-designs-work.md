## The Order of a Design's Work

State Machines set the order a design's work takes, and what moves it back. The design's Status runs them ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through)). [`§ The Order of a Design's Work § The Work of a Design`](#the-work-of-a-design) governs the in-progress state. [`§ The Order of a Design's Work § The Apply`](#the-apply) governs the applying state. Each state's work is done as the section it cites has it, so the machines hold the order alone. The principles stay in [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine). A design changing code takes the same order ([`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code`](/specs/methodology/working-files/design-document/design-changing-code.md#a-design-changing-code)).

**When a fact is set.** A state's work says when it sets a fact. The fact's record in [`§ The Order of a Design's Work § Facts`](#facts) says what the fact is. The record says what sets the fact only where no state's work does, as where the user's word or the design's freeing sets it.

**The checks a state runs.** A state names each check or action it runs as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check named where it runs.

On an instruction to apply, follow [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) before checking names or freeing dependencies. In ordinary work, the builder runs the design script's `--check-design-names`. The action checks the names in the design's own Depends On Designs. It checks the design's own Status by [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks). It comes before each of the acts:
- taking up a design not yet started;
- moving the Status of an approved or applying design;
- any work on a design in progress.

The builder takes in what the check reports as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The check reads each name of the design's Depends On Designs as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a name read. Where one names a finished or gone design, the builder frees the design, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has a design freed.

On taking up the work, the builder runs the design script's `--check-activities`, and takes in what it reports as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. From it the builder takes the milestones framing agreed? and steps drafted? ([`§ The Order of a Design's Work § Facts`](#facts)). The script works each out from the design's log. It reports as unknown a milestone the log cannot establish, and the builder settles that one as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has a fact that cannot be recovered settled. The script also reports, as a gap, a recorded action whose prerequisite the log lacks. The builder never infers an earlier event from such an action. Consult the research changes it reports. The builder judges what those changes mean for the design under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research).

**A decision reopened.** Replay the decision from its original evidence before asking for renewed agreement. Where the evidence cannot establish what stands, report the uncertainty and recover only the decision still needed. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) determines which changes reopen a decision. Mark the change in the Assessed Areas. Suspend dependent work while the decision is pending. Record the user's decision under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts).

When a decision changes the goals or frame, the builder records the steps present at the decision before editing, under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records`](/specs/methodology/working-files/design-log-entry.md#what-an-activity-records). An empty inventory lets framing continue. Reassess every captured step against the changed premise, whether drafted or unfinished. Later edits and removals leave that inventory intact. The builder checks the recorded steps when the set of steers closes or a direct send-back withdraws agreement. Do not record two changes for a send-back already effected by the same steer.

When new evidence affects the grounds for a promise, make the changed premise explicit in the approach or outcomes. Seek renewed agreement before relying on it. A new test or source that only corroborates those grounds changes what must be read without changing what the user agreed to.

### The Work of a Design

A design enters its work by the reason its Status entered in-progress. A plan stands where framing agreed? and steps drafted? both hold ([`§ The Order of a Design's Work § Facts`](#facts)). The review judges the proposal or the steps, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) has it judge. The same validation, review and settlement serve both decisions. In each state of the States table where a script reports or refuses, a check's report is taken up or the user speaks of the work, the builder takes what reaches it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The following states govern ordinary work. An explicit direction under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) ends this machine immediately wherever a plan stands. The enclosing design then follows its direction under [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through). Otherwise, approval alone sets plan approved? and ends review of that revision. With no current approval validation, proceed to validating after accounting for the end of the review. An approval cannot waive a defect or stand for a different plan.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| entered | the design has entered in-progress, by its Status's move | true | false |
| framing | Before offering goals the builder establishes the Purpose and tests the proposed commitments. It agrees on the goals with the user. It records `goals-agreed`. It sets goals agreed?. It completes the research and frames the change under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame). It makes and records its self-review of the proposal under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review). The builder then offers the user the review's model and reasoning effort when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has them chosen | false | false |
| awaiting agreement | The builder first reads repeat requested?. Where it does not hold, the builder explains how the reviewed proposal fulfills the Purpose and what the viable alternatives change for the user, and sets proposal explained? as that attempt ends. Where the builder could explain it, it asks for agreement under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame). It sets framing agreed? as the user agrees | false | false |
| drafting | The builder takes the design's steps through [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Design`](/specs/methodology/design-workflow/design-refactor-refine.md#design), then [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Refactor`](/specs/methodology/design-workflow/design-refactor-refine.md#refactor), then [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#refine). It records each steer as it is given, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has it. It then makes its self-review, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) has it. The builder validates the report of its self-review, and of any Design, Refactor, Refine pass before it, by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated. It appends each entry through `--log-entry`. It sets steps drafted? as the state's work ends | false | false |
| reviewing | Before dispatch the builder records the launch under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review). A refusal returns the work to the missing decision or reading. On success a cold agent runs the independent review, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) has it. While waiting the builder stays here, taking any lapse to the user. It reads review progress again on each answer, recovery or return | false | false |
| settling | The builder first takes the review's report up by the design script's `--take-up-report`, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has a report taken up. It settles the round as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round) has it, and the settling ends as that section has it end. It confirms each finding marked a design flaw, and waits on the research it hands off, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) has it. The user then triages the confirmed design flaws and answers the round's other calls. The builder settles the rest. It takes in each set of steers that closes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has it. The plan's approval may have ended the round, and so may a set of steers changing the goals or the frame. The builder settles a round so ended as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) has it. It validates the settled report by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated. The builder then appends the round's entry through `--log-entry` | false | false |
| stepping back | The builder brings the user the step back that a run of flaws or the user's word brings the design to, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back`](/specs/methodology/design-workflow/design-refactor-refine.md#where-a-design-steps-back) has it. That section also has each check then running stopped, cut short or continued. The builder offers the choices [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back`](/specs/methodology/design-workflow/design-refactor-refine.md#the-decision-at-the-step-back) gives. The user may choose Apply with a standing plan, or approve the plan there as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) lets the user approve one. The builder appends the `step-back` entry through `--log-entry` when [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it appended. The state's work ends on the user's act | false | false |
| stepping back from the send-backs | The builder brings the user the step back reached from the design's applies, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back`](/specs/methodology/design-workflow/design-refactor-refine.md#where-a-design-steps-back) has it. A run of send-backs brings the design to it, or the user's word given while the design is approved or applying. The choices and their conditions are those of stepping back. The builder appends the `step-back` entry through `--log-entry` when [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it appended | false | false |
| diagnosing | The builder waits for the return and settlement of checks cut short by the reassessment. It diagnoses the failures under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs). It saves the diagnosis under [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis). It records the decision through `--log-entry` under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). The resulting agreement and drafting milestones determine where work resumes | false | false |
| changing | The builder checks [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) before any revision. Where no stop is outstanding, the builder follows the revision order [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) gives a change. Without agreement it revises and checks only the proposal. Retained steps await drafting after renewed agreement. With agreement it takes the affected steps through Design, Refactor, Refine and checks the revised plan. It proves the change as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](/specs/methodology/design-workflow/design-refactor-refine.md#change-and-prove) has it. The builder validates the report of its self-review, and of any Design, Refactor, Refine pass before it, by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated. It appends each entry through `--log-entry` | false | false |
| waiting | In ordinary work the design waits at its agreed goals and frame, and no work past them goes on. A design that comes to name an unfinished one arrives here as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Coming to Name an Unfinished Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#coming-to-name-an-unfinished-design) has it. It waits until it names no unfinished design and is freed of each finished or gone design it names, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design blocked | false | false |
| validating | The builder checks [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) before validation or any fix. It runs `--check-workstack` and puts right what that reports of the design. The validation review checks the design document's structure, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) has it. Where the review reports a problem whose fix is a tactical fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, the builder fixes it in place. The builder then runs the review again. Once the review passes, it stamps the design for the same revision whether approval arrived first or is still awaited, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it, and the state's work ends. The work also ends on a problem whose fix is a design fix or a step fix, which the builder leaves to the revision. No problem the review reports is a question for the user. As the work ends the builder sets fix changes the design plan?. It sets needs review? as [`§ The Order of a Design's Work § The Work of a Design § When a Review Is Due`](#when-a-review-is-due) decides it | false | false |
| awaiting approval | The builder first reads repeat requested?. Where it does not hold, the builder asks the user to approve the plan, showing it as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) has the user shown each approval | false | false |
| approved by the user | the user approved the plan | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| entered | framing | none | entry reason = "taken up" |
| entered | framing | none | entry reason = "sent back" and consecutive send-backs < send-back run length and not(framing agreed?) |
| entered | drafting | none | entry reason = "sent back" and consecutive send-backs < send-back run length and framing agreed? |
| entered | stepping back from the send-backs | none | entry reason = "sent back" and consecutive send-backs >= send-back run length |
| entered | stepping back from the send-backs | none | entry reason = "sent back to the step back" |
| entered | changing | none | entry reason = "reopened" |
| entered | waiting | none | entry reason = "a dependency named" |
| entered | waiting | none | entry reason = "sent back for a dependency" and framing agreed? |
| entered | framing | none | entry reason = "sent back for a dependency" and not(framing agreed?) |
| entered | framing | none | entry reason = "freed" |
| stepping back from the send-backs | diagnosing | the user chooses a design reassessment | none |
| diagnosing | framing | none | not(framing agreed?) |
| diagnosing | drafting | none | framing agreed? and not(steps drafted?) |
| diagnosing | changing | none | framing agreed? and steps drafted? |
| stepping back from the send-backs | validating | the user approves the plan | framing agreed? and steps drafted? |
| stepping back from the send-backs | framing | a set of steers closes | not(framing agreed?) |
| stepping back from the send-backs | drafting | a set of steers closes | framing agreed? and not(steps drafted?) |
| stepping back from the send-backs | changing | a set of steers closes | framing agreed? and steps drafted? |
| stepping back from the send-backs | waiting | when blocked? | framing agreed? |
| stepping back from the send-backs | framing | when blocked? | not(framing agreed?) |
| framing | validating | none | none |
| framing | framing | a set of steers closes | none |
| awaiting agreement | framing | a set of steers closes | none |
| awaiting agreement | framing | none | not(repeat requested?) and not(proposal explained?) |
| awaiting agreement | framing | the user asks for another round | none |
| awaiting agreement | framing | none | repeat requested? |
| awaiting agreement | stepping back | the user asks to step back | not(blocked?) |
| awaiting agreement | framing | the design is freed | goals agreed? |
| awaiting agreement | drafting | the user agrees on the goals and the frame | not(blocked?) |
| awaiting agreement | waiting | the user agrees on the goals and the frame | blocked? |
| drafting | framing | a set of steers closes | not(framing agreed?) |
| drafting | validating | none | none |
| drafting | waiting | when blocked? | none |
| reviewing | validating | the user approves the plan | framing agreed? and steps drafted? and not(blocked?) |
| reviewing | waiting | the user approves the plan | framing agreed? and steps drafted? and blocked? |
| reviewing | settling | none | review progress = "returned" |
| reviewing | changing | none | review progress = "reading due" |
| reviewing | stepping back | none | review progress = "step back due" |
| reviewing | changing | a set of steers closes | check stopped? and not(blocked?) and framing agreed? |
| reviewing | waiting | a set of steers closes | check stopped? and blocked? and framing agreed? |
| reviewing | framing | a set of steers closes | check stopped? and not(framing agreed?) |
| settling | stepping back | none | not(blocked?) and not(review ended by approval?) and (consecutive design flaw rounds >= design flaw run length or consecutive implementation flaw rounds >= implementation flaw run length) |
| settling | changing | none | not(blocked?) and (review ended by approval? or (consecutive design flaw rounds < design flaw run length and consecutive implementation flaw rounds < implementation flaw run length)) |
| settling | waiting | none | blocked? and framing agreed? |
| settling | changing | none | blocked? and not(framing agreed?) |
| framing | stepping back | the user asks to step back | not(blocked?) |
| drafting | stepping back | the user asks to step back | not(blocked?) |
| reviewing | stepping back | the user asks to step back | not(blocked?) |
| settling | stepping back | the user asks to step back | not(blocked?) |
| changing | stepping back | the user asks to step back | not(blocked?) |
| validating | stepping back | the user asks to step back | not(blocked?) |
| awaiting approval | stepping back | the user asks to step back | not(blocked?) |
| stepping back | diagnosing | the user chooses a design reassessment | none |
| stepping back | validating | the user approves the plan | framing agreed? and steps drafted? |
| stepping back | framing | a set of steers closes | not(framing agreed?) |
| stepping back | drafting | a set of steers closes | framing agreed? and not(steps drafted?) |
| stepping back | changing | a set of steers closes | framing agreed? and steps drafted? |
| stepping back | waiting | when blocked? | framing agreed? |
| stepping back | framing | when blocked? | not(framing agreed?) |
| changing | stepping back | none | review progress = "step back due" |
| changing | validating | none | not(review progress = "step back due") |
| changing | framing | a set of steers closes | not(framing agreed?) |
| changing | waiting | when blocked? | framing agreed? |
| waiting | waiting | a set of steers closes | framing agreed? |
| waiting | framing | a set of steers closes | not(framing agreed?) |
| validating | stepping back | none | review progress = "step back due" |
| validating | changing | none | not(review progress = "step back due") and fix changes the design plan? |
| validating | reviewing | none | not(review progress = "step back due") and not(fix changes the design plan?) and needs review? and (not(framing agreed?) or not(review ended by approval?)) |
| validating | awaiting agreement | none | not(review progress = "step back due") and not(fix changes the design plan?) and not(framing agreed?) and not(needs review?) |
| validating | awaiting approval | none | not(review progress = "step back due") and framing agreed? and not(fix changes the design plan?) and (not(needs review?) or review ended by approval?) and not(plan approved?) |
| validating | approved by the user | none | not(review progress = "step back due") and framing agreed? and not(fix changes the design plan?) and (not(needs review?) or review ended by approval?) and plan approved? |
| validating | waiting | when blocked? | framing agreed? |
| validating | changing | a set of steers closes | none |
| awaiting approval | approved by the user | the user approves the plan | none |
| awaiting approval | changing | the user does not approve the plan | none |
| awaiting approval | changing | a set of steers closes | none |
| awaiting approval | drafting | the user asks for another round | none |
| awaiting approval | drafting | none | repeat requested? |
| awaiting approval | waiting | when blocked? | none |
| framing | framing | the design is freed | goals agreed? |
| drafting | framing | the design is freed | goals agreed? |
| reviewing | framing | the design is freed | goals agreed? |
| settling | framing | the design is freed | goals agreed? |
| stepping back | framing | the design is freed | goals agreed? |
| stepping back from the send-backs | framing | the design is freed | goals agreed? |
| diagnosing | framing | the design is freed | goals agreed? |
| changing | framing | the design is freed | goals agreed? |
| waiting | framing | the design is freed | goals agreed? |
| validating | framing | the design is freed | goals agreed? |
| awaiting approval | framing | the design is freed | goals agreed? |

#### When a Review Is Due

The builder sets needs review? ([`§ The Order of a Design's Work § Facts`](#facts)) by its answers to the questions:
- **Qualifying round?** Whether an independent review round has read the decision in hand as it now stands, and did not stop early. A proposal round qualifies only for the goals, the frame and the grounds it examined. A step round qualifies only for the steps as they stand, under the agreement that stands. A revision to either decision invalidates its own reading and every reading depending on it. No round qualifies for the work a send-back reopens until a fresh one reads it.
- **Another round called for?** Whether the user asked for another round, repeat requested? holds, or [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § A Settled Round`](/specs/methodology/design-workflow/design-refactor-refine.md#a-settled-round) has another round follow.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Qualifying round?, Another round called for?

| Qualifying round? | Another round called for? | A Review Is Due |
|---|---|---|
| false | - | true |
| true | true | true |
| true | false | false |

### The Apply

A design's apply begins only as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets a design enter applying, and ordinary work ends applied or sent back. During directed application a new dependency suspends the work under [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through). On release resume from verified progress. For corrections follow [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval). The user can authorize a distinct change or abandon the work. No new decision retroactively validates the original. Run all applicable result checks again after a correction. This machine orders what a check after the writing runs through:
- its run to its end;
- its settling;
- the fixes it calls for, and the passes proving them;
- the routing of the work, on or back.

Every self-review of the applied work after the writing's is a pass made in proving the fixes, whatever moved the work on since the last reading. So each is settled, bounded and routed there. An ordinary design freed while it is applying leaves the apply from whatever state it stands in, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has its apply end. In each state of the States table where a script reports or refuses, a check's report is taken up or the user speaks of the work, the builder takes what reaches it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The order the apply takes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| writing | The builder records a single `apply` entry for the authorized application and resumes that occurrence after any suspension, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it. The builder opens each file and writes the text or code from the approved step's Objectives against the file's current contents. Whenever the user directed application, the builder checks each affected file against the open issues under [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement). If ordinary work requires a change to the plan, the builder sets design plan finding? to true and stops writing. Those files hold the changes a send-back kept, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has them kept. The builder keeps or removes each uncommitted change as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has it at the writing. It takes in each edit the user makes as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart) has it. It takes in the feedback the user gives on the applied result while it writes. It then settles the `index.md` rows as [`§ The Order of a Design's Work § The Apply § The Index Rows an Apply Settles`](#the-index-rows-an-apply-settles) has them settled. It then makes its self-review of what it wrote, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) has it. It runs the script tests when [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) has them run, and corrects any problem before trying again. It validates the self-review's report by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated, and appends the entry through `--log-entry` | true | false |
| post-apply reviewing | The builder first runs the design script's `--check-self-review`, as [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) has the order read, and sets reading current? by it. Where it reports the work moved on since the last reading, by a fix no pass read or the user's edit, the builder updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next). Once it reports no problem, the builder records a fresh launch under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) before every dispatch, including one for another round the user asks for. A skipped step back blocks dispatch until the user decides how to proceed. The builder then waits for the user's answer, and checks again before the dispatch. After a successful launch a cold agent runs the post-apply review, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) has it. The review runs on the model and reasoning effort the user chose, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) has them chosen. The builder reads review progress again on each answer, recovery or return | false | false |
| settling the post-apply round | The builder first takes the review's report up by the design script's `--take-up-report`, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has a report taken up. It settles the round as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round) has it, its report settling each finding. The user triages a finding lying in the design plan. The builder sets design plan finding? where the round found one, and updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next). It carries unresolved findings as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) carries a finding no pass resolved. It validates the settled report by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated, and appends the round's entry through `--log-entry` | false | false |
| proving the fixes | Before each pass and summary the builder establishes the outstanding issues under [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement). The builder makes the fixes the check's settling calls for. Each is a tactical fix, and the nits [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Nit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-nit) has fixed are among them. The builder also makes each fix the user's feedback asks for, the held feedback included. It empties held feedback as it takes that feedback in. It makes each fix in place, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has a tactical fix made. Once design plan finding? or set closed? sends the design back, the builder leaves to the rework each fix [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) leaves there. It places the feedback it takes in as a check's finding is placed. It tells a steer among the feedback apart as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart) tells one. It sets set closed? as it places feedback that needs a design fix or a step fix. It brings the user each finding of a pass whose fix [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives the user. A finding of a pass may take a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one. The builder settles each such finding as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles a self-review's finding. It sets design plan finding? for one lying in the design plan, and leaves that finding's fix to the send-back. The builder proves the fixes by passes of its self-review, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has a pass made. An incomplete report remains with the same attempt for correction. A pass runs its script tests when [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) has them run. A semantically clean pass establishes current coverage for the fixes, including outstanding cases. The builder validates each pass's report by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated, and appends the pass's entry through `--log-entry`. A test that fails becomes a finding of its pass. The builder then runs `--stamp-settled-report` again on the same attempt, for the pass's failure receipt. The design script preserves the report of an unsuccessful pass with its identity and digest in the design's folder. An unsuccessful pass is recorded, and counts, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review § What Qualifies a Launch`](/specs/methodology/working-files/design-log-entry.md#what-qualifies-a-launch) has it. Where the only flaw is one the user placed in the design plan, the report remains unsuccessful and grants no approval. After each pass the builder sets pass converged? and passes without converging. Where blocked? comes to hold, the passes end there. The pass in hand is not made, and no further fix is made. What is left unresolved is carried as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) carries a finding no pass resolved | false | false |
| choosing after the passes | The builder brings the user the passes that did not converge, each finding they left unresolved, and its recommendation with the reason for it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought. In ordinary work the user may step back. In either mode the user can keep revising or accept the last pass's fixes as good enough. A step back so chosen is one on the user's word, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back`](/specs/methodology/design-workflow/design-refactor-refine.md#where-a-design-steps-back) has it reached. Feedback the user gives there is taken in at proving the fixes, where the choice to keep revising leads too. The builder checks readiness again before review and commit. Acceptance covers changes only after a successful reading, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](/specs/methodology/working-files/design-log-entry.md#when-a-reading-of-the-applied-work-stands) has an accepted reading stand. The builder appends the `passes-choice` entry as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it appended for continued work, feedback or acceptance. A step back uses its own entry | false | false |
| routing | The builder routes the work after the passes, after auditing with no report to settle, or when blocked? prevents a fix or a pass | false | false |
| user reviewing | The builder reconciles returned reviews under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) before presenting the result. Where no repeat is outstanding, the builder shows the user the applied result with its summary, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) has the user shown each approval, and waits on the user. It updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next) as the user gives feedback. The user may instead bypass each audit the design must run, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a bypass given. The builder appends an `audit-bypass` entry for each, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it | false | false |
| auditing | The builder runs `--check-audits` on entry or resumption, after each hand-back and after each choice on an unfinished audit. It takes in script results, confirmations and user decisions under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). From the result across both audit types it sets audit triage pending? and unfinished audit awaiting the user?. It locates outstanding requests by path under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt [States.State: requested]`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt). It locates reports awaiting triage under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt [States.State: returned]`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt). It recovers the remaining selection under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request`](/specs/methodology/working-files/design-log-entry.md#admission-of-an-audit-request). The builder confirms a hand-back, failure or interruption before recording it. Silence authorizes no new dispatch. If the user stops an audit, the builder records the confirmed interruption and waits for any continuing audit. Before commissioning work it shows the outstanding obligations under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit). When a choice is due, it brings the user one call covering the audit options under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit). The call includes the readings and sub-scopes of any specifications audit under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-a-design-settles). The builder confirms those sub-scopes before dispatch with `--show-audit-choice` under [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks). A refusal reopens the choice. The builder requests each newly owed or reauthorized run under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request`](/specs/methodology/working-files/design-log-entry.md#admission-of-an-audit-request). It records the request before dispatch under [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks). It dispatches the run once with the inputs from [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given). It runs the specifications audit under [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run). It gives the code audit to the auditor under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles). The auditor checks the code report before handoff under [`specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](/specs/methodology/rule-checks/check-evidence.md#script-checks). The builder takes delivery of the specifications report under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report). The builder classifies each response by [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome). It records the outcome under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). Where the report of an audit of the specs names unanswered judgments, the builder brings the user the choice [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) gives. The builder records that choice as [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) has it checked. Where the user accepts the audit, its report goes to settling and no run is dispatched. Otherwise the builder dispatches the run the user chose. Whenever the builder brings an audit's options, the user may instead bypass that audit, whether or not it ran in this apply, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a bypass given. Its `audit-bypass` entry accounts for it, and the builder closes any stopped request before the bypass. Once a set of steers closes, the builder starts no new attempt. It waits for each continued run, settles any returned reports, and sends the design back even if every continued run failed. While no set of steers has closed, the builder records a failure or an interruption and finishes handling the other type. It asks about a retry only at the commit check. Auditing finishes only after each outstanding request has a confirmed outcome. If no report awaits triage, the builder updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next) | false | false |
| settling the audit | The builder reads and triages each completed run's findings as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has an audit read. It settles each finding in that run's triage as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it. It sets design plan finding? where a finding lies in the design plan, and updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next). It carries unresolved findings as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) carries a finding no pass resolved. It validates its triage by the design script's `--stamp-settled-report`, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report validated. It appends that run's `audit-triaged` entry with its Request through `--log-entry`. It then sets audit triage pending? again from `--check-audits` | false | false |
| awaiting the commit | The builder takes in each script result and user response under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). It runs `--check-self-review` under [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks). It sets reading current? from the result. If the work has changed since the last reading, it updates next state under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next). Once the reading is current, it runs `--check-audits` under [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks). It sets audits accounted? from whether the script credits every owed audit type. It sets fresh audit needed? from whether it calls for dispatch or a new choice of inputs, including a remaining run due under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request`](/specs/methodology/working-files/design-log-entry.md#admission-of-an-audit-request). It identifies every missing or stale audit and the reason. If only failures or interruptions block approval, it waits for the user's retry decision. On a separate bypass while waiting, it records that type's bypass and re-enters this state to check all owed audits again. When all are accounted for, it shows each selected audit's settlement or bypass with its summary under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown). It shows the proposed commit where the project uses version control. It offers another audit or the commit with a recommendation and its reason. It waits for the user's decision. On approval it repeats `--check-self-review` and sets reading current? again so a silent edit cannot be committed unread. It updates next state as the user gives feedback under [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next) | false | false |
| committing | the builder commits the design's changes on their own, one commit for the design ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) | false | false |
| applied | the text or code its steps call for is written, its post-apply review settled, the user's review given, each audit it must run settled or bypassed on the user's word, and its changes committed where the project has version control | false | true |
| sent back | The design goes back to in-progress. It carries what [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has a send-back carry. The changes [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) keeps at a send-back stay in place | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| writing | post-apply reviewing | none | not(design plan finding?) |
| writing | sent back | none | not(directed?) and (design plan finding?) |
| writing | sent back | the user classifies the undeliverable step as a flaw in the design plan | not(directed?) |
| writing | sent back | a set of steers closes | not(directed?) |
| writing | sent back | when blocked? | not(directed?) |
| post-apply reviewing | proving the fixes | none | review progress = "reading due" |
| post-apply reviewing | settling the post-apply round | none | review progress = "returned" |
| post-apply reviewing | sent back | a set of steers closes | not(directed?) and (check stopped?) |
| settling the post-apply round | proving the fixes | none | not(blocked?) |
| settling the post-apply round | routing | none | blocked? |
| auditing | settling the audit | none | audit triage pending? |
| auditing | routing | none | not(audit triage pending?) and not(unfinished audit awaiting the user?) |
| auditing | auditing | the user chooses what follows an unfinished audit | unfinished audit awaiting the user? |
| settling the audit | proving the fixes | none | not(blocked?) |
| settling the audit | routing | none | blocked? |
| proving the fixes | proving the fixes | none | not(pass converged?) and passes without converging < pass run length |
| proving the fixes | choosing after the passes | none | not(pass converged?) and passes without converging >= pass run length |
| proving the fixes | routing | none | pass converged? |
| proving the fixes | routing | when blocked? | none |
| choosing after the passes | proving the fixes | the user chooses to keep revising | none |
| choosing after the passes | proving the fixes | the user gives feedback on the applied result | none |
| choosing after the passes | proving the fixes | the user accepts the last pass's fixes as good enough | none |
| choosing after the passes | sent back | a set of steers closes | not(directed?) |
| choosing after the passes | sent back | when blocked? | not(directed?) |
| routing | proving the fixes | none | count(held feedback) > 0 and not(blocked?) |
| routing | sent back | none | not(directed?) and (blocked? or (count(held feedback) = 0 and (design plan finding? or set closed?))) |
| routing | post-apply reviewing | none | count(held feedback) = 0 and not(design plan finding?) and not(set closed?) and not(blocked?) and next state = "post-apply reviewing" |
| routing | user reviewing | none | count(held feedback) = 0 and not(design plan finding?) and not(set closed?) and not(blocked?) and next state = "user reviewing" |
| routing | awaiting the commit | none | count(held feedback) = 0 and not(design plan finding?) and not(set closed?) and not(blocked?) and next state = "awaiting the commit" |
| user reviewing | auditing | the user approves the applied result | not(audits accounted?) |
| user reviewing | awaiting the commit | the user approves the applied result | audits accounted? |
| user reviewing | post-apply reviewing | the user asks for another round | none |
| user reviewing | post-apply reviewing | none | repeat requested? |
| user reviewing | proving the fixes | the user gives feedback on the applied result | none |
| user reviewing | sent back | a set of steers closes | not(directed?) |
| user reviewing | sent back | when blocked? | not(directed?) |
| awaiting the commit | auditing | none | reading current? and fresh audit needed? |
| awaiting the commit | awaiting the commit | the user bypasses an audit | none |
| awaiting the commit | auditing | the user chooses another audit | none |
| awaiting the commit | committing | the user approves the settled audit, or the audits bypassed | audits accounted? and reading current? and version control? |
| awaiting the commit | applied | the user approves the settled audit, or the audits bypassed | audits accounted? and reading current? and not(version control?) |
| awaiting the commit | proving the fixes | the user approves the settled audit, or the audits bypassed | not(reading current?) |
| awaiting the commit | proving the fixes | the user gives feedback on the applied result | none |
| awaiting the commit | proving the fixes | none | not(reading current?) |
| awaiting the commit | sent back | a set of steers closes | not(directed?) |
| awaiting the commit | sent back | when blocked? | not(directed?) |
| committing | applied | none | none |

#### The Index Rows an Apply Settles

The builder settles the `index.md` row of each file and subdirectory the design added, removed or changed, wherever the row stands. Follow every affected path through its parents to the specs root, including both ends of a move. For a missing index in a surviving directory cover the whole directory. The design script's `--show-index-rows` lists the entries under each `index.md`. A cold agent summarizes each file or subdirectory added or changed, reading it as the apply left it. Use one independent agent per directory for its index and any architecture overview. Work from children to parents. Have the agent read current sources and return the affected descriptions, the relationships an overview must explain and the grounds for each revision. The builder takes the summary in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The builder verifies those grounds against the relevant passages. Recheck affected summaries after further changes. They are handed off as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-handed-off-judgment) has a summary handed off. What the builder does with the row is decided by its answers to the questions:
- **Removed by the design?** Whether the design removed the file or subdirectory.
- **A row stands?** Whether an `index.md` holds a row for it.
- **The summary differs from the row?** Whether the summary finds something the row does not say, or says otherwise.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Removed by the design?, A row stands?, The summary differs from the row?

| Removed by the design? | A row stands? | The summary differs from the row? | The Row |
|---|---|---|---|
| true | true | - | removed |
| true | false | - | none written |
| false | false | - | written from the summary |
| false | true | true | replaced from the summary |
| false | true | false | left as it stands |

Create or update an overview where [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) calls for one. Record necessary changes beyond the predicted places as `required-work` under [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing).

#### Where the Work Goes Next

Where routing sends nothing back, the work goes to the state next state names ([`§ The Order of a Design's Work § Facts`](#facts)). The value set is decided by the questions:
- **repeat requested?** The fact as [`§ The Order of a Design's Work § Facts`](#facts) declares it, read for the post-apply review. While it holds, it decides the value, through a resumption too.
- **Set By.** The state setting next state.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** repeat requested?, Set By \
**Input Values:**
  - Set By: "post-apply reviewing", "settling the post-apply round", "user reviewing", "auditing", "settling the audit", "awaiting the commit"

| repeat requested? | Set By | Goes To |
|---|---|---|
| true | - | post-apply reviewing |
| false | "post-apply reviewing" | post-apply reviewing |
| false | "settling the post-apply round", "user reviewing" | user reviewing |
| false | "auditing", "settling the audit", "awaiting the commit" | awaiting the commit |

### Facts

**Records:**
  - **Name:** entry reason \
    **Type:** string \
    **Values:** "taken up", "reopened", "a dependency named", "freed", "sent back", "sent back for a dependency", "sent back to the step back" \
    **Means:** why the design last entered in-progress, set by the move bringing it there. "taken up" is a design's first entry. "reopened" is the user's reopening of it. "a dependency named" is an approved design's coming to name an unfinished design. "freed" is the freeing of an approved or applying design for a changed foundation. "sent back to the step back" is the user's word to step back while the design is approved or applying, given as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back`](/specs/methodology/design-workflow/design-refactor-refine.md#where-a-design-steps-back) has it given. "sent back for a dependency" is the send-back of an applying design naming an unfinished design, whatever else sends it back. "sent back" is every other send-back. An old log may hold `sent back to reassess`, written before the step back was named, and it is read as "sent back to the step back". An old log may hold `a dependency moved back` or `a dependency finished`. No design enters in-progress by either now, so the fact holds neither, and such an entry is read as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § A Design Written Under the Earlier Rules`](/specs/methodology/working-files/design-document/what-blocks-what.md#a-design-written-under-the-earlier-rules) has it read

  - **Name:** consecutive design flaw rounds \
    **Type:** number \
    **Initial Value:** 0 \
    **Means:** the independent review rounds in a row that the run of design flaws counts, this one among them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the run counted and set back

  - **Name:** consecutive implementation flaw rounds \
    **Type:** number \
    **Initial Value:** 0 \
    **Means:** the independent review rounds in a row that the run of implementation flaws counts, this one among them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the run counted and set back

  - **Name:** consecutive send-backs \
    **Type:** number \
    **Initial Value:** 0 \
    **Means:** the applies of the design in a row that the run of send-backs counts, this one among them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the run counted and set back

  - **Name:** design flaw run length \
    **Type:** number \
    **Initial Value:** 3 \
    **Means:** the length of the run of design flaws, at which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the builder stop and bring the user the step back. The length is a rule of thumb, with the why that section gives. No state's work, effect or occurrence sets it

  - **Name:** implementation flaw run length \
    **Type:** number \
    **Initial Value:** 5 \
    **Means:** the length of the run of implementation flaws, at which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the builder stop and bring the user the step back. The length is a rule of thumb, with the why that section gives. No state's work, effect or occurrence sets it

  - **Name:** send-back run length \
    **Type:** number \
    **Initial Value:** 3 \
    **Means:** the length of the run of send-backs, at which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the builder stop and bring the user the step back. The length is a rule of thumb, with the why that section gives. No state's work, effect or occurrence sets it

  - **Name:** design reassessment \
    **Type:** string \
    **Values:** "reassess", "rescope", "split", "a different approach" \
    **May Be Absent:** true \
    **Means:** the user's choice to investigate. Earlier remedy names remain readable. Use [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment) to establish the reach of the corrections. A foundation change leaves this fact unset under [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending).

  - **Name:** review progress \
    **Type:** string \
    **Values:** "waiting", "step back due", "reading due", "returned" \
    **Means:** where this attempt at a review stands under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review). "step back due" is a stop that is due or unanswered. "reading due" is a launch that no current self-review qualifies. "returned" is a review that handed back its report, one whose start was missing or unearned included. "waiting" is an outstanding answer of the user's, the recovery of a stopped or incomplete assignment, or a dispatched review still running

  - **Name:** repeat requested? \
    **Type:** boolean \
    **Means:** whether the user chose to repeat this phase's review after a lapse and no replacement has returned from an eligible start, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) has a lapse, a repeat and an eligible launch

  - **Name:** proposal explained? \
    **Type:** boolean \
    **Means:** whether the builder could explain, at awaiting agreement, how the reviewed proposal fulfills the Purpose and what the viable alternatives change for the user

  - **Name:** needs review? \
    **Type:** boolean \
    **Means:** whether the current decision still needs an independent reading, as [`§ The Order of a Design's Work § The Work of a Design § When a Review Is Due`](#when-a-review-is-due) decides it

  - **Name:** goals agreed? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether the log records goal agreement in this major version. A correction within agreement preserves that fact. A rebuild clears it until the new goals are agreed.

  - **Name:** framing agreed? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether the current commitments and their grounds have the user's agreement. Apply [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) to changes in supporting evidence. Closing a set that changes the proposal, a send-back reaching it or a new major version clears it. A local correction preserves it.

  - **Name:** steps drafted? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether the design's steps are drafted for its goals and its frame as they stand. It becomes false wherever framing agreed? does

  - **Name:** review ended by approval? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether the user approved the plan during its independent review, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) has an approval end one. The approval sets it. It is false while a repeat is requested. It covers only the review of the plan approved. A change to the proposal or the steps sets it to false. So does a send-back, a design reassessment, a reopening or a request for another round

  - **Name:** plan approved? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether the user's approval of the plan, given as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) lets it be given, covers the plan as it stands, independently of validation. A change after the approval to the design's goals, its frame or its steps sets it back to false. A design reassessment sets it back too, chosen at the step back or made for a changed foundation. So does the design's entering in-progress again

  - **Name:** check stopped? \
    **Type:** boolean \
    **Means:** whether the builder stopped, at a set of steers' close, the check then running, before it handed anything back, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has work stopped. It is set as the set closes

  - **Name:** fix changes the design plan? \
    **Type:** boolean \
    **Means:** whether validating's work ended on a problem the validation review reports whose fix is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one. It is false where the validation passed

  - **Name:** directed? \
    **Type:** boolean \
    **Means:** whether this application follows an explicit user direction under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval)

  - **Name:** blocked? \
    **Type:** boolean \
    **Means:** whether the design is blocked, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design blocked. No state's work sets it. A name of a finished or gone design is no part of it, since the freeing of the design answers that name

  - **Name:** design plan finding? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** for ordinary work, whether writing uncovered a required plan change, the post-apply round or any audit settled for the current routing decision holds a finding lying in the design plan, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places one, or a pass proving the fixes has found one lying there. Once the fact holds, every later settlement and proving pass leaves it holding. A send-back sets it to false, and so does freeing an applying design. For directed work this fact remains false

  - **Name:** version control? \
    **Type:** boolean \
    **Means:** whether the project keeps its files under version control

  - **Name:** audits accounted? \
    **Type:** boolean \
    **Means:** whether each audit owed since the last apply has its credit for the files as they stand or an explicit user bypass for that audit, as [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) has it read

  - **Name:** reading current? \
    **Type:** boolean \
    **Means:** whether a self-review after the last `apply` entry still stands over the applied work as it stands, as `--check-self-review` reads it. At post-apply reviewing it is read as [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) has it. At awaiting the commit it is read as [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) has it

  - **Name:** held feedback \
    **Type:** list<string> \
    **Initial Value:** [] \
    **Means:** the user's feedback on the applied result, each piece in the user's words, that the user gives while post-apply reviewing, settling the post-apply round, auditing, settling the audit or proving the fixes. It is held so that no check is cut short for it. [`specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means`](/specs/methodology/modeling-constructs.md#what-it-means-1) has a deferred event so recorded as a fact. A piece is added as the user gives it in one of those states. The list is emptied as the design is sent back and as an applying design is freed

  - **Name:** set closed? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether a set of steers has closed while post-apply reviewing, settling the post-apply round, auditing, settling the audit or proving the fixes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has a set closed. It holds too once [`§ The Order of a Design's Work § The Apply [States.State: proving the fixes]`](#the-apply) has set it for feedback whose set is still open. Routing then never sends the work on to a review or the commit while that set is open. A closure in any of those states sets it, both where the builder stopped each running check and where the builder continued one. Recording the closure lets a continued check run on, so no check is cut short unasked. A send-back clears it, and so does freeing the applying design

  - **Name:** next state \
    **Type:** string \
    **Values:** "post-apply reviewing", "user reviewing", "awaiting the commit" \
    **Means:** the state the work goes to when routing sends nothing back, as [`§ The Order of a Design's Work § The Apply § Where the Work Goes Next`](#where-the-work-goes-next) decides it

  - **Name:** pass converged? \
    **Type:** boolean \
    **Means:** whether the last pass of proving the fixes converged. It converged where it found no flaw and no harmful nit, a flaw the user triaged as lying in the design plan aside. It converged too where no fix and no change since the last reading stood for it to prove

  - **Name:** passes without converging \
    **Type:** number \
    **Initial Value:** 0 \
    **Means:** the passes in a row over a check's fixes, this one among them, that each found a flaw or a harmful nit, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the run of passes counted and set back. They are read from the `self-review` entries after the check's entry, or after the last `passes-choice` entry, acceptance of the fixes included. The count holds across a restart

  - **Name:** pass run length \
    **Type:** number \
    **Initial Value:** 3 \
    **Means:** the length of the run of passes, at which [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the user choose how the work goes on. The length is a rule of thumb, with the why that section gives. No state's work, effect or occurrence sets it

  - **Name:** audit triage pending? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether an audit attempt of the current apply is returned and awaits its triage, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) gives an attempt its state. It becomes false as the apply ends

  - **Name:** fresh audit needed? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether any owed type needs a run, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) has a run needed. A failed or interrupted attempt by itself leaves this false. So does an open request, or a returned report awaiting triage, since the work resumes in its original attempt

  - **Name:** unfinished audit awaiting the user? \
    **Type:** boolean \
    **Initial Value:** false \
    **Means:** whether an audit attempt of the current apply is returned unfinished, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) gives an attempt its state. The user's choice ends it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has the choice. It becomes false as the apply ends
