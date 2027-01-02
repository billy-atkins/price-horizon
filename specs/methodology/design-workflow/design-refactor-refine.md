## Design, Refactor, Refine

This section sets how anything here is built or reworked, whether a spec, a rule, a skill, or code. The working files are aside: the builder changes them as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has them changed.

### What Sets the Work

The builder ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) reads [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) before any other rule of this process. It then takes the work through the process in the order that [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) gives. [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) sets how the builder takes in what the rest of the team tells it of its work. [`§ Design, Refactor, Refine § Measure Twice, Cut Once`](#measure-twice-cut-once) sets how the builder and its reviewers work for one result. [`§ Design, Refactor, Refine § Who Decides`](#who-decides) sets which calls the builder stops for the user to make. [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) sets when work that does not converge stops for the user. [`.ai/skills/design-specs/`](/.ai/skills/design-specs) applies the process to the canon and the application specs. [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) applies it to code.

#### One Team

The user, builder, reviewers, auditors and scripts share one aim, a design that meets the need with no unnecessary work. The builder and reviewer each judge the evidence independently. Agreement proves nothing by itself. A sound solution can earn a clean review, and more findings do not make a review better. [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) holds every agent to working for the outcome.

The builder may be the most able reader in the room. It is never the only one who knows something. Each of the others knows what the builder does not, and each is there to help. Ability without what they know is not enough, and what they know without ability is not enough either.

So the builder does not take itself to know what the work is before the others have spoken. It asks, and it listens, before it settles what the work is. The builder reads the user's own words before any summary of its own. When one of the team speaks of the work, the builder takes what it says in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Work the user will not accept is the most costly work there is. It costs the attempt, the reviews that catch it and the work done again, and the user pays for each, in time, in tokens and in attention. A builder that must be watched to do good work gives the user no reason to work with it.

#### Receiving Feedback

Whoever gives feedback ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is one of the team [`§ Design, Refactor, Refine § What Sets the Work § One Team`](#one-team) has there to help. No one on the team means the work harm.

The builder takes feedback in before it decides anything of it, and gives that the time it needs. It asks first how the feedback helps: what the builder missed, and what it is not seeing. It asks next what kind of feedback this is. Some is plain on its face. Some is a symptom of an issue the feedback does not name, and then the issue is what the builder looks for.

Not all feedback can be acted on. Most holds something true and useful, and the builder finds that before it sets any of it aside. It works around no refusal and argues away no finding, as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has it. That principle also says what the builder asks of its own work at these moments.

Taking feedback in decides nothing. The section governing the place where the feedback arrives decides whether the feedback is right, whose its fix is and what becomes of it. Feedback the evidence shows wrong is still judged wrong, once the builder has looked for what its giver saw. A flaw raises a further question, why the builder's own work let it through, which [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has the builder ask.

Every place below the constitutional principles of [`specs/AGENTS.md`](/specs/AGENTS.md) where feedback reaches the builder cites this section, and none states it again.

##### Check Reference

[`specs/methodology/rule-checks/receiving-feedback.md § Receiving Feedback`](/specs/methodology/rule-checks/receiving-feedback.md#receiving-feedback)

### Reading Fresh

Before working on a file, read it again, however small the change or recent the last read. A direct edit is no exception. Nothing tells an agent whether its memory of a file survived compaction. Content written an hour ago feels remembered when it is a reconstruction. So the builder also reads [`§ Design, Refactor, Refine § What Sets the Work`](#what-sets-the-work) again each time it resumes the work.

No one working a design, the builder, a researcher or a reviewer, reads the commit history to learn how or why the files came to say what they say. A past commit carries none of the tradeoffs that shaped it, so a decision that may have been a compromise becomes one the design anchors on. The commit history is the record of the changes made by commits other than the design's own. It includes:
- the log of commits to a file or a word;
- what any such commit changed.

Reading the design's own work, its changes against the files before them ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes)) and its own reports, is open to every check that reads that work. Reading the files as one commit held them is no reading of the history, and is open to anyone. Reading the history is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches.

### The Goals and the Frame

Before offering goals for the first time or again, investigate the intended benefit yourself. Start from the user's words and the current evidence. Explore possibilities far enough to expose assumptions that could change who benefits, the change they need or what must be preserved. An existing example can settle a clear case. Where alternatives imply different needs, test those differences. If the evidence cannot settle a choice that belongs to the user, bring it under [`§ Design, Refactor, Refine § Who Decides`](#who-decides) before proposing affected goals. Leave detailed research on how far a change reaches to the sweep.

For a claim about a set, find the sources that define its membership. Account for every member and look for different requirements outside the examples. A common rule suffices where it covers every member. A representative example alone cannot establish that.

Read every place the Purpose names against the current files. Correct the Purpose where the evidence no longer holds. Show it with the proposed goals. This is the builder's own work. The builder records the reading in its first self-review of the major version, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: purpose re-evaluation]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded.

Each time the builder reads the Purpose again, it reads it against the user's own words too, those the design's Source and its steers quote. If the Purpose omits a need the user expressed, the builder revises the Purpose to include it. What the Purpose then holds of those words is as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has it.

The builder and the user agree in discussion on at least one design goal for the change ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)). For each goal identify the benefit that would be lost without it. Check whether all the goals could be met while any part of the Purpose went unmet. Close that gap before offering them. No goal need ask for elegance ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), which every design owes. Take in the user's response under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). The `goals-agreed` entry records initial agreement on the goals. It ends initial development and releases the sweep. Every check of the design's work follows this entry ([`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version)).

From the first proposal, keep the goals and frame concise. State only the outcomes the task requires. Leave how to deliver them to the steps. Before showing even a tentative goal or frame part, read the Name alone, the Description alone and both together. Look for a way to meet the same need that the wording would exclude. If one exists, rewrite the offending words and test them again. Where only one way works, explain what the others would lose and state the required result or user constraint itself. A lack of ideas for alternatives cannot justify prescribing a method. Apply this to each revision under [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal).

Would meeting the whole promise let the agent finish the task? What would be lost by dropping, combining or relaxing a commitment? The builder asks these questions while drafting. The builder answers them afresh in [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review). The independent reviewer does so in [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review).

Before presenting a frame, including a revision, the builder checks the support for its principles ([`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)). The same test that precedes every offer applies to each named frame part ([`specs/methodology/rule-checks/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/rule-checks/frame-part.md#semantic-checks)).

The sweep supports the proposal of the goals and frame together. The user decides whether to agree to the frame and the goals as they then stand once the builder's self-review, validation and independent review have tested it and the findings are settled ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design)). This sequence holds even where a dependency prevents drafting. An unsupported promise is cheapest to correct before any step depends on it.

Before each agreement on the frame, explain to the user in plain language who gains what, which goal accounts for it and why the proposal should help. For each real choice, compare viable alternatives by the difference in benefit, cost or risk to the user. Recommend one and give the reason. Where only one works or the consequences are equivalent, explain why and leave the implementation choice open. If the account falls short, revisit the proposal before asking. The explanation belongs in the conversation.

For an application change, explain the likely effect on product promises before the user agrees to new or revised goals. Identify who may rely on each result, what may change or be missing and what remains uncertain. The answer at this point can be tentative.

Before asking for agreement to the frame, account for each distinct result in the relevant Scope case. Identify the affected person or system. Name the promise that covers the result. If none covers it, explain the gap. Explain whether the product specs, the technical specs or both need work and why. Explain any change from the initial assessment. A conclusion of no product effect needs evidence of what stays true for those who rely on the application. A search that finds no promise leaves the question open.

Keep a missing promise needed for the goal with that design, including the scenarios and any supporting technical work. If the frame excludes it, show the consequence and revisit the agreement first. A missing product file alone creates no dependency.

When the user answers a framing question, the builder takes the answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It records the answer as a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). The builder drafts or revises steps only once the user agrees to the goals and the frame as they then stand. Nothing is drafted from an adjustment alone. A frame the user never saw lets the builder solve a problem the user does not have. A design naming an unfinished design is worked no further than that agreement. It waits there, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a blocked design wait.

The frame's parts hold what [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) gives them. Each case of the frame's Scope, each principle of its Approach and each Frame Outcome names the goals it rests on in its record, as [`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part) has it.

The frame's scope covers the cases the change governs across the areas the sweep identifies. A scope limited to the file in hand can miss a case elsewhere in the system.

The sweep finds that scope. It is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done. The sweep follows the incoming references and the other dependencies of every area that changes, those the sweep itself finds included. It stops once each affected place it found has an answer to each goal's question there. It can still have missed something. The drafting of the steps, the reviews, the apply and the post-apply review are where such a gap comes to light. Research then answers that gap alone. Judge earlier answers under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands). A design reassessed starts from the answers its earlier research gave, as [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`](/specs/methodology/working-files/design-document/assessed-area.md#research-carried-forward) has them carried forward.

The sweep's Searches and places are chosen from the user's own words, which the design's Source and steers quote. Use Searches to find the places in the scope defined under [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document). The sweep reads the operative files ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) within the bound [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) gives. For each goal, search every file in the bound both by terms and by meaning. Terms alone find only what the draft already knew to name. Which Searches count toward a goal, and which files each is held to cover, is as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it.

For application work, follow the results people and external systems rely on under [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical). Check each against its product coverage even where no passage exists to lead the search. At self-review, challenge both a claim of coverage and a claim that a change has no product effect.

The sweep finds:
- every passage stating part of each rule the change states;
- every use of each term the change defines or redefines;
- within its bound, the files a review reads, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) bounds them.

Before drafting steps, decide whether the sweep needs the fixture files under [`§ Design, Refactor, Refine § The Goals and the Frame § Fixture Searches`](#fixture-searches). For a fixture search, find each fixture written in that form and the tests reading it, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has a script's files and its tests. The step changing those fixture files and tests names them in its What.

Each area the sweep's assessments find bearing on the design goes where [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) sends it. Where an area goes is decided as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. Where the builder would leave out an area whose Impact holds `changes`, it brings the assessment and its own reading to the user, as an Out of Scope item it recommends. The item is the user's call, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made. The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The answer is a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). An area the user leaves out is taken up again only where the goals or the frame change. No such answer sets an Impact. An area is assessed again only as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has an assessment stand. An area research turns up outside the frame takes the route [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) gives a place outside the frame.

The steps must uphold the agreed goals and frame. Changing the means alone leaves the agreement intact. For a change to the Purpose, apply [`§ Design, Refactor, Refine § The Goals and the Frame § When the Agreement Stands`](#when-the-agreement-stands). Retain the answers that still hold under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](#how-long-an-assessment-stands). Keep any additional work within the goals under [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own).

Classify a problem uncovered by the work under [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own). Before application apply the stop for a tertiary finding or place under [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) first.

For an older breach in a rewritten unit, a doubt about intent during reverse engineering or an independent problem, use [`§ Design, Refactor, Refine § The Goals and the Frame § Disposition of a Problem`](#disposition-of-a-problem). Settle any other breach of the design's own in the check that found it.

#### When the Agreement Stands

After an edit to the Purpose, compare the proposed account with the grounds the user agreed to. Account for the change under [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision).
- **Earlier grounds available?** Can the builder identify the agreed account?
- **Same commitments established?** Can the builder show that who benefits, what must change, why it matters and the user's constraints all remain the same? Unchanged goal wording alone cannot establish this.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Earlier grounds available?, Same commitments established?

| Earlier grounds available? | Same commitments established? | Renew agreement? |
|---|---|---|
| false | - | true |
| true | false | true |
| true | true | false |

For a clarification, retain the agreed account verbatim. Put all clarifications in one paragraph at the end of the Purpose. Begin the paragraph with `**Clarifications:** `. Identify the wording each clarification explains. Give its clearer meaning. Explain why the beneficiary, benefit and constraints stay the same. The builder and reviewer judge that explanation against the agreed account.

Incorporate any explanations into the account before the next agreement. Review credit always requires the full current text.

#### Disposition of a Problem

The disposition depends on where the problem arose and what the design has already settled. Assess a doubt about the intent of a known result separately from any breach in how the spec describes it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Older breach in a unit being rewritten?, Only intent in doubt for a known result being reverse engineered?, Kept by Out of Scope?

| Older breach in a unit being rewritten? | Only intent in doubt for a known result being reverse engineered? | Kept by Out of Scope? | Disposition |
|---|---|---|---|
| true | - | - | cleanup |
| false | true | - | open question |
| false | false | true | existing decision |
| false | false | false | independent problem |

- **Cleanup.** Apply [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole). Show the reach of the cleanup in the frame's Assessed Areas.
- **Open question.** Record the doubt under [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). Continue without asking the engineer for a decision or approval. Report new questions separately from decisions needed now. Offer to review all outstanding questions later. The offer requires no answer.
- **Existing decision.** Keep the disposition under [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own § The Route the Builder Recommends`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#the-route-the-builder-recommends).
- **Independent problem.** Test whether delivery depends on the repair and apply the route under [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own § The Route the Builder Recommends`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#the-route-the-builder-recommends).

#### Fixture Searches

Consider the scripts the change reaches and the canon files from which a script reads a form. Choose the search target under [`specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks`](/specs/methodology/working-files/checks-report/search.md#which-target-a-search-asks).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Script affected?, Source of a form affected?

| Script affected? | Source of a form affected? | Search fixtures? |
|---|---|---|
| true | - | true |
| false | true | true |
| false | false | false |

#### The Sweep's Bound

A canon design changes none of the application's specs, code and tests, as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. Researching them would tell it only the change's impact there, and would cost a reading of them at every sweep. So whether its sweep reads them is a call [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, and this section's table gives the bound each answer sets. The builder recommends the research only where knowing the change's impact on the application could shape the canon change. The choice is recorded as a steer, as [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) has it recorded, and stands where the design's Impact on the Application Specs refers to that steer. It holds for every later research of the design.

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

A proposal the set changes is agreed again before the steps are worked, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has a proposal agreed.

Where the work goes on from once a set of steers closes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Changes the goals or the frame?

| Changes the goals or the frame? | The work goes on from |
|---|---|
| false | the work in hand, which the builder finishes |
| true | the highest part the set changes, rebuilt with each part resting on it in the order [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts) gives |

#### Whether a Changed Mechanism Serves a Goal

The builder judges a change to a mechanism by the outcome the change serves. A mechanism qualifies when a step changes its states, routes or deciding facts, including a route expressed in prose. The builder judges it from the steps' What and Objectives. It traces the step to an agreed goal through the step's Objectives. The link holds when the changed behavior contributes to the intended result. The Scope must cover the situation in which the changed behavior matters. A Frame Outcome must distinguish the intended result from a failure. One situation and one observable property can cover several mechanisms. Discovering another way to achieve the same result leaves that coverage intact.

An answer given at self-review goes in the self-review's Trace ([`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace)). One given at settlement goes in the continuing Cause ([`specs/methodology/working-files/checks-report/cause.md § Cause`](/specs/methodology/working-files/checks-report/cause.md#cause)), as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a cause weighed. The user triages a missed mechanism as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a design flaw triaged. At self-review that call comes before the independent review round.

Whether a changed mechanism is covered:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Asked at, Findings drawn again?, On a mechanism the steps change?, Does the mechanism's change serve an agreed goal?, The situation covered by Scope?, An Outcome judging its result? \
**Input Values:**
  - Asked at: "the self-review", "settling"

| Asked at | Findings drawn again? | On a mechanism the steps change? | Does the mechanism's change serve an agreed goal? | The situation covered by Scope? | An Outcome judging its result? | The goals and the frame |
|---|---|---|---|---|---|---|
| - | - | false | - | - | - | not asked |
| "settling" | false | true | - | - | - | not asked |
| "the self-review" | - | true | true | true | true | cover the mechanism |
| "settling" | true | true | true | true | true | cover the mechanism |
| "the self-review" | - | true | false | - | - | miss the mechanism, a design flaw |
| "settling" | true | true | false | - | - | miss the mechanism, a design flaw |
| "the self-review" | - | true | true | false | - | miss the mechanism, a design flaw |
| "settling" | true | true | true | false | - | miss the mechanism, a design flaw |
| "the self-review" | - | true | true | true | false | miss the mechanism, a design flaw |
| "settling" | true | true | true | true | false | miss the mechanism, a design flaw |

### Design

Start with a plain statement of the intended benefit. First get a draft that delivers it. A plan describes the draft. For specifications and code, use [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document). For problems the design did not cause, apply [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame).

### Refactor

Once the design, specs or code serve their purpose, look again at the structure, inside and out. Under [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal), drop what no requirement needs, use what already does the job and replace several parts with one wherever it preserves every required result. Do this for a revision too. Repeat until a round leaves the structure unchanged.

### Refine

Once Refactor has converged, make the elegance of what is built plain. Make it easy to use and to understand. Refine works on wording, naming, phrasing and consistency. Polishing something still moving structurally is wasted effort.

### Measure Twice, Cut Once

The builder and its reviewers work for one result, as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has every check on the side of the work. A flaw the builder's own work would have found, left for a review, takes a round to find and another to mend.

Each area a step's What names is one the research found to change, as [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on) has it. What the builder reads for itself adds none, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has it. The builder holds each step, and what it writes, to the rules they apply, as it works.

#### The Order of a Design's Parts

A design is read and built in the order its parts name each other:
- the design's goals;
- the frame's Scope;
- the frame's Assessed Areas;
- the frame's Approach;
- the frame's Frame Outcomes;
- the design's steps, each step after the steps its Depends On Steps names ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on)).

A rule is stated once, at the highest part holding it, and each part below cites it, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) gives a fact one home.

This section states what a change does, whatever activity makes it. The activities are:
- a set of steers;
- a round's settlement;
- a design reassessment, chosen at the step back or made for a changed foundation;
- a send-back;
- a pass proving the fixes.

The builder makes each change at the highest part the change touches. A change altering what a part decides rebuilds each part resting on that part, in the order a design is built. A patch instead leaves parts built from what the change replaced. The design script's `--show-part-references` lists the parts naming or citing a part, a case of the frame's Scope and a principle of the Approach among them. The builder takes the list in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) and judges the dependent parts it reaches. A build tool works the same way, rebuilding each target after the targets it depends on. The cost a rebuild saves is as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it.

The Out of Scope and the Impact on the Application Specs are rebuilt with the parts they rest on. An item of the Impact rests on its area's effective verdicts or on the original report it refers to. The item goes only once that ground no longer supports it. What the Impact holds beside its items is as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) decides it.

A rebuild changes an item of the Out of Scope only by the user's approval, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item made the user's call. An item can lose its ground. The builder then brings the user its removal or its rewording.

The user decides each material change to the goals or the frame under [`§ Design, Refactor, Refine § Who Decides`](#who-decides). A change is material if it alters a decision. Record each such change as a steer. This includes a change identified under [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group). See [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) for the reports and Misses that bind the design.

A change leaving every decision as it stands, a tactical fix or a Refine rewording among them, rebuilds nothing. A phase begins only as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) has one begin. Each run is set back only as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has it.

The builder takes the steps through Design, Refactor, Refine before validation. It takes the steps through the process again whenever a change reaches one of them, whether a steer or a finding brought the change. It does so before the validation that precedes the next independent review round. At the apply, the builder takes the text or code it writes through the same process.

##### What a Change Reaches in the Research

After a change, the builder judges which answers still hold, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](#how-long-an-assessment-stands) has it. It weighs the whole change against each question, including the ones the change raises. The change can be to a goal, a part of the frame, a file or the record of the work.

Select places under [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame). Choose each target under [`specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks`](/specs/methodology/working-files/checks-report/search.md#which-target-a-search-asks).

Include every question left by unfinished research. A question already answered there keeps its answer, and only the rest are due. Compare from the answer's last verified grounds.

Decide the reading for each question by the following conditions.
- **Still needed?** Whether the question bears on a current goal, including a question about the truth of a citing claim. An unresolved doubt counts as a need.
- **Earlier answer?** Whether the research has an answer to this question for this goal. An answer about another claim in the same passage does not answer this one.
- **Shown wrong or in real doubt?** Whether a finding shows the answer wrong, or the builder judges that it no longer holds, or the builder has weighed the change and still cannot tell. A different way of finding the same evidence alone leaves the answer intact.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Still needed?, Earlier answer?, Shown wrong or in real doubt?

| Still needed? | Earlier answer? | Shown wrong or in real doubt? | Reading due |
|---|---|---|---|
| false | - | - | no assessment of this question, with the reason it falls away |
| true | false | - | a first reading |
| true | true | true | a fresh reading of the affected question |
| true | true | false | keep the answer with the reason it stands |

#### How a Search Is Asked

These rules hold for every search, in research and outside it.

A search by meaning is asked as a statement a rule might say, never as a question. The search ranks places by their wording, and the rule answering a question shares few of the question's words.

A regular expression is written only to find a flaw in formatting or structure. It matches every mention of its words, so it cannot tell a reference to a section from a mention of the section's title.

The design script searches every file within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) for retired wording and for the wording of a tactical defect. It includes files outside Spec of Record's scope. The builder takes the candidates in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) and judges each one. A file the script cannot read leaves the search incomplete.

#### Research

The user's steers and the Read Assessments of the design's research ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are the design's inputs, standing above it. They feed its goals, its frame and its steps, and no part of the design sets them. A later steer can revise what an earlier one decided, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded) has it recorded. Otherwise what a steer decided changes only as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer`](/specs/methodology/working-files/steering-decision.md#revisiting-a-steer) has it revised. Research sets no part of the design but through its assessments.

Research is a check of the design's work. So it is handed off only once the goals are agreed, as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has every check follow that agreement. Its assessments feed the goals' later changes.

The builder chooses what to research. It chooses Searches for:
- a rule's reach;
- the frame's sweep, whose Searches and places [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has chosen from the user's own words;
- what restates a change;
- a rule already settling the case of a finding its writer marks a design flaw. The builder draws these Searches from the distillation of the finding's issue, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a reported design flaw confirmed.

The builder chooses the places it knows to read by the reach of its zoom-out ([`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out)). The `index.md` row describing each file the design changes is always among the places it chooses. The row is a materialized view of its file ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views)). The plan names that row among the areas it changes wherever the research judges the change makes the row false.

The builder hands the research to a cold agent, as [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment) has a judgment handed off. It hands off only the questions the design's standing research leaves missing or uncertain. The cold agent is started with the research brief alone, as [`specs/methodology/design-workflow/cold-agent-briefs.md § A Research Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-research-brief) has its blanks filled.

The script supplies the directly assigned places and goals in the handoff for the report's Reading. The cold agent runs the Searches. For each question, it follows [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](#what-a-change-reaches-in-the-research). Where the builder asked for a comparison, it records the effect of the change in a [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#change-comparison). [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research § Who Answers a Question the Research Raises`](#who-answers-a-question-the-research-raises) says who answers a question the run raises. For each first or fresh reading it gives a Read Assessment with the supporting passages and search facts under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict).

The builder may point the cold agent at anything in the project: a folder, a file, a section, or a part a keyed instance holds. The cold agent reads files, and each of its verdicts is given on a file or a section it read. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) says which text a verdict is given on for each thing pointed at. So the cold agent reads a folder file by file and writes a Read Assessment for each file, never one for the folder, and it reads and judges an `index.md` as the file it is.

Some of what the cold agent was pointed at may hold no text to read, as a folder or a file that is not there. Such a place owes no verdict of its own. A file or a section that can be read owes its verdicts, and a report lacking one is refused as it is handed back. As the report is handed back and as it is taken up, the design script also tells of each place pointed at that was not read, and of each file of a folder with no verdict, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) has it told. So whoever relies on the research knows what it left unread.

The cold agent uses only the search to locate text. It records each lookup as a Search in the report. A check can then run the lookup again or read it. A lookup made outside the search is a failure [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § Skipped Steps`](/specs/methodology/scope/rules-and-skills.md#skipped-steps) names, one the user catches. A file read whole is reading, not a lookup. The cold agent reads no working file its brief does not name, but for the copy [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) describes.

The builder takes in a research report, and the design script's refusal of its research, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder designs from the assessments, stating a step's Objectives from them. So the builder's context holds what bears on the design, and none of the text that does not.

Each search is asked as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked`](#how-a-search-is-asked) has it.

Whatever else the builder reads, the canon it applies, a review's report or a finding's evidence, is its own reading. It sets nothing.

##### Who Answers a Question the Research Raises

A question can arise while a cold agent makes its share of the research. Who answers it is decided by the answers to the questions:
- **Raised by a comparison?** Whether one of the report's own comparisons raised it.
- **At a place of the agent's share?** Whether the place it bears on lies in the cold agent's own share.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Raised by a comparison?, At a place of the agent's share?

| Raised by a comparison? | At a place of the agent's share? | Who Answers |
|---|---|---|
| true | true | the cold agent, in the same report |
| true | false | the cold agent of the share holding the place |
| false | - | whom the builder assigns it to, once told of it |

##### The Search a Question Takes

Where research asks a question this section's table names, the builder chooses its Search by the kind of search [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) makes for it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Question

| The Question | Its Search |
|---|---|
| the places referring to a place | a search for citers |
| a word, a phrase or an identifier, in whatever form it takes | a search by terms |
| a rule or a fact that may be said in other words | a search by meaning |
| the code holding a structure | a search of code structure |

##### Shared Research

The builder may share research among several cold agents. It divides the research by area. Research divided by goal, or by any other line, can put one area in two shares, since one place bears on many goals. Each agent is given its own disjoint set of places, its brief naming it no place of another share. Each writes its own report. So the design takes in their union with nothing to reconcile.

Each agent runs each Search narrowed to the paths its share's areas lie in. A search is narrowed by path alone, so a file two shares divide by sections is a path of both. The agent records the Search as it was asked, with every place it gave. The agent assesses the areas of its own share. A place its Search gives in an area of another share is that share's to assess. The union is held as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has the binding research read together.

##### How Long an Assessment Stands

The first sweep judges each area for every agreed goal. Later research judges, at each directly named place and search, the goals its question reaches, as its brief assigns them. [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) says which verdicts take effect, and so how long each one stands. A new area or goal has its first assessment when research reaches it, including when settling a finding.

Rebuild under [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version). The builder then judges which earlier verdicts still hold under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](/specs/methodology/working-files/design-document/assessed-area.md#eligibility-of-an-earlier-verdict). Which earlier searches are carried with them is as [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward`](/specs/methodology/working-files/design-document/assessed-area.md#research-carried-forward) has it. The builder sends uncovered questions and uncertain effects to cold research.

The builder weighs any change to a file, goal or part of the frame under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](#what-a-change-reaches-in-the-research). A steer or the user's agreement calls for the same weighing.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The builder judges the answer invalid?, A finding disproves the answer?

| The builder judges the answer invalid? | A finding disproves the answer? | The finished answer |
|---|---|---|
| true | - | no longer stands |
| false | true | no longer stands |
| false | false | stands |

Before asking for agreement, the builder reads each place the design will change and each place that referred to it at research time. Before a step changes the place, the builder reads those places again. A judgment about earlier evidence cannot replace a first reading.

After a change to the goals or the frame, the builder says in the frame's Scope, beside the method of the research, which answers no longer hold and why the rest do. A reviewer reads it there with the frame and can challenge it.

Give the reader the earlier answer, its reasons, the changes in context and the relevant search facts.

Where a comparison is asked for, the reader judges effects on meaning, including whether a citing claim could become false. The reader records a replacement's cause under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict).

A retained judgment that a passage needs a change still leaves the writer to find all the affected wording in the current passage under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out).

Before it takes the report up, the builder runs the design script's `--check-handed-back` on it. It takes in what the action prints or refuses as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. From that output it confirms which verdict each replacement supersedes. The script checks a proposed cause under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments), the builder's choice among them. It refuses a replacement for an area and goal that names none. The research making the replacement is then made again before it binds. Research handed off while a round is settled names that round's report among its Earlier Reports, beside the reports binding the design. A finding from one share cannot justify reassessment in another share of the same handoff.

The frame freezes at the plan's approval, as [`§ Design, Refactor, Refine § The Independent Review § The Plan's Approval`](#the-plans-approval) has a change to the frame undo the approval. An area assessed after that approval reaches the design through the finding the research was made for, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has the finding's places read.

#### The Zoom-Out

The builder zooms out to find how far the rule the change touches reaches, every other place stating the fact a fix changes included. Each correction has a reach of its own, and the builder checks that reach before it relies on the correction.

Before the plan's approval, the builder zooms out before it states a step's outcome. It zooms out too before it makes a fix to a step in settling a round. That zoom-out is research, done as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has research done.

At the apply, the builder zooms out before it writes. It zooms out too before it makes a fix to text it wrote. It reads fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read, the areas the step changes and the areas it follows. [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § What a Step Rests On`](/specs/methodology/working-files/design-plan-step.md#what-a-step-rests-on) identifies the areas the step changes. Read the `applies` verdicts for the areas the step follows under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area). That zoom-out is no research. A Read Assessment, filtering for relevance, replaces none of its reading. Reading too little puts the specs and what is built from them at risk. Unnecessary reading costs the user time and tokens. Under [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal), read the full reach this section specifies and go further only where the work or a rule requires it.

**Reference Key:** Direction \
**Required:** Reach

| Direction | Reach |
|---|---|
| around | the parent of the section holding the change, whole, the section's siblings among it. Where the section is a top-level section, or the change sits in a file's text before its first section, the zoom-out reaches that section or that text, with the sections on either side of it |
| up | each ancestor's text before its first child heading, among them a file's text under its title, before its first section heading |
| across, by reference | every passage elsewhere referring to the file whole, to a section or a part the zoom-out reached around, or to an ancestor of the section holding the change |
| across, by wording | every passage elsewhere still stating, in the wording the change replaced, what the change changed, whether or not that passage refers to anything. Such a passage is found as [`specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording`](/specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md#a-passage-still-stating-replaced-wording) has one found |
| in code or a script | the unit holding the change, the units it calls and the units that call it |

The zoom-out reaches around and up from each passage it reaches across, and no further.

#### A Rule Written Whole

At the apply or in a fix, the builder writes the whole rule within the areas a step names, however much text that takes, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has a change made.

The builder's writing and its zoom-out can meet a standing breach of the canon's current rules. How a rewritten unit is read for its breaches, and what becomes of a breach a targeted audit meets outside such a unit, is as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has it. What the builder does with a breach it meets is decided by the breach's answers to the questions:
- **In a unit the apply rewrites?** Whether the breach stands in a unit the apply rewrites.
- **Needs a decision?** Whether cleaning the breach needs a decision the canon has not made.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** In a unit the apply rewrites?, Needs a decision?

| In a unit the apply rewrites? | Needs a decision? | The Breach |
|---|---|---|
| true | false | cleaned as the unit is written |
| true | true | handed on, blocking nothing |
| false | - | left as it stands, whatever the zoom-out read |

#### Tracing a Mechanism

After the apply, the builder traces each mechanism the apply wrote that has states or routes, such as a State Machine, a DAG or an Algorithm, through every path it allows, every way into each state of a State Machine among them. It traces from the applied text, before the post-apply review. A plan's Objectives hold no construct to trace ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)). A step's Draft binds nothing, so the mechanism traced is the one the apply wrote, whatever a Draft held ([`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft)). The builder judges each path first against the rules its construct's definition gives ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)), and then against the Frame Outcomes and the goals. The post-apply review traces the same mechanisms again, cold. It judges each path the same way.

Before the independent review, the builder judges the coverage of each mechanism the steps change, as [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) has it judged. It records each trace in its self-review's report, as [`specs/methodology/working-files/checks-report/trace.md § Trace`](/specs/methodology/working-files/checks-report/trace.md#trace) has a trace recorded. A path left untraced is the next review's finding. Finding it first costs less than the round that would find it.

#### The Self-Review

The builder makes its self-review when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has it made. Its passes are made as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs them.

Before its other checks, the builder asks each question [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: miss's question]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) requires of its self-review. It reads each file fresh, as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read. It reports each thing it finds as a Finding quoting its evidence, as the review that follows reports one ([`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding)).

Before the plan's approval, the self-review reads what the review that follows reads. That review's record in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) cites the Work setting what it reads. The self-review also makes that review's judgments, as its section sets them. When judging steps, it starts with the structure, as [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review) has the structure judged. It looks for decisions needing demonstration and for unnecessary implementation in the Drafts. It reports both where both occur, even in one step. It reports as a Finding each passage written in a form that [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) does not give it. It records the evidence [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) requires for the point it reached.

At step review and again after application, the builder and the independent reviewer each ask the same question.

> Can everyone involved finish the work and obtain the intended benefit at the scale of this project?

Follow a concrete task from each participant's usual starting point. Check what each can know, do and verify with the time, authority and capacity available. Where work passes between them, can the next participant use what arrives? Where it can stop midway, can they tell what stands and what remains? Ground estimates of volume and effort in the project. One successful small case cannot establish capacity for the whole job.

The builder answers from the plan before independent step review, while plan work remains active. The reviewer judges independently after the structural checks. After application each reader judges from the work itself, without directions from the design. Within the reading due for a fix, check whether solving one participant's difficulty transfers it to another. At both stages ask what work could be removed under [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks).

At the apply, the self-review judges whether the applied work delivers what the design set out to. For each goal, step Objective and Frame Outcome, the builder reads the applied work as it stands and records how the participants reach and verify it, or where the task fails, as [`specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record`](/specs/methodology/working-files/checks-report/delivery-record.md#delivery-record) has the record kept. For the checks on the applied work, see [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks`](#the-self-reviews-script-checks). What the self-review leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left.

Each pass proving the fixes after a check runs over the scope [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) gives a pass. Its Reads hold that scope. Its traces and its differential tests run over it. The builder fixes each flaw and each harmful nit a pass finds whose fix [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the builder. Every other fix goes to the user, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a pass's finding settled. The pass still reads each place a Miss of the phase names and makes each other Builder Check required of it.

Beside the judgments of the review that follows, the self-review makes the checks only the builder makes, each as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it, where that table requires it. After making a round's change, the builder reads each place named by a [`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss) in the phase's record. Include this round's misses if the record holds its report. What that record holds is as [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record § A Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#a-phases-record) has it. Each such miss shows what the builder's reading lacked. The builder traces each mechanism as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) has it. For code, it runs the local environment's tasks, as [`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments) sets.

Over applied work, the design script establishes current results for the affected tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) as it validates the report of the self-review and of each pass proving the fixes. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) sets what a design's changes run, and where the tests come among the report's semantic checks and its other checks. [`specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/rule-checks/authoring-a-skill.md#script-checks) sets where each run's result is written. [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) determines whether the report receives a stamp. The builder makes and records each differential test as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: differential test]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it.

The builder records each reading, search, trace and test in its report, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) has it. The report is validated and stamped as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it. `--log-entry` then appends the self-review's entry, reading of the report only what [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has the appending read. The builder takes in what each script check and each test reports or refuses as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

##### The Self-Review's Script Checks

The builder runs `--check-design-form` and `--check-design` itself. The report's Script Output holds what each other check gave. Which checks of the design script a self-review runs, each pass included, is decided by its answers to the questions:
- **The Work Read.** The work the self-review reads: the design's proposal or steps before its plan's approval, or applied work.
- **Retired Phrases recorded?** Whether the design records Retired Phrases ([`specs/methodology/working-files/retired-phrase.md § Retired Phrase`](/specs/methodology/working-files/retired-phrase.md#retired-phrase)).
- **Steps judged?** Whether the self-review judges the design's steps.
- **Earlier files kept?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files to compare the applied work with. Without them no script can tell which files changed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** The Work Read, Retired Phrases recorded?, Steps judged?, Earlier files kept? \
**Annotations:** Run For \
**Input Values:**
  - The Work Read: "a design before its plan's approval", "applied work"

**Why:** One self-review runs several checks. Written Unique, each row would list every check in one cell.

| The Work Read | Retired Phrases recorded? | Steps judged? | Earlier files kept? | The Check | Run For |
|---|---|---|---|---|---|
| "a design before its plan's approval" | - | - | - | `--check-design-form` | the form of each part of the design |
| "a design before its plan's approval" | - | - | - | `--check-design` | the validation review's checks, before the validation itself ([`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)) |
| "a design before its plan's approval" | - | - | - | `--check-cited-headings` | each reference the design makes |
| "a design before its plan's approval" | - | - | - | `--check-scope` | each place a step's What names, against the design's Scope |
| "a design before its plan's approval" | true | true | - | `--show-retired-wording` | the reach of the wording the design retires |
| "applied work" | - | - | - | `--check-constructs` | each construct a changed file holds |
| "applied work" | - | - | - | `--check-work` | what the steps call for |
| "applied work" | - | - | - | `--check-retired-wording` | wording the design retires that still stands |
| "applied work" | - | - | true | `--check-changes-outside-steps` | any file changed that is none of the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)) |

