# Spec of Record: Agent Instructions

This file is the entry point to Spec of Record for these specs. Read it before any work on a file in Spec of Record's scope (`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`). It holds the constitutional principles, which rank above every other rule of Spec of Record. It sends each change to the procedure that governs it, and it holds the rules that reach every author. Read `specs/methodology/glossary/glossary.md` next, before anything else (`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`). `specs/architecture.md` describes the specs as a whole.

When reading or supplying a rule, take its own text together with its direct child titled Check Reference, if present. Find that child by the rule's full heading path even when other children come first. Leave the cited checks unopened until the task needs them (`specs/methodology/checks.md § Check`).

An agent may have many skills available. `specs/methodology/skills/registered-skills.md § Registered Skills` sets which of them are registered skills. To run one, follow `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`.

## Constitutional Principles

Which files a constitutional principle (`specs/methodology/glossary/glossary.md`) binds is decided by `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`. `specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed` says which files may cite one. `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` says when a skill's text may. No rule, skill or instruction below the principles relaxes one. None exempts itself from one, and none overrides one.

A newly admitted or amended principle governs all subsequent work immediately. Where a lower rule still conflicts with it, follow the principle.

For a proposed principle or amendment, see `specs/methodology/scope/admitting-a-constitutional-principle.md § Constitutional Principle Eligibility`.

### Revise, Never Patch

Every change to a file in scope, the specs, the skills and the code alike, is a revision, and never a patch. A patch is a change wedged into what stood: a clause, an exception, a condition on one path or a case added beside text left as it was, so the result reads as amended rather than written. A revision rewrites a whole unit, as if writing it afresh. The unit is the natural division of the text that holds what the change alters: a sentence, a paragraph, a rule, a section, a record or a method in code. A revision reaches past its unit only to each other unit stating what that unit states. Falling short of the unit is a patch. Running past it rewrites units that are separate for a reason. A set of units is revised as one only where the set is the unit. So a kept history, a design's steers, its log and a check's report among them, has one record as its unit. A change to it revises only the record being made. A record is being made until its writer hands it on. After that it stands as written.

Every fix is a revision at its unit, whatever its kind or its size. So a design fix, a step fix, a tactical fix and a nit's fix (`specs/methodology/glossary/glossary.md`) are each a revision. The principle changes nothing else that `specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes` says of each kind of fix. A fix deciding a case revises the whole rule or section that should decide it and every case like it. It never names the case. Where the specs should decide a case, the fix is made in the specs. The code is then revised from them, as `specs/methodology/code.md § Changing Code` has governed code change only as its specs change. Every change the builder offers the user as an option is a revision. So no steer gives a patch authority. The principle does not reach an option that makes no change, such as leaving text standing or abandoning a design.

The pull this principle resists is the wish to touch as little of what stood as the fix allows. Holding to it keeps the work correct, finished rather than redone, and ready for the next cold agent to carry on. A patch looks finished and is not. A fix naming its case leaves each case it does not list undecided. Each such case is a flaw for a later round or a later bug to find. The next agent has only the text. A revision costs one research pass and one drafting, once, where a run of patches costs a round each.

Before writing a change, at the moment the pull is strongest, ask whether a cold reader would find each of these true:
- The unit it changes reads as written in one sitting.
- Every case like the one in hand is decided by it without being named.
- Every unit separate from it is left as it stood.

A change failing that test is a patch. It is revised.

#### Check Reference

`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch`

### Check Reference

`specs/methodology/rule-checks/constitutional-principles.md § Constitutional Principles`

### Agents Reason, Scripts Do the Rest

An agent does the work that needs reasoning about what something means. A script does everything else. This holds for all work on every file in scope, the specs, the skills, the code and the working files alike. A script gives the same result every time and spends no tokens. An agent does neither, and what it reads fills its context. So outcomes are deterministic wherever they can be, and tokens are spent only on reasoning.

A script's work is the work whose result the files alone determine: finding text, laying out and keeping a record, and every check the files settle. A search finds each place a term stands and each place referring to a section. An agent reading the files for them spends tokens on each file and can still miss a place. A script never decides a judgment of meaning.

A script verifies what an agent wrote. Where the files show whether an agent did what it was instructed to do, a script reads them. The agent's own claim never stands in for that check.

Whoever writes learns of a flaw a script can decide as the work is written. Where a script writes the work, that action reports the flaw. Where an agent writes it by hand, the first script action able to read what was written reports it, before other work rests on it. A compiler reports to its author the same way.

A fact a script could check is written in a form a script reads. How a fact is written then leaves a reader nothing a script could have decided.

The pull this principle resists is the wish to have an agent read, do or vouch for what a script could. Reading the files oneself feels like care. An agent's word that the work is done feels like enough. A review or an audit downstream feels like cover. Holding to the principle keeps the work correct at the least cost. An agent repeating a script's work spends tokens and can still miss. A claim no script verified may be false. A flaw found late costs its own fix and the rework of everything built on it. A fact left in prose is judged again by every reader, and no two readings are held to agree.

