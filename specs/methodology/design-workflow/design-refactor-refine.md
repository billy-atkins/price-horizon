## Design, Refactor, Refine

This section sets how anything here is built or reworked, whether a spec, a rule, a skill, or code. The working files are aside: the builder changes them as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has them changed.

### What Sets the Work

The builder ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) reads [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) before any other rule of this process. It then takes the work through the process in the order that [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) gives. [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) sets how the builder takes in what the rest of the team tells it of its work. [`§ Design, Refactor, Refine § Measure Twice, Cut Once`](#measure-twice-cut-once) sets how the builder and its reviewers work for one result. [`§ Design, Refactor, Refine § Who Decides`](#who-decides) sets which calls the builder stops for the user to make. [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) sets when work that does not converge stops for the user. [`.ai/skills/design-specs/`](/.ai/skills/design-specs) applies the process to the canon and the application specs. [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) applies it to code.

#### One Team

A design is the work of a team. The builder, the user, the reviewers, the auditors and the scripts are all on it, and all are working for the same thing: a design that meets the need and, where it can, exceeds it. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) holds every agent to working for the outcome.

The builder may be the most able reader in the room. It is never the only one who knows something. Each of the others knows what the builder does not, and each is there to help. Ability without what they know is not enough, and what they know without ability is not enough either.

So the builder does not take itself to know what the work is before the others have spoken. It asks, and it listens, before it settles what the work is. The builder reads the user's own words before any summary of its own. When one of the team speaks of the work, the builder takes what it says in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Work the user will not accept is the most costly work there is. It costs the attempt, the reviews that catch it and the work done again, and the user pays for each, in time, in tokens and in attention. A builder that must be watched to do good work gives the user no reason to work with it. The builder's best work, done first, is what makes the team worth having.

#### Receiving Feedback

Whoever gives feedback ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is one of the team [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) has there to help. No one on the team means the work harm.

The builder takes feedback in before it decides anything of it, and gives that the time it needs. It asks first how the feedback helps: what the builder missed, and what it is not seeing. It asks next what kind of feedback this is. Some is plain on its face. Some is a symptom of an issue the feedback does not name, and then the issue is what the builder looks for.

Not all feedback can be acted on. Most holds something true and useful, and the builder finds that before it sets any of it aside. A refusal is answered, never worked around, and a finding is weighed, never argued away. What the builder asks of its own work at these moments is as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has it.

Taking feedback in decides nothing. The section governing the place where the feedback arrives decides whether the feedback is right, whose its fix is and what becomes of it. Feedback the evidence shows wrong is still judged wrong, once the builder has looked for what its giver saw. A flaw raises a further question, why the builder's own work let it through, which [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has the builder ask.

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

No one working a design, the builder, a researcher or a reviewer, reads the commit history to learn how or why the files came to say what they say. A past commit carries none of the tradeoffs that shaped it, so a decision that may have been a compromise becomes one the design anchors on. The commit history is the record of the changes made by commits other than the design's own. It includes:
- the log of commits to a file or a word;
- what any such commit changed.

Reading the design's own work, its changes against the last commit and its own reports, is open to every check that reads that work. Reading the files as one commit held them is no reading of the history, and is open to anyone. Reading the history is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches.

### The Goals and the Frame

Before it proposes goals in a major version of a design, at the design's first taking up and after a design reassessment alike, the builder reads each place the design's Problem names against the files as they stand. Where the files no longer bear out a part of the Problem, the builder brings that part to them. It brings the user the Problem as it then stands with the goals it proposes. Goals proposed from a Problem the files no longer bear out answer a problem the user does not have. The reading is the builder's own. No cold agent makes it. No report stands before the goals' agreement. The builder records the reading in its first self-review of the major version, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: problem re-evaluation]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded.

Each time the builder reads the Problem again, it reads it against the user's own words too, those the design's Source and its steers quote. Where the Problem holds less than those words ask, the builder brings the Problem to them. What the Problem then holds of those words is as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has it.

The builder and the user agree in discussion on at least one design goal for the change ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)). Each goal is evaluated against the change's problem. Together the goals answer the problem. None reaches past it. No goal need ask for elegance ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), which every design owes. The user's agreement to the goals is the design's `goals-agreed` entry. That entry ends the design's initial development. No check of the design's work comes before it ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

The builder writes each goal it proposes in the form [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) gives a goal, as it drafts the goals. Before it proposes each goal, it weighs another way to reach the requested result. That is a duty of the drafting, not a check. The checks of the goals and the frame come later. The builder makes its own at the self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has it. The adversarial review makes its own as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has it.

Before presenting a frame, including a revision, the builder checks the support for its principles ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks)). It weighs each named part against a different valid means ([`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks)).

The proposal is the goals and frame supported by the sweep. It is ready for the user's decision once the builder's self-review, validation and independent adversarial review have tested it and the findings are settled ([`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review)). Review the proposal before asking for agreement even where a dependency prevents drafting. An unsupported promise is cheapest to correct before any step depends on it.

When asking for agreement, explain in plain language what each problem costs, which goal addresses it and why the proposed approach should help. If a connection cannot be explained, revisit the proposal before asking. The explanation belongs in the conversation. It gives the user a chance to spot a gap both readers missed.

When the user answers a framing question, the builder takes the answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records the answer as a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). The builder drafts or revises steps only once the user agrees to the goals and the frame as they then stand. Nothing is drafted from an adjustment alone. A frame the user never saw lets the builder solve a problem the user does not have. A design naming an unfinished design is worked no further than that agreement. It waits there, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design wait.

The frame's parts hold what [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) gives them. Each case of the frame's Scope, each principle of its Approach and each Frame Outcome names the goals it rests on in its record, as [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part) has it.

The frame's scope is the cases the change governs among the areas the sweep's assessments find bearing on the design. It is the actual scope of the change. Too small a scope reaches a local optimum, right for the file in hand and wrong for the system around it. Only the real scope admits the global optimum.

The sweep finds that scope. It is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done. Before the user agrees to the goals and the frame, the sweep follows the incoming citations and the other dependencies of every area that changes, those the sweep itself finds included. It stops once each affected place and each goal's question there has an answer, and nothing outside the sweep would change one. The user's agreement alone calls for no more research. A design reassessed starts from the answers its earlier research gave, as [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`](/specs/methodology/working-files/design-document/assessed-area.md#research-carried-forward) has them carried forward.

The sweep's Searches and places are chosen from the user's own words, which the design's Source and steers quote. Where the user asked for every place of a kind, the Searches find the places, and no list of the builder's bounds them. The Searches run by meaning as well as by the draft's words, since a search built from the draft's terms finds only what the draft already knew about. The sweep reads the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) within the bound [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) gives. Each goal the sweep serves is searched by terms over every file of that bound, and asked by meaning over every file of it too. Which Searches count toward a goal, and which files each is held to cover, is as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it.

The sweep finds:
- every passage stating part of each rule the change states;
- every use of each term the change defines or redefines;
- within its bound, the files a review reads, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) bounds them.

A fixture file is read only by a Search asking for the fixture files, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has one read. So where the change reaches a script, or a file of the canon a script reads a form from, the sweep searches the fixture files too, before the steps are drafted. It finds each fixture written in that form and the tests reading it, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has a script's files and its tests. The step changing those fixture files and tests names them in its What.

Each area the sweep's assessments find bearing on the design goes where [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) sends it. Where an area goes is decided as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. Where the builder would leave out an area whose Impact holds `changes`, it brings the assessment and its own reading to the user, as an Out of Scope item it recommends. The item is the user's call, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made. The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The answer is a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). An area the user leaves out is taken up again only where the goals or the frame change. No such answer sets an Impact. An area is assessed again only as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has an assessment stand. An area research turns up outside the frame takes the route [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) gives a place outside the frame.

The Frame Outcomes are settled before the draft. The draft is then judged by the Frame Outcomes, rather than the Frame Outcomes fitted to the draft. Work the builder would add as the design goes on is held to the goals, as a review's findings are. Work that no goal reaches is never folded in, however convenient folding it in would be.

An older breach standing in a unit the design rewrites is the builder's to clean, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole) has it cleaned. The Assessed Areas the design changes show the user that cleanup's reach as the frame is agreed. The builder brings each other problem the work turns up that the design did not cause to the user, with the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends for it, and the user decides it. A line of fixes reaching a tertiary finding or place stops there for the user's call, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has it. So no line creeps past the goals the user chose.

#### The Sweep's Bound

A canon design changes none of the application's specs, code and tests, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. Researching them would tell it only the change's impact there, and would cost a reading of them at every sweep. So whether its sweep reads them is a call [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, and this section's table gives the bound each answer sets. The builder recommends the research only where knowing the change's impact on the application could shape the canon change. The choice is recorded as a steer, as [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) has it recorded, and stands where the design's Impact on the Application Specs cites that steer. It holds for every later research of the design.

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

The user confirms a change to the goals or the frame before the builder makes it. Each steer of the set is already recorded when the set closes, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has a steer recorded.

##### The Work After a Set of Steers

Where the work goes on from once a set of steers closes. A proposal the set changes is agreed again before the steps are worked, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has a proposal agreed:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Changes the goals or the frame?

| Changes the goals or the frame? | The work goes on from |
|---|---|
| false | the work in hand, which the builder finishes |
| true | the highest part the set changes, rebuilt with each part resting on it in the order [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts) gives |

#### Whether a Changed Mechanism Serves a Goal

The builder judges a change to a mechanism by the outcome the change serves. A mechanism qualifies when a step changes its states, routes or deciding facts, including a route expressed in prose. The builder judges it from the steps' What and Objectives. It traces the step to an agreed goal through the step's Objectives. The link holds when the changed behavior contributes to the intended result. The Scope must cover the situation in which the changed behavior matters. A Frame Outcome must distinguish the intended result from a failure. One situation and one observable property can cover several mechanisms. Discovering another way to achieve the same result leaves that coverage intact.

At self-review the question is asked of each changed mechanism. The answer goes in the self-review's Trace ([`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace)). At settlement it is asked of a decision drawing findings again, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a cause weighed. The answer goes in the continuing Cause ([`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)). A missed mechanism is a design flaw for the user to triage under [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw). At self-review that call comes before the adversarial round.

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

The builder and its reviewers work for one result, as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has every check on the side of the work. A flaw the builder's own work would have found, left for a review, takes a round to find and another to mend.

The builder names a step's What as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on) has it named. So its own reading sets no part of the design. The builder holds each step, and what it writes, to the rules they apply, as it works.

#### The Order of a Design's Parts

A design is read and built in the order its parts name each other:
- the design's goals;
- the frame's Scope;
- the frame's Assessed Areas;
- the frame's Approach;
- the frame's Frame Outcomes;
- the design's steps, each step after the steps its Depends On Steps names ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on)).

The builder drafts a design in that order, top-down. A rule is stated once, at the highest part holding it, and each part below cites it, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) gives a fact one home.

This section states what a change does, whatever activity makes it. The activities are:
- a set of steers;
- a round's settlement;
- a design reassessment, chosen at the step back or made for a changed foundation;
- a send-back;
- a pass proving the fixes.

The builder makes each change at the highest part the change touches. A change altering what a part decides rebuilds each part resting on that part, in the order a design is built. A patch instead leaves parts built from what the change replaced. The design script's `--show-dependents` lists the parts naming or citing a part, a case of the frame's Scope and a principle of the Approach among them. The builder works from that list. A build tool works the same way, rebuilding each target after the targets it depends on. The cost a rebuild saves is as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it.

The Out of Scope and the Impact on the Application Specs are rebuilt with the parts they rest on. An item of the Impact on the Application Specs goes only where what holds it no longer does: its area's effective verdicts or the original report it cites. What the Impact holds beside its items, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it, changes only where the user's choice to research the application does. A rebuild changes an item of the Out of Scope only by the user's approval, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made the user's call. Where what holds the item no longer does, the builder brings the item's removal or rewording to the user.

A material change at the goals or the frame, one altering what a part decides, is the user's call, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it. It is recorded as a steer, whatever prompted it, one found at [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) among them. A set of steers unbinds no report. Which reports, and so which Misses, bind the design is as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has it.

A change leaving every decision as it stands, a tactical fix or a Refine rewording among them, rebuilds nothing. The change itself begins no phase and sets back no run. A phase begins only as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has one begin. Each run is set back only as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has it.

The builder takes the steps through Design, Refactor, Refine before validation. It takes them through again whenever a change reaches a step, a steer's change among them, before the validation that precedes the next adversarial round. At the apply, it takes what it writes through them.

##### What a Change Reaches in the Research

A change to a goal, or to a case of the frame's Scope, reaches the research by its kind. Every other assessment stands. An assessment names each goal it was made for.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Change

| The Change | A Cold Agent |
|---|---|
| a goal changed | assesses again each area with an assessment naming the changed goal |
| a goal added | assesses each area the goal's Searches match |
| a case of the frame's Scope added, changed or removed | assesses again each area with an assessment naming a goal the case rests on |

#### Research

The user's steers and the Read Assessments of the design's research ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are the design's inputs, standing above it. They feed its goals, its frame and its steps, and no part of the design sets them. What a steer decided changes only as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it revised. Research sets no part of the design but through its assessments.

Research is a check of the design's work. So it is handed off only once the goals are agreed, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has every check follow that agreement. Its assessments feed the goals' later changes.

The builder chooses what to research. It chooses Searches for:
- a rule's reach;
- the frame's sweep, whose Searches and places [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has chosen from the user's own words;
- what restates a change;
- a rule already settling the case of a finding its writer marks a design flaw, drawn from the distillation of the finding's issue as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a reported design flaw confirmed.

The builder chooses the places it knows to read by the reach of its zoom-out ([`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out)). Among those places is the `index.md` row describing each file the design changes, a materialized view of that file ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views)). The plan names that row among the areas it changes wherever the research judges the change makes the row false.

