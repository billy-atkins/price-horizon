## A Change Needing Both Kinds

A change needing both kinds of specs is split. The change's canon design, the design whose Scope is `canon-specs`, edits none of the application specs. Its sweep reads them only as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) has its bound set. Where the user chose to research the application, that research finds what the change leaves out of sync there. Where the user did not, the audit finds it in a run of its own given `application-specs`, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) has a canon change's impact there assessed. Each application change found before the commit stands in the canon design's Impact on the Application Specs, in an item [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document [Part: Impact on the Application Specs]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) gives. What the Impact holds beside its items is decided by its answers to the questions:
- **Research of the application chosen?** Whether the user chose to have the design's research read the application specs.
- **An item stands?** Whether the Impact holds an item.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research of the application chosen?, An item stands?

| Research of the application chosen? | An item stands? | The Impact also holds |
|---|---|---|
| true | true | a reference to the steer recording the choice |
| true | false | a reference to the steer recording the choice, and how that research covered the application specs, finding nothing |
| false | - | that the audit assesses the change's impact on the application specs, in a run of its own given `application-specs` |

The application work the Impact holds goes to the application design the canon design was spawned from, where there is one. Otherwise it is spawned or logged as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has it. An application design naming the canon design in its Depends On Designs waits at its frame or, where explicitly directed, with the standing document frozen until the canon design finishes, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design wait.

A finding made in the canon design's apply may lie in the application specs. [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles it. A finding handed on there is application work too, handed on the same way. Hand each application change to an application design.

Whatever a design's Scope, its steps change only what [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) lets them reach. Work beyond that reach, a finding of the design's apply among it, goes to a design whose Scope takes it in, spawned or logged as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has it. So a design changing code edits none of the specs. A design changing the specs edits none of the code it leaves out of sync, and records that code in its Out of Scope.

### A Canon Change the Application Work Needs

Application work may find that the canon needs a change. Where the change is made is decided by its answers to the questions:
- **In what the canon design writes?** Whether the application work follows a canon design, and the change is to something that canon design writes.
- **Not yet applying?** Whether that canon design is still open to plan changes, in not-started, in-progress or approved without a freeze.
- **Application design applying?** Whether the application design is already applying. Once it is, it keeps to what was approved.
- **Can its changes be set aside?** Whether the application design's changes can be set aside, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Coming to Name an Unfinished Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#coming-to-name-an-unfinished-design) asks it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** In what an unapplied canon design writes?, Application design applying?, Can its changes be set aside?

| In what an unapplied canon design writes? | Application design applying? | Can its changes be set aside? | Made In |
|---|---|---|---|
| true | - | - | the canon design, the user reopening an approved one |
| false | false | true | a canon design the application design spawns, which blocks it |
| false | false | false | a canon design or a follow-up taken up once the application design ends, or a canon design taken up once the application design is abandoned, as the user decides |
| false | true | - | a canon design spawned or a follow-up logged without blocking the application design, as the user decides |

An ordinary approved application design so blocked goes back to in-progress and waits, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Coming to Name an Unfinished Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#coming-to-name-an-unfinished-design) has it. A frozen application design keeps its direction and waits under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what).
