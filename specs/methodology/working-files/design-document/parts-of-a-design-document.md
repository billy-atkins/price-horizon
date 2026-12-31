## Parts of a Design Document

Each design document is a file of its own, one per change taken through the Design, Refactor, Refine process ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)). [`specs/AGENTS.md § Writing specs § The Skill a Piece of Work Takes`](/specs/AGENTS.md#the-skill-a-piece-of-work-takes) gives the skill writing it. A design changing the specs stands under `.ai/plans/design-specs/`, and one changing code under `.ai/plans/implement-specs/`. Both take this form. A design changing code differs only where [`specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code`](/specs/methodology/working-files/design-document/design-changing-code.md#a-design-changing-code) sets. Each skill's steps and script hold a design to this form. The script reaches the design document tooling the two skills share.

A design document is the plan for its change, the plan [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines. The user's approval of the plan covers the design's goals, its frame and its steps. It does not cover the text or code the apply writes. No audit reads a design ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)).

A design's frame, its steps' Objectives and its Drafts state what the design changes. Each cites the canon's home for a rule it relies on and leaves as it is. None states that rule again. An Approach principle relying on such a rule cites it where the principle uses it. The principle shows how the rule supports its conclusion for each materially different case. The frame distinguishes the cases where a condition changes the conclusion. [`§ Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](#semantic-checks) judges this before the frame is presented and at review.

A design's Problem and its frame's Scope leave out nothing the user asks for in the words its Source and its steers quote. Where the user said all, every or everywhere, the Scope's cases bound a kind of place. The Scope's research method then says how the places were found, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the Searches find them. [`§ Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](#semantic-checks) judges this as the frame is presented and at review.

A design opens with a level-one heading, `Design Document`, whose section holds the design's fields ([`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)). The design's sections follow as level-two headings. A design's parts, in the order it holds them:

**Reference Key:** Part \
**Required:** Form, Required, Holds

