---
name: design-specs
description: Propose or revise a specification, the canon or the application specs, as a design document under .ai/plans/design-specs/, a plan whose steps state outcomes, and write its text at the apply. Use when adding or changing a capability, a guarantee, a mechanism, a rule, a term or a skill, when reconciling two documents that disagree, when closing a gap an audit or review found, or when taking a change through Design, Refactor, Refine. Use it too for a Refactor and Refine cycle over specs that have landed, the canon's or the application's, the whole or a part. Its Workflow cites each rule at the step applying it and forks into an instruction file for the kind of specification changed. It also covers the failures that recur in the work, duplicating a rule that already has a home, distorting a fact while compressing it, and referring to a heading that does not exist.
---

# Designing specifications

Every fact has one home, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it. Most defects introduced here are not wrong statements. They are true statements written in a second place.

That is the difficulty. A sentence you are about to write is almost always correct on its own terms. The question is never "is this true" but "is this already stated, and is this where it belongs."

This skill does not restate the project's conventions, since restating them would be the same defect the skill exists to prevent. It says where the conventions are, and what recurs when applying them.

Using this skill, you are the builder (`specs/methodology/glossary/glossary.md`). `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work` names the sections that set your work, the order of your work and when you stop for the user.

## Workflow

`specs/methodology/design-workflow/builders-steps.md § The Builder's Steps` holds the steps every design takes, and this Workflow cites each by its section. What a step adds to its citation is for a change to the specs.

Follow `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work` from the proposal through application. Begin writing under `§ Workflow § Write the text in the form the rules give it`.

**When the user interrupts.** Take in the instruction under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Use `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work` for `--direct-apply`. For a waiting application use `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`.

Where a shared step has a part taken through the skill's drafting steps again, those are `§ Workflow § Fork on the kind of specification` through `§ Workflow § Verify mechanically`.

### Start from the entry point

Read the opening text of `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`, which says how its steps are read. Then take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking Up the Work`, when you start the work and each time you resume it.

### Free the design before any other act on it

A cycle may carry out what canon designs handed on in their Impact on the Application Specs. Before creating that design give `--write-revision` the `handoffs` list of source design names in `start`. Verify that the new Purpose preserves the whole handoff under `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`.

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Freeing the Design`. For a new design, name a file in `.ai/plans/design-specs/`. `.ai/skills/design-specs/references/design-document-form-template.md` illustrates the form. The design's Scope is one `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` lets it declare.

### Record the work as it happens

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work`, from here to the design's end:

    python .ai/skills/design-specs/scripts/design-specs.py --log-entry <design-document> history-started
    python .ai/skills/design-specs/scripts/design-specs.py --check-activities <design-document>

### Frame the change

Declare the design's Scope before any file is edited, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has the Scope declared. The Scope settles which instruction file you read, by `§ Workflow § Fork on the kind of specification`. Read it now. At each step in this Workflow, carry out the instructions for that step alongside this Workflow.

Agree on the goals by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Agreeing on the Goals`.

Research the sweep by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep`. For a change to the specs:
- Ask a search for citers of each place the change touches.
- Ask a search by terms of each term the change defines or redefines.
- Ask a search by meaning of each rule the change states, and of the canon the design follows.
- Ask of the working files apart, by a search naming them.
- Ask of the fixture files where `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` has the sweep search them. `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture` says how a fixture is found.

Write the frame by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Writing the Frame`. The frame chooses no rule's form, since `§ Workflow § Check whether a construct applies before writing prose` chooses it at the apply. A design bringing specs to the canon's forms may meet prose that needs a structured form under `specs/methodology/modeling-constructs.md § When to Use Which`. Where that prose stands in text the design's steps rewrite, settle it as the design's own breach, as `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own` has it. Assess the remaining prose under `§ Workflow § Decide whether the problem blocks delivery`.

Agree on the frame by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Agreeing on the Frame`.

### Decide whether the problem blocks delivery

At any step of this Workflow, take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Problem the Design Did Not Cause`. Code that a change to the specs leaves out of sync is such a problem. It is split off, as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it. For a proposed exclusion follow `§ Decline explicitly`.