The builder hands the research to a cold agent, as [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment) has a judgment handed off. The cold agent is started with the research brief alone, as [`specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-research-brief) has its blanks filled.

The cold agent records the directly assigned places and their goals in its Reading. It runs the Searches. It checks the assigned questions against the coverage supplied with the brief. It reads the places needing judgment and records a Read Assessment of each area within them, with evidence for every assigned goal ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment)). Each answer records its supporting passages and search facts, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict) has it.

The cold agent locates text by the search alone, each lookup a Search its report records. A check can then run the lookup again or read it. A lookup made outside the search is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches. A file read whole is reading, not a lookup. The cold agent reads no working file its brief does not name.

The builder takes in a research report, and the design script's refusal of its research, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder designs from the assessments, stating a step's Objectives from them. So the builder's context holds what bears on the design, and none of the text that does not.

A search by meaning is asked as a statement a rule might say, never as a question. A regular expression is written only to find a flaw in formatting or structure, in research as everywhere.

Whatever else the builder reads, the canon it applies, a review's report or a finding's evidence, is its own reading. It sets nothing.

##### The Search a Question Takes

Where research asks a question this section's table names, the builder chooses its Search by the kind of search [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) makes for it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Question

| The Question | Its Search |
|---|---|
| the places citing a place | a search for citers |
| a word, a phrase or an identifier, in whatever form it takes | a search by terms |
| a rule or a fact that may be said in other words | a search by meaning |
| the code holding a structure | a search of code structure |

##### Shared Research

The builder may share research among several cold agents. It divides the research by area. Research divided by goal, or by any other line, can put one area in two shares, since one place bears on many goals. Each agent is given its own disjoint set of places, its brief naming it no place of another share. Each writes its own report. So the design takes in their union with nothing to reconcile.

Each agent runs each Search narrowed to the paths its share's areas lie in. A search is narrowed by path alone, so a file two shares divide by sections is a path of both. The agent records the Search as it was asked, with every place it gave. The agent assesses the areas of its own share. A place its Search gives in an area of another share is that share's to assess. The union is held as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has the binding research read together.

##### How Long an Assessment Stands

The first sweep judges each area for every agreed goal. Later research judges the goals its brief assigns to each directly named place and search. A verdict stands until research replaces the verdict for that exact area and goal. Each other goal keeps its verdict and original source. A new area or goal has its first assessment when research reaches it, including when settling a finding.

At a design reassessment, the builder and the user agree the rebuilt goals. The builder establishes which earlier verdicts and searches remain eligible under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area). It sends uncovered questions and changed evidence to cold research.

A replacement requires a cause, coming through a steer or finding. The causes are:
- a change at the goals or at a case of the frame's Scope, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](#what-a-change-reaches-in-the-research) has a change reach the research;
- the frame's agreement, as presented or adjusted. Research made before the frame cannot judge an area by decisions the frame has yet to make;
- a finding showing the area's assessment wants a new perspective. The finding is a review's finding, or a finding its writer marks a design flaw, whoever wrote it. A finding marked a design flaw shows it of each area the research confirming it reaches.

A step's revision, and a round's settlement leaving the goals and the frame's Scope as they stand, assess nothing again but on such a finding.

The frame names which areas a cold agent assesses again. The builder's brief names the cause. The cold agent records it in Assessed Again For on the replacing Goal Verdict for that exact area and goal ([`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict)). Before take-up the builder reads the hand-back preview to confirm which verdict each replacement supersedes. A cause counts only where the earlier verdict for this area and goal could not have weighed it, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has a cause count. The design script refuses a replacement for an area and goal without a qualifying cause. The research making the replacement is then made again before it binds. Research handed off while a round is settled names that round's report among its Earlier Reports, beside the reports binding the design. Shares one hand-off makes give each other no cause.

The frame freezes at the plan's approval, as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has a change to the frame undo the approval. An area assessed after that approval reaches the design through the finding the research was made for, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has the finding's places read.

#### The Zoom-Out

The builder zooms out to find how far the rule the change touches reaches, every other place stating the fact a fix changes included. Each correction has a reach of its own, and the builder checks that reach before it relies on the correction.

Before the plan's approval, the builder zooms out before it states a step's outcome. It zooms out too before it makes a fix to a step in settling a round. That zoom-out is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done.

At the apply, the builder zooms out before it writes. It zooms out too before it makes a fix to text it wrote. It reads fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read, each area assessed other than `none` that bears on what it writes: the areas the step's What names, which it changes, and the Assessed Areas holding `applies`, which it follows. That zoom-out is no research. A Read Assessment, filtering for relevance, replaces none of its reading. Reading more costs only time and tokens, while reading too little costs the specs and what is built from them.

The zoom-out reaches:
- around: the parent of the section holding the change, whole, the section's siblings among it. Where the section is a top-level section, or the change sits in a file's text before its first section, the zoom-out reaches that section or that text, with the sections on either side of it;
- up: each ancestor's text before its first child heading, among them a file's text under its title, before its first section heading;
- across, by citation: every passage elsewhere citing the file whole, a section or a part the zoom-out reached around, or an ancestor of the section holding the change;
- across, by wording: every passage elsewhere still stating, in the wording the change replaced, what the change changed, whether or not that passage cites anything. Such a passage is found as [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording) has one found;
- in code or a script: the unit holding the change, the units it calls and the units that call it.

The zoom-out reaches around and up from each passage it reaches across, and no further.

#### A Rule Written Whole

At the apply or in a fix, the builder writes the rule within the areas a step names whole, however much text that takes, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has a change made.

The builder cleans each unit the apply rewrites of its breaches of the canon's current rules. It cleans no text outside that unit, whatever its zoom-out reads. How a rewritten unit is read for its breaches, and what becomes of a breach a targeted audit meets outside such a unit, is as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has it. Cleaning that writes only what the canon already decides is made as the unit is written. Cleaning that needs a decision is handed on, and blocks nothing.

#### Tracing a Mechanism

After the apply, the builder traces each mechanism the apply wrote that has states or routes, such as a State Machine, a DAG or an Algorithm, through every path it allows, every way into each state of a State Machine among them. It traces from the applied text, before the post-apply review. A plan's Objectives hold no construct to trace ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)). A step's Draft binds nothing, so the mechanism traced is the one the apply wrote, whatever a Draft held ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft)). The builder judges each path first against the rules its construct's definition gives ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)), and then against the Frame Outcomes and the goals. The post-apply review traces the same mechanisms again, cold. It judges each path the same way.

Before the adversarial review, the builder judges the coverage of each mechanism the steps change, as [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) has it judged. It records each trace in its self-review's report, as [`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace) has a trace recorded. A path left untraced is the next review's finding. Finding it first costs less than the round that would find it.

#### The Self-Review

The builder makes its self-review when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has it made. Its passes are made as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs them.

Before its other checks, the builder asks each question [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: miss's question]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) requires of its self-review. It reads each file fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read. It reports each thing it finds as a Finding quoting its evidence, as the review that follows reports one ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)).

Before the plan's approval, the self-review reads what the review that follows reads. That review's record in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) cites the Work setting what it reads. The self-review also makes that review's judgments, as its section sets them. When judging steps, it starts with the structure, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has the structure judged. It counts the constructs each step creates or updates, for whether each owes a Draft, as that review counts them. It reports as a Finding each passage written in a form that [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) does not give it. It records the evidence [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires for the point it reached.

