## Steering Decision

A design's Steering Decisions record only the user's steers, the decisions a steering decision records ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), such as new scope or a design flaw's fix. A steer differs from the user's direction about how the work proceeds, from the user's feedback on the applied result and from a decision about other work, as [`§ Steering Decision § Telling a Steer Apart`](#telling-a-steer-apart) tells them apart.

**A go-ahead to take in findings.** It is a steer for the findings that change what the design is, and direction for the tactical fixes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). An answer carrying both is recorded for the part that decides the design.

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
| Changes | false | where a `steer` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)) names it | | "the goals", "the Scope", "the Assessed Areas", "the Approach", "the Frame Outcomes", "the steps", "Out of Scope item", "application research", "none" | a list, an item to each part of the design whose decision the steer changes, or `none` where it changes no decision, a single value a list of one. The parts rank from the highest in the order these values list them. `Out of Scope item` is held where the steer approves an item of the design's Out of Scope as it is written. `application research` is held where the steer is the user's choice to research the application in a canon design, which the design's Impact on the Application Specs cites ([`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds)). That value names no part of its own: it is held only beside `the Assessed Areas`, the part the research it chooses changes, and ranks with that part. The highest part the steers its set's entry names change shows where the design is rebuilt from |

### When a Steer Is Recorded

Each steer is recorded once, in the Steering Decisions, when it is given. The steers the user gives are gathered into a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), gathered, weighed and closed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has a set closed. The set's one `steer` entry logs it as it closes, naming each of its Steering Decisions, appended as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)'s kinds table has it. A steer recorded whose set has not yet closed has no entry, so it ends no round and raises nothing. The design is then rebuilt once, from the highest part the set's steers change, before its work goes on, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) has a change rebuild, so the design carries how it was formed and never lags a steer it records. A set of steers changing the goals or the frame is confirmed with the user, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has it. The steers of any other set are recorded as given, a steer choosing wording a step quotes as its outcome or a name in code among them. The record tells the adversarial review the user chose each. Where the steer differs from another choice only by preference, it stands. Where it breaks a rule, the review raises a finding on the part of the design carrying the steer's choice, naming that part and no steer ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)). At settling, the builder takes the finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It then finds the steers behind the parts a finding names, in the order [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) gives them. It presents the conflict to the user with a wording or a name that follows the rule, and the user chooses either. The record is history. A later steer revising what an earlier one decided is recorded after it, and its Decision says which steer it revises. The earlier one stays as it was given, and the design follows the later one, so the records, read in order, show how the design was shaped. The builder revises what an agreement decided as [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) has it revised. A question the user leaves unanswered is asked again, never read as agreed. The reviews read the steers as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has them read. The request that opened the design is its Source.

### A Steer's Type

A steer is an agreement where the user only agrees to one of the options the builder framed, a literal selection. Every other steer is a directive, whatever its form, such as emphasis, a negative remark, a nudge or a strong direction for the design. An agreement takes up the builder's own framing, while a directive originates with the user. So the builder's triage, its recommendations, its revisions and its design reassessments answer to the directives, never to an earlier agreement. The reviews hold the design to its directives, reading its agreements as how the design came to be. A steer's type takes no call from the user: every call [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives the user stays the user's, whatever steer stands behind the part it changes. A design whose steers hold the types selection and perspective, written before these, is read as holding agreements and directives. Its steers are brought to these names as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has a working file brought to the form in force.

### Telling a Steer Apart

#### Steer, Direction, Feedback, Other Work or the User's Edit

The builder takes in what the user says as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before it tells it apart. During an apply, or while the design is sent back with its changes kept, a steer, direction about the work, feedback on the applied result, a decision about other work and the user's own edit are each recorded by its row. What the user asks of the applied result is feedback where a tactical fix carries it out. Where the fix it asks for is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, it is a steer. The design then goes back to in-progress. An answer carrying more than one is taken a part at a time:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What the user decides \
**Annotations:** Sounds Like

| What the user decides | Recorded | Tells a reviewer | Sounds Like |
|---|---|---|---|
| A steer | in Steering Decisions, its Steer quoting every part of the user's words that decides the design, never only the last of them | how the design was formed | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recording a steering decision`](#example-of-recording-a-steering-decision). |
| Direction about the work | not as a steer; where the record needs it, as an entry of the design's log ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)), or in the Status field | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing workflow direction`](#example-of-recognizing-workflow-direction). |
| Feedback on the applied result | not as a steer; made by the builder in place, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has a tactical fix made, and taken in at proving the fixes, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing applied feedback`](#example-of-recognizing-applied-feedback). |
| A decision about other work | where that work is held | nothing about the design being worked | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of placing a decision about future work`](#example-of-placing-a-decision-about-future-work). |
| The user's own edit | not as a steer; the builder confirms with the user whether it was intended, since it may be accidental, and reverts an accidental edit; an intended one it takes in as it stands and logs as a `user-edit` entry naming its places ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)), one of the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)), checking it as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: user edit]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it, in the self-review that next reads it: the writing's self-review for an edit made while writing or while the design is sent back, and otherwise the pass at proving the fixes to which [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) sends the work wherever it moved on since the last reading | nothing about what the design is; the reviews read a change in its places as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) has it read | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing a user edit`](#example-of-recognizing-a-user-edit). |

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

"yes, fold in the tactical fixes", "rerun the validation review", "approved and apply", "the applied result is approved", "create the branch", "medium effort", "G1 to G6 are design flaws", "approve it" or "rescope it" at the step back, the new scope then steered at framing.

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

### A Decision About Other Work

A decision about other work is recorded where that work is held, so whoever takes the work up finds it in the files rather than in one agent's memory. A decision about more than one design is recorded in each. What becomes of the decision, by where the work is held:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Where the work is held

| Where the work is held | The decision |
|---|---|
| "a not-started design", "an in-progress design" | is its steer, applied when that design is worked |
| "an approved design", "an applying design" | is put to the user, who decides whether to reopen that design for it, an applying one only by a steer, which sends it back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)): reopened, the design takes it as its steer; not reopened, it is dropped, or, where the user wants it kept for later, logged as a follow-up |
| a follow-up, and no open design | goes in the follow-up's body ([`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)), and the design taking up the follow-up records it as its steer |
| no follow-up, and no open design, only a complete or abandoned design or nothing | the user chooses between a not-started design recorded for it, the decision its Source where it asks for the work and its steer otherwise, and a new follow-up |

### Revisiting a Steer

A design's path is not straight. Working toward an elegant solution takes loops, detours and pivots, and a steer is part of what may need to move. While settling a round ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round)), the builder may find that a change fixing a cause would go against one or more steers, of either Type. Those are the steers the cause presses on. Where that serves the goals better, the builder revises what an agreement among them decided, on its own call and with no stop for the user. It records the revision in the Settlement or the change making it, citing the agreement. The steer's record stands as it was given. Only the user revises a directive. The builder brings the user a directive the cause presses on, the findings pressing on it and what revising it would change, only where revising the agreements cannot fix the cause. The user decides.
