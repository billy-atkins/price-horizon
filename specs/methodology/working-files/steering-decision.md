## Steering Decision

A design's Steering Decisions record only the user's steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), such as new scope or a design flaw's fix. A steer differs from the user's direction about how the work proceeds, from the user's feedback on the applied result and from a decision about other work, as [`§ Steering Decision § Telling a Steer Apart`](#telling-a-steer-apart) tells them apart.

**A go-ahead to take in findings.** The builder takes the user's answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Whether the go-ahead is a steer or direction is decided as [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit`](#steer-direction-feedback-other-work-or-the-users-edit) decides it for any answer.

A design's steering decisions sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Steering Decisions \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a short name for what was decided |
| Prompted By | false | true | | text | what the steer answered: a question, proposal or account the builder gave, with the options it offered where it offered any, a review's finding named by its ID, or the user's own initiative |
| Type | false | true | | "agreement", "directive" | an agreement or a directive, as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has it |
| Steer | false | true | | text | the user's own words, quoted |
| Decision | false | true | | text | the essence of what the steer decided, in a sentence or two |
| Changes | false | where a `steer` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)) names it | | "the goals", "the Scope", "the Assessed Areas", "the Approach", "the Frame Outcomes", "the steps", "Out of Scope item", "application research", "none" | the parts whose decisions the steer changes, listed in descending rank as ordered here. For a change to the Purpose, judge continuity under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § When the Agreement Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#when-the-agreement-stands). A different intended benefit changes `the goals` even when their wording survives. A single value is a list of one. Use `none` when no decision changes. `Out of Scope item` is held where the steer approves an item of the design's Out of Scope as it is written. `application research` is held where the steer is the user's choice to research the application in a canon design, which the design's Impact on the Application Specs refers to ([`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds)). That value names no part of its own. It is held only beside `the Assessed Areas`, the part the research changes. It ranks with that part |

### When a Steer Is Recorded

The builder takes each steer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It records each steer once. The record sits in the design's Steering Decisions. It is written as the user gives the steer. The steers the user gives form a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The builder follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) to gather, weigh and close the set. A set of steers changing the goals or the frame is confirmed with the user, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has it. A question the user leaves unanswered is asked again, never read as agreed. The request that opened the design is its Source, not a steer.

**The set's entry.** The set's one `steer` entry logs it as it closes, naming each of its Steering Decisions, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)'s kinds table has it appended. A steer whose set has not yet closed has no entry. It ends no round and leaves the design's version as it is ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)). Once the set closes, the design is rebuilt from it as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has a design rebuilt. So the design carries how it was formed and never lags a steer whose set has closed.

**What the reviews make of it.** Each steer is recorded as given, a steer choosing a name in code or the wording a step quotes as its outcome among them. The record tells the independent review that the user chose it. The reviews read it as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has them read. A steer that differs from another choice only by preference stands. For a steer that breaks a rule, the review raises a finding, written as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has one written. At settling, the builder takes the finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It finds the steers behind the parts the finding names, and revisits each as [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) has it.

**The record is history.** What a steer decided may be revised, by a later steer of the user's or by the builder as [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) allows. Either way, the steer's record stays as it was given. A later steer revising an earlier one is recorded after it. Its Decision says which steer it revises. The design follows the later steer. So the records, read in order, show how the design was shaped.

### A Steer's Type

A steer is an agreement where the user only agrees to one of the options the builder framed, a literal selection. Every other steer is a directive, whatever its form, such as emphasis, a negative remark, a nudge or a strong direction for the design.

An agreement takes up the builder's own framing. A directive originates with the user. So the builder's triage, its recommendations, its revisions and its design reassessments answer to the directives. Under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment), a local correction remains bound by the agreement. A rebuild answers to directives and seeks fresh agreement without treating the earlier agreement as binding. Reviews check the directives and the current agreement. Superseded agreements explain how the design came to be.

A steer's type takes no call from the user. Every call [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives the user stays the user's, whatever steer stands behind the part it changes.

An older design's steers may hold the types `selection` and `perspective`. A `selection` is read as an agreement. A `perspective` as a directive. Those steers are brought to the current names as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) has a working file brought to the form in force.

### Telling a Steer Apart

#### Steer, Direction, Feedback, Other Work or the User's Edit

