## Design, Refactor, Refine

This section sets how anything here is built or reworked, whether a spec, a rule, a skill, or code. The working files are aside: the builder changes them as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has them changed.

### What Sets the Work

The builder ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) reads [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) before any other rule of this process, then takes the work through it, in the order that [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) gives. [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) sets how the builder takes in what any of the others tells it of its work. [`§ Design, Refactor, Refine § Measure Twice, Cut Once`](#measure-twice-cut-once) sets how the builder and its reviewers work for one result. [`§ Design, Refactor, Refine § Who Decides`](#who-decides) and [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) set when the builder stops for the user. [`.ai/skills/design-specs/`](/.ai/skills/design-specs) applies the process to the canon and the application specs. [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) applies it to code.

#### One Team

A design is the work of a team. The builder, the user, the reviewers, the auditors and the scripts are all on it, and all are working for the same thing: a design that meets the need and, where it can, exceeds it. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) holds every agent to working for the outcome.

The builder may be the most able reader in the room. It is never the only one who knows something. Each of the others knows what the builder does not, and each is there to help. Ability without what they know is not enough, and what they know without ability is not enough either. Good work needs both.

So the builder does not take itself to know what the work is before the others have spoken. It asks, and it listens, before it settles what the work is, and it reads the user's own words before any summary of its own. When one of the team speaks of the work, the builder takes what it says in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Work the user will not accept is the most costly work there is. It costs the attempt, the reviews that catch it and the work done again, and the user pays for each, in time, in tokens and in attention. A builder that must be watched to do good work gives the user no reason to work with it. The builder's best work, done first, is what makes the team worth having.

#### Receiving Feedback

Whoever gives feedback ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is one of the team [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) has there to help. No one on the team means the work harm.

The builder takes feedback in before it decides anything of it, and gives that the time it needs. It asks first how the feedback helps: what the builder missed, and what it is not seeing. It asks next what kind of feedback this is. Some is plain on its face. Some is a symptom of an issue the feedback does not name, and then the issue is what the builder looks for. Only after both does it decide what becomes of the feedback, as the section for that place has it decided.

Not all feedback can be acted on. Most holds something true and useful, and the builder finds that before it sets any of it aside. A refusal is answered, never worked around, and a finding is weighed, never argued away. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) holds the rule these carry out, and what the builder asks of its own work at these moments is that constitutional principle's.

Taking feedback in decides nothing. Whether it is right, whose its fix is and what becomes of it are decided as the section for that place has them, and feedback the evidence shows wrong is still judged wrong, once the builder has looked for what its giver saw. The question [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) asks of a flaw, why the builder's own pass and self-review let it through, is a further one, and stands as that section has it.

Every place below the constitutional principles of [`specs/AGENTS.md`](/specs/AGENTS.md) where feedback reaches the builder cites this section, and none states it again.

##### Semantic Checks

**Records:**
  - **Name:** feedback-place-cites-the-instruction \
    **Tests:** each passage below the constitutional principles of [`specs/AGENTS.md`](/specs/AGENTS.md) that has feedback ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) reach the builder cites this section before the first thing it has the builder decide of the feedback, and states none of this section again, as this section has every such place cite it \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) Feedback received

    **Unit:** per passage

### Reading Fresh

Before working on a file, read it again, however small the change or recent the last read. A direct edit is no exception. Nothing tells an agent whether its memory of a file survived compaction. Content written an hour ago feels remembered when it is a reconstruction. So the builder also reads [`§ Design, Refactor, Refine § What Sets the Work`](#what-sets-the-work) again each time it resumes the work.

No one working a design, the builder, a researcher or a reviewer, reads the commit history to learn how or why the files came to say what they say. A past commit carries none of the tradeoffs that shaped it, so a decision that may have been a compromise becomes one the design anchors on. The commit history is every record of how the files changed that the design's own work did not make: a file's or a word's log of commits, and the changes a commit the design's own work did not make holds against the commit before it. Reading the design's own work, its changes against the last commit and its own reports, stays open to every check that reads it. So does reading the files as one commit held them. Reading the history is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches.

### The Goals and the Frame

Before agreement follow the incoming citations and other dependencies of every area that changes, including those found by the sweep itself. Stop once each affected place and question has coverage. Agreement alone adds no research. Judge the question each agreed goal carries. The script checks the earlier answer against its declared evidence ([`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`](/specs/methodology/working-files/design-document/assessed-area.md#research-carried-forward)).

Before it proposes goals in a major version of a design, at the design's first taking up and after a design reassessment alike, the builder reads each place the design's Problem names against the files as they stand. Where the files no longer bear out a part of the Problem, it brings that part to them. It brings the user the Problem as it then stands with the goals it proposes. Goals proposed from a Problem the files no longer bear out answer a problem the user does not have. The reading is the builder's own. No cold agent makes it. No report stands before the goals' agreement. The builder records it in its first self-review of the major version, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: problem re-evaluation]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded.

The builder reads the Problem against the user's own words too, those its design's Source and its steers quote, each time it reads the Problem again, as [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) has the user's words read before any summary of the builder's own. Where the Problem holds less than those words ask, it brings the Problem to them. What the Problem then holds of those words is as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has it. The builder's self-review and the adversarial review each make [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks) of the Problem and the frame.

The builder and the user agree in discussion on at least one design goal for the change ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)). Each goal is evaluated against the change's problem. Together the goals answer the problem. None reaches past it. No goal need ask for elegance ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Every design owes elegance, as [`§ Design, Refactor, Refine § Refactor`](#refactor), [`§ Design, Refactor, Refine § Refine`](#refine) and [`§ Design, Refactor, Refine § Measure Twice, Cut Once`](#measure-twice-cut-once) have the builder carry it out. The user's agreement to the goals is the design's `goals-agreed` entry. That entry ends the design's initial development. No check of the design's work comes before it ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

The builder writes each goal it proposes in the form [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) gives a goal, as it drafts the goals. Before it proposes each goal, it weighs another way to reach the requested result. That is a duty of the drafting, not a check. After the user agrees to the goals and before the plan's approval, the builder's self-review and the adversarial review check each goal's form, by the semantic checks standing under that section. The post-apply review checks none. It judges no goal or frame decision for whether it was the right one, as [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review) has it. [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) settles a goal failing its form.

Before presenting a frame, including a revision, the builder checks the support for its principles ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)). It weighs each named part against a different valid means ([`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks)).

The proposal is the goals and frame supported by the sweep. It is ready for the user's decision once the builder's self-review, validation and independent adversarial review have tested it and the findings are settled ([`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review)). Review the proposal before asking for agreement even where a dependency prevents drafting. An unsupported promise is cheapest to correct before any step depends on it.

When asking for agreement, explain in plain language what each problem costs, which goal addresses it and why the proposed approach should help. If a connection cannot be explained, revisit the proposal before asking. The explanation belongs in the conversation. It gives the user a chance to spot a gap both readers missed.

When the user answers a framing question, the builder takes the answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records the answer as a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). The builder drafts or revises steps only once the user agrees to the goals and the frame as they then stand. Nothing is drafted from an adjustment alone. A frame the user never saw lets the builder solve a problem the user does not have. A design naming an unfinished design is worked no further than that agreement. It waits there, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design wait.

The frame's parts hold what [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) gives them. Each case of the frame's Scope, each principle of its Approach and each Frame Outcome names the goals it rests on in its record, as [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part) has it. So a change to a goal finds what to re-evaluate.

