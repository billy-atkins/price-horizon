---
name: design-specs
description: Propose or revise a specification, the canon or the application specs, as a design document under .ai/plans/design-specs/, a plan whose steps state outcomes, and write its text at the apply. Use when adding or changing a capability, a guarantee, a mechanism, a rule, a term or a skill, when reconciling two documents that disagree, when closing a gap an audit or review found, or when taking a change through Design, Refactor, Refine. Use it too for a Refactor and Refine cycle over specs that have landed, the canon's or the application's, the whole or a part. Its Workflow cites each rule at the step applying it and forks into a reference for the kind of specification changed. It also covers the failures that recur in the work, duplicating a rule that already has a home, distorting a fact while compressing it, and citing a heading that does not exist.
---

# Designing specifications

Every fact has one home, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it. Most defects introduced here are not wrong statements. They are true statements written in a second place.

That is the difficulty. A sentence you are about to write is almost always correct on its own terms. The question is never "is this true" but "is this already stated, and is this where it belongs."

This skill does not restate the project's conventions, since restating them would be the same defect the skill exists to prevent. It says where the conventions are, and what recurs when applying them.

Using this skill, you are the builder (`specs/methodology/glossary/glossary.md`). `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work` names the sections that set your work, the order of your work and when you stop for the user.

You are one of a team. Before any step of `§ Workflow`, read `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § One Team` for who is on it. Read `specs/AGENTS.md § Constitutional Principles § Work for the Outcome` for what each gives the work.

## Workflow

For any follow-up operation use `manage-follow-ups` under `specs/methodology/working-files/follow-up.md § A Follow-up`. For a reference to a brief, follow `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs`.

Each step runs in the phase its work belongs to, and the steps read in the order a design's work runs (`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`). The steps through `§ Workflow § Refactor and refine, then the reviews and the approval` run before the plan's approval: they decide what changes, state it as each step's outcome, and check the plan. The steps from `§ Workflow § Write the text in the form the rules give it` on run at the apply: they write the text and check what was written. Where a decision has text to write, the deciding step states it in a plan step's Objectives, and a writing step writes it. A step saying when it runs, as `§ Workflow § Bring each problem the design did not cause to the user, with its route` does, runs then.

### Start from the entry point

Read `specs/AGENTS.md`, then `specs/methodology/glossary/glossary.md`, as `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` has a reader start. Read a directory's `index.md` before working in it, as `specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope` has it. Each time you resume the work, read `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work` again, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has it.

### Read no commit history for why the files say what they say

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` bars the commit history as a source for how or why the files came to say what they say, and names what stays open to you. The bar covers a `git log` of a file or a word, and any change of a commit your design's own work did not make.

### Free the design before any other act on it

For a new design, copy `.ai/skills/design-specs/references/design-document-form-template.md` into `.ai/plans/design-specs/`, and fill in its header as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has each field. Its Version is worked out as `specs/methodology/working-files/design-document/designs-version.md § The Design's Version` has it. Its Scope is one `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` lets it declare.

Before any other act on a design, run `--check-design-names` on it, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work` has the check come first. A kept observation's triage alone waits on no freeing, as `specs/methodology/working-files/kept-observation.md § Kept Observation` has it. Take in what the check reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Read the report before anything is written, since a misspelled name reads as a gone design.

Act on what it reports:
- Where it reports the design's own Status, bring it to the user and write the state the user names, as `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through` has it. Every action writing the design refuses it until then.
- Where it reports a name of a finished or gone design, free the design by `--free-design`, which writes what `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design` gives.

Freeing a design whose goals are agreed cuts short the work resting on the old foundation:
- Stop each researcher and reviewer still working on it, on no call of the user's.
- Settle each check of it whose settling has not ended as cut short for a changed foundation, as `specs/methodology/working-files/checks-report/check-ending.md § Check Ending` has it.
- Decide each of its findings as `specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions` has a finding a changed foundation takes.
- Append its entry.

The design then begins again at framing, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment` has a design made afresh for a changed foundation. Draft the links from each earlier goal to the rebuilt goals by `--draft-admissions`. Explain for each link the surviving question and its premises, as `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward` has an earlier question carried. Hand what the action lists for research to a cold agent, as `§ Workflow § Frame the change` has research handed off. A design freed before its goals are agreed goes on from its Problem.

Write no design but the one you are working, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has it. `--show-workstack` lists each design waiting to be freed, and each finished design not yet archived.

### Record the work as it happens

Once the design's names are checked and any freeing they call for is done, record `history-started` for a new design, or for a log without that entry. Record it before the next workflow event, as `specs/methodology/working-files/design-log-entry.md § Design Log Entry` has earlier evidence read.

    python .ai/skills/design-specs/scripts/design-specs.py --log-entry <design-document> history-started

Append each entry of the design's log through `--log-entry`, at each occurrence `specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended` gives. `specs/methodology/working-files/design-log-entry.md § Design Log Entry` gives the fields of each kind. Take in each refusal as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records` gives each activity's Subject and Value, says which of them the script writes, and says how a handoff names its destination. Write the ones left to you as `Subject=<identity>` and a `Value=<detail>` for each required detail, after the other fields.

Run the activity check when you resume the work, before you release temporary evidence, and before archival. Run it too after an interrupted validation. It writes nothing and reports a validation whose outcome no entry records. The next `--check-design` or `--stamp-validation` records that outcome before it validates.

    python .ai/skills/design-specs/scripts/design-specs.py --check-activities <design-document>

It checks the history by `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`. Take in each problem it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Resume at the decision due from the milestones it reports, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work` orders them. Resolve any doubt about a milestone before relying on it.

### Frame the change

Declare the design's Scope before any file is edited, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has the Scope declared. The Scope settles which reference you read, by `§ Workflow § Fork on the kind of specification`. Read that reference here, since its steps join this Workflow's from this step on.

A design taken up with its goals or its frame not yet stated has them stated, and agreed to as they then stand, before its drafting goes on. Set the design's Status as `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through` moves it, here and at each step that moves it.

Read the Problem again before you propose goals in a major version of the design, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has it read against the files and against the user's own words. Those words are the ones the design's Source and its steers quote. Judge the Problem by `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`. Bring the user the Problem as it then stands with the goals you propose. Keep the places you read, since your first self-review of the major version records the reading.

Agree the goals with the user:
- As you draft each goal, weigh another way to achieve it against the result the user needs, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has it.
- Record each goal as `specs/methodology/working-files/design-goal.md § Design Goal` has one.
- Append the `goals-agreed` entry as the user agrees to the goals, before any check's entry.
- Record each answer the user gives to a framing question as a steer, by `§ Workflow § Record each steer and apply it`.

Name each design this design depends on in its Depends On Designs, the one record `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` gives a dependency. Learn what a design this one links to decides from `--show-design`, and never open that design. Take in what the showing reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check § What Another Design Decides` sets this, and how to go on where the showing names a field as missing or not valid. State what this design assumes of a design it names in the frame's cases and principles, as the Design Frame row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it. Cite only what `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's Citations Read` lets a design cite. So cite nothing a design you depend on has yet to write.

Research the sweep before the frame goes to the user. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` sets what the sweep covers and how each goal is searched. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound` sets the files it covers. Start from the user's own words. Where the user asked for every place of a kind, choose Searches that find the places, never a list of your own. Choose each Search by its question, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § The Search a Question Takes` has it, and ask it of the search `.ai/skills/search-spec-of-record-scope/` runs:
- Ask a search for citers of each place the change touches.
- Ask a search by terms of each term the change defines or redefines.
- Ask a search by meaning of each rule the change states, and of the canon the design follows.
- Ask a search of code structure for the code holding a structure.
- Ask of the working files apart, by a search naming them.
- Where the change reaches a script, or a file of the canon a script reads a form from, ask of the fixture files too, before the steps are drafted. `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture` says how a fixture is found. Name each fixture file written in that form, and the tests reading it, in the What of the step changing them.
- Choose too the places you know to read.