The builder takes in what the user says as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before it decides which kind of answer it is. An answer carrying more than one kind is taken a part at a time. Which kind a part is, where it is recorded and what it tells a reviewer are decided by the questions:
- **The user's own edit?** Whether the part tells of an edit the user made to a file.
- **About other work?** Whether it decides something about work other than the design being worked.
- **Decides what the design is?** Whether it settles a part of the design, its goals, its frame or a step's outcome among them. The user's own request for a design fix or a step fix does, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells each, before the apply and after it. A go-ahead to a design fix or a step fix does too. A go-ahead for a round's step fix before application is an exception. The rounds revise the design plan there as the builder's work, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) has it. A tactical fix ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) never does.
- **Changes the applied result?** Whether it asks for a change to the applied result. A go-ahead to a check's findings is not such a request.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The user's own edit?, About other work?, Decides what the design is?, Changes the applied result? \
**Annotations:** Sounds Like

| The user's own edit? | About other work? | Decides what the design is? | Changes the applied result? | Kind | Recorded | Tells a Reviewer | Sounds Like |
|---|---|---|---|---|---|---|---|
| false | false | true | - | a steer | in Steering Decisions, its Steer quoting every part of the user's words that decides the design | how the design was formed | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recording a steering decision`](#example-of-recording-a-steering-decision). |
| false | false | false | false | direction about the work | not as a steer. Where the record needs it, it is an entry of the design's log ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)) or the Status field. | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing workflow direction`](#example-of-recognizing-workflow-direction). |
| false | false | false | true | feedback on the applied result | not as a steer. The builder makes the change in place, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has a tactical fix made. The state of the apply that takes it in is as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing applied feedback`](#example-of-recognizing-applied-feedback). |
| false | true | - | - | a decision about other work | where [`§ Steering Decision § A Decision About Other Work`](#a-decision-about-other-work) has it recorded | nothing about the design being worked | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of placing a decision about future work`](#example-of-placing-a-decision-about-future-work). |
| true | - | - | - | the user's own edit | not as a steer. [`§ Steering Decision § Telling a Steer Apart § The User's Own Edit`](#the-users-own-edit) has it recorded | nothing about what the design is. The reviews read a change in its places as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) has it read | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing a user edit`](#example-of-recognizing-a-user-edit). |

##### Example of recording a steering decision

###### Example Introductions

**Records:**
  - **Name:** recording-a-steering-decision \
    **Purpose:** Example to follow \
    **Expected Behavior:** Quote the words that decide the design.

###### Specimen

"split the canon and application work", "count each review phase apart", "yes, take in the new scope we found", "call it Kind, not Type".

##### Example of recognizing workflow direction

###### Example Introductions

**Records:**
  - **Name:** recognizing-workflow-direction \
    **Purpose:** Example to follow \
    **Expected Behavior:** Record the authorized action in its workflow.

###### Specimen

"yes, fold in the tactical fixes", "rerun the validation review", "approved and apply", "the applied result is approved", "create the branch", "medium effort", "G1 to G6 are design flaws", "reassess" or "apply the standing plan" at the step back.

##### Example of recognizing applied feedback

###### Example Introductions

**Records:**
  - **Name:** recognizing-applied-feedback \
    **Purpose:** Example to follow \
    **Expected Behavior:** Treat wording feedback as a revision to the applied result.

###### Specimen

"that paragraph buries the rule", "say it in fewer words", "the example reads wrong".

##### Example of placing a decision about future work

###### Example Introductions

**Records:**
  - **Name:** placing-a-decision-about-future-work \
    **Purpose:** Example to follow \
    **Expected Behavior:** Record a decision with the work it concerns.

###### Specimen

"the implement-specs design should weigh renaming the workstack", "keep the billing service stateless when we design it".

##### Example of recognizing a user edit

###### Example Introductions

**Records:**
  - **Name:** recognizing-a-user-edit \
    **Purpose:** Example to follow \
    **Expected Behavior:** Confirm intent and record an intended edit.

###### Specimen

"I reworded that sentence in the README", "I fixed the typo in the brief myself".

#### The User's Own Edit

An edit the user makes may be accidental. The builder asks the user whether it was intended, and takes the answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. An intended edit is logged as a `user-edit` entry naming its places ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). An edit within the design belongs to its changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). It is checked as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: user edit]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it. What becomes of the edit, and which reading checks it, is decided by the questions:
- **Intended?** Whether the user confirms the edit was intended.
- **Before the writing's self-review?** Whether the edit was made while the builder was writing, or while the design is sent back.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Intended?, Before the writing's self-review?

| Intended? | Before the writing's self-review? | The Edit | Checked In |
|---|---|---|---|
| false | - | reverted | none |
| true | true | kept as it stands | the writing's self-review |
| true | false | kept as it stands | the pass at proving the fixes, to which [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) sends work that moved on since the last reading |

### A Decision About Other Work

