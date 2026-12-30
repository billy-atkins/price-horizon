# Spec of Record, with PriceHorizon as its first greenfield project

Spec of Record is a spec-driven development methodology for building software with AI agents. The specifications are the durable source of truth. They say what a system does and why, and they stay current through every change. A software engineer designs each change with an AI agent, and the agent writes it. The engineer decides the change's goals and its frame and gives every direction it takes, and approves all of the work the AI agents do: the designs, the plans and the implemented work. Code is built from the specifications and checked against them.

The methodology specifications state the rules of Spec of Record. PriceHorizon, its first greenfield application, is an AI answer engine for competitive pricing, written and governed with Spec of Record: its product specifications state what a user can rely on, and its technical specifications state how the system makes that true. PriceHorizon and Acme AI, the SaaS company behind it, are fictional. The methodology, and the rigor applied to it, are real. Spec of Record and PriceHorizon are both the work of [Billy Atkins](#author).

The [PriceHorizon portfolio strategy](docs/pricehorizon-portfolio-strategy.md) shows how to trace a pricing question through the specifications, code and tests. It also describes the planned local demonstration and the failures it will exercise.

The [delivery roadmap](docs/pricehorizon-delivery-roadmap.md) connects those demonstrations to the next engineering decisions and the evidence a reviewer can check.

## At a glance

- Applications drift from their documentation, because nothing links the two explicitly. Most spec-driven methodologies write a single-use specification for each change, so the drift begins with the next change.
- Spec of Record keeps one set of specifications of the system as it stands, and designs every change against it.
- The specifications record why the system behaves as it does, as well as what it does.
- Each fact has one home, and everything relying on it cites that home.
- Structured forms, called constructs, take the place of prose wherever prose would hide a gap.
- Every rule has a check, by a script where a script can decide and by an independent AI reviewer where it takes judgment.
- The methodology evolves through the rules and constructs it defines and the AI skills that apply them, as a self-hosting compiler compiles itself.
- Generation of PriceHorizon's application code from its specifications is underway.

## Why it matters

Documentation drifts because nothing ties it to the system it describes. Most spec-driven methodologies do not stop that drift. They treat a specification as the prompt for one change: it generates the code, and then it is discarded or filed with the other per-feature documents. The drift begins on the next change. Like a ticket history, the pile of documents records each change. To learn what the system does today, a reader replays every change and hopes none contradicted another.

AI agents raise the stakes. An agent's prose reads as fluent and authoritative even where it is wrong, and it can read as complete while it leaves cases out. An agent that edits one copy of a rule stated in two places leaves the other copy stale, and nothing notices.

Spec of Record works differently. Its specifications describe the system as it stands, and each change is designed against them. Extending a building works the same way. The engineers extend the building's plans and check the new work against what is already there. An issue caught before the concrete is poured costs far less than one found after the foundation has cured. The specifications become the layer of record, and code becomes an implementation detail beneath them, as the JVM is beneath a Java program.

In Spec of Record, why a system behaves as it does is as important as what it does. The code tells an engineer or an agent what. The why often lives only in old Jira tickets, or in the mind of an engineer who has worked on the application for years. Without it, an application is hard to evolve. A change can lose or break important behavior when nobody knows why it is there. Spec of Record makes the why a core part of the methodology. The specifications treat it as good code treats a comment. A rule's names and the way its cases are laid out carry its what, and usually its why. A rule states its why only where a reader could not tell it from the what, and the why holds the facts the rule rests on, so a later change keeps the rule's intent. A [Design Decision](/specs/methodology/spec-placement/design-decision.md#design-decision) preserves the reasoning behind a consequential choice when it would interrupt the explanation of the capability and a future designer is likely to need it.

## How the methodology holds together

In software design, DRY, short for "Don't Repeat Yourself", keeps each piece of knowledge in one place. Andrew Hunt and David Thomas, in "The Pragmatic Programmer", define it as every piece of knowledge having a single, unambiguous, authoritative representation within a system. A change is then made once, no copy can drift from another, and a reader always finds the authoritative version. Spec of Record applies DRY to specifications. Every rule and definition is stated once, in its home. Everything relying on it cites that home down to the section, with a point-of-use citation placed where the rule is applied. A citing place says how the rule applies there, or why it matters there, only where a reader of that place alone would otherwise go wrong. A change then lands in one place, and every place depending on it can be found through its citations. Diagrams and overviews restate their sources the way a materialized view restates its tables. They are kept in sync whenever a source changes, and they are never the source of what they restate.

Where prose would hide a gap, the specifications use constructs. Every input a script needs has a declared place in a structured construct. A rule read only for its meaning can stay in prose when one fact decides at most two outcomes. More complex rules take one of an approved set of constructs, drawn from standards an engineer or an agent already knows: the DecisionTable of DMN, the Decision Model and Notation standard, and UML's StateMachine, Activity and Constraint. Each case of a rule is stated in a sentence or a row of its own, so a change to one case's outcome or its why touches no other. A Decision Table is written so that no two rows match one case, as DMN's Unique hit policy has it, and where another hit policy serves better, the table says why. An entry written again and again, an open question say, is a record of a declared record type, a schema its records conform to, as a JSON object conforms to its JSON Schema. A type is declared once and reused. A field may hold one record or a list of records, of another type or of its own. An employee's direct reports are employees, so the records nest as a tree. Nested records are written as Markdown's nested lists, and each record is checked against its own type. On GitHub, each field stands on a line of its own, as it does in the raw text. Blank lines separate groups that differ, as a code style groups like statements. A reader browsing the specifications sees each field apart and a file's shape at a glance. Every expression is written in FEEL, DMN's expression language. Prose can describe anything, and nothing can check it for what it leaves out. The audit script parses FEEL's whole grammar, so a rule that tests a value nothing defines, or compares a date with a price, is caught before anyone reads it.

Every rule has a check. A script checks whatever programming logic alone can decide, since a script is deterministic and spends no tokens. An independent AI agent makes the checks that require judgment. A rule that leaves no trace in the files, such as reading a file fresh before editing it, is a named step of the skill that applies it, and a record states what skipping that step would leave. A rule's subject decides where it lives. A rule for the specifications lives in the methodology, never in a skill. A rule for the work that more than one skill needs lives above the skills. A rule only one skill needs lives in that skill, which names beside it the check it makes of the rule.

Product capabilities state, as Gherkin scenarios in Given, When, Then form, how their promises would be tested. A promise that could never be checked then shows up as one. A decision the specifications rely on but have not made is recorded as an open question at the lowest altitude covering everything it affects: the file it affects, or a file of its own in the narrowest folder covering it. The question carries a provisional answer the work moves forward on, so it never blocks the work and is never mistaken for a settled decision.

Spec of Record evolves the way a self-hosting compiler is built, by compiling its own source. Its rules are written in the constructs it defines. Every change to them is designed, reviewed and audited with the same AI skills and tooling that design and author application specifications. Its own rules and PriceHorizon's specifications are both written and governed through it.

### Testing and coverage

Spec of Record tests its Python tools and evaluates the work agents perform. The script tests use pytest and produce JUnit XML reports. Branch coverage can show which paths ran. Assertions establish which promised results the tests verified.

Agent evaluations (evals) give an agent a task and grade the outcome against criteria that allow different successful approaches. An execution trace helps explain where a failed run went wrong. Repeated trials on comparable tasks help engineers weigh quality, time and cost when comparing versions. Offline evals use curated tasks. Online evals assess actual engineering work, whether someone is evolving the methodology or using it to build an application.

During development, builders run the tests affected by their changes. Every specifications audit runs the script checks and test cases required for its selected files, and reports failed, skipped or missing results. See [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage`](/specs/methodology/skills/authoring-a-skill.md#test-selection-and-audit-coverage) for the coverage rules.

PriceHorizon's [backend tests](tests/backend/) exercise the application built from those specifications. For example, the [Query Service contract](backend/query-service/README.md) checks that a reader can finish reading the forecast it selected even after a newer publication becomes current. The independent implementation audit reads the code against its cited requirements.

## How an engineer and AI agents work together

Every change runs the same workflow, except a small edit the engineer approves making directly. Each step exists because skipping it once cost something. The engineer is the human in the loop. Agents author, review and audit, and nothing is approved, applied or committed without the engineer's decision.

Before proposing goals, the builder investigates who needs the change, what they could do with it and why it matters. The [purpose](specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) can be to solve a problem, create a capability, improve an existing result or combine those benefits. The builder explores enough to resolve questions that might change the goals. A sketch can pass useful evidence and open questions to another agent without binding either agent to the proposed solution.

The engineer and the builder agree on the goals that direct the research. Before showing any [goal or frame part](specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame), the builder checks its name and description separately and together. Both must leave every valid means open. If the promise covers a whole group, the evidence must account for every member and its needs.

Independent agents then research the reach of the change. Each records what it read and how the evidence bears on the design. If later work reveals a gap, the builder checks which answers still hold and sends back only the questions that need another reading.

The builder uses the research to propose the goals and frame together. The frame sets the scope, approach and outcomes. The builder and an independent reviewer check that the goals are necessary and together sufficient for the purpose. Before agreement, the builder explains the differences in benefit, cost and risk that matter to the engineer and why it recommends one option. The engineer approves each explicit exclusion and its reason. The [proposal review](specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review) determines when a change needs fresh review and agreement.

The agent records each decision in the engineer's words. An engineer's directive binds the design. Agreement to an option the agent proposed leaves the agent free to revise its choice on the record when a better one serves the goals.

If the work uncovers an independent problem, the builder brings it to the engineer with a [recommended route](specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#the-route-the-builder-recommends). The engineer can see how the problem affects the current change before deciding where to address it.

The agent collects related decisions before revising the design. It asks whether the engineer has more feedback and recommends which researchers and reviewers should continue. Once the feedback is complete, the agent weighs it together and rebuilds the design once.

After agreement the agent drafts a plan whose steps each say what they change, why, and the Objectives the finished work must meet. The reviewer checks each Objective against the outcome the engineer needs. Within the places a step changes, a decision the design plan already makes is written as the plan decides it. Every other decision the step's Objectives leave unstated stands, and only the text carrying that decision is rewritten. A step also carries a Draft where it creates or changes one of the methodology's constructs, such as a state machine or a decision table, and where its Objectives alone leave its means in doubt, such as a piece of code. The agent and reviewer use the Draft to check whether the proposed approach can meet the Objectives. Once application begins, the agent works from the approved decisions and writes the final text and code in the files. The agent works the plan through the Design, Refactor, Refine process. It first drafts a solution that works. It then restructures the draft until the structure stops moving, and finally refines the solution for clarity and ease of use.

Before independent review of the steps, the builder checks whether every participant can finish the work at project scale, including handoffs and recovery from interruption. The independent reviewer checks this too. After application both repeat the check from the instructions participants can actually find. The plan goes through [self-review](specs/methodology/design-workflow/design-refactor-refine.md#the-self-review), validation and independent review.

Before each adversarial round, and before the plan's approval, a script validates the design document's structure: its form, its records, the references within it and the line from its research through the assessed areas and, once drafted, to the steps. Reviewers judge whether the design is right.

A fresh agent brings an independent perspective to each [adversarial review](specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review). A different model can also expose blind spots the two agents share.

Before bringing a possible design flaw to the engineer, the builder checks whether the methodology already settles it. Independent research can show that the problem lies in the steps or that the finding lacks support. For a confirmed design flaw, the builder explains the issue and recommends a change to the frame or goals. The [glossary](specs/methodology/glossary/glossary.md) explains the kinds of findings.

The authoring agent settles implementation flaws and nits itself, where a goal or a rule requires their fix. For each finding it keeps, the authoring agent names the goal or rule that requires the fix and records who has authority to fix or leave it. When the reviewer drops a finding, the agent can agree to drop it. The report names any applicable requirement and explains why the finding calls for no change. If a proposed fix has no requirement and the reviewer kept the finding, the engineer decides its disposition and the authoring agent records that decision. Each fix the engineer approves is recorded as approved under the goal that requires it, or as one no goal requires, and a script checks that record against the goals the design holds. The authoring agent also records where the finding sits in the sequence of fixes: on the work itself, on an earlier fix, or on the fix of a fix. A script refuses a report that leaves any of these out, or that records a fix made on the agent's authority where the report shows the call is the engineer's. A line reaching the fix of a fix stops for the engineer before it can become scope creep: the engineer approves it under a goal the design already holds, cuts it off, removes it at its root or hands it on as work of its own. Where the agent reads a finding differently from the reviewer, it records why, and its reading never makes a line shallower nor takes a call from the engineer.

The log determines [the design's version](specs/methodology/working-files/design-document/designs-version.md#the-designs-version). The first agreement on goals starts version 1.0.0. When a design depends on unfinished work, it waits after agreement on the goals and frame. Once the dependency finishes or disappears, the agent records the change in foundation and reassesses the design against the files as they now stand. Earlier reports remain available as evidence, but only reports from the current major version can bind the design.

Each round's report states how the round ended, so whether it binds the design is read from the report itself. When the authoring agent settles a round, it identifies what caused each flaw and explains why its own check missed it. It then revises the affected part of the design as a whole. When the engineer's decisions or approval of the plan end a round, the round makes no change of its own, and what the engineer decided carries its findings. A round stopped before it is settled binds nothing. A finding is fixed where it sits, rather than at its cause, only when its fix changes neither the meaning nor the logic, however many places that fix touches.

A structural stop leaves the substance of the steps for another round. Ordinary approval requires both readers to have reviewed the current steps in full. If only the steps change, the agreed frame stands. The review [converges](specs/methodology/design-workflow/design-refactor-refine.md#a-settled-round) when a full round finds at most harmless nits.

The workflow's rigor scales with the change. Each design declares its scope: the methodology, the application specifications, code, documentation or other files. Its scope bounds what it may change and sets the reasoning effort its reviews take by default, the least for documentation, whose flaws reach no further. Before application, reviewers examine a methodology change's decisions at medium effort. A committed flaw could affect every specification written under the methodology. The review and audit of the written change therefore use the highest default effort before the commit. The engineer chooses the model the reviews run on and can change the effort.

The agent steps back after three consecutive rounds with a design flaw or five with an implementation flaw, unless the engineer has already ended the round by approving the plan. The engineer can also ask to step back. The agent explains what stalled, what earlier fixes missed and what remains uncertain. It recommends a course and explains why.

The engineer can abandon the work or ask for reassessment. When the goals and frame are agreed and drafting is complete, the engineer can also choose Apply before review converges. Apply authorizes work in the files once validation passes. Each unresolved finding stays open until a subsequent reading verifies its correction. The engineer can approve the plan alone and authorize application later.

[A design reassessment](specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment) at a step back investigates retained flaws across versions, including flaws since corrected. The agent traces each flaw to its cause. It identifies what still holds and chooses original and related cases to test the correction. If the correction fits the agreement, the agent keeps the agreed goals, frame and drafting progress and checks the revised work. A change to the agreement or its foundation starts a new major version and requires renewed agreement.

Once review converges, the script validates the design document and stamps it with a content hash. The engineer chooses what happens next. They can keep drafting, approve the plan alone or approve its application. Authority to apply covers edits to named files and new files needed under the folders the plan names. A later change to the goals, the frame or a step brings the design back to the engineer to approve again.

**Apply and validation.** The builder writes the approved changes and follows the [applied self-review](specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) and [test selection](specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) rules. The engineer can request a fresh run of the full test suite at any audit scope. A passing report opens the way to independent review.

**[Post-apply review](specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review).** A fresh agent checks the written result against the objectives, frame outcomes and goals, traces the changed mechanisms again, and checks that each fix removes what its finding reported. It follows the task from the agent's starting point and checks for needless work independently of the builder's account. The audit follows approval of the applied result. If the reviewer finds that an outcome the agent marked as delivered still fails, the agent explains what its earlier checks overlooked.

**Corrections and engineer review.** A finding over the applied work is handed on where the design handed that work on. Otherwise, the kind of fix the finding takes decides where it lies: in the design plan or in the applied work. The agent makes a [tactical fix](specs/methodology/glossary/glossary.md#glossary) in place and verifies it through self-review. If those passes stall, the engineer chooses whether to keep revising, step back, or accept the last fixes. For a design fix or a step fix, the agent reopens the design and keeps the edits for rework. The engineer reviews the applied result and its verification, gives any further feedback for correction, and decides whether to approve it for audit or ask for another review.

**Audit scope.** [An Audit](specs/methodology/design-workflow/design-refactor-refine.md#an-audit) sets the defaults. A design starts with Targeted, which follows a change to the places it could affect. An independent specifications audit starts with Standard, which checks routine risks in the current files. Deep adds your choice of repeated rules, citation support, index descriptions, architecture, skill scripts, and tests and fixtures. Selecting every addition covers every applicable current judgment.

You can request either current reading alongside Targeted or on its own. Only Targeted compares the current text with what it replaced. To verify repairs, identify the earlier report as described in [What an Audit Is Given](specs/methodology/design-workflow/design-refactor-refine.md#what-an-audit-is-given). The code audit retains the choices in [An Audit](specs/methodology/design-workflow/design-refactor-refine.md#an-audit).

Every depth in a design starts with the design's required sub-scopes, the ones holding the files the design changed. The sub-scopes downstream of them are offered beside the default. For a methodology change those are the skills, the documentation and the other files. For a skill change it is the methodology. The engineer can add any sub-scope, and every required one stays in. A methodology change's impact on the application specifications is assessed by an audit run of its own, once the changes are complete. This audit reads the agreed files and excludes design documents, review reports and the agent's follow-up list.

**Audit findings.** The authoring agent compares each finding with the changes, and the engineer decides its disposition. For a pre-existing issue on the design's path, the agent recommends a route. The engineer can leave other issues alone, assign them to a separate design, or log a follow-up. The agent makes tactical corrections caused by the design in place and verifies them through self-review. A design fix or a step fix reopens the design. Changes after a targeted run need another targeted run before the engineer's review or the commit. Readers answer only the questions those changes leave open. The engineer alone can initiate an explicit audit bypass, which the agent records in the design log.

**Commit.** Before presenting a commit, the agent checks the log and runs any required audit still outstanding. Once the findings are settled, the engineer can request another audit or authorize a commit containing this design's changes. If three consecutive applies each end in a send-back, the engineer and agent step back to decide how to proceed. That step back resets the count.

**Autopilot.** Once the engineer agrees to a design's goals and frame, the engineer can hand the rest of the work to the autopilot in one word, and take it back the same way at any point. While it is on, an agent makes the engineer's calls on the engineer's behalf, within the agreed goals and frame. It approves the plan once a round has judged the whole design and found no design flaw. It chooses the reviews' model and effort and takes the targeted audit alone. It approves each fix a goal requires, has the design's own breach of a rule fixed as the methodology always fixes one, and revises the steps so the work needs no fix that nothing requires. It keeps each problem the design did not cause as an observation rather than stopping for it. So it takes the design through the apply, the reviews and the audit to an audit that has passed, and stops at the commit. It stops sooner wherever going on would change the goals or the frame, take in work outside them, or carry on past a sign that the plan is not converging. A correction within the agreement leaves autopilot enabled. The engineer can disable it, and a new major version disables it automatically. Before the commit or when autopilot is disabled, the engineer sees what each approval covered and every observation the agent kept. The design's log records each time it is turned on or off and each call the engineer answers while it is on, at one of its stops or on the engineer's own word. So the log alone tells the calls the autopilot made from those the engineer made.

## PriceHorizon, the worked example

Revenue Growth Management teams face a recurring question: what will a competitor do on price, where should our own brand sit in response, and what will happen to the business as a result? PriceHorizon is a proposed answer engine for that question. In the product design, a user types one plain-language sentence, such as "in six months, where will Competitor Brand's price be in Texas, and what will happen?" The system returns a layered answer. The answer opens with a confidence-scored forecast and a plain-language explanation of what drives it. It maps how the number breaks down by market, and decomposes the forces beneath it. It offers a small set of positioning options instead of one imposed answer, each with its simulated business outcome.

A user can explore a narrower market or switch to a different metric. Below the geography covered by the competitor data, a county or store figure is an estimate when local evidence supports one. If the evidence is insufficient for a local rate, the answer marks it unavailable and shows the regional rate for reference. Local estimates have no driver breakdown.

Every answer is built to meet guarantees that make it trustworthy enough to act on. It is repeatable: the same question, asked again with nothing changed in between, returns the same forecast and figures. Every number traces to a named, versioned model or dataset. Qualitative information, such as regulatory changes and competitive intelligence, is weighed alongside the numbers instead of appended afterward as commentary. The answer also shows how it was built. Each forecast opens to the baseline and the driver corrections it is the sum of, and each confidence figure to its reasons. Where the evidence falls short, the system says so, and it asks about a term in the question it cannot resolve instead of guessing.

The technical specifications call for a self-hosted installation inside each customer's own environment, alongside their data. It needs no connection outside that environment unless the customer lets some kinds of model call reach a frontier model provider, and it runs air-gapped where the customer requires. Nothing from one customer's installation is ever combined with another's.

Its product specifications reach across the product, from the answer engine to identity and access, tenant administration, and platform and compliance operations. Its technical specifications reach the data model, the services, the model registry, the stack and the environments.

## Finding your way around

The canon is the part of the project that states and applies the methodology's rules. It holds the methodology specifications, the specifications' entry point, and the skills the methodology registers to apply its rules. With the skills come the code they share and the tests of their scripts, the fixture files those tests read among them. The application specifications, PriceHorizon's product and technical specifications, are written under the canon, and the canon is written under its own rules, as a self-hosting compiler compiles itself.

```
AGENTS.md                   the project's instructions for any AI agent
README.md                   this file
specs/
  AGENTS.md                 the entry point, where every change starts
  architecture.md           the overview of the specifications as a whole
  index.md                  the map of the specifications
  methodology/              the rules of Spec of Record
    glossary/
      glossary.md           the terms the methodology gives a meaning of its own
    architecture.md         the overview of the rules
  application/
    product/                PriceHorizon: what a user can rely on
      architecture.md       the product overview, with diagrams
    technical/              PriceHorizon: how it is made true
      architecture.md       the technical overview, with diagrams
.ai/skills/                 the skills that carry the methodology out
app-host/                   the Aspire host for local development
backend/                    the application services and shared backend code
tests/backend/              the backend test suites
tests/spec-of-record/       the tests of the skills' scripts
  scripts/                  the tests' code, a folder for each script
  fixtures/                 the fixture files the tests read, and their index
docs/                       user documentation, still to come
```

Every directory under [`specs/`](/specs) holds an `index.md` listing what it holds. An overview, an `architecture.md`, describes how the files of its directory fit together, and the glossary defines each term the methodology gives a meaning of its own. The `AGENTS.md` files are the agent instructions, what an AI agent reads before it works here.

Each part is written for its reader. The product specifications are written for a product owner, and the technical specifications for a software engineer. The methodology specifications are written for a practitioner: a software engineer designing a project's specifications. The agent instructions and the skills are written for an AI agent arriving with no context but what it reads, and any agent can follow them.

The skills under [`.ai/skills/`](/.ai/skills) carry the methodology out. Each is a set of instructions any AI agent can follow, with scripts wherever programming logic alone can decide, and each records the failures that motivated it:
- `survey-project-for-specs` maps a project with missing or partial application specs and prepares a brief. The user decides whether to start a design from it.
- `design-specs` takes a change to any set of specifications, the methodology's or an application's, through the Design, Refactor, Refine process as a design document, and runs Refactor and Refine cycles over specifications that have already landed.
- `audit-specs` checks the specifications, the agent instructions, the skills and this README against every rule that governs them. Its script clears what programming logic can decide, and a reading audit judges the rest, from an overview that has fallen behind its files to a rule stated twice.
- `implement-specs` designs application code from its specifications, takes that design through the same reviews as a change to the specifications, and then writes the code, its tests and the wiring between them.
- `audit-spec-implementation` checks that code carries out the specifications it cites. Its script checks the annotations and lists the sections no code cites. An independent agent judges the rest and writes the report under `.ai/tmp/audit-spec-implementation/`. If a checkout still has a discovery link for a former skill name, run `setup-spec-of-record` to check access to the [current skill](.ai/skills/audit-spec-implementation/SKILL.md).
- `search-spec-of-record-scope` answers where something is, from an index of the specifications, the skills and the code: every place referring to a section, every section that other text refers to, each with the places referring to it, the lines at an exact location, written as a path, a section and a keyed part and called a Spec of Record address, every use of a term, the code holding a structure, and the places saying the same thing in other words. It answers over the files as they stand, as a commit held them, or over the working files it is given. Each answer is a list of places to read, with a code for the state of the files it answered for, so a later reader can tell whether those files still stand as they did.
- `manage-follow-ups` shows, checks and changes the list of work to take up later, with each change approved by the user.
- `author-mermaid-diagram` writes and revises the diagrams, keeps each in sync with its sources, and renders each before it ships.
- `setup-spec-of-record` prepares the checkout so an engineer can use the project skills and run the checks that verify a change.

The product and technical specifications answer to each other. The product layer is the building architect's drawing: everything a person using the building experiences. The technical layer is the structural engineer's: how the building is built and stands safely, inventing no feature the architect did not draw. Each layer names the other, so the two cannot drift apart silently. Diagrams cite their sources, and each source refers back to its diagram, so a change to a fact a diagram shows points to the diagram that must follow it.

One fact shows how the pieces fit. The product promises that every answer shows how it was built ([`specs/application/product/trust-and-explainability/guarantees.md`](/specs/application/product/trust-and-explainability/guarantees.md)). A Gherkin scenario beside that promise states how it would be tested. [`specs/application/technical/guarantees-mechanics.md`](/specs/application/technical/guarantees-mechanics.md) gathers the mechanisms that keep the promise. The product overview's From Evidence to Answer diagram draws it, citing that promise as its source.

For the methodology, start with [`specs/AGENTS.md`](/specs/AGENTS.md), then [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) and the overviews. For PriceHorizon, start with its product and technical overviews. The design documents, the review reports and the list of work still to do are working files, kept out of version control on purpose. What they settle reaches a reader only through the specifications.

## Try it

When you first open the checkout in your coding agent, ask it to run `setup-spec-of-record`. It prepares the workspace so the agent can use this project's skills and you can run the checks that verify changes. If your agent cannot discover the skill, point it to the [setup instructions](.ai/skills/setup-spec-of-record/SKILL.md).

Once the workspace is ready, have the agent read [`specs/AGENTS.md`](/specs/AGENTS.md) and ask it for a change to a PriceHorizon capability, such as a new guarantee an answer makes. To run the methodology's tests yourself, use the private bootstrap interpreter from [setup](.ai/skills/setup-spec-of-record/SKILL.md#select-the-environment) from the project root. Replace `<bootstrap>` with its absolute path.

```text
<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --launch-runtime -B -m pytest tests/spec-of-record
```

The `-B` keeps Python from writing compiled files beside the tests, and a run started without it stops and says so. A run writes only within `.ai/tmp/tests/`, a folder kept out of version control. The project's runs take turns there, through the lock of a file the folder keeps, so a run started while another goes on says so and waits for it to end. A run clears the folder as its turn starts and as it ends. Beside that file, it leaves there `report.xml`, the run's report in the JUnit XML form. The report holds each test run, each test that failed with what it reported, and each test's time. Any tool that reads JUnit XML reads it. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) says how a test is written, how to run one test or the tests of one action or one check, and how the design script runs them for a change.

Follow the local setup instructions to prepare the service images and start the HTTP Aspire profile. Then submit a refresh and inspect the published forecast in the database. [Local application setup](backend/model-service/README.md) · [First forecast publication](backend/materialization-service/README.md)

## Where it is going

Spec of Record now governs the code built from its specifications. Its first tools for code are available now: `@app-spec`, an annotation through which code names the sections of the specifications it carries out or checks, and the skills `implement-specs` and `audit-spec-implementation`. The annotation is the link between specifications and code that most spec-driven methodologies lack.

PriceHorizon's Playwright tests will be generated from its Gherkin scenarios.

Teams with existing code can start with `survey-project-for-specs`. The survey maps the shared technical context and identifies results to investigate. `design-specs` establishes the stack, environments and project structure first. It then follows each capability across projects, checking what users and external systems can rely on against the code and effective configuration. When the result looks wrong, work continues with an open question about intent. The engineer can review outstanding questions together later.

The planned trial on [Apache Fineract](https://github.com/apache/fineract/), an open-source core banking platform, will test whether a team can use specifications derived from Fineract’s existing code to guide and check subsequent work.

## License

The specifications, methodology, documentation and [Spec of Record test fixtures](tests/spec-of-record/fixtures/) are licensed under [CC BY 4.0](LICENSE).

The scripts in `.ai/skills/*/scripts/`, the [shared skill libraries](.ai/skills/lib/spec-of-record/) and the [Spec of Record test suite](tests/spec-of-record/) outside its `fixtures/` directory are licensed under the [MIT License](LICENSE-CODE).

Attribution: "PriceHorizon by Billy Atkins, https://github.com/billy-atkins/price-horizon"

## Author

Designed by [Billy Atkins](https://www.linkedin.com/in/billy-atkins) and authored by AI agents, as an applied exercise in spec-driven system design.

I am an engineering leader who has spent over twenty years building software, and the platforms and teams behind it. Most recently I led platform engineering for a cloud core banking platform, where I also helped engineering teams adopt AI. I have engineered framework capabilities that other engineers used to build applications and systems. Spec of Record continues that theme for designing and building applications and systems through the agentic software development life cycle, the agentic SDLC. It is built from what that work taught me.

### Teaching through analogies

I teach through analogies. In my personal and professional life, I bring an audience to a new concept through something they already know, and what is familiar always depends on who is listening. Spec-driven development is not yet an established industry practice, so its ideas need that framing. That is why Spec of Record holds analogies. A building architect draws what people experience, and a structural engineer draws how the building stands. That pair shaped the split between product and technical specifications. Minified code, shorter than its source and unreadable, shows why prose cut too far fails its reader. The Rube Goldberg machine and the Potemkin village name two of the failures the adversarial review looks for: a mechanism far more elaborate than its task, and a front with nothing behind it.

### Lessons from systems I built

Years of Terraform experience taught me the value of a declared definition. A Terraform configuration, written in its own domain-specific language, first describes the infrastructure an engineer wants. Terraform generates a plan. Once the engineer approves it, Terraform applies it. The configuration then describes the infrastructure as it now stands. Every change takes the same path: amend the configuration, generate the plan, approve and apply it, and the infrastructure and its configuration are in sync again. Spec of Record works the same way. The engineer designs the change to the specifications. An agent generates an implementation plan. Once the engineer approves it, the agent applies it to bring the code back in sync with the specifications. Terraform keeps a state file as its memory of what it built from each part of the configuration. In Spec of Record, the `@app-spec` annotations do that job. They link the code to the specifications that govern it, so an agent never has to infer which specifications govern which code.

I also built frameworks that generated service layers, data access and administration screens from structured metadata. The methodology's constructs carry that idea: metadata describing what should be built. I designed a highly configurable reporting engine that validated that every report definition was free of defects and faithful to what its author meant, before any report ran against it. Spec of Record validates its specifications the same way, by script and by agent review, before anything is built from them.

Spec of Record is not my first spec-driven approach. It is built with the lessons I learned from my previous spec-driven development efforts. In one of them, I discovered the need to nudge an agent at the moment a rule applies. People and agents alike apply an instruction best when it is in front of them as they work. A playbook does this: each step links to the detailed procedure it carries out. That is why Spec of Record places point-of-use citations in its natural workflows, each step citing the single home of the rule that applies there.

### Rigor, review and testing

On a core banking platform processing hundreds of millions of API calls a day for hundreds of financial institutions, a defect has severe consequences. A flaw in the methodology specifications is like a flaw in a mint's engraving plate, reproduced on every banknote it prints: every set of specifications written under them carries it. Rigor still has a point of diminishing returns. Lint on a moving blanket that protects furniture in transit harms nothing, while lint on a sterile cloth holding surgical instruments can harm a patient. A design document is the blanket, discarded once its change lands, so a nit left in it costs nothing. The applied specifications are the sterile cloth. A finding there is settled where it would harm what is built from them. A sentence a fresh reviewer would word differently, though it still has one meaning, is lint that cannot reach the patient.

Every builder has blind spots, me included. Design reviews, code reviews and QA engineers with a breaker mindset caught what I could not see in my own work, so the methodology gives every design an independent adversarial reviewer. In earlier work, I wrote AI skills that audit a shared skills library against its standards. That experience shaped how Spec of Record audits its own specifications and skills.

Testing from the user's perspective came from a gap I found in a previous application. We had many internal tests for parts of our workflows, and none for the workflows our users followed. I led a team that generated Gherkin scenarios and Playwright tests with AI, from the application code, the user documentation and the OpenAPI definitions, and that let us test the application as its users experience it. The user's perspective is one of the most important tests, since the system exists largely for its users' benefit. A restaurant can test every ingredient of a complex dish and find each one good, and the dish can still disappoint the patron who orders it. Testing each ingredient matters, since a bad one can spoil the dish or harm the diner. Testing the finished dish matters too. That is why Spec of Record asks for a Gherkin scenario for every product promise, and why PriceHorizon's code will come with Playwright tests generated from those scenarios.

### How I work

I build each design in passes. I first get it logically working. I then refactor it for structural improvements until it settles, and finally refine it for elegance and ease of use. That became the Design, Refactor, Refine process. In racing, smooth is fast: sloppy work turns out slow, and methodical, correct work turns out fast. That became Measure twice, cut once, in which the authoring agent checks its own work before any reviewer sees it. As an enterprise architect, I learned that no solution can be evaluated until the people building it agree on its goals. So every design in Spec of Record starts from goals the engineer and the agent agree on.

I enjoy solving complex problems with elegant solutions. Spec of Record is one of those problems, and elegance, complexity minimized and never hidden, is the aim of every change to it. I also work as Eric Ries's Lean Startup describes: build, measure, learn, with feedback from real use. At a SaaS company, we ran our own time-keeping product internally and learned more from that than from any client report. Spec of Record was built with itself first. Generating PriceHorizon's code, and then the Fineract test, are further turns of that loop.