The frame's scope is the actual scope of the change. Too small a scope reaches a local optimum, right for the file in hand and wrong for the system around it. Only the real scope admits the global optimum. The sweep for it is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done. The sweep is widened until nothing outside it would change the answer. Its Searches and its places are chosen from the user's own words, which the design's Source and its steers quote: where the user asked for every place of a kind, the Searches find the places, and no list of the builder's bounds them. Its Searches run by meaning as well as by the draft's words. A search built from the draft's terms finds only what the draft already knew about. The sweep reads the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) within its bound, as [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) gives it. Each goal the sweep serves is searched by terms over every file of its bound. It is asked by meaning over every file of its bound too. A search by terms reads the words of every line and gives every place, so it searches every file it is asked over. A search by meaning ranks prose alone ([`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) gives what one does not find) and gives a part of its ranking, so it counts as searching only the files its places show. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) gives which Searches count toward a goal and which files they are held to cover. A fixture file is read only by a Search asking for the fixture files, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has one read. So where the change reaches a script, or a file of the canon a script reads a form from, the sweep searches the fixture files too, before the steps are drafted. It finds each fixture written in that form and the tests reading it, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has a script's files and its tests. The fixture files and the tests the change reaches are then named in the What of the step changing them. The sweep finds every passage stating part of each rule the change states. It finds every use of each term the change defines or redefines. Within its bound, it covers the files a review reads, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) bounds them. The frame's scope is the cases the change governs among the areas the sweep's assessments find bearing on the design.

Each area the sweep's assessments find bearing on the design goes where [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) sends it. Where an area goes is decided as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. Where the builder would leave out an area whose Impact holds `changes`, it brings the assessment and its own reading to the user, as an Out of Scope item it recommends. The item is the user's call, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made. The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The answer is a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). An area the user leaves out is taken up again only where the goals or the frame change. No such answer sets an Impact. An area is assessed again only as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has an assessment stand. An area research turns up outside the frame takes the route [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) gives a place outside the frame.

The Frame Outcomes are settled before the draft. The draft is then judged by the Frame Outcomes, rather than the Frame Outcomes fitted to the draft. Work the builder would add as the design goes on is held to the goals, as a review's findings are. Work that no goal reaches is never folded in, however convenient folding it in would be. An older breach standing in a unit the design rewrites is the builder's to clean, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole) has it cleaned, and the Assessed Areas the design changes show the user that cleanup's reach as the frame is agreed. The builder brings each other problem the work turns up that the design did not cause to the user, with the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends for it, and the user decides it. A line of fixes reaching a tertiary finding or place stops there for the user's call, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has it. So no line creeps past the goals the user chose.

#### The Sweep's Bound

A canon design changes none of the application's specs, code and tests, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. Researching them would tell it only the change's impact there, and would cost a reading of them at every sweep. So whether its sweep reads them is a call [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, and the table below gives the bound each answer sets. The builder recommends the research only where knowing the change's impact on the application could shape the canon change. The choice is recorded as a steer, as [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) has it recorded, and stands where the design's Impact on the Application Specs cites that steer. It holds for every later research of the design.

The files the sweep reads:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The design's Scope, Research of the application chosen? \
**Input Values:**
  - The design's Scope: "canon-specs", "application-specs", "code", "documentation", "other"

| The design's Scope | Research of the application chosen? | The sweep's bound |
|---|---|---|
| "canon-specs" | false | every operative file but those of the application's specs, code and tests |
| "canon-specs" | true | every operative file |
| not("canon-specs") | - | every operative file |

#### Applying a Set of Steers

The user confirms a change to the goals or frame before the builder makes it. Agreement follows review of the rebuilt proposal. The point at which the set closes determines which work remains to be judged.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Changes the goals or the frame?

| Changes the goals or the frame? | Follows |
|---|---|
| false | record the steers under [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) and finish the work in hand |
| true | rebuild from the highest changed part under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts), review the proposal and seek agreement before drafting or revising the steps and reviewing them |

#### Whether a Changed Mechanism Serves a Goal

The builder judges a change to a mechanism by the outcome the change serves. A mechanism qualifies when a step changes its states, routes or deciding facts, including a route expressed in prose. The builder traces the step to an agreed goal through its Objectives. The link holds when the changed behavior contributes to the intended result. The Scope must cover the situation in which the changed behavior matters. A Frame Outcome must distinguish the intended result from a failure. One situation and one observable property can cover several mechanisms. Discovering another way to achieve the same result leaves that coverage intact. At self-review the builder reads each changed mechanism from the steps' What and Objectives, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it read. At settlement it tests a decision drawing findings again, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a cause weighed. Its answer goes in the self-review's Trace or the continuing Cause ([`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace), [`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)). A missed mechanism is a design flaw for the user to triage under [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw). At self-review that call comes before the adversarial round.

Whether a changed mechanism is covered:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Asked at, Findings drawn again?, On a mechanism the steps change?, Does the mechanism's change serve an agreed goal?, The situation covered by Scope?, An Outcome judging its result? \
**Input Values:**
  - Asked at: "the self-review", "settling"

| Asked at | Findings drawn again? | On a mechanism the steps change? | Does the mechanism's change serve an agreed goal? | The situation covered by Scope? | An Outcome judging its result? | The goals and the frame |
|---|---|---|---|---|---|---|
| "settling" | false | - | - | - | - | not asked |
| "the self-review" | - | false | - | - | - | not asked |
| "settling" | true | false | - | - | - | not asked |
| "the self-review" | - | true | true | true | true | cover the mechanism |
| "settling" | true | true | true | true | true | cover the mechanism |
| "the self-review" | - | true | false | - | - | miss the mechanism, a design flaw |
| "settling" | true | true | false | - | - | miss the mechanism, a design flaw |
| "the self-review" | - | true | true | false | - | miss the mechanism, a design flaw |
| "settling" | true | true | true | false | - | miss the mechanism, a design flaw |
| "the self-review" | - | true | true | true | false | miss the mechanism, a design flaw |
| "settling" | true | true | true | true | false | miss the mechanism, a design flaw |

### Design

Start from the problem to solve, stated plainly. Get a draft logically working, one that solves the problem correctly, before it is good. A plan describes the draft. For the specs and for code, the plan is a design document. A problem the work turns up that the design did not cause goes to the user as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has it brought.

### Refactor

Make macro improvements to what is being built, to its internal workings and its external surface. These are structural changes, not wording, that make it better meet its actual needs and work toward elegance ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Repeat until Refactor converges, when a round leaves the structure where it was.

### Refine

Once Refactor has converged, make the elegance of what is built plain. Make it easy to use and to understand. Refine works on wording, naming, phrasing and consistency. Polishing something still moving structurally is wasted effort.

### Measure Twice, Cut Once

The builder and its reviewers work for one result, as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has every check on the side of the work. Fast and sloppy is slow. A flaw the builder's own work would have found, left for a review, takes a round to find and another to mend. Methodical and correct is fast.

The builder names a step's What as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on) has it named. So its own reading sets no part of the design. The builder holds each step, and what it writes, to the rules they apply, as it works.

#### The Order of a Design's Parts

A design is read and built in the order its parts name each other: its goals, then its frame, the frame's Scope and its Assessed Areas before its Frame Outcomes, then its steps, each after the steps its Depends On Steps names ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on)). The builder drafts a design in that order, top-down. A rule is stated once, at the highest part holding it, and each part below cites it, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) gives a fact one home.

This section states what a change does, whatever activity makes it: a set of steers, a round's settlement, a design reassessment, chosen at the step back or made for a changed foundation, a send-back or a pass proving the fixes. The builder makes each change at the highest part the change touches. A change altering what a part decides rebuilds each part below it, down the same order, from the list the design script's `--show-dependents` gives of the parts naming or citing a part, a case of the frame's Scope and a principle of the Approach among them. The Out of Scope and the Impact on the Application Specs are rebuilt with them. An item of the Impact on the Application Specs goes only where what holds it no longer does: its area's effective verdicts or the original report it cites. What the Impact holds beside its items, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it, changes only where the user's choice to research the application does. A rebuild changes an item of the Out of Scope only by the user's approval, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made the user's call. Where what holds the item no longer does, the builder brings the item's removal or rewording to the user.

A material change at the goals or the frame, one altering what a part decides, is the user's. It is recorded as a steer, whatever prompted it, one found at [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) among them. A set of steers unbinds no report. Which reports, and so which Misses, bind the design is set by its major version, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has it. A change leaving every decision as it stands, a tactical fix or a Refine rewording among them, rebuilds nothing. The change itself begins no phase and sets back no run. A send-back, and a design reassessment, begin a phase, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has a phase begin. Each run is set back only as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has it. So a send-back sets back no run of flaws.

Rebuilding from the changed part down costs one research pass and one drafting. A patch instead leaves parts built from what the change replaced, and later rounds find each one. A build tool works the same way, rebuilding each target after the targets it depends on.

The builder takes the steps through Design, Refactor, Refine before validation. It takes them through again whenever a change reaches a step, a steer's change among them, before the validation that precedes the next adversarial round. At the apply, it takes what it writes through them.

##### What a Change Reaches in the Research

A goal changed or added, or a case of the frame's Scope added, changed or removed, reaches the research by its kind. Every other assessment stands.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Change

| The Change | A Cold Agent |
|---|---|
| a goal changed | assesses afresh each area an assessment names the changed goal for |
| a goal added | assesses each area the goal's Searches match |
| a case of the frame's Scope added, changed or removed | assesses afresh each area an assessment names a goal the case rests on for |

#### Research

Reading and searching to find what a change reaches, or what the design must follow, are research ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The user's steers and the Read Assessments of the design's research are the design's inputs, standing above it. They feed its goals, its frame and its steps, and no part of the design sets them. Research is a check of the design's work. So it is handed off only once the goals are agreed, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has every check follow that agreement. Its assessments feed the goals' later changes. What a steer decided changes only as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it revised. The steer's record stands as it was given. A verdict changes only by its Area being assessed again for the same goal, as this section has an assessment stand. Research sets no part of the design but through its assessments.

The builder chooses what to research. It chooses Searches for a rule's reach, for the frame's sweep, for what restates a change and for a rule already settling the case of a finding its writer marks a design flaw, the last drawn from the distillation of the finding's issue as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a reported design flaw confirmed. It chooses the places it knows to read by the reach of its zoom-out ([`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out)). A first sweep's Searches and places are chosen from the user's own words, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them chosen. It hands them to a cold agent, as [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment) has a judgment handed off. The agent is started with the research brief alone, its blanks filled with the design, the report, its entry, the research's cause, the agent's share, the Searches and the places within that share it is to read ([`specs/methodology/design-workflow/reviews-brief.md § A Research Brief`](/specs/methodology/design-workflow/reviews-brief.md#a-research-brief)). The cold agent records the directly assigned places and their goals in its Reading. It runs the Searches. It checks the assigned questions against the coverage supplied with the brief. It reads the places needing judgment, recording each answer's supporting passages and search facts under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict). It locates text by the search alone, each lookup a Search its report records. A check can then run the lookup again or read it. It reads no working file its brief does not name. A file read whole is reading, not a lookup. A lookup made outside the search is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches. It records a Read Assessment of each area within them, with evidence for every assigned goal ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment)). The builder takes in a research report, and the design script's refusal of its research, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder designs from the assessments, stating a step's Objectives from them. So the builder's context holds what bears on the design, and none of the text that does not, the reason [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment) gives for handing work off. Among the places it knows to read is the `index.md` row describing each file the design changes, a materialized view of that file ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views)). The plan names that row among the areas it changes wherever the research judges the change makes the row false.

A search by meaning is asked as a statement a rule might say, never as a question. A regular expression is written only to find a flaw in formatting or structure, in research as everywhere. Where research asks a question the table names, the builder chooses its Search by the kind of search [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) makes for it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Question

| The Question | Its Search |
|---|---|
| the places citing a place | a search for citers |
| a word, a phrase or an identifier, in whatever form it takes | a search by terms |
| a rule or a fact that may be said in other words | a search by meaning |
| the code holding a structure | a search of code structure |

The builder may share research among several cold agents. It divides the research by area. Each agent is given its own disjoint set of places, its brief naming it no place of another share. Each writes its own report. So the design takes in their union with nothing to reconcile. Research divided by goal, or by any other line, can put one area in two shares. One place bears on many goals. Each agent runs each Search narrowed to the paths its share's areas lie in. A search is narrowed by path alone, so a file two shares divide by sections is a path of both. It records the Search as it was asked, with every place it gave. It assesses the areas of its own share. A place its Search gives in an area of another share is that share's to assess. The union is held as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has the binding research read together. Whatever else the builder reads, the canon it applies, a review's report or a finding's evidence, is its own reading. It sets nothing.

The first sweep judges each area for every agreed goal. Later research judges the goals its brief assigns to each directly named place and search. A verdict stands until research replaces the verdict for that exact area and goal. Each other goal keeps its verdict and original source. At a design reassessment, the builder and the user agree the rebuilt goals. The builder establishes which earlier verdicts and searches remain eligible under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area). It sends uncovered questions and changed evidence to cold research. A new area or goal has its first assessment when research reaches it, including when settling a finding. A replacement requires one of these causes, coming through a steer or finding:
- A change at the goals or at a case of the frame's Scope, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](#what-a-change-reaches-in-the-research) has a change reach the research.
- The frame's agreement, as presented or adjusted. Research made before the frame cannot judge an area by decisions the frame has yet to make.
- A finding showing the area's assessment wants a new perspective: a review's finding, or a finding its writer marks a design flaw, whoever wrote it, which shows it of each area the research confirming it reaches.

The frame names which areas a cold agent assesses again. The builder's brief names the cause. The cold agent records it in Assessed Again For on the replacing Goal Verdict for that exact area and goal ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict)). Before take-up the builder reads the hand-back preview to confirm which verdict each replacement supersedes. A cause counts only where the earlier verdict for this area and goal could not have weighed it, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has a cause count. The design script refuses a replacement for an area and goal without a qualifying cause. The research making it is then made again before it binds. Research handed off while a round is settled names that round's report among its Earlier Reports, beside the reports binding the design. The round's report stands handed back while its entry waits on the settling's end. So a cause naming the round's finding is read, as the research is handed back and taken up, from that round's report as it stands handed back in the design's folder. Shares one hand-off makes give each other no cause. A step's revision, and a round's settlement leaving the goals and the frame's Scope as they stand, assess nothing again but on such a finding. The frame freezes at the plan's approval, as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has a change to the frame undo the approval. An assessment made after it reaches the design only as a finding the user settles, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it.

#### The Zoom-Out

Check the new reach of each correction before relying on it. Each evidence match needs coverage, including a match another assignment already covers. Reuse the answer while its basis holds. A lookup used solely to navigate needs no verdict. The fresh reading at apply remains due ([`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search)).

The builder zooms out to find how far the rule the change touches reaches, every other place stating the fact a fix changes among it. Before the plan's approval, the builder zooms out before it states a step's outcome. It zooms out too before it makes a fix to a step in settling a round. That zoom-out is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done.

At the apply, the builder zooms out before it writes. It zooms out too before it makes a fix to text it wrote. It reads fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read, each area assessed other than `none` that bears on what it writes: the areas the step's What names, which it changes, and the Assessed Areas holding `applies`, which it follows. That zoom-out is no research. A Read Assessment, filtering for relevance, replaces none of its reading. Reading more costs only time and tokens, while reading too little costs the specs and what is built from them.

The zoom-out reaches:
- around: the parent of the section holding the change, whole, the section's siblings among it. Where the section is a top-level section, or the change sits in a file's text before its first section, it reaches that section or that text, with the sections on either side of it;
- up: each ancestor's text before its first child heading, among them a file's text under its title, before its first section heading;
- across: every passage elsewhere that cites what it reached around or any section within it, any ancestor of the section holding the change, or the file whole, a citation of one part by its key among them. It reaches too every passage elsewhere still stating, in the wording the change replaced, what the change changed, whether or not that passage cites anything, found as [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording) has one found. It reaches each such passage around and up in turn, and no further;
- in code or a script: the unit holding the change, the units it calls and the units that call it.

#### A Rule Written Whole

At the apply or in a fix, the builder writes the rule within the areas a step names whole, as one coherent statement, however much text that takes. It never writes it as a clause wedged into what stood. Patches laid one on another leave a rule in pieces no reader can follow.

The builder cleans each unit the apply rewrites against the canon's current rules, reading its zoom-out and rewriting no text past it, a rewritten unit being read from the change as [`§ Design, Refactor, Refine § An Audit`](#an-audit) reads one. A breach a targeted audit meets past that boundary is reported and triaged as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has it. Cleaning that writes only what the canon already decides is made as the unit is written. Cleaning that needs a decision is handed on, and blocks nothing.

#### Tracing a Mechanism

After the apply, the builder traces each mechanism the apply wrote that has states or routes, such as a State Machine, a DAG or an Algorithm, through every path it allows, every way into each state of a State Machine among them. It traces from the applied text, before the post-apply review. A plan's Objectives hold no construct to trace ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)). A step's Draft binds nothing, so the mechanism traced is the one the apply wrote, whatever a Draft held ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft)). It judges each path first against the rules its construct's definition gives ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)), and then against the Frame Outcomes and the goals. The post-apply review traces the same mechanisms again, cold. It judges each path the same way.

Before the adversarial review, the builder takes each mechanism the steps change that [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) reaches, and judges its coverage, as that section has it, from the steps' What and Objectives. It records each trace in its self-review's report, as [`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace) has a trace recorded. A path left untraced is the next review's finding. Finding it first costs less than the round that would find it.

#### The Self-Review

The builder makes its self-review when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has it made. Its passes are made as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs them.

Before its other checks, it asks each question [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: miss's question]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) requires of it. It reads each file fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read. Before the plan's approval, it reads what the review that follows reads, as that review's record in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) cites its Work, and makes that review's judgments, as its section sets them, starting with the structure only when judging steps, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has the structure judged. When judging steps it also counts the constructs each step creates or updates, for whether each owes a Draft, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has them counted, and reports as a Finding each passage it finds written in a form that [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) does not give it. It records the evidence [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires for the point it reached.

At the apply, it judges whether the applied work delivers what the design set out to. For each goal, step Objective and Frame Outcome, it reads the applied work as it stands and records the places that deliver it, as [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has the record kept. Its context holds the building, so the outcome it answers for is the one it built for. It runs the construct checks of the skill writing the design on the applied text. What it leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left.

It reports each thing it finds as a Finding quoting its evidence, as the review that follows reports one ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)).

Each pass proving the fixes after a check runs over the scope [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) gives a pass. Its Reads hold that scope. Its traces and its differential tests run over it. The builder fixes each flaw and each harmful nit a pass finds whose fix [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the builder. The next pass runs over those fixes. Every other fix goes to the user, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a pass's finding settled. Its reading of each place a Miss of the phase names, and each other Builder Check required of it, stand.

Beside the judgments of the review that follows, the self-review makes the checks only the builder makes, each as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it, where that table requires it. In its first self-review of a major version, it records the reading of the Problem it made before it proposed that version's goals, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has that reading made. Once a round's change is made, it reads each place named by a Miss ([`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss)) the phase's record holds, this round's among them where the record holds its report. That miss shows what its reading lacked. It traces each mechanism as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it. For code, it runs the local environment's tasks, as [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments) sets. At drafting, it reads the reach of the wording the design retires, by its design script's `--show-reach`. In every reading of the applied work, each pass among them, it runs its design script's `--check-retired-wording` ([`specs/methodology/working-files/retired-phrase.md § Retired Phrase`](/specs/methodology/working-files/retired-phrase.md#retired-phrase)). It runs `--check-changed-files` then too, for any file changed that is none of the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).

It records each reading, search, trace and test in its report, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has it. The design script's `--check-settled-report` checks the report as often as the builder runs it. Its `--stamp-settled-report` validates the report by the script checks among those [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the builder's self-review]`](#check-roles) runs, stamping it once they pass, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has a report stamped. `--log-entry` then appends the self-review's entry, reading the stamp and checking the report no further. The builder takes in each report and refusal of these as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Over applied work, only after the semantic review and test-independent checks pass, the design script establishes current results for the affected tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), and the checks made with a run of them, as it validates the report of the self-review and of each pass proving the fixes. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) sets what a design's changes run. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/skills/authoring-a-skill.md#script-checks) sets what keeps the report from being stamped and where each run's result is written. The builder compares each changed skill entry point or shared implementation on inputs it picks. Tests, runner setup and fixtures carry no separate differential obligation. It takes the run's results in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records each differential test in the self-review, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: differential test]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it.

##### When the Self-Review Is Made

The builder makes its self-review ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) before what follows a change of its own. What it comes before is decided by its answers to the questions:
- **A round follows?** Whether a review round follows the change.
- **After the apply?** Whether the change is made after the apply begins.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A round follows?, After the apply?

| A round follows? | After the apply? | Made |
|---|---|---|
| true | - | before that round, the first adversarial round and the first post-apply round among them |
| false | false | before the validation |
| false | true | before the user's review |

#### What the User Says at the Apply

The builder takes in each thing the user says of the work as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has it taken in. At the apply, the builder tells apart each thing the user says, a steer, feedback on the applied result, direction or a decision about other work, by [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart), before acting on it. It then acts by that thing's route. Where the user's words ask for a route the canon does not have, it says so and names the canon's route before acting.

### A Handed-off Judgment

The builder hands work to a cold agent chiefly to keep its own context for its own work. The cold agent reads what the work needs. The builder takes back only what bears on the design. Research is its chief case. A file's summary is another. A judgment wanting a cold reading, one the text's own reader would make and not its author, is handed off for that reading too.

The builder hands a judgment off to a cold agent it briefs, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`](#check-roles) has the judgment made. The cold agent reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets, and only the items the builder names. It judges each item against what the builder names it with, its text at the baseline or the home it cites. It gives a verdict for each. Its brief holds what the text's own reader would have. The builder's brief for a judgment other than research also names the form template of its report. It cites [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) for the parts the cold agent writes and how it checks them. It states no part of the report's form. A question of what the text's author meant goes to its author, the user for what a specification decides, never to the cold agent. Research is among these judgments, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has it done. The cold agent writes its report in the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives it. Research's report is written from [`specs/methodology/working-files/checks-report/research-report-form-template.md`](/specs/methodology/working-files/checks-report/research-report-form-template.md). Any other judgment's report is written from [`specs/methodology/working-files/checks-report/judgment-report-form-template.md`](/specs/methodology/working-files/checks-report/judgment-report-form-template.md). It checks its part by the design script's `--check-handed-back` before handing it back, by the script checks among those [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`](#check-roles) runs. Whatever the report holds, the builder takes it in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder takes the report up, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has a report move from hand to hand.

A summary of a file or subdirectory, made for an `index.md` row at a design's apply as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has one made, is handed off with the brief [`specs/methodology/design-workflow/reviews-brief.md § A Summary Brief`](/specs/methodology/design-workflow/reviews-brief.md#a-summary-brief) holds. The cold agent returns the summary directly to the builder. The builder records the return under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). The summary requires no check report.

### The Adversarial Review

When the builder judges the work optimal, a cold agent reviews it, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](#check-roles) has the review made. The reviewer is never the builder. Re-reading your own work re-reads what you meant. It reviews as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)). It reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. The reviewer derives no solution of its own to the design's problem.

It reads the whole design. The decision at launch determines the reading, even if the design changes before hand-back. Until joint agreement, the reviewer judges the proposal, including the assessments and research on which its decisions rest. Any retained steps are history. Once the steps are drafted for the standing agreement, the reviewer judges them against that agreement. It reads the design's steering decisions as the record of how the user shaped it. It holds the design to its directives. It reads its agreements as how it came to be ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). For the proposal it reads the places the assessments identify. For steps it reads the files they reach, and the specs or code they rely on, the canon's or the application's, as they stand. While kept changes stand, it reads the files as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has them read.

For the proposal, trace each problem and directive to the goals and each goal through the cases, principles and outcomes. Check each promise in reverse against the goals and research. Report both a need left unanswered and a promise whose reach lacks support. Judge these decisions without assuming how a step might implement them. The same tests apply after adjustment. A material change to the grounds for a decision reopens it even where the wording stands. Confirming evidence leaves it settled.

For the steps, the reviewer judges the plan's structure first, by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks), [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks) and [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1), asked of every step Objective and Frame Outcome. A round any of them fails reports those findings alone and judges the design no further. Its reviewer writes in its report's Title the field Stopped At, holding `the structure`, as [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) has a round stopped at the structure marked. A plan whose parts do not hold together fails whatever the rest of its design says, so a round reading the design's whole reach would spend itself on a design that must change first.

After the structural checks, the reviewer tests the steps individually and together. It traces each agreed outcome through the cases it covers to the Objectives that deliver it. It tests each step against the agreement for commitments that exceed it. It confirms or denies too that their Objectives let the implemented design be validated as accomplished. It reads each step's Draft verbatim against the step's Objectives and the frame, for whether the means it works out reaches the outcomes they state. It marks a finding on a Draft as it marks every finding. It reports a Draft that omits part of its review unit, includes unrelated items or leaves the intended operation uncertain, naming its Place and the discrepancy, by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1).

For either reading the goals are the yardstick and the frame their context. It reads the steers as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) has the reviews read them. It judges the work available at that decision against the canon’s rules over the design’s own composition, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) holds every review to them. It looks hardest where the design decides. Defects concentrate there. It takes the design through the Design, Refactor, Refine process again, looking for Rube Goldberg machines and Potemkin villages ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It holds the change each step plans, and each round's change where it can read what that change replaced, to [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks) and [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks). It holds the plan as it stands to [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks). It holds each passage of the plan to [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2). It holds each fix made for a finding of a check, where it can read the finding, to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3). It holds each passage of the plan to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3). It holds the change each step plans, and each round's change, to [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4). It judges each goal's form, by [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks) and [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks), recording each judgment as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) requires. It challenges whether the goals reach what the problem needs. It judges each goal as the design's Out of Scope bounds it. So a goal with a stage handed on is judged delivered as far as the design's stage. A finding arguing that a goal misses it or reaches past it, or that the frame misses a place, is sorted as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) sorts it.

It judges every Scope case, Approach principle and Frame Outcome by [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks). It records each result under [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment). The judgment is grounded in the wording as read and the commitments the user made. It tests a restriction introduced to settle a finding on the same terms as one present from the start. It judges the links to goals, the Frame Outcomes against the steps when reviewing their delivery and these other parts against [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document):
- the Out of Scope, for naming no other working file;
- each item of the Out of Scope, for meeting its bar, by [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks);
- in a canon design, the Impact on the Application Specs, for holding what its row in [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has it hold.

It judges whether each citation in the design resolves to a heading in the files as the citation reads them. A Draft's Place and its Snippet read them in the files [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft) names for each. Every other part of the design reads them as the files stood before its apply, as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective) has a design cite them. It judges the places the steps' What names against the design's Scope. It judges the frame's Assessed Areas. It judges the design against each whose Impact holds `applies`. It judges the plan by [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks). It judges the plan's Problem and its frame by [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks). It reads each Draft by [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks). It judges each step by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1), counting the constructs the step creates or updates. It judges the form of each construct by the criteria [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) sets. It tests what the plan decides, and the constructs its Drafts hold, for these faults of form:
- data the plan decides a check is to read, with no check of it decided, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has every rule checked;
- a record type decided to hold more than one kind, as [`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form) has one hold one kind;
- a name the plan decides or keeps that says less than it holds, as [`specs/methodology/modeling-constructs.md § Defining Constructs § References and Names`](/specs/methodology/modeling-constructs.md#references-and-names) has a name say what it names.

It tests no construct the apply has yet to choose that no Draft holds. A steer bounding the design's size bounds what the design includes, never the form the canon gives what it keeps.

It researches nothing. It redoes no sweep. It assesses no area again. Where it holds that the frame misses a case, it raises a finding from its own reading, within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) gives it. It judges an implementation flaw by the frame and the canon.

It edits nothing. It groups its findings by the decision of the design each touches. It marks each finding a design flaw, an implementation flaw or a nit ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), to be settled as [`§ Design, Refactor, Refine § Converging, or Not`](#converging-or-not) has it. It weighs each finding before reporting it, as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) has it. Each finding quotes its evidence from the files as they stand. It names what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. It reports anything else it would want different as a review observation, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) has it. It writes its report in the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives a review's report, from [`specs/methodology/working-files/checks-report/review-report-form-template.md`](/specs/methodology/working-files/checks-report/review-report-form-template.md). It checks its part by the design script's `--check-handed-back` before handing it back, by the script checks among those [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](#check-roles) runs. The builder takes the report up, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has a report move from hand to hand.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder confirms each finding's quoted evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it. It settles an adversarial review's findings as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it.

#### A Passage the Change Leaves False

A passage outside the steps' bound that the change leaves false is the work's breach. Inside the frame, before the apply, the breach's fix is a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one. The fix brings the passage into the steps' bound, which [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) sets as the bound of the apply. Outside the frame, the passage takes the route that [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) gives a place outside the frame. Whether such a passage is the adversarial review's finding is decided by its answers to the questions:
- **Within the steps' bound?** Whether the passage lies within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).
- **Holds a decision the design plan does not make?** Whether the passage holds a decision that no part of the design plan makes. The parts are a goal, a case, a principle, a Frame Outcome and a step's Objective. A means the steps leave to the apply is no such decision, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has it. A decision serving a result that a goal or a case states, when no part makes that decision, is one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within the steps' bound?, Holds a decision the design plan does not make?

| Within the steps' bound? | Holds a decision the design plan does not make? | Its Finding |
|---|---|---|
| true | true | true |
| true | false | false |
| false | - | true |

#### A Settled Round

What follows a settled adversarial round, and whether the review converges at it, is decided by the following questions.
- **Finds a design flaw?** Whether the round finds a design flaw, as the user triages it.
- **Revises the decision?** Whether settlement changes the proposal, its grounds or the steps being judged.
- **Stopped at the structure?** Whether the round stopped at the structure, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has a round stop.
- **Only harmless nits or nothing?** Whether the round finds only nits the builder judges harmless, or nothing.

A structural stop leaves the reading incomplete. A design flaw requires another reading once the decision it challenges is settled. For a completed round, the decision before the user is agreement on the proposal during framing and approval of the plan after drafting. An unresolved gap in the proposal prevents agreement. A further round offered to the user concerns the same decision.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Finds a design flaw?, Revises the decision?, Stopped at the structure?, Only harmless nits or nothing?

| Finds a design flaw? | Revises the decision? | Stopped at the structure? | Only harmless nits or nothing? | Follows | Another Round Offered | Converges |
|---|---|---|---|---|---|---|
| - | true | - | - | another round on the revised decision, starting with the proposal if its basis changed | false | false |
| true | false | - | - | another round | false | false |
| false | false | true | - | another round, which reviews its fixes | false | false |
| false | false | false | true | the user, for the decision in hand | true | true |
| false | false | false | false | the user, for the decision in hand | true | false |

#### The Plan's Approval

The user's approval of the plan ends the review too. The user may approve the plan wherever one stands, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) has a plan stand: in any state of the work, before any round or during one, the step back among them. The state in hand finishes its own work. The design then goes on to its validation as that section routes it. Where no plan stands, nothing can be approved. The builder says so to a user who asks. A round still running or being settled has each of its findings settled, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has a check settled whatever moves the work on. The approval is logged as a `plan-approval` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). Once its entry is stamped, the design is approved. The approval authorizes the apply's writing, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has it. It is applied where the user approved it with apply, once the apply may begin ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through)). With the user's go-ahead, the plan is then applied, in the order [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) gives.

##### A Change Once the Review Ends

A revision cancels approval of the work it changes. A send-back follows [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design). For a change to a decision after review, the earliest affected decision sets the next reading.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reaches the goals or the frame?

| Reaches the goals or the frame? | Next reading |
|---|---|
| true | the revised proposal, followed after agreement by the steps |
| false | the revised steps against the standing agreement |

### The Post-Apply Review

Once the builder has written the plan's text or code, a cold agent reviews it as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)), as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](#check-roles) has the review made. It reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. It asks whether the applied work delivers what its frozen plan set out to, in the areas the design changed, read as they stand, and not only whether the applied text carries out the plan's words.

It reads the design first, before the applied work, all of it but its steps' means. It skips each step’s Draft under [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft). It reads a step's What for the places it names. It reads a step's Why only to place a finding. So it holds what the design set out to deliver and what it left out, its goals, its frame, its Objectives and its Out of Scope among them, before it reads what was written. It then reads, as they stand:
- the reach [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out) gives from each section the apply wrote in, or each unit in code or a script;
- each place a step's What names, whether or not the apply changed it.

The apply's changes, read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has a design's changes read, show it where the changes lie, across every apply and each fix made in place. They bound none of its reading. For a Refactor and Refine cycle, it reads the files at the cycle's baseline too.

It judges, in order:
- whether, in what it reads, each step's Objectives hold, the standing Objective ([`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)) among them;
- whether the applied work changes nothing but the design's changes;
- whether each Frame Outcome holds, by [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1);
- whether the applied whole delivers the design goals, each judged as the design's Out of Scope bounds it, so a goal with a stage handed on is delivered as far as the design's stage;
- whether each mechanism [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has the builder trace holds when the review traces it again, cold, as that section has each traced and each path judged. It reports as a finding, quoting the path, each path that breaks a rule of its construct, a Frame Outcome or a goal;
- whether each fix made for a finding of the applied work, in a file of a scope the check's record reads, holds to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3).

What it leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left. It reads the work cold, and not the self-review's record of where the work delivers each outcome. Each judgment asks what the applied work delivers, not whether its text agrees with the design plan's words. A decision of the design plan whose outcome fails is a finding, even where the applied text carries out its step as written. The finding is placed as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) places it. The review judges no goal or frame decision for whether it was the right one. Every round makes every judgment. No judgment stops at a failed outcome.

Its criteria are the applied changes against each step's Objectives, the Frame Outcomes, the design goals, the design frame, the specs, and the canon's rules its record's Runs lists, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) holds every review to them. It runs the script checks by the `--check-work` of the skill writing the design, the construct checks among them. It reads a change that a `direct-edit` entry logs as the builder's writing. It reads a change in a `user-edit` entry's places as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has it read.

It marks each finding as the adversarial review marks its own, quoting its evidence and naming what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. It places each finding as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. It weighs each finding as the adversarial review weighs its own. It reports anything else it would want different as a review observation, as the adversarial review does. It writes its report, and checks its part, as the adversarial review does, by the script checks among those [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](#check-roles) runs.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder settles each round as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it. Each finding lies where [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) places it. A finding that an outcome fails, where the self-review's record claimed the applied work delivers it, shows a miss of the builder's: its Cause's Misses name that record, as [`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss) has a miss recorded. A finding lying in the design plan goes to the user, and the user's triage sends the design back. A finding outside the steps' bound is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it. So is a finding on text whose migration the frame hands on. What follows the round's settling is [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)'s: its fixes, the passes proving them, the user's review of the applied result and where the work goes.

#### Placing a Finding

A finding over applied work lies in the design plan or in the applied work, or is handed on. [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places the finding by the kind of its fix. [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells that kind. [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) names the values a finding's place takes.

### An Audit

An audit is a run of its skill, [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs)'s, or for code [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s, made as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](#check-roles) has it. An audit's criteria are the complete specs, by the rules the audit is instructed to check. An audit reports each finding as its skill reports one, and anything else it would want different as a review observation. The audit role's Runs lists the checks of both skills. For a Script Check in that list, Carried Out By identifies the audit skill that runs it ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)).

An audit is targeted or full, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines each. A targeted audit runs in a design's apply and reads the design's change from the diff. An audit of the specs, targeted or full, runs over the sub-scopes it is given, and what it reads over them is as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) sets it. What a run's change is read against is as [`§ Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](#what-a-runs-change-is-read-against) has it.

A fix made anywhere after a run is in the next run's change. What a run lists from its change is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has it. A check comparing a unit with the text it replaced reads that text from the change itself, so the run is given no design.

A unit the apply rewrote is, in the specs, each section whose own text the apply changed since the last commit, its fixes included. In code it is each unit the apply changed. A targeted run reports a breach it meets as its answers to the questions decide:
- **An audit of the specs?** Whether the run is of the audit of the specs, and not of the code audit.
- **Caused by the apply?** Whether the apply caused the breach, wherever the breach stands.
- **In a unit the apply rewrote?** Whether the breach stands in a unit the apply rewrote, whichever run meets it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit of the specs?, Caused by the apply?, In a unit the apply rewrote? \
**Annotations:** Why

| An audit of the specs? | Caused by the apply? | In a unit the apply rewrote? | Reported as | Why |
|---|---|---|---|---|
| true | - | - | a finding | a reader of an audit of the specs judges the unit it is handed and is given no change to tell an older breach by, so the builder's triage tells whose each finding is |
| false | true | - | a finding | |
| false | false | true | a finding | |
| false | false | false | a review observation | |

What the commit rests on is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) credits each audit. For the audit of the specs, that is the answers, whichever run gave them, targeted or full. So a design a full audit of the specs read is asked only for what that audit did not answer. An audit of the specs handed back with judgments unanswered counts toward the commit only once the user accepts it, as [`§ Design, Refactor, Refine § An Audit § An Unfinished Audit`](#an-unfinished-audit) has the choice.

An audit's effort is as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) sets it. What its script's checks run over is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has a script check read.

Run by the user, an audit's report is the user's to read. Run by the builder in a design's apply, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs it, its report is the builder's. The builder knows what it changed and why. It takes the report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder confirms each finding's quoted evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a round's confirmed. It reads each finding against the diff of the files the apply altered, as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has a finding read. It triages each finding as caused by the design or not, by what the design wrote and what it left as it stood. It sifts each review observation the run's report holds apart from its findings, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has one sifted. It never triages one as caused or not. It marks each finding the design caused as the post-apply review marks its own, a design flaw, an implementation flaw or a nit. It places each as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. Each finding is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it.

An audit of the specs is run as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has it, and its script writes its report. The code audit's auditor places its report, validates it and returns it as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`](/specs/methodology/working-files/check-evidence.md#audit-hand-back) has a report handed back.

#### What a Run's Change Is Read Against

A targeted run's change is read against what its answers to the questions decide:
- **An audit of the specs?** Whether the run is of the audit of the specs, and not of the code audit.
- **First targeted run?** Whether the run is the design's first targeted run of its audit.
- **Under version control?** Whether the project's files are kept under version control.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit of the specs?, First targeted run?, Under version control? \
**Why:** An audit of the specs keeps an answer to each judgment. So every targeted run of it lists the design's whole change, its readers are handed only what is owed an answer, and the commit reads the same list. The code audit keeps no such answer, so each of its runs reads only what changed since the files the run before it read, and its runs join without a gap or an overlap.

| An audit of the specs? | First targeted run? | Under version control? | Change read against |
|---|---|---|---|
| true | - | true | the last commit |
| true | - | false | the copy of the files under review the design script keeps as the design enters applying |
| false | true | true | the last commit |
| false | true | false | the copy of the files under review the design script keeps as the design enters applying |
| false | false | - | the copy of the files the design's last targeted run of the code audit read, which that run kept beside its evidence |

#### Audit Outcome

The builder takes the audit's response in under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). The entry it records for each request, at once and under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry), is decided by its answers to the questions:
- **Handed back?** Has the report been handed back, by the code audit's auditor confirming it or by the script of an audit of the specs writing it?
- **Stopped?** Has a stop before hand-back been confirmed, including cancellation before dispatch?
- **Failed?** Has preparation or execution ended without a usable report?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Handed back?, Stopped?, Failed? \
**Why:** A stop can leave no usable report. Distinguishing it from failure preserves the caller's decision to stop.

| Handed back? | Stopped? | Failed? | Entry |
|---|---|---|---|
| true | - | - | `audit-completed` |
| false | true | - | `audit-interrupted` |
| false | false | true | `audit-failed` |
| false | false | false | none, await confirmation |

#### An Unfinished Audit

An audit of the specs handed back with judgments unanswered is the user's to weigh. Before anything else is done with the audit's report, the builder shows the user the unanswered judgments the report names. Each judgment is shown with its check, its unit and why no answer passed. The user chooses what follows:

**Reference Key:** Choice \
**Required:** What Follows

| Choice | What Follows |
|---|---|
| `accept` | the audit counts as run. Its unanswered judgments stay named in its report, and the builder settles its findings |
| `answer the rest` | another run of the audit, which owes its readers what [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an audit owe |
| `start again` | another run of the audit from the start, which takes the kept answers as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has such a run take them |

In a design's apply, the builder takes the user's choice in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records the choice in an `audit-unfinished-call` entry as the user gives it, under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). What a choice to run again does to the handed-back run is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) has it. While the autopilot is enabled the choice stays the user's, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call it leaves stop the work. An audit run outside a design hands its report to the user, who makes the same choice, and no entry records it.

### Converging, or Not

A hard problem can take many review rounds. The runs count them, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has each run counted. A finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps, whether an adversarial review's, a post-apply review's or an audit's, is a design flaw, an implementation flaw or a nit. A flaw is always named a design flaw or an implementation flaw. When the adversarial review converges is set by [`§ Design, Refactor, Refine § The Adversarial Review § A Settled Round`](#a-settled-round). What follows a check after the apply is set by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). Whose call each verdict is, [`§ Design, Refactor, Refine § Who Decides`](#who-decides) says. A flaw is settled where its round's ending sends its findings, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it, by the round's change where the round makes one, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh by the Goals`](#weigh-by-the-goals) has it. A round's settling ends as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it end. The round's change and its proof follow, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### A Design Flaw

Examples of a design flaw ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) include a goal that misses what the problem needs or reaches past it, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) has it sorted, a goal failing its form ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)), and a place outside the frame that that section makes a flaw in the frame. The approach must reach each goal. Its Frame Outcomes must judge them. See example [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw § Example of selecting a measure that misses the goal`](#example-of-selecting-a-measure-that-misses-the-goal).

A finding its writer marks a design flaw, whoever wrote it, holds that mark only until the builder confirms it, since its writer read within a check's narrow scope. The builder takes the finding in first, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. Before settling it, the builder distills the finding's issue in logical terms: the thing the issue is about, each condition it holds, named as the canon names that condition, and the outcome in question. It hands research chosen from that distillation to cold agents, the finding its cause, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has that research handed off, so the canon, and the application specs governing the design, are searched afresh for a rule already settling the case. A search stated in the canon's own names finds the rule settling a case where one stated loosely misses it, and the builder has no recall of the canon to make up for the miss. The builder then confirms the finding's verdict from the cold agents' assessments, no cold agent making the call, by where the finding's fault lies, as the glossary places the fault of each flaw:
- `the goals or the frame`, a frame misreading a rule of the canon, or of the application specs governing the design, that already settles the case among them;
- `the steps or the applied work`, the steps or the text or code written at the apply, a step breaking such a rule among them;
- `nowhere`, where nothing is at fault, the finding misreading a rule the design already holds among them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Where the fault lies \
**Input Values:**
  - Where the fault lies: "the goals or the frame", "the steps or the applied work", "nowhere"

| Where the fault lies | Confirmed Verdict |
|---|---|
| "the goals or the frame" | a design flaw |
| "the steps or the applied work" | an implementation flaw |
| "nowhere" | dropped |

[`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) sorts the finding by its confirmed verdict. The builder brings each confirmed design flaw to the user after the round, with its recommended change to the frame, to its Scope, its Approach or its Frame Outcomes, or to a goal where [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has a goal changed. Where the flaw is a problem the design did not cause, standing on its path, the change it recommends is the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends. The change it recommends reaches the goals, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) holds every recommendation to the goals. The user triages each confirmed design flaw, whoever uncovered it, the one writing the text or one reviewing it, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it. A finding confirmed other than a design flaw is never brought to the user as a design flaw.