### Record each steer and apply it

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking In a Steer` as the user gives each steer.

### Fork on the kind of specification

Every design declares a Scope, and this skill forks on it, as `specs/AGENTS.md § Writing specs` has it. An instruction file holds the steps only its kind of change owes. Its instructions follow this Workflow from top to bottom. Each names the step it joins. A task spanning planning and application has separate instructions for deciding what to change and for writing it. A Refactor and Refine cycle (`specs/methodology/glossary/glossary.md`) also reads `.ai/skills/design-specs/references/refactor-and-refine-existing-specs.md`.

#### Which Instruction File a Design Reads

Which instruction file a design's builder reads is decided by the design's Scope and by whether the design edits the project's root `AGENTS.md`. `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` gives the Scope its values.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope, Edits the project's root `AGENTS.md`? \
**Annotations:** Why \
**Input Values:**
  - Scope: "application-specs", "canon-specs", "code", "documentation", "other"

| Scope | Edits the project's root `AGENTS.md`? | What the Design Reads | Why |
|---|---|---|---|
| "application-specs" | - | `.ai/skills/design-specs/references/app-specs.md` | |
| "canon-specs" | - | `.ai/skills/design-specs/references/canon-specs.md` | |
| "code" | - | `.ai/skills/implement-specs/`, in place of this skill | |
| "documentation" | - | neither instruction file | |
| "other" | true | `.ai/skills/design-specs/references/canon-specs.md` | its step on adding or changing a skill holds what Spec of Record adds to that file to agent-agnostic instructions |
| "other" | false | neither instruction file | |

A change needing both kinds is split, as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it. A canon change finds what it leaves in the application specs by `.ai/skills/design-specs/references/canon-specs.md § Workflow`. An application change needing the canon hands that need on by `.ai/skills/design-specs/references/app-specs.md § Workflow`.

### Take up the persona of what the design changes

Write as the persona `specs/methodology/spec-placement/personas.md § Personas` gives each specification, or the documentation, that the design changes. The persona's judgment then shapes the change from its first draft rather than arriving with a review.

### Find the fact's existing home

Search before drafting, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it, by the search `.ai/skills/search-spec-of-record-scope/` runs. `§ Search for the fact before drafting the sentence` says what to search for. Search for what cites a place too. `specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks` says which files to ask of.

A search for what a change reaches or what the design must follow is research, handed off as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep` has research handed off. Its Searches are recorded in that judgment's report. Record a search you run for your own check by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording a Search`.

If a fact has a home, cite it as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` directs. Skip `§ Workflow § Decide its altitude, and its file` for that fact. For application behavior, assess discrepancies under `specs/methodology/spec-placement/product-or-technical.md § Product or Technical`. Only an unsettled decision, including a doubt about intent, calls for `§ Workflow § Record what the specs rely on but have not decided`. `§ Workflow § Check whether a construct applies before writing prose` still applies to each passage the work adds or changes that states part of a rule (`specs/methodology/glossary/glossary.md`).

### Decide its altitude, and its file

`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail` decides index versus architecture versus detail. `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` decides which file and which folder, whether content standing alone takes a file of its own, and where the file's row sits in its directory's `index.md`. `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` says how the domain new product content belongs to is found. `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain § Home of New Product Content` decides the file the content goes in. `specs/methodology/spec-placement/product-module.md § A Product Module` gives the product module that follows from the domain.

Before the design adds any structure or mechanism, hold it to `§ Never propose structure before proving the existing structure fails`.

### Record what the specs rely on but have not decided

Where the specs rely on an unsettled decision, include the open question in the outcome of the affected step. At the apply, record it in the affected spec under `specs/methodology/spec-placement/open-question.md § Open Question`.

For a suspected defect encountered while deriving specs from code, apply `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame` even where the result already has a home. Follow `.ai/skills/design-specs/references/app-specs.md § Workflow` for the existing record and later review.

### Draft with the source file open

Read fresh each file anything is compressed from, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has a file read. Compare the compressed text against it clause by clause, by `§ Compression distortion`.

Research each step's reach, and rest the step on what the research found, as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Drafting a Step` has it.

### State each step as its outcome

`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync` says what is kept in sync with a change.

As you state a step, research each passage and diagram restating what it changes, as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep` has research handed off. Take in what the research reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Name each such place in the step's What, as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has an area named.

Write each step, its Objectives and the Drafts it owes by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Drafting a Step`. A step's Draft holds text, so choose that text's form by `specs/methodology/modeling-constructs.md § When to Use Which` as you draft it.