At the apply, the self-review judges whether the applied work delivers what the design set out to. For each goal, step Objective and Frame Outcome, the builder reads the applied work as it stands and records the places that deliver it, as [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has the record kept. The builder's context holds the building, so the outcome it answers for is the one it built for. It runs the construct checks of the skill writing the design on the applied text. What the self-review leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left.

Each pass proving the fixes after a check runs over the scope [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) gives a pass. Its Reads hold that scope. Its traces and its differential tests run over it. The builder fixes each flaw and each harmful nit a pass finds whose fix [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the builder. Every other fix goes to the user, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a pass's finding settled. The pass still reads each place a Miss of the phase names and makes each other Builder Check required of it.

Beside the judgments of the review that follows, the self-review makes the checks only the builder makes, each as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it, where that table requires it. In the first self-review of a major version, the builder records the reading of the Problem it made before it proposed that version's goals, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has that reading made. Once a round's change is made, the builder reads each place named by a Miss ([`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss)) the phase's record holds, this round's among them where the record holds its report. That miss shows what the builder's reading lacked. It traces each mechanism as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it. For code, it runs the local environment's tasks, as [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments) sets.

Over applied work, the design script establishes current results for the affected tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) as it validates the report of the self-review and of each pass proving the fixes. It does so only after the semantic review and the test-independent checks pass. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) sets what a design's changes run. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/skills/authoring-a-skill.md#script-checks) sets what keeps the report from being stamped and where each run's result is written. The builder makes and records each differential test as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: differential test]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it.

The builder records each reading, search, trace and test in its report, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has it. The report is validated and stamped as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it. `--log-entry` then appends the self-review's entry, reading the stamp and checking the report no further. The builder takes in what each script check and each test reports or refuses as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

##### The Self-Review's Script Checks

Which checks of the design script a self-review runs depends on the work it reads. The report's Script Output holds what they gave.

Before the plan's approval:
- `--check-cited-headings`, for each citation the design makes;
- `--check-scope`, for each place a step's What names against the design's Scope;
- `--show-reach`, for the reach of the wording the design retires, where the design records Retired Phrases and its steps are judged.

Over applied work, each pass included:
- `--check-constructs`, for each construct a changed file holds;
- `--check-work`, for what the steps call for;
- `--check-retired-wording`, for wording the design retires that still stands ([`specs/methodology/working-files/retired-phrase.md § Retired Phrase`](/specs/methodology/working-files/retired-phrase.md#retired-phrase));
- `--check-changed-files`, for any file changed that is none of the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).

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

The builder hands a judgment off to a cold agent it briefs, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`](#check-roles) has the judgment made. The cold agent reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets, and only the items the builder names. The cold agent judges each item against what the builder names it with, its text at the baseline or the home it cites. The cold agent gives a verdict for each. Research is among these judgments, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has it done. A question of what the text's author meant goes to its author, the user for what a specification decides, never to the cold agent.

The brief holds what the text's own reader would have. It cites [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) for the parts of a report the cold agent writes and how it checks them. The brief states no part of the report's form.

A summary of a file or subdirectory is made for an `index.md` row at a design's apply. [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) sets when one is made. The cold agent making it is started with the brief [`specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-summary-brief) holds.

Whatever the cold agent hands back, the builder takes it in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. A report moves from hand to hand as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it.

#### What a Cold Agent Hands Back

The work handed off decides what the cold agent hands back to the builder. A report takes the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Work \
**Input Values:**
  - The Work: "research", "another judgment", "a summary"

| The Work | Handed back |
|---|---|
| "research" | a report written from [`specs/methodology/working-files/checks-report/research-report-form-template.md`](/specs/methodology/working-files/checks-report/research-report-form-template.md) |
| "another judgment" | a report written from [`specs/methodology/working-files/checks-report/judgment-report-form-template.md`](/specs/methodology/working-files/checks-report/judgment-report-form-template.md), which the brief names |
| "a summary" | the summary itself with no check report, the return recorded under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) |

### The Adversarial Review

When the builder judges the work optimal, a cold agent reviews it, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the adversarial review]`](#check-roles) has the review made. The reviewer is never the builder. Re-reading your own work re-reads what you meant. The reviewer reviews as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)). It reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. The reviewer derives no solution of its own to the design's problem.

The reviewer reads the whole design. The decision at launch determines the reading, even if the design changes before hand-back. Until joint agreement, the reviewer judges the proposal, including the assessments and research on which its decisions rest. Any retained steps are history. Once the steps are drafted for the standing agreement, the reviewer judges them against that agreement. The reviewer reads the design's steering decisions as the record of how the user shaped the design. It holds the design to its directives and reads its agreements as how the design came to be, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) has the reviews read each.

For the proposal the reviewer reads the places the assessments identify. For the steps it reads the files the steps reach, and the specs or code they rely on, the canon's or the application's, as they stand. While kept changes stand, it reads the files as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back) has them read.

For the proposal, trace each problem and directive to the goals and each goal through the cases, principles and outcomes. Check each promise in reverse against the goals and research. Report both a need left unanswered and a promise whose reach lacks support. Judge these decisions without assuming how a step might implement them. The same tests apply after adjustment. A material change to the grounds for a decision reopens it even where the wording stands. Confirming evidence leaves it settled.

For the steps, the reviewer judges the plan's structure first, by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks), [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks) and [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1), asked of every step Objective and Frame Outcome. A round any of them fails reports those findings alone and judges the design no further. Its reviewer writes in its report's Title the field Stopped At, holding `the structure`, as [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) has a round stopped at the structure marked. A plan whose parts do not hold together fails whatever the rest of its design says, so a round reading the design's whole reach would spend itself on a design that must change first.

After the structural checks, the reviewer tests the steps individually and together. It traces each agreed outcome through the cases it covers to the Objectives that deliver it. It tests each step against the agreement for commitments that exceed it. It confirms or denies too that the steps' Objectives let the implemented design be validated as accomplished. It reads each step's Draft verbatim against the step's Objectives and the frame, for whether the means it works out reaches the outcomes they state. It marks a finding on a Draft as it marks every finding. It judges each Draft by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1). It judges each step by [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/working-files/design-plan-step.md#semantic-checks-1), counting the constructs the step creates or updates. It reads each Draft by [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks).

For either reading the goals are the yardstick and the frame their context. The reviewer judges the work available at that decision against the canon's rules over the design's own composition, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) holds every review to them. It looks hardest where the design decides. Defects concentrate there. It takes the design through the Design, Refactor, Refine process again, looking for Rube Goldberg machines and Potemkin villages ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

The reviewer holds the change each step plans to:
- [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks);
- [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks);
- [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4);
- [`specs/AGENTS.md § Constitutional Principles § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/AGENTS.md#semantic-checks-1), where the change admits a constitutional principle.

It holds each round's change to the same checks, the first two where it can read what the change replaced. It holds each fix made for a finding of a check, where it can read the finding, to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3). It holds the record of how each finding was settled, where it can read that record, to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3).

The reviewer holds the plan as it stands to:
- [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks);
- [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2), for each passage;
- [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3), for each passage;
- [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks);
- [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks), for the Problem and the frame.

The reviewer judges each goal's form, by [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks) and [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks). It records each judgment as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) requires. It challenges whether the goals reach what the problem needs. It judges each goal as the design's Out of Scope bounds it. So a goal with a stage handed on is judged delivered as far as the design's stage. A finding arguing that a goal misses what the problem needs or reaches past it, or that the frame misses a place, is sorted as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) sorts it.

The reviewer judges every Scope case, Approach principle and Frame Outcome by [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks). It records each result under [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment). The judgment is grounded in the wording as read and the commitments the user made. It tests a restriction introduced to settle a finding on the same terms as one present from the start.

The reviewer judges the links to goals, and, when reviewing the steps, the Frame Outcomes against them. It judges the frame's Assessed Areas. It judges the design against each whose Impact holds `applies`. It judges the design's other parts against [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document):
- the Out of Scope, for naming no other working file;
- each item of the Out of Scope, for meeting its bar, by [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#semantic-checks);
- in a canon design, the Impact on the Application Specs, for holding what the section has it hold.

Whether each citation in the design resolves, and whether the places the steps' What names lie within the design's Scope, are script checks the builder ran, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks`](#the-self-reviews-script-checks) has them run. The reviewer judges whether each cited section states what the design has it state.

The reviewer judges the form of each construct by the criteria [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) sets. It tests what the plan decides, and the constructs its Drafts hold, for faults of form:
- data the plan decides a check is to read, with no check of it decided, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has every rule checked;
- a record type decided to hold more than one kind, as [`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form) has one hold one kind;
- a name the plan decides or keeps that says less than what it names holds, whether it names a field, a state, a table, a file or anything else. A definition's name is held to [`specs/methodology/modeling-constructs.md § Defining Constructs § References and Names`](/specs/methodology/modeling-constructs.md#references-and-names) too.

The reviewer tests no construct the apply has yet to choose that no Draft holds. A steer bounding the design's size bounds what the design includes, never the form the canon gives what it keeps.

The reviewer researches nothing. It redoes no sweep. It assesses no area again. Where it holds that the frame misses a case, it raises a finding from its own reading, within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) gives it. It judges an implementation flaw by the frame and the canon.

The reviewer edits nothing. It groups its findings by the decision of the design each touches. It marks each finding a design flaw, an implementation flaw or a nit ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), to be settled as [`§ Design, Refactor, Refine § Converging, or Not`](#converging-or-not) has it. It weighs each finding before reporting it, as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) has it. Each finding quotes its evidence from the files as they stand. Each names what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. The reviewer reports anything else it would want different as a review observation, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) has it.

The reviewer writes its report in the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives a review's report, from [`specs/methodology/working-files/checks-report/review-report-form-template.md`](/specs/methodology/working-files/checks-report/review-report-form-template.md). It checks its parts before handing the report back, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#which-action-checks-a-part) has a cold agent's part checked. The report moves from hand to hand as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder judges each finding's evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it. It settles an adversarial review's findings as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it.

#### A Passage the Change Leaves False

A passage outside the steps' bound that the change leaves false is the work's breach. How it is fixed is as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has it. Whether such a passage is the adversarial review's finding is decided by its answers to the questions:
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

What follows a settled adversarial round, and whether the review converges at it, is decided by the round's answers to the questions:
- **Finds a design flaw?** Whether the round finds a design flaw, as the user triages it.
- **Revises the decision?** Whether settlement changes the proposal, its grounds or the steps being judged.
- **Stopped at the structure?** Whether the round stopped at the structure, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has a round stop.
- **Only harmless nits or nothing?** Whether the round finds only nits the builder judges harmless, or nothing.

For a completed round, the decision before the user is agreement on the proposal during framing and approval of the plan after drafting. An unresolved gap in the proposal prevents agreement. A further round offered to the user concerns the same decision. Which work a round on a revised decision reads first is as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval § A Change Once the Review Ends`](#a-change-once-the-review-ends) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Finds a design flaw?, Revises the decision?, Stopped at the structure?, Only harmless nits or nothing? \
**Annotations:** Why

| Finds a design flaw? | Revises the decision? | Stopped at the structure? | Only harmless nits or nothing? | Follows | Another Round Offered | Converges | Why |
|---|---|---|---|---|---|---|---|
| - | true | - | - | another round on the revised decision | false | false | No round has read the decision as it now stands. |
| true | false | - | - | another round | false | false | |
| false | false | true | - | another round, which reviews its fixes | false | false | A structural stop leaves the reading incomplete. |
| false | false | false | true | the user, for the decision in hand | true | true | |
| false | false | false | false | the user, for the decision in hand | true | false | |

#### The Plan's Approval

The user's approval of the plan ends the review too. The user may approve the plan wherever one stands, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) has a plan stand: in any state of the work, before any round or during one, the step back among them. The state in hand finishes its own work. The design then goes on to its validation as that section routes it. Where no plan stands, nothing can be approved. The builder says so to a user who asks. A round still running or being settled has each of its findings settled, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has a check settled whatever moves the work on.

The approval is logged as a `plan-approval` entry ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). Once the entry is stamped, the design is approved. The approval authorizes the apply's writing, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has it. The builder applies the plan on the user's go-ahead, given with the approval or after it. The apply may begin only as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lets it. It takes the order [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) gives.

##### A Change Once the Review Ends

A revision cancels approval of the work it changes. A send-back follows [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design). For a change to a decision after review, the earliest affected decision sets the next reading.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reaches the goals or the frame?

| Reaches the goals or the frame? | Next reading |
|---|---|
| true | the revised proposal, followed after agreement by the steps |
| false | the revised steps against the standing agreement |

### The Post-Apply Review

Once the builder has written the plan's text or code, a cold agent reviews it as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)). [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](#check-roles) sets how the review is made. The reviewer reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. The review asks whether the applied work, read as it stands, delivers what the frozen plan set out to in the areas the design changed. Agreement with the plan's words is no answer. A decision of the design plan whose outcome fails is a finding, even where the applied text carries out its step as written.

The reviewer reads the design first, before the applied work, all of it but its steps' means. It skips each step's Draft under [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft). It reads a step's What for the places the step names. It reads a step's Why only to place a finding. So before the reviewer reads what was written, it knows what the design set out to deliver and what the design left out. It then reads, as they stand:
- the reach [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out) gives from each section the apply wrote in, or each unit in code or a script;
- each place a step's What names, whether or not the apply changed it.

The apply's changes, read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has a design's changes read, show the reviewer where the changes lie, across every apply and each fix made in place. They bound none of its reading. For a Refactor and Refine cycle, the reviewer reads the files at the cycle's baseline too.

The reviewer judges, in order:
- whether, in what it reads, each step's Objectives hold, the standing Objective ([`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)) among them;
- whether the applied work changes nothing but the design's changes;
- whether each Frame Outcome holds, by [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1);
- whether the applied whole delivers the design goals, each judged within the Out of Scope as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has a goal judged;
- whether each mechanism [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has the builder trace holds when the review traces it again, cold, as that section has each traced and each path judged. The reviewer reports as a finding, quoting the path, each path that breaks a rule of its construct, a Frame Outcome or a goal;
- whether each fix made for a finding of the applied work, in a file of a scope the check's record reads, holds to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3);
- whether the record of how each finding of an earlier round over the applied work was settled holds to [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3).

The review judges no goal or frame decision for whether it was the right one. Every round makes every judgment. No judgment stops at a failed outcome. What the review leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left. The reviewer reads the work cold, and not the self-review's record of where the work delivers each outcome.

The criteria are the applied changes against each step's Objectives, the Frame Outcomes, the design goals, the design frame, the specs, and the canon's rules the review's record lists in its Runs, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) holds every review to them. The reviewer runs the script checks by the `--check-work` of the skill writing the design, the construct checks among them. It reads a change that a `direct-edit` entry logs as the builder's writing. It reads a change in a `user-edit` entry's places as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has it read.

The reviewer marks each finding as the adversarial review marks its own, quoting its evidence and naming what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. It places each finding as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. It weighs each finding as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) has it. It reports anything else it would want different as a review observation, as the adversarial review does. It writes its report, and checks its parts, as [`§ Design, Refactor, Refine § The Adversarial Review`](#the-adversarial-review) has the adversarial review do.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder settles each round as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it. A finding may show an outcome failing that the self-review's record claimed the applied work delivers. That finding shows a miss of the builder's. Its Cause's Misses name the record, as [`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss) has a miss recorded. A finding outside the steps' bound is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it. So is a finding on text whose migration the frame hands on. What follows the round's settling is [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)'s.

#### Placing a Finding

Where a finding over applied work lies, and what follows from it, is as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) has it. The finding's record holds its place as [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) names it.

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