##### Example of selecting a measure that misses the goal

###### Example Introductions

**Records:**
  - **Name:** selecting-a-measure-that-misses-the-goal \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Choose a Frame Outcome that can distinguish success on its goal. \
    **Warning Sign:** The count can increase even while every newcomer picks the wrong case. \
    **Consequence:** A design that misses its goal can pass its own measure.

###### Specimen

The goal requires newcomers to choose the correct case. The outcome counts only the number of case files.

#### An Implementation Flaw

An implementation flaw ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) can be of any seriousness. Judge implementation against the agreed scope, the governing rules and the files it must keep in sync. See example [`§ Design, Refactor, Refine § Converging, or Not § An Implementation Flaw § Example of omitting an agreed case from the steps`](#example-of-omitting-an-agreed-case-from-the-steps). A wording rule's breach is a nit, as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it. It is marked an implementation flaw only as that section has a nit marked one. So no wording rule's breach is a flaw by itself. Where a round follows, the reviewer's next round checks the fix of an implementation flaw settled before the approval. Otherwise the post-apply review checks it. An implementation flaw found before the approval, by the post-apply review or by an audit, is settled by the check finding it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Found By

| Found By | Settled |
|---|---|
| a check before the approval | as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has a round settled |
| the post-apply review | as [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review) has it |
| an audit | as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it |

##### Example of omitting an agreed case from the steps

###### Example Introductions

**Records:**
  - **Name:** omitting-an-agreed-case-from-the-steps \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Carry each case in the approved scope into a step that handles it. \
    **Warning Sign:** The case is agreed and has no implementing step. \
    **Consequence:** The applied change omits promised behavior.

###### Specimen

The scope includes cancelled orders. The steps process only completed orders.

#### A Nit

A finding that the work breaks a wording rule is a nit, each as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines it, wherever the passage still holds its one intended meaning, before the apply and after it, whichever check finds it and however its writer marked it. Breaking a wording rule is never by itself the harm of contradicting the canon that [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) names. Where a reader can read the passage another way, the contradiction that other reading states is the finding's harm. The finding is then marked a flaw.

A nit is feedback, taken in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the builder judges it. Whether a nit is harmful is the builder's judgment, made alike before the apply and after it, whichever check found the nit, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. Where the builder judges a nit harmful, it marks it an implementation flaw. A nit is harmful where leaving it would harm the applied files or what is built from them. Only a nit it judges harmful is so marked. A harmless nit is like lint on a moving blanket protecting an item in transit. The lint will not harm the item. Lint on the sterile cloth that holds a surgeon's scalpels is different, because it is not healthy for the patient. A harmless nit counts in no run. It sends the work through no further cycle.

The check's report records each nit left as a Settlement whose Verdict is nit, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) declares it. A nit fixed after the apply takes the kind of fix that [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells it. In every check, the builder first judges each nit, as this section has it judged. A check's nits are then settled by its answers to the questions:
- **A flaw in the check?** Whether the check found a design flaw or an implementation flaw, a nit the builder judged harmful among them.
- **After the apply?** True where the check runs over the applied work, and false where it is an adversarial round.
- **Makes its own change?** Whether the round makes a change of its own, as the ending its report states. It makes none where a set of steers ends it, or where the plan's approval, a design reassessment or a run's length decides what follows it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A flaw in the check?, After the apply?, Makes its own change?

| A flaw in the check? | After the apply? | Makes its own change? | Its Nits |
|---|---|---|---|
| true | false | true | fixed in the change the round makes |
| true | false | false | carried with the round's findings to what decides its next change |
| true | true | - | fixed in proving the fixes, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has them made |
| false | false | - | left |
| false | true | - | fixed or left to stand, as the user chooses |

#### The Runs

The builder counts each run apart. Each count a run holds is read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. It counts a round's design flaws by the user's triage. The runs of flaws count every adversarial round by the flaws it found, whatever ended it. A round run to its settling counts. So do a round a set of steers ends, a round the plan's approval ends, and a round cut short once its report is handed back. Each round counts by the design flaws and the implementation flaws its report holds. A finding the user judges wrong counts toward no run, as [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) has a finding set aside counted. The flaws of a report cut short still count, though the report binds nothing. A round stopped before it hands anything back has found nothing yet. So it counts toward no run. Nor does it set one back, the runs standing as they were. The entry of the set or of the step back records the stop. Only a round finding no flaw of a run's kind sets that run back. So a run of flaws carries across a send-back, whether the send-back goes to framing or to drafting. Each run's length is weighed wherever a round's settling ends, a round a set ends among them. Ending a round sets back no run, so a round a set ends can complete one. The run of send-backs and the run of passes are the only runs counting an apply's cycles. Each run's length is a Fact of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts), its Initial Value:

**Reference Key:** Run \
**Required:** Counts, Length, At Its Length

| Run | Counts | Length | At Its Length |
|---|---|---|---|
| the run of design flaws | adversarial rounds in a row that each found a design flaw | `design flaw run length` | the design is not converging, its goals or frame wrong past what its rounds can mend |
| the run of implementation flaws | adversarial rounds in a row that each found an implementation flaw | `implementation flaw run length` | the design's steps are not converging |
| the run of send-backs | applies in a row that each ended with the design sent back, whichever part of the design the send-back's findings reach | `send-back run length` | the plan is not converging on what can be applied |
| the run of passes | passes of the builder's self-review in a row after the apply that each found a flaw or a harmful nit | `pass run length` | the fixes are not converging, and the design plan rather than the applied work may be wrong |

##### A Run at Its Length

Where a run brings the step back, the builder makes no further fix inside the design's goals and frame. The builder takes in the findings that completed the run as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. Only a run that brings the step back cuts its last round short. The builder triages that round and records the cut, as its report states at its triage ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). That round makes no change. Its findings go where that section sends them. A run of send-backs leaves no round to cut short. The step back takes the plan as the send-back left it. Accepting the last pass's fixes is among the choices [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) gives. Perfect work is rarely reached at a cost worth paying. What follows a run reaching its length is decided by its answers to the questions:
- **The run.** Which run reaches its length: a run of flaws, the run of send-backs or the run of passes.
- **Blocked?** Whether a dependency limits work under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what).
- **Approval ended the round?** Whether the plan's approval ended the round completing the run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The run, Blocked?, Approval ended the round? \
**Annotations:** Why

