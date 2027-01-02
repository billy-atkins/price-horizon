## The States a Design Moves Through

Status describes the work. Read it under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). A user direction under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) takes precedence over a concurrent result. In directed status report any remaining block and reconsider readiness on release or resumption. A suspended application keeps its progress and yields the project to the blocking work.

The states a design document's Status moves through, and what moves it from one to the next:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Reads:**
  - blocked?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: blocked?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)
  - goals agreed?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: goals agreed?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)
  - directed?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: directed?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)

**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| not-started | recorded, often by the design that spawned it, and not yet worked | true | false |
| in-progress | its work under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) | false | false |
| approved | validated and its plan approved by the user, its adversarial review converged or ended by that approval, and not yet applied, awaiting the go-ahead to apply | false | false |
| directed | plan work ended by the user's explicit direction, authorized to write as soon as the project safeguards allow it | false | false |
| applying | its apply under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | false | false |
| complete | applied, each audit it must run settled or bypassed on the user's word. What it decided lives on in the specs it changed. It is archived as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a finished design archived | false | true |
| abandoned | withdrawn by the user, and archived as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a finished design archived | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| not-started | in-progress | the work is taken up | none |
| in-progress | approved | none | none |
| in-progress | directed | the user directs application | a plan stands |
| approved | directed | the user directs application | a plan stands |
| approved | in-progress | the user reopens it | none |
| approved | in-progress | when blocked? | none |
| approved | in-progress | the design is freed | goals agreed? |
| approved | in-progress | the user asks to step back | not(blocked?) |
| approved | applying | ordinary delegated application is authorized | the approval validation is current and its Depends On Designs names none, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design applied, [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) admits every uncommitted change, and no other design is applying in the project |
| directed | applying | readiness is checked | the authorized intent stands and every dependency has cleared, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design applied, [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) admits every uncommitted change, and no other design is applying in the project |
| directed | abandoned | the user withdraws the direction | none |
| directed | abandoned | the user abandons the work | none |
| applying | in-progress | none | exit = "sent back" |
| applying | in-progress | the user asks to step back | not(directed?) and not(blocked?) |
| applying | in-progress | the design is freed | not(directed?) and goals agreed? |
| applying | directed | an independent block suspends writing | directed? |
| applying | complete | none | exit = "applied" |
| not-started | abandoned | the user abandons it | none |
| in-progress | abandoned | the user abandons it | none |
| approved | abandoned | the user abandons it | none |
| applying | abandoned | the user abandons it | none |

For ordinary work a Status written as none of these states, or left out, is no state. The builder takes the design script's report of it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Only the user knows which state it meant, so the builder brings the Status to the user and writes the state the user names before any other act on the design. Until then no action of the design script writes the design's document. [`specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]`](/specs/methodology/rule-checks/design-log-entry.md#script-checks) holds each action to that.

While a design is applying, the files as they stand hold the apply's writing, which its plan was not written against. So the plan's references are read then as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#what-a-designs-references-read) has them read. The validation review checks no research against the files then, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Research]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it. The applied work is read as the files stand.

### A Send-back

Only an ordinary apply may send it back from applying. Outside a freeze a step back may send it back from approved or applying. The design goes back to in-progress with its uncommitted changes kept, as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) keeps them at a send-back. The kept changes are these and each edit of the user's a `user-edit` entry logs since. They are the plan's work with flaws to rework, so they stay in the project's files until the design applies again or is abandoned. They leave the files for one reason alone, another design that has to apply first. [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) decides what becomes of them at each later event.

The design's steps are revised against the last commit, as any design's are. The kept changes are the apply's unfinished writing, never a baseline.

While kept changes stand in a project, every reading for a design in it reads the files as the last commit held them, wherever it would otherwise read the files as they stand. That holds for a review's reading, the builder's self-review and another design's readings alike. A working file is read as it stands, since version control holds none ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). The reading takes the kept changes as the apply's unfinished writing, from their diff against that commit. `--check-cited-headings`, run on the design sent back, then also resolves each Area the research of the design's current major version assessed, as it resolves any other Spec of Record address.

A design is sent back only once the check sending it is settled and its passes have ended, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a check run. Where each finding the check left unresolved goes is decided by its answers to the questions:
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
| false | false | - | with the kept changes, read from the report binding while they stand ([`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record)), and fixed by a tactical fix in the reapply's writing |

No fix is made in text the rework replaces. Retain earlier changes under [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes).

The kept changes occupy the project as an apply's changes do. The design enters applying again as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) admits. While the kept changes stand in the files, no other design applies in that project, so each commit holds one design's changes.

Another design may have to apply first, such as a dependency the sent-back design gains. The kept changes are then stashed, so nothing is uncommitted as that design enters applying. It applies in the same project on a branch of its own, made as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A New Branch`](/specs/methodology/design-workflow/design-refactor-refine.md#a-new-branch) has a new branch made. The kept changes are restored as the sent-back design applies again, its writing reconciling them with the other design's commit. The working files, untracked, stay in place for both. The sent-back design may be abandoned while its changes are stashed. The abandonment restores them first, so [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) decides what becomes of them.

Where the project has no version control, nothing can be stashed. So a sent-back design there takes on no dependency its kept changes would block. The change it needs joins its own steps, or the design is abandoned.
