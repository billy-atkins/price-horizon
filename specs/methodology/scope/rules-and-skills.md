## Rules and Skills

The methodology's files state Spec of Record's methodology rules. The shared design workflow follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine). The skills that [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills) registers sequence their own work, record what goes wrong while following it, and check whether a result conforms. A cold agent needs them to follow the methodology in practice. [`specs/AGENTS.md`](/specs/AGENTS.md) states the constitutional principles and routes each task to its governing procedure. The methodology's files and [`specs/AGENTS.md`](/specs/AGENTS.md) make up the core canon ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The skills, with the code they share and the files of their scripts' tests, the fixture files those tests read among them, are the rest of the canon. [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) names the paths each holds. Where a skill and a methodology rule disagree, the methodology rule governs, and the skill is what needs correcting.

Where a script and the canon disagree, the script is wrong and is changed. The one exception is a script check that holds the canon to another of its own rules: there the canon's text is what changes. The scripts are the canon's mechanical arms and hands.

**Where a rule lives.** What a rule governs decides where it lives, never where it stands today. The questions are:
- **A specification rule?** Whether the rule is a specification rule, and not an operating rule, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines each.
- **More than one skill needs it?** Whether more than one skill applies the rule. A working file's form is needed by each skill that reads or writes the file.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A specification rule?, More than one skill needs it?

| A specification rule? | More than one skill needs it? | Lives In |
|---|---|---|
| true | - | the core canon, and never in a skill |
| false | true | the core canon, above the skills |
| false | false | that skill |

A way of doing the work, such as how a check is made, is an operating rule. One skill may send its reader to another skill to run it. That shares no way of doing the work, and each skill keeps its own.

