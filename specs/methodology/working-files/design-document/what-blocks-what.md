## What Blocks What

A design's Depends On Designs is the one record of what blocks what. It names each design the design naming it waits on, spawned or not. An application design names the canon design whose rule it follows. A spawned design is named in the Depends On Designs of the design it came from where that design cannot finish without it. A spawned design that can be worked before or after the design it came from is not named there.

The designs' Depends On Designs never lead back to one another. Each design of such a loop would wait on the others, so none could finish. No design's chain of Spawned By leads back to it either, since a design is spawned by one that stood before it. The design script's `--check-workstack` reports a loop of either kind.

A workstack is worked from the designs nothing blocks, back toward the design it began from. The design script's `--show-workstack` shows beside each design in a plans folder the count of its kept observations whose Triage is open ([`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)). It shows nothing beside a design holding none. It lists apart each design whose Status is no state, naming that Status, and never among the designs ready to work.

**What a name means.** A name in a design's Depends On Designs is read from the plans folders as they stand, each time it is read, and never from an event having reached the design naming it. The working files are plain files. The user may move or delete any design at any time, and nothing done as one design finishes can be counted on to reach every design naming it. A plans folder is a skill's plans directory, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Plans`](/specs/methodology/working-files/kinds-of-working-file.md#a-skills-plans) has one, and a design stands in it where its file sits directly in that directory. A design document standing anywhere else, in an `archive/` beneath a plans folder among them, is no design of the workstack: no action of the design script reads it as one, and none writes it. What a name means is decided by its answers to the questions:
- **Stands in a plans folder?** Whether a design of that name stands in a plans folder as the name is read.
- **The named design's Status.** The Status of the design so standing: a state of [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through), or, written as none of them or left out, no state.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stands in a plans folder?, The named design's Status

| Stands in a plans folder? | The named design's Status | The Name |
|---|---|---|
| true | "not-started", "in-progress", "approved", "applying" | names an unfinished design, which blocks the design naming it |
| true | "complete", "abandoned" | names a finished design, so the foundation of the design naming it has changed |
| true | not("not-started", "in-progress", "approved", "applying", "complete", "abandoned") | names an unfinished design whose Status is no state, which blocks the design naming it until its own builder brings the Status to a state |
| false | - | names a gone design, so the foundation of the design naming it has changed |

A gone design is one moved to an `archive/` or elsewhere, deleted, or never there under that name. A name that a complete or an abandoned design holds is that design's history: no check reports it, and nothing follows from it.

**A blocked design.** A blocked design may be worked to joint agreement on its goals and its frame, which shows how the designs fit together. It reaches that agreement by the proposal review's own work: the self-review, the validation, the independent review and its settlement ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design)). Then the design waits. Work past its framing begins only once its Depends On Designs names no unfinished design. A blocked design takes no step back. The user reshapes it by steers at its framing, or abandons it. A design is applied only once its Depends On Designs names none, so designs apply in dependency order.

The design script refuses a blocked design's work on steps, its plan approval and its application. It accepts the result of an attempt already under way and the user's decisions about the work. The builder takes each refusal in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The script's `--check-workstack` reports an approved or applying design naming an unfinished one.

A design past its framing may come to name an unfinished design. [`§ What Blocks What § Coming to Name an Unfinished Design`](#coming-to-name-an-unfinished-design) decides what its builder then does.

**A changed foundation.** A design whose Depends On Designs names a finished or gone design waits to be freed. A finished design's apply may have written the files it was framed against, or the design it waited on was dropped or is no longer there. Its builder frees it as [`§ What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed. `--show-workstack` shows the design as waiting to be freed. A named design that a design reassessment makes afresh, without its finishing, changes nothing in the design naming it. That design holds only its goals and its frame, and is reassessed as the named design finishes.

**One design written.** No action of the design script writes a design document other than the one it is run on. So a design's finishing writes nothing in the designs naming it, and no builder releases, moves back or otherwise writes a design it is not working.