Hand the Searches and the places to a cold agent, or divide them by area among several, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § Shared Research` has research shared. Start each agent with the research brief alone, its blanks filled as `specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief` has them. Give the agent the goals for each place and each Search. Take each report up by `§ Workflow § Verify mechanically § A Cold Agent's Report`, once you have checked its preview as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands` has it checked. After the first sweep, follow the citers of each changing area until no new affected place remains, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has it, and again for reach a correction adds. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has the user's agreement alone create no research assignment.

Read each Read Assessment as `specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment` has one. Take the assessments into the frame's Assessed Areas as `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area` has each recorded, with its contributing goals and its original report. Bring the user each area the design would leave out that `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has brought to the user.

Write the frame, each part naming the goals it rests on, as `specs/methodology/working-files/design-document/frame-part.md § Frame Part` has it:
- Record each case of its Scope as `specs/methodology/working-files/design-document/frame-part.md § Scope Case` has one.
- Record each principle of its Approach as `specs/methodology/working-files/design-document/frame-part.md § Approach Principle` has one.
- Record each of its outcomes as `specs/methodology/working-files/design-document/frame-part.md § Frame Outcome` has one.
- Record the sweep's method in the frame's Scope, as the Design Frame row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it.
- Ask `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]` of its principles.
- Ask `specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]` of each case, principle and Frame Outcome.

The frame chooses no rule's form, since `§ Workflow § Check whether a construct applies before writing prose` chooses it at the apply. A design bringing specs to the canon's forms may meet prose that needs a structured form under `specs/methodology/modeling-constructs.md § When to Use Which`. Where that prose stands in text the design's steps rewrite, settle it as the design's own breach. Bring other such prose to the user by `§ Workflow § Bring each problem the design did not cause to the user, with its route`.

Take the proposal through `§ Workflow § Refactor and refine, then the reviews and the approval`, up to its settled round. Then explain the reviewed proposal to the user and ask for agreement, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has it. Take in each adjustment the user gives as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Apply it, and review the revised proposal before presenting it again. Append the `frame-agreed` entry as the user agrees. Draft the steps only after that.

Once the user agrees to the goals and the frame, the user may enable the autopilot, and disable it later, as `specs/methodology/autopilot.md § Autopilot § Enabling and Disabling` has it. Record the agreement before you append `autopilot-enabled`. While the autopilot is enabled, each call this Workflow brings to the user is answered as `specs/methodology/autopilot.md § Autopilot` has it answered. A call `specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User` leaves to the user stops the work.

Where the work wants a new branch, propose it, and create it only as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A New Branch` has it approved.

### Bring each problem the design did not cause to the user, with its route

At any step of this Workflow, bring the user each problem the work turns up that the design did not cause, with the route `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own § The Route the Builder Recommends` gives it. Ask for the call as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked. The design's own breach is no such problem: settle it where `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own` sends it.

Two such problems have rules of their own:
- Code that a change to the specs leaves out of sync is split off, as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it.
- A tertiary finding, or a change reaching a tertiary place, stops the work as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage` has it. `specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions` gives the options for it.

Make the route the user chooses as its home has it made:
- A widening of the goals takes the route of a set of steers, by `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Applying a Set of Steers`.
- A spawned design's text is shown to the user and approved before you write it, as `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own` has it. Give it the context `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder` has a spawned design carry.
- A spawned design this one cannot finish without is named in its Depends On Designs, and the work then waits as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has it.
- A follow-up is logged through `manage-follow-ups` under `specs/methodology/working-files/follow-up.md § A Follow-up`.
- What the design leaves out is an item of its Out of Scope, brought, approved and cited as the Out of Scope row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has it.

Judge each observation you notice outside any check as you notice it. Where the user should be made aware of it, write its record in the design then, as `specs/methodology/working-files/kept-observation.md § Kept Observation` has it. Take in each review observation a check reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Keep it, or not, by `specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`, its Recommended Triage following the route you recommend. Record each triage as the user gives it.

### Record each steer and apply it

Take in each steer the user gives as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart` tells a steer from the user's other words. Record it in the design's Steering Decisions when `specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded` has it recorded. Quote the user's words and set the steer's Changes, as `specs/methodology/working-files/steering-decision.md § Steering Decision` has its fields. Set its Type as `specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type` has it.

Gather the steers into a set, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers` has a set gathered, weighed and closed:
- Confirm a set changing the goals or the frame with the user first, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Applying a Set of Steers` has it.
- At its close, bring the user the work still open, each with your recommendation to stop or continue it, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers § Work at a Set's Close` has the calls made.
- Settle each check stopped after it handed back findings, stating that it was cut short at the set's close, and append its entry before the set's own.
- Append the set's one `steer` entry as the set closes, with the fields `specs/methodology/working-files/design-log-entry.md § Design Log Entry` gives it.
- Hand off the research the set needs.
- Once the work continued is handed back, rebuild the design once, from the highest part the set changes, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts` has it. `--show-dependents` lists the parts to rebuild. Rerun `§ Workflow § Fork on the kind of specification` through `§ Workflow § Verify mechanically` for each.

Record a decision the user gives about other work where the work is held, never only in your own memory. `specs/methodology/working-files/steering-decision.md § Steering Decision § A Decision About Other Work` says where that is, and what to ask the user first.

### Fork on the kind of specification

Every design declares a Scope, and this skill forks on it, as `specs/AGENTS.md § Writing specs` has it. A reference holds the steps only its kind of change owes. Its steps stand in the order the Workflow reaches the last step each joins. Each names the step it joins or, where it decides and writes, the deciding step and the writing step. A Refactor and Refine cycle (`specs/methodology/glossary/glossary.md`) also reads `.ai/skills/design-specs/references/refactor-and-refine-existing-specs.md`.

#### Which Reference a Design Reads

The Scope row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` gives the Scope its values.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope, Edits the project's root `AGENTS.md`? \
**Input Values:**
  - Scope: "application-specs", "canon-specs", "code", "documentation", "other"

| Scope | Edits the project's root `AGENTS.md`? | What the Design Reads |
|---|---|---|
| "application-specs" | - | `.ai/skills/design-specs/references/app-specs.md` |
| "canon-specs" | - | `.ai/skills/design-specs/references/canon-specs.md` |
| "code" | - | `.ai/skills/implement-specs/`, in place of this skill |
| "documentation" | - | neither reference |
| "other" | true | `.ai/skills/design-specs/references/canon-specs.md`, whose step on adding or changing a skill holds both `AGENTS.md` files to agent-agnostic instructions |
| "other" | false | neither reference |

A change needing both kinds is split, as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it. A canon change finds what it leaves in the application specs by `.ai/skills/design-specs/references/canon-specs.md § Workflow`. An application change needing the canon hands that need on by `.ai/skills/design-specs/references/app-specs.md § Workflow`.

### Take up the persona of what the design changes

Write as the persona `specs/methodology/spec-placement/personas.md § Personas` gives each specification, or the documentation, that the design changes. The persona's judgment then shapes the change from its first draft rather than arriving with a review.

### Find the fact's existing home

Search before drafting, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it, by the search `.ai/skills/search-spec-of-record-scope/` runs. `§ Search for the fact before drafting the sentence` says what to search for. Search for what cites a place too. Ask of the operative files, and of the fixture files or the working files by a search naming them.

A search for what a change reaches or what the design must follow is research, handed off as `§ Workflow § Frame the change` has research handed off. Its Searches are recorded in that judgment's report. A search you run for your own check, a tactical fix's among them, is recorded in the report of the pass or the self-review it runs in, as `specs/methodology/working-files/checks-report/search.md § Search` has a Search recorded. Name its file in `searches/builder/` of the design's folder, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder` places it.

If the fact has a home, the work is a citation, plus what `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` asks of a citing place. In that case `§ Workflow § Decide its altitude, and its file` and `§ Workflow § Record what the specs rely on but have not decided` do not apply. `§ Workflow § Check whether a construct applies before writing prose` still applies to each passage the work adds or changes that states part of a rule (`specs/methodology/glossary/glossary.md`).

