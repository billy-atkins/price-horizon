## What the Design Script Checks

The design script checks only what the files decide. What a record must cover beyond that, a reader judges. An item in this section that names its own moment is asked then. Every other item is asked of a part only while the hand that wrote the part holds the report, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#which-action-checks-a-part) has each part checked.

### Of Every Report

Of every report, the design script checks that:
- it holds the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives;
- it holds the layout [`specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/rule-checks/parts-of-a-checks-report.md#script-checks) tests;
- each key it refers to names a record of a report of the design's current major version, or of a report its own Earlier Reports names;
- each Lands On refers to a change as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has one referred to. The script asks this of a Finding's Lands On as the report is handed back. It asks it of a Settlement's Lands On as the report is settled;
- each Finding is settled by one Settlement alone;
- each Settlement's Carried By, but `none`, names a step the design holds;
- each Finding whose Verdict is a mark names what it bears on, as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) requires;
- each Search is held as [`§ What the Design Script Checks § Reading a Search`](#reading-a-search) has it held.

### Of the Goal and Frame Evidence

Where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) has a review owe evidence, the script checks that:
- each item judged has a distinct Name;
- each Goal Judgment holds every field [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) requires;
- each Frame Judgment holds every field [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) requires;
- each failed answer names a design flaw as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has an answer name one, the finding of a failed goal naming the goal in its Affected Goals;
- the finding of a failed frame judgment identifies the part as [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) has it identified;
- a review that stops at the structure holds a marked Finding that identifies a failed check of the plan's structure, a step Objective or a Frame Outcome.

Whether the evidence supports an answer takes a reader. So does whether a reason weighs an alternative, and whether the findings explain a stop as [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) has them explain it. A report written before its form owed the evidence establishes no directional judgment of the frame.

#### Which Comparison Is Available

The script compares the design's goals with the goals an earlier review read, by their Names and complete Descriptions. It compares the design's frame parts with the ones the review read in the same way, apart from the goals. Which comparison is available is decided by the questions:
- **Same major version?** Whether the review read the design's current major version.
- **The goals changed since?** Whether a set of steers since the version reviewed includes `the goals` in Changes under [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision). That decision reaches both comparisons.
- **The frame changed since?** Whether a set of steers has changed the Scope, the Approach or the Frame Outcomes since that version.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same major version?, The goals changed since?, The frame changed since?

| Same major version? | The goals changed since? | The frame changed since? | Goal Comparison | Frame Comparison |
|---|---|---|---|---|
| false | - | - | reviewer's account only | reviewer's account only |
| true | true | - | reviewer's account only | reviewer's account only |
| true | false | true | compared with reviewed goals | reviewer's account only |
| true | false | false | compared with reviewed goals | compared with reviewed frame |

### Of a Finding's Quoted Words

A Finding's Quoted Words stand beside the Places they are quoted from ([`specs/methodology/working-files/checks-report/finding.md § Report Evidence`](/specs/methodology/working-files/checks-report/finding.md#report-evidence)). As a report is handed back and as it is taken up, what the design script does with an item of them is decided by the answers to the questions:
- **A cold agent's report?** Whether a cold agent wrote the report.
- **Cut short?** Whether the report's check was cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has a check end.
- **From a design that moved on?** Whether one of the item's Places lies in the design document, and the design's Version is past the version the report read.
- **A file among its Places?** Whether one of its Places holds words. A directory holds none.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A cold agent's report?, Cut short?, From a design that moved on?, A file among its Places? \
**Annotations:** Why

| A cold agent's report? | Cut short? | From a design that moved on? | A file among its Places? | The item | Why |
|---|---|---|---|---|---|
| false | - | - | - | not asked | the builder's fixes may already have changed what its report quotes |
| true | true | - | - | not asked | a report cut short binds nothing |
| true | false | true | - | not asked | no earlier version of a design document is kept |
| true | false | false | false | refused | its Places owe the file holding the words |
| true | false | false | true | looked for at its Places, and refused where it stands at none of them | |

**The files it reads.** The script reads a place in the versions [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places § Whether a Place Resolves`](/specs/methodology/working-files/value-holding-places.md#whether-a-place-resolves) gives.

**What counts as the same words.** The words match character for character, any run of white space read as one space. So a quotation running over a line's end is found.

Whether the words support the finding takes a reader.

### Of a Report Holding Read Assessments

Of a report holding Read Assessments, the design script checks that:
- every direct assignment in [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-readings-fields) has its assigned result. The script checks a comparison against the exact assigned pair. It requires a verdict for each full reading, even when a comparison covers that pair.
- every verdict answers an assigned question, a question discovered by a search or a question one of the report's own comparisons raises at a place of its share. The script refuses a verdict at a place of another share, and says whose the place is.
- each comparison names the assigned key, source, goal, area and verified change. The questions due and the references on returns agree under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#change-comparison).
- a first answer adds a distinct question and names no replacement cause. A replacement names a later qualifying cause for its own question. The builder's choice is one, read from the assignment itself.
- each Area holds text the take-up can keep as evidence, a file or a section that can be read as text in the files the take-up reads. A folder holds none. Neither does a file or a section that is not there, or a file that cannot be read as text. A report judging such a place is refused as it is handed back, and is not taken up.
- an assigned folder gives its goals to each file beneath it. An assigned part a keyed instance holds gives its goals to the section holding it, or to the file where no section does. An assigned place holding no text to read, a folder or a file that is not there, owes no verdict of its own.

Test each proposed cause under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands). The questions are:
- **Builder's choice assigned?** Whether the verdict names `builder's choice`, and the assignment gives the goal a full reading at a place holding a finished answer for it, and not a comparison alone. Giving that assignment is the choice. The reading replaces every earlier answer at that place for that goal.
- **Qualifying finding?** Whether the cause is a finding that shows the answer wrong, in a logged check of this major version or the protected return of the round being settled.
- **Already available?** Whether the earlier report, or a report its Earlier Reports name, already holds the finding.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Builder's choice assigned?, Qualifying finding?, Already available?

| Builder's choice assigned? | Qualifying finding? | Already available? | Cause counts? |
|---|---|---|---|
| true | - | - | true |
| false | false | - | false |
| false | true | true | false |
| false | true | false | true |

The script tells the writer everything the report lacks in one run, a problem elsewhere in the report notwithstanding. For each lack it says what would put it right, where that belongs and whether it is the writer's to finish or another's.

Of a report of research, the script also tells what the report was pointed at and did not read, as the report is handed back and as it is taken up. It names each assigned place that neither stands in the Reads nor lies within an Area, and says where no text can be read there. Of an assigned folder it names each file beneath it with no verdict for a goal the folder was assigned, and each file there that cannot be read as text, which is owed none. The files of a folder are those version control tracks or does not ignore. Where the project is under no version control, they are the files standing there. What the script tells here is no problem of the report, as [`§ What the Design Script Checks § What a Run Exits With`](#what-a-run-exits-with) has what an action only shows.

### The Research Read Together

The script combines the reports that bind the design, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § Which Reports Bind`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#which-reports-bind) decides. It checks the union for gaps ([`specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/rule-checks/parts-of-a-checks-report.md#script-checks)). The check asks for a place left unread or a question left unanswered, and for nothing because a file, a goal, the frame or the record of the work changed. Whenever it checks the union, it checks the searches for every goal too. It checks the union:
- at the builder's first check after the research is taken in, as that check's report is validated. A check handing a judgment off is not counted as the first. So a gap is found before a round reads the frame;
- in the validation review of a design not yet approved, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Research]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it;
- for research taken in after the plan's last approval, as the report of the round whose settling took that research in is validated.

