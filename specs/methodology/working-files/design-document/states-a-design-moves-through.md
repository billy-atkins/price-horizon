## The States a Design Moves Through

The states a design document's Status moves through, and what moves it from one to the next:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Reads:**
  - blocked?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: blocked?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)

**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| not-started | recorded, often by the design that spawned it, and not yet worked | true | false |
| in-progress | its work under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) | false | false |
| approved | validated and its plan approved by the user, its adversarial review converged or ended by that approval, and not yet applied, awaiting the go-ahead to apply | false | false |
| applying | its apply under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | false | false |
| complete | applied, each audit it must run settled or bypassed on the user's word; what it decided lives on in the specs it changed, and its document is archived once its changes are committed, its folder deleted, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a finished design archived | false | true |
| abandoned | withdrawn by the user, and archived as it is withdrawn, its folder deleted | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| not-started | in-progress | the work is taken up | none |
| in-progress | approved | none | none |
| approved | in-progress | the user reopens it | none |
| approved | in-progress | when blocked? | none |
| approved | in-progress | the design is freed | none |
| approved | in-progress | the user asks to step back | not(blocked?) |
| approved | applying | the user gives the go-ahead to apply | its Depends On Designs names none, [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) admits every uncommitted change, and no other design is applying in the project |
| applying | in-progress | none | exit = "sent back" |
| applying | in-progress | the user asks to step back | not(blocked?) |
| applying | in-progress | the design is freed | none |
| applying | complete | none | exit = "applied" |
| not-started | abandoned | the user abandons it | none |
| in-progress | abandoned | the user abandons it | none |
| approved | abandoned | the user abandons it | none |
| applying | abandoned | the user abandons it | none |

A Status written as none of these states, or left out, is no state. The builder takes the design script's report of it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Only the user knows which state it meant, so the builder brings the Status to the user and writes the state the user names before any other act on the design. Until then every action writing the design refuses it, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]`](/specs/methodology/working-files/design-log-entry.md#script-checks) has it.

A design's plan is written against the files as they stood before its apply, and while the design is applying the files as they stand hold the apply's writing. So a reading of the plan's citations made then reads the durable files as the last commit held them, as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) has a design cite the files, and the validation review checks no research against the files, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it. The applied work is read as the files stand.

### A Send-back

A design sent back, from applying by its apply or from approved or applying to step back, goes back to in-progress with the changes [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) keeps in place at a send-back, never set aside or reverted, since they are the plan's work with flaws to rework, not work to undo. A change the builder did not write that no entry logs is confirmed with the user first, as that section has it. These, with each edit of the user's a `user-edit` entry logs since, are the changes a send-back kept, and that section says what becomes of them at each later event. Its steps are revised against the last commit, as any design's are. The kept changes are its apply's unfinished writing, never a baseline: as the design applies again, the builder, at the writing state, keeps what the revised steps reach and removes only what is none of the design's changes, so the post-apply review finds nothing outside them. While kept changes stand in a project, every reading for a design in it, a review's, the builder's self-review and another design's among them, reads the files at the last commit wherever it would otherwise read the files as they stand, a working file, which no commit holds, alone read as it stands. It reads the kept changes as the apply's unfinished writing, from their diff against that commit.

A design is sent back only once the check sending it is settled and its passes have ended, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a check run. It carries only what the kept changes do not hold, each taken into its rebuilt goals, frame or steps. Where each finding the check left unresolved goes is sorted by its answers to the questions:
- **Its fix changes the design plan?** True where its fix is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one.
- **In text the rework replaces?** Whether the finding stands in text a change sending the design back reworks.
- **A flaw?** Whether it is marked a design flaw or an implementation flaw.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Its fix changes the design plan?, In text the rework replaces?, A flaw?

| Its fix changes the design plan? | In text the rework replaces? | A flaw? | Goes |
|---|---|---|---|
| true | - | - | carried into the rebuilt goals, frame or steps, its Settlement giving Lies In `the design plan` |
| false | true | false | with the text, carried by nothing |
| false | true | true | carried as an outcome of the step reworking the text, unless the design plan already states it, its Settlement naming that step in its Carried By |
| false | false | - | with the kept changes, read from the report binding while they stand ([`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record)), and fixed in the reapply's writing |

A fix in text the rework replaces is not made, since the rework replaces that text. A finding may stand in text the rework keeps, with no pass having resolved it. That finding takes a tactical fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, so the fix stays with the kept changes. Each fix the builder made stays one of the design's changes through the reapply. So the reapply's writing keeps the fix, and the design's commit holds it.

The kept changes occupy the project as an apply's changes do. The design enters applying again as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) admits, and no other design applies in that project, so each commit holds one design's changes. A design that must apply while they stand, such as a dependency the sent-back design gains, applies in the same project on a branch of its own, made as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A New Branch`](/specs/methodology/design-workflow/design-refactor-refine.md#a-new-branch) has a new branch made. The kept changes are stashed meanwhile, so nothing is uncommitted as it enters applying. They are restored as the sent-back design applies again, its writing reconciling them with that design's commit. The working files, untracked, stay in place for both. An abandonment of the sent-back design while they are stashed restores them first, so the rows for an abandonment act on them. Where the project has no version control, nothing is stashed, so a sent-back design takes on no dependency its kept changes would block: the change it needs joins its own steps, or the design is abandoned.