### Decide its altitude, and its file

`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail` decides index versus architecture versus detail. `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` decides which file and which folder, whether content standing alone takes a file of its own, and where the file's row sits in its directory's `index.md`. `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain § Home of New Product Content` decides the domain new product content belongs to. `specs/methodology/spec-placement/product-module.md § A Product Module` gives the product module that follows from the domain.

Before the design plans a new section, file, domain or notation, hold it to `§ Never propose structure before proving the existing structure fails`.

### Record what the specs rely on but have not decided

Record it as an open question, as `specs/methodology/spec-placement/open-question.md § Open Question` has one, in the Objectives of the step whose text relies on it.

### Draft with the source file open

Read fresh each file anything is compressed from, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has a file read. Compare the compressed text against it clause by clause, by `§ Compression distortion`.

Before stating a step's outcome, research the rule's reach, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out` has the builder's zoom-out researched. Use a supported judgment already made for the same question, as `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward` has it used. Check each newly reached place before relying on a correction, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out` has it.

Rest the step on what the research found:
- Name the areas in its What, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has them named, each directory it creates a file or folder under among them.
- State its Objectives from the Read Assessments, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research` has a design built from them.
- Where the design retires wording, record it as `specs/methodology/working-files/retired-phrase.md § Retired Phrase` has one. Then run `--show-reach`, so the steps name every place the wording stands.

Draft what the step owes:
- Decide whether it owes a Draft, and of what review unit, by `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`. Diagnose and report a failed operation by the same rule.
- Write each Draft as a record of the type `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft` declares.
- For a keyed Place, write the Operation as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations` has it.
- Check the combined result of the step's Drafts as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands` has it, and each Draft against the step's Objectives.
- Run `--check-design`, which makes the validation review's checks, those of `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`. Settle each problem it reports before any review reads the plan. Take the problems in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Keep a list of the files you read for the drafting. The report of the Design, Refactor, Refine pass over the steps names them in its Reads, as `specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement` has a reading recorded.

### State each step as its outcome

Write each step as a record of the type `specs/methodology/working-files/design-plan-step.md § Design Plan Step` declares, in the design's Design Plan Steps. Write each of its Objectives as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective` has its text written. The What carries the places, and the apply writes the means. Have its Objectives and its Drafts cite the canon's home for each rule the step relies on and leaves as it is, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has the plan cite it. A step never lists what `specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective` holds true of every design.

A step's Draft holds text, so choose that text's form by `specs/methodology/modeling-constructs.md § When to Use Which` as you draft it.

Run `--check-design-form` as you write each part, while the rest of the design can still be unfinished. Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

### Verify mechanically

Run the script's checks of what the design cites and names, as part of your self-review, at drafting and before each validation:
- `--check-cited-headings` checks every heading the design cites, in the files `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's Citations Read` has a design cite. Every heading it reports missing is a finding of your self-review.
- `--check-scope` checks the places its steps' What names against its Scope.

Take in what they report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Copy none of their output into your report, since `--stamp-settled-report` runs them again and writes it there. A design citing a heading that does not exist misleads its reviewer and its writer, however sound its reasoning.

A design changing a working file's form keeps its own working files, its log among them, in the form in force until its apply, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` has it. So the checks in force validate its record, and it is never validated by hand. A design adding a form works as `specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding` has it. A design changing how the work is done is reviewed and settled as `specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding § A Design Changing the Process` has it.

Hand anything the script cannot decide to a cold agent, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment` has a judgment handed off. `§ Recall picks the direction; the file supplies the words` says which claims those are.

#### A Cold Agent's Report

A cold agent writes only the parts of its report that `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part` gives it. It checks them by `--check-handed-back` before handing the report back, as `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part` has them checked. The report stands in the design's folder at the path `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder` gives its kind. The brief of a judgment other than research names the report's form template, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment § What a Cold Agent Hands Back` has it. Each kind has its own:
- `specs/methodology/working-files/checks-report/research-report-form-template.md` is for research.
- `specs/methodology/working-files/checks-report/judgment-report-form-template.md` is for any other judgment.
- `specs/methodology/working-files/checks-report/review-report-form-template.md` is for a review.

Take the report up before settling it or, for research, before taking its assessments in:
- Run `--take-up-report`, which makes the checks `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part` gives it.
- Take in the report, and any refusal of it, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- Where the take-up or a later check refuses a part the agent wrote, return the report as `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow` has it returned. You change no part the agent wrote.

Settle a handed-off judgment when `specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round` has it settled. Then stamp its report and append its entry, by `§ Workflow § Refactor and refine, then the reviews and the approval § A Report's Stamp and Its Entry`.

### Refactor and refine, then the reviews and the approval

Take the design through `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`, in the states `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design` gives. The process holds three acts, each with its rule:
- `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Design` has the design made.
- `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Refactor` has it restructured.
- `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Refine` has it cut.

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles` gives each check its task and what it reads. Make each change a pass makes top-down, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts` has a change made. Rerun `§ Workflow § Fork on the kind of specification` through `§ Workflow § Verify mechanically` for each part you revise.

Before you hand off a question, run `--show-research` with the goal and the place it asks about, the place as one quoted argument. The action rebuilds the evidence from the original reports and prints its sources and any gaps. Judge whether the earlier question and its meaning still hold. Hand off only what is missing or uncertain, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research` has it.

What this skill adds at each state stands in the order a design's work runs:
- **Before a revision or review.** Run `--check-activities` before changing work, as `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review` has it. Take in a refusal as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and answer it as Readiness for Review directs.
- **Launching a review.** Append `review-started` before you start the reviewer, and start it only once the entry stands. `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review` also sets what a stopped attempt, a retry and a start missing or unearned take.
- **Design, Refactor, Refine of the steps.** At drafting, take the steps through the process. At changing, take each part the change moved, a steer's change among them. Read the design against its Problem too, and against the rules this Workflow's steps apply. Hold the work you add to the goals, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has it. Record the pass in its report, filled from `specs/methodology/working-files/checks-report/design-refactor-refine-report-form-template.md`, at `reports/design-refactor-refine/{n}.md` in the design's folder.
- **Your self-review.** After framing, and at the end of drafting and of changing, make the self-review `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review` sets, over the plan the preceding pass recorded. It sets every judgment to ask. Repeat the pass, and your reading, if the plan changes. Ask too whether each new section, file, domain or notation the plan adds passes `§ Never propose structure before proving the existing structure fails`. For goals and frame parts, record what `specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals` has owed. Record each check only you make, as `specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check` requires it, the first reading of the Problem among them. Trace each construct `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks` requires of a self-review before the apply. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism` sets how one is traced. Fill the report from `specs/methodology/working-files/checks-report/self-review-report-form-template.md`, at `reports/self-review/{n}.md`. Settle what it finds by `§ Workflow § Refactor and refine, then the reviews and the approval § Your Own Findings`.
- **Explaining a changed decision.** Use the worked case to tell the user how each finding was resolved, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown` has it told, a carried fix and the final change among them.
- **Offering a review's model and effort.** Offer them when `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort` has the user choose them. Offer two choices, each lettered with its default first. For effort: (a) the levels `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` gives the design's Scope before the apply and after it, each named in the offer, or (b) one other level for every review, named in the answer. For model: (a) the one you run on or (b) another model the user names. At launch, apply the choices as `specs/methodology/design-workflow/reviews-effort.md § A Review's Effort` has them applied.
- **The validation review.** At validating, run `--check-workstack` first, and put right what it reports of this design. Then run `--check-design` before an adversarial round, or `--stamp-validation` on the way to the user's approval, which stamps the design as `specs/methodology/working-files/stamp.md § A Stamp` has it. Take in what each reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design [States.State: validating]` routes a problem by what its fix changes, and none of those problems is a question for the user. `--show-validation` tells whether a design is still validated.
- **Starting the adversarial review.** At reviewing, start a cold agent with the brief `specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief` holds, naming the adversarial review. Run it on the model and at the effort chosen. Its report is `reports/adversarial-review/{n}.md` in the design's folder, `{n}` the number of the entry that will name it. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review` sets what it judges, each judgment with its check. It records its reading as `specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading` has it.
- **Settling a round.** At settling, settle the round by `§ Workflow § Refactor and refine, then the reviews and the approval § A Round's Settling`. Then, at changing, read the design fresh, and make the change top-down.
- **The step back.** Bring the user the step back where `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back` has one reached, with your recommendation and the work still open. Take in what brought you there as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back` gives the user's choices and what each does. Once the user has made the calls on the open work, settle each check stopped there or cut short that handed back findings. Have its report state how it ended, as `specs/methodology/working-files/checks-report/check-ending.md § Check Ending` has it, and append its entry. For a review stopped before its hand-back, record `review-stopped`. Append the `step-back` entry after those, and the `plan-approval` entry after it where the user approves the plan there.
- **A design reassessment.** Where the user chooses one at the step back, make its diagnosis as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment` has it made. Fill it from `specs/methodology/working-files/diagnosis-form-template.md`, at `diagnosis/{n}.md` in the design's folder. `specs/methodology/working-files/diagnosis.md § A Diagnosis` gives its form. Append the `design-reassessment` entry, which `--log-entry` checks by `specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]`. Then rebuild the design. The rebuild answers to the design's directives and never to an earlier agreement, as `specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type` has it.
- **Asking for approval.** At awaiting approval, show the user the plan as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown` has it shown. Ask for a choice of approved, approved and apply, not approved, or another round. The answer is then a word, and the user can approve a design and pause. Offer approved and apply only once `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through` would let the design move into applying. Take in the answer, and whatever the user says with it, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The transitions of `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design` give each answer's course. On an approval, log it as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval` has it. Then move the design's Status to approved as `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through` has it, since no action of the script moves it.
- **An approval that ends the review.** Take an approval the user gives anywhere else in the work as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval` has it.
- **A blocked design.** Work a design naming an unfinished design no further than `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` lets it go, and leave it waiting. `--log-entry` refuses each entry of work past that point.

#### Your Own Findings

Take each finding you make in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and settle it in this order:
- Settle it by `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`.
- Sort each finding the test keeps as `specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes` sorts one.
- Record its two indicators as `specs/methodology/working-files/checks-report/settlement.md § Settlement` has them.
- Order it, and trace its lineage, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage` has it. Give each departure from its writer its reason.
- Bring the user each fix `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is` gives the user.

