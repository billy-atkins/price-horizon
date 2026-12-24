## What the Design Script Checks

The design script checks of a report what it works out from the files, and nothing of what a record must cover beyond it. An item in this section that names its own moment is asked then. Every other item is asked of a part only while the hand that wrote the part holds the report, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#which-action-checks-a-part) has each part checked.

### Of Every Report

Of every report, the design script checks that:
- it holds the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives;
- it holds the layout [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks) tests;
- each key it cites names a record of a report of the design's current major version, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has a design held to its reports, or a record of a report its own Earlier Reports names;
- each Lands On names a Cause or a Settlement, a Finding's as it is handed back and a Settlement's as it is settled;
- each Finding is settled by one Settlement alone;
- each Settlement's Carried By, but `none`, names a step the design holds;
- each Finding whose Verdict is a mark names what it bears on, as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) requires;
- each Search is held as [`§ What the Design Script Checks § Reading a Search`](#reading-a-search) has it held.

### Of the Goal and Frame Evidence

Where [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires judgments of the goals and the frame, the script checks that:
- each item judged has a distinct Name;
- each judgment holds every field its record requires, as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) and [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) give them;
- each failed answer names a design flaw as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) has an answer name one, the finding of a failed goal naming the goal in its Affected Goals;
- the finding of a failed frame judgment identifies the part as [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment) has it identified;
- a review that stops at the structure holds a marked Finding that identifies a failed check of the plan's structure, a step Objective or a Frame Outcome.

Whether the evidence supports an answer takes a reader. So does whether a reason weighs an alternative, and whether the findings explain a stop as [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) has them explain it. A report written before its form owed the evidence establishes no directional judgment of the frame.

#### Which Comparison Is Available

The script compares each set the current design can supply with the review's Names and complete Descriptions. Which comparison is available is decided by the questions:
- **Same major version?** Whether the review read the design's current major version.
- **The goals changed since?** Whether a set of steers has changed the goals since the version the review read. A change of goals can rebuild their frame, so it reaches both comparisons.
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

The design script finds each item of a Finding's Quoted Words ([`specs/methodology/working-files/checks-report/finding.md § Report Evidence`](/specs/methodology/working-files/checks-report/finding.md#report-evidence)) at one of the Places beside it. It asks this of a cold agent's report, as the report is handed back and as it is taken up:
- **The files it reads.** It reads a place in the versions [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) gives, a place in the design document among them.
- **What counts as the same words.** The words match character for character, any run of white space read as one space. So a quotation running over a line's end is found.
- **A directory.** It holds no words, so a quotation beside a directory alone is refused. Its Places name the file.
- **A design that has moved on.** No earlier version of a design document is kept. So evidence citing the design is not asked for its words once the design's Version is past the version the report read.
- **A report cut short.** It is asked for none, since it binds nothing.

Whether the words support the finding takes a reader. The builder's own reports are not asked, since their fixes may already have changed what they quote.

### Of a Report Holding Read Assessments

Of a report holding Read Assessments, the design script checks that:
- each place its Reads holds lies within the Area of one of its Read Assessments, as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has one place cover another, so each report is held to the places it was given to read;
- each directly assigned place outside the design has one verdict for each goal assigned to it, and no verdict lies outside the assignment, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has one recorded;
- each Goal Verdict replacing an eligible verdict for the same exact Area and goal holds its Assessed Again For, naming a cause that postdates the earlier verdict for that pair;
- no Goal Verdict that replaces none names a cause.