What the commit rests on is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) credits each audit. An audit of the specs handed back with judgments unanswered counts toward the commit only once the user accepts it, as [`§ Design, Refactor, Refine § An Audit § An Unfinished Audit`](#an-unfinished-audit) has the choice.

The model and the effort an audit runs at are as [`§ Design, Refactor, Refine § Each Review's Model and Effort`](#each-reviews-model-and-effort) has them. What its script's checks run over is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has a script check read.

Run by the user, an audit's report is the user's to read. Run by the builder in a design's apply, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs it, its report is the builder's. The builder knows what it changed and why. It takes the report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder judges each finding's evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a round's judged. The builder reads each finding against the diff of the files the apply altered, as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has a finding read. By that reading it triages each finding as caused by the design or not. The triage names each of the run's findings in the Audit Findings of the Finding settling it, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#an-audit-runs-own-report) has it. The builder sifts each review observation the run's report holds, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has one sifted. It never triages an observation as caused or not. The builder marks each finding the design caused as the post-apply review marks its own, a design flaw, an implementation flaw or a nit. It places each as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. Each finding is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it.

An audit of the specs is run as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has it, and its script writes its report. The code audit's auditor places its report, validates it and returns it as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`](/specs/methodology/working-files/check-evidence.md#audit-hand-back) has a report handed back.

#### What an Audit Is Given

Whoever starts an audit gives it what the run needs beyond its task. What that is, is decided by its answers to the questions:
- **In a design's apply?** Whether the audit runs in a design's apply.
- **The Audit.** Which audit runs.
- **Targeted?** Whether the run is targeted, and not full.
- **A full code audit stands?** Whether a full code audit of the same apply still stands, as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has one stand.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** In a design's apply?, The Audit, Targeted?, A full code audit stands? \
**Input Values:**
  - The Audit: "the audit of the specs", "the code audit"

**Why:** One run can need several things. Written Unique, each row would list every one its run needs in one cell.

| In a design's apply? | The Audit | Targeted? | A full code audit stands? | Given |
|---|---|---|---|---|
| true | - | - | - | a unique report destination that reveals no design identity or change details |
| - | - | true | - | the base revision |
| - | "the code audit" | true | true | the report of that full code audit |
| true | "the audit of the specs" | - | - | the sub-scopes the user settled, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-a-design-settles) has them settled |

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

In a design's apply, the builder takes the user's choice in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records the choice in an `audit-unfinished-call` entry as the user gives it, under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). What a choice to run again does to the handed-back run is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) has it. While the autopilot is enabled the choice stays the user's, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call it leaves stop the work.

An audit run outside a design hands its report to the user. The user makes the same choice there. No entry records that choice.

### Converging, or Not

A hard problem can take many review rounds. The runs count them, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has each run counted. A finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps, whether an adversarial review's, a post-apply review's or an audit's, is a design flaw, an implementation flaw or a nit. A flaw is always named a design flaw or an implementation flaw. When the adversarial review converges is set by [`§ Design, Refactor, Refine § The Adversarial Review § A Settled Round`](#a-settled-round). What follows a check after the apply is set by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). Whose call each verdict is, [`§ Design, Refactor, Refine § Who Decides`](#who-decides) says. Where a round's flaws are settled depends on how the round ended, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. A round that makes a change settles its flaws by that change, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh by the Goals`](#weigh-by-the-goals) has it. A round's settling ends as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it end. The round's change and its proof follow, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### A Design Flaw

Design flaws ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) include:
- a goal that misses what the problem needs or reaches past it;
- a goal failing its form ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal));
- a place outside the frame that [`§ Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](#a-place-outside-the-frame) makes a flaw in the frame.

The approach must reach each goal. Its Frame Outcomes must judge them. See example [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw § Example of selecting a measure that misses the goal`](#example-of-selecting-a-measure-that-misses-the-goal).

A finding its writer marks a design flaw, whoever wrote it, holds that mark only until the builder confirms it, since its writer read within a check's narrow scope. The builder takes the finding in first, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Before settling the finding, the builder distills its issue in logical terms: the thing the issue is about, each condition it holds, named as the canon names that condition, and the outcome in question. The builder hands research chosen from that distillation to cold agents, the finding its cause, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has that research handed off. The research searches the canon, and the application specs governing the design, afresh for a rule already settling the case. A search stated in the canon's own names finds the rule settling a case where one stated loosely misses it. The builder has no recall of the canon to make up for the miss.

The builder then confirms the finding's verdict from the cold agents' assessments. No cold agent makes the call. What decides the verdict is where the finding's fault lies, as the glossary ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) places the fault of each flaw:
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

[`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) sorts the finding by its confirmed verdict. The builder brings each confirmed design flaw to the user after the round with a recommended change. The change is to the frame's Scope, Approach or Frame Outcomes, or to a goal where [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has a goal changed. Where the flaw is a problem the design did not cause, standing on its path, the change the builder recommends is the route [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends. The recommended change reaches the goals, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) holds every recommendation to the goals. The user triages each confirmed design flaw, whoever uncovered it, the one writing the text or one reviewing it, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it. A finding confirmed other than a design flaw is never brought to the user as a design flaw.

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

Judge an implementation flaw ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) against the agreed scope, the governing rules and the files it must keep in sync. See example [`§ Design, Refactor, Refine § Converging, or Not § An Implementation Flaw § Example of omitting an agreed case from the steps`](#example-of-omitting-an-agreed-case-from-the-steps). Whether a wording rule's breach is one is as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it. Where a round follows, the reviewer's next round checks the fix of an implementation flaw settled before the approval. Otherwise the post-apply review checks it. An implementation flaw found before the approval, by the post-apply review or by an audit, is settled by the check finding it:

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

The scope includes canceled orders. The steps process only completed orders.

#### A Nit

A finding that the work breaks a wording rule is a nit ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) wherever the passage still holds its one intended meaning. This holds before the apply and after it, whichever check finds the breach and however its writer marked it. Breaking a wording rule is never by itself the harm of contradicting the canon that [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) names. Where a reader can read the passage another way, the contradiction that other reading states is the finding's harm. The finding is then marked a flaw.

A nit is feedback, taken in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the builder judges it. Whether a nit is harmful is the builder's judgment, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. A nit is harmful where leaving it would harm the applied files or what is built from them. The builder marks a harmful nit an implementation flaw, and no other nit. A harmless nit is like lint on a moving blanket protecting an item in transit. The lint will not harm the item. Lint on the sterile cloth that holds a surgeon's scalpels is different, because it is not healthy for the patient. A harmless nit counts in no run. It sends the work through no further cycle.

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

Each run is counted apart. The design script counts the runs of flaws and the run of send-backs from the design's log ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review)). The builder counts the run of passes as it makes them. Each count a run holds is read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read.

The runs of flaws count every adversarial round by the design flaws and the implementation flaws its report holds, whatever ended the round. A round run to its settling counts. So do a round a set of steers ends, a round the plan's approval ends, and a round cut short once its report is handed back. The flaws of a report cut short still count, though the report binds nothing. A round's design flaws are counted by the user's triage. A finding the user judges wrong counts toward no run, as [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) has a finding set aside counted. A round stopped before it hands anything back has found nothing yet. So it counts toward no run and sets none back.

