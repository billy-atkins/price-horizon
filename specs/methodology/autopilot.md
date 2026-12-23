## Autopilot

While it is enabled, the autopilot ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) answers the calls a workflow gives the user, an agent making each choice on the user's behalf within the goals and the frame the user agreed. It stands a level above the workflows whose calls it answers, and changes none of their State Machines or other logic constructs. This file holds the autopilot's rules once, for every workflow with an autopilot, and a table for each such workflow of the calls it gives the user, each beside the action the autopilot takes for it. The design workflow's table stands in [`§ Autopilot § The Design Workflow's Calls`](#the-design-workflows-calls).

### Enabling and Disabling

The user enables the autopilot on a design in one word, and only once the user has agreed the goals and the frame of the design's current major version. The user disables it in one word, at any point after enabling it. A design reassessment disables it, since the major version it starts has goals the user has not yet agreed. Once the autopilot is disabled, every call is the user's again, each call it settled before standing as it was settled, and the user is shown what [`§ Autopilot § What the User Is Shown at the End`](#what-the-user-is-shown-at-the-end) has shown.

The design's log records each enabling, each disabling and each call the user answers while the autopilot is enabled, at a stop or on the user's own word, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has each entry appended. So a reader of the log alone tells each call the autopilot settled from each call the user made.

### What the Autopilot Leaves to the User

A call whose action a workflow's table gives as none stops the work for the user. The builder brings it with its recommendation, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought. A call whose action the table gives stops the work the same way where that action cannot be taken within the goals and the frame. The autopilot stays enabled through each stop, and the work goes on under it once the user answers.

### What the User Is Shown at the End

Where the design's work reaches its commit's waiting state ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)), or where the user disables the autopilot, the user is shown all together:
- what each approval the autopilot gave would have shown, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) has each approval shown;
- each observation kept while the autopilot was enabled, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has one kept.

### The Design Workflow's Calls

Each call [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives the user in a design's work stands here once, beside the action the autopilot takes for it while the autopilot is enabled on the design. A call whose action is none stops the work for the user, as [`§ Autopilot § What the Autopilot Leaves to the User`](#what-the-autopilot-leaves-to-the-user) has it. The rule holding each call settles the call as it always does: the autopilot gives the answer the action names, where the user would otherwise give it. The call is a call Who Decides gives the user, as it lists it. A finding is read as the most specific call naming it. Each of these findings is read as itself:
- a design flaw;
- a finding the builder cannot settle within the goals and the frame;
- a directive a round's change presses on;
- a post-apply review's finding lying in the design plan.

A finding the design did not cause is read as the route of a problem the design did not cause. Every other finding whose fix is the user's is read as a fix the user's. Among them are a post-apply review's finding and an audit's finding, settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles them.

The table's other conditions are asked only of a fix:
- **What requires its fix.** A goal where its Settlement's Required By names the goals and its Justifying Goals name a goal the design holds, a rule where its Required By names the rules of the canon alone, so the design's own text breaks a rule without the fix, and nothing otherwise.
- **After the apply?** Whether the design's apply has begun.
- **Its fix changes the design plan?** False before the apply. After the apply, true where the fix is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one.
- **Tertiary?** Asked as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) asks it.
- **Every goal delivered without it?** Whether every goal the design holds is still delivered with the line removed at its root, or with the steps revised so the work needs no such fix.

A fix made in place after the apply is made and approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has one made and approved. A fix a rule requires the autopilot judges wrong for none. Before the apply, such a fix is the user's only where [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives it the user's. Otherwise it is made in the round's change, as the builder makes the design's own breach, the plan's approval carrying it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The call, What requires its fix, After the apply?, Its fix changes the design plan?, Tertiary?, Every goal delivered without it? \
**Input Values:**
  - What requires its fix: "a goal", "a rule", "nothing"
  - The call: "a design flaw", "a kept observation's triage", "a fix the user's", "a finding the builder cannot settle within the goals and the frame", "a directive a round's change presses on", "a post-apply review's finding lying in the design plan", "the route of a problem the design did not cause", "the goals and the frame", "an Out of Scope item", "a direct edit", "a new branch", "the model and effort of a review", "a construct's close call", "the plan's approval", "the applied result's approval", "a harmless nit after the apply", "the choice after passes that did not converge", "acknowledging a review lapse or deciding its outcome", "the step back", "the close of a set of steers", "the audit to run", "a canon design's research of the application", "another audit or the commit", "a full audit's sub-scopes", "an audit's bypass", "an unfinished audit", "whether to archive a cited brief"

| The call | What requires its fix | After the apply? | Its fix changes the design plan? | Tertiary? | Every goal delivered without it? | The Autopilot's Action |
|---|---|---|---|---|---|---|
| "a fix the user's" | "a goal" | false | - | - | - | approves it under that goal, its User Decision `approved under its goal` |
| "a fix the user's" | "a goal" | true | false | false | - | has it made in place, its User Decision `carried by the approval` |
| "a fix the user's" | "a goal" | true | false | true | - | approves it under that goal and has it made in place, its User Decision `approved under its goal` |
| "a fix the user's" | "a goal" | true | true | - | - | sends the design back, its User Decision `sent back` |
| "a fix the user's" | "a rule" | false | - | false | - | has it made in the round's change, its User Decision `carried by the approval` |
| "a fix the user's" | "a rule" | true | false | false | - | has it made in place, its User Decision `carried by the approval` |
| "a fix the user's" | "a rule" | true | true | false | - | sends the design back, its User Decision `sent back` |
| "a fix the user's" | "a rule" | - | - | true | true | removes the line at its root, its User Decision `remove at the root` |
| "a fix the user's" | "a rule" | - | - | true | false | none |
| "a fix the user's" | "nothing" | false | - | - | true | revises it away: the steps are revised in the round's change so the work needs no such fix, its User Decision `carried by the approval` |
| "a fix the user's" | "nothing" | true | false | - | true | revises it away: the applied work is revised in place so it needs no such fix, its User Decision `carried by the approval` |
| "a fix the user's" | "nothing" | true | true | - | true | sends the design back, its rework revising the steps so the work needs no such fix, its User Decision `sent back` |
| "a fix the user's" | "nothing" | - | - | - | false | none |
| "a post-apply review's finding lying in the design plan" | - | - | - | - | - | sends the design back, its rework revising the steps |
| "the route of a problem the design did not cause" | - | - | - | - | - | keeps it as an observation, its Recommended Triage the route the builder recommends |
| "a kept observation's triage" | - | - | - | - | - | asks none: the observation waits for the user's review at the end |
| "the model and effort of a review" | - | - | - | - | - | the builder's own model, at medium |
| "the audit to run" | - | - | - | - | - | the targeted audit alone |
| "a canon design's research of the application" | - | - | - | - | - | leaves the research out |
| "the plan's approval" | - | - | - | - | - | approves the plan, with the apply, at its offer after a round that judged the whole design and found no design flaw |
| "the applied result's approval" | - | - | - | - | - | approves it |
| "a harmless nit after the apply" | - | - | - | - | - | leaves it to stand |
| "a design flaw" | - | - | - | - | - | none |
| "a finding the builder cannot settle within the goals and the frame" | - | - | - | - | - | none |
| "a directive a round's change presses on" | - | - | - | - | - | none |
| "the goals and the frame" | - | - | - | - | - | none |
| "an Out of Scope item" | - | - | - | - | - | none |
| "a direct edit" | - | - | - | - | - | none |
| "a new branch" | - | - | - | - | - | none |
| "a construct's close call" | - | - | - | - | - | none |
| "the choice after passes that did not converge" | - | - | - | - | - | none |
| "acknowledging a review lapse or deciding its outcome" | - | - | - | - | - | none |
| "the step back" | - | - | - | - | - | none |
| "the close of a set of steers" | - | - | - | - | - | none |
| "another audit or the commit" | - | - | - | - | - | none |
| "an audit's bypass" | - | - | - | - | - | none |
| "a full audit's sub-scopes" | - | - | - | - | - | none |
| "an unfinished audit" | - | - | - | - | - | none |
| "whether to archive a cited brief" | - | - | - | - | - | none |