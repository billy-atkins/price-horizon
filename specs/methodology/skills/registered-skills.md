## Registered Skills

A skill is part of Spec of Record when it is registered here. A skill under [`.ai/skills/`](/.ai/skills) that is not registered is outside the methodology. A skill is registered when its subject is the methodology's rules or a craft they govern. Being useful while specs are written is not enough. Registering one is a deliberate decision, made here first, as extending the set of constructs is ([`specs/methodology/modeling-constructs.md § Purpose`](/specs/methodology/modeling-constructs.md#purpose)). [`§ Registered Skills § Skill Registrations`](#skill-registrations) holds each registration. A commit made before the registry held registrations registers the skills its table named. A skill's `SKILL.md` states what the skill does, and its registration never describes it.

### Skill Registration

A Skill Registration registers one skill and names the homes of the rules it serves. It is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ Registered Skills § Skill Registrations`](#skill-registrations):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Skill Registrations \
**Reference Key:** Skill

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Skill | true | true | | text | the skill's name, the name of its folder under [`.ai/skills/`](/.ai/skills) |
| The Rules It Serves | false | true | | text | the homes of the rules the skill serves, as a list, an item to each home: each home its `## Workflow` cites, the definition a Construct field cites aside, and each home a check it carries out enforces |

### Skill Registrations

**Records:**
  - **Skill:** audit-specs \
    **The Rules It Serves:**
      - [`specs/AGENTS.md`](/specs/AGENTS.md)
      - [`specs/methodology/`](/specs/methodology)

  - **Skill:** author-mermaid-diagram \
    **The Rules It Serves:**
      - [`specs/methodology/diagrams.md § Diagrams`](/specs/methodology/diagrams.md#diagrams)
      - [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback)
      - [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency)
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder)

  - **Skill:** setup-spec-of-record \
    **The Rules It Serves:**
      - [`§ Registered Skills`](#registered-skills)
      - [`specs/methodology/scope/agent-agnostic.md § Agent Agnostic`](/specs/methodology/scope/agent-agnostic.md#agent-agnostic)
      - [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback)
      - [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file)

  - **Skill:** survey-project-for-specs \
    **The Rules It Serves:**
      - [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)
      - [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments)
      - [`specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`](/specs/methodology/spec-placement/product-module.md#project-structure)
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)
      - [`§ Registered Skills § Running a registered skill`](#running-a-registered-skill)
      - [`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback)
      - [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)
      - [`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)

  - **Skill:** ensure-spec-format \
    **The Rules It Serves:**
      - [`specs/methodology/diagrams.md § Diagrams`](/specs/methodology/diagrams.md#diagrams)
      - [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)
      - [`specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`](/specs/methodology/skills/registered-skills.md#running-a-registered-skill)
      - [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference)
      - [`specs/methodology/spec-style/formatting.md § Formatting`](/specs/methodology/spec-style/formatting.md#formatting)
      - [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines)
      - [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown)

  - **Skill:** design-specs \
    **The Rules It Serves:**
      - [`specs/AGENTS.md`](/specs/AGENTS.md)
      - [`specs/methodology/`](/specs/methodology)

  - **Skill:** manage-follow-ups \
    **The Rules It Serves:**
      - [`specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text`](/specs/methodology/spec-style/formatting.md#delivering-formatted-text)
      - [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)
      - [`§ Registered Skills § Running a registered skill`](#running-a-registered-skill)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

  - **Skill:** implement-specs \
    **The Rules It Serves:**
      - [`specs/methodology/code.md`](/specs/methodology/code.md)
      - [`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)
      - [`specs/methodology/spec-placement/product-module.md § A Product Module`](/specs/methodology/spec-placement/product-module.md#a-product-module)
      - [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)
      - [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)
      - [`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)
      - [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)
      - [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own)
      - [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)
      - [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part)
      - [`specs/methodology/working-files/design-document/frame-part.md § Scope Case`](/specs/methodology/working-files/design-document/frame-part.md#scope-case)
      - [`specs/methodology/working-files/design-document/frame-part.md § Approach Principle`](/specs/methodology/working-files/design-document/frame-part.md#approach-principle)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome`](/specs/methodology/working-files/design-document/frame-part.md#frame-outcome)
      - [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area)
      - [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval)
      - [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes)
      - [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through)
      - [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code`](/specs/methodology/working-files/design-document/design-changing-code.md#a-design-changing-code)
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work)
      - [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-research-brief)
      - [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort)
      - [`specs/AGENTS.md`](/specs/AGENTS.md)
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)
      - [`specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`](/specs/methodology/design-workflow/builders-steps.md#the-builders-steps)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)
      - [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step`](/specs/methodology/working-files/design-plan-step.md#design-plan-step)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)
      - [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)
      - [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence)
      - [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)

  - **Skill:** search-spec-of-record-scope \
    **The Rules It Serves:**
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)
      - [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference)
      - [`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](/specs/methodology/design-workflow/design-refactor-refine.md#the-zoom-out)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research)
      - [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown)
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)
      - [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search)
      - [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording)
      - [`§ Registered Skills § Running a registered skill`](#running-a-registered-skill)
      - [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)
      - [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)
      - [`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`](/specs/methodology/design-workflow/design-refactor-refine.md#how-a-search-is-asked)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads)
      - [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references)
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § A Definition and Its Instances`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#a-definition-and-its-instances)
      - [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability)
      - [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)

  - **Skill:** audit-spec-implementation \
    **The Rules It Serves:**
      - [`specs/methodology/code.md`](/specs/methodology/code.md)
      - [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)
      - [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes)
      - [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views)
      - [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check)
      - [`specs/AGENTS.md`](/specs/AGENTS.md)
      - [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)
      - [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)
      - [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment`](/specs/methodology/design-workflow/audit-assignment.md#an-audit-assignment)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)
      - [`specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs`](/specs/methodology/semantic-check-methods/code-against-its-specs.md#the-code-against-its-specs)
      - [`specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code`](/specs/methodology/semantic-check-methods/technical-overview-against-the-code.md#the-technical-overview-against-the-code)
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)
      - [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)
      - [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

### Running a registered skill

For work a registered skill covers, invoke the skill through the agent harness when its entry is verified against this checkout. Otherwise open the skill's `SKILL.md` directly from this checkout. Follow that workflow, including the steps before and after each script.

In every Spec of Record command, expand the leading `python` through the `setup-spec-of-record` skill before launching the script. That skill's launcher selects the Python interpreter, and every process the script starts uses it too. The launcher first checks the packages installed for that interpreter, and refuses to start the script where one is missing or incompatible. Take in its refusal as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The same skill's command for setting up the environment still runs then, and repairs the packages.

Run skill scripts on the host, the machine the agent harness runs on, from the root folder of the checkout there. A command's paths are written from that folder, in a checkout that is a copy too. In a shell already running on the host, run the prescribed command directly. From an isolated shell, use the agent harness's facility for running a command on the host. Take in the result on the host as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, and diagnose a missing tool from it.