Take in the decision under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). A decision about other work is recorded where that work is held. So whoever takes the work up finds the decision in the files rather than in one agent's memory. A decision about more than one design is recorded in each. Where it is recorded is decided by the questions:
- **The open design.** The Status of the design holding the work, or "none" where no design holds it or only a complete or abandoned one does.
- **A follow-up?** Whether a follow-up holds the work.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The open design, A follow-up? \
**Input Values:**
  - The open design: "not-started", "in-progress", "approved", "directed", "applying", "none"

| The open design | A follow-up? | The Decision |
|---|---|---|
| "not-started", "in-progress" | - | that design's steer, applied when the design is worked |
| "approved", "directed", "applying" | - | the user's to place, as [`§ Steering Decision § A Decision About Other Work § Work an Approved or Applying Design Holds`](#work-an-approved-or-applying-design-holds) has it |
| "none" | true | in the follow-up's body ([`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)), and a steer of the design that takes the follow-up up |
| "none" | false | the user's to place, as [`§ Steering Decision § A Decision About Other Work § Work Nothing Open Holds`](#work-nothing-open-holds) has it |

#### Work an Approved or Applying Design Holds

The builder asks the user whether to reopen the design for the decision, and takes the answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. When the document is frozen, reopening for a different decision means starting distinct work with its own authority. An ordinary applying design is reopened only by a steer, which sends it back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). Where the user leaves the design closed, the builder asks whether to keep the decision for later. What becomes of the decision is decided by the user's answers to the questions:
- **Reopened?** Whether the user reopens the design for the decision.
- **Kept for later?** Whether the user keeps a decision the design is not reopened for.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reopened?, Kept for later?

| Reopened? | Kept for later? | The Decision |
|---|---|---|
| true | - | the reopened work's steer, kept apart from any frozen original |
| false | true | a follow-up |
| false | false | dropped |

#### Work Nothing Open Holds

The builder asks the user to choose between a not-started design recorded for the decision and a new follow-up, and takes the answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Where the decision is recorded is decided by the questions:
- **A design chosen?** Whether the user chooses the not-started design.
- **Asks for the work?** Whether the decision, in the user's words, asks for the new design's work to be done, rather than settling only how that work is to be done.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A design chosen?, Asks for the work?

| A design chosen? | Asks for the work? | The Decision |
|---|---|---|
| true | true | the new design's Source |
| true | false | the new design's steer |
| false | - | a new follow-up |

### Revisiting a Steer

A design's path is not straight. Working toward an elegant solution takes loops, detours and pivots, and a steer is part of what may need to move. While settling a round ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round)), the builder may find that a change fixing a cause would go against one or more steers. Those are the steers the cause presses on. The builder looks to revising the agreements among them first. What becomes of each is as [`§ Steering Decision § Revisiting a Steer § What Becomes of a Steer Pressed On`](#what-becomes-of-a-steer-pressed-on) decides.

The builder records its revision of an agreement in the Settlement or the change making it, referring to the agreement. The agreement's own record stays, as [`§ Steering Decision § When a Steer Is Recorded`](#when-a-steer-is-recorded) has it.

Where that decision leaves it to the user to keep, revise or replace what a steer decided, the builder brings the user the steer, the findings pressing on it and what revising it would change. Where the steer breaks a rule, the builder presents the conflict with a wording or a name that follows the rule. It takes the user's answer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

#### What Becomes of a Steer Pressed On

What becomes of what a steer decided, where a cause presses on the steer, is decided by the questions:
- **Breaks a principle?** Whether what the steer decided breaks a constitutional principle ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). No rule below the principles relaxes one, as [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) has it. So the user cannot keep what breaks one.
- **Breaks another rule?** Whether it breaks a rule below the principles.
- **Type.** The steer's Type, as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has it.
- **Serves the goals better?** Whether the change serves the design's goals better than what the steer decided.
- **Fixed without it?** Whether the cause is fixed while this steer stands, by the agreements the builder revises on its own call.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Breaks a principle?, Breaks another rule?, Type, Serves the goals better?, Fixed without it? \
**Input Values:**
  - Type: "agreement", "directive"

| Breaks a principle? | Breaks another rule? | Type | Serves the goals better? | Fixed without it? | What It Decided |
|---|---|---|---|---|---|
| true | - | - | - | - | the user's to replace |
| false | true | - | - | - | the user's to keep or to replace |
| false | false | "agreement" | true | - | revised by the builder, on its own call and with no stop for the user |
| false | false | "agreement" | false | true | stands |
| false | false | "agreement" | false | false | the user's to revise |
| false | false | "directive" | - | true | stands |
| false | false | "directive" | - | false | the user's to revise |