[`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands) says what may be a cause. A cause counts against an earlier report only where that report could not have weighed it:
- **A set of steers.** It counts where its `steer` entry stands after the earlier report's entry, or where its version is past the version the earlier report read.
- **A finding.** It counts where it is a finding of a report the earlier report's Earlier Reports does not name. It is read from the report it names. That report is one a check's entry of the design's current major version names, or the report of the round being settled. The round's report stands handed back in the design's folder while its entry waits, so no entry names it yet.

### The Research Read Together

The script combines the reports that bind the design ([`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record)), and checks the union for gaps ([`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)). Whenever it checks the union, it checks the searches for every goal too. It checks the union:
- as the report of the builder's first check after the research is taken in is validated, a handed-off judgment's aside, so a gap is found before a round reads the frame;
- in the validation review of a design not yet approved, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Research]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it;
- for research taken in after the plan's last approval, as the report of the round whose settling took that research in is validated.

### Which Searches Count Toward a Goal

Each goal the design holds is searched over the sweep's bound by terms, and asked over it by meaning, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has each goal searched. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives the bound.

**A Search that counts.** A Search counts toward a goal where:
- its Goals name the goal;
- its Kind is `terms` or `meaning`;
- its Target is `current-operative-files`, or `committed-operative-files` with no Commit, a Target logged under an earlier name read as [`specs/methodology/working-files/checks-report/search.md § Search § Earlier Names of a Target`](/specs/methodology/working-files/checks-report/search.md#earlier-names-of-a-target) reads it.

No other Search counts toward a goal, a Search logged before a Search held a Kind among them.

**What a Search has searched.** A Search by terms gives every place, so it has searched every file it was asked over. A Search by meaning gives a part of a ranking, so it has searched only the files its Places hold, however few. It is still asked over every file of the bound, so that each is ranked, and the goal's Searches by terms search every such file.

**The files they cover.** The Searches of each of those Kinds counting toward a goal are narrowed to paths that together leave no file of the bound out. A Search narrowed to no path was asked over every file. The files are the operative files as the scope names them at the check, whenever a Search was logged. So a design in flight whose Searches were narrowed by path owes Searches of each file its bound has gained since. They are the files the last commit holds, or the files standing where the project is under no version control. So a file an apply has written and not committed is asked of none of them. The check runs no Search.

**The user's choice of the application.** The script takes the user to have chosen research of the application where a canon design's Impact on the Application Specs cites a steer whose Changes holds `application research`. [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) has the choice recorded so. [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it cited so.

### Of a Self-Review

Of a self-review, the design script checks:
- the Traces owed under [`§ What the Design Script Checks § Trace Obligations at Review Time`](#trace-obligations-at-review-time);
- each Builder Check [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) requires of it, its Places Checked covering each item it is required for;
- that a self-review following a round's change covers, in its Reads, each place a Miss of the phase names;
- its Script Output, written by `--stamp-settled-report`.

Of a self-review over applied work, it checks too:
- a Delivery Record naming a place for each goal, step Objective and Frame Outcome, where [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has them written;
- its inventory and evidence against the assigned units, before any test runs, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks) has it;
- the results of each affected case, once the semantic checks pass, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/skills/authoring-a-skill.md#script-checks) has them established and written.

### Of a Round's Settlement

Of a round's settlement, the design script checks that:
- its Earlier Reports list each report of the phase's record before the round;
- the builder read the evidence of each Finding whose Verdict is a mark, each place of that evidence covered by the round's Settling Reads, or by the Area of a Read Assessment in the report of a handed-off judgment the design's log names;
- each Cause holds its Misses, its Proposed Change and its Outcome where [`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause) requires them;
- each Proposed Change that is a tactical fix cites a Search, and its Places cover each place found by the Searches [`§ What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](#a-tactical-fixs-searches) requires.

### Of Each Settlement

Of each Settlement, the design script checks what [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) requires of it:
- its Justifying Goals and its Justifying Rules stand as its Required By names them, and each goal is one the design holds;
- its Fix Authority, its User Decision, its Sift and its Kept As stand where the Required column of a Settlement's fields calls for them, and nowhere else;
- each kept Sift names in its Kept As, for each Finding it settles, a record of the design's Kept Observations whose Source names that Finding;
- each departure from a finding it settles, in Verdict, in Lies In or in Lands On, holds its Departure Reason;
- its Confirmed By, where it settles a design flaw as another verdict on the builder's authority or drops it, names a research report that a `handed-off-judgment` entry of the design's log names.

**A fix the user approves.** Its User Decision is `approved under its goal` only where its Required By names the goals, and `fix approved` only where its Required By names none. That holds at whatever order the fix stands. So each fix approved as it is settled records whether a goal of the design requires it.

#### When a Report Shows the Call the User's

A Settlement holding a Fix Authority holds the user's where the report or its entry shows that [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives the user the call. The report or its entry shows it where:
- the report is the builder's triage of an audit, its entry's kind `audit-triaged` or a historical audit triage kind under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry);
- the Settlement's Verdict is a design flaw, set aside or not caused;
- the Settlement's Verdict is a review observation that departs from its writer's mark, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has it;
- the Verdict of a finding it settles is a review observation, set aside or not caused;
- the Verdict of a finding it settles is a design flaw, and its Confirmed By names no research report confirming another verdict;
- its Lies In, or the Lies In of a finding it settles, is `the design plan` or `handed on`;
- its Order is tertiary, or a change settling its findings reaches a tertiary place;
- a change settling its findings is made, its Places or its Cause's Proposed Change recording it, and its Required By is nothing.

### The Order a Lineage Gives

The design script works out the order each Settlement and each Changed Place should state:
- **A Settlement's Order.** It is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](/specs/methodology/design-workflow/design-refactor-refine.md#a-findings-order) gives. The script reads the lineage from the Settlement's own Lands On and from the Lands On of each finding it settles, and takes the deeper. A Lands On names a fix, which is a Cause's Proposed Change or a Settlement's Places. The fix's order is read from the Settlements naming that Cause, or from the Settlement holding those Places.
- **A Changed Place's Order.** It is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage § A Changed Place's Order`](/specs/methodology/design-workflow/design-refactor-refine.md#a-changed-places-order) gives. The script reads it from the place's Settles and Follows, as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has them held. Each finding Settles names is one its change settles. Each place Follows names is one of its own change.

### A Logged Report

A report whose entry the log holds is read under the field names it was written with:
- A Weighs Again is read as a Lands On.
- A Reading with no Design Version is read as one of an unknown version.
- A Search with no Snapshot is asked for none.
- A Search with no Goals, outside a report of research, is asked for none.
- A field none of the report's Settlements holds is asked of none of them. So where none holds an Order, each earlier change the report records is read as primary. Where none holds a Required By, a Departure Reason or a Confirmed By, nothing is refused for its absence.

A report not yet logged whose stamp is current was found whole under the form it was written with. So it is read as a logged report is wherever it lacks a field declared since: a Finding's Audit Findings, or a Builder Check's Construct.

#### A Search Holding a Pattern

A Search logged with a Pattern was made before a Search held a Kind. The design script runs its expression by its own reading, `^` and `$` matching where a file's text starts and ends. It runs it over the ground such a Search had then:
- the operative files of each scope a design may declare ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)) whose readers read a file or a directory the What of the design's steps names, a file outside the scope read as one of `other`'s;
- a canon design's own Scope, whatever its steps' What names;
- the code, where `application-specs` is among those scopes;
- the files of each sub-scope the `Search Sub-scopes` field of the design frame's Scope names, where `canon-specs` is among those scopes;
- the design document, but for a Search in a report of research.

