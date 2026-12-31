# Designing application specs

These are the steps a change to the application specs owes beyond the Workflow of `.ai/skills/design-specs/SKILL.md`. `.ai/skills/design-specs/SKILL.md § Workflow § Fork on the kind of specification` says how they join it.

## Workflow

**Start from the shared slice.** During `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, begin reverse engineering with the shared files at the technical root. Verify what exists and identify gaps. Identify the projects and tests for each known capability under `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`. At the start of each slice, run `--save-question-baseline <design-document> <slice>` with a distinct lowercase name for this slice. Check the result under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. A retry keeps the starting inventory in the design's scratch space.

**Reference Key:** File \
**Required:** Evidence, Rule

| File | Evidence | Rule |
|---|---|---|
| `stack.md` | Code, tests, exclusions and dependencies | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` |
| `environments.md` | Where and how each part builds, runs and is tested | `specs/methodology/spec-placement/environments.md § Environments` |
| `project-structure.md` | Projects involved and the boundaries the work crosses | `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` |

**Follow each result.** During `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change` for each capability slice, start with the survey brief's leads and relevant items from `Left Open`, where available. Look for additional behavior in the paths you read. Apply `specs/methodology/spec-placement/product-or-technical.md § Product or Technical` to each result. Follow it across projects, including a command or configuration outside an established code root where it affects the result. Reading a source as evidence gives no authority to edit it.

**Verify the running behavior.** During `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, record the paths, conditions and effective settings supporting each current claim in the research. Follow what executes, including commands, failure paths and overrides. Check that a setting is used. A comment, a default displaced by an override or an assumption about an external service cannot prove the result. Test a general claim against every case it covers. Identify unsupported claims and discrepancies under `specs/methodology/spec-placement/product-or-technical.md § Product or Technical`. Continue with what the evidence establishes.

**Explain the product effect.** During `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, present the product assessment under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`. Trace each result to its product coverage under `specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`. Challenge a conclusion of no effect by trying to name someone who depends on a different result.

**Agree on the project's structure.** When the design establishes or revises the repository's code projects, trace each project's responsibilities during `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`. Agree on the arrangement with the engineer in that same step. `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` sets what the arrangement holds. Bring each unresolved technical decision, with the placement it affects, to the engineer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call brought. Take in the engineer's response under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`.

**Hand a change needing the canon to the canon.** At `.ai/skills/design-specs/SKILL.md § Workflow § Fork on the kind of specification`, or wherever the work finds a rule of Spec of Record wrong or missing, hand what the canon needs to the canon rather than working around the rule. `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds § A Canon Change the Application Work Needs` decides where that change is made, and whether this design waits for it. Take it to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.

**Name its capability domain.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Decide its altitude, and its file`, for a product capability, apply `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` first. Then apply the test in `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` for subfolder versus root file, and for whether content standing alone takes a file of its own.

**Record doubts as you go.** When a known result appears wrong, include the question about intent during `.ai/skills/design-specs/SKILL.md § Workflow § Record what the specs rely on but have not decided` under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`.

**Compare the product and technical accounts.** During `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, have research compare each result with both accounts under `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep`. Assess the comparisons under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Include each area needing change in the step's What under `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`. A missing promise can require product prose and scenarios even when the mechanism needs no change.

**Plan the scenarios.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, state in a step's Objectives what the capability's scenarios cover once the change is applied. State it by its meaning, never as a list of the scenarios the apply adds or changes, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective` has an Objective state an outcome. Cover what `specs/methodology/acceptance-scenarios.md § Deciding What to Write` asks. For changes to existing scenarios or their prose, follow `specs/methodology/acceptance-scenarios.md § Keeping a Scenario and Its Prose in Sync`.

**Check the product effect again.** At self-review during `.ai/skills/design-specs/SKILL.md § Workflow § Refactor and refine, then the reviews and the approval`, test the assessment of the product effect under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`.

**Establish the project's structure.** During `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, establish the shared files first when deriving specs from code. Fill gaps in the stack under `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`. Fill gaps in the environment descriptions under `specs/methodology/spec-placement/environments.md § Environments`. Record the approved arrangement under `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`. Extend the mapping to projects and tests as each slice establishes more.

**Describe the project's authoring choices.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, follow `specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills` when creating or revising the technical stack, even for a change to a task description alone. Read the whole stack across its files as a new reader would.

**Check for an existing open question.** During `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, check whether the question about intent is already recorded before applying `specs/methodology/spec-placement/open-question.md § Open Question`.

**Write the scenarios.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, write each scenario in the form `specs/methodology/acceptance-scenarios.md § Acceptance Scenarios` gives. For a decision about using a scenario in place of a construct, follow `specs/methodology/acceptance-scenarios.md § Why a Scenario Is Not a Modeling Construct`.

**Record an abbreviation the application coins.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, apply `specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`.

**Check what an added statement changes.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, hold each sentence the text adds to `§ Adding a statement changes which rules apply to it`.

**Keep both accounts connected.** During `.ai/skills/design-specs/SKILL.md § Workflow § Synchronize whatever restates what you changed`, keep the product and technical accounts aligned under `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`. Link the files and passages under `specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`.

**Offer later review.** At the close of each reverse-engineering slice, including the last, apply `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`. Before finishing the design or releasing its working files, run `--save-question-comparison <design-document> <slice>` and then `--check-question-slice <design-document> <slice>` with the same name to check the total, additions and coverage by owning spec. Assess both results under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Use the checked output for the engineer's review offer. In this step, verify that the explanation of each consequence follows from the question's provisional answer and impacts. The engineer can confirm the behavior, choose a change or leave it open.

## Adding a statement changes which rules apply to it

Conventions here are often conditional. `specs/methodology/acceptance-scenarios.md § Deciding What to Write` exempts a guarantee stated *only* in a cross-cutting file from needing a scenario under each capability relying on it. See example `§ Adding a statement changes which rules apply to it § Example of copying a cross-cutting guarantee into a capability`.

Before adding a sentence, check which conventions currently apply because of where the fact is *not* stated. `§ Workflow` checks each added sentence this way. Citing the existing statement rather than restating it usually keeps the condition intact and owes nothing further. Citing it is also what `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` asks for.

### Example of copying a cross-cutting guarantee into a capability

#### Example Introductions

**Records:**
  - **Name:** copying-a-cross-cutting-guarantee-into-a-capability \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Cite the shared guarantee where the capability relies on it. \
    **Warning Sign:** The guarantee's words stand in both the cross-cutting file and the capability. \
    **Consequence:** The capability now makes a promise of its own that no scenario tests.

#### Specimen

The capability copies the shared guarantee and supplies no local scenario.

## Hand product decisions back

For placement and wording apply `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § The Builder's Calls [Call: where a passage sits and how it reads]`.

The user decides the product promises under `specs/methodology/spec-placement/personas.md § Personas`. Bring each choice the work requires as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` directs. For a suspected defect with known behavior, follow `§ Workflow` for recording the doubt and offering review later.
