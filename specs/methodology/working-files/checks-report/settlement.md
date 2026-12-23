## Settlement

How the builder settled one or more findings sharing a verdict, its records in a report's Settlement's Settlements. Whatever became of a kept finding, its Settlement holds the finding's two indicators ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), in fields of their own and in the builder's own words. A finding The Test drops has no fix, so its Settlement holds what requires it, as The Test justified it, and the reason it is dropped, and no authority over a fix. A review observation takes no fix either: its Settlement holds the builder's sift of it, as [`§ Settlement § Sifts`](#sifts) has one sifted, and no authority over a fix but where that section gives one. Each Settlement holds its findings' order and lineage too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) gives them. Where they land on an earlier change of the design's current major version, its Lands On cites that change by its report and its key, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written: the Cause whose Proposed Change made it, or the Settlement whose Places record it. Its Lands On is the builder's own word on the lineage. It answers each earlier change a finding it settles names, whether the finding lands on that change, on another or on none. Where it settles a finding its writer marked a design flaw as another verdict, its Confirmed By names the research report confirming that verdict, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed. A verdict so confirmed is no departure from the finding's writer, and the Settlement holds the Fix Authority that verdict gives. Where it departs from a finding it settles, in its Verdict, its Lies In or its Lands On, or in a change settling less than the finding's Possible Fix reaches, its Departure Reason holds why, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has a departure weighed. Where its findings' fix is made with no Cause of the report carrying it, as in an audit's triage, a nit fixed after the apply or a self-review's fix, each place the fix changes is a record of its Places:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Settlements \
**Reference Key:** Settlement

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Settlement | true | true | | text | its key |
| Settled Findings | true | true | | text | the findings it settles, one or more sharing its other fields, a list, one Finding's key to an item |
| Verdict | false | true | | [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) | the builder's last word on them |
| Required By | false | true | | [`§ Settlement § Requirements`](#requirements) | what requires them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding justified |
| Justifying Goals | false | where its Required By names the goals | | text | the goals of the design their fix helps deliver, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name a goal. Resolve the builder's names at the version when this settlement entered the log |
| Justifying Rules | false | where its Required By names the rules | | text | the rules of the canon the design's own text breaks without their fix, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Assessment | false | true | | text | the builder's assessment of them: how their fix helps deliver each goal it names and how the design's own text breaks each rule it names, or, where nothing requires them, why, a review observation's saying why it is kept or passed over |
| Order | false | true | | [`§ Settlement § Orders`](#orders) | their order |
| Fix Authority | false | where its Verdict is other than dropped or a review observation, or is a review observation departing from a writer's mark | | [`§ Settlement § Fix Authorities`](#fix-authorities) | whose authority they are fixed or left on: where their fix is made or proposed, whose [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives it; where they are left, whose call left them |
| User Decision | false | where its Fix Authority is the user's | | [`§ Settlement § User Decisions`](#user-decisions) | the decision the user made on them |
| Sift | false | where its Verdict is a review observation | | [`§ Settlement § Sifts`](#sifts) | the builder's sift of them |
| Kept As | false | where its Sift is kept | | text | the records of the design's Observations keeping them, a list, one record's Name to an item ([`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)) |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) | the builder's last word on where they lie, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Cause | false | where the report holds Causes and its Verdict is a mark | | text | the cause they lie in |
| Lands On | false | where they land on an earlier change of the design's current major version, or a finding it settles names one | | text | the earlier change they land on, whatever their order, or `none` where a finding names one they do not land on |
| Departure Reason | false | where it departs from a finding it settles, other than by a verdict its Confirmed By's research confirmed | | text | why the builder departs from the finding's writer |
| Confirmed By | false | where it settles a finding its writer marked a design flaw as a verdict other than a design flaw or set aside | | text | the research report confirming its verdict, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed |
| Carried By | false | false | none | text | the Name of the step whose rework carries them into the rebuilt plan, where a send-back leaves their fix to the rework of their text, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| Places | false | where its findings' fix is made and no Cause of the report carries it | | a list of [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) | the places their fix changes |
| How Settled | false | true | | text | what became of them, whatever moved the work on: the fix made, or proposed and left unmade; the design plan's outcome carrying them; the text the rework replaced; the user's choice, the user's answer to each call the builder brought among it; or that the design did not cause them |

### Orders

A finding's or a changed place's order, held by a Settlement and a Changed Place:

**Reference Key:** Order \
**Required:** Means

| Order | Means |
|---|---|
| primary | a primary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) tells one |
| secondary | a secondary finding or place, as that section tells one |
| tertiary | a tertiary finding or place, as that section tells one |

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

Whose authority a Settlement's findings are fixed or left on, held by a Settlement:

**Reference Key:** Fix Authority \
**Required:** Means

| Fix Authority | Means |
|---|---|
| the builder's | the builder's own, within the calls [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives it |
| the user's | the user's decision, on a call that section gives the user |

### Sifts

The builder's sift of a review observation, held by a Settlement. The sift is the builder's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)), so a Settlement holding one holds no Fix Authority and no User Decision. The one exception is a Settlement departing from a finding its writer marked, a verdict its Confirmed By's research confirmed being no departure ([`§ Settlement`](#settlement)). No departure moves a fix to the builder's authority ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)), so such a Settlement's Fix Authority is the user's, with the User Decision it holds, beside its sift. A review observation that may merit a change of its own is a problem the design did not cause, and its route is the user's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)). So it is kept and never passed over. Its Recommended Triage is the one the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends calls for: `folded in` for a route taking it into the design, `handed on` for one handing it to a design or a follow-up, and `ignored` where the route is nothing. The user takes the route as the user triages it:

**Reference Key:** Sift \
**Required:** Means

| Sift | Means |
|---|---|
| kept | the builder judges the user should be made aware of it, and keeps it in the design, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has one kept |
| passed over | the builder judges it not worth the user's attention, its Settlement's Assessment saying why |

### User Decisions

The decisions made on findings whose Fix Authority is the user's, by the user or, while the autopilot is enabled, by the autopilot on the user's behalf, as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has each call answered, held by a Settlement. A fix approved as it is settled is approved under its goal where a goal the design holds requires it, and is a fix approved where none does, so its decision records which. Those whose Tertiary Option is `true` are the options the builder brings at a tertiary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop:

**Reference Key:** User Decision \
**Required:** Tertiary Option, Means

| User Decision | Tertiary Option | Means |
|---|---|---|
| fix approved | false | the user approves a fix no goal the design holds requires, the builder's recommendation or one the user gives, and it is made |
| left as it stands | false | the user leaves them as they stand, and no fix is made |
| sent back | false | the user sends the design back, and its rework carries them, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |
| carried by the approval | false | the user's approval of the plan or of the applied result ends the round, and they stand as the approved text has them; or, after the apply, their fix is made in place as a tactical fix, and the approval that next follows it, the applied result's or the settled audit's at the commit, approves it |
| taken by the step back | false | the check holding them was stopped at the step back, cut short by a run reaching its length, or cut short by the design reassessment the user chose after it was continued past the step back, and what the user decides at the step back takes them: a design reassessment's diagnosis, the plan's approval or abandoning, or, where a set of steers closes there instead, the set's change |
| taken by a changed foundation | false | the check holding them had not ended its settling as the design was freed from a name of a finished or gone design, whether it was still running, handed back and not yet taken up, or being settled, and was cut short by that design reassessment: they bind nothing and go to no diagnosis and no round, the design being made afresh |
| carried by a steer | false | a steer the user gives decides them, recorded as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has it |
| approved under its goal | true | the user approves a fix a goal the design holds requires, the goal its Settlement's Justifying Goals names, at whatever order it stands, and it is made under that goal, the goals unchanged |
| cut at the secondary | true | the line is cut off at its secondary: no tertiary fix is made, and the secondary stands |
| remove at the root | true | the change at the line's primary is removed, and each change down the line with it |
| hand on | true | the line is handed on as a migration, spawned as a design or logged as a follow-up, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a change of its own handed on |
