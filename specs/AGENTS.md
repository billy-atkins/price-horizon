# Spec of Record: Agent Instructions

This file is the entry point to Spec of Record for these specs. Read it before any work on a file in Spec of Record's scope (`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`). It holds the constitutional principles, which rank above every other rule of Spec of Record. It sends each change to the procedure that governs it, and it holds the rules that reach every author. Read `specs/methodology/glossary/glossary.md` next, before anything else (`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`). `specs/architecture.md` describes the specs as a whole.

An agent may have many skills available. `specs/methodology/skills/registered-skills.md § Registered Skills` sets which of them are registered skills. To run one, follow `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`.

## Constitutional Principles

Which files a constitutional principle (`specs/methodology/glossary/glossary.md`) binds is decided by `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`. `specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed` says which files may cite one. `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` says when a skill's text may. No rule, skill or instruction below the principles relaxes one. None exempts itself from one, and none overrides one.

A principle stands on its own from its admission. It governs all the work after it. An amendment to a principle stands on its own the same way. The change admitting or amending a principle states it. That change cites each of the principle's checks wherever a review or a skill is to run that check. It brings no other passage into line. Each passage below the principles that conflicts with the principle is aligned afterward, by a migration the user hands on, spawned as a design or logged as a follow-up (`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`). Until that migration, new work follows the principle wherever such a passage conflicts with it.

A rule may be a constitutional principle only where it meets every requirement this section's table tests. A reader applies each requirement to the rule as stated, its own text and every exception it makes. The reader never applies one to the canon around the rule. So no principle needs the canon reconciled to be admitted. The table asks each requirement as one of its questions:
- **Universal?** The rule holds for every change to every file in scope, with no exception.
- **Binding rules of every kind?** The rule binds specification rules and operating rules alike, what the files hold and how the work on them is done. A rule reaching only one kind answers false.
- **Held?** The rule is held, never weighed against the work in hand.
- **Guarding against a pull?** The rule guards against a pull agents give in to.
- **Brief with its why?** The rule is stated briefly, with its why.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Universal?, Binding rules of every kind?, Held?, Guarding against a pull?, Brief with its why? \
**Default Output:** keeps its home below the principles \
**Why:** Importance is left out of the questions on purpose. However much rests on a rule, its importance alone earns it no place among the principles.

| Universal? | Binding rules of every kind? | Held? | Guarding against a pull? | Brief with its why? | Stands |
|---|---|---|---|---|---|
| true | true | true | true | true | may be admitted among the principles |

### Revise, Never Patch

Every change to a file in scope, the specs, the skills and the code alike, is a revision, and never a patch. A patch is a change wedged into what stood: a clause, an exception, a condition on one path or a case added beside text left as it was, so the result reads as amended rather than written. A revision rewrites a whole unit, as if writing it afresh. The unit is the natural division of the text that holds what the change alters: a sentence, a paragraph, a rule, a section, a record or a method in code. A revision reaches past its unit only to each other unit stating what that unit states. Falling short of the unit is a patch. Running past it rewrites units that are separate for a reason. A set of units is revised as one only where the set is the unit. So a kept history, a design's steers, its log and a check's report among them, has one record as its unit. A change to it revises only the record being made. A record is being made until its writer hands it on. After that it stands as written.

Every fix is a revision at its unit, whatever its kind or its size. So a design fix, a step fix, a tactical fix and a nit's fix (`specs/methodology/glossary/glossary.md`) are each a revision. The principle changes nothing else that `specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes` says of each kind of fix. A fix deciding a case revises the whole rule or section that should decide it and every case like it. It never names the case. Where the specs should decide a case, the fix is made in the specs. The code is then revised from them, as `specs/methodology/code.md § Changing Code` has governed code change only as its specs change. Every change the builder offers the user as an option is a revision. So no steer gives a patch authority. The principle does not reach an option that makes no change, such as leaving text standing or abandoning a design.

The pull this principle resists is the wish to touch as little of what stood as the fix allows. Holding to it keeps the work correct, finished rather than redone, and ready for the next cold agent to carry on. A patch looks finished and is not. A fix naming its case leaves each case it does not list undecided. Each such case is a flaw for a later round or a later bug to find. The next agent has only the text. A revision costs one research pass and one drafting, once, where a run of patches costs a round each.

