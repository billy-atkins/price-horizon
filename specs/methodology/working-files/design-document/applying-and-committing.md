## Applying and Committing

A design's apply begins only as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets the design move into applying. The user's approval authorizes the work an approved Objective and the governing rules require within the declared Scope. Apply the same file and annotation limits to discovered work as to a predicted place under [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares). The builder creates, revises, moves or removes the files needed to deliver and verify that result without further permission. This includes affected ancestors and shared overviews for either spec Scope. It preserves exclusions and decisions reserved to the user. A change to the agreement or another Scope follows its own decision before writing.

The steps' bound identifies the places predicted in the plan. Read What as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step`](/specs/methodology/working-files/design-plan-step.md#design-plan-step) defines it. The bound takes in:
- **Each standing file holding a place a step's What names.** The builder may reach any part of the file the Objective requires. Naming a file gives no authority for unrelated work.
- **Each directory a step's What names as created under.** The builder creates beneath it the files and folders the steps' Objectives need. No part of the plan names them. A file already standing under such a directory lies outside the bound unless it holds a place a step's What names.

For each necessary addition outside that prediction, record `required-work` against the current apply. Give the approved Objective, why delivery requires the change and the actual places, including both ends of a move. On reapplication, assess retained changes again and record those still necessary against the new apply. Keep a separate record for the user's own edits even where they overlap. For an independent edit follow [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits). For a correction follow [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply).

A design's changes are:
- the writing its steps reach, within the steps' bound;
- each additional change a current `required-work` entry accounts for within Scope,
- each direct edit a `direct-edit` entry of its log names, in a file a step's What could name by the design's Scope;
- each edit of the user's a `user-edit` entry names, wherever it lies outside a working file. The user confirmed the edit intended, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit`](/specs/methodology/working-files/steering-decision.md#the-users-own-edit) has it confirmed.

Every change the design makes is one of them. Which files they changed is read one way, wherever a rule reads it, as [`§ Applying and Committing § The Files a Design Changed`](#the-files-a-design-changed) gives it.

The design's changes are committed apart from every other change, so a revert takes only that design's changes. Each design has one commit, even where a branch holds several designs. The commit's message names each additional required change, each direct edit and each edit of the user's among the changes. [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) sets what becomes of a design's changes, and of every other uncommitted change in the project, at each event. Where the project has version control, each change an abandonment reverts is reverted through it. Where the project has none, the builder reverts each by hand.

### The Files a Design Changed

A rule that reads which files a design changed reads them here. With version control, they are read once the writing has kept or removed each uncommitted change, as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has it. The diff then holds the design's changes alone. Without version control, compare with the saved files from the first application, including across reapplication. A file absent there is new. An edit the user identified before the copy can already be present there. Use an earlier design's application copy if that is all it kept. If neither exists, report the missing comparison and use the declared places this table gives for that reader. A declaration alone cannot identify an unreported sibling. What a rule reads within the files, a diff, a whole file or what a file held before the apply, stays that rule's own. Which files a design changed is decided by the reading's answers to the questions:
- **Commit?** Version control supplies a comparison with the last commit.
- **Saved copy?** The original files are available for comparison.
- **Read by a script?** Whether a script reads the files, rather than the builder or a reviewer.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Commit?, Saved copy?, Read by a script?

| Commit? | Saved copy? | Read by a script? | Differences | Declarations |
|---|---|---|---|---|
| true | - | - | commit | none |
| false | true | true | saved copy | directories |
| false | true | false | saved copy | files |
| false | false | true | none | directories |
| false | false | false | none | files |

The declarations include each standing file holding a place a step's What names and each place the design's `required-work`, `direct-edit` and `user-edit` entries name. A reader also takes each file the builder names as created under a directory in What. A script takes the creation directory itself.