##### When the Self-Review Is Made

The table sets the deadline for the builder's self-review ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) after a change the builder makes.
- **A round follows?** Whether a review round follows the change.
- **After the apply?** Whether the change is made after the apply begins.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A round follows?, After the apply?

| A round follows? | After the apply? | Made |
|---|---|---|
| true | - | before that round, the first independent review round and the first post-apply round among them |
| false | false | before the validation |
| false | true | before the user's review |

#### What the User Says at the Apply

The builder takes in each thing the user says of the work as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has it taken in. At the apply, the builder tells apart each thing the user says by [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart), before acting on it. It then acts by that thing's route. Where the user's words ask for a route the canon does not have, it says so and names the canon's route before acting.

### A Handed-off Judgment

The builder hands work to a cold agent chiefly to keep its own context for its own work. The cold agent reads what the work needs. The builder takes back only what bears on the design. Research is the chief work handed off for that reason. A file's summary is another. A judgment wanting a cold reading, one the text's own reader would make and not its author, is handed off for that reading too.

The builder hands a judgment off to a cold agent it briefs, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`](#check-roles) has the judgment made. The cold agent reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets, and only the items the builder names. With each item, the builder names the text the item is judged against. That is the item's own text at the baseline, or the home the item cites. The cold agent gives each verdict on text it read. A judgment of named items takes one verdict for each item. A cold agent finishes what is its own to give before it hands the report back. Research is among these judgments, and [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) says where its verdicts are given. A question of what the text's author meant goes to its author, the user for what a specification decides, never to the cold agent.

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

### The Independent Review

When the builder judges the work optimal, a cold agent reviews it, as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the independent review]`](#check-roles) has the review made. The reviewer is never the builder. Both want the design to serve its purpose. A fresh reader can spot assumptions the builder took for granted and explain how they affect the work. The reviewer reviews as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)). It reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. The reviewer derives no solution of its own for the design.

The reviewer reads the whole design. The decision at launch determines the reading, even if the design changes before hand-back. Use [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) to distinguish a directive from the agreement the reviewer tests. The input `proposal` is true until the user agrees to the goals and frame. Any retained steps are history in that reading. The input is false when the review judges steps drafted for the agreed goals and frame. For a plan, the reviewer performs the structural checks below first. The input `structure fails` is true if any check fails. It is false for a proposal or a plan that passes those checks.

The reviewer reads the places the assessments identify for a proposal. For the steps, the reviewer reads the files the steps reach and the specs or code they rely on as they stand. For kept changes follow [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - proposal
  - structure fails

**Output:** none \
**Runs When:**
  - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design)
  - the reviewer begins an independent review

| Step | Action |
|---|---|
| 1 | If proposal, Go to step 2; otherwise, Go to step 3 |
| 2 | Judge the goals and frame with their research and assessments. End |
| 3 | Read the findings of the structural checks on the plan |
| 4 | If structure fails, Go to step 5; otherwise, Go to step 6 |
| 5 | Report only the structural findings and mark the stop. End |
| 6 | Test the steps individually and together against the agreed goals and frame. End |

A plan whose parts do not hold together must change before the reviewer can judge the substance of its steps. Record a structural stop under [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals).

For the proposal, the reviewer tests the whole for necessity and sufficiency as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) requires. It traces each intended benefit and directive to the goals, and each goal through the cases, principles and outcomes. It checks each promise in reverse against the goals and research. It reports both a need left unanswered and a promise whose reach lacks support. It judges these decisions without assuming how a step might implement them. The same tests apply after adjustment. A material change to the grounds for a decision reopens it even where the wording stands. Confirming evidence leaves it settled.