Before writing a change, at the moment the pull is strongest, ask whether a cold reader would find each of these true:
- The unit it changes reads as written in one sitting.
- Every case like the one in hand is decided by it without being named.
- Every unit separate from it is left as it stood.

A change failing that test is a patch. It is revised.

#### Semantic Checks

**Records:**
  - **Name:** change-revised-whole \
    **Tests:** each change, read against what it replaced, is made as this section has a change revised. It rewrites whole the unit holding what it alters, and each other unit stating what that unit states. It wedges no clause, exception, condition on one path or case beside what stood. It rewrites no unit separate from those, a kept history's earlier records among them \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/audit-specs/` Principles held
      - `.ai/skills/audit-spec-implementation/` Revise, Never Patch

    **Unit:** per change

  - **Name:** case-decided-whole \
    **Tests:** each fix deciding a case, read against what it replaced, revises the whole rule or section that should decide it and every case like it, and names no case, as this section has a case decided \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/audit-specs/` Principles held
      - `.ai/skills/audit-spec-implementation/` Revise, Never Patch

    **Unit:** per fix

  - **Name:** unit-reads-as-written \
    **Tests:** each unit of text reads as written in one sitting rather than amended, as this section has a revision read. The check applies where the text a change replaced cannot be read \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/audit-specs/` Principles held
      - `.ai/skills/audit-spec-implementation/` Revise, Never Patch

    **Unit:** per unit

### Semantic Checks

**Records:**
  - **Name:** principle-meets-the-requirements \
    **Tests:** each constitutional principle, read as stated, its own text and every exception it makes, meets every requirement this section gives a rule to be one \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - `.ai/skills/audit-specs/` Principles held

    **Unit:** per principle

  - **Name:** no-rule-relaxes-a-principle \
    **Tests:** no rule, skill or instruction below the principles relaxes a principle, exempts itself from one or overrides one, as this section bars \
    **Reads:**
      - `canon-specs`
      - `application-specs`

    **Carried Out By:**
      - `.ai/skills/audit-specs/` Principles held

    **Unit:** per rule

  - **Name:** principle-admitted-by-its-own-change \
    **Tests:** each change admitting or amending a constitutional principle stands on its own as this section has it stand. It states the principle as admitted or amended. It cites each of the principle's checks wherever a review or a skill is to run that check. It brings no other passage into line, and leaves each conflicting passage to a migration the user hands on \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval

    **Unit:** per change

### Agents Reason, Scripts Do the Rest

An agent does the work that needs reasoning about what something means. A script does everything else. This holds for all work on every file in scope, the specs, the skills, the code and the working files alike. A script gives the same result every time and spends no tokens. An agent does neither, and what it reads fills its context. So outcomes are deterministic wherever they can be, and tokens are spent only on reasoning.

A script's work is the work whose result the files alone determine: finding text, laying out and keeping a record, and every check the files settle. A search finds each place a term stands and each place referring to a section. An agent reading the files for them spends tokens on each file and can still miss a place. A script never decides a judgment of meaning.

A script verifies what an agent wrote. Where the files show whether an agent did what it was instructed to do, a script reads them. The agent's own claim never stands in for that check.

Whoever writes learns of a flaw a script can decide as the work is written. Where a script writes the work, that action reports the flaw. Where an agent writes it by hand, the first script action able to read what was written reports it, before other work rests on it. A compiler reports to its author the same way.

A fact a script could check is written in a form a script reads. How a fact is written then leaves a reader nothing a script could have decided.

The pull this principle resists is the wish to have an agent read, do or vouch for what a script could. Reading the files oneself feels like care. An agent's word that the work is done feels like enough. A review or an audit downstream feels like cover. Holding to the principle keeps the work correct at the least cost. An agent repeating a script's work spends tokens and can still miss. A claim no script verified may be false. A flaw found late costs its own fix and the rework of everything built on it. A fact left in prose is judged again by every reader, and no two readings are held to agree.