### Verify mechanically

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Checking the Plan by Script`.

Use `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form` for existing forms. A design adding a form works as `specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding` has it. A design changing how the work is done is reviewed and settled as `specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding § A Design Changing the Process` has it.

Make the judgments your own checks require. Use `§ Checking claims at the source` to identify the remaining work to hand off under `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Cold Agent's Report`.

### Refactor and refine, then the reviews and the approval

Take the design through `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking the Design Through Its Reviews`, state by state. Some of its states take a step of their own:
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § The Builder's Own Findings`, for what your pass or your self-review finds.
- Take in a review's report under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Settle it under `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Round's Settling`.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Report's Stamp and Its Entry`, as the settling of each check ends.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Asking for Approval`, at awaiting approval.

At your self-review, test every addition, including each fix, under `§ Never propose structure before proving the existing structure fails`.

### Write the text in the form the rules give it

Take `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Writing What the Steps Call For`, writing each step's text. Name each file or folder you create under `specs/` as `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` names one.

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
- `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference` gives the form of each Spec of Record address the design and its Drafts hold.

A close call, where either answer is arguable, is the user's. Bring it as a choice with your recommendation, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.

### Write the references

Refer to a section as `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference` has it. Refer to any other text as `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Referring to Other Text` has it. `specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed` decides whether a reference may point where it does. `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` governs any heading added or retitled.

### Synchronize whatever restates what you changed

Update the passages and diagrams identified at `§ Workflow § State each step as its outcome` to match the applied change. The references back in the sections you changed name the diagrams to check again (`specs/methodology/diagrams.md § Diagrams`). Draw or render a diagram through `.ai/skills/author-mermaid-diagram/`, as `specs/methodology/diagrams.md § Diagrams` has it. Check it again as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has it checked, from its source and from its render.

Once the steps are written, settle the `index.md` rows and architecture overviews with independent agents, from each changed directory through its parents, as `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles` has them settled. For each cold agent that section calls for:
- Give it the brief `specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief` holds, its blanks filled. The output of `--show-index-rows <design-document>` gives its Entries.
- Take in each summary returned as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- Record each return as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment § What a Cold Agent Hands Back` has it recorded.

### Strip drafting residue, and write clearly

Hold the text you wrote to the rules on how a finished spec reads:
- `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like` names the drafting residue to remove.
- `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language` says when a comparison is kept.
- `specs/methodology/spec-style/clear-prose.md § Clear Prose` has prose its primary reader understands on the first read.

Hold each name the text coins to `§ Names carry claims`. Hold each figure it quotes to `§ Numbers stated in passing`.

### Check what you wrote, then the post-apply review, the audit and the commit

Take the applied work through `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking the Applied Work Through Its Reviews`, state by state, with the settling and stamping steps `§ Workflow § Refactor and refine, then the reviews and the approval` names due there too. At the scripts over what you wrote, run `--refresh-links` first, and `--check-constructs` on each file you changed that holds a construct.