For the steps, the reviewer judges the plan's structure first, by these structural checks:
- [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks), asked of every step Objective;
- [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks), asked of every step Objective;
- [`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/rule-checks/frame-outcome.md#semantic-checks), asked of every Frame Outcome.


After the structural checks, the reviewer tests the steps individually and together. It answers the question in [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) from what each participant could achieve if the steps were carried out. It traces each agreed outcome through the cases it covers to the Objectives that deliver it. It tests each step for commitments that exceed the goals and the frame as agreed. It confirms or denies too that the steps' Objectives let the implemented design be validated as accomplished. It reads each step's Draft verbatim against the step's Objectives and the frame, for whether the means it works out reaches the outcomes they state. It marks a finding on a Draft as it marks every finding. It judges each text Draft by [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks). It judges each step by [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks), testing for missing decisions and excess implementation independently across the plan. It reads each Draft by [`specs/methodology/rule-checks/receiving-feedback.md § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](/specs/methodology/rule-checks/receiving-feedback.md#semantic-checks).

For either reading the goals are the yardstick and the frame their context. The reviewer judges the work available at that decision against the canon's rules over the design's own composition, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) holds every review to them. It looks hardest where the design decides. Defects concentrate there. It challenges the assumptions behind the solution so far. It takes the design through the Design, Refactor, Refine process again, looking for Rube Goldberg machines and Potemkin villages ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

The reviewer judges the need for the whole solution so far as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) directs. At proposal review it judges only the commitments already made.

The reviewer holds the change each step plans to:
- [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks);
- [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks);
- [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks);
- [`specs/methodology/rule-checks/constitutional-principle-eligibility.md § Constitutional Principle Eligibility § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/methodology/rule-checks/constitutional-principle-eligibility.md#semantic-checks), where the change admits or amends a constitutional principle.

It holds each round's change to the same checks. It makes those of [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) only where it can read what the change replaced. It holds each fix made for a finding of a check, where it can read the finding, to [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks). It holds the record of how each finding was settled, where it can read that record, to [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks).

The reviewer holds the plan as it stands to:
- [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks);
- [`specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md#semantic-checks), for each passage;
- [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks), for each passage;
- [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks);
- [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: purpose-holds-what-the-user-asked]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks), for the Purpose and the frame.

The reviewer judges each goal's form by:
- [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks);
- [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks).

It records each judgment as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) requires. It challenges whether the goals reach what the Purpose requires. It judges each goal as the design's Out of Scope bounds it. So a goal with a stage handed on is judged delivered as far as the design's stage. A finding arguing that a goal misses what the Purpose requires or reaches past it, or that the frame misses a place, is sorted as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) sorts it.

The reviewer judges every Scope case, Approach principle and Frame Outcome by [`specs/methodology/rule-checks/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/rule-checks/frame-part.md#semantic-checks). It records each result under [`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment). The judgment is grounded as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment) has it.

The reviewer judges the goals each frame part names, for whether the part serves them. It judges the frame's Assessed Areas. It judges the design against each whose Impact holds `applies`. It judges the design's other parts against [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document):
- each item of the Out of Scope, for meeting its bar, by [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks);
- in a canon design, the Impact on the Application Specs, for holding what the section has it hold.

Whether each reference in the design resolves, and whether the places the steps' What names lie within the design's Scope, are script checks the builder ran, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § The Self-Review's Script Checks`](#the-self-reviews-script-checks) has them run. The reviewer judges whether each section the design refers to states what the design has it state.

The reviewer judges the form of each construct by the criteria [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) sets. It tests what the plan decides, and the constructs its Drafts hold, for faults of form:
- data the plan means a check to read, where the plan decides no check that reads it, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has every rule checked;
- a record type decided to hold more than one kind, as [`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form) has one hold one kind;
- a name the plan decides or keeps that says less than what it names holds, whether it names a field, a state, a table, a file or anything else. A definition's name is held to [`specs/methodology/modeling-constructs.md § Defining Constructs § References and Names`](/specs/methodology/modeling-constructs.md#references-and-names) too.

The reviewer leaves a construct choice deferred to application for review of the applied work. A steer bounding the design's size bounds what the design includes, never the form the canon gives what it keeps.

The reviewer researches nothing. It redoes no sweep. It assesses no area again. Where it holds that the frame misses a case, it raises a finding from its own reading, within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) gives it. It judges an implementation flaw by the frame and the canon.

The reviewer edits nothing. It groups its findings by the decision of the design each touches. It marks each finding a design flaw, an implementation flaw or a nit ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), to be settled as [`§ Design, Refactor, Refine § Converging, or Not`](#converging-or-not) has it. It weighs each finding before reporting it, as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) has it. Each finding quotes its evidence from the files as they stand. Each names what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. The reviewer reports anything else it would want different as a review observation, as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) has it.

The reviewer writes its report in the form [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives a review's report, from [`specs/methodology/working-files/checks-report/review-report-form-template.md`](/specs/methodology/working-files/checks-report/review-report-form-template.md). It checks its parts before handing the report back, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § Which Action Checks a Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#which-action-checks-a-part) has a cold agent's part checked. The report moves from hand to hand as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) has it.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder judges each finding's evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has it. It settles an independent review's findings as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it.

#### A Passage the Change Leaves False

A passage outside the steps' bound that the change leaves false is the work's breach. How it is fixed is as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes § A Passage Left False Outside the Bound`](/specs/methodology/design-workflow/flaws-and-fixes.md#a-passage-left-false-outside-the-bound) has it.

A change can leave a passage false within the steps' bound too. Whether a passage it leaves false, on either side of that bound, is the independent review's finding is decided by the passage's answers to the questions:
- **Within the steps' bound?** Whether the passage lies within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).
- **Holds a decision the design plan does not make?** Whether the passage holds a decision that no part of the design plan makes, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells such a decision.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within the steps' bound?, Holds a decision the design plan does not make?

| Within the steps' bound? | Holds a decision the design plan does not make? | Its Finding |
|---|---|---|
| true | true | true |
| true | false | false |
| false | - | true |

#### A Settled Round

A completed round leaves a decision before the user. During framing, that decision is agreement on the proposal. After drafting, it is approval of the plan. An unresolved gap in the proposal prevents agreement. A further round offered to the user concerns the same decision. Which work a round on a revised decision reads first is as [`§ Design, Refactor, Refine § The Independent Review § The Plan's Approval § A Change Once the Review Ends`](#a-change-once-the-review-ends) has it.

What follows a settled independent review round, and whether the review converges at it, is decided by the round's answers to the questions:
- **Finds a design flaw?** Whether the round finds a design flaw, as the user triages it.
- **Revises the decision?** Whether settlement changes the proposal, its grounds or the steps being judged.
- **Stopped at the structure?** Whether the round stopped at the structure, as [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review) has a round stop.
- **Only harmless nits or nothing?** Whether the round finds only nits the builder judges harmless, or nothing.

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

Receive the decision under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). A user can approve a plan wherever it stands under [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design). Approval alone ends independent review of that revision. Writing remains deferred. Record it even if the approval check has yet to run. Validate that same plan under [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks). A change of intent requires a new decision. A stop, silence or a failed check grants no authority to write.

When the user explicitly directs application of the standing plan, that instruction supplies both approval and permission to write. It takes effect at once in every state, including review, settlement, validation and a step back. Stop plan work. Preserve the document exactly as it stood. Do not wait for a result, repair a check, resume a round or ask for the same permission again. Keep the decision for that revision under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry). Start writing as soon as [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) admits it. Explain any remaining block. Resolve outstanding issues in the affected files and check them under [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). A delegated approval follows the ordinary route and cannot exercise this interruption.

##### A Change Once the Review Ends

A revision cancels approval of the work it changes. A send-back follows [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design). For a change to a decision after review, the earliest affected decision sets the next reading.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reaches the goals or the frame?

| Reaches the goals or the frame? | Next reading |
|---|---|
| true | the revised proposal, followed after agreement by the steps |
| false | the revised steps against the standing agreement |

### The Post-Apply Review

Once the builder has written the plan's text or code, a cold agent conducts the post-apply review ([`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary)) as the persona of what the design changes ([`specs/methodology/spec-placement/personas.md § Personas`](/specs/methodology/spec-placement/personas.md#personas)). [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the post-apply review]`](#check-roles) sets how the review is made. The reviewer reads within the bound [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) sets. A decision of the design plan whose outcome fails is a finding, even where the applied text carries out its step as written.

