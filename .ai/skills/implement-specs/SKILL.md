---
name: implement-specs
description: Design and write the code that carries the application specs out. Use when specs have been applied and the code must follow them, the first time or after they change. Use it when governed code is to be written, fixed or restructured, the tests that check a spec among it. Use it too when wiring must connect governed code. It plans the code from the specs as a design document whose steps state outcomes, and takes the plan through Design, Refactor, Refine, a validation review and an adversarial review for the user to approve or steer. At the apply it writes the governed code with its app-spec annotations, the tests among it, and the wiring. It then makes its self-review, and takes the code through a post-apply review, the user's review and `audit-spec-implementation`'s audit.
---

# Implementing the specs

The specs say what the code does. This skill writes the code that does it. It starts where `design-specs` ends, from applied specs. It designs the code and the tests that bring the specs to life, as `design-specs` designs a change to the specs. Once this skill's best effort is exhausted, `audit-spec-implementation` audits the code, as `audit-specs` audits the specs.

The steps guard against:
- a unit doing more or less than the spec it cites;
- a citation higher or lower than what the unit carries out;
- governed code changed with no spec behind the change;
- wiring that carries out a rule no spec states.

Using this skill, you are the builder (`specs/methodology/glossary/glossary.md`). `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work` names the sections that set your work, the order of your work and when you stop for the user.

## Workflow

Take each step where this Workflow names it. `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps` holds the steps every design takes, and this Workflow cites each by its section. What a step adds to its citation is for a design changing code.

The actions the steps name are flags of `.ai/skills/implement-specs/scripts/implement-specs.py`. Take in what each action reports, and each refusal, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The workstack actions print a design of another skill's plans folder as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document [Part: Name]` has it named.

Each step runs in the phase its work belongs to (`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`). A step deciding what the code does runs on the design's plan steps, before the plan's approval. A step writing the code, or checking what was written, runs at the apply. `§ Workflow § Stop at annotations out of sync` runs when it says, as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps` has such a step run.

**When the user interrupts.** Take in the instruction under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Use `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work` for `--direct-apply`. For a waiting application use `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`.

Where a shared step has a part taken through the skill's drafting steps again, that is `§ Workflow § Write the design § Draft Each Step`, for each step among the parts.

### Start from the entry point

Read the opening text of `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`, which says how its steps are read. Then take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking Up the Work`, when you start the work and each time you resume it.

### Start from the specs

Design the code from the specs as they stand, the first time or after they change, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code` has it. Write code only from specs that stand applied.

Before you act on a design, new or taken up, free it by `§ Workflow § Free the design before any other act on it`. Record and release dependencies as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` directs, including a dependency on the specs this code will carry out.

A change to what governed code must do that no spec yet states goes to the specs first, as `specs/methodology/code.md § Changing Code` has it. Code written ahead of its spec is code no spec governs.

### Free the design before any other act on it

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Freeing the Design`. For a new design, copy `.ai/skills/implement-specs/references/design-document-form-template.md` into `.ai/plans/implement-specs/`. Its Scope is `code`, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code` has it. Freeing it first has the code designed against the specs it will carry out, not the specs it was first drafted from.

### Record the work as it happens

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work`, from here to the design's end:

    python .ai/skills/implement-specs/scripts/implement-specs.py --log-entry <design-document> history-started
    python .ai/skills/implement-specs/scripts/implement-specs.py --check-activities <design-document>

### Write the design

Write the design as the persona `specs/methodology/spec-placement/personas.md § Personas` gives the code. Then find what it carries out:
- Hold it to one product module, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § One Product Module` has it.
- Read fresh what `specs/methodology/spec-placement/product-module.md § A Product Module` has a change to that module's code read. Read it in the order `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` sets. Follow a section's citations rather than loading whole files beyond the module.
- Locate the work, and assess any missing decision, as `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` directs.
- Before planning the work, run `--show-authoring-skills`. Take in the report under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Follow `specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills` for the tasks in the specs.
- Check readiness to plan against the module and `specs/methodology/spec-placement/environments.md § Environments`. Bring each gap to the user under `§ Workflow § Sort each steer, and each gap you find`.

The planning decision uses these facts.
- **Module gap?** Is there a gap in the module's specs, including any specification the code needs that no file states?
- **Local environment?** Do the specs give a local environment?
- **Tasks complete?** Does the local environment provide build, lint and test tasks?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Module gap?, Local environment?, Tasks complete?

| Module gap? | Local environment? | Tasks complete? | Action |
|---|---|---|---|
| true | - | - | Stop for the gap in the module's specs |
| false | false | - | Stop for the missing local environment |
| false | true | false | Stop for the missing tasks |
| false | true | true | Continue planning |

Agree on the goals by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Agreeing on the Goals`.

Research the sweep of the specs and the code by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep`. For a change to code:
- Ask a search for citers of each spec section the code carries out. It finds the annotations of the code carrying the section out, so the codebase is not read to find them.
- Ask a search by terms of each term the change names, in whatever form it takes.
- Ask a search by meaning of each rule the code carries out.