**A step more than one skill takes.** Such a step stands once in the core canon. [`specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`](/specs/methodology/design-workflow/builders-steps.md#the-builders-steps) holds the steps every design takes. Each skill taking the step cites its section at the point of its Workflow where the step is due. It adds only what its own work asks. The step then counts as that skill's own. A rule or a check the step cites is cited by the skill there. A shared step names what differs between the skills in terms they share, and never as a case for one skill.

A skill keeps a rule in the form [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) gives a rule it keeps, with its check named beside it.

A rule without a check is a suggestion, so every rule of Spec of Record is enforced. A rule added or changed takes its check with it, in the same change. [`§ Rules and Skills § What Checks a Rule`](#what-checks-a-rule) says what checks each. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) says over what a check of the files or the code is run, a design's work or the audit's units.

**A rule standing without a check.** Some rules stand without a check over working files. An audit of files that never last would cost more than it finds. The rules are:
- [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) has none over any working file. No audit reads a working file. The user holds the working files to it in reading them.
- The layout of a file's lines has none over a file no check validates. [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) states part of the layout. [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) states the rest, for a block of fields. The files are a skill's own output that no design's log entry names, a design once it is complete or abandoned, and any plan other than a design document. Each is read only by the work it was written for.

A check's report that a design's log entry names is held to the layout, by [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks). The skill writing the design reads the report's records by it.


### Semantic Checks

**Records:**
  - **Name:** script-follows-the-canon \
    **Tests:** each unit of a script does what the canon says, wherever the canon states what the unit is to do. Where the two disagree, the script is reported as the side to change, but for the exception this section gives a script check that holds the canon to another of its own rules \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Skill form

    **Unit:** per unit of a skill's script or of the code the skills share

### What Covers a Section

Every section of [`specs/AGENTS.md`](/specs/AGENTS.md) and of the methodology's files that states a rule is covered. The sections stating no rule of their own are:
- those of the methodology's `architecture.md` and `index.md`;
- those of its worked examples under `examples/`;
- those of each form template, told by its name ([`specs/methodology/scope/form-templates.md § Form Templates`](/specs/methodology/scope/form-templates.md#form-templates));
- each record section of `Script Checks` or `Semantic Checks`.

Whether a section stating a rule is covered is decided by its answers to the questions:
- **Named by its reading audit?** Whether a reading audit names the section, or one it sits under, as one it enforces. The audit is the one [`§ Rules and Skills § What Checks a Rule`](#what-checks-a-rule) has check the section's specification rules.
- **Named by a Skipped Step?** Whether a Skipped Step's Sections ([`§ Rules and Skills § Skipped Steps`](#skipped-steps)) names the section, or one it sits under, as one stating operating rules.
- **A check's record under it?** Whether a check's record stands directly under the section ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)). A record covers no section beneath that one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Named by its reading audit?, Named by a Skipped Step?, A check's record under it?

| Named by its reading audit? | Named by a Skipped Step? | A check's record under it? | The Section |
|---|---|---|---|
| true | - | - | is covered |
| false | true | - | is covered |
| false | false | true | is covered |
| false | false | false | is covered by nothing, and is reported |

**The checks of one section.** The checks standing under a section enforce all of it between them, so each of the section's rules has at least one of them checking it. Until a section's checks move into records, the entries of the check tables naming it count among the checks standing under it. An audit that reads only part of a section it names says which part. The audits that name one section read all of it between them, each part once. A part governing only the working files is left out.

**The step applying an operating rule.** A step under a registered skill's `## Workflow` applies each operating rule of the core canon, and cites it as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has a skill cite a rule governing its work. A step citing a shared step that cites the rule needs no citation of its own. Where a step and an audit both name a section, [`§ Rules and Skills § What Checks a Rule`](#what-checks-a-rule) divides the section's rules between them.

### What Checks a Rule

What checks a rule depends on what the rule governs and on where it leaves its trace. Each skill assigns its checks under [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest). An operating rule of the core canon leaves its trace in one of:
- the files the audits read, as the rules of the scope's tree ([`specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope`](/specs/methodology/scope/what-spec-of-record-governs.md#the-shape-of-the-scope)), of the skills registry ([`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills)) and of a skill's form ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)) do;
- a plan or a follow-up, whose form a skill writes;
- a check's report ([`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)), where the rule's step records its result;
- another working file, as the rules of the answers an audit keeps do ([`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer));
- nowhere, as reading fresh does ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh)). No record shows when a place was read.

A skipped step that leaves something wrong in the files is found by what it leaves. One that leaves nothing there is found by what its record names as catching it, such as a review or the user. [`§ Rules and Skills § Skipped Steps`](#skipped-steps) holds a record for each, saying what it leaves and what catches it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A specification rule?, Stated in `code.md`?, Where it leaves its trace \
**Input Values:**
  - Where it leaves its trace: "the files the audits read", "a plan or a follow-up", "a check's report", "another working file", "nowhere"

| A specification rule? | Stated in `code.md`? | Where it leaves its trace | What Checks It |
|---|---|---|---|
| true | false | - | a reading audit of [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs), which [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks) names |
| true | true | - | a check of [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation), which reads the code and which [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) names |
| false | - | "the files the audits read" | a check of those files |
| false | - | "a plan or a follow-up" | the script and the steps of the skill that writes it |
| false | - | "a check's report" | the script of the skill writing the design, as it validates the report before the check's entry is appended |
| false | - | "another working file" | the script of the skill whose work the file serves |
| false | - | "nowhere" | the step applying it, in the entry point, the shared design workflow or a registered skill |

### Skipped Step

A Skipped Step describes what can go wrong when a step carrying out an operating rule is missed. Keep at least one such record so the coverage check can detect the loss of the list. A Skipped Step is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ Rules and Skills § Skipped Steps`](#skipped-steps):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Skipped Steps \
**Reference Key:** Failure

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Failure | true | true | | text | the failure, in a few words |
| Sections | false | true | | text | the sections stating the operating rules the failure skips, as a list, an item to each citation |
| Rule | false | true | | text | a citation of the place stating the rule the failure breaks |
| Leaves | false | true | | text | what the failure leaves in the files |
| Caught By | false | true | | text | the checks catching the failure, as a list. A check a skill makes is named as Carried Out By names one ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)). A check with a record is named by a reference to it, and one a place describes by a reference to the place. The user is named where the user is its check |

### Skipped Steps

**Records:**
  - **Failure:** a fact placed, cited or formed against its rule \
    **Sections:**
      - [`specs/AGENTS.md § Writing specs`](/specs/AGENTS.md#writing-specs)

    **Rule:** [`specs/AGENTS.md § Writing specs`](/specs/AGENTS.md#writing-specs) \
    **Leaves:** the fact, placed, cited or formed against its rule \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) reading audits

  - **Failure:** a semantic check made without reading how it is made \
    **Sections:**
      - [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check)
      - [`specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source`](/specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md#how-a-summary-distorts-its-source)
      - [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording)
      - [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks)
      - [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units)
      - [`specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`](/specs/methodology/semantic-check-methods/directory-summary-currency.md#directory-summary-currency)
      - [`specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions`](/specs/methodology/semantic-check-methods/index-descriptions.md#index-descriptions)
      - [`specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency`](/specs/methodology/semantic-check-methods/counterpart-currency.md#counterpart-currency)
      - [`specs/methodology/semantic-check-methods/scenario-coverage.md § Scenario Coverage`](/specs/methodology/semantic-check-methods/scenario-coverage.md#scenario-coverage)
      - [`specs/methodology/semantic-check-methods/where-a-rule-lives.md § Where a Rule Lives`](/specs/methodology/semantic-check-methods/where-a-rule-lives.md#where-a-rule-lives)
      - [`specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`](/specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md#whether-the-home-holds-the-fact)
      - [`specs/methodology/semantic-check-methods/ordinals-and-counts.md § Ordinals and Counts`](/specs/methodology/semantic-check-methods/ordinals-and-counts.md#ordinals-and-counts)
      - [`specs/methodology/semantic-check-methods/markup.md § Markup`](/specs/methodology/semantic-check-methods/markup.md#markup)
      - [`specs/methodology/semantic-check-methods/glossary-terms.md § Glossary Terms`](/specs/methodology/semantic-check-methods/glossary-terms.md#glossary-terms)
      - [`specs/methodology/semantic-check-methods/construct-choice-and-form.md § Construct Choice and Form`](/specs/methodology/semantic-check-methods/construct-choice-and-form.md#construct-choice-and-form)
      - [`specs/methodology/semantic-check-methods/placement.md § Placement`](/specs/methodology/semantic-check-methods/placement.md#placement)
      - [`specs/methodology/semantic-check-methods/finished-style.md § Finished Style`](/specs/methodology/semantic-check-methods/finished-style.md#finished-style)
      - [`specs/methodology/semantic-check-methods/agent-agnostic.md § Agent Agnostic`](/specs/methodology/semantic-check-methods/agent-agnostic.md#agent-agnostic)
      - [`specs/methodology/semantic-check-methods/skill-form.md § Skill Form`](/specs/methodology/semantic-check-methods/skill-form.md#skill-form)
      - [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency)
      - [`specs/methodology/semantic-check-methods/principles-held.md § Principles Held`](/specs/methodology/semantic-check-methods/principles-held.md#principles-held)
      - [`specs/methodology/semantic-check-methods/feedback-received.md § Feedback Received`](/specs/methodology/semantic-check-methods/feedback-received.md#feedback-received)
      - [`specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs`](/specs/methodology/semantic-check-methods/code-against-its-specs.md#the-code-against-its-specs)
      - [`specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code`](/specs/methodology/semantic-check-methods/technical-overview-against-the-code.md#the-technical-overview-against-the-code)

    **Rule:** [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) \
    **Leaves:** a breach the check reads for, left in the files unfound \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) reading audits
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) reading checks

  - **Failure:** a direct edit made without the user's approval \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a new branch made without the user's approval \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A New Branch`](/specs/methodology/design-workflow/design-refactor-refine.md#a-new-branch) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a review's entry naming no model and effort \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) \
    **Leaves:** a log entry naming no model and reasoning effort, refused as it is appended \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** the commit history read for why the files say what they say \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** text located in research by a lookup outside the search \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a review's model and effort not offered \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a design fixed past a run's length \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) \
    **Leaves:** a log holding a revision or a launch after a run reached its length, with no step back between \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** the plan's approval offered or taken before a plan stands \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) \
    **Leaves:** a recorded approval without current frame agreement and completed drafting. An offer alone can leave no evidence \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a step stated without its reach researched \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) \
    **Leaves:** the step patched \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a passage written without zooming out \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](/specs/methodology/design-workflow/design-refactor-refine.md#the-zoom-out) \
    **Leaves:** the passage patched \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a moved step not taken through Design, Refactor, Refine \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a finding left unmarked \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) \
    **Leaves:** a finding in the round's report holding no mark \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a finding missing its rationale, its possible fix or its reason \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) \
    **Leaves:** a kept finding in the round's report holding no rationale or no possible fix, or a possible fix in neither of its forms. A dropped finding there may hold no reason \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a finding judged wrong raised again with no new argument \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) \
    **Leaves:** the finding in the round's report \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round)

  - **Failure:** findings weighed, or the earlier reports read, before all are collected \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) \
    **Leaves:** the report's Reading, showing what the review read \
    **Caught By:**
      - the user

  - **Failure:** an audit's finding left untriaged \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) \
    **Leaves:** a builder's triage of an audit holding no Finding that names, in its Audit Findings, a finding the audit run's report holds \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a self-review short of its reading and questions \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) \
    **Leaves:** a plan that leaves a participant unable to finish at project scale, a missing Delivery Record, an account that overlooks a blocked handoff or recovery, or a fault at a place the builder recorded as examined \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review), for a failure in use
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review), for a failure in the plan
      - the user

  - **Failure:** a round's change proven by rereading it alone \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](/specs/methodology/design-workflow/design-refactor-refine.md#change-and-prove) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** something the user says at the apply acted on before its kind is told \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § What the User Says at the Apply`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-says-at-the-apply) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a script changed with no differential test \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) \
    **Leaves:** a self-review's report recording no differential test of a changed script \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a direct edit of a script's file approved with no result of its tests shown \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits) \
    **Leaves:** nothing in the files, the edit standing as any other direct edit does \
    **Caught By:**
      - the user

  - **Failure:** a post-apply review started without the design script's check of the order \
    **Sections:**
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](/specs/methodology/working-files/design-log-entry.md#script-checks) \
    **Leaves:** a post-apply review whose launch lacks a current reading of the applied work \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** an adversarial review without an earned start \
    **Sections:**
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) \
    **Leaves:** a returned adversarial review with no valid launch for the work it read \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** a draft on goals or a frame the user has not agreed to \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** a log holding no agreement to the drafted goals and frame, or an agreement entered without the self-review and the adversarial review of the proposal agreed to \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** application goals or a frame offered without the effects on product promises \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a sweep that overlooks a result because the product account is missing \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** a scope that misses a result a person or external system can rely on \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** approval sought to record a suspected defect during reverse engineering \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** outstanding questions never offered for review \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** agreement sought without explaining the benefits or how the viable choices differ \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** goals offered on untested assumptions about the purpose or reach of the change \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** an unsupported benefit or a missing member, or the first self-review of a major version recording no `purpose re-evaluation` Builder Check, or one whose Places Checked leave out a place the Purpose cites \
    **Caught By:**
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: purpose-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a settlement stating no cause or no miss \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) \
    **Leaves:** a round's Settlement holding no Cause, or a flaw's Cause holding no Miss \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a round settled finding by finding \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) \
    **Leaves:** the round's Settlement, showing each finding settled where it sits \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a round settled by more than the least change \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) \
    **Leaves:** the round's Settlement, showing a change past the least of the revisions at its causes \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a change settling short given no reason \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) \
    **Leaves:** a Settlement holding no Departure Reason where its change settles less than the finding's possible fix reaches. No field the script compares shows it \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a change proposed before the misses are asked \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) \
    **Leaves:** nothing in the files. A report says what was read. It never says when \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a user's answer to a call left unrecorded \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** an applied Decision Table or State Machine left untraced \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) \
    **Leaves:** a self-review's report over applied work. A Decision Table or a State Machine stands in a section the diff changed, and the report holds no Trace of it, or a Trace leaving a path out \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** another mechanism left untraced \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) \
    **Leaves:** a self-review's report showing the traces it records \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** an approval ending the review logged as no plan-approval entry \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval) \
    **Leaves:** a log holding no `plan-approval` entry \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)

  - **Failure:** a set of steers closed with no steer entry \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** a Steering Decision no `steer` entry names once its set has closed \
    **Caught By:**
      - the user

  - **Failure:** a steer acted on before its set closes \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) \
    **Leaves:** a design rebuilt, or a round ended, from a steer before the `steer` entry of its set. The log shows this only in the order of its entries. A set closed with a question of the builder's still open leaves nothing \
    **Caught By:**
      - the user

  - **Failure:** work running at a set's close neither stopped nor continued by the rule, or the user not told which \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) \
    **Leaves:** a set's entry whose Running Work leaves out work then running, or does not say whether it was stopped or continued. It can also leave a check that handed back findings and was then stopped, the check's report stating no ending \
    **Caught By:**
      - the user

  - **Failure:** a step back with no entry of the user's call \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) \
    **Leaves:** a required stop followed by a revision or launch without the step back or its answer. An unanswered stop alone establishes no omission \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** a design reassessment chosen at the step back made with no diagnosis \
    **Sections:**
      - [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) \
    **Leaves:** no diagnosis for the recorded choice, or a dependent action that preceded the diagnosis even if one was recorded later \
    **Caught By:**
      - [`specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]`](/specs/methodology/working-files/diagnosis.md#script-checks), where the entry stands
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks), for a missing or late entry
      - the user

  - **Failure:** a nit judged harmless that harms the work \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Nit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-nit) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** goals or a frame letting findings in left unrevised \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a case, a principle or a Frame Outcome naming no goal \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part) \
    **Leaves:** a case of the frame's Scope, a principle of the Approach or a Frame Outcome whose Goals names no goal \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a review reading another working file \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads) \
    **Leaves:** nothing in the files, but where the read surfaces in a finding or a reference in the review's report \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round)

  - **Failure:** a marked finding with no supporting rule or recognizable design anchor \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) \
    **Leaves:** a marked finding that names no goal, Frame Outcome or step Objective and cites no rule it breaks. It may instead name one the design reviewed does not hold, and that no Goal Judgment holds as the wording of an earlier goal \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** the autopilot run otherwise than its rules have it \
    **Sections:**
      - [`specs/methodology/autopilot.md § Autopilot`](/specs/methodology/autopilot.md#autopilot)

    **Rule:** [`specs/methodology/autopilot.md § Autopilot`](/specs/methodology/autopilot.md#autopilot) \
    **Leaves:** the autopilot enabled before the goals and the frame are agreed, or a call the autopilot settled with an answer its table does not give. A call that should have stopped the work for the user can stand settled without the user's word. At the autopilot's end, the user can be left unshown an approval the autopilot gave or an observation it kept \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - the user

  - **Failure:** a reviewer's kept finding dropped on the builder's own call \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) \
    **Leaves:** a dropped Settlement departing from its writer's kept verdict, holding a Departure Reason and no User Decision. No field the script compares tells it from a drop the user made \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a Settlement missing its indicators \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) \
    **Leaves:** a Settlement holding no Required By. Its Required By may instead name goals or rules, with no Justifying Goals or Justifying Rules beside it. The Settlement of a kept finding may hold no Fix Authority \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a tertiary fix made without the user's call \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) \
    **Leaves:** a tertiary Settlement, or one whose change reaches a tertiary place, holding a Fix Authority other than the user's or no User Decision \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** an order left unassigned or made shallower \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) \
    **Leaves:** a Settlement or a Changed Place holding no Order, or one shallower than its lineage gives \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a departure given no reason \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) \
    **Leaves:** a Settlement departing from a finding it settles, in verdict, in where it lies or in lineage, and holding no Departure Reason \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a reported design flaw settled unconfirmed \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) \
    **Leaves:** a call brought to the user, or a Settlement under another verdict, for a finding its writer marks a design flaw. No research on the finding's issue confirms the verdict \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a finding settled or dropped against the test \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) \
    **Leaves:** the round's Settlement, showing each finding it settles and drops \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a finding wrongly classified as a review observation \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads) \
    **Leaves:** a Settlement whose Verdict calls a finding a review observation. No field the script compares shows it \
    **Caught By:**
      - the user

  - **Failure:** a review observation counted \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads) \
    **Leaves:** the entry's counts include a settled review observation \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Failure:** a review observation left unsifted, kept unrecorded, or left out of an audit's triage \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) \
    **Leaves:** a settlement of a review observation holding no sift, a kept sift naming no record of the design keeping it, or a builder's triage of an audit naming no report of the audit run it triages or leaving out a review observation that report holds \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** an observation the builder noticed outside a check, one the user should be made aware of, left unrecorded \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a user's edit at the apply not confirmed, logged or checked \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit`](/specs/methodology/working-files/steering-decision.md#the-users-own-edit) \
    **Leaves:** a file changed outside the steps' bound that no entry names, or a self-review's report leaving a user's edit unchecked \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-changed-files`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-changed-files`
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - the user

  - **Failure:** a design's changes read from outside their home \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) \
    **Leaves:** a rule reading a design's changes otherwise \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** something the user approves shown without its summary \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** the reach and wording checks left unrun \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) \
    **Leaves:** retired wording left within the steps' bound, or a file changed outside it that no entry names \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** the work's checks left unrun over the work \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) \
    **Leaves:** a breach the work caused, left in the files \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** the construct checks left unrun at the self-review \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) \
    **Leaves:** a construct's gap or overlap in the applied text carried to the post-apply review \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Construct choice and form

  - **Failure:** the rules that set the work not read again on resuming \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** findings grouped before the earlier reports are read \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** settling reads missing a finding's evidence \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) \
    **Leaves:** a round's Settling Reads, with the Read Assessments the log's handed-off judgments hold, leaving out a place a marked finding's Evidence names \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settling-reads-cover-the-evidence]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a self-review's reads missing a miss's place \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) \
    **Leaves:** a self-review's Reads leaving out a place a Miss of the phase names \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a settlement naming no earlier report \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) \
    **Leaves:** a round's Settlement leaving out an earlier report of its phase \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: earlier-reports-listed]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a tactical fix short of its Search's matches \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) \
    **Leaves:** a tactical fix made at fewer than every place its Search matched \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a tactical fix made with no Search \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/checks-report/cause.md § Proposed Change`](/specs/methodology/working-files/checks-report/cause.md#proposed-change) \
    **Leaves:** a Cause's Proposed Change of the Kind tactical fix naming no Search \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a Trace or a continuing Cause stating no outcome \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) \
    **Leaves:** a Trace or a Cause stating no outcome of the table its Rule holds. The Trace is of a mechanism the steps change, in a self-review before the adversarial review. The Cause is one continuing an earlier Cause \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a full review passing over a goal or frame part or leaving its judgment unsupported \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)

    **Rule:** [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) \
    **Leaves:** a method in a proposed Name or Description, a missing judgment or one whose reason rests on a previous pass, overlooks a duplicate commitment, excludes an alternative without showing the loss or assumes a benefit the steps cannot deliver \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), for whether an answer naming a design flaw is borne out by that flaw's finding
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame), before each offer
      - the user

  - **Failure:** the goals and frame test left unasked, unrecorded or not borne out \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) \
    **Leaves:** a self-review's report before an adversarial round, lacking the Trace of a mechanism the test reaches. A round's report may lack the continuing Cause it owes for a decision that draws findings again. Either report may state an outcome the goals and the frame do not bear out \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a researched place left unassessed \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) \
    **Leaves:** a place outside the design that the research read or a Search matched, with an assigned goal for which research provides no verdict \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a sweep unrecorded \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) \
    **Leaves:** a frame's Scope recording no method for its sweep \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a sweep short of the change's rules and terms \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** Assessed Areas missing a passage within the sweep's bound. The passage states part of a rule the change states, or uses a term the change defines or redefines, or cites an area the sweep finds will change \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a working file changed by a design's step \
    **Sections:**
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)

    **Rule:** [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) \
    **Leaves:** a step's What naming the working file \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-scope`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-scope`

  - **Failure:** a design document out of its form \
    **Sections:**
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)
      - [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)
      - [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own)
      - [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)
      - [`specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding`](/specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md#a-form-the-methodology-is-still-adding)
      - [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds)
      - [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)
      - [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through)
      - [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code`](/specs/methodology/working-files/design-document/design-changing-code.md#a-design-changing-code)
      - [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp)

    **Rule:** [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) \
    **Leaves:** a design document out of its form \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a design's records out of their record types \
    **Sections:**
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part)
      - [`specs/methodology/working-files/design-document/frame-part.md § Scope Case`](/specs/methodology/working-files/design-document/frame-part.md#scope-case)
      - [`specs/methodology/working-files/design-document/frame-part.md § Approach Principle`](/specs/methodology/working-files/design-document/frame-part.md#approach-principle)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome`](/specs/methodology/working-files/design-document/frame-part.md#frame-outcome)
      - [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area)
      - [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step`](/specs/methodology/working-files/design-plan-step.md#design-plan-step)
      - [`specs/methodology/working-files/retired-phrase.md § Retired Phrase`](/specs/methodology/working-files/retired-phrase.md#retired-phrase)
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)
      - [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)

    **Rule:** [`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form) \
    **Leaves:** a step, a step Objective, a goal, a part of the frame, an Assessed Area, a steer, a retired phrase or a kept observation out of its record type \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]`](/specs/methodology/working-files/kept-observation.md#script-checks)

  - **Failure:** a logged entry edited, moved or inserted after its event \
    **Sections:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) \
    **Leaves:** a log holding an entry whose record of its event was changed, or one standing where its event did not happen \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** a check cut short left unsettled \
    **Sections:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) \
    **Leaves:** a report of a check cut short holding a finding no Settlement settles, or stating no ending \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - the user

  - **Failure:** a design's own working files left out of the form its apply lands \
    **Sections:**
      - [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form)

    **Rule:** [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form`](/specs/methodology/working-files/kinds-of-working-file.md#when-a-working-file-takes-a-changed-form) \
    **Leaves:** the design's working files in a form no longer in force, which its later checks refuse \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Failure:** log entries out of their count or their order \
    **Sections:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) \
    **Leaves:** log entries out of their count or their order \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Failure:** a design's dependencies out of sync with the workstack \
    **Sections:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Rule:** [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) \
    **Leaves:** designs whose Depends On Designs lead back to one another, or a design its builder goes on working while its Depends On Designs names a finished or gone design \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-workstack`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-workstack`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Failure:** a design's Status out of sync with the workstack \
    **Sections:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Rule:** [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) \
    **Leaves:** a design standing approved or applying while its Depends On Designs names an unfinished design \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-workstack`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-workstack`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Failure:** a blocked design worked past its agreed goals and frame \
    **Sections:**
      - [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)

    **Rule:** [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) \
    **Leaves:** a design's work gone on past its agreed goals and frame while its Depends On Designs names an unfinished design \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-workstack`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-workstack`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Failure:** a design's reference to another file unresolved \
    **Sections:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Rule:** [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) \
    **Leaves:** a reference to another file that does not resolve \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-cited-headings`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-cited-headings`

  - **Failure:** a step's place out of the design's Scope \
    **Sections:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Rule:** [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) \
    **Leaves:** a step's What naming a place the design's Scope does not let it change \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-scope`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-scope`
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a construct or a table in an Objective \
    **Sections:**
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)

    **Rule:** [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) \
    **Leaves:** a step Objective holding a construct or a table \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** an Objective stating no outcome \
    **Sections:**
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)

    **Rule:** [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) \
    **Leaves:** an Objective written too specifically, one stating a means. The means may be how its step is implemented, a construct, a place in a file, a name the apply writes, wording that is not the user's, or a list of the edits its step makes \
    **Caught By:**
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a passage the post-apply review reads left false \
    **Sections:**
      - [`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)

    **Rule:** [`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective) \
    **Leaves:** a passage in the reach the post-apply review reads, within the steps' bound or outside it, left false with a step's change \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a change made in the apply that is none of the design's changes \
    **Sections:**
      - [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)

    **Rule:** [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) \
    **Leaves:** a change outside the steps' bound that no entry names \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-changed-files`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-changed-files`

  - **Failure:** a design sent back for an accepted tactical fix it owns \
    **Sections:**
      - [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval)

    **Rule:** [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a fix given a kind its change does not bear out \
    **Sections:**
      - [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes`](/specs/methodology/design-workflow/flaws-and-fixes.md#flaws-and-fixes)

    **Rule:** [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) \
    **Leaves:** a Possible Fix's or a Proposed Change's Kind that the fix's change does not bear out. No field the script compares tells it from a Kind the change bears out \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a finding over applied work settled where it does not lie \
    **Sections:**
      - [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes`](/specs/methodology/design-workflow/flaws-and-fixes.md#flaws-and-fixes)

    **Rule:** [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) \
    **Leaves:** a Finding's or a Settlement's Lies In naming a place the finding does not lie in. No field the script compares tells it from a Lies In naming the right place \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a steer recorded out of its form \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) \
    **Leaves:** a Decision not giving the essence of what its steer decided \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a revising steer not naming the steer it revises \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** a revising steer's Decision not naming the steer it revises \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a steer quoting only part of the user's words \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit`](/specs/methodology/working-files/steering-decision.md#steer-direction-feedback-other-work-or-the-users-edit) \
    **Leaves:** a Steer quoting only part of the user's words that decided \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a steer of a Type other than its own \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) \
    **Leaves:** a steer of a Type other than its own \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a set of steers changing the goals or the frame applied unconfirmed \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** an unanswered question read as agreed \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** an earlier steering decision rewritten \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a design lagging a steer \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** a design not yet carrying out a directive it records, or departing from an agreement with no revision recorded citing it \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a frame out of sync with its steers or its steps \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) \
    **Leaves:** a frame out of sync with its directives, with an agreement it has not revised on the record, or with its steps, such as a Frame Outcome untrue of the steps \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a design's part holding other than its form has it hold \
    **Sections:**
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)

    **Rule:** [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) \
    **Leaves:** an Out of Scope naming another working file, or a canon design's Impact on the Application Specs holding less beside its items than [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it hold \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a hand-off that nothing holds \
    **Sections:**
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)

    **Rule:** [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) \
    **Leaves:** an item of Out of Scope or of Impact on the Application Specs handing on work no design or follow-up holds \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a decision of the user's left out of the steers \
    **Sections:**
      - [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)

    **Rule:** [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) \
    **Leaves:** a design's steers missing a decision the user gave \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a report not recording its settlement \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)
      - [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement)
      - [`specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed`](/specs/methodology/working-files/checks-report/check-ending.md#ending-statement-owed)
      - [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)
      - [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round)
      - [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)

    **Rule:** [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) \
    **Leaves:** a check's report not recording how its findings were settled \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a check's report out of its form \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)
      - [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places)
      - [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record)
      - [`specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading`](/specs/methodology/working-files/checks-report/reviewer-reading.md#reviewer-reading)
      - [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals)
      - [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment)
      - [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment)
      - [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)
      - [`specs/methodology/working-files/checks-report/finding.md § Report Evidence`](/specs/methodology/working-files/checks-report/finding.md#report-evidence)
      - [`specs/methodology/working-files/checks-report/finding.md § Possible Fix`](/specs/methodology/working-files/checks-report/finding.md#possible-fix)
      - [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies)
      - [`specs/methodology/working-files/checks-report/finding.md § Kinds of Fix`](/specs/methodology/working-files/checks-report/finding.md#kinds-of-fix)
      - [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search)
      - [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment)
      - [`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace)
      - [`specs/methodology/working-files/checks-report/trace.md § Trace Path`](/specs/methodology/working-files/checks-report/trace.md#trace-path)
      - [`specs/methodology/working-files/checks-report/trace.md § Mechanism Outcomes`](/specs/methodology/working-files/checks-report/trace.md#mechanism-outcomes)
      - [`specs/methodology/working-files/checks-report/builder-check.md § Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#builder-check)
      - [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check)
      - [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record)
      - [`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)
      - [`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss)
      - [`specs/methodology/working-files/checks-report/cause.md § Proposed Change`](/specs/methodology/working-files/checks-report/cause.md#proposed-change)

    **Rule:** [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) \
    **Leaves:** a check's report lacking a part, a field or a record its form gives it \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** an audit's triage not recording what the design caused \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) \
    **Leaves:** the builder's triage of an audit not recording each finding as caused by the design or not \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a report handed back unchecked \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review) \
    **Leaves:** a report out of its form as settling starts \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Failure:** a reviewer's part of a report changed by the builder \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part)

    **Rule:** [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) \
    **Leaves:** a part its cold agent wrote no longer matching the fingerprint its Hand-back holds \
    **Caught By:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

  - **Failure:** a cause or a miss the files do not bear out \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) \
    **Leaves:** a Cause's decision or a Miss the files do not bear out \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a verdict the files do not bear out \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) \
    **Leaves:** a Finding's Verdict the files do not bear out \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a Builder Check's Result the files do not bear out \
    **Sections:**
      - [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks)

    **Rule:** [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) \
    **Leaves:** a Builder Check's Result the files do not bear out \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a log entry out of its type \
    **Sections:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) \
    **Leaves:** a log entry out of its type, refused as it is appended \
    **Caught By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the validation review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a design applied over uncommitted changes \
    **Sections:**
      - [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes)

    **Rule:** [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a design's changes committed with another's \
    **Sections:**
      - [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)

    **Rule:** [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a design's changes committed unbidden \
    **Sections:**
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)

    **Rule:** [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) \
    **Leaves:** a commit that no entry of the user's authorization covers. An entry alone does not show that the user spoke \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - the user

  - **Failure:** a commit message not naming each edit \
    **Sections:**
      - [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)

    **Rule:** [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) \
    **Leaves:** a commit message leaving out a direct edit or an edit of the user's \
    **Caught By:**
      - the user

  - **Failure:** a send-back setting aside its kept changes \
    **Sections:**
      - [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)

    **Rule:** [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a sent-back design's kept changes read as the last commit \
    **Sections:**
      - [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)

    **Rule:** [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) \
    **Leaves:** changes that are none of the design's \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a design worked out of its machines' order \
    **Sections:**
      - [`specs/methodology/design-workflow/builders-steps.md § The Builder's Steps`](/specs/methodology/design-workflow/builders-steps.md#the-builders-steps)
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work)

    **Rule:** [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) \
    **Leaves:** a log whose entries stand out of the machines' order. Work no entry records leaves nothing \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]`](/specs/methodology/working-files/design-log-entry.md#script-checks-1)
      - the user

  - **Failure:** a review started with more than the standard brief, a brief of a skill's own among it \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § Filling a Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#filling-a-brief)

    **Rule:** [`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** an audit started with more than its task and what its run is given \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What an Audit Is Given`](/specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** research started with more than the research brief, a brief of a skill's own among it \
    **Sections:**
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-research-brief)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § Filling a Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#filling-a-brief)

    **Rule:** [`specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-research-brief) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a summary at the apply started with more than the summary brief \
    **Sections:**
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-summary-brief)
      - [`specs/methodology/design-workflow/cold-agent-briefs.md § Filling a Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#filling-a-brief)

    **Rule:** [`specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-summary-brief) \
    **Leaves:** nothing the script reads \
    **Caught By:**
      - the user

  - **Failure:** a changed file's row left unsettled from its summary \
    **Sections:**
      - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work)

    **Rule:** [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: writing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) \
    **Leaves:** a row of an `index.md` that does not describe the file as the apply wrote it \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a review not sized by its design's Scope \
    **Sections:**
      - [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)

    **Rule:** [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) \
    **Leaves:** the design's log, whose entries name each review's effort \
    **Caught By:**
      - the user

  - **Failure:** a review launched with settings the user did not choose or accept \
    **Sections:**
      - [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort)

    **Rule:** [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort) \
    **Leaves:** a review's log entry recording settings that differ from those the user chose or accepted \
    **Caught By:**
      - the user

  - **Failure:** an audit in an apply run over other sub-scopes than the user settled \
    **Sections:**
      - [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence)
      - [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment`](/specs/methodology/design-workflow/audit-assignment.md#an-audit-assignment)

    **Rule:** [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) \
    **Leaves:** the request's sub-scopes and what the run read. The audit of the specs preserves both the requested readings and their coverage. The code audit preserves its evidence for its assigned revision \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/design-log-entry.md#script-checks)

  - **Failure:** an implementation review misses applicable project guidance \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads) \
    **Leaves:** no trace of what the reviewer read. A plan or its implementation can omit a practice the project chose for the task \
    **Caught By:**
      - the user

  - **Failure:** a planner or writer overlooks applicable project guidance \
    **Sections:**
      - [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills)

    **Rule:** [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills) \
    **Leaves:** the plan or resulting work can miss a practice that the project chose. Skipping the reading itself can leave no trace \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** a follow-up written out of its form \
    **Sections:**
      - [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)

    **Rule:** [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) \
    **Leaves:** an invalid list or entry \
    **Caught By:**
      - [`specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]`](/specs/methodology/working-files/follow-up.md#script-checks)

  - **Failure:** a reference naming a heading that does not exist \
    **Sections:**
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)

    **Rule:** [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) \
    **Leaves:** the reference \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

  - **Failure:** a fact given a second home \
    **Sections:**
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)

    **Rule:** [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) \
    **Leaves:** the fact stated twice \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Where a rule lives

  - **Failure:** a term used against its sense \
    **Sections:**
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)

    **Rule:** [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) \
    **Leaves:** the term's use \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Glossary terms

  - **Failure:** a sentence holding several cases \
    **Sections:**
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)

    **Rule:** [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-case-to-a-sentence) \
    **Leaves:** the sentence \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Where a rule lives

  - **Failure:** a citation bare where it owed more \
    **Sections:**
      - [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)

    **Rule:** [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) \
    **Leaves:** a citation bare where it owed its application or its reason \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Whether the home holds the fact

  - **Failure:** a view or a counterpart left out of sync \
    **Sections:**
      - [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#keeping-specs-in-sync)

    **Rule:** [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#keeping-specs-in-sync) \
    **Leaves:** the view or the counterpart, out of sync with what the change reached \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Directory summary currency
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Index descriptions
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Diagram currency
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Counterpart currency

  - **Failure:** the technical overview's account of the code left out of sync \
    **Sections:**
      - [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#keeping-specs-in-sync)

    **Rule:** [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) \
    **Leaves:** the technical overview's account, untrue of the code \
    **Caught By:**
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) The technical overview's account of the code

  - **Failure:** a file or a domain placed against its test \
    **Sections:**
      - [`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)
      - [`specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain`](/specs/methodology/spec-placement/naming-a-capability-domain.md#naming-a-capability-domain)

    **Rule:** [`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes) \
    **Leaves:** the file or the domain where its test does not place it \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Placement

  - **Failure:** a section stating rules that no check names \
    **Sections:**
      - [`§ Rules and Skills`](#rules-and-skills)

    **Rule:** [`§ Rules and Skills § What Covers a Section`](#what-covers-a-section) \
    **Leaves:** a section stating rules that nothing covers \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

  - **Failure:** a section stating operating rules no step cites \
    **Sections:**
      - [`§ Rules and Skills § What Covers a Section`](#what-covers-a-section)

    **Rule:** [`§ Rules and Skills § What Covers a Section`](#what-covers-a-section) \
    **Leaves:** a section stating operating rules that no Workflow step cites \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

  - **Failure:** a work not read as its persona's \
    **Sections:**
      - [`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)

    **Rule:** [`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas) \
    **Leaves:** a spec, the documentation, or a design changing code, that does not read as its persona's \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a review not framed as its persona \
    **Sections:**
      - [`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)

    **Rule:** [`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** a technical change breaking its product file's promise \
    **Sections:**
      - [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability)

    **Rule:** [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) \
    **Leaves:** the technical file, breaking a promise its product file makes \
    **Caught By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Counterpart currency

  - **Failure:** a code design reaching beyond one module \
    **Sections:**
      - [`specs/methodology/spec-placement/product-module.md § A Product Module`](/specs/methodology/spec-placement/product-module.md#a-product-module)

    **Rule:** [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code § One Product Module`](/specs/methodology/working-files/design-document/design-changing-code.md#one-product-module) \
    **Leaves:** a design changing code whose steps' What reaches beyond one module \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a gap the module rule names \
    **Sections:**
      - [`specs/methodology/spec-placement/product-module.md § A Product Module`](/specs/methodology/spec-placement/product-module.md#a-product-module)

    **Rule:** [`specs/methodology/spec-placement/product-module.md § A Product Module`](/specs/methodology/spec-placement/product-module.md#a-product-module) \
    **Leaves:** a design written past the gap \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)
      - the user

  - **Failure:** code handed on with a local task unrun \
    **Sections:**
      - [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments)

    **Rule:** [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments) \
    **Leaves:** code no run of the task has checked \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review)

  - **Failure:** governed code doing what no spec states \
    **Sections:**
      - [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code)

    **Rule:** [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) \
    **Leaves:** code that does what no spec states \
    **Caught By:**
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) Governed code and wiring

  - **Failure:** code a change writes against American English \
    **Sections:**
      - [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code)

    **Rule:** [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) \
    **Leaves:** the code's spelling \
    **Caught By:**
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) American English in code

  - **Failure:** a change to governed code made outside a design \
    **Sections:**
      - [`specs/methodology/code.md § Changing Code § The Route of a Change`](/specs/methodology/code.md#the-route-of-a-change)

    **Rule:** [`specs/methodology/code.md § Changing Code § The Route of a Change`](/specs/methodology/code.md#the-route-of-a-change) \
    **Leaves:** nothing in the files \
    **Caught By:**
      - the user

  - **Failure:** feedback decided before it is taken in \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) \
    **Leaves:** a settling naming a cause outside the builder's own work where the work shows one within it \
    **Caught By:**
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3)
      - the user

  - **Failure:** a refusal or a failing test worked around \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) \
    **Leaves:** a change that stops a script's refusal or a test's failure and leaves what it reported standing \
    **Caught By:**
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - the user

  - **Failure:** the user's words narrowed \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) \
    **Leaves:** a Purpose or a frame's Scope holding less than the user's words ask for. The design's Source and its steers quote those words. An omitted member or an unmet requirement outside the examples narrows a promise about the whole set \
    **Caught By:**
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: purpose-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - the user

  - **Failure:** a targeted run reading another change than the one its audit is given \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) \
    **Leaves:** a part of the design's change no audit read \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]`](/specs/methodology/working-files/design-log-entry.md#script-checks)

  - **Failure:** an amended unit left holding a breach the canon already decides \
    **Sections:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)

    **Rule:** [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](/specs/methodology/design-workflow/design-refactor-refine.md#a-rule-written-whole) \
    **Leaves:** the older breach in a unit the change rewrote, which the targeted audit then reports as the design's own \
    **Caught By:**
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles)

  - **Failure:** a specifications audit returning other readings than requested \
    **Sections:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt)
      - [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report)

    **Rule:** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) \
    **Leaves:** a report whose recorded readings, sub-scopes or inputs differ from those saved for the request \
    **Caught By:**
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