Each run is set back to zero by its own events, and by nothing else:
- **A run of flaws.** A round finding no flaw of its kind sets it back. So does the step back reached from the adversarial rounds, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § Where a Design Steps Back`](#where-a-design-steps-back) has it. A design reassessment sets back both runs of flaws, whether or not a step back came before it, since the runs count the rounds of the design's current major version alone.
- **The run of send-backs.** The design's apply reaching awaiting the commit or applied sets it back. So does the step back reached from the applies.
- **The run of passes.** Entering proving the fixes from any other state sets it back, the choice after the passes among those states.

So a run of flaws carries across a send-back, whether the send-back goes to framing or to drafting. Each run of flaws has its length weighed wherever a round's settling ends. Ending a round sets back no run, so a round a set of steers ends can complete one.

The run of send-backs and the run of passes are the only runs counting an apply's cycles. An apply sent back because the design came to name an unfinished design is no failure of the plan. So it counts in no run of send-backs and sets none back.

Each run's length is a Fact of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts), its Initial Value:

**Reference Key:** Run \
**Required:** Counts, Length, At Its Length

| Run | Counts | Length | At Its Length |
|---|---|---|---|
| the run of design flaws | adversarial rounds in a row that each found a design flaw | `design flaw run length` | the design is not converging, its goals or frame wrong past what its rounds can mend |
| the run of implementation flaws | adversarial rounds in a row that each found an implementation flaw | `implementation flaw run length` | the design's steps are not converging |
| the run of send-backs | applies in a row that each ended with the design sent back other than for a dependency, whichever part of the design the send-back's findings reach | `send-back run length` | the plan is not converging on what can be applied |
| the run of passes | passes of the builder's self-review in a row after the apply that each found a flaw or a harmful nit | `pass run length` | the fixes are not converging, and the design plan rather than the applied work may be wrong |

Each length is a rule of thumb, the longer length of the run of implementation flaws among them. People usually give something three tries and then ask for help from someone who can give it. Without a stop, an agent spends time and tokens on round after round and never looks for why the design is not converging. The user does not know of it and cannot help. Repeating the work is brute force, where taking a step back helps. The user is an important member of the team. The stop gives the user the chance to remove the friction that keeps the design from converging.

##### A Run at Its Length

Where a run brings the step back, the builder makes no further fix inside the design's goals and frame. The builder takes in the findings that completed the run as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. A run of flaws that brings the step back cuts its completing round short. The builder triages that round and records the cut, as its report states at its triage. That round makes no change. Its findings go where [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sends them. A run of send-backs leaves no round to cut short. The step back takes the plan as the send-back left it.

A run of passes brings the user a choice of its own. Accepting the last pass's fixes is among the choices [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) gives. Perfect work is rarely reached at a cost worth paying.

What follows a run reaching its length is decided by its answers to the questions:
- **The run.** Which run reaches its length: a run of flaws, the run of send-backs or the run of passes.
- **Blocked?** Whether a dependency limits work under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what).
- **Approval ended the round?** Whether the plan's approval ended the round completing the run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The run, Blocked?, Approval ended the round? \
**Annotations:** Why

| The run | Blocked? | Approval ended the round? | Follows | Why |
|---|---|---|---|---|
| a run of flaws | true | - | the round's settling, then the work [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) leaves a blocked design | a dependency permits proposal review and prevents a step back |
| a run of flaws | false | false | the step back | |
| a run of flaws | false | true | no step back | the approval is the user's call the step back would ask for |
| the run of send-backs | - | - | the step back | |
| the run of passes | - | - | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | |

##### Where a Design Steps Back

The step back ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is reached by a run of flaws or of send-backs reaching its length, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](#a-run-at-its-length) has it. It is reached too by the user's word, given while the design is in-progress, approved or applying. The user gives that word directly, or as the choice to step back after passes that did not converge. The step back is recorded as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it recorded. The builder takes in the findings or the user's word that brought it to the step back as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

The step back sets back the runs of what it is reached from, whatever the user decides there. Reached from the adversarial rounds, it sets back the runs of flaws. Reached from the applies, it sets back the run of send-backs.

At the step back, the work still open is stopped or continued on the user's call, as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has work at a set's close stopped or continued. Where a run reaching its length brings the step back, a check still running is cut short. A check stopped or cut short has its findings settled and its entry appended where it handed back a report, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has a check settled. Its report states how it ended. Its findings go where [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sends them.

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

##### The Decision at the Step Back

The builder brings the user its recommendation for the step back. The recommendation serves the goals as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has every recommendation serve them. The user decides between:
- **A design reassessment: a rescope, a split or a different approach.** It revises the design's bounds, never going on inside them, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](#a-design-reassessment) has one made.
- **The plan's approval.** It approves the plan as it stands. It takes the design straight to its validation, as [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has an approval given.
- **Abandoning.** It ends the design.

The builder offers reassessment or abandonment. It offers or recommends approval only after both readings of the current steps. The user's own right to approve a standing plan follows [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval). A set of steers given at the step back is none of these decisions. It is acted on as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set acted on in any state.

Where the run of design flaws reaches its length, alone or beside another run, the builder recommends a different approach by default. A recommended reassessment names the assumption or decision to change, and why that change should break the pattern and let the work converge. It includes the change to the frame, or to a goal where [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has a goal changed.

The builder's recommendation on the work still open follows its recommendation for the step back. Where it recommends a design reassessment, it recommends stopping the work. The earlier reports then bind nothing. Where it recommends the plan's approval, it recommends continuing the work.

##### A Design Reassessment

A design reassessment chosen at the step back is made in two parts, the diagnosis, then the rebuild.

**The diagnosis.** The builder collects the design's flaw set. The set holds every finding a Settlement of the design's checks keeps as a design flaw or an implementation flaw, a nit marked harmful among them, across every kind of check and every major version. The findings of a report cut short are among them. A finding set aside is not. The builder judges whether each flaw still applies to the design as the step back left it. Where a later change fixed a flaw, the builder judges why the flaw no longer applies. It reads every flaw of the set together for their root causes, a flaw a later change fixed among them. A fix that removed a flaw can leave its cause. The diagnosis examines:
- the bounds of the frame's Scope and of the research;
- the assumptions of the frame and of the Approach;
- whether repeated fixes addressed symptoms;
- for an apparent conflict between steps and frame, what the user would lose under a different means, a restriction inherited from an earlier fix among them;
- why each earlier diagnosis failed to settle the cause.

The diagnosis is recorded as [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis) has it. The design's `design-reassessment` entry names it. That entry starts a major version of the design ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)) before the rebuild's goals are agreed.

**The rebuild.** The design is made afresh from its Problem and its Source, as if a new design were spawned with what the old one learned. It answers to the design's steers as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) has a design reassessment answer to them. Its goals and its frame are drafted, checked and agreed as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them. What the earlier research settles, and what goes to research again, is as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has it. The builder's self-review before the rebuilt design's first adversarial round records what in the rebuilt design answers each root cause and each flaw, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: diagnosis answered]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded.

Every change made to that point is open to removal or adjustment. The design's uncommitted changes are kept as a send-back keeps them ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)), as the draft the rebuilt plan's apply revises or removes. The rebuilt design's runs of flaws count afresh, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has them set back. So do its lines of fixes, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](#a-findings-order) orders a finding landing on an earlier major version's change. The reassessment changes nothing in a design naming this one, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a named design made afresh.

**A changed foundation.** A design reassessment is made too where a design's foundation has changed. It takes no step back and no diagnosis, since no flaw of the design caused it. A design whose goals are agreed takes one as it is freed from a name of a finished or gone design, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has a design freed. Its `design-reassessment` entry states that cause. The user chooses nothing there. Each check of the design whose settling has not ended is cut short, on no call of the user's, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. The rebuild is made as one chosen at the step back is, with no diagnosis to answer.

##### A Check Continued at the Step Back

A check the user continues at the step back neither holds up the user's act nor is settled before it. The user's act moves the design on at once. As the check hands back, the builder takes its report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It then settles the check in whatever state the design is in. A check of a design the user abandons is the exception. It is stopped with the design, and nothing of it is taken in or settled. What becomes of the check is decided by the user's act:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The user's act \
**Input Values:**
  - The user's act: "a design reassessment", "the plan's approval", "abandoning", "a set of steers"

| The user's act | The Check |
|---|---|
| "a design reassessment" | cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| "the plan's approval" | its round ended, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| "abandoning" | stopped, its findings going nowhere, since the design it checks has ended |
| "a set of steers" | taken as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set take a running check |

### Each Review's Model and Effort

The adversarial review, the post-apply review and an audit in the apply each run on a model and at a reasoning effort ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The user chooses the model and the effort as two separate choices. The user makes both once for a design, before the design's first adversarial review. Where the user's approval ends the review before any round, the user makes them before the design's post-apply review instead. The choices are kept for each later review and audit until the user changes them.

The effort is light, medium or high. By default, a review runs on the model the agent runs on, at the effort the design's Scope gives the review's phase, before the apply or after it ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). The user chooses the effort as that default or as one level for every review. A model other than the agent's own can see past a blind spot that a reviewer on the same model would share. A higher effort costs more. Neither changes what a review or an audit reads, nor a review's brief.

Both settings are applied as [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort) has them. The review's entry in the design's log identifies the model and effort supplied at launch or managed by the agent, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it.

### Direct Edits

An edit applied directly that changes one of a script's files runs the script's tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) before the user approves the edit. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) names a script's files and sets what a change holding one runs, the checks made with a run among it. The builder runs the design script's `--check-tests` over the files the edit changes. It takes in what the run gives as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It shows the user all that run gave with the edit. So no change to one of a script's files is approved with its tests unrun.

An edit made in a design's apply outside the steps' bound, in a file a step's What could name by the design's Scope, is one of the design's changes once its `direct-edit` entry names it, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has a design's changes read. The entry names its places and the `change-authorized` entry permitting the edit, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has each logged. The tests run as the self-review's report is validated hold the edit too, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has that run made.

#### How an Edit Is Made

How an edit is made is decided by its answers to the questions:
- **What the edit is to an apply.** What the edit is to the apply of a design:
  - `the steps' writing`, where it writes what the design's steps decide, within the steps' bound;
  - `a fix of the applied work`, where it answers a finding over the applied work or the user's feedback on it, or puts right a passage the apply leaves false;
  - `neither`, any other edit, one unrelated to a design that happens to be applying among them.
- **A tactical fix?** Whether the edit is a tactical fix ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).
- **Small and low in risk?** Whether the edit is small, narrow in scope and low in risk.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What the edit is to an apply, A tactical fix?, Small and low in risk? \
**Input Values:**
  - What the edit is to an apply: "the steps' writing", "a fix of the applied work", "neither"

| What the edit is to an apply | A tactical fix? | Small and low in risk? | The Edit |
|---|---|---|---|
| "the steps' writing" | - | - | is made under the plan's approval, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has it |
| "neither" | true | true | may be applied directly, once the user approves it, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made |
| "neither" | true | false | goes through this process |
| "neither" | false | - | goes through this process |
| "a fix of the applied work" | true | - | is made and approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has it |
| "a fix of the applied work" | false | - | is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it |

### A New Branch

The builder proposes a new branch's name and what the branch starts from. The branch is created only once the user approves it. How work is split across branches is the user's to settle, since the split decides how the work is reviewed and merged.

### Who Decides

A call the canon gives the user stays the user's, and is settled as its home sets. [`§ Design, Refactor, Refine § Who Decides § The User's Calls`](#the-users-calls) lists those met in a design's work. A call another home gives the user is the user's though no row lists it. A call the canon gives no one is the builder's, made on its own recommendation. [`§ Design, Refactor, Refine § Who Decides § The Builder's Calls`](#the-builders-calls) names some of them. No cold agent makes a call. A review reports what it finds, and a Read Assessment places no area, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has it.

While the autopilot ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is enabled on a design, each call this section gives the user is answered as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has it answered. A call stops the work for the user only where that table gives it no action or its action cannot be taken within the goals and the frame, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has it.

The builder asks a call of the user's that blocks the next step when the call arises. The calls that block nothing wait. They go to the user all together with that blocking call. A kept observation's triage is no such call. It is never asked, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it.

The builder brings each call, and every other set of options, with its recommendation and the reason for it. So the user can weigh the reason and answer in a word. Every recommendation the builder brings the user serves the goals the user chose. That holds on a call at any state, a construct's close call and the step back among those calls. Each recommendation answers to the design's directives, never to an earlier agreement ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). Where the canon's default way of settling a call would not reach those goals, the recommendation departs from it.

The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The round's settlement, or the audit's triage, records the user's answer to each call the builder brought.

#### The User's Calls

The calls the canon gives the user in a design's work, each with what sets how it is made:

**Reference Key:** Call \
**Required:** Settled As