The audits then come before the finish:
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Running the Owed Audits`, at auditing.
- `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Finishing the Design`, at awaiting the commit, and at a send-back or an abandonment.

## Search for the fact before drafting the sentence

Search before drafting. Once a paragraph is written, an editor is more likely to look for a place to keep it and overlook an existing home for the same fact.

The search is cheap and mechanical. Take the fact's distinctive nouns as Searches by terms. Take the fact stated in a sentence as a Search by meaning, which finds it where other words say it. Before you call a result a gap, check it as `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward` has a question checked. If an assessment finds a document already covering the subject, read it before writing anything, even when you are confident it says something different.

`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` says what to do when you find a home, and how to choose one for the first time.

**Your own recent work.** A document you edited earlier in the session is searched and read like any other, by `§ Checking claims at the source`.

## Compression distortion

An overview, a diagram and any passage saying in its own words what another says can each assert something their source does not. Before you write or revise one, read `specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`, which names the ways a compression goes wrong. Compare each clause with the source beside it, as `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check` has the source read.

## Never propose structure before proving the existing structure fails

Before proposing a new section, file, domain or notation, name the existing home for the content and say why it cannot hold it. Apply the same test to a new mechanism, including a state, field, flag, check or step. Name the closest thing already doing the work and the requirement it cannot meet. If you cannot name one, look again.

`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal` applies even to a fix. Apply `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Refactor` to the working draft. `§ Workflow § Refactor and refine, then the reviews and the approval` checks each addition against this test.

**Reference Key:** Source \
**Required:** Test

| Source | Test |
|---|---|
| `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` | Whether a subject area earns a subfolder, and whether content standing alone takes a file of its own. |
| `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` | Whether a domain exists at all. |
| `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` | Whether a bold lead-in should become a heading. |
| `specs/methodology/modeling-constructs.md § Defining Constructs § Form or Prose` | Whether a construct's own tables take a new column, field or form. The construct's section is the existing structure, and its prose fails only where that test says it does. |

Use the capability's existing home when it fits. Apply `specs/methodology/spec-placement/product-or-technical.md § Product or Technical` there.

## Checking claims at the source

Recall is the right instrument for deciding where to go: which file probably holds this, what shape the change takes, which rule governs, whether the fact likely already has a home. Being wrong there costs one lookup, and the lookup corrects it.

Recall is never the source for anything written down. A quotation, a heading path, a count, a claim that a file does or does not say something: each of those is read from the file at the moment of writing it, not recalled from having read it.

The reason is the one `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` gives for reading fresh before any work.

When this has gone wrong, the tell is that the *direction* was right and the *text* was not: the correct file, named with a heading it does not have. That pattern is the signature. It means a design can be wholly sound in substance and refer to what is not there.

Each half has an instrument of its own.

**Choosing the check.** Use the commands in this skill for the claims below. A design can hold its form while a heading it cites is wrong. See example `§ Checking claims at the source § Example of checking the form while missing incorrect headings`. Obtain a count from the script or search that produces it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Claim \
**Input Values:**
  - Claim: "heading path", "design structure", "construct in a file"

| Claim | Command |
|---|---|
| "heading path" | `--check-cited-headings` |
| "design structure" | `--check-design` |
| "construct in a file" | `--check-constructs` |

**Claims requiring judgment.** Apply `specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`. For example, a reader must decide whether the cited section supports the claim. Follow `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles` for the judgment the builder hands off while drafting and for the independent review, post-apply review and audit.

### Example of checking the form while missing incorrect headings

#### Example Introductions

**Records:**
  - **Name:** checking-the-form-while-missing-incorrect-headings \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Verify each heading a reference names independently of document form. \
    **Warning Sign:** The form passed without resolving the Spec of Record addresses. \
    **Consequence:** The proposal addresses the wrong sections.

#### Specimen

Several incorrect headings reached a reviewer in a single revision. The proposal passed its other checks.

## Names carry claims

A term smuggles in whatever its ordinary meaning implies. A word suggesting rhythm implies recurrence. A word suggesting configuration implies something holds a setting. A word suggesting choice implies an actor who chooses.

When naming anything, state the claims the word makes beyond your definition and confirm each is true. `§ Workflow § Strip drafting residue, and write clearly` checks each name the design coins this way. When reviewing an existing name, ask what a reader would assume from the word alone, then check whether the document supports it. Renaming is cheap before references exist and expensive after, since `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` has every reference move with the heading.

Sometimes the answer is no name at all. If a distinction has two values that work as adjectives on something already named, the axis may not need a noun. Inventing one creates a thing readers expect to be able to set.

A term Spec of Record itself would give a meaning of its own is a change to the canon, made by `.ai/skills/design-specs/references/canon-specs.md`.

## Numbers stated in passing

A figure quoted to support an argument gets believed and reused, including by you. A count from a quick search usually counts something adjacent to the claim: occurrences of a character rather than of the expression containing it, lines rather than matches, files rather than instances.

Verify a number before stating it, or state none. `§ Workflow § Strip drafting residue, and write clearly` checks each figure the text quotes. An argument needing a specific count to work is an argument needing the count to be right.

## Decline explicitly

A proposal silently omitting something looks identical to one that never considered it, and the next reader raises it again.

Apply the Out of Scope row of `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` to proposed exclusions. For work the design leaves open follow `§ Workflow § Decide whether the problem blocks delivery`.

## Verifying a proposal

The checks of `.ai/skills/design-specs/scripts/design-specs.py` are flags, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` has a script's checks. `specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § What a Run Exits With` gives a run's exit status. Take in what each check reports, and each refusal, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The step of `§ Workflow` running a flag says when to run it.

    python .ai/skills/design-specs/scripts/design-specs.py --check-cited-headings <proposal>
    python .ai/skills/design-specs/scripts/design-specs.py --direct-apply <design-document> <instruction>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design-form <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-scope <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-audit-choice <design-document> [<sub-scope> ...]
    python .ai/skills/design-specs/scripts/design-specs.py --check-constructs <spec-file>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-part-references <design-document> <name>
    python .ai/skills/design-specs/scripts/design-specs.py --rename-part <design-document> <old-name> <new-name>
    python .ai/skills/design-specs/scripts/design-specs.py --check-workstack [plans-dir]
    python .ai/skills/design-specs/scripts/design-specs.py --show-workstack [plans-dir]
    python .ai/skills/design-specs/scripts/design-specs.py --show-open-questions [baseline.json]
    python .ai/skills/design-specs/scripts/design-specs.py --check-open-question-report <baseline.json> <report.json>
    python .ai/skills/design-specs/scripts/design-specs.py --show-design <design-document-or-name>
    python .ai/skills/design-specs/scripts/design-specs.py --check-design-names <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --free-design <design-document> [wait=<name> ...] [kept=<path> ...]
    python .ai/skills/design-specs/scripts/design-specs.py --archive-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --find-brief ./<filename>
    python .ai/skills/design-specs/scripts/design-specs.py --archive-brief ./<filename> <selection>
    python .ai/skills/design-specs/scripts/design-specs.py --show-validation <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --stamp-design <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --log-entry <design-document> <kind> [field=value ...]
    python .ai/skills/design-specs/scripts/design-specs.py --check-activities <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-handed-back <report>
    python .ai/skills/design-specs/scripts/design-specs.py --take-up-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --check-settled-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --stamp-settled-report <report>
    python .ai/skills/design-specs/scripts/design-specs.py --draft-admissions <design-document> "<old-goal>=<new-goal>=<basis>" ...
    python .ai/skills/design-specs/scripts/design-specs.py --show-revision <design-document> <request.json>
    python .ai/skills/design-specs/scripts/design-specs.py --write-revision <design-document> <request.json>
    python .ai/skills/design-specs/scripts/design-specs.py --show-report-inputs <report>
    python .ai/skills/design-specs/scripts/design-specs.py --show-proposed-reach <design-document> <request.json>
    python .ai/skills/design-specs/scripts/design-specs.py --show-decision-evidence <design-document> ["<place>"]
    python .ai/skills/design-specs/scripts/design-specs.py --show-fix-candidates <design-document> "<wording>"
    python .ai/skills/design-specs/scripts/design-specs.py --save-question-baseline <design-document> <slice>
    python .ai/skills/design-specs/scripts/design-specs.py --save-question-comparison <design-document> <slice>
    python .ai/skills/design-specs/scripts/design-specs.py --check-question-slice <design-document> <slice>
    python .ai/skills/design-specs/scripts/design-specs.py --move-research <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --write-assessed-areas <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-research <design-document> <goal> "<place>"
    python .ai/skills/design-specs/scripts/design-specs.py --show-research <design-document> "@brief" <selection-file>
    python .ai/skills/design-specs/scripts/design-specs.py --show-retired-wording <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-retired-wording <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-changes-outside-steps <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --restore-files <design-document> <file> ...
    python .ai/skills/design-specs/scripts/design-specs.py --check-work <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-tests [changed-file ...]
    python .ai/skills/design-specs/scripts/design-specs.py --show-test-coverage
    python .ai/skills/design-specs/scripts/design-specs.py --show-test-times
    python .ai/skills/design-specs/scripts/design-specs.py --show-index-rows <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-phase <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --show-flaw-set <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --prepare-assignment <design-document-or-report>
    python .ai/skills/design-specs/scripts/design-specs.py --check-self-review <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --check-audits <design-document>
    python .ai/skills/design-specs/scripts/design-specs.py --refresh-links [root]
    python .ai/skills/design-specs/scripts/design-specs.py --show-cycle-line-changes <design-document> [<moves.json>]