The ground holds no fixture file, since a fixture file is read only where a reader names the fixture files ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)). An earlier rule of the sweep had a canon design's frame hold `Search Sub-scopes`, and the field is read for this ground alone. A frame's Scope reading `Not yet stated.` with that field alone after it is read as not yet stated.

### What No Check Decides

Each of these is a judgment. A check reads only that it is present and what the keys it cites name. The next review and the user read the judgment itself:
- when a place was read;
- which facts' homes a pass or a self-review sought, and whether a search was the one a fact needed;
- whether a finding bears on the parts it names, and lands on the change its lineage names;
- what a Builder Check found;
- whether a cause or a verdict is right, and whether a Read Assessment's Impact is;
- whether the goals and rules a Settlement names justify its findings as its Assessment says;
- whether a Settlement's account of what became of its findings is true, and whether a fix it records was made;
- whether a change settles less than a finding's Possible Fix reaches;
- whether a fix needs a call of the user's that no field of the report shows;
- which findings in text the rework replaces a send-back carries;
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
- **A baseline commit?** Whether a commit stands to compare the applied work with. Without one, the changed lines are unknown, so the selection is partial. The files are then those [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) gives the design's changes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reading, A baseline commit? \
**Input Values:**
  - Reading: "the proposal", "the steps", "the applied work, in the apply's first self-review", "the applied work, in a pass proving the fixes"