| Part | Form | Required | Default Value | Holds |
|---|---|---|---|---|
| Name | a `**Name:**` field | true | | the design's slug, the change in a few words in kebab-case ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)). The file is named `{Name}.md`. Other design documents name this one by its Name. One in another skill's plans directory puts this design's directory name and a slash before it, as `design-specs/{Name}` |
| Version | a `**Version:**` field | false | 0.1.0 | the design's version, as [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version) has it worked out |
| Status | a `**Status:**` field | true | | its state in [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) |
| Source | a `**Source:**` field | true | | what asked for the change: the user's own words, or the finding that raised it |
| Scope | a `**Scope:**` field | true | | one of the scopes [`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares) lets a design declare. The Scope bounds the files the builder edits, by a step or by a direct edit. It bounds no user's edit. It sizes the design's reviews ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). It is declared as the design is formed, before any file is edited. It never changes, whatever version the design reaches |
| Spawned By | a `**Spawned By:**` field | true | | the design document this one was spawned from, or none |
| Depends On Designs | a `**Depends On Designs:**` field | true | | the design documents that block this one, separated by semicolons, or none. [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) sets what blocks a design, and when |
| Validated | a `**Validated:**` field | true | | the stamp the validation review left once the document passed it ([`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp)), or none. The stamp leaves out the Validated field, the Status field, the Design Log Entries section and the Kept Observations section. It keeps each log entry naming a report the validation review reads. Its inputs include each original report a Question Link carries and the approval receipt under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § The Results Kept at Approval`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-results-kept-at-approval). Through the receipt the stamp protects the saved basis and the records supporting each answer, including comparisons, verified losses and dispositions of interrupted questions. An approved design's stamp is current |
| The Problem | a `## The Problem` section | true | | what is wrong, stated on its own, before any fix. It holds the harm and the evidence that the harm happened. It holds nothing of what led to the harm, since the goals are proposed from the harm alone. What it says of the files holds of them as they stand when goals are proposed from it, in each major version, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the builder read it again. The Problem may refer to one or more briefs by path for background ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs`](/specs/methodology/working-files/kinds-of-working-file.md#briefs)). It still states the harm and evidence itself |
| Design Goals | a `## Design Goals` record section ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)) | until the design is complete or abandoned | | the design's goals. Until the user agrees on them, the section reads `Not yet stated.` No design approved or further holds that text |
| Name Bindings | a `## Name Bindings` record section ([`§ Parts of a Design Document § Names Within a Design § Name Binding`](#name-binding)) | on the first rename, retirement or reuse of a goal or step Objective name | | which goal or step Objective each Name an earlier report uses belongs to |
| The Design Frame | a `## The Design Frame` section | true | | the design frame ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) the user agreed to ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)), under level-three headings in this order: Scope, Assessed Areas, Question Links where the frame admits earlier evidence, Approach and Frame Outcomes. Scope holds the cases the change governs in its Cases field, each a record of [`specs/methodology/working-files/design-document/frame-part.md § Scope Case`](/specs/methodology/working-files/design-document/frame-part.md#scope-case). The method of the research ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) that swept for affected content follows the cases, without the whole of what it matched. Assessed Areas is a record section of the areas the design's research found it to change or to follow ([`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area)). Question Links holds the links [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link`](/specs/methodology/working-files/design-document/assessed-area.md#question-link) declares. Approach holds the principles the solution applies, one or more, in its Principles field, each a record of [`specs/methodology/working-files/design-document/frame-part.md § Approach Principle`](/specs/methodology/working-files/design-document/frame-part.md#approach-principle). Frame Outcomes is a record section of the frame's outcomes ([`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome`](/specs/methodology/working-files/design-document/frame-part.md#frame-outcome)). Each case, each principle and each Frame Outcome names the goals it rests on, as [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part) has it. Each Assessed Area names its contributing goals through its Assessment Sources. The design may assume something of a design it depends on. Its cases and its principles state such an assumption, and no separate record holds it. What the change leaves out stands in Out of Scope. A part of the frame not yet stated reads `Not yet stated.` No design approved or further holds that text |
| Steering Decisions | a `## Steering Decisions` record section ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)) | once the user has steered the design | | each steer the user gave |
| Design Plan Steps | a `## Design Plan Steps` record section ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step`](/specs/methodology/working-files/design-plan-step.md#design-plan-step)) | true | | the plan's steps. Until drafting states them, the section reads `Not yet drafted.` No design approved or further holds that text |
| Retired Phrases | a `## Retired Phrases` record section ([`specs/methodology/working-files/retired-phrase.md § Retired Phrase`](/specs/methodology/working-files/retired-phrase.md#retired-phrase)) | false | none | the wording the design retires |
| Impact on the Application Specs | a `## Impact on the Application Specs` section | in a canon design | | the application work the canon change hands on, in a list of items, with what [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it hold beside them. Each item opens with a bold lead-in. An application area whose effective verdicts include `changes` takes an item. That item gives the area's place after its lead-in, and refers to the reports holding the contributing verdicts. An application finding that the post-apply review or the audit hands on at the apply takes an item. That item refers to the report holding the finding after its lead-in, and names the finding. Each item says what the application work must do there. Each names the design or the follow-up it is handed on to. Its words need no report to be taken up, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has work handed on carry what it needs |
| Design Log Entries | a `## Design Log Entries` record section ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)) | once the design's first entry is appended | | the design's log: an entry for each check of its work and each event of its workflow, in the order they came |
| Out of Scope | a `## Out of Scope` section | true | | only what the design's own words could be read to include but that it leaves out, so a reviewer spends no time on it. Each item is a part kept unchanged on purpose, a change declined, a known problem on the design's path left no worse, or a stage of a goal handed on. Work handed on is a change declined or a stage. The code a design changing the specs leaves out of sync is work handed on. An area whose effective verdicts include `changes` and that the design leaves out is a change declined. Its item holds the area's place right after the item's bold lead-in. Where the change leaves such an area false, its item hands the area's update on. Each item gives its reason. An item that is a stage or hands work on names the design or the follow-up its work goes to, spawned or logged as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has work spawned or logged. An item names no other working file. Each item is the user's call as it is written, brought as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought. The builder writes the item only once the user approves it. The item cites the steer approving it, whose Changes holds `Out of Scope item`. Work the design waits on is named in its Depends On Designs instead. The application work a canon design leaves is in its Impact on the Application Specs instead |
| Kept Observations | a `## Kept Observations` record section ([`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation)) | once the builder keeps its first observation | | each review observation the builder keeps. The section stands last, apart from the plan |

### Names Within a Design

A design's goals, the cases of its frame's Scope, the principles of its Approach, its Frame Outcomes, its steps and its step Objectives each take a Name. No two of them in one design share a Name. A field naming any of them holds its Name alone. A field that may name several holds a list, one Name to an item. The design script resolves each Name in the version its writer read. A report's reference to a goal or a step Objective is resolved as [`§ Parts of a Design Document § Names Within a Design § Name Binding`](#name-binding) has it.

#### Name Binding

A Name Binding ties one spelling of a Name to the goal or the step Objective the Name belongs to, from one design version on. A goal or a step Objective so stays one record when its Name changes. The bindings of one record share the slug their Record field holds.

**A rename.** The design records the original binding and each later one in the same revision as the rename or retirement. An unchanged Name needs no binding until it is renamed, retired or reused. The builder decides the rename and writes its binding. The design script's `--rename-part` then writes the new spelling into each of the plan's references to the record. A report keeps the spelling and the version it recorded.

**Reading a Name.** A Name is read by the most recent binding in effect at the version its writer read. For a Settlement's Justifying Goals, that is the design's version when the settlement entered the log. For every other Name in a report, it is the report's version. The binding's Record leads to the Name the record now has, or to the record as retired. A new record using an earlier spelling has a Record slug and a start version of its own. One spelling names at most one record at a time.

**A Name that resolves to no record.** A reference is not established by:
- two bindings of one record at the same version;
- a binding of a record already retired;
- a binding whose earlier record is unverified.

Existing reports may predate the design's bindings. The builder then records an original binding only for the interval the design's surviving evidence establishes. The builder takes in a Name that does not resolve, with the reference that needs it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in.

A Name Binding is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). The bindings sit in the design's record section of that type:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Name Bindings \
**Reference Key:** Record, Kind, From

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Record | false | true | | text | a stable slug for one record within its major version, kept across its bindings |
| Kind | false | true | | "goal", "objective" | the kind of record named |
| From | false | true | | text | the first design version at which this binding holds |
| Name | false | while the record is active | | text | the spelling effective from that version. Omission retires the record |

### What a Design's References Read

Each reference in a design names a heading its reader finds in the files the reference reads. No part of a design but a step's Drafts refers to a heading that the design's own apply or a dependency's has yet to write. Each such part goes on referring to a heading that the design's own apply removes or retitles.

Every reading of a design's references reads the files this section gives, the design script's check of the headings a design refers to among them. None reports a heading that the design's own apply removed or retitled. Which files a reference reads is decided by its answers to the questions:
- **The reference stands in.** The part of the design holding the reference.
- **Refers to a working file?** Whether the file referred to is a working file. A working file is never committed ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)), and the kept copy leaves it out ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes)).
- **An apply's writing stands?** Whether the design is applying, or changes a send-back kept stand in the project ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)).
- **Earlier files kept?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files to read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The reference stands in, Refers to a working file?, An apply's writing stands?, Earlier files kept? \
**Input Values:**
  - The reference stands in: "a Draft's Place", "a Draft's Snippet", "any other part"

| The reference stands in | Refers to a working file? | An apply's writing stands? | Earlier files kept? | Reads |
|---|---|---|---|---|
| "a Draft's Place", "a Draft's Snippet" | - | - | - | the files [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft) names for it |
| "any other part" | true | - | - | the file as it stands |
| "any other part" | false | false | - | the files as they stand |
| "any other part" | false | true | true | the files before the design's changes |
| "any other part" | false | true | false | the files as they stand |

### Semantic Checks

**Records:**
  - **Name:** plan-cites-what-it-keeps \
    **Tests:** a design's frame, its steps' Objectives and its Drafts cite the canon's home for each rule they rely on and leave as it is, and never state it again, as this section has the design cite it. A restatement is judged as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) judges one, a Draft's copy of the place it stands for aside. Each Approach principle relying on such a rule shows how the rule supports its conclusion, and the frame distinguishes its cases, as this section has them do \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design document

  - **Name:** out-of-scope-item-bounded \
    **Tests:** each item of a design's Out of Scope is something the design's own words could be read to include, and is of one of the kinds this section's Out of Scope row gives an item. It names where it goes only where that row has an item name it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per Out of Scope item

  - **Name:** problem-holds-what-the-user-asked \
    **Tests:** a design's Problem and its frame's Scope leave out nothing asked for in the user's words, which its Source and its Steering Decisions quote. Where those words say all, every or everywhere, the Scope's cases and its research method hold what this section has them hold then \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design document