The script's `--help` lists its actions. It calls the shared package through `.ai/skills/lib/spec-of-record/design_documents/__init__.py`. `.ai/skills/implement-specs/` runs that code through its own entry script too. The script cannot tell you a design is right. It tells you the design holds together and refers to what is there, which is a cheaper thing to be wrong about.

**Design documents.**

For publication and recovery use `specs/methodology/working-files/design-log-entry.md § Design Log Entry`.

**Table Name:** Design Documents \
**Reference Key:** Action \
**Required:** Effect

| Action | Effect | Why |
|---|---|---|
| `--direct-apply` | Records the user's explicit instruction for the identified standing plan and freezes the document under `specs/methodology/working-files/design-log-entry.md § Design Log Entry`. Reports the effective state and each outstanding block. | |
| `--check-design-form` | Checks the header, section order and applicable field and reference rules. It also checks Drafts and Draft Places under `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`. | |
| `--check-design` | Is the validation review. It makes every check of `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`. It reads the reports `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § The Research the Validation Reads` names. Any problem it reports counts, whatever it is filed under. | |
| `--stamp-design` | Checks the design for approval and handles its stamp under `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`. The stamp covers the script's checks alone. | |
| `--show-validation` | Prints a design's stamped hash, its hash as it stands, and whether it is validated, stale or never stamped, separately identifying attempts, evidence loss and application authority. The script compares the hashes, and they are never compared by hand. | |
| `--check-scope` | Checks every place a step's What names, and every directory it names as created under, against the bound `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` gives the design's Scope. It reports a working file a What names, whatever the Scope. | |
| `--show-part-references` | Lists every part of a design naming or citing the part named, in the order `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts` gives a change. It writes no file and decides nothing. | |
| `--rename-part` | Writes a goal's or a step Objective's new Name wherever the design's plan names the part, once the design's Name Bindings hold the rename, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design § Name Binding` has it recorded. It lists each line of the plan still holding the old Name, for you to read. | |
| `--check-design-names` | Reports what `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design` has it report. It lists beside that each unfinished design the design names. `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` says what each name means. | |
| `--free-design` | On frozen work records releases outside the document. For ordinary work writes what `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design` gives. Refuses a design whose Status is no state. | |
| `--show-design` | Shows the header and goals for a design named by file or dependency name. It reports each invalid or missing field. It excludes designs outside a plans folder. | |
| `--show-workstack` | Draws the tree of the designs standing in the plans folders. It marks each as blocked, waiting to be freed, validated or stale, and counts the kept observations whose Triage is open. It lists the designs ready to work, the one the most designs wait on first. It lists apart the blocked ones, those whose Status is no state, and each finished design not yet archived. It prints a design of another skill's plans folder as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document [Part: Name]` has it named. The action refuses a directory that is no plans folder. | |
| `--show-open-questions` | Prints a JSON inventory of indexed application Open Questions grouped by owning file, with the total and current revision. Given an earlier inventory it identifies that baseline and lists additions by file and record name. It saves nothing. It reports unreadable inventories or incomplete records. | |
| `--check-open-question-report` | Checks the saved comparison from `--show-open-questions` against the slice baseline and the current records. It checks both identities, the total, additions and names grouped by owning spec. On success it prints the review offer with each question, provisional answer and impacts. | |
| `--check-workstack` | Reads the same designs. It reports a header field out of its form, an approved or applying design naming an unfinished one, and a loop in Depends On Designs or Spawned By. A finished or gone name is `--check-design-names`'s to report. | |
| `--archive-design` | Verifies and preserves the durable history. Archives one finished design, or refuses it, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Whether a Design Is Archived` decides. | |
| `--find-brief` | Finds the brief a reference names, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs` has it. | |
| `--archive-brief` | Archives a brief the user chose to archive, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Briefs a Design Refers To` has it. | |

A design written under the earlier dependency rules is read and brought to the form in force as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § A Design Written Under the Earlier Rules` has it. Once you have brought a Reliance's names into a design's Depends On Designs, run `--check-design-names`, since that field then decides what blocks the design.