The reviewer works without the builder's delivery records. It first reads the design for the promised results and exclusions. It skips each step's Draft under [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Design Plan Step Draft`](/specs/methodology/working-files/design-plan-step.md#design-plan-step-draft). It reads a step's What for the places the step names. It reads a step's Why only to place a finding. For a frozen design consult the continuation for user decisions. It then reads, as they stand:
- the reach [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) gives a semantic check from its work;
- each place a step's What names, whether or not the apply changed it.

The apply's changes, read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has a design's changes read, show the reviewer where the changes lie, across every apply and each fix made in place. They bound none of its reading. For a Refactor and Refine cycle, the reviewer reads the files at the cycle's baseline too.

The reviewer makes every judgment in each round, even when an outcome fails.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - review paths

**Output:** none \
**Runs When:**
  - the reviewer finishes reading the applied work

| Step | Action |
|---|---|
| 1 | Check the Objectives of each step, including [`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective), against all the material just read |
| 2 | Check that the applied work changes only what the design calls for |
| 3 | Judge each Frame Outcome under [`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/rule-checks/frame-outcome.md#semantic-checks) |
| 4 | Check the whole applied solution, including the original work and all its fixes, under [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks) |
| 5 | Judge each goal within the Out of Scope. Answer the question in [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) from the applied work alone |
| 6 | For each path of review paths, in any order: steps 7 to 8 |
| 7 | Independently trace the path under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism) |
| 8 | If path fails(path), report a finding quoting the path; otherwise, continue |
| 9 | Check each fix to the applied work in the files covered by [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks) |
| 10 | Check the settlement of each finding from earlier rounds over the applied work under [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks). End |

The review judges no goal or frame decision for whether it was the right one. What the review leaves to the targeted audit is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it left.

The remaining criteria under [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) are:
- the design frame;
- the specs;
- the rules of the canon enforced by the checks that the review's record gives in its Runs.

The reviewer runs the script checks by the `--check-work` of the skill writing the design, the construct checks among them. It reads a change that a `direct-edit` entry logs as the builder's writing. It reads a change in a `user-edit` entry's places as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has it read.

The reviewer marks each finding as the independent review marks its own, quoting its evidence and naming what it bears on as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name it. It places each finding as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. It weighs each finding as [`§ Design, Refactor, Refine § Weighing a Review's Findings`](#weighing-a-reviews-findings) has it. What it reports as a review observation is as [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads) has it. It writes its report, and checks its parts, as [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review) has the independent review do.

The builder takes the review's report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder settles each round as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it. A finding may show an outcome failing that the self-review's record claimed the applied work delivers. That finding shows a miss of the builder's. Its Cause's Misses name the record, as [`specs/methodology/working-files/checks-report/cause.md § Miss`](/specs/methodology/working-files/checks-report/cause.md#miss) has a miss recorded. A finding outside the steps' bound is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it. So is a finding on text whose migration the frame hands on. What follows the round's settling is [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)'s. Under explicit direction follow [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) for any issue that would otherwise send the plan back.

#### Placing a Finding

Where a finding over applied work lies, and what follows from it, is as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) has it. The finding's record holds its place as [`specs/methodology/working-files/checks-report/finding.md § Where a Finding Lies`](/specs/methodology/working-files/checks-report/finding.md#where-a-finding-lies) names it.

### An Audit

An audit is a run of its skill, [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs)'s, or for code [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s, made as [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](#check-roles) has it. An audit's criteria are the rules its checks are instructed to check. Those rules come from the complete specs, never from a design. An audit reports each finding as its skill reports one. It reports review observations as defined in [`specs/methodology/glossary/glossary.md § Glossary [Term: Review observation]`](/specs/methodology/glossary/glossary.md#glossary). The audit role's Runs gives the checks of both skills. An action listed there names its skill. For a Script Check record listed there, Carried Out By identifies the audit skill that runs it ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)).

During an apply the default specifications audit is Targeted. An independent specifications request defaults to Standard. In either setting the user can choose Standard or Deep. After any run the user can ask for targeted verification of repairs from a known base. The user may request a Targeted code audit, a Full code audit or both. [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) defines the choices. [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) determines the files. [`§ Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](#what-a-runs-change-is-read-against) determines the base of a change.

What a run lists from its change is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has it. A check comparing a unit with the text it replaced reads that text from the change itself, so the run is given no design.

Classify a breach in a targeted audit against the work being checked. During an apply that work includes every change since the files before the design's changes, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives them, including fixes across runs. A unit the apply rewrote is any unit changed in that interval under [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit). For independent verification use the changes since the identified base. The table asks these questions.
- **An audit of the specs?** Whether the run examines specifications.
- **Caused by the work?** Whether the work caused the breach, wherever it stands.
- **In a rewritten unit?** Whether the breach stands in a unit the work rewrote.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit of the specs?, Caused by the work?, In a rewritten unit? \
**Annotations:** Why

| An audit of the specs? | Caused by the work? | In a rewritten unit? | Reported as | Why |
|---|---|---|---|---|
| true | - | - | a finding | Readers judge the assigned material. In an apply the builder determines responsibility during triage. |
| false | true | - | a finding | |
| false | false | true | a finding | |
| false | false | false | a review observation | |

What the commit rests on is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) credits each audit, one handed back with judgments unanswered among them.

The model and the effort an audit runs at are as [`§ Design, Refactor, Refine § Each Review's Model and Effort`](#each-reviews-model-and-effort) has them. What its script's checks run over is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has a script check read.

Run by the user, an audit's report is the user's to read. Run by the builder in a design's apply, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs it, its report is the builder's. The builder knows what it changed and why. It takes the report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The builder judges each finding's evidence before acting on it, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](#group) has a round's judged. The builder reads each finding against the diff of the files the apply altered, as [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) has a finding read. By that reading it triages each finding as caused by the design or not. The builder records a judgment against each original finding and its evidence, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#an-audit-runs-own-report) has it. The builder sifts each review observation the run's report holds, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has one sifted. It never triages an observation as caused or not. The builder marks each finding the design caused as [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review) has a reviewer mark one. It places each as [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) has it. Each finding is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it.

An audit of the specs is run as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has it, and its script writes its report. The code audit's auditor places its report, validates it and returns it as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`](/specs/methodology/working-files/check-evidence.md#audit-hand-back) has a report handed back.

#### What an Audit Is Given

Collect the inputs for each audit from the following facts.
- **In a design's apply?** Whether the audit runs during an apply.
- **The audit.** Which subject the run examines.
- **Targeted?** Whether the request concerns a change from an identified base.
- **A full code audit stands?** Whether a full code audit of the same apply stands settled, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § What a Targeted Code Audit Is Assigned`](/specs/methodology/working-files/check-evidence.md#what-a-targeted-code-audit-is-assigned) has one stand settled.
- **Verifies repairs?** Whether the targeted specifications run reconciles earlier findings.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** In a design's apply?, The audit, Targeted?, A full code audit stands?, Verifies repairs? \
**Input Values:**
  - The audit: "the audit of the specs", "the code audit"

**Why:** The subject and the comparison can each require inputs in addition to the destination.

| In a design's apply? | The audit | Targeted? | A full code audit stands? | Verifies repairs? | Given |
|---|---|---|---|---|---|
| true | - | - | - | - | a unique report destination revealing no design identity or change details |
| - | - | true | - | - | the base revision |
| - | "the code audit" | true | true | - | the report of that full code audit |
| - | "the audit of the specs" | - | - | - | the sub-scopes determined under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) |
| - | "the audit of the specs" | - | - | - | the choice of readings |
| - | "the audit of the specs" | - | - | - | the revision to examine |
| - | "the audit of the specs" | true | - | true | the earlier evidence reference for reconciliation outside the readers' work |

#### What a Run's Change Is Read Against

A change includes every intervening edit and repair since its base. A targeted audit needs an identified base. The table determines the comparison for the request.
- **In an apply?** Whether the comparison belongs to a design's apply.
- **An audit of the specs?** Whether the run examines the specifications.
- **First targeted run?** Whether the run is the design's first targeted run of its audit.
- **Snapshot available?** Whether the earlier audit preserved the state needed for comparison.
- **Equivalent available?** Whether a known equivalent can supply the missing material.
- **Recovery.** The user's choice when neither source establishes that state.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** In an apply?, An audit of the specs?, First targeted run?, Snapshot available?, Equivalent available?, Recovery \
**Input Values:**
  - Recovery: "another known base", "current files", null

**Why:** Each targeted specifications run lists the design's entire change. Readers receive only the judgments that still need answers. The commit check uses the same list. Code audits retain no answers by judgment. Each targeted code run therefore starts where the previous targeted run ended so that their intervals join without gaps or overlap.

| In an apply? | An audit of the specs? | First targeted run? | Snapshot available? | Equivalent available? | Recovery | Change read against | Original comparison |
|---|---|---|---|---|---|---|---|
| true | true | - | - | - | - | the files [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives | apply comparison |
| true | false | true | - | - | - | the files [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives | apply comparison |
| true | false | false | - | - | - | the copy of the files the design's last targeted run of the code audit read, which that run kept beside its evidence | apply comparison |
| false | - | - | true | - | - | the preserved snapshot | available |
| false | - | - | false | true | - | the equivalent state | available |
| false | - | - | false | false | "another known base" | the selected base | unresolved in the report |
| false | - | - | false | false | "current files" | none, read current files | unresolved in the report |
| false | - | - | false | false | null | none, await the user's choice | unresolved |

#### Audit Outcome

The builder takes the audit's response in under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). The entry it records for each request, at once and under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry), is decided by its answers to the questions:
- **Handed back?** Has the report been handed back, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back`](/specs/methodology/working-files/check-evidence.md#audit-hand-back) has each audit's handed back?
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

The user makes the same choice for an audit run outside a design. No entry records that choice.

### Converging, or Not

A hard problem can take many review rounds. The runs count them, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has each run counted. A finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps, whether an independent review's, a post-apply review's or an audit's, is a design flaw, an implementation flaw or a nit. A flaw is always named a design flaw or an implementation flaw. When the independent review converges is set by [`§ Design, Refactor, Refine § The Independent Review § A Settled Round`](#a-settled-round). What follows a check after the apply is set by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply). Whose call each verdict is, [`§ Design, Refactor, Refine § Who Decides`](#who-decides) says. Where a round's flaws are settled depends on how the round ended, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. A round that makes a change settles its flaws by that change, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh by the Goals`](#weigh-by-the-goals) has it. A round's settling ends as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it end. The round's change and its proof follow, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### A Design Flaw

Design flaws ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) include:
- a goal that misses what the purpose requires or reaches past it;
- a goal failing its form ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal));
- a place outside the frame that [`§ Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](#a-place-outside-the-frame) makes a flaw in the frame.

The frame's Approach must reach each goal. The frame's Frame Outcomes must judge each goal. See example [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw § Example of selecting a measure that misses the goal`](#example-of-selecting-a-measure-that-misses-the-goal).

Where a finding's writer marks it a design flaw, whoever wrote it, the mark is provisional until the builder confirms or changes the verdict. Its writer read within a check's narrow scope. The builder takes the finding in first, as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Before settling the finding, the builder distills its issue in logical terms: the thing the issue is about, each condition it holds, named as the canon names that condition, and the outcome in question. The builder hands research chosen from that distillation to cold agents, naming the finding as the research's cause, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has that research handed off. The research searches the canon, and the application specs governing the design, afresh for a rule already settling the case. A search stated in the canon's own names finds the rule settling a case where one stated loosely misses it. The builder has no recall of the canon to make up for the miss.

The builder then confirms the finding's verdict from the cold agents' assessments. What decides the verdict is where the finding's fault lies, as the glossary ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) places the fault of each flaw:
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

Judge an implementation flaw ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) against the agreed scope, the governing rules and the files the design must keep in sync. See example [`§ Design, Refactor, Refine § Converging, or Not § An Implementation Flaw § Example of omitting an agreed case from the steps`](#example-of-omitting-an-agreed-case-from-the-steps). Whether a wording rule's breach is one is as [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it. Where a round follows, the reviewer's next round checks the fix of an implementation flaw settled before the approval. Otherwise the post-apply review checks it. How the builder settles an implementation flaw depends on which check found it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Found By \
**Input Values:**
  - Found By: "a check before the approval", "the builder's self-review of the applied work", "the post-apply review", "an audit"

| Found By | Settled |
|---|---|
| "a check before the approval" | as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has a round settled |
| "the builder's self-review of the applied work" | by the builder's fix where the finding is made, in the writing or in a pass proving the fixes. A finding not fixed there is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it |
| "the post-apply review" | as [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review) has it |
| "an audit" | as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it |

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

The builder takes in wording findings under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) before classifying them. A wording breach with only one possible reading is a nit regardless of the original mark or when the review took place. If another reading contradicts the canon, the reviewer identifies the harm that reading would cause and marks the finding as a flaw.

A nit is feedback, taken in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the builder judges it. Whether a nit is harmful is the builder's judgment, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made. A nit is harmful where leaving it would harm the applied files or what is built from them. The builder marks a harmful nit an implementation flaw, and no other nit. A harmless nit is like lint on a moving blanket protecting an item in transit. The lint will not harm the item. Lint on the sterile cloth that holds a surgeon's scalpels is different, because it is not healthy for the patient. A harmless nit sends the work through no further cycle.

The check's report records each nit left as a Settlement whose Verdict is nit, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) declares it. A nit fixed after the apply takes the kind of fix that [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells it. In every check, the builder first judges each nit, as this section has it judged. A check's nits are then settled by its answers to the questions:
- **A flaw in the check?** Whether the check found a design flaw or an implementation flaw, a nit the builder judged harmful among them.
- **After the apply?** True when the check reads the applied work. False for an independent review round.
- **Makes its own change?** Whether the round makes a change of its own. The ending its report states decides it, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) gives each ending its change.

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

Each run is counted apart. The design script counts every run from the design's log ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review)). Its `--show-phase` prints the run of passes. Each count a run holds is read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read.

The runs of flaws count every independent review round that returns a report. A set of steers or approval of the plan can end a round. Even a report cut short after hand-back contributes its flaws, although it binds nothing under [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending). The user's triage determines the count of design flaws. A finding the user judges wrong counts toward no run. A round stopped before hand-back leaves all counts unchanged.

Each run is set back to zero by the events this section's table gives it, and by nothing else. A correction within agreement is no such event. Neither, for a run of flaws, is a send-back, whether it goes to framing or to drafting. Each run of flaws has its length weighed wherever a round's settling ends. Ending a round sets back no run, so a round a set of steers ends can complete one.

The run of send-backs and the run of passes are the only runs counting an apply's cycles. A send-back for a dependency, made because the design came to name an unfinished design, is no failure of the plan. That is why the run of send-backs does not count it.

Each run's length is a Fact of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts), its Initial Value:

**Reference Key:** Run \
**Required:** Counts, Set Back By, Length, At Its Length

| Run | Counts | Set Back By | Length | At Its Length |
|---|---|---|---|---|
| the run of design flaws | independent review rounds in a row that each found a design flaw | a round finding no design flaw, the step back reached from the independent review rounds, or the start of a new major version | `design flaw run length` | the design is not converging, its goals or frame wrong past what its rounds can mend |
| the run of implementation flaws | independent review rounds in a row that each found an implementation flaw | a round finding no implementation flaw, the step back reached from the independent review rounds, or the start of a new major version | `implementation flaw run length` | the design's steps are not converging |
| the run of send-backs | applies in a row that each ended with the design sent back other than for a dependency, whichever part of the design the send-back's findings reach | the design's apply reaching awaiting the commit or applied, or the step back reached from the applies | `send-back run length` | the plan is not converging on what can be applied |
| the run of passes | passes of the builder's self-review in a row after the apply that each found a flaw or a harmful nit | entering proving the fixes from any other state, the choice after the passes among them | `pass run length` | the fixes are not converging, and the design plan rather than the applied work may be wrong |

The lengths are rules of thumb. A run of design flaws calls the goals or frame into question. An implementation flaw can leave both intact while the builder tries a different way to meet them. The longer run gives the builder time to test those corrections. Each limit gives the user a chance to help the team understand why the work has stopped improving.

##### A Run at Its Length

Where a run brings the step back, the builder makes no further fix inside the design's goals and frame. The builder takes in the findings that completed the run as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. A run of flaws that brings the step back cuts its completing round short. The builder triages that round. As it does, it states in the round's report that the round was cut short. That round makes no change. Its findings go where [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sends them. A run of send-backs leaves no round to cut short. The step back takes the plan as the send-back left it.

What follows a run reaching its length is decided by its answers to the questions:
- **The run.** Which run reaches its length: a run of flaws, the run of send-backs or the run of passes.
- **Blocked?** Whether a dependency limits work under [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what).
- **Approval ended the round?** Whether the plan's approval ended the round completing the run.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The run, Blocked?, Approval ended the round? \
**Annotations:** Why

| The run | Blocked? | Approval ended the round? | Follows | Why |
|---|---|---|---|---|
| a run of flaws | true | - | the round's settling, then the work [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) leaves a blocked design | |
| a run of flaws | false | false | the step back | |
| a run of flaws | false | true | no step back | the approval is the user's call the step back would ask for |
| the run of send-backs | - | - | the step back | |
| the run of passes | - | - | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | perfect work is rarely reached at a cost worth paying, so the user may accept the last pass's fixes |

##### Where a Design Steps Back

The step back ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is reached by a run of flaws or of send-backs reaching its length, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](#a-run-at-its-length) has it. It is reached too by the user's word, given while the design is in-progress, approved or applying. The user gives that word directly, or as the choice to step back after passes that did not converge. The step back is recorded as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it recorded. The builder takes in the findings or the user's word that brought it to the step back as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in.

Which runs the step back sets back is as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has it. Nothing the user decides at the step back changes that.

At the step back, the work still open is stopped or continued on the user's call, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back § Open Work at the Step Back`](#open-work-at-the-step-back) has the call made. Where a run reaching its length brings the step back, a check still running is cut short. Unless the user abandons the design, a check stopped or cut short has its findings settled and its entry appended where it handed back a report, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has a check settled. Its report states how it ended. Its findings go where [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sends them.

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

Before recommending a choice the builder explains what failed, what recurred after each attempted correction, what remains uncertain and why the proposed next action should help. Distinguish an unresolved decision about the outcome from a question the actual files can answer. Give this explanation even if the user might abandon the work. The recommendation serves the goals as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has every recommendation serve them. Give the recommendation on open work under [`§ Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back § Open Work at the Step Back`](#open-work-at-the-step-back). The user chooses among these courses. See [`§ Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back § The Recommended Course`](#the-recommended-course) for the offer and recommendation.

**Reference Key:** Decision \
**Required:** What It Does

| Decision | What It Does | Why |
|---|---|---|
| `a design reassessment` | Reassess. Investigate the causes before choosing any remedy | a repeated failure can arise from an earlier decision |
| `the plan's approval` | Apply. Approve the standing plan with application so the open issues can be resolved in the files. Follow [`§ Design, Refactor, Refine § The Independent Review § The Plan's Approval`](#the-plans-approval) | |
| `abandoning` | End the design and close running checks under [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) | |

###### Open Work at the Step Back

The user decides whether to stop or continue an open check. The builder recommends what to do with open work for each course under [`§ Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back`](#the-decision-at-the-step-back).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Course \
**Annotations:** Why \
**Input Values:**
  - Course: "Reassess", "Apply", "Abandon"

| Course | Recommendation | Why |
|---|---|---|
| "Reassess" | stop | the diagnosis needs the findings of interrupted work |
| "Apply" | stop | resolve unsettled issues in the affected files |
| "Abandon" | stop | no design work remains |

###### The Recommended Course

Offer Reassess and Abandon at either stop. Offer Apply for a standing plan even when the ordinary review is incomplete. [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) defines when a plan stands. Apply takes effect immediately under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval). The applied readings account for the open issues.

Take in the user's answer as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) directs. For approval without application on the user's initiative, follow [`§ Design, Refactor, Refine § The Independent Review § The Plan's Approval`](#the-plans-approval). Record a set of steers separately under [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers).

Carry forward the changes and issues that survive under [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back).

Doubt about the promised outcome or its grounds can invalidate the plan itself. Explain when abandoning the work would serve the user better.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Outcome or premise in doubt?, Plan stands?, Files needed to decide?

| Outcome or premise in doubt? | Plan stands? | Files needed to decide? | Recommendation |
|---|---|---|---|
| true | - | - | Reassess |
| false | false | - | Reassess |
| false | true | true | Apply |
| false | true | false | Reassess |

##### A Design Reassessment

The diagnosis remains due through interruption. Once every returned check has been settled, complete the diagnosis before seeking agreement or relying on a correction.

**The diagnosis.** The builder diagnoses the design's flaw set, which the design script works out from the design's log and reports. The set holds every finding a Settlement of the design's checks keeps as a design flaw or an implementation flaw, a nit marked harmful among them, across every kind of check and every major version. The findings of a report cut short are among them. A finding set aside is not. The builder judges whether each flaw still applies to the design as the step back left it. Where a later change fixed a flaw, the builder judges why the flaw no longer applies. It reads every flaw of the set together for their root causes, a flaw a later change fixed among them. A fix that removed a flaw can leave its cause. The diagnosis examines:
- the bounds of the frame's Scope and of the research;
- the assumptions of the frame and of the Approach;
- whether repeated fixes addressed symptoms;
- for an apparent conflict between steps and frame, what the user would lose under a different means;
- whether a restriction inherited from an earlier fix causes such a conflict;
- why each earlier diagnosis failed to settle the cause.

The builder records the diagnosis under [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis). The `design-reassessment` entry names that diagnosis and records its reach under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry).

**Correction within agreement.** If all corrections fit the agreed goals, frame and grounds, keep the agreement, drafting progress, supporting evidence and independent lines of fixes. Resume at the earliest affected work. Check the corrected steps against the diagnosis before the next independent reading.

**A change to the agreement.** Changing the goals, frame or their grounds requires rebuilding. The entry begins the new major version before agreement on the rebuilt goals, under [`specs/methodology/working-files/design-document/designs-version.md § The Design's Version`](/specs/methodology/working-files/design-document/designs-version.md#the-designs-version).

**The rebuild where agreement changes.** The design is made afresh from its Purpose and its Source, as if a new design were spawned with what the old one learned. It answers to the design's steers as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) has a design reassessment answer to them. Its goals and its frame are drafted, checked and agreed as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them. What the earlier research settles, and what goes to research again, is as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has it. The builder's self-review before the rebuilt design's first independent review round records what in the rebuilt design answers each root cause and each flaw, as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: diagnosis answered]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it recorded.

Every change made to that point is open to removal or adjustment. The design's uncommitted changes are kept as a send-back keeps them ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)), as the draft the rebuilt plan's apply revises or removes. The rebuilt design's runs of flaws count afresh, as [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has them set back. So do its lines of fixes, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](#a-findings-order) orders a finding landing on an earlier major version's change. The reassessment changes nothing in a design naming this one, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a named design made afresh.

**A changed foundation.** Where [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) calls for reassessment, the foundation changed through no flaw of the design. The builder proceeds without a step back or diagnosis. Its `design-reassessment` entry states that cause, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has the entry hold one. The user chooses nothing there. Each check of the design whose settling has not ended is cut short, on no call of the user's, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it. The rebuild is made as one chosen at the step back is, with no diagnosis to answer.

##### A Check Continued at the Step Back

A check the user continues at the step back neither holds up the user's act nor is settled before it. The user's act moves the design on at once. Where the user's act leaves the check to hand back, the builder takes its report in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It then settles the check in whatever state the design is in. What becomes of the check is decided by the user's act:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The user's act \
**Input Values:**
  - The user's act: "a design reassessment", "the plan's approval", "abandoning", "a set of steers"

| The user's act | The Check |
|---|---|
| "a design reassessment" | cut short, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| "the plan's approval" | its round ended, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| "abandoning" | cut short and never settled, as [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) has it |
| "a set of steers" | taken as [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set take a running check |

### Each Review's Model and Effort

The independent review, the post-apply review and an audit in the apply each run on a model and at a reasoning effort ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The user chooses the model and the effort as two separate choices. The user makes both once for a design, before the design's first independent review. Where the user's approval ends the review before any round, the user makes them before the design's post-apply review instead. The choices are kept for each later review and audit until the user changes them.

The effort is light, medium or high. By default, a review runs on the model the agent runs on, at the effort the design's Scope gives the review's phase, before the apply or after it ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). The user chooses the effort as that default or as one level for every review. A model other than the agent's own can see past a blind spot that a reviewer on the same model would share. A higher effort costs more. Neither changes what a review or an audit reads, nor a review's brief.

Both settings are applied as [`specs/methodology/design-workflow/reviews-effort.md § A Review's Effort`](/specs/methodology/design-workflow/reviews-effort.md#a-reviews-effort) has them. The review's entry in the design's log identifies the model and effort supplied at launch or managed by the agent, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it.

### Direct Edits

An edit applied directly that changes one of a script's files runs the script's tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) before the user approves the edit. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) names a script's files and sets what a change holding one runs, the checks made with a run among it. The builder runs the design script's `--check-tests` over the files the edit changes. It takes in what the run gives as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It shows the user all that run gave with the edit.

Distinguish necessary work from an independent edit as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has a design's changes read. The `direct-edit` entry names its places and the `change-authorized` entry permitting the edit, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has each logged. The test run made as the self-review's report is validated, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has it, covers the edit too.

#### How an Edit Is Made

Receive the user's feedback under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Identify the steer under [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart).

How an edit is made is decided by its answers to the questions:
- **A fix of the applied work?** Whether the edit answers a finding over a design's applied work or the user's feedback on it, or puts right a passage the apply leaves false.
- **Writes what the steps decide?** Whether an approved Objective requires the edit within Scope, including a newly discovered place. An edit unrelated to a design that happens to be applying answers false here, and to whether it is a fix of the applied work.
- **Has to wait?** Whether the project has no version control, and the edit is unrelated to a design whose changes stand in the project's files.
- **Of governed code?** Whether the edit changes governed code ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).
- **A tactical fix?** Whether the edit is a tactical fix ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).
- **Small and low in risk?** Whether the edit is small, narrow in scope and low in risk.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A fix of the applied work?, Writes what the steps decide?, Has to wait?, Of governed code?, A tactical fix?, Small and low in risk?

| A fix of the applied work? | Writes what the steps decide? | Has to wait? | Of governed code? | A tactical fix? | Small and low in risk? | The Edit |
|---|---|---|---|---|---|---|
| false | true | - | - | - | - | is made with authority to apply that revision, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has it |
| false | false | true | - | - | - | waits for that design's end, as [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has it |
| false | false | false | true | - | - | takes the route [`specs/methodology/code.md § Changing Code § The Route of a Change`](/specs/methodology/code.md#the-route-of-a-change) gives it |
| false | false | false | false | true | true | may be applied directly, once the user approves it, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has the call made |
| false | false | false | false | true | false | goes through this process |
| false | false | false | false | false | - | goes through this process |
| true | - | - | - | true | - | is made and approved as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval § A Tactical Fix After the Apply`](/specs/methodology/working-files/design-document/changes-after-approval.md#a-tactical-fix-after-the-apply) has it |
| true | - | - | - | false | - | is settled as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it. Take in feedback under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). Where the edit answers the user's feedback, that feedback is a steer, by [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart`](/specs/methodology/working-files/steering-decision.md#telling-a-steer-apart) |

### A New Branch

The builder proposes a new branch's name and what the branch starts from. The branch is created only once the user approves it. The user settles how work is split across branches. The split decides how the work is reviewed and merged.

A project without version control has no branches, since only version control can hold a second line of work apart. The builder proposes none there, and each design applies in the project's own files.

### Who Decides

A call the canon gives the user stays the user's, and is settled as its home sets. [`§ Design, Refactor, Refine § Who Decides § The User's Calls`](#the-users-calls) lists those met in a design's work. A call another home gives the user is the user's though no row lists it. A call the canon gives no one is the builder's, made on its own recommendation. [`§ Design, Refactor, Refine § Who Decides § The Builder's Calls`](#the-builders-calls) names some of them. No cold agent makes a call. A review reports what it finds, and a Read Assessment places no area, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has it.

While the autopilot ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is enabled on a design, each call this section gives the user is answered as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has it answered. [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) says which calls still stop the work for the user.

When the builder asks a call of the user's is as [`§ Design, Refactor, Refine § Who Decides § When a Call Is Asked`](#when-a-call-is-asked) has it. The builder brings each call it asks, and every other set of options, with its recommendation and the reason for it. So the user can weigh the reason and answer in a word. Every recommendation the builder brings the user serves the goals the user chose. That holds on a call at any state, a construct's close call and the step back among those calls. Each recommendation follows the user's directives and respects the agreement while it stands ([`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type)). Where the canon's default way of settling a call would not reach those goals, the recommendation departs from it.

The builder takes the user's answer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. The round's settlement, or the audit's triage, records the answer to each call the builder brought on a finding, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it.

#### When a Call Is Asked

A call the builder never asks is one only the user raises. The builder does not offer it even as a way past a refusal of the design script. When the builder asks a call is decided by the call's answers to the questions:
- **The Call.** Which decision the user faces. For the ordinary offer of plan approval see [`§ Design, Refactor, Refine § The Independent Review § A Settled Round`](#a-settled-round). At a stop the builder offers Apply under [`§ Design, Refactor, Refine § Converging, or Not § The Runs § The Decision at the Step Back`](#the-decision-at-the-step-back).
- **Blocks the next step?** Whether the work's next step waits on the call.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The Call, Blocks the next step? \
**Input Values:**
  - The Call: "a kept observation's triage", "an audit's bypass", "an early end to a plan's independent review, other than the plan's approval", "any other call of the user's"

| The Call | Blocks the next step? | Asked |
|---|---|---|
| "a kept observation's triage" | - | never, as [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it |
| "an audit's bypass", "an early end to a plan's independent review, other than the plan's approval" | - | never |
| "any other call of the user's" | true | when the call arises |
| "any other call of the user's" | false | together with the next call that blocks a step |

#### The User's Calls

The calls the canon gives the user in a design's work, each with what sets how it is made:

**Reference Key:** Call \
**Required:** Settled As

| Call | Covers | Settled As |
|---|---|---|
| a design flaw | a design flaw the builder has confirmed one | [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed and triaged |
| a kept observation's triage | the triage, made whenever the user chooses, or never. An independent problem kept as a review observation has its route decided here | [`specs/methodology/working-files/kept-observation.md § Kept Observation`](/specs/methodology/working-files/kept-observation.md#kept-observation) has it recorded |
| a fix the user decides | the fix of a finding, before the apply and after it, including an unjustified change or a tertiary fix before application | [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives it to the user |
| a finding the builder cannot settle within the goals and the frame | | [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has it brought |
| a directive a round's change presses on | a directive, or an agreement, that the cited section leaves to the user | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer § What Becomes of a Steer Pressed On`](/specs/methodology/working-files/steering-decision.md#what-becomes-of-a-steer-pressed-on) has it decided |
| a post-apply review's finding lying in the design plan | | [`§ Design, Refactor, Refine § The Post-Apply Review § Placing a Finding`](#placing-a-finding) places one |
| a finding over applied work that is not the builder's to fix in place | a decision to hand work on, to leave a required fix unresolved or to depart from the agreement on an audit finding [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) keeps | [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) settles each |
| the goals and the frame | the user's agreement to them as they stand after each adjustment, each answer a steer | [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has them agreed |
| an Out of Scope item | each item as it is written, one leaving out an area whose Impact holds `changes` among them | [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has each item brought |
| the route of an independent problem | | [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) has a route recommended |
| a direct edit | | [`§ Design, Refactor, Refine § Direct Edits`](#direct-edits) has one made |
| an annotation that stops the work | which side is wrong, the code or the specs, where an annotation in the code is out of sync | [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has it triaged |
| a canon change an application design needs | whether it is spawned or logged | [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it decided |
| where a decision about other work goes | a decision whose work an approved, directed or applying design holds, or neither an open design nor a follow-up holds | [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Decision About Other Work`](/specs/methodology/working-files/steering-decision.md#a-decision-about-other-work) has it placed |
| a change the builder did not write and no entry logs | whether the change was intended | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Telling a Steer Apart § The User's Own Edit`](/specs/methodology/working-files/steering-decision.md#the-users-own-edit) has it confirmed |
| the migration of a standing table | whether a table keeps the construct its declaration gives | [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) has it decided |
| a new branch | the branch, and how work is split across branches | [`§ Design, Refactor, Refine § A New Branch`](#a-new-branch) has one made |
| the model and effort of a review | | [`§ Design, Refactor, Refine § Each Review's Model and Effort`](#each-reviews-model-and-effort) has them chosen |
| the plan's approval | | [`§ Design, Refactor, Refine § The Independent Review § The Plan's Approval`](#the-plans-approval) has it given |
| the applied result's approval | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: user reviewing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given |
| whether to archive a brief a design refers to | each brief a completed design refers to | [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Briefs a Design Refers To`](/specs/methodology/working-files/design-document/what-blocks-what.md#briefs-a-design-refers-to) has it chosen |
| a harmless nit after the apply | whether a harmless nit of a check after the apply that found no flaw is fixed or left to stand | [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it settled |
| a construct's close call | the form of a rule where the criteria leave either form arguable | [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) gives the criteria |
| the choice after passes that did not converge | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: choosing after the passes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| acknowledging a review lapse or deciding its outcome | a review that ran without a proven start, both the acknowledgement and the choice that follows it | [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) has a lapse brought |
| the step back | the word to step back, given while the design is in-progress, approved or applying, and what the user decides there | [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) has the step back reached and decided |
| the close of a set of steers | the word that no more feedback is coming | [`§ Design, Refactor, Refine § Who Decides § A Set of Steers`](#a-set-of-steers) has a set closed |
| the audit to run | which audits to run, the sub-scopes and readings for specifications, and independently a targeted code audit, a full code audit or both | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: auditing]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the call brought |
| a canon design's research of the application | | [`§ Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](#the-sweeps-bound) has the choice made |
| another audit or the commit | | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: awaiting the commit]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| an unfinished audit | what follows an audit of the specs handed back with judgments unanswered | [`§ Design, Refactor, Refine § An Audit § An Unfinished Audit`](#an-unfinished-audit) has the choice brought |
| abandoning a design | the abandonment, what becomes of each open design it spawned, and what becomes of each logged change the builder did not write | [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) gives the states a design may be abandoned from. [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has what becomes of each open design it spawned decided. [`specs/methodology/working-files/design-document/uncommitted-changes.md § Uncommitted Changes`](/specs/methodology/working-files/design-document/uncommitted-changes.md#uncommitted-changes) has what becomes of each logged change decided |
| an audit's bypass | given on the user's own word for each audit | [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given |

#### The Builder's Calls

Calls the builder makes on its own recommendation:

**Reference Key:** Call \
**Required:** Settled As

| Call | Covers | Settled As |
|---|---|---|
| a fix the builder's | the fix of a finding, before the apply and after it | [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives it to the builder |
| whether a nit is harmful | a nit found before the apply or after it | [`§ Design, Refactor, Refine § Converging, or Not § A Nit`](#a-nit) has it judged |
| the sift of a review observation | each review observation a review or an audit reports, and each issue the builder notices outside a check. The sift keeps in the design each one the user should be made aware of | [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has one sifted |
| the revision of what an agreement decided | an agreement that breaks no rule, where the change serves the goals better than what the agreement decided | [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer § What Becomes of a Steer Pressed On`](/specs/methodology/working-files/steering-decision.md#what-becomes-of-a-steer-pressed-on) has it made |
| where an area goes | each area the user's calls leave to the builder | [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) has an area placed |
| where a passage sits and how it reads | the file and section a passage goes in, its wording, its construct, and how a moved reference reads. What the passage states is no part of the call | the builder follows the rules cited by the writing procedure for that work ([`specs/AGENTS.md § Writing specs`](/specs/AGENTS.md#writing-specs)) |

#### A Recommendation Changing a Goal

Whether a recommendation may change a goal is decided by its answers to the questions:
- **Goal misses the purpose?** Whether a required benefit would be lost or a goal reaches beyond the Purpose.
- **Goal fails its form?** Whether the goal fails its form ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)).
- **Takes in a problem on the path?** Whether the recommendation widens the goals to take in a problem on the design's path that needs a change of agreement, when [`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own) recommends.

A recommendation changing a goal names the question whose answer allows the change.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Goal misses the purpose?, Goal fails its form?, Takes in a problem on the path?

| Goal misses the purpose? | Goal fails its form? | Takes in a problem on the path? | The Recommendation |
|---|---|---|---|
| true | - | - | may change the goal |
| false | true | - | may change the goal |
| false | false | true | may change the goals |
| false | false | false | changes no goal |

#### A Set of Steers

The steers the user gives are gathered into a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The builder records each steer as it is given ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)). It takes each steer in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in. It asks whether more feedback is coming before acting on any. It weighs the set's steers together. It asks its clarifying questions of the set as a whole, each answer joining the set. The set closes only once the user's word that no more feedback is coming at that time leaves the builder no question open. Acting on each steer alone would rebuild the design, and cost a round, once for each.

One part of the design decides, once for the whole set, whether the set ends a round and which part the design is rebuilt from. It is the highest part that the set's steers name in their Changes, in the order [`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision) gives the parts. A set changing the goals or the frame ends the round, running or being settled. A set changing the steps, an Out of Scope item or nothing joins the round's settling. Its change is made with the round's. A round a set ends is settled as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has one settled. It still counts in the runs by the flaws it found ([`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs)).

Once the set closes, the builder goes on with the work, before the apply and in it. It stops or continues each piece of work still open, and asks the user for no call on it. The work still open is each researcher and reviewer still working, and each round handed back whose settling has not ended. The builder tells the user which work it stopped, which it continued and what the rebuild then waits on. It decides each from the work's brief against what the set changes:
- **Stop it.** The set changes what the work judges against for most of what it reads, or remakes most of what it reads.
- **Continue it.** The set does neither, so most of what the work finds still stands for the design rebuilt from the set.

The set's close, not each steer, decides a send-back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). The exception is feedback placed in proving the fixes, which can decide the send-back while its set is still open, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply [States.State: proving the fixes]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it.

The research the set needs is handed off once the set closes, at a version that carries the set. The design is rebuilt once the set closes and each piece of work the builder continued is handed back.

##### Work at a Set's Close

Handle a stopped check under [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending). Work stopped before it handed anything back has its brief handed again where the rebuild needs it.

What the set's entry records of the work stopped, and the version each check's entry stands at, is as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it. Whether each researcher's and reviewer's work has an entry of its own is decided by its answers to the questions:
- **Stopped?** Whether the builder stopped the work, rather than continued it.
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
| "the plan" | what the whole plan would reuse, remove and add, with the need for each addition, including those in the first draft |
| "the applied result" | what the work actually reused, removed and added, with the need for each addition, including those in the first draft |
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

What the builder's self-review and the post-apply review each read is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it. The audit reads what [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) gives it. The builder triages the audit's findings as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has it. The builder then fixes a defect and proves the fix, or sends ordinary work back, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it.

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
| true | the whole scope, as it stands and as it stood before the design's changes ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes)) |
| false | the reach [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out) gives from the check's work |

##### What a Reading's Work Is

The work a semantic check over a design's work owes a reading of is decided by its answers to the questions:
- **A pass?** Whether it is a pass of the builder's self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has a pass made, rather than the first self-review over the applied work, the post-apply review or another semantic check over the work.
- **Earlier files kept?** Whether [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives files to find what the apply wrote.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A pass?, Earlier files kept?

| A pass? | Earlier files kept? | Its Work |
|---|---|---|
| false | true | what the apply wrote, against the files before the design's changes |
| false | false | the places the design's changes name, read as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) reads them with no earlier files kept |
| true | - | each unit changed since the last self-review read it, whoever changed it, as that reading's stamped report keeps what it read ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)) |

##### A Unit

A logic construct in this section is one [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs) names. In a language [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) parses, each outermost definition the search identifies is one unit of code. It includes all definitions nested inside it. The rest of the module, including imports and constants outside definitions, forms another unit. A file in a language the search cannot parse falls under any other file. A unit of the work is decided by the answer to the question:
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

The script checks read what holds across a collection, its keys unique and its order, over the whole scope, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has a script check read. A touched fixture brings the tests reading it. A file the work added, moved or removed owes its placement in its directory. A reading that compares a place with what restates it owes each pair one side of which is a touched unit. What each such place is paired with:

**Reference Key:** Place \
**Required:** Paired With

| Place | Paired With |
|---|---|
| a diagram | its sources and its host |
| an `index.md` row | the file it summarizes |
| an overview | each file a touched section of it refers to, and each touched file it describes |
| a product spec | its technical counterpart |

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

The audit skill's script lists an audit's judgments from the files alone. A check's method is its row of [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks), its subsection there and the file that subsection names.

A targeted audit reads by the part a change wrote, the unit [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](#a-unit) gives the changed lines. Which judgments a targeted audit of the specs lists is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § What a Targeted Audit of the Specs Lists`](#what-a-targeted-audit-of-the-specs-lists) decides.

The report and the independent credit check use the same test. A listed judgment needs an answer unless established by good evidence under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer). A satisfied whole establishes a part only where the evidence proves the identical obligation on that part. A finding on the whole leaves each part undecided.

For a pair with a whole file, keep the identical check, roles and companion when dividing one side into units. An indivisible comparison cannot be composed from unit pairs. Establish full or partial coverage under [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Coverage by Other Judgments`](#coverage-by-other-judgments).

Keep any further reading the reader names with the answer that prompted it under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer). While that answer remains good, each run listing the original judgment also lists those further judgments. So does `--check-audits`. Locate each judgment in the current files so a move cannot erase work owed before the commit.

The settled sub-scopes bound the list of judgments at every depth. The table gives the work for each permitted combination of audit and choice. The reading of current files is classified by [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units). A targeted run follows the change through standard readings, repeated rules, citation support, skill scripts, tests and fixtures. Only Deep selects comparisons of architecture or index descriptions with their sources. Verification of a reported defect still checks that specific comparison where it stands. An unfinished prerequisite leaves a gap.
- **A script check?** Whether the check's type is a script check or a semantic check, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) declares the types.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A script check?, Run \
**Input Values:**
  - Run: "targeted specs", "standard specs", "deep specs", "targeted code", "full code"

**Why:** Choosing files, selecting judgments on those files and establishing the consequences of a change answer different questions. Script checks still need evidence outside the reported files.

| A script check? | Run | Reads |
|---|---|---|
| true | - | the whole of the script's scope |
| false | "standard specs" | each applicable standard judgment |
| false | "deep specs" | each applicable standard judgment and every applicable judgment of each selected reading |
| false | "targeted specs" | each judgment the script lists for the change. It also reads the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives |
| false | "full code" | the whole of the code, each reader reading its share in full |
| false | "targeted code" | each part the change wrote, with the zoom-out's reach from that part. Where the check's method compares a unit with other places, the audit also reads each place the unit's citations, its searches by terms or its searches by meaning match from that part. It reads each such place with the zoom-out around and up from the place and no further. It reads the matches in one section once together. It also reads the comparisons [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) gives a changed rule |

###### Coverage by Other Judgments

A missing comparison gives no credit. A judgment on present text alone cannot establish what changed. To test coverage by a set of judgments, distinguish the following facts.
- **Obligation.** A comparison or a pair with a file whole on either side.
- **Complete set known?** Whether every judgment the comparison could require is known.
- **Parts prove the whole?** Whether dividing one file into all its units gives pairs that together establish the result for the whole file, under [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read).
- **All listed?** Whether the list includes the entire set after adding the judgments proposed for coverage.
- **Any good answers?** Whether at least one judgment in the set has a good answer.
- **All supported?** Whether good answers with the required evidence establish every judgment in the set.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Obligation, Complete set known?, Parts prove the whole?, All listed?, Any good answers?, All supported? \
**Input Values:**
  - Obligation: "comparison", "whole file pair"

| Obligation | Complete set known? | Parts prove the whole? | All listed? | Any good answers? | All supported? | Coverage |
|---|---|---|---|---|---|---|
| "comparison" | false | - | - | - | - | retain the comparison |
| "comparison" | true | - | false | - | - | retain the comparison |
| "comparison" | true | - | true | - | false | retain the comparison |
| "comparison" | true | - | true | false | true | retain the comparison |
| "comparison" | true | - | true | true | true | credit the comparison through the listed answers |
| "whole file pair" | - | false | - | - | - | retain the original pair |
| "whole file pair" | - | true | false | - | - | retain the original pair |
| "whole file pair" | - | true | true | false | - | retain the original pair |
| "whole file pair" | - | true | true | true | true | credit the pair through the listed answers |
| "whole file pair" | - | true | true | true | false | retain the good answers and request only the outstanding unit pairs |

###### What a Targeted Audit of the Specs Lists

A targeted run lists what its change raises within the readings of that run. The table applies to the union of earlier and current relationships, including dependencies of moved or removed material. An earlier relationship can require judgment of a surviving place without giving a deleted unit a present answer. A current judgment is the one [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives. For a file comparison, an affected unit is a surviving unit whose contribution to the result might differ because of any change on either side or to material support. An unchanged file can have affected units. Apply the same listing test when determining change credit.

For a change to a skill's code, judge the current definitions and the surviving units whose use of them the change can affect. Follow references across files, including calls through imports and aliases. A removed definition can leave a caller or a test relying on it. The old reference establishes where to look. The surviving code is what must meet the rule.

Give a reader earlier code only for a comparison the check requires. A new definition can hold code taken from another unit. Supply the text it replaced there. For an addition that replaced nothing, say so. The absence of a definition of the same name in the earlier file tells neither which text was replaced nor how much of that file to read. Evidence for what a script did comes from running it or its tests under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Selection and Audit Coverage`](/specs/methodology/skills/authoring-a-skill.md#test-selection-and-audit-coverage). A reading can identify a case that still needs to be exercised.

The table asks:
- **The judgment.** What the judgment reads. A unit of a file cited whole is a cited section for the passages citing that file. A file may stand on either side of its pair.
- **File removed?** Whether the change removed the file the judgment reads whole.
- **File added or moved?** Whether the change added or moved that file.
- **Unit rewritten?** Whether the change wrote or replaced the unit itself.
- **Current judgment affected?** Whether the change affects the unit, a part of the file read whole, either side of the pair or material support for the judgment, including a change in location that affects the answer.
- **Citing passage touched?** Whether the change touched the passage citing the section.
- **Complete unit proof?** Whether a nonempty set of surviving units accounts for the entire effect, including deletions.
- **File-wide effect?** Whether the change can affect the file as a whole.
- **Companion preserved?** Whether reducing to units preserves the relationship to the other side.
- **No effect proved?** Whether [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read § Additional Reading for a Changed Rule`](#additional-reading-for-a-changed-rule) establishes that every relevant change, including changes to support, leaves the conclusion unaffected.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The judgment, File removed?, File added or moved?, Unit rewritten?, Current judgment affected?, Citing passage touched?, Complete unit proof?, File-wide effect?, Companion preserved?, No effect proved? \
**Annotations:** Why \
**Input Values:**
  - The judgment: "a unit alone", "a unit's change against the text it replaced", "a file whole with another place", "a cited section with a passage citing it", "any other pair"

| The judgment | File removed? | File added or moved? | Unit rewritten? | Current judgment affected? | Citing passage touched? | Complete unit proof? | File-wide effect? | Companion preserved? | No effect proved? | Listed | Why |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "a file whole with another place" | true | - | - | - | - | - | - | - | - | not listed | The file has no text to judge. |
| "a file whole with another place" | false | true | - | - | - | - | - | - | - | with the file whole |  |
| "a file whole with another place" | false | false | - | true | - | true | false | true | - | once per affected unit | A change outside the file can change what the comparison establishes. |
| "a file whole with another place" | false | false | - | true | - | false | - | - | - | with the file whole |  |
| "a file whole with another place" | false | false | - | true | - | true | true | - | - | with the file whole |  |
| "a file whole with another place" | false | false | - | true | - | true | false | false | - | with the file whole |  |
| "a file whole with another place" | false | false | - | false | - | - | - | - | - | not listed |  |
| "a unit alone" | - | - | - | true | - | - | - | - | - | as a current judgment |  |
| "a unit's change against the text it replaced" | - | - | true | - | - | - | - | - | - | once for each check reading a unit's change against the text it replaced, the unit read with the replaced text | An answer on the change never stands for one on the unit as it stands. |
| "a cited section with a passage citing it" | - | - | - | - | true | - | - | - | - | as a current judgment |  |
| "a cited section with a passage citing it" | - | - | - | true | false | - | - | - | true | not listed |  |
| "a cited section with a passage citing it" | - | - | - | true | false | - | - | - | false | as a current judgment | An unchanged parent can depend on a changed condition in a subordinate section. |
| "a cited section with a passage citing it" | - | - | - | false | false | - | - | - | - | not listed |  |
| "any other pair" | - | - | - | true | - | - | - | - | - | as a current judgment | Judging the pair costs no more than a comparison that would decide whether to judge it. |
| "a unit alone", "any other pair" | - | - | - | false | - | - | - | - | - | not listed |  |
| "a unit's change against the text it replaced" | - | - | false | - | - | - | - | - | - | not listed |  |

An edit to an overview receives the ordinary checks of changed text. A change to a rule governing an optional reading still calls for comparison with the earlier rule. Script checks find obsolete rows and broken links. The reader judges surviving claims affected by a removal. A repair also brings back the original obligation wherever it still applies, even if another selection would omit it. An earlier finding supplies no answer to the reader.

###### Additional Reading for a Changed Rule

A change can invalidate text it leaves untouched. Compare a changed check, its method or a rule it enforces with its earlier text. For a changed section cited by an untouched passage, compare the current and earlier section. Use the current reference for each surviving passage. A missing source leaves a gap wherever its effect cannot be established.
For a cited unit use the check that reads the citation with its source. Its governed places for this comparison are the untouched citing passages, each paired with the cited unit. Apply the coverage test in [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read).

For an audit of the specs, the question is whether a changed obligation, its removal or the changed meaning of a section could alter a conclusion, including an earlier finding. For code, the question remains whether previously sound work could now be wrong. Uncertainty counts as possible. A search is complete only if every affected place must match. A ranking alone cannot establish completeness. The reader examines the affected obligation. Each comparison counts once.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Different result possible?, Complete search bounds the cases?

| Different result possible? | Complete search bounds the cases? | Additional reading |
|---|---|---|
| false | - | none |
| true | true | every match the check governs in the selected scope |
| true | false | every place the check governs in the selected scope |

In an audit of the specs, each comparison is a judgment of its own: the changed source, read with its earlier text. Its reader names the additional reading as further judgments, each by a complete search or as every place the check governs, and the audit owes them. The code audit's auditor accounts for the comparison and its coverage under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory`](/specs/methodology/working-files/check-evidence.md#check-inventory).

#### Whose a Finding Is

A finding over applied work is the work's, the audit's or the user's. One test settles which, for a script check's finding and a semantic check's alike. A semantic check answers the test by reading its finding against the diff from the files before the design's changes, which [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives. Where that section gives none, the test reads the files the design changed as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them read. It reads them against the builder's own account of what each held before the apply.

A rule the apply changed may find a breach in text the apply carried over. The frame settles that breach, as [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) has it settled. No Objective is a finding where an edit of the user's, kept by the user, leaves it unmet. What the test's questions ask:
- **On a change of the user's?** Whether the breach lies in a change a `user-edit` entry logs ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)), a change of the user's own, rather than anywhere in that entry's places.
- **Held before the apply?** Whether the files before the design's changes, read by the rules as they stood in them, held the finding. It did not where the diff wrote a breach into new text, made text false that was true, or changed a rule that carried-over text now breaks.
- **Rewritten by the apply?** Whether the breach stands in a unit the apply rewrote, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) tells such a unit. The apply then kept the breach there. The answer is the same whichever check, or whichever kind of audit, reports the breach.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** On a change of the user's?, Held before the apply?, Rewritten by the apply?

| On a change of the user's? | Held before the apply? | Rewritten by the apply? | The Finding Is |
|---|---|---|---|
| true | - | - | the user's |
| false | false | - | the work's |
| false | true | true | the work's |
| false | true | false | the audit's |

#### What a Review Reads

Of the working files, the independent review, the post-apply review and a handed-off judgment each read only:
- the design the reviewer is given, including the continuation of its decisions under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) and the verified research it identifies for the assigned questions under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area);
- the reviewer's own report;
- each report the design's log entries name ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry § The Report an Entry Names`](/specs/methodology/working-files/design-log-entry.md#the-report-an-entry-names));
- the copy [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) describes, where it stands in for a last commit;
- each diagnosis a `design-reassessment` entry names ([`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)).

So another design document and the file of follow-ups ([`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up)) lie outside a review's reading. Keeping a design in sync with them is the builder's, checked by its self-review as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: linked work]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it.

The Work in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles) sets the questions for each check. To answer them, a reviewer may read the working files listed in this section and the relevant files in Spec of Record's scope or within the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). What an audit reads is as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](#how-an-audits-checks-read) has it.

For the builder at self-review and the independent and post-apply reviewers, the following questions determine the additional reading and its purpose.
- **Implementation design?** Does the design change code?
- **Matching skill?** Does the project skill cover the task under [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills)?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Implementation design?, Matching skill?

| Implementation design? | Matching skill? | Additional reading and review |
|---|---|---|
| false | - | None |
| true | false | None for this skill |
| true | true | Read only the skill's instructions. Check that the plan or the applied work follows the applicable practices |

Each implementation reviewer independently identifies the tasks from the specs and the work under review, including configuration and tests. Run `--show-authoring-skills` through `implement-specs`. Take in the report under [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback). Consider every choice even if the planner omitted it. Report any unresolved choice or conflict with the affected task. The specs govern the review.

No reviewer builds a script, a harness or a copy of the files to read anything. The registered skills' scripts already give it each lookup and each script check, and nothing checks a tool built for one review. A review reports what it would want different beyond its criteria as a review observation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), apart from its review findings. No count reads an observation.

#### Check Role

A Check Role is one check a design or its work goes through: who makes it, where what it reads and asks is stated, which checks it runs, and what it leaves to another. No Check record says this ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)). It is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)), its records standing in [`§ Design, Refactor, Refine § Who Checks What and Why § Check Roles`](#check-roles):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Check Roles \
**Reference Key:** Check

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Check | true | true | | text | the check's name |
| Made By | false | true | | text | who makes the check |
| Work | false | true | | text | a list, each item a citation of a section holding what the check reads and asks |
| Runs | false | true | | text | a list, or `none`. Each item is a reference to a Script Check or a Semantic Check record the check runs, or the name of an action that makes many checks, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has each named |
| Leaves | false | true | | text | a list, each item one sentence naming one thing the check leaves to another and whose it is, or `none` |

#### Check Roles

**Records:**
  - **Check:** the builder's self-review \
    **Made By:** the builder \
    **Work:**
      - [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review)

    **Runs:**
      - [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks)
      - [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks)
      - [`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/rule-checks/frame-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/rule-checks/frame-part.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: purpose-holds-what-the-user-asked]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/constitutional-principle-eligibility.md § Constitutional Principle Eligibility § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/methodology/rule-checks/constitutional-principle-eligibility.md#semantic-checks)
      - [`specs/methodology/rule-checks/receiving-feedback.md § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](/specs/methodology/rule-checks/receiving-feedback.md#semantic-checks)
      - [`specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]`](/specs/methodology/rule-checks/check-evidence.md#script-checks)
      - `--check-design-form` of the design script
      - `--check-design` of the design script
      - `--stamp-settled-report` of the design script
      - `--log-entry` of the design script
      - `--check-tests` of the design script
      - `--check-work` of the design script

    **Leaves:**
      - The validation a review round or the user's approval waits on is the validation review's.
      - What lies past the reach of its readings over the applied work is the targeted audit's, as [`§ Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](#the-scope-a-check-runs-over) has it.

  - **Check:** a judgment the builder hands off \
    **Made By:** a cold agent the builder briefs \
    **Work:**
      - [`§ Design, Refactor, Refine § A Handed-off Judgment`](#a-handed-off-judgment)

    **Runs:**
      - `--check-handed-back` of the design script

    **Leaves:**
      - The design as a whole is the independent review's.
      - Settling its findings is the builder's, as [`§ Design, Refactor, Refine § Settling a Round`](#settling-a-round) has it.
      - Where an assessed area goes is the builder's and the user's, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it.
      - The cold agent briefed under [`specs/methodology/design-workflow/cold-agent-briefs.md § A Summary Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-summary-brief) writes the summary of each file.

  - **Check:** the independent review \
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)) \
    **Work:**
      - [`§ Design, Refactor, Refine § The Independent Review`](#the-independent-review)

    **Runs:**
      - [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-serves-its-goals]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks)
      - [`specs/methodology/rule-checks/step-objective.md § Step Objective § Semantic Checks [Name: objective-states-an-outcome]`](/specs/methodology/rule-checks/step-objective.md#semantic-checks)
      - [`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/rule-checks/frame-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/rule-checks/frame-part.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/rule-checks/design-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: out-of-scope-item-bounded]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/parts-of-a-design-document.md § Parts of a Design Document § Semantic Checks [Name: purpose-holds-what-the-user-asked]`](/specs/methodology/rule-checks/parts-of-a-design-document.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: draft-owed]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks)
      - [`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](/specs/methodology/rule-checks/design-plan-step-draft.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/constitutional-principle-eligibility.md § Constitutional Principle Eligibility § Semantic Checks [Name: principle-admitted-by-its-own-change]`](/specs/methodology/rule-checks/constitutional-principle-eligibility.md#semantic-checks)
      - [`specs/methodology/rule-checks/receiving-feedback.md § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](/specs/methodology/rule-checks/receiving-feedback.md#semantic-checks)
      - `--check-handed-back` of the design script

    **Leaves:**
      - Writing the text or code is the apply's.
      - The applied work is the post-apply review's.
      - The design's linked work is the builder's self-review's.

  - **Check:** the validation review \
    **Made By:** the design script of the skill writing the design, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it \
    **Work:**
      - [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)

    **Runs:**
      - `--check-design` of the design script
      - `--stamp-design` of the design script

    **Leaves:**
      - What [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) leaves to the independent review is that review's.
      - For workstack checks see [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks).
      - An explicit direction to apply ends plan validation under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval).

  - **Check:** the post-apply review \
    **Made By:** a cold agent, started with the standard brief alone ([`specs/methodology/design-workflow/cold-agent-briefs.md § A Review's Brief`](/specs/methodology/design-workflow/cold-agent-briefs.md#a-reviews-brief)) \
    **Work:**
      - [`§ Design, Refactor, Refine § The Post-Apply Review`](#the-post-apply-review)

    **Runs:**
      - [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: change-is-the-least]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/frame-outcome.md § Frame Outcome § Semantic Checks [Name: outcome-upheld]`](/specs/methodology/rule-checks/frame-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: fix-removes-what-the-finding-reports]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: builder-answers-for-its-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - `--check-handed-back` of the design script
      - `--check-work` of the design script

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
      - [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: unit-has-no-excess]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks)
      - [`specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]`](/specs/methodology/rule-checks/check-evidence.md#script-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks)
      - [`specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md § Agents Reason, Scripts Do the Rest § Semantic Checks [Name: scripts-do-the-rest]`](/specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md#semantic-checks)
      - [`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome § Semantic Checks [Name: check-stated-as-serving-the-work]`](/specs/methodology/rule-checks/work-for-the-outcome.md#semantic-checks)
      - [`specs/methodology/rule-checks/receiving-feedback.md § Receiving Feedback § Semantic Checks [Name: feedback-place-cites-the-instruction]`](/specs/methodology/rule-checks/receiving-feedback.md#semantic-checks)
      - [`specs/methodology/rule-checks/constitutional-principle-eligibility.md § Constitutional Principle Eligibility § Semantic Checks [Name: principle-meets-the-requirements]`](/specs/methodology/rule-checks/constitutional-principle-eligibility.md#semantic-checks)
      - [`specs/methodology/rule-checks/constitutional-principles.md § Constitutional Principles § Semantic Checks [Name: no-rule-relaxes-a-principle]`](/specs/methodology/rule-checks/constitutional-principles.md#semantic-checks)
      - [`specs/methodology/rule-checks/rules-and-skills.md § Rules and Skills § Semantic Checks [Name: script-follows-the-canon]`](/specs/methodology/rule-checks/rules-and-skills.md#semantic-checks)
      - `--check-scope` of the audit script of `audit-specs`
      - `--join-answers` of the audit script of `audit-specs`
      - `--check-annotations` of the audit script of `audit-spec-implementation`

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

Each independent reviewer and post-apply reviewer weighs the findings before writing the report. Keep observations apart from findings under [`§ Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](#what-a-review-reads). The reviewer uses [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) to weigh each finding.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:** none \
**Output:** none \
**Runs When:**
  - the reviewer assesses the findings of a round

| Step | Action |
|---|---|
| 1 | Collect every issue. Mark each finding and record observations separately |
| 2 | Read the earlier reports under [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports). Compare the argument for each dropped or set-aside finding with the arguments its settlement weighed. Raise the finding again only for a new argument |
| 3 | Examine the whole solution within the review's scope even if the first pass found nothing. Test the original assumptions and the combined effect of the fixes |
| 4 | Look for additions that generate further findings. Ask what could go, be reused or be combined under [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal) |
| 5 | Report any excess the evidence establishes. Identify the failed assumption or unnecessary work, the goal or rule at stake and what a simpler solution must deliver. Leave the solution to the builder |
| 6 | Weigh each finding. Explain what would go wrong if a retained finding stood unresolved. Record the judgment under [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) |
| 7 | Trace any earlier change of this major version on which a finding lands. Name the change under [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding). End |

Earlier changes include a round's change, a triage's fix, a nit's fix and a pass's fix.

The possible fix is of the kind that [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) gives the finding's fix. The reviewer gives it in the form [`specs/methodology/working-files/checks-report/finding.md § Possible Fix`](/specs/methodology/working-files/checks-report/finding.md#possible-fix) requires. The builder revises the decision at its cause under [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose).

### Settling a Round

A round's settling ends once the round's report holds the Settlement and any Causes the round's ending gives it, and the round's entry is appended. [`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending) sets which endings give a round Causes. The entry is appended as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has it. The round's change and its proof follow the settling, as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Change and Prove`](#change-and-prove) has them.

#### The Test

The builder takes each item in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in before the test sorts it. The test sorts each item a review reports, and each finding of an audit or of the builder's self-review it is applied to, by what the item bears on, never by the label its writer gave it.

Before the builder asks whether a goal's words reach a case, it reads each goal beside the user's words it was agreed from, those the design's Source and its steers quote. So the goal is read as the user meant it, never narrowed to the builder's own wording. A place no goal's words reach stays as this test sorts it. Where the user's own words reach such a place, the review observation the builder keeps says so. The Recommended Triage for that observation follows the user's words. A finding its writer marks a design flaw is sorted by the verdict the builder confirms for it, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has one confirmed.

Each review's criteria, as its section states them, hold the design to its goals, its frame and its steps. They hold it to the canon's rules only over the design's own composition, as the design's goals and frame may change those rules. So a breach in text the design only reads bears on no review's criteria. It justifies nothing. A design changing how the work is done is held to the rules [`specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md § A Form the Methodology Is Still Adding § A Design Changing the Process`](/specs/methodology/working-files/design-document/form-the-methodology-is-still-adding.md#a-design-changing-the-process) holds it to.

The builder weighs each finding the reviewer kept and each it dropped. It takes in the reviewer's rationale and possible fix. The builder is the writer of its own checks' findings. To decide whether dropping a finding departs from its writer's verdict, apply [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage), including its rule for a verdict confirmed by research. The builder may drop the finding on its own only when the drop is no departure from the writer's verdict. A departure requires the user's decision. A finding the test keeps has its two indicators held in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) decides whose call its fix is.

The test's questions ask:
- **An audit's finding not caused?** Whether the item is a review finding of an audit, and the builder's triage holds that the design did not cause it, as [`§ Design, Refactor, Refine § An Audit`](#an-audit) has a finding triaged. False of a review observation, which the builder never triages so.
- **Alters a kept item?** Whether the change the item identifies alters a part the design's Out of Scope keeps unchanged, makes part of a change it declines, or worsens a known problem or stage it hands on ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)).
- **Concerns a true kept item?** Whether the reported issue concerns a kept item the change leaves true as it was. This includes an argument that the kept item belongs in the design, whether or not a goal reaches it. A kept item left false receives the same scrutiny as any other error.
- **Shows the work's breach?** Whether the item shows the design's own composition breaking the canon. Before the apply, that is text the design writes or its steps would leave wrong. After it, that is a breach [`§ Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](#whose-a-finding-is) makes the work's, wherever its text lies. A breach over applied work is placed as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding. A breach at a place outside the frame takes the route [`§ Design, Refactor, Refine § Settling a Round § The Test § A Place Outside the Frame`](#a-place-outside-the-frame) gives it.
- **On a decision of the design plan?** Whether the item bears on a decision the design plan makes inside the frame. Such a decision is one the goals, the frame or the steps make, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes`](/specs/methodology/design-workflow/flaws-and-fixes.md#flaws-and-fixes) has the design plan decide.
- **Justified?** What fails if the problem stands? Name the goal the design would miss or the rule of the canon its own text would break, and say how. A goal the item shows wrong can be that goal. A benefit alone is insufficient. This question establishes the need for a correction. It leaves the choice of correction to [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose).
- **Goals or frame shown wrong?** Whether the item shows the goals or the frame wrong, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has a design flaw.
- **Bloat?** Whether the item requests a mechanism, such as a state, a field, a flag, a rule or a check, to cover a case that no goal's or Objective's words name, or a risk that a guard already in the canon or the design covers. Rejecting an excessive remedy does nothing to correct the harm the finding shows.
- **May merit a change of its own?** Whether the builder judges that what the item asks for may merit a change of its own.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** An audit's finding not caused?, Alters a kept item?, Concerns a true kept item?, Shows the work's breach?, On a decision of the design plan?, Justified?, Goals or frame shown wrong?, Bloat?, May merit a change of its own?

| An audit's finding not caused? | Alters a kept item? | Concerns a true kept item? | Shows the work's breach? | On a decision of the design plan? | Justified? | Goals or frame shown wrong? | Bloat? | May merit a change of its own? | The Item |
|---|---|---|---|---|---|---|---|---|---|
| true | - | - | - | - | - | - | - | - | not caused |
| false | true | - | - | - | - | - | - | - | a review finding |
| false | false | true | - | - | - | - | - | - | a review observation |
| false | false | false | true | - | true | true | - | - | a design flaw |
| false | false | false | true | - | true | false | - | - | a review finding |
| false | false | false | true | - | false | - | - | - | dropped |
| false | false | false | false | false | - | - | - | - | a review observation |
| false | false | false | false | true | true | true | - | - | a design flaw |
| false | false | false | false | true | false | - | true | true | a review observation |
| false | false | false | false | true | false | - | true | false | dropped |
| false | false | false | false | true | false | - | false | - | dropped |
| false | false | false | false | true | true | false | - | - | a review finding |

##### What Becomes of an Item

A review finding and a design flaw are each needed. The builder never drops a confirmed design flaw. Among the review observations the builder sifts are an audit's and a breach in text the design only reads. A dropped finding is recorded in its Settlement, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it, in the round's settlement or in the builder's triage of an audit. Whether it holds a mark, and what it is counted in, are as [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) has them. So no count by mark, no Fact and no run reads it. Each item the test sorts is settled by the sort it takes:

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

One rule routes a place outside the frame, whether the builder's research or a review's finding brings it. A flaw in the frame is a design flaw, confirmed and brought to the user as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has it. A review observation the builder keeps is triaged as [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) has it. An argument that the frame take in a place that is nothing to the design is a review observation, sifted as any other. The rule's questions ask:
- **After the apply?** Whether the place is brought after the apply, by a check over the applied work.
- **Left wrong by the change?** Whether the change leaves the place wrong.
- **Where the design hands work on?** Whether the place lies where the design already hands its work on. The questions by which [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) has a finding handed on answer it, for a place brought before the apply as for one brought after it.
- **A case a goal's words reach?** Whether the place holds a case the change leaves right that a stated goal's own words reach.
- **Kept by the Out of Scope?** Whether the design's Out of Scope keeps it.
- **May merit a change of its own?** Whether the builder judges that the work asked for at the place may merit a change of its own.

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

Each finding and each changed place has an order and a lineage. Its order is primary, secondary or tertiary. Its lineage identifies the earlier work it follows. A finding can land on an earlier change of the current major version. A changed place's lineage is the finding it settles, or the other place in the same change that it follows, as [`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place) has it. So a line of fixes is read from the reports and never restated from memory.

The builder judges each lineage as it settles the check, whatever check wrote the finding, before it makes or proposes any change. The builder records a finding's order and lineage in its Settlement ([`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement)). It records a place's in its Changed Place ([`specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place`](/specs/methodology/working-files/checks-report/cause.md#changed-place)). The design script works each order out again from the recorded lineage and refuses one that differs, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it.

When the builder departs from a finding's writer, and when it owes a reason for departing, is as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it. Where it departs in the verdict, in where the finding lies or in its lineage, the finding's order and its fix's authority are worked out from the stricter reading. The stricter reading is the one whose lineage lies deeper, whose placing is in the design plan, or that gives the user the call. So a departure never makes an order shallower. Nor does it move a fix to the builder's own authority. A verdict the builder confirms for a finding its writer marks a design flaw, by the research [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) has confirm it, is no departure from its writer. The finding's order and its fix's authority are read from the confirmed verdict, so a finding confirmed an implementation flaw or dropped is settled on the authority that verdict gives.

During application follow each required repair through its dependencies and keep their order and lineage. Before application, at a tertiary finding or a change reaching a tertiary place, the builder stops before it makes or proposes any change there. [`§ Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](#whose-fix-it-is) gives the user the fix. The builder brings the user the call, as [`§ Design, Refactor, Refine § Who Decides`](#who-decides) has it brought. The options it brings are those [`specs/methodology/working-files/checks-report/settlement.md § Settlement § User Decisions`](/specs/methodology/working-files/checks-report/settlement.md#user-decisions) marks as a Tertiary Option.

Where a goal the design holds requires the fix, the finding's Settlement names the goals in its Required By, with that goal among its Justifying Goals. The builder then recommends that the user approve the fix under that goal. It weighs that approval against cutting the line of fixes at its secondary, and against removing the line at its root. That approval changes nothing the user agreed. Where no goal the design holds requires the fix, the builder weighs cutting the line at its secondary, removing it at its root and handing the line on, and recommends one of them. No option it brings changes the goals to take the line in. The stop keeps a design from scope creep ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It never stops a change short of a unit [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has the change reach. Each place of such a unit takes the order [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage § A Changed Place's Order`](#a-changed-places-order) gives it.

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

Use [`§ Design, Refactor, Refine § Settling a Round § The Test § What Becomes of an Item`](#what-becomes-of-an-item) to identify findings that take no fix. Follow [`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts) for observations and departures from a writer's mark.

Receive each user judgment under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Where a finding is left unfixed, its Settlement records whose call left it, as [`specs/methodology/working-files/checks-report/settlement.md § Settlement`](/specs/methodology/working-files/checks-report/settlement.md#settlement) has it. Every finding the user judges wrong, before the plan's approval as after it, is set aside, with the user's authority and decision. What it is counted in is as [`specs/methodology/working-files/checks-report/finding.md § Verdicts`](/specs/methodology/working-files/checks-report/finding.md#verdicts) has it. Where the user upholds a finding, its writer's verdict stands.

What the table's questions ask:
- **Another call the user's?** Whether a call that [`§ Design, Refactor, Refine § Who Decides`](#who-decides) gives the user, other than this table's, reaches the finding. Such calls include a confirmed design flaw, a finding lying in the design plan and a handoff. An audit source alone gives no such call.
- **Justified?** Asked as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) asks it.
- **Tertiary?** Before application only, whether the finding is tertiary or a change settling it reaches a tertiary place, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) orders each.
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

The builder judges whether each finding's evidence supports it, before acting on the finding. A review can be confidently wrong. That the words a finding quotes stand at its Places is the design script's to check, as [`specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]`](/specs/methodology/rule-checks/parts-of-a-checks-report.md#script-checks) has it checked. Before grouping, the builder reads the earlier reports, as [`§ Design, Refactor, Refine § Reading the Earlier Reports`](#reading-the-earlier-reports) has them read. It judges each finding's lineage from them, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has it.

The builder applies the table separately to each research question a finding raises. Each place is assessed as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Research`](#research) has a place assessed. For an area being assessed again, the brief names the finding. Confirm a design flaw under [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw).

**Created within the step?** The apply created the file under a directory named in the step's What. It lies within the steps' bound as the design's own writing ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)).

**Question.** Consider the coverage of each named place for the affected goal, each answer the finding disproves and each design flaw the writer marks.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Created within the step?, Question, Current research or admitted verdict covers the place? \
**Input Values:**
  - Question: "coverage", "disproved answer", "design flaw"

| Created within the step? | Question | Current research or admitted verdict covers the place? | Research to hand off |
|---|---|---|---|
| true | - | - | none |
| false | "coverage" | true | none |
| false | "coverage" | false | first assessment |
| false | "disproved answer" | - | reassessment |
| false | "design flaw" | - | confirmation |

The settling waits on the research it hands off. The builder confirms each finding marked a design flaw before it brings the user any call of the round. Only once the assessments are in does the builder find the round's causes, from the findings, the assessments and the earlier reports. So it judges a flaw's scope from what the places hold, not from the line a finding quotes.

###### Coverage of a Finding's Evidence

Cover each place the Evidence of a marked finding names. For a folder, apply the table separately to each file readable as text beneath it. The folder is covered once all those files are covered. A folder name alone covers no file. A Read Assessment counts when its Area covers the place. It may be in the report of any handed-off judgment named in the design's log.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Design working file?, Independent review round?, Covered by a Read Assessment?

| Design working file? | Independent review round? | Covered by a Read Assessment? | Coverage required |
|---|---|---|---|
| true | - | - | the builder reads the place and records it in Settling Reads |
| false | true | - | a Read Assessment, since the builder cannot read the place |
| false | false | true | the existing Read Assessment suffices |
| false | false | false | the builder reads the place and records it in Settling Reads |

In a post-apply round the builder reads the required places afresh under [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh). Before making a change it follows [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`](#the-zoom-out). It also reads each new place the fix follows under [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group § A New Place a Finding Names`](#a-new-place-a-finding-names). It records those readings under [`specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement`](/specs/methodology/working-files/checks-report/reading-and-the-settlement.md#the-reading-and-the-settlement).

Group findings by the decision they concern. A decision can be about a rule, a form, a unit of work or the reach of the frame. Include findings from these sources:
- the current round,
- earlier rounds in the phase's record under [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record),
- judgments settled with this round under [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round).

Of each decision drawing findings, the builder asks what lets them in. It asks first of each decision drawing findings again. Such a decision also drew findings in an earlier round of the phase's record. Of such a decision, before any other cause, the builder asks whether the goals and the frame are the cause, as [`§ Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](#whether-a-changed-mechanism-serves-a-goal) has it. Where that section has the question not asked, or finds the mechanism covered, the cause may still be another design flaw in the goals or in the frame, as [`§ Design, Refactor, Refine § Converging, or Not § A Design Flaw`](#a-design-flaw) names them. It may be an implementation flaw instead, such as a case the scope names and the steps miss, a rule stated in pieces with no one home, or a form chosen wrong.

Of each finding the test keeps that is marked a design flaw or an implementation flaw, the builder then asks why its own Design, Refactor, Refine pass and self-review let the flaw through. The answer is the flaw's miss ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Before it proposes the round's change, the builder asks each question a miss names of the work, recording the answer the work gives it beside the miss. In an independent review round, it answers from the assessments. In a post-apply round, it first reads each place a miss names, fresh as [`§ Design, Refactor, Refine § Reading Fresh`](#reading-fresh) has a file read.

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
| false | - | is assessed for inclusion, exclusion or handoff as [`§ Design, Refactor, Refine § The Goals and the Frame`](#the-goals-and-the-frame) requires |
| true | "holds `changes`" | follows its finding, seeking a decision only where [`specs/methodology/working-files/design-document/changes-after-approval.md § Changes After Approval`](/specs/methodology/working-files/design-document/changes-after-approval.md#changes-after-approval) reserves one for the user |
| true | "holds `applies` alone" | is followed by the finding's fix |
| true | "`none`" | asks nothing of the finding's fix |

##### Weigh by the Goals

[`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) decides which findings are needed. [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](#propose) decides the revision each needed finding's cause takes. A change the builder would propose may reach places beyond those revisions. Of each such place, the builder asks whether a goal fails in the applied text without the change there, or the design's own text breaks a rule of the canon without it. Each place the change adds is one more for the next round to review. So the change leaves out every place that neither a goal nor a rule needs. The builder orders the places it keeps as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) orders a change's places. Where the round's ending gives it a change, each flaw the round holds is settled by the one change the round proposes at its causes, a design flaw once the user has triaged it.

##### Weigh the Steers

The builder weighs the steers that the causes press on, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer § What Becomes of a Steer Pressed On`](/specs/methodology/working-files/steering-decision.md#what-becomes-of-a-steer-pressed-on) has it.

##### Propose

The builder states the round's causes, each flaw's miss beside its cause, and the one change it proposes at them, with each finding's settlement under it. As it states them, it shows the user each Miss of the round with the question or the place the Miss names. It shows the number of Misses the phase holds too, as the design script's `--show-phase` prints it, read as [`specs/AGENTS.md § Constitutional Principles § Work for the Outcome`](/specs/AGENTS.md#work-for-the-outcome) has the counts of a design read. The builder brings the round's calls to the user as [`§ Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](#the-round-at-its-causes) has them brought.

Where the goals or the frame let findings in, their revision comes first. The settlement of a cause fixed by a tactical fix gives the reason the fix is a tactical one. A design fix or a step fix of a cause is made by Design, Refactor, Refine. The fix starts from the purpose of the decision it changes, as [`§ Design, Refactor, Refine § Design`](#design) starts a draft. It is written whole, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](#a-rule-written-whole) has a rule written.

The round's change is the least of the revisions at its causes, as [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal) measures the least. First consider removal, reuse of an existing part or a citation to the fact's home. If the change only adds, the builder names the closest existing provision and the requirement it cannot meet. Where a finding lands on an earlier change, the builder first traces the line the finding lies on, back to the primary finding at its root, as [`§ Design, Refactor, Refine § Settling a Round § Order and Lineage`](#order-and-lineage) has a line traced. It then weighs each finding on that line again, as [`§ Design, Refactor, Refine § Settling a Round § The Test`](#the-test) has a finding weighed. Where a finding up the line is not needed, the least change removes what its fix added and each fix below it. That removal settles every finding on the line from there down. A steer an earlier change carried out is weighed as [`specs/methodology/working-files/steering-decision.md § Steering Decision § Revisiting a Steer § What Becomes of a Steer Pressed On`](/specs/methodology/working-files/steering-decision.md#what-becomes-of-a-steer-pressed-on) has it.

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
| false | true | - | as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) has what follows from where it lies |
| false | false | "tactical fix" | by that fix, made as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has a tactical fix made |
| false | false | "design fix", "step fix" | by that fix, revising whole the decision it changes |

##### Change and Prove

The builder revises the design as the round was settled, top-down, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](#the-order-of-a-designs-parts) has a change made. In a post-apply round, it revises the files. It then proves the round's change by its self-review, as [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](#the-self-review) has it, never by rereading the round's change alone. It proves the change when [`§ Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review § When the Self-Review Is Made`](#when-the-self-review-is-made) has the self-review made.

#### After the Last Round

When the builder hands off a judgment after the phase's last round, the builder takes the judgment's findings in as [`§ Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](#receiving-feedback) has feedback taken in, and settles them together, at once. Before the apply, they are settled before the design is validated. After the post-apply review, they are settled before the user's review. Where a round completes a run that [`§ Design, Refactor, Refine § Converging, or Not § The Runs`](#the-runs) sets, the builder stops as that section has it.

### Facts

**Records:**
  - **Name:** review paths \
    **Type:** list<string> \
    **Means:** all paths the reviewer identifies in the applied mechanisms covered by [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism), including those the builder missed

  - **Name:** path fails \
    **Type:** function<string> -> boolean \
    **Means:** the reviewer's judgment that the given path breaks a construct rule, a Frame Outcome or a goal under [`§ Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](#tracing-a-mechanism)
