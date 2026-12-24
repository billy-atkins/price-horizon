## Settlement

A Settlement says how the builder settled one or more findings sharing a verdict. Whatever became of a kept finding, its Settlement holds the finding's two indicators ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), in fields of their own and in the builder's own words. It holds the findings' order and lineage too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) gives them.

**A finding with no fix.** A finding The Test drops has no fix. Its Settlement holds what requires it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) justified it, and the reason it is dropped. A review observation takes no fix either. Its Settlement holds the builder's sift of it, as [`§ Settlement § Sifts`](#sifts) has one sifted.

**An earlier change.** A Lands On cites an earlier change by its report and its key, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written: the Cause whose Proposed Change made the change, or the Settlement whose Places record it. A Settlement's Lands On is the builder's own word on the lineage. It answers each earlier change a finding it settles names, whether the finding lands on that change, on another or on none.

**A departure.** A Settlement departs from a finding it settles where the two differ in Verdict, in Lies In or in Lands On. It departs too where its change settles less than the finding's Possible Fix reaches. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has a departure weighed, and says how a verdict the research confirmed is read.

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
| Justifying Goals | false | where its Required By names the goals | | text | the goals of the design their fix helps deliver, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a goal. [`specs/methodology/working-files/design-goal.md § Design Goal § Name Binding`](/specs/methodology/working-files/design-goal.md#name-binding) says at which version each Name is read |
| Justifying Rules | false | where its Required By names the rules | | text | the rules of the canon the design's own text breaks without their fix, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Assessment | false | true | | text | the builder's assessment of them. It says how their fix helps deliver each goal the Settlement names, and how the design's own text breaks each rule it names. Where nothing requires them, it says why. For a review observation, it says why it is kept or passed over |
| Order | false | true | | [`§ Settlement § Orders`](#orders) | their order |
| Fix Authority | false | where its Verdict is other than dropped or a review observation, or is a review observation departing from a writer's mark | | [`§ Settlement § Fix Authorities`](#fix-authorities) | whose authority they are fixed or left on. Where their fix is made or proposed, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives whose it is. Where they are left, it is whose call left them |
| User Decision | false | where its Fix Authority is the user's | | [`§ Settlement § User Decisions`](#user-decisions) | the decision the user made on them |
| Sift | false | where its Verdict is a review observation | | [`§ Settlement § Sifts`](#sifts) | the builder's sift of them |
| Kept As | false | where its Sift is kept | | text | the records of the design's Kept Observations keeping them, a list, one record's Name to an item ([`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)) |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) | the builder's last word on where they lie, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Cause | false | where the report holds Causes and its Verdict is a mark | | text | the cause they lie in |
| Lands On | false | where they land on an earlier change of the design's current major version, or a finding it settles names one | | text | the earlier change they land on, whatever their order, or `none` where a finding names one they do not land on |
| Departure Reason | false | where it departs from a finding it settles, other than by a verdict its Confirmed By's research confirmed | | text | why the builder departs from the finding's writer |
| Confirmed By | false | where it settles a finding its writer marked a design flaw as a verdict other than a design flaw or set aside | | text | the research report confirming its verdict, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed |
| Carried By | false | false | none | text | the Name of the step whose rework carries them into the rebuilt plan, where a send-back leaves their fix to the rework of their text, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| Places | false | where its findings' fix is made and no Cause of the report carries it | | a list of [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) | the places their fix changes. An audit's triage, a nit fixed after the apply and a self-review's fix are such fixes |
| How Settled | false | true | | text | what became of them |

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
| the goals | goals of the design their fix helps deliver, which its Justifying Goals name |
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

The builder's sift of a review observation, held by a Settlement. The sift is the builder's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)), so a Settlement holding one holds no Fix Authority and no User Decision.

**A sift that departs from its writer.** A Settlement may sift as an observation a finding its writer marked. It then departs from the finding, as [`§ Settlement`](#settlement) has a departure told. No departure moves a fix to the builder's authority ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)). So such a Settlement holds the user's Fix Authority and the User Decision beside its sift.

**A problem worth a change of its own.** A review observation that may merit a change of its own is a problem the design did not cause. Its route is the user's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)), so it is kept and never passed over. [`§ Settlement § Sifts § The Triage a Route Calls For`](#the-triage-a-route-calls-for) gives its Recommended Triage. The user takes the route as the user triages the observation.

**Reference Key:** Sift \
**Required:** Means

| Sift | Means |
|---|---|
| kept | the builder judges the user should be made aware of it, and keeps it in the design, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has one kept |
| passed over | the builder judges it not worth the user's attention, its Settlement's Assessment saying why |

#### The Triage a Route Calls For

The Recommended Triage of a kept problem follows the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends for it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Recommended Route \
**Input Values:**
  - The Recommended Route: "taking the problem into the design", "handing it to a design or a follow-up", "nothing"

| The Recommended Route | Recommended Triage |
|---|---|
| "taking the problem into the design" | folded in |
| "handing it to a design or a follow-up" | handed on |
| "nothing" | ignored |

### User Decisions

The decisions made on findings whose Fix Authority is the user's, held by a Settlement. The user makes them. While the autopilot is enabled, it makes them on the user's behalf, as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has each call answered. The ones whose Tertiary Option is `true` are the options the builder brings at a tertiary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop:

**Reference Key:** User Decision \
**Required:** Tertiary Option, Means

| User Decision | Tertiary Option | Means |
|---|---|---|
| fix approved | false | the user approves a fix no goal the design holds requires, the builder's recommendation or one the user gives, and it is made |
| left as it stands | false | the user leaves them as they stand, and no fix is made |
| sent back | false | the user sends the design back, and its rework carries them, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| carried by the approval | false | the user's approval of the plan or of the applied result ends the round, and they stand as the approved text has them. After the apply, their fix may instead be made in place as a tactical fix. The approval that next follows then approves that fix: the applied result's, or the settled audit's at the commit |
| taken by the step back | false | what the user decides at the step back takes them, or the change of a set of steers closing there instead. The user decides a design reassessment, whose diagnosis takes them, the plan's approval or abandoning. The check holding them was stopped at the step back, or cut short by a run's length or by a design reassessment chosen there, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has each end |
| taken by a changed foundation | false | the design was freed from a name of a finished or gone design, and is made afresh. The check holding them was cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has a changed foundation cut a check short |
| carried by a steer | false | a steer the user gives decides them, recorded as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has it |
| approved under its goal | true | the user approves a fix a goal the design holds requires, the goal its Settlement's Justifying Goals names, at whatever order it stands, and it is made under that goal, the goals unchanged |
| cut at the secondary | true | the line is cut off at its secondary: no tertiary fix is made, and the secondary stands |
| remove at the root | true | the change at the line's primary is removed, and each change down the line with it |
| hand on | true | the line is handed on as a migration, spawned as a design or logged as a follow-up, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a change of its own handed on |