**Logs and reports.**

**Table Name:** Report Actions \
**Reference Key:** Action \
**Required:** Effect

| Action | Effect | Why |
|---|---|---|
| `--log-entry` | Appends an entry with its count, time and the version its work read. It writes the design's Version to the header. It checks the entry under `specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks` on append. It reads only what `specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended` specifies and runs no test. | The script sets the version consistently. At the apply, no validation review will catch a faulty entry. |
| `--check-handed-back` | Checks the parts a cold agent wrote, as the agent hands its report back. It writes no file. | |
| `--take-up-report` | Makes the same checks again and takes the report up, as `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow` has a report taken up. | |
| `--check-settled-report` | Checks a settled report under `specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`. For an unlogged self-review only, it previews the Script Output without tests. If a returned report fails its cold-part fingerprints, it clears the builder and take-up parts under `specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`. | |
| `--stamp-settled-report` | Validates and stamps a settled report under `specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`. For self-review check selection see `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks`. | |
| `--check-activities` | Reads the design's log and writes no file, as `§ Workflow § Record the work as it happens` has it run. It also names each file changed, added or removed since the design's research read it, and makes no reading due by it. | |
| `--show-phase` | Lists the reports of the current phase's record, with the number of Misses each holds and of all. Over applied work it also gives how many passes in a row over the current fixes each found a flaw. It writes no file. | |
| `--show-flaw-set` | Lists the design's flaw set, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment` has a diagnosis read one. Each flaw is the Spec of Record address a diagnosis's Flaw is keyed by, with the verdict it was settled at. It writes no file. | |
| `--draft-admissions` | Records your comparison for each new question link and lists gaps. Where an old name recurs, give `MAJOR:OLD=NEW=BASIS`. To reuse the existing basis, supply just the old and new names. A missing or conflicting basis stops the write. | |
| `--show-revision` | Shows a proposed start or the current file, revision and part names. The request can be the empty JSON object `{}` for the design itself. No files change. | |
| `--write-revision` | Creates a design or writes complete units against the reading you supply. Follow `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work` for revisions. Give Status alone for an authorized terminal transition. An existing target has a recoverable copy in the design folder. | |
| `--show-report-inputs` | Shows the entry, version and revision for an unlogged report. A builder also sees the earlier reports and any trace obligations. Partial coverage returns 1. No judgment or file is written. | |
| `--show-proposed-reach` | Lists assignment candidates, open designs reaching each proposal and unresolved references. Returns 1 on incomplete coverage. It leaves the plans untouched. | |
| `--show-decision-evidence` | Lists the current major version's reports and decisions for approval. With a place, lists earlier changes sharing it, including settlements. Missing evidence returns 1. It records no decision. | |
| `--show-fix-candidates` | Lists wording candidates under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`. It reports an incomplete reading. It writes nothing. | |
| `--save-question-baseline` | Saves the starting question inventory once for this slice. A retry keeps the original. Reports the baseline identity. | |
| `--save-question-comparison` | Saves the differences and current revision for this slice, replacing its previous comparison. Requires the starting inventory. | |
| `--check-question-slice` | Checks both saved inventories against the slice and the current questions. A missing, stale or mismatched comparison blocks the offer. Success prints the review offer. No files change. | |
| `--move-research` | Moves this design's inline research under `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`. A retry checks the existing file. | |
| `--write-assessed-areas` | Refreshes the assessments under `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area` and reports outstanding questions. | |
| `--show-research` | For `DESIGN GOAL PLACE` inspect the sources, changes, assignments, handoff data and gaps reconstructed under `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`, including the views available during application. For `DESIGN @brief SELECTION` print the brief under `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep § Research Brief Inputs`. | |

`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part` says which of these actions checks which part of a report. `specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks` says what each check reports.

**Applied work.**

**Table Name:** Applied Work \
**Reference Key:** Action \
**Required:** Effect

| Action | Effect | Why |
|---|---|---|
| `--show-retired-wording` | Lists each line holding a Phrase of the design's Retired Phrases, found and read as `specs/methodology/working-files/retired-phrase.md § Retired Phrase` has it, and marks each line outside the steps and current required work. | |
| `--check-retired-wording` | Lists each line within the steps and current required work still holding a Phrase outside its Stays Right, with its Replacement, and fails where any stands. | |
| `--check-changes-outside-steps` | Lists each changed file outside the steps' bound, as `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files a Design Changed` reads them. A `required-work` entry identifies additional work under an approved Objective. A `user-edit` entry marks a file as the user's edit. A `direct-edit` entry marks a file as a direct edit. Where `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes` gives no earlier files, it says it cannot list them. | |
| `--restore-files` | In a project with no last commit, reverts each file named from the design's copy, as `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § Files Restored From the Copy` decides. | |
| `--check-constructs` | Runs the construct checks on one Markdown file in scope as it stands, and never on a design, whose Drafts `--check-design` checks. It lists apart, as candidates, each construct whose completeness it cannot decide. | |
| `--check-work` | Runs the script checks over the design's work, and reports them as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Taking the Applied Work Through Its Reviews` has it. For a canon change that excludes application research, it lists apart the findings `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Application Migration` has kept apart. | |
| `--check-tests` | Runs tests selected by the named paths. With no paths, an audit assignment selects only its assigned cases. Otherwise `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Selection Baseline` selects the files. Read `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` before you write, change or run a test. For direct edits see `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`. | |
| `--show-test-coverage` | Lists coverage gaps under `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`. It runs no test. | |
| `--show-test-times` | Lists each test of the last run with its result and time. | The builder can find slow tests without rerunning them. |
| `--show-index-rows` | Lists each `index.md` with a row the design's changes reach, and under each the files and subdirectories the design added, changed or removed. For a missing index it lists the whole directory. It writes no file. | |
| `--prepare-assignment` | A design selects the next unlogged self-review. A report selects that pass. An existing assignment stays in place. For a missing assignment the script writes the separate file specified in `specs/methodology/working-files/check-evidence.md § Check Evidence`. It initializes the inventory when creating the report. An existing report stays as written. | |
| `--check-self-review` | Tells whether the last self-review still stands for the applied work. | |
| `--show-audit-choice` | Shows the change base, the specifications readings and sub-scopes, and the earlier code report where available. Follow `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Running the Owed Audits` to settle and record the choice. | |
| `--check-audits` | Reports outstanding requests, returns and obligations under `specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`. | |
| `--refresh-links` | Writes the link each reference carries in every file a person reads on GitHub, under the repository's root unless given another, as `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link` has it. | |
| `--show-cycle-line-changes` | Shows changes since the Refactor and Refine cycle's baseline: the commit in Scope or, in a project with no last commit, the files `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes` gives. Optional pairs of source and destination addresses add baseline text and references on both sides. A missing or ambiguous baseline stops the comparison. Run it from the project's root, with the cycle's changes applied. It lists each line of six words or more now repeated more often, each line held fewer times and each held more times, with the files holding it. It sets aside each reference's link, a heading's level and bare markup. | Shorter lines often repeat because they label the same fields. A reader judges what each loss or gain traces to. |