#### A Round's Settling

`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round` sets how a round is settled. Take a round before the plan's approval and a post-apply round alike through these steps in their order, but for a step that names one of the two. Settle what the round reports first:
- Take the round's report up by `§ Workflow § Verify mechanically § A Cold Agent's Report`.
- Confirm each finding its writer marks a design flaw, before you sort it or bring the user any call of the round, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw` has it confirmed by research.
- Before you sort, read each goal beside the user's own words it was agreed from, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test` has it read. Then sort each item, and record each kept finding's two indicators.
- Sift each item sorted as a review observation, as `specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts` has it. Tell the user of each you keep as `specs/methodology/working-files/kept-observation.md § Kept Observation` has the user told, and go on.
- Mark each finding the test keeps as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not` has it marked.
- Order each finding, and trace its lineage, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage` has it. Give each departure from its writer its reason.
- Decide whose call each fix is, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is` has it. Bring the user those it gives the user before you propose any change there.
- Answer to the directives in your triage and your recommendations, never to an earlier agreement, as `specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type` has it.
- In a round before the plan's approval, read the runs of flaws, this round's flaws among them, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs` has them counted. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length` says what follows where one reaches its length, and when that cuts this round short.
- Decide how the round ended, and what that decides, by `specs/methodology/working-files/checks-report/check-ending.md § Check Ending`. State the ending in the report, as `specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed` has a report owe it.

Then settle the round at its causes, only where `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § When a Report Holds Causes` has its report hold them:
- Hand off the research `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group` has the round owe. Before the plan's approval, take its assessments into the frame's Assessed Areas. Then group the findings at their causes.
- Find the reach of the change you would propose, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out` has it found. Before the plan's approval that is research, handed off. After the apply it is none, and you read the reach fresh yourself.
- Weigh what the change adds, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh by the Goals` has it.
- Order each place the change reaches as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage` has it ordered. Stop at a tertiary place as that section has it.
- Weigh the steers the causes press on, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh the Steers` has it. `specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer` has a steer revised or brought.
- Run `--show-phase`, which prints the number of Misses in the phase's record, the reports `specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record` gives it.
- State the round's causes and its one change to the user, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose` has it, with each Miss of the round and that number shown.
- Write each Cause as `specs/methodology/working-files/checks-report/cause.md § Cause` has one.
- Write each of its Misses as `specs/methodology/working-files/checks-report/cause.md § Miss` has one.
- Write its Proposed Change as `specs/methodology/working-files/checks-report/cause.md § Proposed Change` has one.

Then end the settling, and make the change the round's ending gives it:
- Write only the parts of the report `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part` gives you.
- Stamp the report and append its entry, by `§ Workflow § Refactor and refine, then the reviews and the approval § A Report's Stamp and Its Entry`.
- Make the round's change whole across its reach, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole` has it.
- Prove the change as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove` has it.
- Settle a judgment handed off after the phase's last round as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § After the Last Round` has it.

#### A Report's Stamp and Its Entry

`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report` gives each report its parts. Write each record a part holds in the form of its own type:
- `specs/methodology/working-files/checks-report/finding.md § Finding` gives a finding.
- `specs/methodology/working-files/checks-report/finding.md § Report Evidence` gives each piece of a finding's evidence.
- `specs/methodology/working-files/checks-report/finding.md § Verdicts` gives a finding's verdict.
- `specs/methodology/working-files/checks-report/finding.md § Possible Fix` gives a finding's possible fix.
- `specs/methodology/working-files/checks-report/finding.md § Kinds of Fix` gives the kind of a fix.
- `specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment` gives the judgment of a goal.
- `specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment` gives the judgment of a frame part.
- `specs/methodology/working-files/checks-report/trace.md § Trace` gives the trace of a mechanism.
- `specs/methodology/working-files/checks-report/trace.md § Trace Path` gives each path a trace follows.
- `specs/methodology/working-files/checks-report/trace.md § Mechanism Outcomes` gives a trace's outcome before the apply.
- `specs/methodology/working-files/checks-report/builder-check.md § Builder Check` gives a check only you make.

Write each place a field holds as `specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places` has it. Then validate the report and log it:
- Run `--check-settled-report` as often as you like while settling, since it writes nothing.
- Run `--stamp-settled-report` as the settling ends. It stamps the report once its checks pass, as `specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp` has it.
- Append the check's entry through `--log-entry`, which reads the stamp and takes the counts by `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]`.

Take in what each reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks` holds the checks each kind of report is held to.

### Write the text in the form the rules give it

Move the design's Status to applying only once `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through` lets it, and append the `apply` entry. Then write each step's text, at `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: writing]`:
- Before writing it, zoom out as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out` has it at the apply. Make the searches `specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording` gives.
- Write the reach you find whole, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole` has a rule written. The user's approval of the plan authorizes it within the bound `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing` sets.
- Read each file fresh before you write into it, here and at each step after this one, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has a file read.
- Write from the files as they stand, the changes a send-back kept among them, as `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back` has it. Keep or remove each uncommitted change as `specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes` has it at the writing.
- Name each file or folder you create under `specs/` as `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` names one.
- Take what you write through Design, Refactor, Refine, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts` has it.

The writing may need a change the steps do not hold. `specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes` tells whether that change only writes what the plan already decides. Where it does, make it in place. Where it does not, the plan cannot be delivered as its steps state it, so take that finding to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked. `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` has the design sent back where the user places the finding in the plan.

