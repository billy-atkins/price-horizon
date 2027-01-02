## Autopilot

The autopilot ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) stands a level above the workflows whose calls it answers. It changes none of their State Machines or other logic constructs. This file holds the autopilot's rules once, for every workflow with an autopilot. It holds a table for each such workflow, giving each call of the user's beside the action the autopilot takes for it. The design workflow's table stands in [`§ Autopilot § The Design Workflow's Calls`](#the-design-workflows-calls).

### Enabling and Disabling

The user enables the autopilot on a design, or disables it, in one word. A call the autopilot settled before it was disabled stands as it was settled. As it is disabled, the user is shown what [`§ Autopilot § What the User Is Shown at the End`](#what-the-user-is-shown-at-the-end) has shown.

The design's log records each enabling, each disabling and each call the user answers while the autopilot is enabled, at a stop or on the user's own word, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has each entry appended. So a reader of the log alone tells each call the autopilot settled from each call the user made.

#### The Autopilot on a Design

The autopilot on a design is enabled or disabled:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| disabled | the user answers every call | true | false |
| enabled | the autopilot answers each call its workflow's table gives an action for | false | false |

**Table Name:** Transitions

| From | To | Trigger | Guard | Why |
|---|---|---|---|---|
| disabled | enabled | the user enables the autopilot | the user has agreed to the goals and the frame of the design's current major version | The autopilot makes its choices within them. |
| enabled | disabled | the user disables the autopilot | none | |
| enabled | disabled | the design starts a new major version | none | The user authorized decisions within the prior agreement. The new version needs an agreement of its own. |

### What the Autopilot Leaves to the User

The autopilot takes a call's action only where that action can be taken within the goals and the frame. A call it takes no action for stops the work for the user, whether the workflow's table gives its action as none or the action would leave the goals or the frame. The builder brings the call with its recommendation, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought. The autopilot stays enabled through each stop, and the work goes on under it once the user answers.

### What the User Is Shown at the End

The autopilot's work is shown to the user where the design's work reaches its commit's waiting state, [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). It is shown too wherever the autopilot is disabled, whatever disables it. The user is shown all together:
- what each approval the autopilot gave would have shown, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) has each approval shown;
- each observation kept while the autopilot was enabled, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has one kept.

### The Design Workflow's Calls

These calls govern ordinary delegation. Only an explicit user instruction can interrupt under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval).

Each call [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § The User's Calls`](/specs/methodology/design-workflow/design-refactor-refine.md#the-users-calls) lists stands here once, or is read as a call that does. Beside it stands the action the autopilot takes for it while the autopilot is enabled on the design. The rule holding each call settles the call as it always does. The autopilot gives the answer the action names, where the user would otherwise give it.

The condition named The call holds one of the user's calls. The call a finding is read as is decided by [`§ Autopilot § The Design Workflow's Calls § The Call a Finding Is Read As`](#the-call-a-finding-is-read-as).

**Would reopen a frozen plan?** True only after explicit direction, when the call would change the frozen plan, its intent or the authorization to apply it. Corrections within that authorization stay in the applied files.

Ask the remaining conditions only of a fix.
- **A goal requires its fix?** Whether its Settlement's Required By names the goals, alone or with the rules, and one of its Justifying Goals is a goal the design holds ([`specs/methodology/working-files/checks-report/settlement.md § Settlement § Requirements`](/specs/methodology/working-files/checks-report/settlement.md#requirements)).
- **A rule requires its fix?** Whether its Settlement's Required By names the rules, alone or with the goals.
- **After the apply?** Whether the design's apply has begun.
- **Its fix changes the design plan?** Asked as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) asks it.
- **Tertiary?** Asked as that section asks it.
- **Every goal delivered without it?** Whether every goal the design holds is still delivered with the line removed at its root, or with the steps revised so the work needs no such fix.

A fix made in place after the apply is made and approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has one made and approved. Where a rule requires a fix, the autopilot never judges the finding wrong. Before the apply, such a fix comes to the autopilot only where [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) makes it the user's. Any other is the builder's to make in the round's change, and the plan's approval carries it.

An annotation that stops the work is one [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has stop it for triage.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Would reopen a frozen plan?, The call, A goal requires its fix?, A rule requires its fix?, After the apply?, Its fix changes the design plan?, Tertiary?, Every goal delivered without it? \
**Annotations:** Why \
**Input Values:**
  - The call: "a design flaw", "a kept observation's triage", "a fix the user decides", "a finding the builder cannot settle within the goals and the frame", "a directive a round's change presses on", "a post-apply review's finding lying in the design plan", "the route of a problem the design did not cause", "the goals and the frame", "an Out of Scope item", "a direct edit", "a new branch", "an annotation that stops the work", "a canon change an application design needs", "where a decision about other work goes", "a change the builder did not write and no entry logs", "the migration of a standing table", "abandoning a design", "the model and effort of a review", "a construct's close call", "the plan's approval", "the applied result's approval", "a harmless nit after the apply", "the choice after passes that did not converge", "acknowledging a review lapse or deciding its outcome", "the step back", "the close of a set of steers", "the audit to run", "a canon design's research of the application", "another audit or the commit", "an audit's bypass", "an unfinished audit", "whether to archive a brief a design refers to"

| Would reopen a frozen plan? | The call | A goal requires its fix? | A rule requires its fix? | After the apply? | Its fix changes the design plan? | Tertiary? | Every goal delivered without it? | The Autopilot's Action | Why |
|---|---|---|---|---|---|---|---|---|---|
| true | - | - | - | - | - | - | - | return the decision to the user and keep the plan frozen | Only the user can change the authorized intent. |
| false | "a fix the user decides" | true | - | false | - | - | - | approves it under that goal, its User Decision `approved under its goal` | |
| false | "a fix the user decides" | true | - | true | false | false | - | has it made in place, its User Decision `carried by the approval` | |
| false | "a fix the user decides" | true | - | true | false | true | - | approves it under that goal and has it made in place, its User Decision `approved under its goal` | |
| false | "a fix the user decides" | true | - | true | true | - | - | sends the design back, its User Decision `sent back` | |
| false | "a fix the user decides" | false | true | false | - | false | - | has it made in the round's change, its User Decision `carried by the approval` | |
| false | "a fix the user decides" | false | true | true | false | false | - | has it made in place, its User Decision `carried by the approval` | |
| false | "a fix the user decides" | false | true | true | true | false | - | sends the design back, its User Decision `sent back` | |
| false | "a fix the user decides" | false | true | - | - | true | true | removes the line at its root, its User Decision `remove at the root` | |
| false | "a fix the user decides" | false | true | - | - | true | false | none | |
| false | "a fix the user decides" | false | false | false | - | - | true | revises it away: the steps are revised in the round's change so the work needs no such fix, its User Decision `carried by the approval` | |
| false | "a fix the user decides" | false | false | true | false | - | true | revises it away: the applied work is revised in place so it needs no such fix, its User Decision `carried by the approval` | |
| false | "a fix the user decides" | false | false | true | true | - | true | sends the design back, its rework revising the steps so the work needs no such fix, its User Decision `sent back` | |
| false | "a fix the user decides" | false | false | - | - | - | false | none | |
| false | "a post-apply review's finding lying in the design plan" | - | - | - | - | - | - | sends the design back, its rework revising the steps | |
| false | "the route of a problem the design did not cause" | - | - | - | - | - | - | keeps it as an observation, its Recommended Triage the route the builder recommends | |
| false | "a kept observation's triage" | - | - | - | - | - | - | asks none: the observation waits for the user's review at the end | |
| false | "the model and effort of a review" | - | - | - | - | - | - | the builder's own model, at medium | A Scope's default effort is a recommendation the user weighs against its cost. No user is there to weigh it, so every review takes one moderate setting. |
| false | "the audit to run" | - | - | - | - | - | - | the targeted audit alone, over the design's required sub-scopes | It checks what this design changed. |
| false | "a canon design's research of the application" | - | - | - | - | - | - | leaves the research out | The application impact is assessed separately across canon changes. |
| false | "the plan's approval" | - | - | - | - | - | - | approves the plan, with the apply, at its offer after a round that judged the whole design and found no design flaw | |
| false | "the applied result's approval" | - | - | - | - | - | - | approves it | |
| false | "a harmless nit after the apply" | - | - | - | - | - | - | leaves it to stand | |
| false | "a design flaw" | - | - | - | - | - | - | none | |
| false | "a finding the builder cannot settle within the goals and the frame" | - | - | - | - | - | - | none | |
| false | "a directive a round's change presses on" | - | - | - | - | - | - | none | |
| false | "the goals and the frame" | - | - | - | - | - | - | none | |
| false | "an Out of Scope item" | - | - | - | - | - | - | none | |
| false | "a direct edit" | - | - | - | - | - | - | none | |
| false | "a new branch" | - | - | - | - | - | - | none | |
| false | "an annotation that stops the work" | - | - | - | - | - | - | none | |
| false | "a canon change an application design needs" | - | - | - | - | - | - | none | |
| false | "where a decision about other work goes" | - | - | - | - | - | - | none | |
| false | "a change the builder did not write and no entry logs" | - | - | - | - | - | - | none | |
| false | "the migration of a standing table" | - | - | - | - | - | - | none | |
| false | "abandoning a design" | - | - | - | - | - | - | none | |
| false | "a construct's close call" | - | - | - | - | - | - | none | |
| false | "the choice after passes that did not converge" | - | - | - | - | - | - | none | |
| false | "acknowledging a review lapse or deciding its outcome" | - | - | - | - | - | - | none | |
| false | "the step back" | - | - | - | - | - | - | none | |
| false | "the close of a set of steers" | - | - | - | - | - | - | none | |
| false | "another audit or the commit" | - | - | - | - | - | - | none | |
| false | "an audit's bypass" | - | - | - | - | - | - | none | |
| false | "an unfinished audit" | - | - | - | - | - | - | none | |
| false | "whether to archive a brief a design refers to" | - | - | - | - | - | - | none | |

#### The Call a Finding Is Read As

Which call a finding is read as is decided by its answers to the questions:
- **Caused by the design?** Whether the design caused what the finding reports. A problem it did not cause is brought to the user with its route, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has it.
- **A call of its own?** Whether the finding is one a call names: a design flaw, a finding the builder cannot settle within the goals and the frame, a directive a round's change presses on, or a post-apply review's finding lying in the design plan.
- **The user's to decide?** Whether the user decides the finding's fix. A finding over applied work that is not the builder's to fix in place is one, settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Caused by the design?, A call of its own?, The user's to decide?

| Caused by the design? | A call of its own? | The user's to decide? | Read As |
|---|---|---|---|
| false | - | - | the route of a problem the design did not cause |
| true | true | - | the call naming it |
| true | false | true | a fix the user decides |
| true | false | false | no call, since the fix is the builder's |