**The checks `--check-design` makes.** The Decided By column says what the action reads for each check:

**Reference Key:** Check \
**Required:** Decided By, Enforces

| Check | Decided By | Enforces |
|---|---|---|
| Form | the heading, the fields in order and their values, the sections, the frame's headings, each block of fields, each list and each blank line, each step Objective for a construct or a table, and, for the steps reading, whether the goals, the frame and the steps are written | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Form]`, `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § A Design Written Under the Earlier Rules` |
| Records | each record's fields against its declared type, each Name and each Area for its one use, and the log's counts, times and versions | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Records]` |
| References | each Name a field holds, each goal's step Objective, each Frame Outcome's step Objective, and the order of the steps | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: References]` |
| Lineage | the path from the original reports through the Assessed Areas to the steps | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Lineage]` |
| Drafts | each Draft's review unit and its effects in the files as the step leaves them | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Drafts]` |
| Draft Places | each Draft's Place against its step's What | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Draft Places]` |
| Research | through first approval validation, research read together against eligible inputs | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Research]`, `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`, `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Effective Impact` |
| Out of Scope | each item of the Out of Scope for the steer it cites | `specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Out of Scope]` |

### Citation Resolution

`--check-cited-headings` checks cross-file Markdown citations of a design and its Drafts, each written as `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form` has one. It reads them in the files `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read` gives. It reads a Draft's fixtures as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Fixture References in a Draft` has it. It reports a missing file, a heading that does not exist, and a lineage that is wrong while the title is right. For a wrong lineage it prints the real one beside it.

For shorthand, count the operative files (`specs/methodology/glossary/glossary.md`) whose paths end in the given suffix. A proposal may refer back to a file whose full path it gave earlier. See example `§ Verifying a proposal § Example of resolving a bare architecture filename`.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Path given?, Any match?, Multiple matches? \
**Annotations:** Why

| Path given? | Any match? | Multiple matches? | Action | Why |
|---|---|---|---|---|
| false | - | - | Skip the citation | A proposal is separate from the file it cites into. |
| true | false | - | Report the missing file | |
| true | true | false | Check the heading in the matching file | |
| true | true | true | Report the ambiguous path | |

### Example of resolving a bare architecture filename

#### Example Introductions

**Records:**
  - **Name:** resolving-a-bare-architecture-filename \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give the full path or a suffix identifying exactly one operative file. \
    **Warning Sign:** Several paths match the suffix. \
    **Consequence:** The reviewer cannot tell which file is meant.

#### Specimen

The proposal names `architecture.md` in a project with multiple files of that name.