Take in an edit the user makes as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit` tells it apart. Check it as `specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: user edit]` has it checked.

The rules give each part of the text its form:
- `specs/methodology/modeling-constructs.md § Fields` gives a field.
- `specs/methodology/spec-style/markdown.md § Bold Lead-ins` gives a bold lead-in.
- `specs/methodology/spec-style/markdown.md § Emphasis` gives emphasis.
- `specs/methodology/spec-style/markdown.md § Literal Text` gives literal text.
- `specs/methodology/spec-style/markdown.md § Blank Lines` places each blank line.
- `specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct` chooses between records and a Basic Table for an entry of a repeated kind, or a closed set's members.
- `specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts` says where a number is kept.
- `specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation` says which abbreviation is spelled out.
- `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence` holds each sentence stating a rule to one case.
- `specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why` says where a rule's why is owed, and where it sits.
- `specs/methodology/spec-placement/design-decision.md § Design Decision` says which choices the change settles earn a record, those made in a steer or in resolving an open question among them.

### Check whether a construct applies before writing prose

At the apply, as you write each rule's text, `specs/methodology/modeling-constructs.md § When to Use Which` decides whether a passage is a construct or prose, and which construct it is. The decision covers routing too, however the routing reads. Gather a rule's passages before counting its facts, as `specs/methodology/modeling-constructs.md § When to Use Which § A Rule's Passages` has a rule read whole. The form is chosen as you write, whatever a step's Draft held, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft` has it.

Other sections decide what is left:
- `specs/methodology/modeling-constructs.md § Defining Constructs § Form or Prose` tests a rule standing in a construct section's prose.
- `specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct` decides which of a Decision Table, records and a Basic Table a table is.
- `specs/methodology/modeling-constructs.md § When to Use Which § A Configured Instance` decides the same where a construct's rows, states or steps are the system's data.
- `specs/methodology/modeling-constructs.md § When to Use Which § Combining Constructs` decides how one construct hands its work to another.
- `specs/methodology/modeling-constructs.md § Constructs` gives the form each construct is written in.

A close call, where either answer is arguable, is the user's. Bring it as a choice with your recommendation, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.

### Write the references

Cite a section as `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation` has it. Refer to any other text as `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Referring to Other Text` has it. `specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed` decides whether a citation may point where it does. `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` governs any heading added or retitled.

### Synchronize whatever restates what you changed

`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync` says what is kept in sync with a change. This step decides at `§ Workflow § State each step as its outcome` and writes at the apply.

As you state a step, research each passage and diagram restating what it changes, as `§ Workflow § Frame the change` has research handed off. Take in what the research reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Name each such place in the step's What, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has an area named.

At the apply, bring each of them in step with the text you wrote. A section you changed that a diagram renders cites that diagram, wherever the diagram sits, so the diagram to check again is named in the text you just wrote. Draw or render a diagram through `.ai/skills/author-mermaid-diagram/`, as `specs/methodology/diagrams.md § Diagrams` has it. Check it again as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has it checked, from its source and from its render.

Once the steps are written, settle the `index.md` row of each file and subdirectory the design added, removed or changed, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles` has the rows settled:
- Run `--show-index-rows <design-document>`, which lists the entries under each `index.md`.
- Start one cold agent for each `index.md`, with the brief `specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief` holds, its blanks filled. The list gives its Entries.
- Take in each summary returned as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- Record each return as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment § What a Cold Agent Hands Back` has it recorded.
- Log a row changed outside the steps' bound as a `direct-edit` entry naming its places, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits` has it.

### Strip drafting residue, and write clearly

Hold the text you wrote to the rules on how a finished spec reads:
- `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like` names the drafting residue to remove.
- `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language` says when a comparison is kept.
- `specs/methodology/spec-style/clear-prose.md § Clear Prose` has prose its primary reader understands on the first read.

Hold each name the text coins to `§ Names carry claims`, and each figure it quotes to `§ Numbers stated in passing`.

### Check what you wrote, then the post-apply review, the audit and the commit

Work the apply in the states `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` gives. Before the applied self-review and each pass, run `--prepare-assignment` on the report, and make the readings it assigns, as `specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]` has them owed. Account for each assigned judgment in the report's Check Inventory and Check Evidence Records before testing, as `specs/methodology/working-files/check-evidence.md § Check Evidence` has it.

