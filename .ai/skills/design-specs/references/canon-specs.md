# Designing the canon

These are the steps a change to the canon owes beyond the Workflow of `.ai/skills/design-specs/SKILL.md`. They are read at `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`. `.ai/skills/design-specs/SKILL.md § Workflow § Fork on the kind of specification` says how they join the Workflow. Every other specification is written and checked against the canon's rules, so a change to those rules reaches further than it looks.

## Workflow

**Applying this change.** Follow `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Writing What the Steps Call For`. Check the resulting canon rules, declarations and scripts together.

**Research construct dependencies.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, when framing a change to how a construct is defined, ordered or used in another definition, include the whole of `specs/methodology/modeling-constructs.md § Defining Constructs` and the implicated declarations in the research brief. Run `--show-cited-sections` in `search-spec-of-record-scope` over the construct definitions and implicated declarations to list the references in their `Extends` and `Implements` fields, as `specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest` requires. Follow those links through all bases and interfaces by script. Give the researcher the resulting dependencies to interpret. Have the researcher identify uses of instances within definitions. Take in the researcher's report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Use those dependencies to judge ordering, inherited obligations and circular definitions.

**Research the application specs only on the user's choice.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, ask the user whether the research setting the frame takes in the application specs:
- Weigh whether to recommend it as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound` directs. Ask as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.
- Take in the user's answer under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Record the choice as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound` directs.
- Write the design's Impact on the Application Specs as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it written for the user's choice.
- Where the user chooses the research, choose Searches by meaning and by terms for each rule the goals and the frame change. Ask them of the operative files, `specs/application/` among them.
- Hand them to a cold agent, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research` has research handed off. Read none of those files yourself to set the design.
- Assess an application area again only as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands` has it.
- Take in the research's report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
- Hold each application area the research assesses `changes` as an item of the Impact on the Application Specs, in the form `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` gives an item.
- Leave the application files unchanged under `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`.
- Hand on the application work each item holds as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it handed on. A follow-up logged for it holds what `specs/methodology/working-files/follow-up.md § A Follow-up` has an entry hold.

**Find everything applying a rule before changing it.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Find the fact's existing home`, research each place a change to the rule lands, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research` has a rule's reach researched:
- the steps of the skills citing its section;
- the audits table and the Skipped Step records naming it in their Sections;
- the records its Check Reference identifies, including those of each affected section when a rule spans several sections;
- the rules building on it;
- the labels in `.ai/skills/lib/spec-of-record/` naming the section.

A search for the section's citers finds the places referring to it, and a search of code structure finds the labels in the code. Name them all among the research's Searches and places, so the cold agent assesses each. A retitled section takes every reference to it along, as `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` has it. Give each reference to a moved section the section's new Spec of Record address, as `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` has it.

**Propose or amend a constitutional principle.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, use `specs/methodology/scope/admitting-a-constitutional-principle.md § Constitutional Principle Eligibility` to judge whether the proposal qualifies and what the change must cover. Follow that section for the later migration of conflicting passages.

**Give an added or changed rule its check.** During `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, include a check for each added or changed rule under `specs/methodology/scope/rules-and-skills.md § Rules and Skills`. In the step's Objectives, state what each check must establish. For a check with a Check record, identify what it guards under `specs/methodology/checks.md § The Areas of Checking`. `§ Where a Rule's Check Is Recorded` decides where the check is recorded.

**Identify where an added rule applies.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, research where each rule a plan step adds will be applied, in this skill's Workflow or its instruction files, as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep` has research handed off. Take in the research's report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Name each place in the step's What as `specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On` has an area named. State in the plan step's Objectives, by its meaning, that the rule is cited where it is applied, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it.

**Identify the methodology files affected.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, include these places in the search for restatements of each changed rule:
- the methodology's `architecture.md` and `specs/architecture.md`, as `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views` has a view kept;
- each `index.md` row and architecture overview affected by the step, through the root. List the work in the plan. Delegate the summaries during application under `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles`. Check placement under `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`. Check currency under `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`.
- the tree `specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope` draws;
- `specs/AGENTS.md § Writing specs`.