| Reading | A baseline commit? | Selected |
|---|---|---|
| "the proposal" | - | none |
| "the steps" | - | each Decision Table and State Machine the steps' What names, with the Outcome its Trace requires |
| "the applied work, in the apply's first self-review" | true | each Decision Table and State Machine in a changed section, with every path of it |
| "the applied work, in the apply's first self-review" | false | each Decision Table and State Machine a construct-choice judgment identifies as changed, with every path its current text gives |
| "the applied work, in a pass proving the fixes" | true | each Decision Table and State Machine in a changed section that the pass's Reads cover, with every path of it |
| "the applied work, in a pass proving the fixes" | false | each Decision Table and State Machine a construct-choice judgment identifies as changed that the pass's Reads cover, with every path its current text gives |

[`specs/methodology/working-files/checks-report/trace.md § Trace Path`](/specs/methodology/working-files/checks-report/trace.md#trace-path) says how a path is named.

#### The Selection a Report Keeps

Validation records the selection the check used at the start of the report's own Script Output. It identifies the review, its phase, the constructs at their headings and the paths owed. A complete selection that is empty establishes that the review owed none. A partial selection that is empty leaves the obligations unknown. The stamp covers that output ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)).

On a recheck, the selection supplies the expected mechanisms and paths, whatever the builder's Traces hold. A malformed selection is reported.

A report written before the selection was kept may hold construct-choice Builder Checks over applied work. Each establishes the mechanism its Construct names at each section it cites, within the review's scope. It establishes no path of any mechanism. A check whose Construct is `none`, and one written before the field, establishes nothing.

### Reading a Search

The design script checks a Search with its own report, and checks research again as the research binding the design is read together.

#### Whether a Search Is Run

Whether the script runs a Search, and what it holds the Search to, is decided by the questions:
- **Read as.** Whose Search it is, and at which check. The builder's own Searches include the ones it adds after a cold reviewer's in the reviewer's report.
- **Its Kind Gives.** Whether the search gives every place or a part of a ranking, as [`specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search`](/specs/methodology/working-files/checks-report/search.md#kinds-of-search) has each kind give.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Read as, Its Kind Gives \
**Input Values:**
  - Read as: "the builder's own, at a check of the settled report", "a cold agent's outside research, at hand-back or take-up", "a cold agent's in research, at hand-back or take-up", "a cold agent's, at a check after the take-up", "a navigation lookup, as research is read together", "an evidence search, as research is read together"
  - Its Kind Gives: "every place", "a part of a ranking"

| Read as | Its Kind Gives | The Search is run | Held to |
|---|---|---|---|
| "the builder's own, at a check of the settled report", "a cold agent's outside research, at hand-back or take-up" | "every place" | as asked | its Places cover each place the run gives |
| "the builder's own, at a check of the settled report", "a cold agent's outside research, at hand-back or take-up" | "a part of a ranking" | not run | its record's form |
| "a cold agent's in research, at hand-back or take-up" | "every place" | as asked | the request is valid, and its Places are the complete result, an empty one included |
| "a cold agent's in research, at hand-back or take-up" | "a part of a ranking" | as asked, with its Requested Window | its Ranking Part and its Places, in order, are the positions the run returned, a short or an empty result included |
| "a cold agent's, at a check after the take-up" | - | not run | the fingerprint [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has a part held to once its report is taken up |
| "a navigation lookup, as research is read together" | - | not run | nothing, and it gives no evidence and no coverage |
| "an evidence search, as research is read together" | - | as asked, or a verified current result is used again | each current match has coverage, and each answer that rests on the search still stands |

No later cycle runs a Search of a report other than research's. A search narrowed to some paths cannot show that it found every place outside them.

**The question a Search asks.** A Search the search itself refuses refuses the report. A Search of research must also ask something. Its term or passage yields a word, its citation resolves, and each path it is narrowed to holds a file of its Target. Outside research, a Search that asks nothing gives no place.

**Whether it asked for exact.** Each Search by terms holds the Exact that [`specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact`](/specs/methodology/working-files/checks-report/search.md#who-asks-for-exact) gives a search of its kind. A Search is a round's tactical fix's where a tactical fix's Proposed Change names it, or where it is the Search of the fixture files standing beside one so named. It is research's where it stands in a report of research. Otherwise it is the builder's, a reviewer's or another cold agent's own.

#### How a Search Is Run Again

A run asks what the Search asked, and nothing wider. It keeps the Search's Query, Exact, Target, Commit and paths. A ranked request keeps its original start and count, even where it gave fewer places. The script never infers a request's size from the places it returned.

A verified equivalent result can stand for a run only where the request and all its inputs still agree, the index and the ranking behavior across targets among them. A Snapshot alone proves neither.

A run holds the record to the files as it reads them, whatever Snapshot the Search holds. Where it gives a place outside the Search's Places, the report is refused until the search is made again and recorded. A run says nothing of whether a fix reached the places the record lists.

#### The Files a Run Reads

A run reads the files the Search's Target names, as they stand at the run. So it reaches each file the scope has gained since the Search was logged. A Target logged under an earlier name is first read as [`specs/methodology/working-files/checks-report/search.md § Search § Earlier Names of a Target`](/specs/methodology/working-files/checks-report/search.md#earlier-names-of-a-target) reads it:

**Reference Key:** The Search Asks \
**Required:** The Run Reads

| The Search Asks | The Run Reads |
|---|---|
| the files as they stand | the files the design works from, as every reading of the files as they stand is made. The design's own work in flight is among them once it applies. The run reads the last commit instead wherever [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has such a reading take it |
| a commit's files, naming no commit | the last commit as it stands at the run, whatever state the design is in. While a design applies, that commit holds the files before the design's work |
| a commit's files, naming a commit | that commit, always |
| the working files | the working files the Search names, as they stand |

No run over a commit's files gives a design's own uncommitted writing. The searches each later check makes afresh find that writing.

No check refuses a Search for the Target it names, since nothing the design script reads shows that a design's own changes are kept. So a Search of the files as they stand, made while a design's changes are kept, is read as any Search of that Target is.

#### A Tactical Fix's Searches

A tactical fix's Search is of a kind giving every place, never a search by meaning. It reads the files of Spec of Record's scope its defect can stand in. The Searches a tactical fix owes are decided by its report's answers to the questions:
- **Over applied work?** Whether the report lies over applied work. In any other report, a round's fix changes the design document alone.
- **A step's What names a fixture?** Whether the What of a step names a fixture file, or a directory holding one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Over applied work?, A step's What names a fixture?

| Over applied work? | A step's What names a fixture? | The Search the Fix Names | A Second Search Beside It |
|---|---|---|---|
| true | false | one of `current-operative-files`, narrowed to no path | none |
| true | true | one of `current-operative-files`, narrowed to no path | one asking the same of `current-fixture-files`, narrowed to no path |
| false | - | one of `working-files`, whose Narrowed To names the design document | none |

A tactical fix naming a Search of any other Target is refused. The fix's Places cover each place its Searches found, so a defect is fixed at every place it stands, a fixture file's among them. No Search reads a file within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) that lies outside Spec of Record's scope. The builder reads such a file for the defect itself.

#### Coverage of Research's Matches

Each place outside the design that an evidence search reaches, as recorded or as run again, requires assessment for each goal the search serves. When an area changes for a goal, each newly reached citer of that area is assessed for the same goal. That holds where the citer lies outside the design and within the bound [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives. A navigation lookup requires no verdict, but it must be one a run can make again. No ranked window establishes that every place was found.

Each research share reports its own results, even where another share gives the judgments. The take-up keeps of each answer what [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict) has it keep.

As the research is read together:
- evidence from working files is read within the bounds its Search recorded;
- the search facts each answer rests on are checked whether or not the search's current matches have coverage;
- a missing request, an uncertain input or a failed run leaves a gap;
- a match that is lost removes that route of discovery alone, and the current shares are checked beside the linked earlier shares before an answer's support is rejected;
- a new match may already have a judgment that covers it;
- a share with an empty result and no verdict still has its searches run again;
- a report in an older form is read under that form's own rules, and where a request in it lacks proof for reuse, current evidence is obtained without changing an approved record.

The builder keeps the original report, and resolves only the gaps in current work.

#### The Results Kept at Approval

At the plan's approval, the script saves the verified results in the design's temporary folder, under `research/{version}.json`, by original report and search key. The validation stamp covers them. An inspection after the approval reads the routes that stood at the approval from them. A missing or changed original leaves a gap. A derived inspection view may be rebuilt, but neither the original hits nor a search of the applied files ever stands in for those results.
