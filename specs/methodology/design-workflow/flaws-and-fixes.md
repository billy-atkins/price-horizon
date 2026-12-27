## Flaws and Fixes

A finding a check keeps is sorted by the questions:
- what is wrong;
- what its fix changes;
- after the apply, where the finding lies.

The questions are answered in that order, and each answer reads the one before. Each question has its own set of answers. The glossary ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) defines the flaws, the nit and the fixes. This file says how to tell which answer fits a finding.

A fix changes the design plan or the applied work. Each part of the design plan decides something:

**Reference Key:** Part \
**Required:** Decides

| Part | Decides |
|---|---|
| a goal | the outcome the user needs |
| a case | what the change governs |
| a principle | the approach the change takes |
| a Frame Outcome | what the change achieves |
| a step | the places its What names and the states its Objectives hold |

### What Is Wrong

A kept finding is a design flaw, an implementation flaw or a nit. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) sorts the finding. Where its fault lies tells a design flaw from an implementation flaw. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) confirms a design flaw by where its fault lies. A nit is told as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Nit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-nit) tells one.

A finding that is neither a flaw nor a nit takes no fix this file sorts. Such findings are:
- a finding dropped;
- a finding set aside;
- a review observation;
- an audit's finding the design did not cause.

### What a Fix Changes

A fix is a design fix, a step fix or a tactical fix, by what it changes in the design plan. What each question asks:
- **Changes what the goals or the frame decide?** Whether the fix changes what [`§ Flaws and Fixes`](#flaws-and-fixes) has a goal, a case, a principle or a Frame Outcome decide. A fix needing a decision the goals or the frame rule out or do not reach changes them too.
- **Changes what a step decides?** Whether the fix changes what [`§ Flaws and Fixes`](#flaws-and-fixes) has a step decide, within what the goals and the frame allow. A fix adding a place or a state to a step, or removing one, changes it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Changes what the goals or the frame decide?, Changes what a step decides?

| Changes what the goals or the frame decide? | Changes what a step decides? | Kind of Fix |
|---|---|---|
| true | - | design fix |
| false | true | step fix |
| false | false | tactical fix |

A fix that only writes what the design plan already decides changes no step. Such a fix writes what a goal, a case, a principle, a Frame Outcome or an Objective decides. It decides nothing more than a means the steps leave to the apply. It changes no step even where no Objective states the decision, since the design plan has made it.

A fix that serves a result a goal or a case states, but needs a decision no part of the design plan makes, adds a state to a step. A case the frame's Scope names and the steps miss takes such a fix.

The apply may create a file or a folder beneath a directory a step's What names. Renaming that file or folder changes no step. The new name keeps to the naming rule of [`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes). No step decides the name, as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) has it.

A step's Objective may quote wording or a name as the user chose it. A fix rewording what the Objective quotes changes what that step decides. The quoted wording is a state the Objective holds.

The fixes pair with the flaws. A design flaw's fix changes what the goals or the frame decide. The design's steps are revised from the changed goals or frame only where the change reaches them. An implementation flaw's fix leaves those decisions standing, and this section's table tells whether it is a step fix or a tactical fix. An implementation flaw whose fix must change what the goals or the frame decide is a design flaw. Its verdict is confirmed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a design flaw's confirmed.

Every fix, whatever its kind, is a revision at its unit, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it. A tactical fix is made at every place its defect stands.

#### A Passage Left False Outside the Bound

A change can leave a passage false outside the steps' bound, which [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) sets. What each question about the passage asks:
- **After the apply?** Whether the passage is found after the apply.
- **Inside the frame?** Whether the passage lies inside the frame.
- **Only writes what the design plan decides?** Whether the passage's fix only writes what a part of the design plan already decides.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** After the apply?, Inside the frame?, Only writes what the design plan decides?

| After the apply? | Inside the frame? | Only writes what the design plan decides? | The Fix |
|---|---|---|---|
| false | true | - | brings the passage into the bound, adding its place to a step's What |
| false | false | - | takes the route [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#a-place-outside-the-frame) gives the place |
| true | - | true | adds no place to a step's What, and joins the apply's changes though the bound does not name the passage |
| true | - | false | is a design fix or a step fix, as [`§ Flaws and Fixes § What a Fix Changes`](#what-a-fix-changes) tells one, and sends the design back |

### Where a Finding Lies After the Apply

After the apply, a finding over applied work lies in the design plan or in the applied work, or is handed on. What each question asks:
- **In a file the design's Scope lets it change?** Answered as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) answers it.
- **Handed on by the frame?** Answered as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) answers it.
- **Kind of Fix.** The kind of the finding's fix, as [`§ Flaws and Fixes § What a Fix Changes`](#what-a-fix-changes) gives it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - Kind of Fix: [`§ Flaws and Fixes § What a Fix Changes`](#what-a-fix-changes)

**Conditions:** In a file the design's Scope lets it change?, Handed on by the frame?, Kind of Fix

| In a file the design's Scope lets it change? | Handed on by the frame? | Kind of Fix | Lies In |
|---|---|---|---|
| false | - | - | handed on |
| true | true | - | handed on |
| true | false | "design fix", "step fix" | the design plan |
| true | false | "tactical fix" | the applied work |

See example [`§ Flaws and Fixes § Where a Finding Lies After the Apply § Example of placing a finding the frame already decides`](#example-of-placing-a-finding-the-frame-already-decides).

What follows from where a finding lies:
- A finding lying in the design plan sends the design back, as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has a send-back.
- A finding lying in the applied work is fixed in place, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has a tactical fix made.
- A finding handed on is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles it.

#### Example of placing a finding the frame already decides

##### Example Introductions

**Records:**
  - **Name:** placing-a-finding-the-frame-already-decides \
    **Purpose:** Example to follow \
    **Expected Behavior:** Place a finding in the applied work and fix it in place, where its fix meets an outcome the frame states and no Objective states.

##### Specimen

A design's Frame Outcome states that every route a timetable names opens with its first departure. No step's Objective states it. The applied guide opens one route with its second departure, and the post-apply review reports it. The goals and the frame hold, and the fault is in the applied work. So the finding is an implementation flaw. Its fix changes nothing the goals or the frame decide. It changes no step either: the Frame Outcome already decides the first departure, so the fix adds no Objective. It is a tactical fix, and the finding lies in the applied work. The builder fixes the guide in place. The design is not sent back.
