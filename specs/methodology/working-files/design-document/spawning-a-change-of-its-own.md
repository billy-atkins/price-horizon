## Spawning a Change of Its Own

Spawning keeps a design focused, and fixing what stands on its path keeps work from piling up behind it. A design may turn up a problem it did not cause. The design's own breach is never such a problem. That includes an older breach of the canon's rules in text the design's steps rewrite, since the design writes that text. Before the plan's approval, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) decides the design's own breach. After it, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) decides it.

[`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) decides whether such a problem stands on the design's path. Work no goal reaches is a change of its own. A migration of files a rule change leaves out of sync is one. So is a line of fixes the user hands on at a tertiary finding or place.

[`§ Spawning a Change of Its Own § The Route the Builder Recommends`](#the-route-the-builder-recommends) gives the builder's recommendation for each such problem. For an independent change with autopilot off, the user decides the route, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought, and may decline the work. The builder fixes the problems on the path in dependency order. [`§ Spawning a Change of Its Own § A Problem Left Unfixed`](#a-problem-left-unfixed) decides what becomes of a problem the design leaves unfixed.

The user approves each spawned design before it is written, with its text shown first. The user approves each follow-up as [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) has it. Nothing is spawned, logged or taken in on the builder's own call, a migration of specs or code to a new rule or standard included. Work that changes only working files is logged as a follow-up, never spawned, since no design changes a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). Work is spawned or logged as it is deferred, without waiting for the design to complete.

A spawned design's Spawned By names the design it came from, so each design, and each review of it, holds one change. The design's research still reaches what the spawned change touches. Only the spawned design's steps change it.

### The Design's Path

Ask what would happen if the problem remained. Repeat the test for each dependency of the repair, including issues raised by a test, review or audit. The age, author and order of a finding do not establish necessity.
- **Caused by the design?** The change introduces a defect or leaves a passage false.
- **New failure?** The comparison under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § A Failing Case During Application`](/specs/methodology/skills/authoring-a-skill.md#a-failing-case-during-application) establishes a new failure.
- **Required for delivery?** Leaving it would prevent an agreed goal, an Objective, a dependency or a required rule or check from being satisfied. An optional wider check can reveal an independent issue.
- **In a rewritten unit?** The defect lies in a unit that [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) requires the design to rewrite. An unrelated defect can stand in another unit of the same file.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Caused by the design?, New failure?, Required for delivery?, In a rewritten unit?

| Caused by the design? | New failure? | Required for delivery? | In a rewritten unit? | On the path? |
|---|---|---|---|---|
| true | - | - | - | true |
| false | true | - | - | true |
| false | false | true | - | true |
| false | false | false | true | true |
| false | false | false | false | false |

### The Route the Builder Recommends

After explicit direction a recommendation to widen or revise the plan requires a distinct user decision. Resolve issues already within the authorized change in the affected files under [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply).

Necessity identifies what must be solved. Permission to write still follows the agreement.
- **Excluded?** An Out of Scope item already disposes of the issue.
- **On the path?** As [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path) decides it.
- **Needs a decision?** The repair requires changing the agreement, crossing Scope or entering another product module.
- **Applying?** The design is applying, including its checks and repairs.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - On the path?: [`§ Spawning a Change of Its Own § The Design's Path`](#the-designs-path)

**Conditions:** Excluded?, On the path?, Needs a decision?, Applying?

| Excluded? | On the path? | Needs a decision? | Applying? | The Route |
|---|---|---|---|---|
| true | true | - | - | preserve the exclusion and refer the conflict preventing delivery to the user under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) |
| true | false | - | - | preserve the exclusion |
| false | true | true | - | seek the decision needed to proceed, identifying the boundary and recommending a revision or a separate change |
| false | true | false | false | include the repair under the agreed goals. If the plan is frozen, keep the repair for the files when writing can start |
| false | true | false | true | fix and verify it in place under the plan's approval |
| false | false | - | - | recommend a remedy and ask before fixing it. Apply [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) to this call when autopilot is enabled |

For an independent change, use [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits § How an Edit Is Made`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-edit-is-made) to distinguish a permitted direct edit from work needing a design or follow-up. Permission for one does not authorize the others.

### A Problem Left Unfixed

A design sometimes leaves a problem it did not cause unfixed, and waits on no design that fixes it, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a design wait. This section decides what becomes of a problem that keeps a goal from being delivered, whether or not the problem is given a change of its own. It also decides what becomes of any other problem given no change of its own. The answers to the questions decide it:
- **Keeps a goal from being delivered?** Whether delivery of an agreed goal depends on resolving the problem.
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
| - | false | true | - | routed under [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) without changing the approved Out of Scope |

A design whose goal is staged delivers the rest of the goal. Where no stage of the goal is left for it to deliver, the user changes or drops the goal by a steer, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has goals changed.