### Which Searches Count Toward a Goal

Count evidence toward the searches required by [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame). [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives the bound.

**A Search that counts.** A Search counts toward a goal where:
- its Goals name the goal;
- its Kind is `terms` or `meaning`;
- its Target is `current-operative-files`, or `committed-operative-files` with no Commit, a Target logged under an earlier name read as [`specs/methodology/working-files/checks-report/search.md § Search § Earlier Names of a Target`](/specs/methodology/working-files/checks-report/search.md#earlier-names-of-a-target) reads it.

No other Search counts toward a goal, a Search logged before a Search held a Kind among them.

**What a Search has searched.** [`specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search`](/specs/methodology/working-files/checks-report/search.md#kinds-of-search) says what each kind of search gives. A Search giving every place has searched every file it was asked over. A Search giving a part of a ranking has ranked every file it was asked over. It has searched only the files its Places hold, however few.

**The files the Searches cover.** The Searches of each of those Kinds counting toward a goal are narrowed to paths that together leave no file of the bound out. A Search narrowed to no path was asked over every file. The files the Searches owe are the operative files as the scope names them that stood when the Searches were made. A file added since owes no Search. The design script names it to the builder. Where a report did not save the files its Searches read, the operative files at the check are owed.

The files the Searches owe are the ones before the design's changes, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives them. So no Search owes a file an apply has written. Where that section gives none, the files owed are the ones standing. The check runs no Search.

**The user's choice of the application.** The script takes the user to have chosen research of the application where a canon design's Impact on the Application Specs refers to a steer whose Changes holds `application research`. [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) has the choice recorded so. [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it referred to so.

### Of a Self-Review

Of a self-review, the design script checks:
- the Traces owed under [`§ What the Design Script Checks § Trace Obligations at Review Time`](#trace-obligations-at-review-time);
- each Builder Check [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) requires of it, with Places Checked covering each required item, answers to the diagnosis and a distinct answer for each step in the original inventory, including steps removed since capture;
- that a self-review following a round's change covers, in its Reads, each place a Miss of the phase names, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has the builder read them;
- its Script Output, written by `--stamp-settled-report`.

Of a self-review over applied work, it checks too:
- a Delivery Record naming a place for each goal, step Objective and Frame Outcome, where [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has them written;
- its inventory and evidence against the assigned units, before any test runs, as [`specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/rule-checks/check-evidence.md#script-checks) has it;
- the results of each affected case, once the semantic checks pass, as [`specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/rule-checks/authoring-a-skill.md#script-checks) has them established and written.

For Apply at a step back, the script compares answers to the issues due under [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement). Each issue needs exactly one answer naming its source and explaining the result. The script rejects unrelated or stale answers. The reviewer judges whether the evidence establishes the correction.

### Of a Round's Settlement

Of a round's settlement, the design script checks that:
- its Earlier Reports list each report of the phase's record before the round;
- each place the evidence of a marked Finding names is covered, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) has one covered;
- each Cause holds its Misses, its Proposed Change and its Outcome where [`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause) requires them;
- each Proposed Change that is a tactical fix refers to a Search;
- the Places of each such Proposed Change cover each place found by the Searches [`§ What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](#a-tactical-fixs-searches) requires.

### Of Each Settlement

Of each Settlement, the design script checks what [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) requires of it:
- its Justifying Goals and its Justifying Rules stand as its Required By names them, and each goal is one the design holds;
- its Fix Authority, its User Decision, its Sift and its Kept As stand where the Required column of a Settlement's fields calls for them, and nowhere else;
- each kept Sift names in its Kept As, for each Finding it settles, a record of the design's Kept Observations whose Source names that Finding;
- each departure from a finding it settles, in Verdict, in Lies In or in Lands On, holds its Departure Reason;
- its Confirmed By stands where the Required column of a Settlement's fields calls for it, and nowhere else, and names a research report that a `handed-off-judgment` entry of the design's log names.

**A fix the user approves.** [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) says which decision approves a fix a goal requires, and which approves any other. The script reads from the Settlement's Required By whether a goal requires the fix.

#### When a Report Shows the Call the User's

A Settlement holding a Fix Authority holds the user's where the report or its entry shows that [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives the user the call. Whether they show it is decided by the answers to the questions:
- **An audit's triage?** Whether the report is the builder's triage of an audit. Its entry's kind is then `audit-triaged`, or a historical audit triage kind under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry).
- **The Settlement's Verdict.** The Verdict of the Settlement. One holding a Fix Authority with the Verdict `review observation` departs from its writer's mark, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has it.
- **A writer's verdict the user's?** Whether a finding the Settlement settles has the Verdict `review observation`, `set aside` or `not caused`. A finding whose Verdict is `design flaw` counts too, unless the Settlement's Confirmed By names the research report confirming another verdict.
- **Outside the applied work?** Whether the Settlement's Lies In, or the Lies In of a finding it settles, is `the design plan` or `handed on`.
- **Tertiary?** Whether the Settlement's Order is tertiary, or a change settling its findings reaches a tertiary place.
- **A change nothing requires?** Whether the Settlement's Required By is `nothing`, and the Settlement's Places or its Cause's Proposed Change records a change settling its findings.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** Any \
**Conditions:** An audit's triage?, The Settlement's Verdict, A writer's verdict the user's?, Outside the applied work?, Tertiary?, A change nothing requires? \
**Input Values:**
  - The Settlement's Verdict: "design flaw", "implementation flaw", "nit", "review observation", "set aside", "not caused"

**Why:** one report may show the call the user's in several ways at once

| An audit's triage? | The Settlement's Verdict | A writer's verdict the user's? | Outside the applied work? | Tertiary? | A change nothing requires? | Shown as the user's? |
|---|---|---|---|---|---|---|
| true | - | - | - | - | - | true |
| - | "design flaw", "review observation", "set aside", "not caused" | - | - | - | - | true |
| - | - | true | - | - | - | true |
| - | - | - | true | - | - | true |
| - | - | - | - | true | - | true |
| - | - | - | - | - | true | true |
| false | "implementation flaw", "nit" | false | false | false | false | false |

### The Order a Lineage Gives

The design script works out the order each Settlement and each Changed Place should state:
- **A Settlement's Order.** It is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](/specs/methodology/design-workflow/design-refactor-refine.md#a-findings-order) gives. The script reads the lineage from the Settlement's own Lands On and from the Lands On of each finding it settles, and takes the deeper. The order of the earlier change a Lands On refers to is read from the Settlements naming the Cause it refers to, or from the Settlement it refers to ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)).
- **A Changed Place's Order.** It is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage § A Changed Place's Order`](/specs/methodology/design-workflow/design-refactor-refine.md#a-changed-places-order) gives. The script reads it from the place's Settles and Follows, as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has them held. Each finding Settles names is one its change settles. Each place Follows names is one of its own change.

### A Logged Report

A report whose entry the log holds is read under the form it was written with, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) has an earlier form read. One report may hold several older forms, and the script reads each on its own. How it reads one is decided by which older form it is:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The older form \
**Input Values:**
  - The older form: "a Weighs Again", "a Reading with no Design Version", "a Search with no Snapshot", "a Search with no Goals, outside a report of research", "Settlements none of which holds an Order", "Settlements none of which holds another field"

| The older form | How it is read |
|---|---|
| "a Weighs Again" | as a Lands On |
| "a Reading with no Design Version" | as a Reading of an unknown version |
| "a Search with no Snapshot", "a Search with no Goals, outside a report of research" | without the field, which is asked of no such Search |
| "Settlements none of which holds an Order" | each earlier change the report records is primary |
| "Settlements none of which holds another field" | without that field, which is asked of none of them |

A report not yet logged whose stamp is current was found whole under the form it was written with. So it is read as a logged report is wherever it lacks a field declared since: a Finding's Audit Findings, or a Builder Check's Construct.

#### A Search Holding a Pattern

A Search logged with a Pattern was made before a Search held a Kind. The design script runs its expression by its own reading, `^` and `$` matching where a file's text starts and ends. It runs it over the ground such a Search had then:
- the operative files of each scope a step's What reaches. A What reaches a scope a design may declare ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)) where the scope's readers read a file or a directory the What names. A named file outside every scope reaches `other`;
- a canon design's own Scope, whatever its steps' What names;
- the code, where `application-specs` is among those scopes;
- the files of each sub-scope the `Search Sub-scopes` field of the design frame's Scope names, where `canon-specs` is among those scopes;
- the design document, but for a Search in a report of research.

The ground holds no fixture file, since a fixture file is read only where a reader names the fixture files ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)). An earlier rule of the sweep had a canon design's frame hold `Search Sub-scopes`, and the field is read for this ground alone. A frame's Scope reading `Not yet stated.` with that field alone after it is read as not yet stated.

### What No Check Decides

The design script checks that a judgment is present, and what the keys it refers to name. Whether the judgment is right is for the next review and the user to read. The judgments no check decides:
- when a place was read;
- which facts' homes a pass or a self-review sought, and whether a search was the one a fact needed;
- whether a finding bears on the parts it names, and lands on the change its lineage names;
- what a Builder Check found;
- whether a cause or a verdict is right, and whether a Read Assessment's Impact is;
- whether the goals and rules a Settlement names justify its findings as its Assessment says;
- whether a Settlement's account of what became of its findings is true, and whether a fix it records was made;
- whether a change settles less than a finding's Possible Fix reaches;
- whether a fix needs a call of the user's that no field of the report shows;
- which findings a send-back carries, of those standing in text the rework replaces;
- whether a place states or reads the decision it aligns with.

### Trace Obligations at Review Time

A self-review owes a Trace of each mechanism it selects, and a path of each row or transition it selects. The script asks separately for each, so evidence for one stays usable when evidence for another is missing. What it holds an obligation to is decided by the questions:
- **Entered?** Whether the design's log holds this self-review's entry.
- **Established at review?** Whether independent evidence from this review identifies the mechanism or path it owed. A later heading or a later path set supplies no such evidence by itself.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Entered?, Established at review?

| Entered? | Established at review? | Basis for checking the obligation |
|---|---|---|
| false | - | the mechanisms and paths [`§ What the Design Script Checks § Trace Obligations at Review Time § What a Self-Review Selects`](#what-a-self-review-selects) gives the review |
| true | true | the mechanism or path established at the time of this review |
| true | false | no missing-trace or missing-path finding for this obligation |

#### What a Self-Review Selects

Which mechanisms and paths a self-review owes is decided by its answers to the questions:
- **Reading.** What the self-review reads.
- **Earlier files kept?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files to compare the applied work with. Without them, the changed lines are unknown, so the selection is partial. The files are then those [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) gives the design's changes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reading, Earlier files kept? \
**Input Values:**
  - Reading: "the proposal", "the steps", "the applied work, in the apply's first self-review", "the applied work, in a pass proving the fixes"

| Reading | Earlier files kept? | Selected |
|---|---|---|
| "the proposal" | - | none |
| "the steps" | - | each Decision Table and State Machine the steps' What names, with the Outcome its Trace requires |
| "the applied work, in the apply's first self-review" | true | each Decision Table and State Machine in a changed section, with every path of it |
| "the applied work, in the apply's first self-review" | false | each Decision Table and State Machine a construct-choice judgment identifies as changed, with every path its current text gives |
| "the applied work, in a pass proving the fixes" | true | each Decision Table and State Machine in a changed section that the pass's Reads cover, with every path of it |
| "the applied work, in a pass proving the fixes" | false | each Decision Table and State Machine a construct-choice judgment identifies as changed that the pass's Reads cover, with every path its current text gives |

[`specs/methodology/working-files/checks-report/trace.md § Trace Path`](/specs/methodology/working-files/checks-report/trace.md#trace-path) says how a path is named.

#### The Selection a Report Keeps

Validation records, at the start of the report's own Script Output, the selection the check used. The selection identifies the review, its phase, the constructs at their headings and the paths owed. A complete selection that is empty establishes that the review owed none. A partial selection that is empty leaves the obligations unknown. The stamp covers that output ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)).

On a recheck, the selection supplies the expected mechanisms and paths, whatever the builder's Traces hold. A malformed selection is reported.

A report written before the selection was kept may hold construct-choice Builder Checks over applied work. Each establishes the mechanism its Construct names at each section it refers to, within the review's scope. It establishes no path of any mechanism. A check whose Construct is `none`, and one written before the field, establishes nothing.

### Reading a Search

The design script checks a Search with its own report. It checks research again as the research binding the design is read together.

**Outside the search targets.** For wording in other files the builder uses the results of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`](/specs/methodology/design-workflow/design-refactor-refine.md#how-a-search-is-asked). Take the result in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback).

#### Whether a Search Is Run

Whether the script runs a Search, and what it holds the Search to, is decided by the questions:
- **Checked At.** The check reading the Search. A report handed back or taken up holds a cold agent's Searches alone. Research read together is reports of research alone.
- **A cold agent's?** Whether a cold agent recorded the Search. The builder's own include the ones it adds after a cold reviewer's in the reviewer's report.
- **In research?** Whether the Search stands in a report of research.
- **A navigation lookup?** Whether the Search's Navigation is true. Any other Search of research is an evidence search.
- **Its Kind Gives.** Whether the search gives every place or a part of a ranking, as [`specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search`](/specs/methodology/working-files/checks-report/search.md#kinds-of-search) has each kind give.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Checked At, A cold agent's?, In research?, A navigation lookup?, Its Kind Gives \
**Input Values:**
  - Checked At: "hand-back or take-up", "a check of the settled report", "the reading of research together"
  - Its Kind Gives: "every place", "a part of a ranking"

| Checked At | A cold agent's? | In research? | A navigation lookup? | Its Kind Gives | The Search is run | Held to |
|---|---|---|---|---|---|---|
| "hand-back or take-up" | - | false | - | "every place" | as asked | its Places cover each place the run gives |
| "hand-back or take-up" | - | false | - | "a part of a ranking" | not run | its record's form |
| "hand-back or take-up" | - | true | - | "every place" | as asked | the request is valid, and its Places are the complete result, an empty one included |
| "hand-back or take-up" | - | true | - | "a part of a ranking" | as asked, with its Requested Window | its Ranking Part and its Places, in order, are the positions the run returned, a short or an empty result included |
| "a check of the settled report" | false | - | - | "every place" | as asked | its Places cover each place the run gives |
| "a check of the settled report" | false | - | - | "a part of a ranking" | not run | its record's form |
| "a check of the settled report" | true | - | - | - | not run | the fingerprint [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has a part held to once its report is taken up |
| "the reading of research together" | - | - | true | - | not run | what [`§ What the Design Script Checks § Reading a Search § Coverage of Research's Matches`](#coverage-of-researchs-matches) asks of a navigation lookup |
| "the reading of research together" | - | - | false | - | as asked, or a verified current result is used again | what [`§ What the Design Script Checks § Reading a Search § Coverage of Research's Matches`](#coverage-of-researchs-matches) asks of an evidence search |

Once a report's entry is appended, no check runs a Search of the report again, unless the report is one of research. A search narrowed to some paths cannot show that it found every place outside them.

**The question a Search asks.** Where the search refuses what a Search asked, the report is refused. A Search of research must also ask something. Its term or passage yields a word, its Spec of Record address resolves, and each path it is narrowed to holds a file of its Target. Outside research, a Search that asks nothing gives no place.

#### Whose a Search by Terms Is

Each Search by terms holds the Exact that [`specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact`](/specs/methodology/working-files/checks-report/search.md#who-asks-for-exact) gives a search of its kind. Whose the script takes a Search by terms to be is decided by the answers to the questions:
- **A tactical fix's?** Whether a tactical fix's Proposed Change names the Search, or the Search asks the same of the fixture files beside one so named.
- **In research?** Whether the Search stands in a report of research.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A tactical fix's?, In research?

| A tactical fix's? | In research? | The Search is |
|---|---|---|
| true | - | a round's tactical fix's |
| false | true | research's |
| false | false | the builder's, a reviewer's or another cold agent's own, for its check |

#### How a Search Is Run Again

A run asks what the Search asked, and nothing wider. It keeps the Search's Query, Exact, Target, Commit and paths. A ranked request keeps its original start and count, even where it gave fewer places. The script never infers a request's size from the places it returned.

A verified equivalent result can stand for a run only where the request and all its inputs still agree, the index and the ranking behavior across targets among them. A Snapshot alone proves neither.

A run holds the record to the files as it reads them, whatever Snapshot the Search holds. Where the Search fails what [`§ What the Design Script Checks § Reading a Search § Whether a Search Is Run`](#whether-a-search-is-run) holds it to, the report is refused until the search is made again and recorded. A run says nothing of whether a fix reached the places the record lists.

#### The Files a Run Reads

A Target logged under an earlier name is first read as [`specs/methodology/working-files/checks-report/search.md § Search § Earlier Names of a Target`](/specs/methodology/working-files/checks-report/search.md#earlier-names-of-a-target) reads it. Which files a run then reads is decided by the answers to the questions:
- **The Target's files.** Which files the Search's Target names.
- **Names a commit?** Whether the Search names a commit. Only a Search of a commit's files may.
- **Earlier files held?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files before the design's changes. Without them, no Search of a commit's files can have been made.
- **Kept changes in the project?** Whether kept changes stand in the project, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has them read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Target's files, Names a commit?, Earlier files held?, Kept changes in the project? \
**Annotations:** Why \
**Input Values:**
  - The Target's files: "the files as they stand", "a commit's files", "the working files"

| The Target's files | Names a commit? | Earlier files held? | Kept changes in the project? | The run reads | Why |
|---|---|---|---|---|---|
| "the files as they stand" | - | - | false | the files as they stand | |
| "the files as they stand" | - | true | true | the files before the design's changes | the files as they stand hold an apply's unfinished writing |
| "the files as they stand" | - | false | true | the files as they stand | nothing kept the files before the changes |
| "a commit's files" | false | - | - | the files before the design's changes | |
| "a commit's files" | true | - | - | the files as that commit holds them | |
| "the working files" | - | - | - | the working files the Search names, as they stand | no commit holds a working file |

Each is read as it is at the run. So a run of the files as they stand reaches each file the scope has gained since the Search was logged, and a design's own writing once the design applies. A last commit read is the one standing at the run, whatever state the design is in. While a design applies, that commit, or the copy where there is none, holds the files before the design's work.

No run over a commit's files gives a design's own uncommitted writing. The searches each later check makes afresh find that writing.

Only a tactical fix's Search is refused for the Target it names, as [`§ What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](#a-tactical-fixs-searches) has it. So a Search of the files as they stand, made while kept changes stand, is run as the table has it run.

#### A Tactical Fix's Searches

A tactical fix's Search is of a kind giving every place, never a search by meaning. It reads the files of Spec of Record's scope its defect can stand in. The Searches a tactical fix owes are decided by its report's answers to the questions:
- **Over applied work?** Whether the report lies over applied work. In any other report, a round's fix changes the design document alone.
- **A step's What covers a fixture file?** Whether the What of a step names a fixture file, or a directory holding one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Over applied work?, A step's What covers a fixture file?

| Over applied work? | A step's What covers a fixture file? | The Search the Fix Names | A Second Search Beside It |
|---|---|---|---|
| true | false | one of `current-operative-files`, narrowed to no path | none |
| true | true | one of `current-operative-files`, narrowed to no path | one asking the same of `current-fixture-files`, narrowed to no path |
| false | - | one of `working-files`, whose Narrowed To names the design document | none |

The check refuses any other target. The fix covers each match from its recorded searches and each matching line found by [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`](/specs/methodology/design-workflow/design-refactor-refine.md#how-a-search-is-asked). Where a query cannot identify individual occurrences in an unindexed file, the builder accounts for the file in the reading. The builder judges whether it needs a change under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback).

#### Coverage of Research's Matches

For each goal the script holds each place an evidence search gave, as its report recorded it, to a judgment, outside the design. It holds to one too each place within [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) that referred to a changing area when that area was read. It runs each search again to show the builder what is new. A match first appearing since the search was made, and a reference written since the area was read, owe no reading. The script names each, and the builder judges what it means under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research). A changed file, goal, frame or record makes no finished answer due. A navigation lookup supplies no evidence or coverage and requires no verdict. Check that its request can be repeated at hand-back and take-up under [`§ What the Design Script Checks § Reading a Search § Whether a Search Is Run`](#whether-a-search-is-run).

Check every assigned comparison and discovery against its inputs across all shares. Check references under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#question-for-reading). Derive the current obligations under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#interrupted-question). Report each missing, repeated or misattributed return. Where the evidence of an answer is lost, tell the builder and let the answer stand. Keep unrelated verified answers available.

A share's results are read from its own report, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § Shared Research`](/specs/methodology/design-workflow/design-refactor-refine.md#shared-research) has shares report, even where another share gives the judgments. The take-up keeps of each answer what [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict) has it keep.

As the research is read together:
- evidence from working files is read within the bounds its Search recorded;
- the search facts each answer rests on were checked as its report was taken up, and are not held to the files as they now stand;
- a missing request or an uncertain input leaves a gap;
- a search that ran when its report was taken up and cannot run now leaves none, and the builder is told of it;
- a place that no Spec of Record address can name passes, since nothing can refer to it. A place that never stood is refused. One removed since it was read is told as removed;
- a match lost since its search ends no answer, and its place still owes a first reading while it stands;
- a new match may already have a judgment that covers it;
- a share with an empty result and no verdict still has its searches run again;
- a report in an older form is read as [`§ What the Design Script Checks § A Logged Report`](#a-logged-report) has one read;
- where a request in such a report lacks proof for reuse, current evidence is obtained without changing an approved record.

Check the availability of each search result before using it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Request present?, Inputs certain?, Run succeeded? \
**Default Output:** false

| Request present? | Inputs certain? | Run succeeded? | Search usable? |
|---|---|---|---|
| true | true | true | true |

An unusable search leaves a gap, unless it ran when its report was taken up. Then the places its report recorded stand in its stead, and the script tells the builder. The builder takes the gaps in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It keeps the original report, and resolves only the gaps in current work.

#### The Results Kept at Approval

At the plan's approval, the script saves the verified results of the research's Searches in the design's temporary folder, under `research/{version}.json`. It saves each result by its original report and its Search's key. The approval receipt also identifies the protected research basis and each report's saved inputs. Inspection of an approval reads the saved results and verifies those inputs. Corrupt or missing records cannot establish an approved answer. A missing or changed original report leaves a gap. A derived inspection view may be rebuilt. Neither the places the original report records nor a search of the applied files ever stands in for the saved results.

### What a Run Exits With

A run of the design script exits with 0 only where it did what was asked and found no problem to report. Any other run exits with a status above 0 and prints the reason. A run that refuses or cannot do its work is one of those. So a caller can gate its work on whether the status is 0, and takes nothing more from it. A candidate is no problem, and neither is what an action only shows. A run given several actions exits with the highest status among them.