What this skill adds at each state stands in the order the states run:
- **What the user says.** At every state of the apply, take in what the user says as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Act on it as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § What the User Says at the Apply` has it.
- **The scripts over what you wrote.** Once the text is in, run `--refresh-links`. Run `--check-constructs` on each file within the steps' bound that holds a construct the writing changed, and `--check-work`, `--check-retired-wording` and `--check-changed-files` on the design. Take in each finding as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and read it against the diff of the altered files. Settle it as `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval` has a finding of the applied work settled.
- **Your self-review of what you wrote.** Make it before the post-apply review, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review` has it. Read a spec by the methods `specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks` lists. Read code by the methods `specs/methodology/code-reading-checks.md § Code Reading Checks` lists. Record where the work delivers each goal, step Objective and Frame Outcome, as `specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record` has it. Trace each construct `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks` requires of a self-review over applied work. Record each Builder Check `specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check` requires, a differential test of each changed script among them. Settle what you find by `§ Workflow § Refactor and refine, then the reviews and the approval § Your Own Findings`, and record where each finding lies as `specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies` has it.
- **The tests.** Finish the semantic review first, then leave the run to `--stamp-settled-report`, which runs the tests once its other checks pass. `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run` says which tests run. Select the affected tests and offline agent evals as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage` directs. Write or change an agent evaluation as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Agent Evaluations` has it. Take in a failing test as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- **Your passes.** Make each fix at proving the fixes, whether a check of the applied work or the user's feedback calls for it. Read each file it touches fresh first, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has a file read. Zoom out as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out` has it at the apply. Write the fix whole across its reach, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole` has it, and in place, as `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply` has it. Then make your passes over the fixes, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review` has a pass made. Each pass is recorded, stamped and logged as a self-review. Run `--show-phase` for the run of passes, which `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs` counts.
- **The choice after the passes.** At choosing after the passes, bring the user the choice `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]` gives, with your recommendation and its reason. Append its `passes-choice` entry.
- **Starting the post-apply review.** Before each post-apply review starts, run `--check-self-review`, which refuses the start by `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`. Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and make the fresh self-review a refusal asks for. Once it reports no problem, append `review-started`, and start a cold agent with the brief `specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief` holds, naming the post-apply review. Run it on the model and at the effort chosen. Its report is `reports/post-apply-review/{n}.md` in the design's folder. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review` sets what it reads and judges. It records its reading as `specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading` has it.
- **Settling the post-apply round.** Settle it by `§ Workflow § Refactor and refine, then the reviews and the approval § A Round's Settling`, and make its change at proving the fixes. The frame stands frozen, so record your reading at settling in the round's Settling Reads, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group` has it in a post-apply round. Say in each mark's Settlement where its findings lie. Bring each finding lying in the design plan to the user, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has it. `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` routes the work from there.
- **The user's review.** At user reviewing, show the user the applied result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown` has it shown, with the post-apply review's entry and report. Ask for a choice of approving the applied result, another round, or feedback, each taking the course the transitions of `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` give it. Take in the answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Make feedback into a tactical fix, prove it by your passes, and show the applied result again.
- **Resume the audits.** At auditing, run `--check-audits` to learn which audits are owed, by `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]`. Take its results in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Use the request numbers and paths it reports at `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`.
- **Choose the audit's scope.** Run `--show-audit-choice DESIGN`, and recommend a targeted run from the base revision it shows. For a specs run, targeted or full, settle the sub-scopes as `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles` has it, and check them by `--show-audit-choice DESIGN SCOPE ...`. Take the result in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- **Request each run before it starts.** Before any step of the run, append its `audit-requested` entry, with an unused neutral path for the report. For code, name a path under `.ai/tmp/audit-spec-implementation/` and run `--log-entry DESIGN audit-requested Audit=code "Audit Kind=targeted" "Audit Report=FILE"`. For the specs, name a path under `.ai/tmp/audit-specs/`, use `Audit=specs` and add `"Settled Sub-scopes=SCOPE1;SCOPE2"`. For a full run use `"Audit Kind=full"`. Answer a refusal before the run starts, under `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request`. The runner uses the request's path to place the test output in the design's folder.
- **Start each audit once.** Once the request is logged, give the run what `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given` gives it, and nothing more. The report destination is the request's path. `--show-audit-choice` prints the base, and the full code audit's report where one stands. Give the audit of code to a cold agent, with the skill's name, `audit-spec-implementation`. Run the audit of the specs yourself, as `.ai/skills/audit-specs/` has an audit run, with its settled sub-scopes as `--sub-scope` and, for a targeted run, its base as `--base REVISION`. Run each audit on the model and at the effort chosen.
- **Record the outcome.** Take each confirmation in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome` selects the event. Run `--log-entry DESIGN EVENT Request=audit-requested-{n}` with that event and the request's number.
- **Bring an unfinished audit to the user.** Where the specs audit's `audit-completed` entry holds judgments unanswered, bring the user the choice `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit` gives, with the judgments its report names. Take in the user's choice as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Record it by `--log-entry DESIGN audit-unfinished-call Request=audit-requested-{n} "Audit Choice=CHOICE"`. Request the audit again where the user chose a run.
- **Settle each completion once.** Take each audit's report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Read and triage each finding as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit` has an audit read. Settle each finding with the user by the Decision Table of `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`. Settle the rest of each finding the table keeps by `§ Workflow § Refactor and refine, then the reviews and the approval § Your Own Findings`. Sift each observation as `specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts` has it. Tell the user of each you keep as `specs/methodology/working-files/kept-observation.md § Kept Observation` has the user told, and go on.
- **Stamp and log the triage.** Write the triage from `specs/methodology/working-files/checks-report/audit-triage-report-form-template.md`, each audit finding with its own Finding and each observation under its original key. Name the request's Audit Report, and nothing else, as the run its Reads settle. Validate it by `--stamp-settled-report`. Run `--log-entry DESIGN audit-triaged Request=audit-requested-{n} Model=MODEL Effort=EFFORT "Led To=STATE"` with the request's number, the model and effort the audit ran at, and the next state. `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` routes the work from there.
- **Check the reading, then each owed audit.** At awaiting the commit, run `--check-self-review`, as `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: commit-offered-after-the-last-reading]` has it. Run it again as you act on the user's approval of the commit. Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and where the work moved on, prove it by passes before going on. Then run `--check-audits`, and follow `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]` for each audit it names.
- **Record a bypass only on the user's word.** Take a bypass in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Settle any outstanding request as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]` has it. Then run `--log-entry DESIGN audit-bypass Audit=specs`, or its `Audit=code` counterpart, and run `--check-audits` again.
- **Bring the choice to the user.** Once `--check-audits` passes, show the user each settled audit, or its bypass, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown` has it shown. While the autopilot is enabled, show with it what `specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End` has shown. Recommend another audit or the commit, say why, and ask the user to choose, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]` has the choice made. Take in feedback given there as at the user's review.
- **A send-back.** A design sent back to in-progress keeps its changes in place, as `specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back` has it. One that comes to name an unfinished design in its apply is sent back too, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` routes a blocked design. Let a check then running run to its settling and its entry, and make no fix and no pass. Append the `entered` entry of the move with the Reason `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: entry reason]` gives it. `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: consecutive send-backs]` says which send-backs count in the run, and the script counts them. Where the run reaches its length, bring the user the step back.
- **An abandonment.** Revert, keep or leave each uncommitted change of an abandoned design as `specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes` has it at an abandonment.
- **The commit.** On the user's go-ahead, commit the design's changes at `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: committing]`, as one commit whose message `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing` gives. A project with no version control commits nothing, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply` routes it. Then move the design's Status to complete.
- **The archive.** As the design finishes, complete or abandoned, follow `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Cited Briefs` for the briefs it cites. Then archive the design by `--archive-design`, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has a finished design archived. Delete none of its files by hand.

## Search for the fact before drafting the sentence

Search before drafting. Once a paragraph is written, an editor is more likely to look for a place to keep it and overlook an existing home for the same fact. Both copies can read correctly until one is edited.

The search is cheap and mechanical. Take the fact's distinctive nouns as Searches by terms. Take the fact stated in a sentence as a Search by meaning, which finds it where other words say it. Check every result of both against existing answers to the question, since only a gap needs a new judgment. If an assessment finds a document already covering the subject, read it before writing anything, even when you are confident it says something different.

`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` says what to do when you find a home, and how to choose one for the first time.

**Your own recent work is not exempt.** A document you edited earlier in the session is searched and read like any other, by `§ Recall picks the direction; the file supplies the words`.

## Compression distortion

An overview, a diagram and any passage saying in its own words what another says can each assert something their source does not. Before you write or revise one, read `specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`, which names the ways a compression goes wrong. Compare each clause with the source beside it, as `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check` has the source read.

## Never propose structure before proving the existing structure fails

New sections, new files, new domains, new notation. Each is expensive, hard to remove later, and the most satisfying thing to write. That is how a Rube Goldberg machine gets built where the aim is elegance (`specs/methodology/glossary/glossary.md`).

Before proposing any, name the existing home that would have to receive the content, and say why it cannot. If you cannot name one, you have not looked hard enough. A proposal that starts from new structure and reasons toward it will always find the reasoning. The self-review of `§ Workflow § Refactor and refine, then the reviews and the approval` checks that the design says so of each new structure it plans.

The tests are already written:
- `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` tests whether a subject area earns a subfolder, and whether content standing alone takes a file of its own.
- `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` tests whether a domain exists at all.
- `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` tests whether a bold lead-in should become a heading.
- `specs/methodology/modeling-constructs.md § Defining Constructs § Form or Prose` tests whether a construct's own tables take a new column, field or form. The construct's section is the existing structure, and its prose fails only where that test says it does.

The strongest disconfirming question is whether the thing is ordinary. A capability every comparable system has, one a reader assumes without being told, rarely deserves its own home. What deserves stating is the part that is *not* ordinary. A generic affordance plus one unusual property is usually one sentence about the unusual property, not a file about the affordance.

## Recall picks the direction; the file supplies the words

Recall is the right instrument for deciding where to go: which file probably holds this, what shape the change takes, which rule governs, whether the fact likely already has a home. Being wrong there costs one lookup, and the lookup corrects it.

Recall is never the source for anything written down. A quotation, a heading path, a count, a claim that a file does or does not say something: each of those is read from the file at the moment of writing it, not recalled from having read it.

The reason is the one `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` gives for reading fresh before any work.

When this has gone wrong, the tell is that the *direction* was right and the *text* was not: the correct file, named with a heading it does not have. That pattern is the signature. It means a design can be wholly sound in substance and cite what is not there.

**One instrument for each half.**

**What is mechanically decidable goes to the script.** `.ai/skills/design-specs/scripts/design-specs.py` verifies cited heading paths with `--check-cited-headings`, a design document's structure with `--check-design`, and the constructs a file holds with `--check-constructs`. They are separate checks because each kind of claim is made apart. A design can hold its form while every heading it cites is wrong, and applied text can cite rightly while its constructs leave a case unmatched. See example `§ Recall picks the direction; the file supplies the words § Example of checking the form while missing incorrect headings`. A count goes to a script too, or to a search whose result gives it.

**What needs judgment goes to a cold agent.** Whether a section states the rule attributed to it, and whether "nothing in the project says X" is true: no script decides these. Re-reading your own work does not decide them either, for the reason `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review` gives. While drafting, that cold agent's check is a judgment the builder hands off. Over the whole design, the check is the adversarial review, then the post-apply review and an audit, each as its record in `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles` has it.