Write the frame by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Writing the Frame`. Agree on it by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Agreeing on the Frame`.

#### Draft Each Step

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Drafting a Step` for each step. Have each of its Objectives state what the applied code does for the specs it carries out, or what its tests check, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code` has it. So an Objective names no unit and no annotation.

Check the plan by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Checking the Plan by Script`. Hand anything the script cannot decide to a cold agent, by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Cold Agent's Report`. Record a search you run for your own check by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording a Search`.

### Stop at annotations out of sync

Whenever you meet existing annotations, while writing the design or the code, read them against `specs/methodology/code.md § Changing Code`. That section says when they stop the work, what the user decides and when the work resumes. Take in each annotation a check reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Present each annotation that stops the work to the user:
- Give its file, its line and what it fails, the rule in `specs/methodology/code.md` or the spec it no longer matches.
- Ask for the call as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.
- Record the dependency and wait as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has it.

Resume once that design finishes. Free this design by `§ Workflow § Free the design before any other act on it`, and go on against the code and the specs as they then stand.

### Sort each steer, and each gap you find

Draft the design of the code and the tests from the specs on your own, for the user to approve or steer, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § The Builder Designs, the User Steers` has it.

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking In a Steer` as the user gives each steer.

Sort each steer once you record it, as `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § The Builder Designs, the User Steers` sorts it, into one this design takes and one a design changing the specs takes. Where a steer could be either, ask the user, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked. Record a steer another design takes where `specs/methodology/working-files/steering-decision.md § Steering Decision § A Decision About Other Work` has it recorded. Follow the dependency procedure in `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` when work must wait.

Bring the user each gap you find:
- A spec the code needs that no file states is a gap, since `specs/methodology/code.md § Changing Code` has such a change start in the specs.
- `specs/methodology/spec-placement/product-module.md § A Product Module` says what is a gap in the module's specs.
- `specs/methodology/spec-placement/environments.md § Environments` says what is a gap in the local environment.
- `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` says what your account of a gap names.

Offer to open a linked design for the gap through `.ai/skills/design-specs/`. Follow `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Problem the Design Did Not Cause` for a dependency.

At any step, bring the user each other problem by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Problem the Design Did Not Cause`.

### Design, Refactor, Refine, then the reviews

Take the design through `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking the Design Through Its Reviews`, state by state. Some of its states take a step of their own:
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § The Builder's Own Findings`, for what your pass or your self-review finds.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Round's Settling`, once a review hands its report back.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Report's Stamp and Its Entry`, as the settling of each check ends.

Refine the steps by reading each cited spec against what their Objectives state the code does for it. No step has the code do more than those specs state, as the Design Plan Steps row of `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code` has it. No wiring carries out a rule a spec states, as `specs/methodology/code.md § Governed Code and Wiring Code` tells wiring from governed code.

### Ask for approval

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Asking for Approval` at awaiting approval.

### Write the code

At the start of each writing session on a task, including a resumed session, run `--show-authoring-skills`. Take in the report under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Follow `specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills` for the work at hand.

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Writing What the Steps Call For`, writing each step's code.

Use these questions to decide whether a change needs a gap decision before the shared writing step applies.
- **Within the steps?** Do the approved steps hold the change?
- **Unspecified behavior?** Would the change have governed code do something no spec states?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within the steps?, Unspecified behavior?

| Within the steps? | Unspecified behavior? | Action |
|---|---|---|
| true | - | Apply the shared writing step |
| false | true | Bring the gap to the user under `§ Workflow § Sort each steer, and each gap you find` before making the change |
| false | false | Follow the shared writing step for a change outside the steps |

The rules give each part of the code its form:
- `specs/methodology/code.md § Citing the Specs From Code` gives each unit of governed code its app-spec annotations, how narrow they are and where they sit.
- `specs/methodology/code.md § Governed Code and Wiring Code` tells the wiring that connects the units, which carries no annotation.
- `specs/methodology/code.md § Tests` gives the tests that check the specs, and what each cites.
- `specs/methodology/code.md § Changing Code` has the code you write in American English.

As you write, run the targeted form of the local environment's test tasks on the tests citing the specs the code carries out, as `specs/methodology/spec-placement/environments.md § Environments` has it. Take in a failing test as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Change governed code only through this design, as `specs/methodology/code.md § Changing Code § The Route of a Change` has it.

### Check what you wrote, then the post-apply review, the audit and the commit

Once every unit is written, run every build, lint and test task of the local environment before anyone checks the work, as `specs/methodology/spec-placement/environments.md § Environments` has it. That section also says what to present where the specs give no such tasks. Take in a failing task as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Then take the applied work through `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking the Applied Work Through Its Reviews`, state by state. The settling and stamping steps `§ Workflow § Design, Refactor, Refine, then the reviews` names are due there too. An annotation breaking `specs/methodology/code.md § Citing the Specs From Code` is settled there as the scripts' other findings are.

The audits then come before the finish:
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Running the Owed Audits`, at auditing.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Finishing the Design`, at awaiting the commit, and at a send-back or an abandonment.