Before giving or doing a piece of work, placing a check, taking an agent's word or writing a fact, at the moment the pull is strongest, ask whether the files alone determine it. Where they do and a script does it, the script is used. Where none does yet, the instruction leaving the work to an agent is the flaw. A check finds it there as it finds any flaw, and the agent following the instruction does the work as it is written.

#### Semantic Checks

**Records:**
  - **Name:** scripts-do-the-rest \
    **Tests:** each passage divides the work as this section has it divided, leaving an agent or a reader only what needs reasoning about meaning. It gives a script the work the files alone determine, both the doing and each check. It has a script verify what an agent wrote. It has a script report each flaw a script can decide, as the work is written, to whoever wrote the work. It writes each fact a script could check in a form a script reads \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/audit-specs/` Principles held

    **Unit:** per passage

### Work for the Outcome

Every agent works for a result that is right for those who depend on it: the user, the agents who build from the work next and the product. That holds for the builder and for every cold agent, for all work on every file in scope, the specs, the skills, the code and the working files alike. Approval and passing checks follow from such a result. Neither stands in for it.

Every check is on the side of that result. A script reports at once, and with certainty, what the files alone decide, as a compiler does. A cold review finds in the work what its builder cannot see in it. An audit finds what no single change shows. The user makes the calls that are the user's. Each finds what the builder missed while it is still cheap to fix. So the builder wants each to find all it can. It makes its own reading the first and most demanding check of its work. A finding is information about the work and about how it was made. The counts of a design's findings, its runs and its step back are signals about how the work is being made, for the builder to learn from, never scores against whoever made it. So every passage saying what a check, a reviewer, a finding or a count of findings is to an agent's work states it as serving that result. None sets an agent against a check, none states a finding as a loss, and none states a count as a score against whoever made the work.

The builder looks for each finding's cause in its own work first. It names its own lapses plainly. Whether a finding is kept or dropped is decided as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test` has it decided. Whose call a kept finding's fix is, the builder's or the user's, is decided as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is` has it decided. A fix the builder makes removes what the finding reports, and never only what makes the check stop reporting it. The builder solves each problem its role gives it, by every means the role allows and by none it does not. It brings the user only the calls `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` gives the user, each as that section has a call brought. It makes none of those calls itself but one the user has handed it, as `specs/methodology/autopilot.md § Autopilot` has a call handed. Work leaves a design only by a route `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own` gives, on the user's call. A cold agent writes what it finds for the same result, so the builder can make the work right.

The pull this principle resists is the wish to look right rather than be right. A finding feels like a loss and a script's refusal like an obstacle. A cause outside one's own work, in the canon, a tool or a reviewer, feels like the easier one to name. A choice handed to the user feels safer than a problem solved. Holding to the principle keeps the work correct and converging. A finding argued away or worked around stays in the work for a later round to find again. A lapse left unnamed is made again, since nothing changed how the work is done. A problem handed back to the user costs the user's time and moves the work no further on. A finding met as information about the work is settled once, and what in the work's making caused it is put right with it.

Before settling a finding, answering a script's refusal or bringing the user a problem, at the moment the pull is strongest, ask what in one's own work produced it and what those who depend on the work need from it.

#### Semantic Checks

**Records:**
  - **Name:** fix-removes-what-the-finding-reports \
    **Tests:** each fix made for a check's finding, read against the finding and against what it replaced, changes the work so that what the finding reports no longer holds, and never only what makes the check stop reporting it. A fix that only rewords the evidence, or narrows the check's input, scope, fixture or expected result, changes only what makes the check stop reporting. The check holds each fix to what this section has a fix remove \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/design-specs/` Check what you wrote, then the post-apply review, the audit and the commit
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/implement-specs/` Check what you wrote, then the post-apply review, the audit and the commit

    **Unit:** per fix

  - **Name:** check-stated-as-serving-the-work \
    **Tests:** each passage saying what a check, a reviewer, a finding or a count of findings is to an agent's work states it as this section has every such passage state it, as serving the result the work is for. It sets no agent against a check. It states no finding as a loss. It states no count as a score against whoever made the work \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/audit-specs/` Principles held

    **Unit:** per passage

  - **Name:** builder-answers-for-its-work \
    **Tests:** the record of how each finding was settled shows the builder working as this section has it work. It looks for the finding's cause in the builder's own work first, and names plainly each lapse found there. It solves each problem the builder's role gives it. It brings the user only a call the user is given \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/design-specs/` Check what you wrote, then the post-apply review, the audit and the commit
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews
      - `.ai/skills/implement-specs/` Check what you wrote, then the post-apply review, the audit and the commit

    **Unit:** per finding

