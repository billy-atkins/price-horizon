## Applying and Committing

A design's apply begins only as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets the design move into applying. Permission to apply that revision under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) authorizes the builder to write within the steps' bound. No edit within it asks its own approval.

The steps' bound takes in:
- **Each standing file holding a place a step's What names.** The builder may edit the whole file.
- **Each directory a step's What names as created under.** The builder creates beneath it the files and folders the steps' Objectives need. No part of the plan names them. A file already standing under such a directory lies outside the bound unless it holds a place a step's What names.

Every rule and check naming what the apply may write reads this one bound. A design's changes are:
- the writing its steps reach, within the steps' bound;
- each direct edit a `direct-edit` entry of its log names, in a file a step's What could name by the design's Scope;
- each edit of the user's a `user-edit` entry names, wherever it lies outside a working file. The user confirmed the edit intended, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit`](/specs/methodology/working-files/steering-decision.md#the-users-own-edit) has it confirmed.

Every change the design makes is one of them. Which files they changed is read one way, wherever a rule reads it, as [`§ Applying and Committing § The Files a Design Changed`](#the-files-a-design-changed) gives it.

The design's changes are committed apart from every other change, so a revert takes only that design's changes. Each design has one commit, even where a branch holds several designs. The commit's message names each direct edit and each edit of the user's among the changes. [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) sets what becomes of a design's changes, and of every other uncommitted change in the project, at each event. Where the project has version control, each change an abandonment reverts is reverted through it. Where the project has none, the builder reverts each by hand.

### The Files a Design Changed

A rule that reads which files a design changed reads them here. With version control, they are read once the writing has kept or removed each uncommitted change, as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has it. The diff then holds the design's changes alone. A script cannot know which files the builder created under a directory. What a rule reads within the files, a diff, a whole file or what a file held before the apply, stays that rule's own. Which files a design changed is decided by the reading's answers to the questions:
- **Version control?** Whether the project has version control.
- **Read by a script?** Whether a script reads the files, rather than the builder or a reviewer.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Version control?, Read by a script?

| Version control? | Read by a script? | The Files |
|---|---|---|
| true | - | each file changed against the last commit, the files created among them |
| false | false | each standing file holding a place a step's What names, each file the builder names as created under a directory a step's What names, and each place the design's `direct-edit` and `user-edit` entries name |
| false | true | each standing file holding a place a step's What names, each directory a step's What names as created under, and each place the design's `direct-edit` and `user-edit` entries name |