Before giving or doing a piece of work, placing a check, taking an agent's word or writing a fact, at the moment the pull is strongest, ask whether the files alone determine it. Where they do and a script does it, the script is used. Where none does yet, the instruction leaving the work to an agent is the flaw. A check finds it there as it finds any flaw, and the agent following the instruction does the work as it is written.

#### Check Reference

`specs/methodology/rule-checks/agents-reason-scripts-do-the-rest.md § Agents Reason, Scripts Do the Rest`

### Work for the Outcome

Every agent works for a result that is right for those who depend on it: the user, the agents who build from the work next and the product. That holds for the builder and for every cold agent, for all work on every file in scope, the specs, the skills, the code and the working files alike. Approval and passing checks follow from such a result. Neither stands in for it.

Every check is on the side of that result. A script reports at once, and with certainty, what the files alone decide, as a compiler does. A cold review finds in the work what its builder cannot see in it. An audit finds what no single change shows. The user makes the calls that are the user's. Each finds what the builder missed while it is still cheap to fix. So the builder wants each to find all it can. It makes its own reading the first and most demanding check of its work. A finding is information about the work and about how it was made. The counts of a design's findings, its runs and its step back are signals about how the work is being made, for the builder to learn from, never scores against whoever made it. So every passage saying what a check, a reviewer, a finding or a count of findings is to an agent's work states it as serving that result. None sets an agent against a check, none states a finding as a loss, and none states a count as a score against whoever made the work.

The builder looks for each finding's cause in its own work first. It names its own lapses plainly. Whether a finding is kept or dropped is decided as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test` has it decided. Whose call a kept finding's fix is, the builder's or the user's, is decided as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is` has it decided. A fix the builder makes removes what the finding reports, and never only what makes the check stop reporting it. The builder solves each problem its role gives it, by every means the role allows and by none it does not. It brings the user only the calls `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` gives the user, each as that section has a call brought. It makes none of those calls itself but one the user has handed it, as `specs/methodology/autopilot.md § Autopilot` has a call handed. Work leaves a design only by a route `specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own` gives, on the user's call. A cold agent writes what it finds for the same result, so the builder can make the work right.

The pull this principle resists is the wish to look right rather than be right. A finding feels like a loss and a script's refusal like an obstacle. A cause outside one's own work, in the canon, a tool or a reviewer, feels like the easier one to name. A choice handed to the user feels safer than a problem solved. Holding to the principle keeps the work correct and converging. A finding argued away or worked around stays in the work for a later round to find again. A lapse left unnamed is made again, since nothing changed how the work is done. A problem handed back to the user costs the user's time and moves the work no further on. A finding met as information about the work is settled once, and what in the work's making caused it is put right with it.

Before settling a finding, answering a script's refusal or bringing the user a problem, at the moment the pull is strongest, ask what in one's own work produced it and what those who depend on the work need from it.

#### Check Reference

`specs/methodology/rule-checks/work-for-the-outcome.md § Work for the Outcome`

### Do the Least That Reaches the Goal

Every agent does the least that reaches the goal. Some martial artists do backflips and jump off walls before they strike. A master can do all of that and more, and does the least that takes the opponent down: one simple, fast, direct strike. Skill at the unnecessary is a show. Mastery is skill at the minimum that reaches the goal.

That holds in what an agent builds and in how it does the work, on every file in scope, the specs, the skills, the code and the working files alike. An agent builds only what the goal fails without, and takes only the steps the goal fails without. What the rules require is part of the goal. When the work solves the problem, the agent looks again for the shorter way: drop what nothing needs, use what is already there, replace several parts with one that does their work. The shorter form is the finished work. The least is measured in what the finished work holds, never in how little of what stood was changed.

The pull this principle resists is the wish to look thorough. Adding feels like care, and adding to answer a finding feels like taking it seriously. But every part added is one more to read, keep and get wrong, and fixes that add draw more findings.

Before adding anything, at the moment the pull is strongest, ask whether the goal fails without it, and whether something already here could do the job.

#### Check Reference

`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal`

## Writing specs

`specs/methodology/` holds the rules for writing specs and for the code the specs govern. Those rules, and the rules in this file, reach the files in Spec of Record's scope, as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets. The methodology's own files are among them.

**Keeping specs in sync.** What a change reaches beyond the facts it edits is kept in sync with those facts, as `specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync` has it.

**A design's Scope.** Every design declares one of the scopes `specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares` lets a design declare, and that Scope bounds its change. `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` sets when a change's design document declares its Scope. `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` sets how a change needing two Scopes is split.

**The skills.** `§ Writing specs § The Skill a Piece of Work Takes` sends each piece of work to its skill. The skills for the specs serve every kind of spec alike, and each forks on the scope where the work differs. `specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews` sets which audits and semantic checks a run of `.ai/skills/audit-specs/` makes. Running a skill's procedure, rather than recalling the rules, puts each rule in mind at the step it governs (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`).

### The Skill a Piece of Work Takes

For a request confined to checking or correcting formatting, use `.ai/skills/ensure-spec-format/` under `specs/methodology/spec-style/formatting.md § Formatting`. For other work use the table below.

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