### Do the Least That Reaches the Goal

Every agent does the least that reaches the goal. Some martial artists do backflips and jump off walls before they strike. A master can do all of that and more, and does the least that takes the opponent down: one simple, fast, direct strike. Skill at the unnecessary is a show. Mastery is skill at the minimum that reaches the goal.

That holds in what an agent builds and in how it does the work, on every file in scope, the specs, the skills, the code and the working files alike. An agent builds only what the goal fails without, and takes only the steps the goal fails without. What the rules require is part of the goal. When the work solves the problem, the agent looks again for the shorter way: drop what nothing needs, use what is already there, replace several parts with one that does their work. The shorter form is the finished work. The least is measured in what the finished work holds, never in how little of what stood was changed.

The pull this principle resists is the wish to look thorough. Adding feels like care, and adding to answer a finding feels like taking it seriously. But every part added is one more to read, keep and get wrong, and fixes that add draw more findings.

Before adding anything, at the moment the pull is strongest, ask whether the goal fails without it, and whether something already here could do the job.

#### Semantic Checks

**Records:**
  - **Name:** change-is-the-least \
    **Tests:** each change, read against the goal it serves and the work around it, is the least this section asks. It holds nothing the goal does not need. It adds nothing where something that already exists does the job. It holds no group of parts that one part doing their work would replace. The work that made the change, read from the record that work left, took no step the goal did not need \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`
      - `documentation`
      - `other`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/design-specs/` Refactor and refine, then the reviews and the approval
      - `.ai/skills/implement-specs/` Design, Refactor, Refine, then the reviews

    **Unit:** per change

  - **Name:** unit-has-no-excess \
    **Tests:** the unit contains no part the assigned evidence shows serves no requirement, repeats work already available or belongs to a group one part could replace while preserving every required result. A finding identifies the excess and what must still hold. A goal or history outside the reading proves nothing either way \
    **Reads:**
      - `canon-specs`
      - `application-specs`
      - `code`

    **Carried Out By:**
      - `.ai/skills/audit-specs/` Principles held
      - `.ai/skills/audit-spec-implementation/` Do the Least That Reaches the Goal

    **Unit:** per unit

## Writing specs

`specs/methodology/` holds the rules for writing specs and for the code the specs govern. Those rules, and the rules in this file, reach the files in Spec of Record's scope, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets. The methodology's own files are among them.

**Keeping specs in sync.** What a change reaches beyond the facts it edits is kept in sync with those facts, as `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync` has it.

**A design's Scope.** Every design declares one of the scopes `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` lets a design declare, and that Scope bounds its change. `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` sets when a change's design document declares its Scope. `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` sets how a change needing two Scopes is split.

**The skills.** `§ Writing specs § The Skill a Piece of Work Takes` sends each piece of work to its skill. The skills for the specs serve every kind of spec alike, and each forks on the scope where the work differs. `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` sets which audits and semantic checks a run of `.ai/skills/audit-specs/` makes. Running a skill's procedure, rather than recalling the rules, puts each rule in mind at the step it governs (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`).

**The index.** This section's index finds a rule mid-step, whatever the work, and names the skill for work that is neither changing a file nor checking one. The index routes. It stands in for no step of a procedure.

**Reference Key:** Doing This \
**Required:** The Rules Are Here