**Plan a worked example.** During `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, state what each new or revised teaching case teaches. In this step, check that a reader can identify the lesson from the plan alone.

**Decide whether a term needs a glossary entry.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, use `specs/methodology/glossary/writing-an-entry.md § Writing an Entry § What Earns an Entry` to decide where to define a proposed term. For a new glossary entry, describe the concept in the step's Objectives under `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`.

**Plan a skill change.** Within `.ai/skills/design-specs/SKILL.md § Workflow § State each step as its outcome`, decide whether a skill the change adds is registered, by the test `specs/methodology/skills/registered-skills.md § Registered Skills` states. Use `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Fixture Searches` to decide whether to search for fixtures. Name the tests and fixtures the step changes in its What under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`.

**Choose a source for an example.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, follow the rule `specs/methodology/spec-style/clear-prose.md § Clear Prose` gives on an example in the canon.

**Write the worked example.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, write each teaching case as `specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction` has it. Refer to it where its instruction is applied, as `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Referring to a Worked Example` has it.

**Write the glossary entry.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, write each new or revised entry in the form `specs/methodology/glossary/writing-an-entry.md § Writing an Entry` gives. Use any abbreviation the term is given only as `specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation` allows.

**Write the skill and its tests.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, write the skill in the form `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` gives. Write or change the script's tests in the same change, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` has a test and a fixture written. A skill's instructions, and every other instruction `specs/methodology/scope/agent-agnostic.md § Agent Agnostic` reaches, stay as that section asks.

**Choose a form.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Check whether a construct applies before writing prose`, choose the form a need takes as `specs/methodology/sourcing-and-citation/external-reference.md § External Reference § Which Form a Need Takes` has it. Document departures from a standard as `specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard` has it. Follow `specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard` to decide which departures to judge again. Record each judgment as that section directs.

**Cite each added rule where it applies.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the references`, cite the rule at each use identified in the step's What under `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`.

**Keep the methodology's own files in sync.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Synchronize whatever restates what you changed`, keep the methodology files identified during planning in sync with the change. Verify the resulting views under `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`.

**Settle what the audit finds in the application specs as application work.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Check what you wrote, then the post-apply review, the audit and the commit`, this governs each finding in the application specs, at settling the audit and at settling a post-apply round alike. Take it in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Settle it by the Decision Table in `specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`. Hold each finding the table hands on as an item of the design's Impact on the Application Specs, in the form `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` gives an item. Leave the application files unchanged under `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`. Hand the application work on as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has it handed on.

## Where a Rule's Check Is Recorded

Where a rule's check is recorded is decided by its answers to the questions:
- **In the core canon?** Whether the rule lives in the core canon, rather than in a skill that keeps it.
- **Checked on its own?** Whether a check stands apart from the step applying the rule, by what `specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Checks a Rule` says checks it. A rule whose check is that step has none of its own.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** In the core canon?, Checked on its own?

| In the core canon? | Checked on its own? | Its Check Is Recorded |
|---|---|---|
| true | true | as `specs/methodology/checks.md § Check` has it |
| true | false | in the Sections of a record `specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Step` declares, naming the section stating the rule |
| false | - | beside the rule in the skill, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` has it |

## What a canon change leaves behind

The application specs were written against the rule as it stood. A rule tightened, renamed or moved can leave them in breach, and nothing in the canon change itself shows it. Every canon file is correct, and the breach sits in files the change never touched. The audit script finds such a breach only where it checks the rule. It checks a field's key, for one, and the form of an `Open Questions` section. An audit at the apply reads the application specs only as far as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read` has each check read. A change to the core canon leaves them out of the sub-scopes its audit requires, and its impact there is assessed by a run of its own, as `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles` has it. Researching the application before the change is approved serves another end. It lets the application work be known while the canon design can still be shaped by it, which is why the user is asked, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound` has the research chosen.
