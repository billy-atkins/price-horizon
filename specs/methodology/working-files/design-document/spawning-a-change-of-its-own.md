## Spawning a Change of Its Own

Spawning keeps a design focused, and fixing what stands on its path keeps work from piling up behind it. A design may turn up a problem it did not cause. The design's own breach is never such a problem. That includes an older breach of the canon's rules in text the design's steps rewrite, since the design writes that text. Before the plan's approval, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) decides the design's own breach. After it, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) decides it.

A problem the design did not cause is on the design's path where it stands in a place the design's steps change and breaks no rule of the canon, such as a case the text misses or a decision gone wrong that the rewrite carries over. It is on the path too where it keeps one of the design's goals from being delivered. Work no goal reaches is a change of its own. A migration of files a rule change leaves out of sync is one. So is a line of fixes the user hands on at a tertiary finding or place.

[`§ Spawning a Change of Its Own § The Route the Builder Recommends`](#the-route-the-builder-recommends) gives the builder's recommendation for each such problem. The user decides the route, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought, and may choose another route in every case. The builder fixes the problems on the path in dependency order.

A goal's blocker the design cannot remove now may be staged. An Out of Scope item then hands a stage of the goal on, to a design or a follow-up. Before the plan's approval, any other problem may be left in the Out of Scope as a known problem the design leaves no worse. After the approval, a problem the user leaves is ignored, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it.

The user approves each spawned design before it is written, with its text shown first. The user approves each follow-up as [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) has it. Nothing is spawned, logged or taken in on the builder's own call, a migration of specs or code to a new rule or standard included. Work that changes only working files is logged as a follow-up, never spawned, since no design changes a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). Work is spawned or logged when it is deferred, not when the design completes.

A spawned design's Spawned By names the design it came from, so each design, and each review of it, holds one change. The design's research still reaches what the spawned change touches. Only the spawned design's steps change it.

### The Route the Builder Recommends

What the builder recommends for a problem the design did not cause is decided by its answers to the questions:
- **Tertiary?** Whether it is a tertiary finding, or a change reaching a tertiary place ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)).
- **Kept by the Out of Scope?** Whether an item of the design's Out of Scope keeps it, a known problem left no worse or a stage of a goal handed on, whichever check reports it.
- **Off any path by its Scope?** Whether it is work of another Scope or work in another product module. [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) splits off work of another Scope. [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § One Product Module`](/specs/methodology/working-files/design-document/design-changing-code.md#one-product-module) splits off work in another module.
- **Keeps a goal from being delivered?** Whether one of the design's goals cannot be delivered while it stands.
- **In a place the steps change?** Whether it stands in the text the design's steps rewrite: a unit their change is written whole in, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has a unit, never all that a heading a step's What cites holds.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Tertiary?, Kept by the Out of Scope?, Off any path by its Scope?, Keeps a goal from being delivered?, In a place the steps change?

| Tertiary? | Kept by the Out of Scope? | Off any path by its Scope? | Keeps a goal from being delivered? | In a place the steps change? | The Builder Recommends |
|---|---|---|---|---|---|
| true | - | - | - | - | the call the tertiary stop brings, with the options [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) marks as a Tertiary Option |
| false | true | - | - | - | nothing: it is recorded against the item keeping it, or where the item hands its stage on |
| false | false | true | - | - | spawning a design or logging a follow-up, whichever suits how the user means to work it |
| false | false | false | true | - | fixing it by the steps. The frame names it, the steps remove it, and the goal is unchanged. Once the plan is approved, the design is sent back for it |
| false | false | false | false | true | widening the goals to take it in, by the route any steer changing the goals takes, the problem joining the design's Problem |
| false | false | false | false | false | spawning a design or logging a follow-up, whichever suits how the user means to work it |