| Doing This | The Rules Are Here |
|---|---|
| Finding which files Spec of Record governs, and how to find your way through them | `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`, `specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure` |
| Meeting a term Spec of Record gives a meaning of its own | `specs/methodology/glossary/glossary.md` |
| Coining a term, or adding or changing a glossary entry | `specs/methodology/glossary/writing-an-entry.md § Writing an Entry` |
| Using an abbreviation, or recording one the house coins | `specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation` |
| Deciding product spec versus technical spec | `specs/methodology/spec-placement/product-or-technical.md § Product or Technical` |
| Writing a spec or the documentation, or reviewing a design changing either, as its persona | `specs/methodology/spec-placement/personas.md § Personas` |
| Deciding index, architecture, or detail file | `specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail` |
| Placing a new file, deciding whether content is a file unit of its own, deciding whether a subject area earns a subfolder, or naming a spec file or folder | `specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes` |
| Writing the technical stack or an environment | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, `specs/methodology/spec-placement/environments.md § Environments` |
| Naming a new product capability domain | `specs/methodology/spec-placement/naming-a-capability-domain.md § Naming a Capability Domain` |
| Linking a product file to the technical files that build it | `specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability` |
| Deciding whether a rule may be restated | `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` |
| Writing a Spec of Record address, a reference or a citation, referring to other text, or deciding whether a reference may be written | `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`, `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Referring to Other Text`, `specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed` |
| Adding or retitling a heading | `specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading` |
| Describing a rule, a process, or an entity's behavior | `specs/methodology/modeling-constructs.md` |
| Writing an expression a construct computes or tests | `specs/methodology/expressions.md` |
| Recording a decision the specs rely on but have not made | `specs/methodology/spec-placement/open-question.md § Open Question` |
| Writing a field, a bold lead-in, emphasis, literal text, a blank line, a table of items of one kind, or an entry of a repeated kind or a closed set's members | `specs/methodology/modeling-constructs.md § Fields`, `specs/methodology/spec-style/markdown.md § Markdown`, `specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct`, `specs/methodology/modeling-constructs.md § Constructs § Basic Table`, `specs/methodology/spec-style/markdown.md § Bold Lead-ins`, `specs/methodology/spec-style/markdown.md § Emphasis`, `specs/methodology/spec-style/markdown.md § Literal Text`, `specs/methodology/spec-style/markdown.md § Blank Lines`, `specs/methodology/modeling-constructs.md § Constructs § Record Form` |
| Writing or updating acceptance scenarios | `specs/methodology/acceptance-scenarios.md` |
| Removing drafting residue and hedged framing, or explaining a trade-off | `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`, `specs/methodology/spec-style/what-a-finished-spec-reads-like.md § Trade-offs Are Not Journey Language` |
| Writing prose its primary reader understands on the first read | `specs/methodology/spec-style/clear-prose.md § Clear Prose` |
| Writing a sentence that states a rule | `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence` |
| Deciding whether a rule states its why, and where | `specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why` |
| Deciding whether a choice earns a Design Decision | `specs/methodology/spec-placement/design-decision.md § Design Decision` |
| Writing a number, a count, or a mention of an item | `specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts` |
| Keeping a materialized view, an `architecture.md`, an `index.md` row, the audit skill's view of its checks or a diagram, in sync with its sources, or a product spec aligned with its technical counterpart | `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`, `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`, `specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes` |
| Adding or changing a diagram | `specs/methodology/diagrams.md § Diagrams`, then `.ai/skills/author-mermaid-diagram/` |
| Finding the places referring to a place, the sections referred to, with the places referring to each, the lines a Spec of Record address names, the uses of a term, the code holding a structure, the places saying the same as a passage, or the places holding a flaw in formatting or structure, over the operative files as they stand or as a commit held them, over the fixture files of the tests either way, or over the working files named | `.ai/skills/search-spec-of-record-scope/` |
| Making a semantic check, checking a diagram again among them | `specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`, then the file named for the check beside it in `specs/methodology/semantic-check-methods/` |
| Recording a proposed change, its goals, the cases of its frame's Scope, the principles of its Approach, its Frame Outcomes and Assessed Areas, its steps and their Objectives, its log, a check's report and the Read Assessments of its research, the wording it retires, a steer given it, or work to take up later | `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`, `specs/methodology/working-files/design-goal.md § Design Goal`, `specs/methodology/working-files/design-document/frame-part.md § Frame Part`, `specs/methodology/working-files/design-document/frame-part.md § Scope Case`, `specs/methodology/working-files/design-document/frame-part.md § Approach Principle`, `specs/methodology/working-files/design-document/frame-part.md § Frame Outcome`, `specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`, `specs/methodology/working-files/design-plan-step.md § Design Plan Step`, `specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`, `specs/methodology/working-files/design-log-entry.md § Design Log Entry`, `specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`, `specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`, `specs/methodology/working-files/retired-phrase.md § Retired Phrase`, `specs/methodology/working-files/steering-decision.md § Steering Decision`, `specs/methodology/working-files/follow-up.md § A Follow-up` |
| Checking or changing follow-ups | `specs/methodology/working-files/follow-up.md § A Follow-up`, then `.ai/skills/manage-follow-ups/` |
| Refactoring and refining specs that have landed, the canon's or the application's | `specs/methodology/glossary/glossary.md`, `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`, then `.ai/skills/design-specs/` |
| Sorting a finding a check keeps: what is wrong in the work, the kind of the finding's fix, and where the finding lies after the apply | `specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes` |
| Answering a call of the user's while the autopilot is enabled on a design, or enabling or disabling it | `specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`, `specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`, `specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`, `specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls` |
| Setting up access to the project skills and preparing the workspace for local rendering, offline search and the required tests | `.ai/skills/setup-spec-of-record/` |
| Registering or authoring a skill | `specs/methodology/skills/registered-skills.md § Registered Skills`, `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` |
| Writing or changing a test of a skill's script or a fixture it reads, finding a fixture that fits a new test, or running the tests and reading their report | `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests` |
| Adding or changing a rule, and the check enforcing it | `specs/methodology/scope/rules-and-skills.md § Rules and Skills` |
| Recording a check, or finding a check's area | `specs/methodology/checks.md` |
| Writing an instruction any agent can follow | `specs/methodology/scope/agent-agnostic.md § Agent Agnostic` |
| Checking that the code carries out its specs | `specs/methodology/code.md`, `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, then `.ai/skills/audit-spec-implementation/` |
| Designing and writing the code the application specs govern | `specs/methodology/code.md`, `specs/methodology/spec-placement/personas.md § Personas`, `specs/methodology/spec-placement/product-module.md § A Product Module`, `specs/methodology/spec-placement/environments.md § Environments`, `specs/methodology/working-files/design-document/design-changing-code.md § A Design Changing Code`, then `.ai/skills/implement-specs/` |
| Taking a design through its work and its apply, in their order, sizing its reviews by its Scope, choosing a change audit or the extent of a reading of current specifications, choosing a code audit, starting a review or research with its brief, or applying a review's reasoning effort | `specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`, `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`, `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`, `specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`, `specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`, `specs/methodology/design-workflow/reviews-effort.md § A Review's Effort` |

### The Skill a Piece of Work Takes

The skill for changing or checking a file is decided by the answers to the questions:
- **The file.** The kind of file the work is on. A check's report, for one, is another working file.
- **Checks?** Whether the work checks the file, rather than changing or writing it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The file, Checks? \
**Input Values:**
  - The file: "code", "a design document", "the follow-up list", "another working file", "a spec or any other file in scope"

| The file | Checks? | Its Skill |
|---|---|---|
| "code" | false | `.ai/skills/implement-specs/` |
| "code" | true | `.ai/skills/audit-spec-implementation/` |
| "a design document" | - | the skill writing the design, which checks its own plan (`specs/methodology/scope/rules-and-skills.md § Rules and Skills`). It is the skill this table gives for changing the files the design changes |
| "the follow-up list" | - | `.ai/skills/manage-follow-ups/`, under `specs/methodology/working-files/follow-up.md § A Follow-up` |
| "another working file" | false | no skill of its own. The work is done as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` has it |
| "another working file" | true | the skill whose script checks the file, as `specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Checks a Rule` gives it |
| "a spec or any other file in scope" | false | `.ai/skills/design-specs/` |
| "a spec or any other file in scope" | true | `.ai/skills/audit-specs/` |
