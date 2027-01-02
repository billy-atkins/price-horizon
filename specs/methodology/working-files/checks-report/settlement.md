## Settlement

A Settlement says how the builder settled one or more findings sharing a verdict. Whatever became of a kept finding, its Settlement holds the finding's two indicators ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), in fields of their own and in the builder's own words. It holds the findings' order and lineage too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) gives them.

**Issues carried into Apply.** Take in reported issues under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). At explicit direction and on every later return the builder identifies each retained flaw and nit by report path and Finding key. The set spans all major versions and includes interrupted checks with settled findings. Dropped findings, observations and findings set aside do not enter it. Recording verification or uncertainty under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records`](/specs/methodology/working-files/design-log-entry.md#what-an-activity-records) leaves earlier reports' authority unchanged. Account also for unresolved contradictions in the authorized work and reported validation failures. Identify each by its source and occurrence. Where no report exists, use the direction or the originating check and the affected objective. Preserve the source before temporary files disappear.

For every directed application, use [`§ Settlement § Issues Due at a Reading`](#issues-due-at-a-reading) to find the issues the reading must answer. Evidence for one correction can stand when a separate issue fails. [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) governs the receipt and the effect of recording an unsuccessful pass.

**A finding with no fix.** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test § What Becomes of an Item`](/specs/methodology/design-workflow/design-refactor-refine.md#what-becomes-of-an-item) says which findings take no fix. For a dropped finding, How Settled gives the reason for the drop.

**An earlier change.** A Lands On refers to an earlier change by its report and its key, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written: the Cause whose Proposed Change made the change, or the Settlement whose Places record it. A Settlement's Lands On is the builder's own word on the lineage.

**What became of the findings.** A Settlement's How Settled says it, whatever moved the work on:
- the fix, made or proposed and left unmade;
- the design plan's outcome carrying the findings;
- the text the rework replaced;
- the user's choice, with the user's answer to each call the builder brought;
- that the design did not cause the findings.

The records sit in the Settlements of a report's Settlement:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Settlements \
**Reference Key:** Settlement

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Settlement | true | true | | text | its key |
| Settled Findings | true | true | | text | the findings it settles, one or more sharing its other fields, a list, one Finding's key to an item |
| Verdict | false | true | | [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) | the builder's last word on them |
| Required By | false | true | | [`§ Settlement § Requirements`](#requirements) | what requires them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding justified |
| Justifying Goals | false | where its Required By names the goals | | text | the goals the design would miss if the problem stood, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a goal. [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#name-binding) says at which version each Name is read |
| Justifying Rules | false | where its Required By names the rules | | text | the rules of the canon the design's own text breaks without their fix, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Assessment | false | true | | text | the builder's assessment of them. It says how, if the problem stood, the design would miss each goal the Settlement names and how its own text would break each rule it names. Where nothing requires them, it says why. For a review observation, it says why it is kept or passed over |
| Order | false | true | | [`§ Settlement § Orders`](#orders) | their order |
| Fix Authority | false | where its Verdict is other than dropped or a review observation, or is a review observation departing from a writer's mark | | [`§ Settlement § Fix Authorities`](#fix-authorities) | whose authority they are fixed or left on. Where their fix is made or proposed, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives whose it is. Where they are left, it is whose call left them |
| User Decision | false | where its Fix Authority is the user's | | [`§ Settlement § User Decisions`](#user-decisions) | the decision the user made on them |
| Sift | false | where its Verdict is a review observation | | [`§ Settlement § Sifts`](#sifts) | the builder's sift of them |
| Kept As | false | where its Sift is kept | | text | the records of the design's Kept Observations keeping them, a list, one record's Name to an item ([`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)) |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) | the builder's last word on where they lie, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Cause | false | where the report holds Causes and its Verdict is a mark | | text | the cause they lie in |
| Lands On | false | where they land on an earlier change of the design's current major version, or a finding it settles names one | | text | the earlier change they land on, whatever their order. Where only the writer identifies an earlier change, the builder records `none` |
| Departure Reason | false | where it departs from a finding under [`§ Settlement § A Departure`](#a-departure), other than by a verdict its Confirmed By's research confirmed | | text | why the builder departs from the finding's writer |
| Confirmed By | false | where the writer marked a design flaw and the Settlement verdict is neither design flaw nor set aside | | text | the research report confirming its verdict, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed |
| Carried By | false | false | none | text | the Name of the step whose rework carries them into the rebuilt plan, where a send-back leaves their fix to the rework of their text, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| Places | false | where its findings' fix is made and no Cause of the report carries it | | a list of [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) | the places their fix changes. An audit's triage, a nit fixed after the apply and a self-review's fix are such fixes |
| How Settled | false | true | | text | what became of them |

### A Departure

Compare the Settlement with the finding it settles. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has a departure weighed, and says how a verdict the research confirmed is read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Verdict differs?, Lies In differs?, Lands On differs?, Change falls short of the Possible Fix?

| Verdict differs? | Lies In differs? | Lands On differs? | Change falls short of the Possible Fix? | Departure? |
|---|---|---|---|---|
| true | - | - | - | true |
| false | true | - | - | true |
| false | false | true | - | true |
| false | false | false | true | true |
| false | false | false | false | false |

### Issues Due at a Reading

Identify each issue by source report and Finding key. Identify a gap without a finding by its originating occurrence and objective. A settlement after the start first counts at the next reading. An issue from an unsuccessful pass needs the verified failure receipt. A reading left incomplete supplies no verification. A late issue requires a further reading before the result can be accepted. A gap recorded in the continuation supplies its own source. Where the source is still unverified, keep the uncertainty open until accounted for. Reopen only the affected verification if later edits invalidate a result.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Retained finding or gap by the start?, Source evidence accepted?, Already verified?

| Retained finding or gap by the start? | Source evidence accepted? | Already verified? | Answer due? |
|---|---|---|---|
| false | - | - | false |
| true | false | - | false |
| true | true | true | false |
| true | true | false | true |

### Orders

The order of a finding or of a changed place, held by a Settlement and a Changed Place. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) tells each from the others:

**Reference Key:** Order \
**Required:** Means

| Order | Means |
|---|---|
| primary | a primary finding or place |
| secondary | a secondary finding or place |
| tertiary | a tertiary finding or place |

### Requirements

What requires the findings a Settlement settles, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding justified, held by a Settlement:

**Reference Key:** Required By \
**Required:** Means

| Required By | Means |
|---|---|
| the goals | goals the design would miss if the problem stood, which its Justifying Goals name |
| the rules | rules of the canon the design's own text breaks without their fix, which its Justifying Rules name |
| the goals and the rules | both, each named in its field |
| nothing | no such goal and no such rule, its Assessment saying why |

### Fix Authorities

Whose authority a Settlement's findings are fixed or left on, held by a Settlement. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives each its calls:

**Reference Key:** Fix Authority \
**Required:** Means

| Fix Authority | Means |
|---|---|
| the builder's | the builder's own, on a call the builder may make |
| the user's | the user's decision, on a call given to the user |

### Sifts

The sift of a review observation is the builder's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)).

**A sift that departs from its writer.** A Settlement may sift as an observation a finding its writer marked. Where the Settlement then departs from the finding, the call on it is the user's, since no departure moves a fix to the builder's authority ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)). [`§ Settlement`](#settlement) says when a Settlement departs from a finding, and which fields a departing one holds.

**A problem worth a change of its own.** A review observation that may merit a change of its own is a problem the design did not cause. Its route is the user's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)), so the observation is kept. [`§ Settlement § Sifts § The Triage a Route Calls For`](#the-triage-a-route-calls-for) gives its Recommended Triage. The user takes the route as the user triages the observation.

Each sift, held by a Settlement:

**Reference Key:** Sift \
**Required:** Means

| Sift | Means |
|---|---|
| kept | the builder judges the user should be made aware of it, and keeps it in the design, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has one kept |
| passed over | the builder judges it not worth the user's attention, its Settlement's Assessment saying why |

#### The Triage a Route Calls For

The Recommended Triage of a kept problem is decided by the route the builder recommends for it. At the tertiary stop, it is decided too by the option the builder recommends there, one of the options [`§ Settlement § User Decisions`](#user-decisions) marks as a Tertiary Option:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - The Builder Recommends: [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own § The Route the Builder Recommends`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#the-route-the-builder-recommends)

**Conditions:** The Builder Recommends, The option at the stop \
**Input Values:**
  - The Builder Recommends: "the tertiary stop's call", "nothing", "handing it on", "fixing it by the steps", "widening the goals"
  - The option at the stop: "approved under its goal", "cut at the secondary", "remove at the root", "hand on"

| The Builder Recommends | The option at the stop | Recommended Triage |
|---|---|---|
| "nothing" | - | ignored |
| "handing it on" | - | handed on |
| "fixing it by the steps", "widening the goals" | - | folded in |
| "the tertiary stop's call" | "cut at the secondary" | ignored |
| "the tertiary stop's call" | "hand on" | handed on |
| "the tertiary stop's call" | "approved under its goal", "remove at the root" | folded in |

### User Decisions

The user makes the decisions on findings whose Fix Authority is the user's. While the autopilot is enabled, it makes each one but those [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has stop the work for the user. The builder brings the ones whose Tertiary Option is `true` at a tertiary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop. Each decision, held by a Settlement:

**Reference Key:** User Decision \
**Required:** Tertiary Option, Means

| User Decision | Tertiary Option | Means |
|---|---|---|
| fix approved | false | the user approves a fix that no goal of the design requires, and it is made. The fix is the builder's recommendation or one the user gives |
| left as it stands | false | the user leaves them as they stand, and no fix is made |
| sent back | false | the user sends the design back, and its rework carries them, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| carried by the approval | false | the user's approval of the plan or of the applied result ends the round, and they stand as the approved text has them. A fix made in place after the apply is approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has it. Unresolved issues remain due in the files |
| taken by the step back | false | the check holding them was stopped at the step back, or cut short by a run's length or by a design reassessment chosen there. [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) says where the findings of each go |
| taken by a changed foundation | false | a design this one depended on was finished or gone, and the freeing had this one reassessed, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has it. The check holding them was cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has a changed foundation cut a check short |
| carried by a steer | false | a steer the user gives decides them, recorded as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has it |
| approved under its goal | true | the user approves a fix that a goal of the design requires. Its Settlement's Justifying Goals name the goal. The fix is made under that goal at whatever order it stands, and the goals stay unchanged |
| cut at the secondary | true | the line is cut off at its secondary: no tertiary fix is made, and the secondary stands |
| remove at the root | true | the change at the line's primary is removed, and each change down the line with it |
| hand on | true | the line is handed on as a migration, spawned as a design or logged as a follow-up, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a change of its own handed on |