### Example of checking the form while missing incorrect headings

#### Example Introductions

**Records:**
  - **Name:** checking-the-form-while-missing-incorrect-headings \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Verify every cited heading independently of document form. \
    **Warning Sign:** The form passed without resolving the citations. \
    **Consequence:** The proposal addresses the wrong sections.

#### Specimen

Several incorrect headings reached a reviewer in a single revision. The proposal passed its other checks.

## Names carry claims

A term smuggles in whatever its ordinary meaning implies. A word suggesting rhythm implies recurrence. A word suggesting configuration implies something holds a setting. A word suggesting choice implies an actor who chooses.

When naming anything, state the claims the word makes beyond your definition and confirm each is true. `§ Workflow § Strip drafting residue, and write clearly` checks each name the design coins this way. When reviewing an existing name, ask what a reader would assume from the word alone, then check whether the document supports it. Renaming is cheap before citations exist and expensive after, since `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` has every citation move with the heading.

Sometimes the answer is no name at all. If a distinction has two values that work as adjectives on something already named, the axis may not need a noun. Inventing one creates a thing readers expect to be able to set.

A term Spec of Record itself would give a meaning of its own is a change to the canon, made by `.ai/skills/design-specs/references/canon-specs.md`.

## Numbers stated in passing

A figure quoted to support an argument gets believed and reused, including by you. A count from a quick search usually counts something adjacent to the claim: occurrences of a character rather than of the construct containing it, lines rather than matches, files rather than instances.

Verify a number before stating it, or state none. `§ Workflow § Strip drafting residue, and write clearly` checks each figure the text quotes. An argument needing a specific count to work is an argument needing the count to be right.

## Decline explicitly

A proposal silently omitting something looks identical to one that never considered it, and the next reader raises it again.

When the design's own words could be read to include a change you reject, say so and why in an item of the design's Out of Scope, as the Out of Scope row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has an item. A change nothing in the design could be read to include takes no item. When work is real but the design does not take it in, bring it to the user by `§ Workflow § Bring each problem the design did not cause to the user, with its route`. A statement that something was deliberately left alone is worth as much to the next reader as the changes.

## Verifying a proposal

The checks of `.ai/skills/design-specs/scripts/design-specs.py` are flags, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` has a script's checks. The exit status is 0 when every check passes, 1 when one finds a problem, and 2 for a usage error, so a run can gate a proposal. Take in what each check reports, and each refusal, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The step of `§ Workflow` running a flag says when to run it.

    python .ai/skills/design-specs/scripts/design-specs.py --check-cited-headings <proposal>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design-form <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-scope <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-audit-choice <design-document> [<sub-scope> ...]
    python .ai/skills/design-specs/scripts/design-specs.py --check-constructs <spec-file>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-dependents <design-document> <name>
    python .ai/skills/design-specs/scripts/design-specs.py --check-workstack [plans-dir]
    python .ai/skills/design-specs/scripts/design-specs.py --show-workstack [plans-dir]
    python .ai/skills/design-specs/scripts/design-specs.py --show-design <design-document-or-name>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design-names <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --free-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --archive-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --find-brief ./<filename>
    python .ai/skills/design-specs/scripts/design-specs.py --archive-brief ./<filename> <selection>
    python .ai/skills/design-specs/scripts/design-specs.py --show-validation <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --stamp-validation <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --log-entry <design-document> <kind> [field=value ...]
    python .ai/skills/design-specs/scripts/design-specs.py --check-activities <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-handed-back <report>
    python .ai/skills/design-specs/scripts/design-specs.py --take-up-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --check-settled-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --stamp-settled-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --draft-admissions <design-document> <old-goal>=<new-goal> ...
    python .ai/skills/design-specs/scripts/design-specs.py --show-research <design-document> <goal> "<place>"
    python .ai/skills/design-specs/scripts/design-specs.py --show-reach <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-retired-wording <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-changed-files <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-work <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-tests [changed-file ...]
    python .ai/skills/design-specs/scripts/design-specs.py --show-test-coverage
    python .ai/skills/design-specs/scripts/design-specs.py --show-test-times
    python .ai/skills/design-specs/scripts/design-specs.py --show-index-rows <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-phase <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --prepare-assignment <report>
    python .ai/skills/design-specs/scripts/design-specs.py --check-self-review <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-audits <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --refresh-links [root]
    python .ai/skills/design-specs/scripts/design-specs.py --show-refactor-and-refine-of-existing-specs <baseline-commit>

The script's actions are the code the skills share in `.ai/skills/lib/design_documents.py`, and its `--help` gives them. `.ai/skills/implement-specs/` runs that code through its own entry script too. The script cannot tell you a design is right. It tells you the design holds together and cites what is there, which is a cheaper thing to be wrong about.

**The design document.** These actions read one design, or the workstack the designs draw:
- `--check-design-form` holds a design to its form alone, by the Form, Records and References checks of `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`, whatever of it is still unwritten.
- `--check-design` is the validation review. It makes every check of `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`. It reads the reports `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § The Research the Validation Reads` names. Any problem it reports counts, whatever it is filed under.
- `--stamp-validation` runs `--check-design` and, where that finds nothing but the stamp's own absence, writes the stamp `specs/methodology/working-files/stamp.md § A Stamp` sets. It stamps no design whose goals, frame or steps are not yet written, and none standing in no plans folder. It leaves a current stamp as it is, so the stamp's date stays that of the review that earned it. Every check it stamps on is the script's own, so a stamp vouches for nothing a reader had to judge.
- `--show-validation` prints a design's stamped hash, its hash as it stands, and whether it is validated, stale or never stamped. The script compares the hashes, and they are never compared by hand.
- `--check-scope` checks every place a step's What names, and every directory it names as created under, against the bound `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` gives the design's Scope. It reports a working file a What names, whatever the Scope.
- `--show-dependents` lists every part of a design naming or citing the part named, in the order `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts` gives a change. It writes no file and decides nothing.
- `--check-design-names` reports each name in a design's Depends On Designs of a finished or gone design, saying which of the two it is, and a Status that is no state. It lists each unfinished design named too, which blocks the design. It reports nothing of a complete or an abandoned design, whose names are its history.
- `--free-design` writes what `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design` gives, and refuses a design whose Status is no state.
- `--show-design` shows one design's header and goals, and nothing else of it. It takes a file, or a name as a Depends On Designs gives it. It names each field missing or not valid, and shows nothing of a design standing in no plans folder.
- `--show-workstack` draws the tree of the designs standing in every skill's plans folder, since a workstack spans designs. It marks each as blocked, waiting to be freed, validated or stale, and counts the kept observations whose Triage is open. It lists the designs ready to work, the one the most designs wait on first. It lists apart the blocked ones, those whose Status is no state, and each finished design not yet archived. A design outside `.ai/plans/design-specs/` prints as its plans folder's name, a slash and its Name. The action refuses a directory that is no plans folder.
- `--check-workstack` reads the same designs. It reports a header field out of its form, an approved or applying design naming an unfinished one, and a loop in Depends On Designs or Spawned By. A finished or gone name is `--check-design-names`'s to report.
- `--find-brief` finds the brief a reference names, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs` has it.
- `--archive-brief` archives a brief the user chose to archive, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Cited Briefs` has it.

A design written under the earlier dependency rules is read and brought to the form in force as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § A Design Written Under the Earlier Rules` has it. As you next work one that holds Reliances, write each design a Reliance names into its Depends On Designs where it is not there, and remove the Reliances. Then run `--check-design-names`, since the one field then decides the design.