**A finished design.** A design finishes as its Status enters complete or abandoned ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through)). As it finishes, its builder archives it by the design script's `--archive-design`. A complete design is archived once its changes are committed. In a project without version control, it is archived once it has ended without a commit. The action deletes the design's folder under `.ai/tmp/` whole, none of it archived. Then it moves the design document to the `archive/` beneath its plans folder, which keeps its record of what was decided and why. The document moves last, so an action cut short is finished by running it again. What it refuses is as [`§ What Blocks What § Whether a Design Is Archived`](#whether-a-design-is-archived) has it. The action does all of this, so no agent deletes a design's files by hand. No design reads a finished design for anything but its Status. An archived design stands in no plans folder, so every design naming it reads it as gone. `--show-workstack` lists each finished design not yet archived, to be archived. When a design is abandoned, each open design it spawned goes on as a design of its own, or is abandoned with it, as the user decides. A Spawned By naming a design since archived or deleted stays, as the spawned design's history.

The user chooses whether to archive each brief the design refers to, as [`§ What Blocks What § Briefs a Design Refers To`](#briefs-a-design-refers-to) has the choice asked. The design's own archiving waits on no such choice.

### Coming to Name an Unfinished Design

A design whose frame is agreed may come to name an unfinished design in its Depends On Designs. A design worked past its framing under the earlier dependency rules may name one already ([`§ What Blocks What § A Design Written Under the Earlier Rules`](#a-design-written-under-the-earlier-rules)). Either stops where its work stands and goes to waiting, unless its changes stand in the files and cannot be set aside. What its builder does first is decided by the answers to the questions:
- **The design's Status.** The Status of the design naming the unfinished one.
- **Can its changes be set aside?** Whether each change of the design standing in the files can be stashed, which only version control allows. True where none stands.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The design's Status, Can its changes be set aside? \
**Input Values:**
  - The design's Status: "in-progress", "approved", "applying"

| The design's Status | Can its changes be set aside? | The Builder First |
|---|---|---|
| "in-progress" | true | settles any round already handed back, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) routes the design |
| "approved" | true | moves the design back to in-progress, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) has it moved |
| "applying" | true | sends the design back, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it sent back, its changes kept as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) keeps a send-back's |
| - | false | names no unfinished design. What becomes of the change it needs is as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has it |

### Whether a Design Is Archived

`--archive-design` archives one finished design, as [`§ What Blocks What`](#what-blocks-what) has a finished design archived. It checks the design before changing either folder. Whether it archives the design is decided by the answers to the questions:
- **In a plans folder?** Whether the design stands in a plans folder.
- **Finished?** Whether the design's Status is complete or abandoned.
- **Activity unresolved?** Whether an activity check reports a gap or a validation attempt remains pending ([`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks)).
- **Its name archived?** Whether an archived design already holds the design's name.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** In a plans folder?, Finished?, Activity unresolved?, Its name archived? \
**Why:** A design may meet more than one reason at once, one standing in an archive unfinished among them, and the action gives the first reason it checks, the rows' order its one home. Written Unique, each row would hold the reasons above it as conditions too, so a change to the order of the checks would rewrite each row it moves past.

| In a plans folder? | Finished? | Activity unresolved? | Its name archived? | `--archive-design` |
|---|---|---|---|---|
| false | - | - | - | refuses it, as standing in no plans folder |
| - | false | - | - | refuses it, as not yet finished |
| - | - | true | - | refuses it until the activity gaps and pending validation attempts are resolved |
| - | - | - | true | refuses it, as an archived design already holds its name |
| - | - | - | - | archives it |

Where it refuses, it moves and deletes nothing.

### Briefs a Design Refers To

The builder decides what to do about each distinct brief the design refers to. It takes in each script result and the user's answer as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. What is due next is decided by its answers to the questions:
- **Complete?** Whether the design finished as complete.
- **Active match?** Whether the lookup in [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs`](/specs/methodology/working-files/kinds-of-working-file.md#briefs) returned a `Selection`.
- **Choice.** Whether the user has yet to be asked, chose to archive this brief or gave no such approval, an ask left unanswered among them. The builder may ask about several briefs together.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Complete?, Active match?, Choice \
**Input Values:**
  - Choice: "unasked", "archive", "no approval"

| Complete? | Active match? | Choice | Due |
|---|---|---|---|
| false | - | - | nothing, the lookup skipped and the brief left alone |
| true | false | - | nothing |
| true | true | "unasked" | the user asked once whether to archive this brief |
| true | true | "no approval" | nothing, the brief left in place |
| true | true | "archive" | the brief archived |

The builder archives a brief by `--archive-brief ./NAME SELECTION` on the shared design script, passing the filename and the `Selection` from the lookup. The script checks the selected file again. It refuses a changed match or an occupied destination, and leaves the files in place. The builder reports a refusal to the user. An accepted move takes the brief to `.ai/plans/briefs/archive/` under its original name, where earlier references still work.

### Freeing a Design

A design is freed by an act made on that design alone, as its builder next works it. The freeing comes before any other act on the design, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) has it come first. Recording a kept observation's triage is no act of the design's work, so it waits on no freeing. Until the design is freed, `--log-entry` accepts only an `observation-triaged` entry. Where the log holds no `history-started` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)), the script appends one before the triage's entry.

The design script's `--check-design-names` shows what a freeing would act on, and writes nothing. It reports each of the design's own names that is finished and each that is gone, so a misspelled name is seen before anything is written. It also reports the design's own Status where that is no state, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) has a Status be none. The builder takes in both the report and any correction from the user as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. If the Status is invalid, wait for the user to identify the intended state. The builder writes that state before freeing the design.

The design script's `--free-design` frees the design. What the freeing writes is decided by its answers to the questions:
- **The design's Status.** The Status of the design being freed, as it is freed.
- **Goals agreed?** The fact [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: goals agreed?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) records, read for the design's current major version.
- **History started?** Whether the design's log holds a `history-started` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - goals agreed?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: goals agreed?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)

**Conditions:** The design's Status, goals agreed?, History started? \
**Input Values:**
  - The design's Status: "not-started", "in-progress", "approved", "applying", "complete", "abandoned"

| The design's Status | goals agreed? | History started? | The Freeing |
|---|---|---|---|
| "complete", "abandoned" | - | - | writes nothing |
| "not-started", "in-progress", "approved", "applying" | false | true | removes each name of a finished or gone design from the design's Depends On Designs, and appends the `dependencies-cleared` entry naming them |
| "not-started", "in-progress", "approved", "applying" | false | false | removes each name of a finished or gone design from the design's Depends On Designs, and appends no entry |
| "not-started", "in-progress" | true | - | removes each name of a finished or gone design from the design's Depends On Designs, and appends the `design-reassessment` entry |
| "approved", "applying" | true | - | removes each name of a finished or gone design from the design's Depends On Designs, and appends the `design-reassessment` entry. It moves the design's Status as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) has a freed design moved, and appends the `entered` entry of that move |