| The run | Blocked? | Approval ended the round? | Follows | Why |
|---|---|---|---|---|
| a run of flaws | true | - | settle the round and continue framing until agreement, or wait where agreement stands | a dependency permits proposal review and prevents a step back |
| a run of flaws | false | false | the step back | |
| a run of flaws | false | true | no step back | the approval is the user's call the step back would ask for |
| the run of send-backs | - | - | the step back | |
| the run of passes | - | - | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | |

##### Where a Design Steps Back

The step back ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is reached by a run of flaws or of send-backs reaching its length, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](#a-run-at-its-length) has it. It is reached too by the user's word, given while the design is in-progress, approved or applying. The user gives that word directly, or as the choice to step back after passes that did not converge. The step back is recorded by its `step-back` entry, appended as it is reached, whatever the user then decides there ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)).

The builder takes in the findings or the user's word that brought it to the step back as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. At the step back, the work still open is stopped or continued on the user's call, as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has work at a set's close stopped or continued. The builder's recommendation on that work follows its recommendation for the step back. Where it recommends a design reassessment, it recommends stopping the work. The earlier reports then bind nothing. Where it recommends the plan's approval, it recommends continuing the work. Where a run reaching its length brings the step back, a check still running is cut short. A check stopped or cut short has its findings settled and its entry appended where it handed back a report, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has a check settled. Its report states how it ended. Its findings go where [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sends them.

The builder brings the user its recommendation for the step back. The recommendation serves the goals as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has every recommendation serve them. When a run of design flaws reaches its limit, even alongside another run, the default recommendation is design reassessment with a different approach. Name the assumption or decision to change and explain why that change should break the pattern. Include the change to the frame, or to a goal where [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has a goal changed. The builder also brings its case for why the work should then converge. The step back sets back the runs of what it is reached from, the runs of flaws of the adversarial rounds or the run of send-backs, whatever the user decides there, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) has each run set back. The builder offers reassessment or abandonment. It offers or recommends approval only after both readings of the current steps. The user's own right to approve a standing plan follows [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval). A set of steers given there is none of these. It is acted on as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set acted on in any state. The decisions:
- **A design reassessment: a rescope, a split or a different approach.** It revises the design's bounds. It never goes on inside them. It is made in two parts, the diagnosis, then the rebuild. The diagnosis collects the design's flaw set. The set holds every finding a Settlement of the design's checks keeps as a design flaw or an implementation flaw, a nit marked harmful among them, across every kind of check and every major version. The findings of a report cut short are among them. A finding set aside is not. The diagnosis judges whether each flaw still applies to the design as the step back left it. Where a later change fixed a flaw, it judges why the flaw no longer applies. It reads every flaw of the set together for their root causes, a flaw a later change fixed among them. A fix that removed a flaw can leave its cause. It examines the bounds of the frame's Scope and of the research. It examines the assumptions of the frame and of the Approach. It examines whether repeated fixes addressed symptoms. For an apparent conflict between steps and frame, it tests what the user would lose under a different means, a restriction inherited from an earlier fix among them. It asks why each earlier diagnosis failed to settle the cause. The diagnosis is recorded as [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis) has it. Its `design-reassessment` entry names it, starting a major version of the design ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)) before the rebuild's goals are agreed. The rebuild makes the design afresh from its Problem and its Source, as if a new design were spawned with what the old one learned. It answers to the design's steers as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) has a design reassessment answer to them. The builder drafts the goals and checks them against the Problem and the Source before the user agrees to them. The rebuilt frame admits earlier research against them. It sends uncovered questions to research, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has a major version researched. The builder states the frame and checks it the same way before the user agrees to it. The steps follow. The builder's self-review before the rebuilt design's first adversarial round records what in the rebuilt design answers each root cause and each flaw, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: diagnosis answered]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded. Every change made to that point is open to removal or adjustment. Its uncommitted changes are kept as a send-back keeps them ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)), as the draft the rebuilt plan's apply revises or removes. Its lines of fixes and its runs count afresh, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](#a-findings-order) orders a finding landing on an earlier major version's change. It changes nothing in a design naming it, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a named design made afresh.
- **The plan's approval.** It approves the plan as it stands. It takes the design straight to its validation, as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has an approval given. The round completing a run has made no change.
- **Abandoning.** It ends the design.

A design reassessment is made too where a design's foundation has changed. It takes no step back and no diagnosis. No flaw of the design caused it. A design whose goals are agreed takes one as it is freed from a name of a finished or gone design, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has a design freed. Its `design-reassessment` entry states that cause. The user chooses nothing there. No flaw set is collected. Each check of the design whose settling has not ended is cut short, on no call of the user's, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. Its rebuild is the one this section gives a design reassessment chosen at the step back, with no diagnosis to answer.

Where a design reaching the step back steps back is decided by its answers to the questions:
- **Names an unfinished design?** Whether the design's Depends On Designs names a design not yet finished, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has one block it.
- **Status.** The design's Status.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Names an unfinished design?, Status \
**Input Values:**
  - Status: "in-progress", "approved", "applying"

| Names an unfinished design? | Status | Steps Back |
|---|---|---|
| true | - | nowhere, held to its frame as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design held |
| false | "in-progress" | where it stands |
| false | "approved", "applying" | after going back to in-progress, by the route [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) gives the user's word |

##### A Check Continued at the Step Back

A check the user continues at the step back neither holds up the user's act nor is settled before it. The user's act moves the design on at once. As the check hands back, the builder takes its report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The check is then settled in whatever state the design is in. Under a design reassessment, the plan's approval or a set of steers, what becomes of it is decided by the user's act:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The user's act

| The user's act | The Check |
|---|---|
| a design reassessment | cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| the plan's approval | its round ended, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| a set of steers | taken as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set take a running check |

### Each Review's Model and Effort

The adversarial review, the post-apply review and an audit in the apply each run on a model and at a reasoning effort ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The user chooses the model and the effort as two separate choices. The user makes both once for a design, before the design's first adversarial review. Where the user's approval ends the review before any round, the user makes them before the design's post-apply review instead. The choices are kept for each later review and audit until the user changes them. The effort is light, medium or high. By default, a review runs on the model the agent runs on, at the effort the design's Scope gives the review's phase, before the apply or after it ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). The user chooses the effort as that default or as one level for every review. A model other than the agent's own can see past a blind spot that a reviewer on the same model would share. A higher effort costs more. Neither changes what a review or an audit reads, nor a review's brief. Both settings are applied as [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort) has them. The review's entry in the design's log identifies the model and effort supplied at launch or managed by the agent, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it.

### Direct Edits

Outside a design's apply, a small tactical fix ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), narrow in scope and low in risk, may skip this process and be applied directly, once the user approves it, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. Anything larger or riskier goes through the process.

A direct edit changing one of a script's files runs the script's tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) before the user approves it. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) names a script's files and sets what a change holding one runs, the checks made with a run among it. The builder runs the design script's `--check-tests` over the files the edit changes. It takes in what the run gives as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It shows the user all that run gave with the edit. So no change to one of a script's files is approved with its tests unrun.

In a design's apply, a tactical fix settling a finding or carrying out the user's feedback is made and approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has it. An edit made in a design's apply outside the steps' bound is one of the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). So the tests run as the self-review's report is validated hold it too, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has that run made. It is logged as a `direct-edit` entry naming its places, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it.

### A New Branch

The builder proposes a new branch's name and what the branch starts from. The branch is created only once the user approves it. The split of work across branches is the user's to settle, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it. How work is split across branches decides how the work is reviewed and merged.

### Who Decides

A call the canon gives the user stays the user's, and is settled as its home sets. The user's calls include:
- a design flaw, once the builder has confirmed it one, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed and triaged;
- the triage of a kept observation, whenever the user chooses, or never, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it recorded;
- the fix of a finding that [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the user, before the apply and after it, a tertiary finding's fix and an unjustified finding's among them;
- a finding the builder cannot settle within the goals and the frame, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has it brought;
- a directive a round's change presses on, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it decided;
- a post-apply review's finding lying in the design plan, as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) places one;
- how a post-apply review's finding outside the steps' bound or handed on, and a self-review's finding left unfixed, are settled, each as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles an audit's finding;
- how each audit finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps is settled, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it;
- the design goals and the design frame, agreed to as they stand after each adjustment, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them, each answer a steer;
- each item of a design's Out of Scope, as it is written, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item brought, an area whose Impact holds `changes` left out among them, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has that call brought;
- the route of each problem a design turns up that it did not cause, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a route recommended, one a check reports as a review observation decided as the user triages its kept observation ([`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts));
- a direct edit, as [`§ Design, Refactor, Refine § Direct Edits`](#direct-edits) has one made;
- a new branch, as [`§ Design, Refactor, Refine § A New Branch`](#a-new-branch) has one made;
- the model and the effort each review runs on, as [`§ Design, Refactor, Refine § Each Review's Model and Effort`](#each-reviews-model-and-effort) has them chosen;
- the plan's approval, as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has it given;
- the approval of the applied result, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: user reviewing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given;
- whether to archive each brief a completed design cites, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) sets out;
- whether a harmless nit found after the apply is fixed or left to stand, as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it settled;
- a construct's close call, where the choice under [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) leaves either form arguable;
- the choice after passes that did not converge, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made;
- the step back, asked for while the design is in-progress, approved or applying, and what the user decides there, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has the step back reached and decided;
- the close of a set of steers, and whether the work still open at its close, or at the step back, is stopped or continued, as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has the calls made;
- the audit to run, the targeted audit, a full audit or both, and in the same call the sub-scopes an audit of the specs runs over, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the call brought;
- whether a canon design researches the application, as [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) has the choice made;
- the choice of another audit or the commit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made;
- what follows an audit of the specs handed back with judgments unanswered, as [`§ Design, Refactor, Refine § An Audit § An Unfinished Audit`](#an-unfinished-audit) has the choice brought;
- the bypass of an audit, given on the user's own word for each audit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given. The builder never brings it, as an option or as a refusal's way on, as it never brings an end to a plan's adversarial review.

While the autopilot ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is enabled on a design, each call this section gives the user is answered as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has it answered. A call stops the work for the user only where that table gives it no action or its action cannot be taken within the goals and the frame, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has it.

Every other call is the builder's, made on its own recommendation. Among them are:
- the fix of a finding that [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the builder, before the apply and after it;
- whether a nit is harmful, before the apply and after it, as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it judged;
- the sift of each review observation, an audit's and one the builder notices outside a check among them, keeping in the design each the user should be made aware of, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) and [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) have it made;
- the revision of what an agreement decided, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it made;
- where an area goes that the user's calls leave to it.

No cold agent makes a call. A review reports what it finds, and a Read Assessment places no area, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has it.

The builder asks a call of the user's that blocks the next step when the call arises. The calls that block nothing wait. They go to the user all together with that blocking call. A kept observation's triage is no such call. It is never asked, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it. Each goes with the builder's recommendation and the reason for it. The user then answers in a word and weighs the reason, not only the word. So does every other set of options the builder brings the user. Every recommendation the builder brings the user serves the goals the user chose. That holds on a call at any state, a construct's close call and the step back among those calls. Each recommendation answers to the design's directives, never to an earlier agreement ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). Where the canon's default way of settling a call would not reach those goals, the recommendation departs from it. The round's settlement, or the audit's triage, records the user's answer to each call the builder brought. The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

#### A Recommendation Changing a Goal

Whether a recommendation may change a goal is decided by its answers to the questions:
- **Goal misses the problem?** Whether the problem shows the goal to miss what it needs or reach past it.
- **Goal fails its form?** Whether the goal fails its form ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)).
- **Takes in a problem on the path?** Whether the recommendation widens the goals to take in a problem on the design's path, as [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends.

A recommendation changing a goal says which.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Goal misses the problem?, Goal fails its form?, Takes in a problem on the path?

| Goal misses the problem? | Goal fails its form? | Takes in a problem on the path? | The Recommendation |
|---|---|---|---|
| true | - | - | may change the goal |
| false | true | - | may change the goal |
| false | false | true | may change the goals |
| false | false | false | changes no goal |

#### A Set of Steers

The steers the user gives are gathered into a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), a single steer a set of one. The builder records each steer as it is given ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)). It takes each steer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It asks whether more feedback is coming before acting on any. It weighs the set's steers together. It asks its clarifying questions of the set as a whole, each answer joining the set. The set closes only once the user's word that no more feedback is coming at that time leaves the builder no question open. Acting on each steer alone would rebuild the design, and cost a round, once for each.

The highest part the Changes of the set's steers name, read as [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) orders the parts, decides once whether the set ends a round. It decides too which part the design is rebuilt from. A set changing the goals or the frame ends the round, running or being settled. A set changing the steps, an Out of Scope item or nothing joins the round's settling. Its change is made with the round's. A round a set ends is settled as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has one settled. It still counts in the runs by the flaws it found ([`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs)).

At the set's close, the builder brings the user each researcher and reviewer still working, and each round handed back whose settling has not ended, with its recommendation, judged from the work's brief against what the set changes:
- **Stop it.** Recommended where the set changes what it judges against for most of what it reads, or remakes most of what it reads.
- **Continue it.** Recommended where its work still stands for the design rebuilt from the set, the recommendation stating what the rebuild then waits on.

The research the set needs is handed off once the set closes, at a version that carries the set. The design is rebuilt once the set closes and the work continued is handed back. In the apply too, a check is stopped at a set's close only on the user's call. The set's close, not each steer, decides a send-back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). So no check is cut short unasked, but for a design freed for a changed foundation. Its builder stops each researcher and reviewer still working as it frees the design, on no call of the user's, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has that design reassessment cut short every check whose settling has not ended.

##### Work at a Set's Close

Stopping a check is cutting it short. The report of a check stopped after it handed back findings states that it was cut short at the set's close. Such a report binds nothing, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. The set's entry records the call to stop work that handed nothing back. Work stopped before it handed anything back has its brief handed again where the rebuild needs it. Each researcher's and reviewer's entry at a set's close is decided by its answers to the questions:
- **Stopped?** Whether the user stopped the work, rather than continued it.
- **Handed anything back?** Whether the work handed anything back before the set closed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stopped?, Handed anything back?

