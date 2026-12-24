## A Change Needing Both Kinds

A change needing both kinds of specs is split. The change's canon design, the design whose Scope is `canon-specs`, edits none of the application specs. Its sweep reads them only as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) has its bound set. Where the user chose to research the application, that research finds what the change leaves out of sync there. Where the user did not, the run of the audit on its own given `application-specs` finds it, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) has a canon change's impact there assessed. The canon design's Impact on the Application Specs holds each application change found before the commit as an item. [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) gives the item's form. What the Impact holds beside its items:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research of the application chosen?, An item stands?

| Research of the application chosen? | An item stands? | The Impact also holds |
|---|---|---|
| true | true | a citation of the steer recording the choice |
| true | false | a citation of the steer recording the choice, and how that research covered the application specs, finding nothing |
| false | - | the run of the audit on its own given `application-specs`, named as where the change's impact on the application specs is assessed |

That application work goes to the application design the canon design was spawned from, where there is one. Otherwise it is spawned or logged as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has it. An application design naming the canon design in its Depends On Designs waits at its frame until the canon design finishes, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design wait.

A finding made in the canon design's apply may lie in the application specs. [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles it. A finding handed on there is application work too. The Impact on the Application Specs holds it, and it is handed on the same way. So the canon design completes without editing the application specs.

A design changing the specs that leaves code out of sync edits none of the code either. It records the code it leaves out of sync in its Out of Scope. That work goes to a design changing code, spawned or logged the same way. A design changing code edits none of the specs. A finding of its apply that lies in the specs goes to a design changing the specs, spawned or logged the same way.

### A Canon Change the Application Work Needs

Application work may find that the canon needs a change. Where the change is made is decided by its answers to the questions:
- **In what the canon design writes?** Whether the change is to what the canon design the application work follows decides.
- **Still in design?** Whether that canon design is in-progress or approved.
- **Application design applying?** Whether the application design is already applying. Once it is, it keeps to what was approved.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** In what the canon design writes?, Still in design?, Application design applying?

| In what the canon design writes? | Still in design? | Application design applying? | Made In |
|---|---|---|---|
| true | true | - | the canon design, the user reopening an approved one |
| true | false | false | a canon design the application design spawns, which blocks it |
| true | false | true | a canon design spawned or a follow-up logged without blocking the application design, as the user decides |
| false | - | false | a canon design the application design spawns, which blocks it |
| false | - | true | a canon design spawned or a follow-up logged without blocking the application design, as the user decides |

An approved application design so blocked goes back to in-progress and waits, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design that comes to name an unfinished design wait.
