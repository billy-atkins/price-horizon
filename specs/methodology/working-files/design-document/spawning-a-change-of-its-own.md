## Spawning a Change of Its Own

Spawning keeps a design focused, and fixing what stands on its path keeps work from piling up behind it. A design may turn up a problem it did not cause. The design's own breach is never such a problem. That includes an older breach of the canon's rules in text the design's steps rewrite, since the design writes that text. Before the plan's approval, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) decides the design's own breach. After it, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) decides it.

[`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) decides whether such a problem stands on the design's path. Work no goal reaches is a change of its own. A migration of files a rule change leaves out of sync is one. So is a line of fixes the user hands on at a tertiary finding or place.

[`§ Spawning a Change of Its Own § The Route the Builder Recommends`](#the-route-the-builder-recommends) gives the builder's recommendation for each such problem. The user decides the route, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought, and may choose another route in every case. The builder fixes the problems on the path in dependency order. [`§ Spawning a Change of Its Own § A Problem Left Unfixed`](#a-problem-left-unfixed) decides what becomes of a problem the design leaves unfixed.

The user approves each spawned design before it is written, with its text shown first. The user approves each follow-up as [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) has it. Nothing is spawned, logged or taken in on the builder's own call, a migration of specs or code to a new rule or standard included. Work that changes only working files is logged as a follow-up, never spawned, since no design changes a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). Work is spawned or logged as it is deferred, without waiting for the design to complete.

A spawned design's Spawned By names the design it came from, so each design, and each review of it, holds one change. The design's research still reaches what the spawned change touches. Only the spawned design's steps change it.

### The Design's Path

Whether a problem the design did not cause stands on the design's path is decided by its answers to the questions:
- **Off any path by its Scope?** Whether it is work of another Scope or work in another product module. [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) splits off work of another Scope. [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § One Product Module`](/specs/methodology/working-files/design-document/design-changing-code.md#one-product-module) splits off work in another module.
- **Keeps a goal from being delivered?** Whether one of the design's goals cannot be delivered while it stands.
- **In a place the steps change?** Whether it stands in the text the design's steps rewrite, such as a case the text misses or a decision gone wrong that the rewrite carries over. That text is each unit the steps' change is written whole in, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has a unit. A step's What may hold the Spec of Record address of a heading. The text rewritten is then those units alone, and not everything under the heading.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Off any path by its Scope?, Keeps a goal from being delivered?, In a place the steps change?

| Off any path by its Scope? | Keeps a goal from being delivered? | In a place the steps change? | On the path? |
|---|---|---|---|
| true | - | - | false |
| false | true | - | true |
| false | false | true | true |
| false | false | false | false |

### The Route the Builder Recommends

After explicit direction a recommendation to widen or revise the plan requires a distinct user decision. Resolve issues already within the authorized change in the affected files under [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). What the builder recommends for a problem the design did not cause is decided by its answers to the questions:
- **Frozen?** Whether explicit direction has frozen this design.
- **Tertiary?** Whether it is a tertiary finding, or a change reaching a tertiary place ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)).
- **Kept by the Out of Scope?** Whether an item of the design's Out of Scope keeps it, a known problem left no worse or a stage of a goal handed on, whichever check reports it.
- **Off any path by its Scope?** As [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) asks it.
- **Keeps a goal from being delivered?** As [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) asks it.
- **In a place the steps change?** As [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) asks it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Frozen?, Tertiary?, Kept by the Out of Scope?, Off any path by its Scope?, Keeps a goal from being delivered?, In a place the steps change? \
**Annotations:** How

| Frozen? | Tertiary? | Kept by the Out of Scope? | Off any path by its Scope? | Keeps a goal from being delivered? | In a place the steps change? | The Builder Recommends | How |
|---|---|---|---|---|---|---|---|
| - | true | - | - | - | - | the tertiary stop's call | the stop brings it with the options [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) marks as a Tertiary Option |
| - | false | true | - | - | - | nothing | it is recorded against the item keeping it, or where the item hands its stage on |
| - | false | false | true | - | - | handing it on | by spawning a design or logging a follow-up, whichever suits how the user means to work it |
| false | false | false | false | true | - | fixing it by the steps | Once the plan is approved, the design is sent back for it |
| true | false | false | false | true | - | fixing it in the files | the approved intent already covers the correction |
| false | false | false | false | false | true | widening the goals | by the route any steer changing the goals takes, the additional need joining the design's Purpose |
| true | false | false | false | false | true | a separate decision | preserve the frozen goals |
| - | false | false | false | false | false | handing it on | by spawning a design or logging a follow-up, whichever suits how the user means to work it |

### A Problem Left Unfixed

A design sometimes leaves a problem it did not cause unfixed, and waits on no design that fixes it, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design wait. This section decides what becomes of a problem that keeps a goal from being delivered, whether or not the problem is given a change of its own. It also decides what becomes of any other problem given no change of its own. The answers to the questions decide it:
- **Keeps a goal from being delivered?** As [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) asks it.
- **Plan approved?** Whether the user has approved the design's plan.
- **On the path?** Whether the problem stands on the design's path.
- **Frozen?** Whether explicit direction has frozen this design.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - On the path?: [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path)

**Conditions:** Frozen?, Keeps a goal from being delivered?, Plan approved?, On the path?

| Frozen? | Keeps a goal from being delivered? | Plan approved? | On the path? | What Becomes Of It |
|---|---|---|---|---|
| - | true | false | - | staged: an item of the Out of Scope hands a stage of the goal on, to a design or a follow-up |
| false | true | true | - | staged by such an item, the design first going back to in-progress with any changes of its apply kept, since the item changes the plan the user approved |
| true | true | true | - | refer the undeliverable part to the user for a separate decision without editing the plan |
| - | false | false | true | kept as an item of the Out of Scope, a known problem the design leaves no worse |
| - | false | false | false | ignored, with no item of the Out of Scope holding it |
| - | false | true | - | ignored, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it recorded |

A design whose goal is staged delivers the rest of the goal. Where no stage of the goal is left for it to deliver, the user changes or drops the goal by a steer, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has goals changed.