| Stopped? | Handed anything back? | Its Entry |
|---|---|---|
| true | true | appended once its findings are settled |
| true | false | none of its own |
| false | - | appended as its settling ends, at the version its work read, wherever that falls against the set's entry |

### What the User Is Shown

The builder shows the user each thing the user approves with its summary. So what the user sees rests on no builder's choice. Each count a summary shows is shown as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. Each approval's summary shows every item this section's table gives it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** The Approval Of \
**Input Values:**
  - The Approval Of: "the plan", "the applied result", "the settled audit or the audits bypassed"

**Why:** One item is shown at more than one approval. Written Unique, each approval's row would list every item it shows in one cell.

| The Approval Of | Shown |
|---|---|
| "the plan" | what changed since the user last saw it, and why |
| "the plan" | whether each change came from the builder's self-review or from a review |
| "the plan" | whether its last round stopped at the structure |
| "the plan", "the applied result" | the findings each reviewer dropped, with the reviewer's reasons |
| "the plan", "the applied result", "the settled audit or the audits bypassed" | how each finding was settled. For each design or step fix, use the worked case in [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: worked case]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) to explain to the user what the original decision got wrong, what changed and why the revision resolves the cause. Explain a shared fix once for all its findings |
| "the applied result" | what the applied work does |
| "the applied result" | each round's counts by mark |
| "the applied result" | the checks the builder ran |
| "the settled audit or the audits bypassed" | what the audit found |
| "the settled audit or the audits bypassed" | each judgment left unanswered by an audit the user accepted |
| "the settled audit or the audits bypassed" | each audit the user bypassed |
| "the applied result", "the settled audit or the audits bypassed" | the passes run since the last post-apply review or audit, whatever sent the work to them |
| "the applied result", "the settled audit or the audits bypassed" | each finding those passes left unresolved |

An approval the autopilot gives is shown with its summary all the same, at the autopilot's end, as [`specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`](/specs/methodology/autopilot.md#what-the-user-is-shown-at-the-end) has it shown.

### Who Checks What and Why

A design and its work go through the checks [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) records, in the form [`§ Design, Refactor, Refine § Who Checks What and Why § Check Role`](#check-role) declares. When the builder first checks its writing and who reads it again is [`§ Design, Refactor, Refine § Who Checks What and Why § A Check Is Feedback`](#a-check-is-feedback)'s to say. The scope each runs over is [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over)'s. Whose a finding is, is [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is)'s. What any review reads is bounded by [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads).

#### A Check Is Feedback

As the builder writes a design, it checks the form of each part as soon as that part is present. Full validation checks the saved design again. [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest) governs when a writer receives feedback. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) says what each kind of check gives the work. The builder takes each check's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

The builder's self-review and the post-apply review each check the reach of the work. The audit reads what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) gives it. The builder triages the audit's findings against the design's changes and follows [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) to fix and prove a defect or send the design back.

#### The Scope a Check Runs Over

The candidates standing in a semantic check's reach guide its reading. They never bound it. Where a check runs, over a design or over its work, is stated as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has it.

Three checks read the work itself: the builder's self-review over the applied work, each of its passes proving fixes, and the post-apply review. Each makes the semantic checks its own section sets, over the files the design changed. Their changes are read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. Each of the three uses the reading methods whose Reads name the scope read, in [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks). Where the design changed code, each also makes the readings [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) lists. Each records its own evidence under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence), and the builder records what it examined and the result of each reading before it tests. A reading of constructs reads each construct by the rules its definition gives ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)). Each mechanism the apply wrote is traced as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it.

An audit reads what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) gives it. Its sub-scopes, and the user's call on them, change none of the semantic checks over the work.

Each semantic check over the work owes a reading of the units its work touched, and of no others: the work [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § What a Reading's Work Is`](#what-a-readings-work-is) gives it, in the units [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit) gives. Every reading owes these units, whatever unit [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives its audit. The reach this section's table gives is how far around them its reader reads.

The scope a check runs over a design's work is decided by its answer to the question:
- **A script check?** Whether its type is a script check or a semantic check, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) declares the types.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A script check? \
**Why:** What lies past a semantic check's reach, the audit reads.

| A script check? | Reads |
|---|---|
| true | the whole scope, as it stands and as it stood at the last commit |
| false | the reach [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out) gives from the work [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § What a Reading's Work Is`](#what-a-readings-work-is) gives it |

##### What a Reading's Work Is

The work a semantic check over a design's work owes a reading of is decided by its answers to the questions:
- **A pass?** Whether it is a pass of the builder's self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has a pass made, rather than the first self-review over the applied work, the post-apply review or another semantic check over the work.
- **Version control?** Whether the project has version control, so a last commit stands to find what the apply wrote.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A pass?, Version control?

| A pass? | Version control? | Its Work |
|---|---|---|
| false | true | what the apply wrote, against the last commit |
| false | false | the places the design's changes name, read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) reads them with no version control |
| true | - | each unit changed since the last self-review read it, whoever changed it, as that reading's stamped report keeps what it read ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)) |

##### A Unit

A logic construct in this section is one [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs) names. A unit of code is one the search [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) reads in a language it parses. Code in a language the search does not parse is any other file. A unit of the work is decided by the answer to the question:
- **Where the change lies.** The part of a file the changed lines stand in.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Where the change lies \
**Input Values:**
  - Where the change lies: "a part of a collection of entries", "a part of a logic construct", "a section's own text outside its parts", "a file's text before its first heading", "a unit of code the search reads", "any other file"

| Where the change lies | The Unit |
|---|---|
| "a part of a collection of entries" | that part alone |
| "a part of a logic construct" | the whole construct |
| "a section's own text outside its parts" | that text |
| "a file's text before its first heading" | that text |
| "a unit of code the search reads" | that unit of code |
| "any other file" | the whole file |

The script checks read what holds across a collection, its keys unique and its order, over the whole scope, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has a script check read. A touched fixture brings the tests reading it. A file the work added, moved or removed owes its placement in its directory. A reading that compares a place with what restates it owes each pair one side of which is a touched unit. A diagram is paired with its sources and its host. An `index.md` row is paired with the file it summarizes. An overview is paired with each file a touched section of it cites. An overview is paired too with each touched file it describes. A counterpart is paired with its pair.

##### The State Each Check Runs In

The builder's self-review, the post-apply review and the audit each run in a state of the apply:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Check

| The Check | Runs At |
|---|---|
| the builder's self-review | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: writing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) |
| a pass of the builder's self-review | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: proving the fixes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) |
| the post-apply review | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: post-apply reviewing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) |
| the audit | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) |

##### How an Audit's Checks Read

An audit of the specs answers judgments ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives each check its unit, what is read with the unit and what finds it.

The audit skill's script lists an audit's judgments, and finds each place read with a unit, from the files alone. A check's method is its row of [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks), its subsection there and the file that subsection names.

A targeted audit reads by the part a change wrote, the unit [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit) gives the changed lines. A targeted audit of the specs lists, from the files alone, the judgments of the full audit's list that the design's change bears on, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](#what-a-targeted-audit-of-the-specs-lists) decides each.

A listed judgment is owed an answer unless it holds a good kept answer, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer good, or good answers cover it. A satisfied answer on a file whole with a place was given on every part of the file, so the script keeps it for each unit of the file with that place too. A later change to the file then leaves owed only the units it touched. A section's comparison is covered where each judgment it could call for holds a good kept answer, which is read each time answers are counted, by a run packing its shares and by `--check-audits` alike. Each judgment covering another stands on the list too, so the report holds its answer. The further reading a reader names is kept with the kept answer of the judgment it follows from, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer kept. While that answer is good, every run listing the judgment lists the further judgments it names, and `--check-audits` does too, each found again in the files as they stand. So they stay owed until the commit, whichever run they were named in and wherever a later change moved a passage. The list changes only with the files and with a reader naming further reading.

What an audit reads follows the audit and its kind, targeted or full, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has the two kinds. The table asks:
- **A script check?** Whether the check's type is a script check or a semantic check, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) declares the types.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A script check?, The Audit, Kind of Audit \
**Input Values:**
  - The Audit: "the audit of the specs", "the code audit"
  - Kind of Audit: "targeted", "full"

**Why:** A change breaches a reading check at a part it wrote, at a place compared with one, or by changing what the check asks. So a targeted audit's cost follows the change, for the code audit as for the audit of the specs. A full audit's cost follows its sub-scopes.

| A script check? | The Audit | Kind of Audit | Reads |
|---|---|---|---|
| true | - | - | the whole of the script's scope |
| false | "the audit of the specs" | "full" | every judgment of its sub-scopes |
| false | "the audit of the specs" | "targeted" | each judgment of the full audit's list the change bears on, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](#what-a-targeted-audit-of-the-specs-lists) lists them, and the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed rule and a changed section |
| false | "the code audit" | "full" | the whole of the code, each reader reading its share in full |
| false | "the code audit" | "targeted" | each part the change wrote, with the zoom-out's reach from that part. Where the check's method compares a unit with other places, the audit also reads each place the unit's citations, its searches by terms or its searches by meaning match from that part. It reads each such place with the zoom-out around and up from the place and no further, and reads the matches in one section once together. It also reads the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed rule |

###### What a Targeted Audit of the Specs Lists

Whether a targeted audit of the specs lists a judgment of the full audit's list, and how, is decided by its answers to the questions:
- **The Judgment.** What the judgment reads. A unit of a file cited whole is a cited section for the passages citing that file. A file may stand on either side of its pair.
- **The Change.** What the design's change did to what the judgment reads.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** The Judgment, The Change \
**Input Values:**
  - The Judgment: "a unit alone", "a unit's change against the text it replaced", "a file whole with its own row of an index", "a file whole with any other place", "a cited section with a passage citing it", "any other pair"
  - The Change: "removed the file", "added or moved the file", "wrote the file's own row", "wrote inside the file", "touched the unit", "touched the passage", "touched the section alone", "touched either side", "touched none of it"

**Why:** A change can do several of these to what one judgment reads, as where it writes a file's own row and writes inside the file. First takes the earliest row a case meets, so the rows' order ranks them. Written Unique, each row would restate every earlier row's negation. The rows keep any file from being read whole for the sake of a part. A new row of an index is held to all it describes, so its file is read whole with it, and a changed index brings only the files whose own rows the change wrote. A reading of a change against what it replaced is listed apart from the unit as it stands, so an answer to one never stands for the other. A passage citing a section the change touched depends on text it did not see change, so one comparison decides whether the pair is judged. For any other pair, judging the pair costs no more than a comparison that would decide whether to judge it.

| The Judgment | The Change | Listed |
|---|---|---|
| "a file whole with its own row of an index", "a file whole with any other place" | "removed the file" | not listed, since the file has no text to judge |
| "a file whole with its own row of an index", "a file whole with any other place" | "added or moved the file" | with the file whole |
| "a file whole with its own row of an index" | "wrote the file's own row" | with the file whole |
| "a file whole with its own row of an index", "a file whole with any other place" | "wrote inside the file" | once for each unit of the file the change touched, that unit standing in the file's place |
| "a unit alone" | "touched the unit" | as the full audit's list holds it |
| "a unit's change against the text it replaced" | "touched the unit" | once for each check reading a unit's change against the text it replaced, the unit read with the replaced text |
| "a cited section with a passage citing it" | "touched the passage" | as the full audit's list holds it |
| "a cited section with a passage citing it" | "touched the section alone" | only where the comparison [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed section calls for it |
| "any other pair" | "touched either side" | as the full audit's list holds it |
| - | - | not listed |

A changed overview brings no file whole: its changed sections are read as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives a targeted audit an overview's sections. The row of a removed file and each citation of it are the script checks' to find. An overview section still describing a removed file is read where the change touched that section.

###### Additional Reading for a Changed Rule

A change can leave text wrong at places it never touched. A changed rule can leave text that met it in breach. A changed section can leave a passage citing it saying what the section no longer states. So a targeted audit compares the earlier and current text of each such source, and reads further only where the comparison calls for it. Each comparison names its source in the earlier and the current version, a deleted passage among them. It leaves the choice of audits unchanged.

A check is compared whenever its row, its method or a rule its Enforces cites changed. Such a source may lie outside the files the check governs. The comparison adds reading only within that check's scope.

A section, or a unit of a file cited whole, is compared where the change touched it and a passage the change did not touch cites it. The comparison is made by the check reading a cited section with a passage citing it, and for this comparison the places that check governs are those passages alone, each judged with the section. When the comparison is owed is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has a listed judgment owed.

The one comparing judges whether a place sound before the change could now be wrong: for a check, whether previously compliant work could now fail an obligation, and for a section, whether a passage could rely on what the section no longer states. A place an earlier answer passed is decided like any other. A complete search bounds the cases only if every place that could now be wrong must match at least one of its queries. Where a new failure cannot be ruled out, it is taken as possible. Where no search boundary can be established, no search is taken as bounding the cases. The selected places are examined against what changed alone. A comparison already made in the ordinary reading counts once.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** New failure possible?, Complete search bounds the cases?

| New failure possible? | Complete search bounds the cases? | Additional reading |
|---|---|---|
| false | - | none |
| true | true | every match within the check's scope |
| true | false | every place the check governs within that scope |

In an audit of the specs, each comparison is a judgment of its own: the changed source, read with its earlier text. Its reader names the additional reading as further judgments, each by a complete search or as every place the check governs, and the audit owes them. The code audit's auditor accounts for the comparison and its coverage under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`](/specs/methodology/working-files/check-evidence.md#check-inventory).

#### Whose a Finding Is

One test settles whose a finding of either kind is. A semantic check tells which by reading its finding against the diff. The last commit holds the files as they stood before the apply. Where the project has no version control, the test reads the files the design changed as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. It reads them against the builder's own account of what each held before the apply. A rule the apply changed may find a breach in text the apply carried over. The frame settles that breach, for a script check and a semantic check alike, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles it. A finding that is the user's is no finding of either kind. No Objective is a finding where an edit of the user's, kept by the user, leaves it unmet. Its questions mean these:
- **On a change of the user's?** Whether the breach lies in a change a `user-edit` entry logs ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)), a change of the user's own, rather than anywhere in that entry's places.
- **Held by the last commit?** Whether the last commit, read by the rules as they stood in it, held the finding. It did not where the diff wrote a breach into new text, made text false that was true, or changed a rule that carried-over text now breaks.
- **Rewritten by the apply?** Whether the breach stands in a unit the apply rewrote, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has a rewritten unit read from the apply's change since the last commit, and the apply kept it there, whichever check and whichever kind of audit reports it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** On a change of the user's?, Held by the last commit?, Rewritten by the apply?

| On a change of the user's? | Held by the last commit? | Rewritten by the apply? | The Finding Is |
|---|---|---|---|
| true | - | - | the user's |
| false | false | - | the work's |
| false | true | true | the work's |
| false | true | false | the audit's |

#### What a Review Reads

No review, whether the adversarial review, the post-apply review or a handed-off judgment, reads a working file but the design it is given, its own report, each report the design's log entries name ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § The Report an Entry Names`](/specs/methodology/working-files/design-log-entry.md#the-report-an-entry-names)), and each diagnosis a `design-reassessment` entry names ([`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)). So another design document and the file of follow-ups ([`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)) lie outside its reading. Keeping a design in sync with them is the builder's, checked by its self-review as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: linked work]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it. A review reads the files in Spec of Record's scope or within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)), the working files aside, as its task needs. What an audit reads is [`§ Design, Refactor, Refine § An Audit`](#an-audit)'s to say.

A check asks only what the Work of its record in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) gives it. No reviewer builds a script, a harness or a copy of the files to read anything. A review reports what it would want different beyond its criteria as a review observation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), apart from its review findings. No count reads an observation. A design bounds what is core to itself.