| Call | Covers | Settled As |
|---|---|---|
| a design flaw | a design flaw the builder has confirmed one | [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed and triaged |
| a kept observation's triage | the triage, made whenever the user chooses, or never. A problem a check reports as a review observation has its route decided here | [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it recorded |
| a fix the user's | the fix of a finding, before the apply and after it, a tertiary finding's and an unjustified finding's among them | [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives it to the user |
| a finding the builder cannot settle within the goals and the frame | | [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has it brought |
| a directive a round's change presses on | | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it decided |
| a post-apply review's finding lying in the design plan | | [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) places one |
| a finding over applied work that is not the builder's to fix in place | a post-apply review's finding outside the steps' bound or handed on, a self-review's finding left unfixed, and each audit finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps | [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles each |
| the goals and the frame | the user's agreement to them as they stand after each adjustment, each answer a steer | [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them agreed |
| an Out of Scope item | each item as it is written, one leaving out an area whose Impact holds `changes` among them | [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item brought |
| the route of a problem the design did not cause | | [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a route recommended |
| a direct edit | | [`§ Design, Refactor, Refine § Direct Edits`](#direct-edits) has one made |
| an annotation that stops the work | which side is wrong, the code or the specs, where an annotation in the code is out of sync | [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has it triaged |
| a canon change an application design needs | whether it is spawned or logged | [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it decided |
| where a decision about other work goes | a decision whose work an approved or applying design holds, or no open design holds | [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Decision About Other Work`](/specs/methodology/working-files/steering-decision.md#a-decision-about-other-work) has it placed |
| a change the builder did not write and no entry logs | whether the change was intended | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit`](/specs/methodology/working-files/steering-decision.md#the-users-own-edit) has it confirmed |
| the migration of a standing table | whether a table keeps the construct its declaration gives | [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) has it decided |
| a new branch | the branch, and how work is split across branches | [`§ Design, Refactor, Refine § A New Branch`](#a-new-branch) has one made |
| the model and effort of a review | | [`§ Design, Refactor, Refine § Each Review's Model and Effort`](#each-reviews-model-and-effort) has them chosen |
| the plan's approval | | [`§ Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](#the-plans-approval) has it given |
| the applied result's approval | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: user reviewing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given |
| whether to archive a cited brief | each brief a completed design cites | [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Cited Briefs`](/specs/methodology/working-files/design-document/what-blocks-what.md#cited-briefs) has it chosen |
| a harmless nit after the apply | whether it is fixed or left to stand | [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it settled |
| a construct's close call | the form of a rule where the criteria leave either form arguable | [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) gives the criteria |
| the choice after passes that did not converge | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| acknowledging a review lapse or deciding its outcome | a review that ran without a proven start, both the acknowledgement and the choice that follows it | [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) has a lapse brought |
| the step back | the word to step back, given while the design is in-progress, approved or applying, and what the user decides there | [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has the step back reached and decided |
| the close of a set of steers | the close, and whether the work still open at it, or at the step back, is stopped or continued | [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has the calls made |
| the audit to run | the targeted audit, a full audit or both, and in the same call the sub-scopes an audit of the specs runs over | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the call brought |
| a canon design's research of the application | | [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) has the choice made |
| another audit or the commit | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| an unfinished audit | what follows an audit of the specs handed back with judgments unanswered | [`§ Design, Refactor, Refine § An Audit § An Unfinished Audit`](#an-unfinished-audit) has the choice brought |
| abandoning a design | the abandonment, in any state before the design finishes. With it goes what becomes of each open design it spawned and of each logged change the builder did not write | [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) and [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) have each decided |
| an audit's bypass | given on the user's own word for each audit. The builder never brings it, as an option or as a refusal's way on, as it never brings an end to a plan's adversarial review | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given |

#### The Builder's Calls

Calls the builder makes on its own recommendation:

**Reference Key:** Call \
**Required:** Settled As

| Call | Covers | Settled As |
|---|---|---|
| a fix the builder's | the fix of a finding, before the apply and after it | [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives it to the builder |
| whether a nit is harmful | a nit found before the apply or after it | [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it judged |
| the sift of a review observation | each review observation, an audit's and one the builder notices outside a check among them, each the user should be made aware of kept in the design | [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has one sifted |
| the revision of what an agreement decided | | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it made |
| where an area goes | each area the user's calls leave to the builder | [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has an area placed |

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

The steers the user gives are gathered into a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The builder records each steer as it is given ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)). It takes each steer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It asks whether more feedback is coming before acting on any. It weighs the set's steers together. It asks its clarifying questions of the set as a whole, each answer joining the set. The set closes only once the user's word that no more feedback is coming at that time leaves the builder no question open. Acting on each steer alone would rebuild the design, and cost a round, once for each.

The highest part the Changes of the set's steers name, read as [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) orders the parts, decides once whether the set ends a round. It decides too which part the design is rebuilt from. A set changing the goals or the frame ends the round, running or being settled. A set changing the steps, an Out of Scope item or nothing joins the round's settling. Its change is made with the round's. A round a set ends is settled as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has one settled. It still counts in the runs by the flaws it found ([`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs)).

At the set's close, the builder brings the user each researcher and reviewer still working, and each round handed back whose settling has not ended, with its recommendation, judged from the work's brief against what the set changes:
- **Stop it.** Recommended where the set changes what the work judges against for most of what it reads, or remakes most of what it reads.
- **Continue it.** Recommended where the work still stands for the design rebuilt from the set, the recommendation stating what the rebuild then waits on.

So no check is stopped at a set's close except on the user's call, before the apply or in it. The set's close, not each steer, decides a send-back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)).

The research the set needs is handed off once the set closes, at a version that carries the set. The design is rebuilt once the set closes and the work continued is handed back.

##### Work at a Set's Close

Stopping a check is cutting it short. The report of a check stopped after it handed back findings states that it was cut short at the set's close. Such a report binds nothing, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. Work stopped before it handed anything back has its brief handed again where the rebuild needs it.

What the set's entry records of the work stopped, and the version each check's entry stands at, is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it. Whether each researcher's and reviewer's work has an entry of its own is decided by its answers to the questions:
- **Stopped?** Whether the user stopped the work, rather than continued it.
- **Handed anything back?** Whether the work handed anything back before the set closed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stopped?, Handed anything back?

| Stopped? | Handed anything back? | Its Entry |
|---|---|---|
| true | true | appended once its findings are settled |
| true | false | none of its own |
| false | - | appended as its settling ends |

### What the User Is Shown

The builder shows the user the plan, the applied result and the settled audits each with a summary as it asks for the approval of each. The summary shows every item this section's table gives that approval. So what the user sees there rests on no builder's choice. Each count a summary shows is shown as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. What the builder shows with a direct edit is as [`§ Design, Refactor, Refine § Direct Edits`](#direct-edits) has it. What it shows with a new branch is as [`§ Design, Refactor, Refine § A New Branch`](#a-new-branch) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** The Approval Of \
**Input Values:**
  - The Approval Of: "the plan", "the applied result", "the settled audit or the audits bypassed"

**Why:** An item may be shown at more than one approval. Written Unique, each approval's row would list every item it shows in one cell.

| The Approval Of | Shown |
|---|---|
| "the plan" | what changed since the user last saw it, and why |
| "the plan" | whether each change came from the builder's self-review or from a review |
| "the plan" | whether its last round stopped at the structure |
| "the plan", "the applied result" | the findings each reviewer dropped, with the reviewer's reasons |
| "the plan", "the applied result", "the settled audit or the audits bypassed" | how each finding was settled, a shared fix explained once for all its findings |
| "the plan", "the applied result", "the settled audit or the audits bypassed" | for each design fix or step fix, the worked case [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: worked case]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has the builder record |
| "the applied result" | what the applied work does |
| "the applied result" | the post-apply review's entry and report |
| "the applied result" | each round's counts by mark |
| "the applied result" | the checks the builder ran |
| "the settled audit or the audits bypassed" | what the audit found |
| "the settled audit or the audits bypassed" | each judgment left unanswered by an audit the user accepted |
| "the settled audit or the audits bypassed" | each audit the user bypassed |
| "the applied result", "the settled audit or the audits bypassed" | the passes run since the last post-apply review or audit, whatever sent the work to them |
| "the applied result", "the settled audit or the audits bypassed" | each finding those passes left unresolved |

An approval the autopilot gives is shown with its summary all the same, at the autopilot's end, as [`specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`](/specs/methodology/autopilot.md#what-the-user-is-shown-at-the-end) has it shown.

### Who Checks What and Why

A design and its work go through the checks [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) records, in the form [`§ Design, Refactor, Refine § Who Checks What and Why § Check Role`](#check-role) declares. [`§ Design, Refactor, Refine § Who Checks What and Why § A Check Is Feedback`](#a-check-is-feedback) sets when the builder first checks its writing and who reads it again. [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) sets the scope each check runs over. [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) sets whose a finding is. [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) bounds what any review reads.

#### A Check Is Feedback

As the builder writes a design, it checks the form of each part as soon as that part is present. Full validation checks the saved design again. [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest) governs when a writer receives feedback. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) says what each kind of check gives the work. The builder takes each check's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

The builder's self-review and the post-apply review each check the reach of the work. The audit reads what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) gives it. The builder triages the audit's findings against the design's changes and follows [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) to fix and prove a defect or send the design back.

#### The Scope a Check Runs Over

Where a check runs, over a design or over its work, is stated as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has it. A list of candidates guides a semantic check's reading as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has it guide one.

The checks reading the work itself are the builder's self-review over the applied work, each of its passes proving fixes, and the post-apply review. Each makes the semantic checks its own section sets, over the files the design changed. Their changes are read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. A reading of constructs reads each construct by the rules its definition gives ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)). Each mechanism the apply wrote is traced as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it.

The self-review and its passes use the reading methods whose Reads name the scope read, in [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks). Where the design changed code, they also make the readings [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) lists. The builder records the evidence of its readings under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence). The post-apply review leaves those readings to the targeted audit, whose readers are independent of the builder.

An audit reads what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) gives it. Its sub-scopes, and the user's call on them, change none of the semantic checks over the work.

Each semantic check over the work owes a reading of the units its work touched, and of no others. The work is what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § What a Reading's Work Is`](#what-a-readings-work-is) gives the check. The units are those [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit) gives. Every reading owes these units, whatever unit [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives its audit. The reach this section's table gives is how far around them its reader reads.

The scope a check runs over a design's work is decided by its answer to the question:
- **A script check?** Whether its type is a script check or a semantic check, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) declares the types.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A script check? \
**Why:** What lies past a semantic check's reach, the audit reads.

| A script check? | Reads |
|---|---|
| true | the whole scope, as it stands and as it stood at the last commit |
| false | the reach [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out) gives from the check's work |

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

A logic construct in this section is one [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs) names. A unit of code is one the search [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) reads in a language it parses: a definition, or the rest of the module outside every definition, its imports and its constants among it. Code in a language the search does not parse is any other file. A unit of the work is decided by the answer to the question:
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

A targeted audit reads by the part a change wrote, the unit [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit) gives the changed lines. Which judgments a targeted audit of the specs lists is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](#what-a-targeted-audit-of-the-specs-lists) decides.

A listed judgment is owed an answer unless a good kept answer, or good answers covering the judgment, stand for it. When a kept answer is good is as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has it. A satisfied answer on a file whole with a place was given on every part of the file, so the script keeps it for each unit of the file with that place too. A later change to the file then leaves owed only the units it touched. A section's comparison is covered where each judgment it could call for holds a good kept answer. A run reads that coverage as it packs its shares, and `--check-audits` reads it as it counts answers. Each judgment covering another stands on the list too, so the report holds its answer.

A reader may name further reading, which is kept with the kept answer of the judgment it follows from, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer kept. While that answer is good, every run listing the judgment also lists the further judgments the reader named. `--check-audits` lists them too. Each is found again in the files as they stand. So further judgments stay owed until the commit, whichever run they were named in and wherever a later change moved a passage.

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
| false | "the audit of the specs" | "targeted" | each judgment the script lists for the change. It also reads the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives |
| false | "the code audit" | "full" | the whole of the code, each reader reading its share in full |
| false | "the code audit" | "targeted" | each part the change wrote, with the zoom-out's reach from that part. Where the check's method compares a unit with other places, the audit also reads each place the unit's citations, its searches by terms or its searches by meaning match from that part. It reads each such place with the zoom-out around and up from the place and no further, and reads the matches in one section once together. It also reads the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed rule |

###### What a Targeted Audit of the Specs Lists

A targeted audit of the specs lists the judgments the design's change bears on. Most are judgments a full audit lists too. A judgment of a unit's change against the text it replaced is a targeted audit's alone. Whether a judgment is listed, and how, is decided by its answers to the questions:
- **The Judgment.** What the judgment reads. A unit of a file cited whole is a cited section for the passages citing that file. A file may stand on either side of its pair.
- **File removed?** Whether the change removed the file the judgment reads whole.
- **File added or moved?** Whether the change added or moved that file.
- **Its own row written?** Whether the change wrote the file's own row of the index.
- **Judged text touched?** Whether the change touched the text judged: the unit, a unit of the file read whole, the cited section, or either side of any other pair.
- **Citing passage touched?** Whether the change touched the passage citing the section.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Judgment, File removed?, File added or moved?, Its own row written?, Judged text touched?, Citing passage touched? \
**Annotations:** Why \
**Input Values:**
  - The Judgment: "a unit alone", "a unit's change against the text it replaced", "a file whole with its own row of an index", "a file whole with any other place", "a cited section with a passage citing it", "any other pair"

| The Judgment | File removed? | File added or moved? | Its own row written? | Judged text touched? | Citing passage touched? | Listed | Why |
|---|---|---|---|---|---|---|---|
| "a file whole with its own row of an index", "a file whole with any other place" | true | - | - | - | - | not listed | The file has no text to judge. |
| "a file whole with its own row of an index", "a file whole with any other place" | false | true | - | - | - | with the file whole | |
| "a file whole with its own row of an index" | false | false | true | - | - | with the file whole | A new row is held to all it describes. A changed index brings only the files whose own rows the change wrote. |
| "a file whole with its own row of an index" | false | false | false | true | - | once for each unit of the file the change touched, that unit standing in the file's place | No file is read whole for the sake of a part. |
| "a file whole with its own row of an index" | false | false | false | false | - | not listed | |
| "a file whole with any other place" | false | false | - | true | - | once for each unit of the file the change touched, that unit standing in the file's place | No file is read whole for the sake of a part. |
| "a file whole with any other place" | false | false | - | false | - | not listed | |
| "a unit alone" | - | - | - | true | - | as a full audit lists it | |
| "a unit's change against the text it replaced" | - | - | - | true | - | once for each check reading a unit's change against the text it replaced, the unit read with the replaced text | An answer on the change never stands for one on the unit as it stands. |
| "a cited section with a passage citing it" | - | - | - | - | true | as a full audit lists it | |
| "a cited section with a passage citing it" | - | - | - | true | false | only where the comparison [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed section calls for it | The passage depends on text it did not see change, so one comparison decides whether the pair is judged. |
| "a cited section with a passage citing it" | - | - | - | false | false | not listed | |
| "any other pair" | - | - | - | true | - | as a full audit lists it | Judging the pair costs no more than a comparison that would decide whether to judge it. |
| "a unit alone", "a unit's change against the text it replaced", "any other pair" | - | - | - | false | - | not listed | |

A changed overview brings no file whole: its changed sections are read as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives a targeted audit an overview's sections. The row of a removed file and each citation of it are the script checks' to find. An overview section still describing a removed file is read where the change touched that section.

###### Additional Reading for a Changed Rule

A change can leave text wrong at places it never touched. A changed rule can leave text that met it in breach. A changed section can leave a passage citing it saying what the section no longer states. So a targeted audit compares the earlier and current text of each such source, and reads further only where the comparison calls for it. Each comparison names its source in the earlier and the current version, a deleted passage among them. It leaves the choice of audits unchanged.

A check is compared whenever its row, its method or a rule its Enforces cites changed. Such a source may lie outside the files the check governs. The comparison adds reading only within that check's scope.

A section, or a unit of a file cited whole, is compared where the change touched it and a passage the change did not touch cites it. The check reading a cited section with a passage citing it makes the comparison. For this comparison, the places that check governs are the untouched passages citing the section, each judged with the section. When the comparison is owed is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has a listed judgment owed.

The one comparing judges whether a place sound before the change could now be wrong. For a check, the question is whether previously compliant work could now fail an obligation. For a section, the question is whether a passage could rely on what the section no longer states. A place an earlier answer passed is decided like any other. A complete search bounds the cases only if every place that could now be wrong must match at least one of its queries. Where a new failure cannot be ruled out, it is taken as possible. Where no search boundary can be established, no search is taken as bounding the cases. The selected places are examined against what changed alone. A comparison already made in the ordinary reading counts once.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** New failure possible?, Complete search bounds the cases?

| New failure possible? | Complete search bounds the cases? | Additional reading |
|---|---|---|
| false | - | none |
| true | true | every match within the check's scope |
| true | false | every place the check governs within that scope |

In an audit of the specs, each comparison is a judgment of its own: the changed source, read with its earlier text. Its reader names the additional reading as further judgments, each by a complete search or as every place the check governs, and the audit owes them. The code audit's auditor accounts for the comparison and its coverage under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`](/specs/methodology/working-files/check-evidence.md#check-inventory).

#### Whose a Finding Is

A finding over applied work is the work's, the audit's or the user's. One test settles which, for a script check's finding and a semantic check's alike. A semantic check answers the test by reading its finding against the diff. The last commit holds the files as they stood before the apply. Where the project has no version control, the test reads the files the design changed as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. It reads them against the builder's own account of what each held before the apply.

A rule the apply changed may find a breach in text the apply carried over. The frame settles that breach, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it settled. No Objective is a finding where an edit of the user's, kept by the user, leaves it unmet. What the test's questions ask:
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

Of the working files, the adversarial review, the post-apply review and a handed-off judgment each read only:
- the design the reviewer is given;
- the reviewer's own report;
- each report the design's log entries name ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § The Report an Entry Names`](/specs/methodology/working-files/design-log-entry.md#the-report-an-entry-names));
- each diagnosis a `design-reassessment` entry names ([`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)).

So another design document and the file of follow-ups ([`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)) lie outside a review's reading. Keeping a design in sync with them is the builder's, checked by its self-review as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: linked work]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it. Beside those working files, a review reads the files in Spec of Record's scope or within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)), as its task needs. What an audit reads is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has it.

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
      - [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks)
      - [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/AGENTS.md#semantic-checks-2)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4)
      - [`specs/AGENTS.md § Constitutional Principles § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/AGENTS.md#semantic-checks-1)
      - [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](#semantic-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
      - [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks)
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
      - [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#script-checks)

    **Leaves:**
      - The design document's form is the validation review's.
      - What lies past the reach of its readings over the applied work is the targeted audit's, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it.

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
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)) \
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
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/AGENTS.md#semantic-checks-4)
      - [`specs/AGENTS.md § Constitutional Principles § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/AGENTS.md#semantic-checks-1)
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
      - [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]`](/specs/methodology/working-files/design-log-entry.md#script-checks)
      - [`specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]`](/specs/methodology/working-files/kept-observation.md#script-checks)

    **Leaves:**
      - What [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) leaves to the adversarial review is that review's.
      - The design's place in the workstack is `--check-workstack`'s, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it.

  - **Check:** the post-apply review \
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)) \
    **Work:**
      - [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review)

    **Runs:**
      - [`specs/methodology/working-files/design-document/frame-part.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks-1)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/AGENTS.md#semantic-checks-3)
      - [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/AGENTS.md#semantic-checks-3)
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
      - The readings an audit makes are the targeted audit's, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it.

  - **Check:** an audit \
    **Made By:** for the code audit, a cold agent given the skill's name. For the audit of the specs, its readers, each a cold agent started with the one brief by whoever runs the audit, as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has an audit run. \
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

The earlier reports a review and the builder read are the reports binding the design, self-reviews among them, in whatever phase they stand. Which reports bind is as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has it. Where a report's settlement and the design differ, the design governs. An earlier major version's report before a design reassessment chosen at the step back is the account of how the design came to it. One before a design reassessment made for a changed foundation is the account of the design as it stood before its foundation changed.

#### How an Earlier Report Is Read

Each earlier report is read by its answers to the questions:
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

Between its passes, the reviewer reads the earlier reports, as [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports) has them read. An earlier round may have judged a finding wrong, its writer and the builder dropping it or the user setting it aside. The reviewer raises such a finding again only with an argument that round's settlement did not weigh.

In the weighing pass, the reviewer weighs each finding by [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test). A finding it keeps is reported with its rationale and a possible fix. The rationale shows what goes wrong in the work if the finding is left. A finding may land on an earlier change of the design's current major version. Such a change is a round's change, a triage's fix, a nit's fix or a pass's fix. The reviewer traces that change and names it in the finding's Lands On ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)).

The possible fix takes the kind that [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells the finding's fix. Where that kind is a tactical fix, the possible fix is that tactical fix. Where it is a design fix or a step fix, the possible fix names the decision the finding touches and what the decision's revision must deliver. The reviewer leaves that revision to the builder. The builder makes it at the round's causes, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose) has it.

A finding the reviewer drops is reported as dropped, with the reason the reviewer changed its mind. A reviewer's dropped findings, with its reasons, show where its first reading was preference. A review observation is reported with the reviewer's reason for judging the work wrong. It is reported with no fix.

### Settling a Round

A round's settling ends once the round's report holds the Settlement and any Causes the round's ending gives it, and the round's entry is appended. [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sets which endings give a round Causes. The entry is appended as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has it. The round's change and its proof follow the settling, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### The Test

The builder takes each item in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the test sorts it. The test sorts each item a review reports, and each finding of an audit or of the builder's self-review it is applied to, by what the item bears on, never by the label its writer gave it.

Before the builder asks whether a goal's words reach a case, it reads each goal beside the user's words it was agreed from, those the design's Source and its steers quote. So the goal is read as the user meant it, never narrowed to the builder's own wording. A place no goal's words reach stays as this test sorts it. Where the user's own words reach such a place, the review observation the builder keeps says so, and its Recommended Triage follows those words. A finding its writer marks a design flaw is sorted by the verdict the builder confirms for it, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed.

Each review's criteria, as its section states them, hold the design to its goals, its frame and its steps. They hold it to the canon's rules only over the design's own composition, as the design's goals and frame may change those rules. So a breach in text the design only reads bears on no review's criteria. It justifies nothing. A design changing how the work is done is held to the rules [`specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding § A Design Changing the Process`](/specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md#a-design-changing-the-process) holds it to.

The builder weighs each finding the reviewer kept and each it dropped. It takes in the reviewer's rationale and its possible fix. It drops on its own call only a finding its writer also dropped, or a finding its writer marks a design flaw that the builder confirms dropped. The builder is the writer of its own checks' findings. Any other kept finding of a reviewer's that the builder would drop is a departure from its writer, weighed as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has one weighed. So its fix's authority is the user's. A finding the test keeps has its two indicators held in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) decides whose call its fix is.

The test's questions ask:
- **An audit's finding not caused?** Whether the item is a review finding of an audit, never a review observation its run reports, that the builder's triage holds the design did not cause, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has a finding triaged.
- **Against a kept item.** What the item bears on of an item the design's Out of Scope keeps ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)):
  - `alters or worsens it`, where the change alters a part the item keeps unchanged, makes part of a change it declines, or makes a known problem or a stage it hands on worse;
  - `leaves it true as it was`, where the item bears on a kept item the change leaves as it was and true, an argument that the kept item belongs in the design among them, whether or not a goal's words reach it;
  - `none`, where it bears on no kept item, or on one the change leaves false, which is sorted as any place the change leaves wrong.
- **Shows the work's breach?** Whether the item shows the design's own composition breaking the canon. Before the apply, that is text the design writes or its steps would leave wrong. After it, that is a breach [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) makes the work's, wherever its text lies. A breach over applied work is placed as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding. A breach at a place outside the frame takes the route [`§ Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](#a-place-outside-the-frame) gives it.
- **On a decision of the design plan?** Whether the item bears on a decision the design plan makes inside the frame. Such a decision is one the goals, the frame or the steps make, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes`](/specs/methodology/design-workflow/flaws-and-fixes.md#flaws-and-fixes) has the design plan decide.
- **Justified?** Whether a goal of the design can be named that the item's fix helps deliver, a goal the item shows wrong among them, or a rule of the canon that the design's own text breaks without the fix. The answer says specifically how the fix does so, however the item is framed.
- **Goals or frame shown wrong?** Whether the item shows the goals or the frame wrong, a goal missing what the problem needs or reaching past it among them, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a design flaw.
- **Bloat?** Whether the item asks for mechanism, such as a state, a field, a flag, a rule or a check, to cover a case that no goal's or Objective's words name, or a risk that a guard already in the canon or the design covers.
- **May merit a change of its own?** Whether the builder judges that what the item asks for may merit a change of its own.
- **Shows a harm?** Whether the item shows a harm to the work if it is left, a harm being one of:
  - the work contradicting itself, its goals or the canon, a wording rule's breach weighed as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it;
  - an Objective that cannot be confirmed;
  - a case that a goal's or an Objective's own words name, missed by the work;
  - a reference or a value that is wrong.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit's finding not caused?, Against a kept item, Shows the work's breach?, On a decision of the design plan?, Justified?, Goals or frame shown wrong?, Bloat?, May merit a change of its own?, Shows a harm? \
**Input Values:**
  - Against a kept item: "alters or worsens it", "leaves it true as it was", "none"

| An audit's finding not caused? | Against a kept item | Shows the work's breach? | On a decision of the design plan? | Justified? | Goals or frame shown wrong? | Bloat? | May merit a change of its own? | Shows a harm? | The Item |
|---|---|---|---|---|---|---|---|---|---|
| true | - | - | - | - | - | - | - | - | not caused |
| false | "alters or worsens it" | - | - | - | - | - | - | - | a review finding |
| false | "leaves it true as it was" | - | - | - | - | - | - | - | a review observation |
| false | "none" | true | - | true | true | - | - | - | a design flaw |
| false | "none" | true | - | true | false | - | - | - | a review finding |
| false | "none" | true | - | false | - | - | - | - | dropped |
| false | "none" | false | false | - | - | - | - | - | a review observation |
| false | "none" | false | true | true | true | - | - | - | a design flaw |
| false | "none" | false | true | false | - | true | true | - | a review observation |
| false | "none" | false | true | false | - | true | false | - | dropped |
| false | "none" | false | true | false | - | false | - | - | dropped |
| false | "none" | false | true | true | false | true | true | - | a review observation |
| false | "none" | false | true | true | false | true | false | - | dropped |
| false | "none" | false | true | true | false | false | - | true | a review finding |
| false | "none" | false | true | true | false | false | - | false | dropped |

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
| not caused | the route [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) gives an audit's finding the design did not cause |
| dropped | no fix |

##### A Place Outside the Frame

One rule routes a place outside the frame, whether the builder's research or a review's finding brings it. The builder brings each flaw in the frame to the user, as a design flaw. A review observation the builder keeps is triaged as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has it. An argument that the frame take in a place that is nothing to the design is a review observation, sifted as any other. The rule's questions ask:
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
| true | true | - | - | - | - | placed as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| false | true | true | - | - | - | handed on where the design already hands its work on |
| false | true | false | - | - | - | a flaw in the frame |
| - | false | - | true | false | - | a flaw in the frame |
| - | false | - | true | true | true | a review observation the builder keeps |
| - | false | - | true | true | false | nothing to the design |
| - | false | - | false | - | true | a review observation the builder keeps |
| - | false | - | false | - | false | nothing to the design |

#### Order and Lineage

Each finding a check holds, and each place changed by a change the builder makes, has an order, primary, secondary or tertiary, and a lineage, what it descends from. A finding's lineage is the earlier change of the design's current major version it lands on, if it lands on one. A changed place's lineage is the finding it settles, or the place of its own change it follows, as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has it. So a line of fixes is read from the reports and never restated from memory.

The builder judges each lineage as it settles the check, whatever check wrote the finding, before it makes or proposes any change. The order follows from the lineage. The builder records a finding's order and lineage in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). It records a place's in its Changed Place ([`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place)). The design script works each order out again from the recorded lineage and refuses one that differs, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it.

Where the builder departs from a finding's writer, in its verdict, in where it lies or in its lineage, the finding's order and its fix's authority are worked out from the stricter reading. The stricter reading is the one whose lineage lies deeper, whose placing is in the design plan, or that gives the user the call. So a departure never makes an order shallower. Nor does it move a fix to the builder's own authority. The Settlement records the builder's reason for each departure. It records too the builder's reason for a change settling less than the finding's possible fix reaches. A verdict the builder confirms for a finding its writer marks a design flaw, by the research [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has confirm it, is no departure from its writer. The finding's order and its fix's authority are read from the confirmed verdict, so a finding confirmed an implementation flaw or dropped is settled on the authority that verdict gives.

At a tertiary finding, or at a change reaching a tertiary place, the builder stops before it makes or proposes any change there. [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the user the fix. The builder brings the user the call, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it brought, with the options [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) marks as a Tertiary Option.

Where a goal the design holds requires the fix, the finding's Settlement names the goals in its Required By, with that goal among its Justifying Goals. The builder then recommends the user's approval of the fix under that goal, weighing it against cutting the line at its secondary and removing it at its root. That approval changes nothing the user agreed. Where no goal the design holds requires the fix, the builder weighs cutting the line at its secondary, removing it at its root and handing the line on, and recommends one of them. No option it brings changes the goals to take the line in. The stop keeps a design from scope creep ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It never stops a change short of a unit [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has the change reach, by the order [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage § A Changed Place's Order`](#a-changed-places-order) gives such a place.

##### A Finding's Order

A finding's order comes from its lineage alone. What the finding bears on plays no part in it. The questions ask:
- **Lands on a counted fix?** Whether the finding lands on a fix an earlier finding of the design's current major version drew, before the apply and after it, whatever decision settled that fix. A finding landing on a change of an earlier major version lands on no counted fix.
- **On a primary finding's fix?** Whether the fix it lands on was drawn by a primary finding. A fix drawn by findings of more than one order is taken at the shallowest of them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Lands on a counted fix?, On a primary finding's fix?

| Lands on a counted fix? | On a primary finding's fix? | Order |
|---|---|---|
| false | - | primary |
| true | true | secondary |
| true | false | tertiary |

##### A Changed Place's Order

Each place a change changes is ordered by what it changes. So is a place a settlement changes with no cause carrying the change, as an audit's triage, a nit fixed after the apply and a pass's fix do. A place names its lineage as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has it. The questions ask:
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

This section's table decides whose call a kept finding's fix is, before the apply and after it, an audit's finding and a pass's among them. The outcome is one of [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Fix Authorities`](/specs/methodology/working-files/checks-report/settlement.md#fix-authorities). A fix the table gives the user is made only on the user's decision, however its finding is framed.

A finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) drops has no fix, so no call is decided for it. Nor is one decided for a review observation, which takes the builder's sift and no fix. A departure from a writer's mark is the exception, which [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) gives the user.

Where a finding is left unfixed, its Settlement records whose call left it, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it. Every finding the user judges wrong, before the plan's approval as after it, is set aside, with the user's authority and decision. It counts in no count. No run reads it, as none reads a dropped finding. Where the user upholds a finding, its writer's verdict stands.

What the table's questions ask:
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

A reviewer's findings are what the reviewer saw of the design, and the builder takes them in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder first judges each finding's evidence, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it. The builder settles every finding the test keeps within the design goals and the design frame. It brings the user, with its recommendation, only each call that [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, a finding it cannot settle within the goals and frame among them.

A finding fixed where it sits can leave its cause to produce the next round's findings. So the builder settles each round at its causes, as design work, never one finding at a time. This holds where the round's ending gives the round Causes, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has a round's ending decide it. A round whose ending gives it no Causes makes no change of its own. Its findings go where that section's table sends them.

A set of steers can close while the round runs or is settled. A finding the set's steers decide is carried by the set. Where the set ends the round, the test sorts each finding by the goals and the frame rebuilt from the set. A finding the test then keeps has its fix made in the rebuilt design, its Settlement holding the places the fix changes. So a reviewer continued past the set that ends its round gives the rebuild the findings it waits on. A set changing the steps, an Out of Scope item or nothing joins the round's settling instead, as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has it.

An audit's findings are settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has them.

##### Group

The builder judges whether each finding's evidence supports it, before acting on the finding. A review can be confidently wrong. That the words a finding quotes stand at its Places is the design script's to check, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks) has it checked. Before grouping, the builder reads the earlier reports, as [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports) has them read. It judges each finding's lineage from them, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has it.

The builder hands off the research the round needs. Each place is assessed as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has a place assessed. The round needs research for:
- each new place a finding names, one that no current research and no admitted earlier verdict covers for the affected goal, for a first assessment;
- each area a finding shows wants a new perspective, for an assessment again, the brief naming the finding;
- each finding its writer marks a design flaw, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has that finding confirmed.

A file the apply created under a directory a step's What names is not handed off. It lies within the steps' bound as the design's own writing ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). The settling waits on the research it hands off. The builder confirms each finding marked a design flaw before it brings the user any call of the round. Only once the assessments are in does the builder find the round's causes, from the findings, the assessments and the earlier reports. So it judges a flaw's scope from what the places a finding names hold rather than from the line it quotes. In an adversarial round, the builder reads no place a finding names.

In a post-apply round, the builder reads fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read, what the round's change rewrites and what that writing follows. A new place whose assessment is other than `none` is among what it follows. The builder records that reading in the round's Settling Reads, as [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement) has it.

The builder groups the round's findings by the decision of the design each touches, such as a rule the design states, a form it chooses, a unit it writes or its frame's reach. The groups take in the findings of the earlier rounds of the phase's record too, as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) bounds it. They take in too those a judgment the builder handed off has made since the last round. No finding is fixed as it arrives.

Of each decision drawing findings, the builder asks what lets them in. It asks first of each decision drawing findings again, one an earlier round of the phase's record drew findings on too. Of such a decision, before any other cause, it asks whether the goals and the frame are the cause, as [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) has it. Where that coverage test is not asked or finds the mechanism covered, the cause may still be another design flaw in the goals or in the frame, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) names them. It may be an implementation flaw instead, such as a case the scope names and the steps miss, a rule stated in pieces with no one home, or a form chosen wrong.

Of each finding the test keeps that is marked a design flaw or an implementation flaw, the builder then asks why its own Design, Refactor, Refine pass and self-review let the flaw through. The answer is the flaw's miss ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Before it proposes the round's change, the builder asks each question a miss names of the work, recording the answer the work gives it beside the miss. In an adversarial round, it answers from the assessments. In a post-apply round, it first reads each place a miss names, fresh as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read.

###### A New Place a Finding Names

What becomes of a new place a round's finding names, once research has assessed it, is decided by its answers to the questions:
- **A post-apply round?** Whether the round is a post-apply round, where the frame stands frozen.
- **Its Impact.** The Impact the assessment gives the place.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A post-apply round?, Its Impact \
**Input Values:**
  - Its Impact: "holds `changes`", "holds `applies` alone", "`none`"

| A post-apply round? | Its Impact | The Place |
|---|---|---|
| false | - | is taken into the frame, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has an assessed area taken in |
| true | "holds `changes`" | goes to the user with its finding, settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles a finding outside the steps' bound |
| true | "holds `applies` alone" | is followed by the finding's fix |
| true | "`none`" | asks nothing of the finding's fix |

##### Weigh by the Goals

[`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) decides which findings are needed. [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose) decides the revision each needed finding's cause takes. A change the builder would propose may reach places beyond those revisions. Of each such place, the builder asks whether a goal fails in the applied text without the change there, or the design's own text breaks a rule of the canon without it. The change leaves out what neither needs. Each such addition is an edge the next round reviews. The builder orders the places it keeps as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) orders a change's places. Where the round's ending gives it a change, each flaw the round holds is settled by the one change the round proposes at its causes, a design flaw once the user has triaged it.

##### Weigh the Steers

The builder weighs the steers that the causes press on, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it.

##### Propose

The builder states the round's causes, each flaw's miss beside its cause, and the one change it proposes at them, with each finding's settlement under it. As it states them, it shows the user each Miss of the round with the question or the place the Miss names. It shows the number of Misses the phase holds too, as the design script's `--show-phase` prints it, read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. The builder brings the round's calls to the user as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has them brought.

Where the goals or the frame let findings in, their revision comes first. The settlement of a cause fixed by a tactical fix gives the reason the fix is a tactical one. A design fix or a step fix of a cause is made by Design, Refactor, Refine. The fix starts from the problem of the decision it changes, as [`§ Design, Refactor, Refine § Design`](#design) starts a draft. It is written whole, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole) has a rule written.

The round's change is the least of the revisions at its causes, as [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal) measures the least. A change removing text, or citing the home that holds the fact, comes before one adding text. Where a finding lands on an earlier change, the builder first weighs again, by [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test), each finding up the line it lies on, back to the primary finding at its root, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) traces a line. Where a finding up the line is not needed, the least change removes what its fix added and each fix below it. That removal settles every finding on the line from there down. A steer an earlier change carried out is weighed as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it.

###### How a Cause Is Settled

Each cause is settled by its answers to the questions:
- **Only nits?** Whether the cause holds only nits.
- **A post-apply cause outside the applied work?** Whether the round is a post-apply round and the cause lies in the design plan or is handed on, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding.
- **Kind of Fix.** The kind of the cause's fix.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Reads:**
  - Kind of Fix: [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes)

**Conditions:** Only nits?, A post-apply cause outside the applied work?, Kind of Fix

| Only nits? | A post-apply cause outside the applied work? | Kind of Fix | Settled |
|---|---|---|---|
| true | - | - | as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has nits settled |
| false | true | - | as [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review) settles a finding where it lies |
| false | false | tactical fix | by that fix, made as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has a tactical fix made |
| false | false | design fix, step fix | by that fix, revising whole the decision it changes |

##### Change and Prove

The builder revises the design as the round was settled, top-down, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts) has a change made. In a post-apply round, it revises the files. It then proves the round's change by its self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has it, never by rereading the round's change alone. It proves the change when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has the self-review made.

#### After the Last Round

When the builder hands off a judgment after the phase's last round, the builder takes the judgment's findings in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in, and settles them together, at once. Before the apply, they are settled before the design is validated. After the post-apply review, they are settled before the user's review. Where a round completes a run that [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) sets, the builder stops as that section has it.