**The log and the reports.** These actions write a design's log and check the reports it names:
- `--log-entry` appends one entry with its count, its time and the version its work read, and writes the design's Version to its header, so no hand sets a version. It holds the entry to `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks` as it appends it, since no validation review runs in an apply. It reads only what `specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended` has the appending read, and runs no test.
- `--check-handed-back` checks the parts a cold agent wrote, as the agent hands its report back. It writes no file.
- `--take-up-report` makes the same checks again and, where they pass, writes the report's Hand-back part, a fingerprint of each part the cold agent wrote. Where they report, it writes nothing.
- `--check-settled-report` checks a settled report, writing no file and running no test. It reads a self-review's report with the Script Output `--stamp-settled-report` would write into it.
- `--stamp-settled-report` runs the checks a self-review owes for its phase, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks` gives them, and writes their output into the report. Over applied work it runs the selected tests too, once the other checks pass. It stamps the report where nothing is reported. Where anything is, it writes no stamp and clears one the report held.
- `--check-activities` reads the design's log and writes no file, as `§ Workflow § Record the work as it happens` has it run.
- `--show-phase` lists the reports of the current phase's record, with the number of Misses each holds and of all. Over applied work it also gives how many passes in a row over the current fixes each found a flaw. It writes no file.
- `--draft-admissions` drafts a rebuilt frame's question links, and lists what still wants research.
- `--show-research` shows the evidence the original reports hold for one goal at one place, given as one quoted argument, and keeps the view in the design's temporary folder.

`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part` says which of these actions checks which part of a report. `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks` says what each check reports.

**A recorded Search.** Record each Search, its target and its Goals as `specs/methodology/working-files/checks-report/search.md § Search` has them. Copy what the search's result holds, and each place by its citation alone. Ask for exact only where `specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact` has it asked, so a run of the Search asks the same. The script runs a recorded Search again as `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search` has one read. No search reads a file within the steps' bound outside Spec of Record's scope. Search such a file yourself with a text search, for a fix's defect and for a retired phrase. Where an action has a search to run, it requires what the search requires, and stops there naming what is missing.

**The applied work.** These actions read what the apply wrote:
- `--show-reach` lists each line holding a Phrase of the design's Retired Phrases, found and read as `specs/methodology/working-files/retired-phrase.md § Retired Phrase` has it, and marks each line outside the steps' bound.
- `--check-retired-wording` lists each line within the steps' bound still holding a Phrase outside its Stays Right, with its Replacement, and fails where any stands.
- `--check-changed-files` lists each changed file outside the steps' bound, as `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed` reads them. It marks one a `user-edit` entry names as the user's, and one a `direct-edit` entry names as a direct edit. Without version control it says it cannot list them.
- `--check-constructs` runs the construct checks on one Markdown file in scope as it stands, and never on a design, whose Drafts `--check-design` checks. It lists apart, as candidates, each construct whose completeness it cannot decide. A candidate alone exits 0.
- `--check-work` runs the script checks of the specs and of the code over the design's work, the ones `.ai/skills/audit-specs/` and `.ai/skills/audit-spec-implementation/` run. It reports each finding the change added, and each older finding on a line the change added. For a canon change that excludes application research, it lists apart the findings `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Application Migration` has kept apart. It lists apart too each candidate within the reach of what the change wrote. Without version control it reports every finding the scope holds, for you to read against the design's changes.
- `--check-tests` runs the tests of the files you name, or of those `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Selection Baseline` selects where you name none. Read `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` before you write, change or run a test. Run the flag yourself before you bring the user a direct edit changing one of a script's files, and show the user what it gave, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits` has it.
- `--show-test-coverage` shows each action and each check that no test holds both where it passes and where it reports. It fails nothing for what it shows, and is no run.
- `--show-test-times` lists each test of the last run with its result and its time, so the slow tests are found without running anything.
- `--show-index-rows` lists each `index.md` with a row the design's changes reach, and under each the files and subdirectories the design added, changed or removed. It writes no file.
- `--prepare-assignment` writes the readings a self-review over applied work owes into its report.
- `--check-self-review` tells whether the last self-review still stands for the applied work.
- `--show-audit-choice` prints the base a targeted audit reads from, the sub-scopes a specs run may take, and the full code audit's report a targeted code run is given, where one stands.
- `--check-audits` tells which owed audits are settled or bypassed.
- `--refresh-links` writes the link each citation carries in every file a person reads on GitHub, under the repository's root unless given another, as `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § A Citation's Link` has it.
- `--show-refactor-and-refine-of-existing-specs` shows what a Refactor and Refine cycle changed since its baseline commit. Run it from the repository's root, with the cycle's changes applied. It lists each line of six words or more now repeated more often, each line held fewer times and each held more times, with the files holding it. It sets aside each citation's link, a heading's level and bare markup. It decides nothing and exits 0, because what each loss or gain traces to is a reader's to judge.

**The checks `--check-design` makes.** The Decided By column says what the action reads for each check:

**Reference Key:** Check \
**Required:** Decided By, Enforces

| Check | Decided By | Enforces |
|---|---|---|
| Form | the heading, the fields in order and their values, the sections, the frame's headings, each block of fields, each list and each blank line, each step Objective for a construct or a table, and, for the steps reading, whether the goals, the frame and the steps are written | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Form]` |
| Records | each record's fields against its declared type, each Name and each Area for its one use, and the log's counts, times and versions | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Records]` |
| References | each Name a field holds, each goal's step Objective, each Frame Outcome's step Objective, and the order of the steps | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: References]` |
| Lineage | the path from the original reports through the Assessed Areas to the steps | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Lineage]` |
| Drafts | each Draft's review unit and its effects in the files as the step leaves them | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Drafts]` |
| Draft Places | each Draft's Place against its step's What | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Draft Places]` |
| Research | before approval, the research reports read together against the files | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Research]`, `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward` |
| Out of Scope | each item of the Out of Scope for the steer it cites | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Out of Scope]` |

**The citations a design holds.** `--check-cited-headings` checks the citations of a design and its Drafts, each written as `specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation` has one. It reads them in the files `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's Citations Read` gives. It reads a Draft's fixtures as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Fixture Citations in a Draft` has it. It reports a missing file, a heading that does not exist, and a lineage that is wrong while the title is right. For a wrong lineage it prints the real one beside it, which names the fix.

It resolves a filename given in shorthand by path suffix over the operative files (`specs/methodology/glossary/glossary.md`), because a proposal is prose for a reviewer and refers back to a file whose full path it gave once. A suffix matching several operative files is reported rather than guessed. See example `§ Verifying a proposal § Example of resolving a bare architecture filename`.

It skips a citation with no path, since a proposal is not the file it cites into. So a proposal gives the full path in every citation, even where a spec would shorten it.

### Whether a Design Is Archived

`--archive-design` archives one finished design, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has a finished design archived. It checks the design before changing either folder. It deletes the design's folder under `.ai/tmp/` first and moves the document last, so an action cut short is finished by running it again. Activity unresolved? is true when an activity check reports a gap or a validation attempt remains pending (`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** In a plans folder?, Finished?, Activity unresolved?, Its name archived? \
**Why:** A design may meet more than one reason at once, one standing in an archive unfinished among them, and the action gives the first reason it checks, the rows' order its one home. Written Unique, each row would hold the reasons above it as conditions too, so a change to the order of the checks would rewrite each row it moves past.

| In a plans folder? | Finished? | Activity unresolved? | Its name archived? | `--archive-design` |
|---|---|---|---|---|
| false | - | - | - | refuses it, as standing in no plans folder |
| - | false | - | - | refuses it, as not yet finished, its Status neither complete nor abandoned |
| - | - | true | - | refuses it until the activity gaps and pending validation attempts are resolved |
| - | - | - | true | refuses it, as an archived design already holds its name |
| - | - | - | - | archives it |

Where it refuses, it moves and deletes nothing.

### Example of resolving a bare architecture filename

#### Example Introductions

**Records:**
  - **Name:** resolving-a-bare-architecture-filename \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give the full path or a suffix identifying exactly one operative file. \
    **Warning Sign:** Several paths match the suffix. \
    **Consequence:** The reviewer cannot tell which file is meant.

#### Specimen

The proposal cites `architecture.md` in a project with multiple files of that name.