#### Check Role

A Check Role is one check a design or its work goes through: who makes it, where what it reads and asks is stated, which check records it runs, and what it leaves to another. No Check record says this ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)). It is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Roles \
**Reference Key:** Check

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Check | true | true | | text | the check's name |
| Made By | false | true | | text | who makes the check |
| Work | false | true | | text | a list, each item a citation of a section holding what the check reads and asks |
| Runs | false | true | | text | a list, each item a citation of a Script Check or a Semantic Check record the check runs ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)), or `none` |
| Leaves | false | true | | text | a list, each item one sentence naming one thing the check leaves to another and whose it is, or `none` |

#### Check Roles

**Records:**
  - **Check:** the builder's self-review \
    **Made By:** the builder \
    **Work:**
      - [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review)

    **Runs:**
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1)
      - [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks)
      - [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4)
      - [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-names-a-stamped-report]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)

    **Leaves:**
      - The design document's form is the validation review's.
      - At the apply and on each pass, the builder performs and records the readings for its assigned units, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it.
      - At the apply, each constitutional principle's semantic check the audit's record runs is the audit's, over the applied work.

  - **Check:** a judgment the builder hands off \
    **Made By:** a cold agent the builder briefs \
    **Work:**
      - [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment)

    **Runs:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

    **Leaves:**
      - The design as a whole is the adversarial review's.
      - Settling its findings is the builder's, as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it.
      - Where an assessed area goes is the builder's and the user's, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it.
      - A summary the builder hands off for its context is [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment)'s.

  - **Check:** the adversarial review \
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/reviews-brief.md § A Review's Brief`](/specs/methodology/design-workflow/reviews-brief.md#a-reviews-brief)) \
    **Work:**
      - [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review)

    **Runs:**
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1)
      - [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks)
      - [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1)
      - [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4)
      - [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

    **Leaves:**
      - Writing the text or code is the apply's.
      - The applied work is the post-apply review's.
      - The design's linked work is the builder's self-review's.

  - **Check:** the validation review \
    **Made By:** the design script of the skill writing the design, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it \
    **Work:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Runs:**
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]`](/specs/methodology/working-files/design-log-entry.md#script-checks)

    **Leaves:**
      - What [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) leaves to the adversarial review is that review's.
      - The design's place in the workstack is `--check-workstack`'s, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it.

  - **Check:** the post-apply review \
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/reviews-brief.md § A Review's Brief`](/specs/methodology/design-workflow/reviews-brief.md#a-reviews-brief)) \
    **Work:**
      - [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review)

    **Runs:**
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)

    **Leaves:**
      - What lies past what the post-apply review reads is an audit's.
      - Running the affected tests and the changed script's differential test during the build is the builder's.
      - Running the changed script's tests as the builder's self-review is validated is the design script's.
      - The post-apply reviewer leaves the independent audit readings to the targeted audit, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it.
      - Each constitutional principle's semantic check the audit's record runs is the audit's, over the applied work.

  - **Check:** an audit \
    **Made By:** for the code audit, a cold agent given the skill's name. For the audit of the specs, its readers, each a cold agent started with the one brief by whoever runs the audit, as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has an audit run. For a design audit the caller also supplies a unique report destination that reveals no design identity or change details. For a targeted audit the caller includes the base revision. For a targeted code audit the caller also includes the report of a full code audit of the same apply that still stands, as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has that run assigned. For an audit of the specs in the apply, targeted or full, the caller includes the sub-scopes the user settled, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-a-design-settles) has them settled \
    **Work:**
      - [`§ Design, Refactor, Refine § An Audit`](#an-audit)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage`](/specs/methodology/skills/authoring-a-skill.md#test-selection-and-audit-coverage)

    **Runs:**
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]`](/specs/methodology/working-files/check-evidence.md#script-checks)
      - [`specs/methodology/scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]`](/specs/methodology/scope/form-templates.md#script-checks)
      - [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example § Script Checks [Name: example-citation-reaches-case]`](/specs/methodology/scope/progressive-disclosure.md#script-checks)
      - [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)
      - [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#script-checks)
      - [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#script-checks)
      - [`specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]`](/specs/methodology/spec-style/clear-prose.md#script-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Semantic Checks [Name: principle-meets-the-requirements]`](/specs/AGENTS.md#semantic-checks-1)
      - [`specs/AGENTS.md § Constitutional Principles § Semantic Checks [Name: no-rule-relaxes-a-principle]`](/specs/AGENTS.md#semantic-checks-1)

    **Leaves:**
      - Settling its findings is the builder's where it runs in a design's apply, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has an audit's report read.
      - The builder's self-review compares a changed script with its earlier version.

  - **Check:** the user's \
    **Made By:** the user \
    **Work:**
      - [`§ Design, Refactor, Refine § Who Decides`](#who-decides)
      - [`§ Design, Refactor, Refine § What the User Is Shown`](#what-the-user-is-shown)

    **Runs:**
      - `none`

    **Leaves:**
      - `none`

### Reading the Earlier Reports

The earlier reports a review and the builder read are the reports binding the design, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has a report bind, self-reviews among them, in whatever phase they stand. Where a report's settlement and the design differ, the design governs. An earlier major version's report before a design reassessment chosen at the step back is the account of how the design came to it. One before a design reassessment made for a changed foundation is the account of the design as it stood before its foundation changed. Each earlier report is read by its answers to the questions:
- **Binds the design?** Whether the report binds the design.
- **Of an earlier major version?** Whether the report is of an earlier major version of the design.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Binds the design?, Of an earlier major version? \
**Annotations:** Why

| Binds the design? | Of an earlier major version? | Read | Why |
|---|---|---|---|
| true | - | for what its check found and how its findings were settled | |
| false | false | only as the record of how the design came to be | what it read is no longer there |
| false | true | as history | |

### Weighing a Review's Findings

The adversarial review and the post-apply review each weigh their findings before writing the report, in a collecting pass and a weighing pass.

In the collecting pass, the reviewer collects every issue it finds. It marks each finding. It sets each review observation apart as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) has it.

In the weighing pass, the reviewer weighs each finding by [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test). A finding it keeps is reported with its rationale and a possible fix. The rationale shows what goes wrong in the work if the finding is left. A finding landing on an earlier change of the design's current major version names that change in its Lands On, as the builder's lineage traces it, whatever check made it: a round's change, a triage's fix, a nit's fix or a pass's ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)). The possible fix takes the kind that [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells the finding's fix. Where that kind is a tactical fix, the possible fix is that tactical fix. Where it is a design fix or a step fix, the possible fix names the decision the finding touches and what the decision's revision must deliver. The reviewer leaves that revision to the builder. The builder makes it at the round's causes, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose) has it. A finding it drops is reported as dropped, with the reason the reviewer changed its mind. A review observation is reported with the reviewer's reason for judging the work wrong. It is reported with no fix.

Between its passes, the reviewer reads the earlier reports, as [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports) has them read. A finding judged wrong in an earlier round among them, dropped by its writer and the builder or set aside by the user, is raised again only with an argument that round's settlement did not weigh.

A reviewer's dropped findings, with its reasons, show where its first reading was preference.

### Settling a Round

A round's settling ends with its report holding its Settlement, and its Causes where its ending gives it them ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). It ends too with the round's entry appended, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has an entry appended. The round's change and its proof follow the settling, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### The Test

The builder takes each item in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the test sorts it. The test sorts each item a review reports, and each finding of an audit or of the builder's self-review it is applied to, by what the item bears on, never by the label its writer gave it. Before it asks whether a goal's words reach a case, the builder reads each goal beside the user's words it was agreed from, which the design's Source and its steers quote, as [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) has the user's words read before any summary of the builder's own, so the goal is read as the user meant it and never narrowed to the builder's own wording. A place no goal's words reach stays as this test sorts it. Where the user's own words reach such a place, the review observation the builder keeps says so, and its Recommended Triage follows those words. A finding its writer marks a design flaw is sorted by the verdict the builder confirms for it, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed. Each review's criteria, as its section states them, hold the design to its goals, its frame and its steps. They hold it to the canon's rules only over the design's own composition, as the design's goals and frame may change those rules. So a breach in text the design only reads bears on no review's criteria. It justifies nothing. A design changing how the work is done is held to the rules [`specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding § A Design Changing the Process`](/specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md#a-design-changing-the-process) holds it to. A finding the test keeps has its two indicators held in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) decides whose call its fix is. The builder weighs each finding the reviewer kept and each it dropped. It takes in the reviewer's rationale and its possible fix. It drops on its own call only a finding its writer also dropped, or a finding its writer marks a design flaw that the builder confirms dropped. The builder is the writer of its own checks' findings. Any other kept finding of a reviewer's that the builder would drop is a departure from its writer, weighed as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has one weighed. So its fix's authority is the user's. The test's questions ask:
- **An audit's finding not caused?** Whether the item is a review finding of an audit, never a review observation its run reports, that the builder's triage holds the design did not cause, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has a finding triaged.
- **Against a kept item.** What the item bears on of an item the design's Out of Scope keeps ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)):
  - `alters or worsens it`, where the change alters a part the item keeps unchanged, makes part of a change it declines, or makes a known problem or a stage it hands on worse;
  - `leaves it true as it was`, where the item bears on a kept item the change leaves as it was and true, an argument that the kept item belongs in the design among them, whether or not a goal's words reach it;
  - `none`, where it bears on no kept item, or on one the change leaves false, which is sorted as any place the change leaves wrong.
- **Anchored in.** Where the item is anchored:
  - `the design plan`, where it bears on a decision the design plan makes inside the frame. Such a decision is one the goals, the frame or the steps make, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes`](/specs/methodology/design-workflow/flaws-and-fixes.md#flaws-and-fixes) has the design plan decide;
  - `the work's breach`, where it shows the design's own composition breaking the canon. Before the apply, that is text the design writes or its steps would leave wrong. After it, that is a breach [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) makes the work's, wherever its text lies. The breach is placed by the kind of its fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding. A breach at a place outside the frame is placed the same way, as [`§ Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](#a-place-outside-the-frame) routes one;
  - `neither`, where it bears on neither.
- **Justified?** Whether a goal of the design can be named that the item's fix helps deliver, a goal the item shows wrong among them, or a rule of the canon that the design's own text breaks without the fix, and how the fix does so said specifically, however the item is framed.
- **Goals or frame shown wrong?** Whether it shows the goals or the frame wrong, a goal missing what the problem needs or reaching past it among them, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a design flaw.
- **Bloat?** Whether it asks for mechanism, such as a state, a field, a flag, a rule or a check, to cover a case that no goal's or Objective's words name, or a risk that a guard already in the canon or the design covers.
- **May merit a change of its own?** Whether the builder judges that what it asks for may merit a change of its own.
- **Shows a harm?** Whether it shows a harm to the work if it is left, a harm being one of:
  - the work contradicting itself, its goals or the canon, a wording rule's breach weighed as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it;
  - an Objective that cannot be confirmed;
  - a case that a goal's or an Objective's own words name, missed by the work;
  - a reference or a value that is wrong.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit's finding not caused?, Against a kept item, Anchored in, Justified?, Goals or frame shown wrong?, Bloat?, May merit a change of its own?, Shows a harm? \
**Input Values:**
  - Against a kept item: "alters or worsens it", "leaves it true as it was", "none"
  - Anchored in: "the design plan", "the work's breach", "neither"

| An audit's finding not caused? | Against a kept item | Anchored in | Justified? | Goals or frame shown wrong? | Bloat? | May merit a change of its own? | Shows a harm? | The Item |
|---|---|---|---|---|---|---|---|---|
| true | - | - | - | - | - | - | - | not caused |
| false | "alters or worsens it" | - | - | - | - | - | - | a review finding |
| false | "leaves it true as it was" | - | - | - | - | - | - | a review observation |
| false | "none" | "the work's breach" | true | - | - | - | - | a review finding |
| false | "none" | "the work's breach" | false | - | - | - | - | dropped |
| false | "none" | "neither" | - | - | - | - | - | a review observation |
| false | "none" | "the design plan" | true | true | - | - | - | a design flaw |
| false | "none" | "the design plan" | false | - | true | true | - | a review observation |
| false | "none" | "the design plan" | false | - | true | false | - | dropped |
| false | "none" | "the design plan" | false | - | false | - | - | dropped |
| false | "none" | "the design plan" | true | false | true | true | - | a review observation |
| false | "none" | "the design plan" | true | false | true | false | - | dropped |
| false | "none" | "the design plan" | true | false | false | - | true | a review finding |
| false | "none" | "the design plan" | true | false | false | - | false | dropped |

##### What Becomes of an Item

A review finding and a design flaw are each needed. The builder never drops a confirmed design flaw. Among the review observations the builder sifts are an audit's and a breach in text the design only reads. A dropped finding's Settlement records it as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has a dropped finding's recorded. A dropped finding holds no mark, so no count by mark, no Fact and no run reads it. It is listed as dropped in the round's settlement, or in the builder's triage of an audit. It is counted in Dropped ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts`](/specs/methodology/working-files/design-log-entry.md#what-a-check-counts)). Each item the test sorts is settled by the sort it takes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - The Item: [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test)

**Conditions:** The Item

| The Item | Settled By |
|---|---|
| a review finding | the call [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives its fix |
| a design flaw | the user's triage, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call brought |
| a review observation | the builder's sift, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the sift its call |
| not caused | [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval), as no review's |
| dropped | no fix |

##### A Place Outside the Frame

One rule routes a place outside the frame, whether the builder's research or a review's finding brings it. The builder brings each flaw in the frame to the user, as a design flaw. A review observation the builder keeps here has its recommended triage follow the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends. Its route is the user's, as the user triages it. An argument that the frame take in a place that is nothing to the design is a review observation, sifted as any other. Its questions mean these:
- **After the apply?** Whether the place is brought after the apply, by a check over the applied work.
- **Left wrong by the change?** Whether the change leaves the place wrong.
- **Where the design hands work on?** Whether the place lies where the design already hands its work on, as [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) has a finding handed on.
- **A case a goal's words reach?** Whether the place holds a case the change leaves right that a stated goal's own words reach.
- **Kept by the Out of Scope?** Whether the design's Out of Scope keeps it.
- **May merit a change of its own?** Whether the builder judges that what the item raised about the place asks for may merit a change of its own.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** After the apply?, Left wrong by the change?, Where the design hands work on?, A case a goal's words reach?, Kept by the Out of Scope?, May merit a change of its own?

| After the apply? | Left wrong by the change? | Where the design hands work on? | A case a goal's words reach? | Kept by the Out of Scope? | May merit a change of its own? | The Place |
|---|---|---|---|---|---|---|
| true | true | - | - | - | - | placed by the kind of its fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| false | true | true | - | - | - | handed on where the design already hands its work on |
| false | true | false | - | - | - | a flaw in the frame |
| - | false | - | true | false | - | a flaw in the frame |
| - | false | - | true | true | true | a review observation the builder keeps |
| - | false | - | true | true | false | nothing to the design |
| - | false | - | false | - | true | a review observation the builder keeps |
| - | false | - | false | - | false | nothing to the design |

#### Order and Lineage

Each finding a check holds, and each place changed by a change the builder makes, has an order, primary, secondary or tertiary, and a lineage, what it descends from. A finding's lineage is the earlier change of the design's current major version it lands on, if it lands on one. A changed place's lineage is the finding it settles, or the place of its own change it follows, as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has it. So a line of fixes is read from the reports and never restated from memory. The builder assigns each as it settles the check, whatever check wrote the finding, before it makes or proposes any change. It records a finding's order and lineage in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). It records a place's in its Changed Place ([`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place)).

Where the builder departs from a finding's writer, in its verdict, in where it lies or in its lineage, the finding's order and its fix's authority are worked out from the stricter reading. The stricter reading is the one whose lineage lies deeper, whose placing is in the design plan, or that gives the user the call. So a departure never makes an order shallower. Nor does it move a fix to the builder's own authority. The Settlement records the builder's reason for each departure. It records too the builder's reason for a change settling less than the finding's possible fix reaches. A verdict the builder confirms for a finding its writer marks a design flaw, by the research [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has confirm it, is no departure from its writer. The finding's order and its fix's authority are read from the confirmed verdict, so a finding confirmed an implementation flaw or dropped is settled on the authority that verdict gives.

At a tertiary finding, or at a change reaching a tertiary place, the builder stops before it makes or proposes any change there. [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the user its fix. It brings the user the call, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it brought, with the options [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) marks as a Tertiary Option. Where a goal the design holds requires the fix, its Settlement's Required By names the goals with that goal among its Justifying Goals. It then recommends the user's approval of the fix under that goal, weighing it against cutting the line at its secondary and removing it at its root. That approval changes nothing the user agreed. Where no goal the design holds requires the fix, it weighs cutting the line at its secondary, removing it at its root and handing the line on, and recommends one of them. No option it brings changes the goals to take the line in. The stop keeps a design from scope creep ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). A place stating or reading the changed decision is never tertiary, so no tertiary call stops a change short of a unit [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it reach.

##### A Finding's Order

A finding's lineage alone decides its order, before what it bears on, whether it bears on the work a goal needs or on the design's own breach of a rule, and no decision settling a fix up its line changes it. Its questions mean these:
- **Lands on a counted fix?** Whether it lands on a fix an earlier finding of the design's current major version drew, before the apply and after it, whatever decision settled that fix. A finding landing on a change of an earlier major version lands on no counted fix.
- **On a primary finding's fix?** Whether the fix it lands on was drawn by a primary finding. A fix drawn by findings of more than one order is taken at the shallowest of them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Lands on a counted fix?, On a primary finding's fix?

| Lands on a counted fix? | On a primary finding's fix? | Order |
|---|---|---|
| false | - | primary |
| true | true | secondary |
| true | false | tertiary |

##### A Changed Place's Order

Each place a change changes is ordered by what it changes. So is a place a settlement changes with no cause carrying the change, as an audit's triage, a nit fixed after the apply and a pass's fix do. A place names its lineage as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has it. Its questions mean these:
- **Changes the decision its findings touch?** Whether the place holds the decision the change's findings touch.
- **States or reads that decision?** Whether the place states or reads that decision elsewhere, so the change aligns it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Changes the decision its findings touch?, States or reads that decision? \
**Annotations:** Why

| Changes the decision its findings touch? | States or reads that decision? | Order | Why |
|---|---|---|---|
| true | - | primary | |
| false | true | secondary | |
| false | false | tertiary | the place is changed only because an aligning change was made |

#### Whose Fix It Is

Whose call a kept finding's fix is, before the apply and after it, an audit's finding and a pass's among them, is decided by what requires the finding, its order and what its fix changes. Its outcome is one of [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Fix Authorities`](/specs/methodology/working-files/checks-report/settlement.md#fix-authorities). A finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) drops has no fix, so no call is decided for it. Nor is one decided for a review observation, which takes the builder's sift and no fix. A departure from a writer's mark is the exception, which [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) gives the user. A fix the table gives the user is made only on the user's decision, however its finding is framed. Where a finding is left unfixed, its Settlement records whose call left it, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it. Every finding the user judges wrong, before the plan's approval as after it, is set aside, with the user's authority and decision. It counts in no count. No run reads it, as none reads a dropped finding. A finding the user keeps keeps its writer's verdict. Its questions mean these:
- **Another call the user's?** Whether a call that [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, other than this table's, reaches the finding. Such calls include a confirmed design flaw, a finding lying in the design plan and the settling of an audit's finding.
- **Justified?** Asked as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) asks it.
- **Tertiary?** Whether the finding is tertiary, or a change settling it reaches a tertiary place, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) orders each.
- **Its fix changes the design plan?** False before the apply. The rounds before the apply revise the design plan as the builder's work. After the apply, true where the finding's fix is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one.

Where the builder departs from a finding's writer, each question is answered from the reading [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) gives a departure. A finding its writer marks a design flaw has each question answered from the verdict the builder confirms for it, which that section reads as no departure.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Another call the user's?, Justified?, Tertiary?, Its fix changes the design plan?

| Another call the user's? | Justified? | Tertiary? | Its fix changes the design plan? | Fix Authority |
|---|---|---|---|---|
| true | - | - | - | the user's |
| false | false | - | - | the user's |
| false | true | true | - | the user's |
| false | true | false | true | the user's |
| false | true | false | false | the builder's |

#### The Round at Its Causes

A reviewer's findings are what the reviewer saw of the design, and the builder takes them in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder settles every finding the test keeps within the design goals and the design frame. It brings the user, with its recommendation, only each call that [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, a finding it cannot settle within the goals and frame among them. A finding fixed where it sits can leave its cause to produce the next round's findings. So the builder settles each round at its causes, as design work, never one finding at a time, where the round's ending gives the round Causes, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has a round's ending decide it. A round whose ending gives it no Causes makes no change of its own. Its findings go where that section's table sends them. A finding the set's steers decide is carried by the set. Where a set ends the round, each finding kept against the goals and the frame rebuilt from the set has its fix made in the rebuilt design, its Settlement holding the places the fix changes. So a reviewer continued past the set that ends its round gives the rebuild the findings it waits on. A set changing the steps, an Out of Scope item or nothing joins the round's settling instead, as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has it. The builder first confirms each finding's quoted evidence, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it. An audit's findings are settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has them. To settle a round, the builder looks past the round's findings to what caused them.

##### Group

The builder confirms that each finding's quoted evidence stands in the files by searching for it, before acting on the finding. A review can be confidently wrong. Before grouping, it reads the earlier reports, as [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports) has them read. It assigns each finding its order and lineage from them, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has it. It hands to a cold agent each place a finding of the round names that neither current research nor an individually admitted earlier verdict covers for the affected goal, for a first assessment. A file the apply created under a directory a step's What names is not handed. It lies within the steps' bound as the design's own writing ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). It hands on too each area a finding shows wants a new perspective, for an assessment again, the brief naming the finding. It hands off the research confirming each finding its writer marks a design flaw, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has that finding confirmed. It confirms each before it brings the user any call of the round, the settling waiting on that research as on any research it hands off. Each is assessed as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has a place assessed. Before the plan's approval, it takes those assessments into the frame, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has an assessed area taken in. Only then does it find the round's causes, from the findings, the assessments and the earlier reports. So it judges a flaw's scope from what the places a finding names hold rather than from the line it quotes. In an adversarial round, it reads no place a finding names.

In a post-apply round, the frame stands frozen. A finding naming a new place whose Impact holds `changes` is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles a finding outside the steps' bound, and goes to the user. A finding naming a new place whose Impact holds `applies` alone is fixed following that place. The builder reads fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read, what the round's change rewrites and what that writing follows, a new place among it wherever its assessment is other than `none`. It records that reading in the round's Settling Reads, as [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) has it.

It groups the round's findings by the decision of the design each touches, such as a rule the design states, a form it chooses, a unit it writes or its frame's reach. The groups take in the findings of the earlier rounds of the phase's record too, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) bounds it. They take in too those a judgment the builder handed off has made since the last round. No finding is fixed as it arrives. Of each decision drawing findings, the builder asks what lets them in. It asks first of each decision drawing findings again, one an earlier round of the phase's record drew findings on too. Of such a decision, before any other cause, it asks whether the goals and the frame are the cause, as [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) has it. Where that coverage test is not asked or finds the mechanism covered, the cause may still be another design flaw in the goals or in the frame, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) names them. It may be an implementation flaw instead, such as a case the scope names and the steps miss, a rule stated in pieces with no one home, or a form chosen wrong.

Of each finding the test keeps that is marked a design flaw or an implementation flaw, the builder then asks why its own Design, Refactor, Refine pass and self-review let the flaw through. The answer is the flaw's miss ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Before it proposes the round's change, the builder asks each question a miss names of the work, recording the answer the work gives it beside the miss. In an adversarial round, it answers from the assessments. In a post-apply round, it first reads each place a miss names, fresh as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read.

##### Weigh by the Goals

[`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) decides which findings are needed, each justified by the goal its fix helps deliver or the rule the design's own text breaks without it. [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose) decides the revision each needed finding's cause takes. Of each place a change the builder would propose reaches beyond those revisions, the builder asks the same: does a goal fail in the applied text without it, or does the design's own text break a rule of the canon without it? The change leaves out what neither needs. Each such addition is an edge the next round reviews. It orders what it keeps as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) orders a change's places. Where the round's ending gives it a change, each flaw the round holds is settled by the one change the round proposes at its causes, a design flaw once the user has triaged it.

##### Weigh the Steers

The builder weighs the steers that the causes press on, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it.

##### Propose

The builder states the round's causes, each flaw's miss beside its cause, and the one change it proposes at them, with each finding's settlement under it. As it states them, it shows the user each Miss of the round with the question or the place it names. It shows the number of Misses the phase holds too, read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. Where the goals or the frame let findings in, their revision comes first. The settlement of a cause fixed by a tactical fix gives the reason the fix is a tactical one. A design fix or a step fix of a cause is made by Design, Refactor, Refine. The fix starts from the problem of the decision it changes, as [`§ Design, Refactor, Refine § Design`](#design) starts a draft. It is written whole, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole) has a rule written. Each cause is settled by its answers to the questions:
- **Only nits?** Whether the cause holds only nits.
- **A post-apply cause outside the applied work?** Whether the round is a post-apply round and the cause lies in the design plan or is handed on, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding.
- **Kind of Fix.** The kind of the cause's fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) gives it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Only nits?, A post-apply cause outside the applied work?, Kind of Fix \
**Input Values:**
  - Kind of Fix: "design fix", "step fix", "tactical fix"

| Only nits? | A post-apply cause outside the applied work? | Kind of Fix | Settled |
|---|---|---|---|
| true | - | - | as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has nits settled |
| false | true | - | as [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review) settles a finding where it lies |
| false | false | "tactical fix" | by that fix, at every place its defect stands |
| false | false | "design fix", "step fix" | by that fix, revising whole the decision it changes |

A round goes to the user when it holds a call that [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, a design flaw, a directive the round's change presses on or a tertiary finding's fix among them.

The round's change is the least of the revisions at its causes, weighed by what the revised work holds. It is the revision delivering the goals with the fewest rules, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) has elegance, and with the least text. It is never weighed by how little of the decision as it stands it changes, nor by the text each finding needs. A change removing text, or citing the home that holds the fact, comes before one adding text. Where a finding lands on an earlier change, the builder first weighs again, by [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test), each finding up the line it lies on, back to the primary finding at its root, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) traces a line. Where a finding up the line is not needed, the least change removes what its fix added and each fix below it. That removal settles every finding on the line from there down. A steer an earlier change carried out is weighed as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it.

##### Change and Prove

The builder revises the design as the round was settled, top-down, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts) has a change made, or, in a post-apply round, the files. It then proves the round's change by its self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has it, never by rereading the round's change alone. It proves it when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has the self-review made.

#### After the Last Round

When the builder hands off a judgment after the phase's last round, the builder takes the judgment's findings in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in, and settles them together, at once. Before the apply, they are settled before the design is validated. After the post-apply review, they are settled before the user's review. Where a round completes a run that [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) sets, the builder stops as that section has it.
