## Applying and Committing

A design's apply begins only as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets the design move into applying. Once the user authorizes application, the approval covers the work an approved Objective and the governing rules require within the declared Scope. Apply the same file and annotation limits to discovered work as to a predicted place under [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares). The builder creates, revises, moves or removes the files needed to deliver and verify that result without further permission. This includes affected ancestors and shared overviews for either spec Scope. It preserves exclusions and decisions reserved to the user. A change to the agreement or another Scope follows its own decision before writing.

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

The design's changes are committed apart from every other change, so a revert takes only that design's changes. Under version control each design has one commit, even where a branch holds several designs. The commit's message names each additional required change, each direct edit and each edit of the user's among the changes. In a project without version control a design ends without a commit, by intent, once it has had every review and audit. Its changes stay in the project's files. [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) sets what becomes of a design's changes, and of every other uncommitted change in the project, at each event. Where the project has version control, each change that has to be reverted, at an abandonment or as an edit the user did not intend, is reverted through it. Where the project has no last commit, [`§ Applying and Committing § Files Restored From the Copy`](#files-restored-from-the-copy) has it reverted.

### The Files Before the Design's Changes

A rule comparing a design's work with what stood before it reads the earlier files here. Which files those are is decided by the answers to the questions:
- **A last commit?** Whether the project has version control and a last commit.
- **A copy kept?** Whether the design script kept a copy of the files as the design first entered applying.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A last commit?, A copy kept? \
**Annotations:** Why

| A last commit? | A copy kept? | The Files Before the Design's Changes | Why |
|---|---|---|---|
| true | - | the files as the last commit holds them | |
| false | true | the files as the copy holds them | |
| false | false | none | nothing kept what stood before the apply |

**The copy.** Where the project has no last commit, the design script keeps the copy in the design's folder at the design's first `apply` entry. A later `apply` entry leaves the copy as it is, since the changes a send-back kept are the design's own. A project holds one design's changes at a time. So while they stand, every reading for another design uses the same copy. The copy goes with the design's folder as the design is archived. It holds every file of the project but the working files and what the stack excludes. So a script tells each file added, changed or removed, and what each held before. The copy stands in for the project's files. So whoever may read those files may read it, a cold agent among them. A search reads it as it reads a last commit, and writes nothing in it.

### Files Restored From the Copy

In a project with no last commit, the design script's `--restore-files` reverts each file the builder names, from the design's own copy. The builder chooses the files, since which changes are to go is judgment. What becomes of each file named is decided by its answers to the questions:
- **A last commit?** Whether the project has version control and a last commit.
- **Copy kept?** Whether the design keeps the copy [`§ Applying and Committing § The Files Before the Design's Changes`](#the-files-before-the-designs-changes) describes.
- **Changed since the copy?** Whether the file is one the project gained, changed or lost since the copy was kept.
- **A user's edit?** Whether a `user-edit` entry of the design's log names the file.
- **In the copy?** Whether the copy holds the file.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A last commit?, Copy kept?, Changed since the copy?, A user's edit?, In the copy? \
**Annotations:** Why

| A last commit? | Copy kept? | Changed since the copy? | A user's edit? | In the copy? | The File | Why |
|---|---|---|---|---|---|---|
| true | - | - | - | - | refused | version control reverts it |
| false | false | - | - | - | refused | nothing holds its earlier text |
| false | true | false | - | - | refused | it has no change to revert |
| false | true | true | true | - | refused | its whole text would take the user's edit with it |
| false | true | true | false | true | written back as the copy holds it | |
| false | true | true | false | false | removed | the work added it |

Where one file named is refused, the action writes none. The builder reverts by hand a change standing in one file beside changes that stay, to the text the copy holds.

### The Files a Design Changed

A rule that reads which files a design changed reads them here. With version control, they are read once the writing has kept or removed each uncommitted change, as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has it. The diff then holds the design's changes alone. Without version control, the design's changes are told from the files before them, as [`§ Applying and Committing § The Files Before the Design's Changes`](#the-files-before-the-designs-changes) gives those. What a rule reads within the files, a diff, a whole file or what a file held before the apply, stays that rule's own. Which files a design changed is decided by the reading's answers to the questions:
- **Earlier files kept?** Whether [`§ Applying and Committing § The Files Before the Design's Changes`](#the-files-before-the-designs-changes) gives files to compare with.
- **Read by a script?** Whether a script reads the files, rather than the builder or a reviewer.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Earlier files kept?, Read by a script? \
**Annotations:** Why

| Earlier files kept? | Read by a script? | The Files | Why |
|---|---|---|---|
| true | - | each file that differs from the files before the design's changes, the files created and removed among them | |
| false | false | each standing file holding a place a step's What names, each file the builder names as created under a directory a step's What names, and each place the design's `required-work`, `direct-edit` and `user-edit` entries name | |
| false | true | each standing file holding a place a step's What names, each directory a step's What names as created under, and each place the design's `required-work`, `direct-edit` and `user-edit` entries name | a script cannot know which files the builder created under a directory |