A design freed with its goals agreed is reassessed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment) has a design reassessment made for a changed foundation. Its `design-reassessment` entry holds as its Cause each design it was freed from ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). The entry starts a major version ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). An applying design so freed has its apply end as a send-back ends. Its uncommitted changes are kept as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) keeps a send-back's. A design freed before its goals are agreed takes no major version, and its work goes on from its Purpose.

### A Design Written Under the Earlier Rules

Designs written under the earlier dependency rules stand in the plans folders. Those rules differed from the ones in force:
- A frame's Scope could hold a Reliance, a record of what the design relied on from another design.
- As a design finished, its name was removed from the Depends On Designs of each design relying on it. Each such design was marked to be revised, and its log took an `entered` entry for the move.
- A design could be worked past its framing while its Depends On Designs named an unfinished design.

Nothing writes such a design before its own builder next works it, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) has a working file brought to the form in force. The builder takes in each report naming the design as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

The earlier rules may have left a design in several states at once. Each state is read by itself. What reports a state, and how the state is read, is decided by the answer to the question:
- **State the earlier rules left.** The state read, one of those the Input Values name.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** State the earlier rules left \
**Input Values:**
  - State the earlier rules left: "a Reliance in its frame's Scope", "approved or applying while naming an unfinished design", "steps drafted or reviewed while naming an unfinished design", "an entry logged for a dependency's finishing or its move back"

| State the earlier rules left | Reported By | Reading |
|---|---|---|
| "a Reliance in its frame's Scope" | `--check-design-form`, naming each design a Reliance names that its Depends On Designs does not | its builder writes each design a Reliance names into its Depends On Designs where it is not there, and removes the Reliances |
| "approved or applying while naming an unfinished design" | `--check-workstack` | its builder takes it back as [`§ What Blocks What § Coming to Name an Unfinished Design`](#coming-to-name-an-unfinished-design) has it taken back |
| "steps drafted or reviewed while naming an unfinished design" | no check | nothing is wrong with it as it stands. It is a blocked design, and waits as [`§ What Blocks What`](#what-blocks-what) has one wait |
| "an entry logged for a dependency's finishing or its move back" | no check | the entry stands as it was written, read under the values it was written with, and the design script appends no such entry |

A design brought to the form in force is read as [`§ What Blocks What`](#what-blocks-what) has any design read. Its builder may have written a finished design's name back from a Reliance. The design is then freed as [`§ What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed.
