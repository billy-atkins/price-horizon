# Designing application specs

These are the steps a change to the application specs owes beyond the Workflow of `.ai/skills/design-specs/SKILL.md`. They are read from that Workflow's fork, in the order the Workflow reaches the last step each joins. Each names the step it joins, or, where it decides and writes, the deciding step and the writing step.

## Workflow

**Hand a change needing the canon to the canon.** At `.ai/skills/design-specs/SKILL.md § Workflow § Fork on the kind of specification`, or wherever the work finds a rule of Spec of Record wrong or missing, hand what the canon needs to the canon rather than working around the rule. Hand it on as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has a change needing both kinds split. Take it to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked. During an approved application apply, keep to the approved work. The user decides whether to spawn or log the canon change. Before apply, follow the dependency and reopening rules in `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` and the waiting rule in `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`.

**Decide which spec it belongs to.** Before `.ai/skills/design-specs/SKILL.md § Workflow § Decide its altitude, and its file`, decide it by `specs/methodology/spec-placement/product-or-technical.md § Product or Technical`. Before stating a change to a technical file, read the product files whose `technical-specs` name it, per `specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`.

**Name its capability domain.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Decide its altitude, and its file`, for a product capability, apply `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` first. Then apply the test in `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` for subfolder versus root file, and for whether content standing alone takes a file of its own.

**Establish the project's structure.** When the design establishes or revises the repository's code projects, trace their responsibilities and agree on the arrangement with the engineer during `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, following `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`. Bring each unresolved technical decision to the engineer with the placement it affects. During `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, record the approved arrangement in the dedicated technical spec.

**Update the scenarios in the same pass.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, state in a step's Objectives, by its meaning, what the capability's scenarios cover once the change is applied, never a list of the scenarios the apply adds or changes, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective` has an Objective state an outcome. Cover what `specs/methodology/acceptance-scenarios.md § Deciding What to Write` asks, so a scenario keeps in step with its prose as `specs/methodology/acceptance-scenarios.md § Keeping a Scenario and Its Prose in Sync` has it. Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, write each scenario in the form `specs/methodology/acceptance-scenarios.md § Acceptance Scenarios` gives. A scenario never stands in for a construct, per `specs/methodology/acceptance-scenarios.md § Why a Scenario Is Not a Modeling Construct`.

**Record an abbreviation the application coins.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, record it once, beside its term's definition, and nowhere else, per `specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`.

**Link a product file to the technical files building it.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, research the product files whose capability a technical file the step changes now fulfills, as `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change` has research handed off. Take in the research's report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Name each in the step's What as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has a What name an area. Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the references`, link them, per `specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`.

**Keep the counterpart in sync.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, research the counterpart of each spec the step changes, as `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change` has research handed off. Take in the research's report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Name each counterpart in the step's What as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has a What name an area. Within `.ai/skills/design-specs/SKILL.md § Workflow § Synchronize whatever restates what you changed`, keep a product spec and its technical counterpart naming each other and aligned, per `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`.

## Adding a statement changes which rules apply to it

Conventions here are often conditional. `specs/methodology/acceptance-scenarios.md § Deciding What to Write` exempts a guarantee stated *only* in a cross-cutting file from needing a scenario under each capability relying on it. See example `§ Adding a statement changes which rules apply to it § Example of copying a cross-cutting guarantee into a capability`.

Before adding a sentence, check which conventions currently apply because of where the fact is *not* stated. Citing the existing statement rather than restating it usually keeps the condition intact and owes nothing further. Citing it is also what `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` asks for.

### Example of copying a cross-cutting guarantee into a capability

#### Example Introductions

**Records:**
  - **Name:** copying-a-cross-cutting-guarantee-into-a-capability \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Cover the capability's own promise with a scenario. \
    **Warning Sign:** The exemption requires the guarantee to appear only in the cross-cutting file. \
    **Consequence:** The capability now makes an untested promise.

#### Specimen

The capability copies the shared guarantee and supplies no local scenario.

## Hand product decisions back

Some forks are craft and yours to settle: where content goes, how a rule is worded, whether to cite or restate.

Some are not. The decisions about the thing being specified are the user's, per `specs/methodology/spec-placement/personas.md § Personas`. Present the options and their consequences, recommend one, and let the user decide. Settling these quietly inside a proposal is how a specification acquires facts nobody chose.
