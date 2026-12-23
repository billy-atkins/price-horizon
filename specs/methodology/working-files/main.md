## The Working Files

A working file is never committed, since no reader of the specs needs it. Which specs may name one is set in [`specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed`](/specs/methodology/sourcing-and-citation/which-citations-are-allowed.md#which-citations-are-allowed). What a working file settles reaches a reader only through the spec it changes. In construction's terms, a design document is a change order, and the specs are the as-built drawings: the plans kept true to what stands, so the next change starts from the building as it is.

A design step never edits a working file. The skill writing a design maintains its document. The builder changes a follow-up once the user approves its text ([`§ A Follow-up`](#a-follow-up)). Anyone may write a brief at any time. A design changing a working file's form keeps its own working files in the form in force while it is designed and reviewed. They are written and checked by the rules in force, so no round judges its record by a form its steps are still writing. As its apply lands the new form, it brings its own working files to that form, every part of a design document the same way. Its log is among them: an entry's form changes, and its record of its event never does ([`§ Design Log Entry`](#design-log-entry)). Before commit the builder exercises the new checks on this design wherever its records supply the evidence they require. A missing historical fact limits only the conclusion that depends on it. Later checks are recorded in the new form. A design begun after the apply uses the new form from its start. Every other working file is brought to the form when the work next takes it up, as its due, by the builder working it and by no one before then. So no design's work reads another design's working files to bring them to its form, which would fill the builder's context with work that is not its own. Until then, a working file written before a form stands as it was written. A check asked of it reports what the form in force does not take, and a record it holds from before that form is read under the form it was written with. [`§ A Design Document § What Blocks What § A Design Written Under the Earlier Rules`](#a-design-written-under-the-earlier-rules) gives a design written under the earlier dependency rules its reading. A working file lies in `working-files`, a scope no design declares ([`§ A Design Document § The Scope a Design Declares`](#the-scope-a-design-declares)).

**Reference Key:** File \
**Required:** Holds

| File | Holds |
|---|---|
| `.ai/plans/` | the plans the skills write, a design document among them ([`§ A Design Document`](#a-design-document)), and independent briefs under `.ai/plans/briefs/` |
| `.ai/follow-ups.md` | work on the specs, the code or the working files that should be done and is not yet, each as a follow-up ([`§ A Follow-up`](#a-follow-up)) |
| `.ai/tmp/` | the skills' own output, a design's check reports and an audit run's reports among it, the folder a skill's serving process keeps its files in, and the folder a run of the tests writes within |

**A design's folder.** A design's folder is `.ai/tmp/<skill-name>/<design>/`. Every file a design's work leaves under `.ai/tmp/` sits in the design's folder, under the folder of the skill writing the design, so a reader and a script find a design's files by where they sit. A file no design's work writes, such as an audit run's report with the files of the run beside it, or a diagram's render, stays where its own skill puts it. A design's folder holds these kinds of file, each where its row has it:

**Reference Key:** Kind \
**Required:** Sits In

| Kind | Sits In |
|---|---|
| report | `reports/<check kind>/`, named `{n}.md` by the kind and the number of the log entry naming it, as `reports/self-review/3.md` for `self-review-3` ([`§ A Check's Report`](#a-checks-report)) |
| diagnosis | `diagnosis/`, named `{n}.md`, n counting the diagnoses the design's `design-reassessment` entries name, as `diagnosis/3.md` for the third, whatever the count of the entry naming it ([`§ A Diagnosis`](#a-diagnosis)) |
| search | `searches/<kind>/<n>/`: the files the searches of one check write, named as the check's report `reports/<kind>/<n>.md` is, as `searches/adversarial-review/1/` beside `reports/adversarial-review/1.md`; the builder's own searches in `searches/builder/` |
| script | `scripts/` |
| test run | the `tests` subfolder, holding what [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) has a run write |
| backup | `backups/`: a copy of a file taken before the builder changes it, named for the file it copies and the moment it was taken |
| scratch | `scratch/`: every other file, a script's input or output and the builder's working text among it |

So every agent searching in a design's work writes in a folder of its own, a cold agent working its folder out from the report its brief names, and no two agents write one file. Work belonging to no design names the files of its searches where its own work keeps its files, never in the search's own scratch space, and where they go and how long they stay are its own to decide. A design's folder lasts as long as the design's work: as the design finishes it is deleted whole, none of it kept, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a finished design archived. So nothing a design hands on ever needs a file under `.ai/tmp/`, the design's folder among them: a follow-up, a spawned design and the application work a canon design hands on each carry what is needed to take them up, or name operative files to read fresh ([`§ A Follow-up`](#a-follow-up), [`§ A Design Document`](#a-design-document)).

A report not in the form [`§ A Check's Report`](#a-checks-report) gives whose entry is not yet appended sits in the design's `scratch/`, and its check is run again in the form, the design taken up afresh as the user directs.

**A skill's scratch space.** Each skill uses `.ai/tmp/<skill-name>/`. The skill creates the directory if it is not there. Each skill has a directory of its own, so one skill's output is never mistaken for another's. The directory sits under `.ai/tmp/`, so none of it is ever committed. A skill does not delete its output when it finishes. The output is usually the whole point, and something downstream, an agent or a person, is about to read it. What a skill should clean is its *stale* output: a file left behind from a previous run that no longer corresponds to anything, because a reader has no way to tell such a file from a current one. Clear a superseded audit report together with its assignment and evidence only once no work needs the run. The answers an audit of the specs keeps are no stale output: each goes only as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer go.

**A skill's serving process.** A skill's serving process keeps its files in `.ai/tmp/<skill-name>-process/`. A skill whose script runs one process serving the project's callers keeps the files that process is found and reached by in that folder: its lock, its address, and what it records of its own state. The folder is apart from the skill's scratch space, so the process holds no file of the scratch space open while it serves nothing, and never blocks the scratch space from being deleted while no work runs. Like the scratch space, it sits under `.ai/tmp/` and is never committed.

**Test run ownership.** A design's test run writes where the `test run` kind sits in the design's folder. The design's check reports and its test evidence stay inside the design's folder until the design is archived. No test output goes in the design document. Standalone runs use `.ai/tmp/tests/`. The project turn file remains there for all runs. Nested runs stay under their parent run. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) sets what a run writes there, how a project root's runs take turns there, what clears it and what a run leaves in it.

**Briefs.** A brief is a free-form collection of thoughts saved under `.ai/plans/briefs/`. It can hold a discovery, a question to explore, research, a rough approach or anything else worth remembering. It needs no design, template, required fields, validation or approval. Its contents bind no one. The briefs folder is never a skill's plans folder. A brief stays outside the workstack whatever text it contains.

To follow a brief reference, run the shared design script's `--find-brief ./NAME` with the filename from the cited path. The `./` prefix keeps a leading hyphen part of the name. The script checks `.ai/plans/briefs/` and `.ai/plans/briefs/archive/` together. It returns the sole match and gives a `Selection` only for an active brief. Take in the result as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) directs. Report a missing or ambiguous reference without choosing a file. [`§ A Design Document § What Blocks What § Cited Briefs`](#cited-briefs) covers the user's archive choice at completion.

**A skill's plans.** A skill's plans are `.ai/plans/<skill-name>/`. A skill describing a change before making it writes each plan to a file of its own in that directory. The skill creates the directory if it is not there. Each skill has a directory of its own, so one skill's plans are never mistaken for another's. Each plan has a file of its own, so each plan is read, reviewed and handed to a cold agent whole.

An open question about what is specified is recorded in a spec, per [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). A working file never holds one.

## A Design Document

Each design document is a file of its own, one per change taken through the Design, Refactor, Refine process ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)). [`.ai/skills/design-specs/`](/.ai/skills/design-specs) writes each design changing the specs under `.ai/plans/design-specs/`, and [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) writes each design changing code under `.ai/plans/implement-specs/`. Both take this form. A design changing code differs only where [`§ A Design Document § A Design Changing Code`](#a-design-changing-code) sets. A design document is the plan for its change, the plan [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines: its goals, its frame and its steps are what the user's first approval covers, and the text or code its apply writes is not. Each skill's steps and script hold a design to this form. The script reaches the design document tooling the two skills share. The plan, its frame, its steps' Objectives and its Drafts, holds what the design changes, and cites the canon's home for each rule it relies on and leaves as it is, never stating that rule again, as [`§ A Design Document § Semantic Checks [Name: plan-cites-what-it-keeps]`](#semantic-checks) has it judged before the frame is presented and at review. A design's Problem and its frame's Scope leave out nothing the user's words quoted in its Source and its steers ask for: where the user said all, every or everywhere, the Scope's cases bound a kind of place, its research's method says how the places were found, and no list of the builder's stands in for them, as [`§ A Design Document § Semantic Checks [Name: problem-holds-what-the-user-asked]`](#semantic-checks) has it judged as the frame is presented and at review. No audit reads a design ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). A design opens with a level-one heading, `Design Document`, whose section holds the design's fields ([`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)). The design's sections follow as level-two headings. A design holds these parts, in this order:

**Reference Key:** Part \
**Required:** Form, Required, Holds

| Part | Form | Required | Default Value | Holds |
|---|---|---|---|---|
| Name | a `**Name:**` field | true | | the design's slug, the change in a few words in kebab-case ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)). The file is named `{Name}.md`. Other design documents name this one by its Name. One in another skill's plans directory puts this design's directory name and a slash before it, as `design-specs/{Name}` |
| Version | a `**Version:**` field | false | 0.1.0 | the design's version, as [`§ A Design Document § The Design's Version`](#the-designs-version) has it worked out |
| Status | a `**Status:**` field | true | | its state in [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) |
| Source | a `**Source:**` field | true | | what asked for the change: the user's own words, or the finding that raised it |
| Scope | a `**Scope:**` field | true | | the design's Scope, one of the scopes [`§ A Design Document § The Scope a Design Declares`](#the-scope-a-design-declares) lets a design declare, which bounds the files the builder edits, the steps' writing and each direct edit, though not a user's edit, which lies wherever the user made it. It sizes the design's reviews ([`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews)). It is declared as the design is formed, before any file is edited, and kept through every version of the design |
| Spawned By | a `**Spawned By:**` field | true | | the design document this one was spawned from, or none |
| Depends On Designs | a `**Depends On Designs:**` field | true | | the design documents that block this one, separated by semicolons, or none; what blocks a design, and when, is set by [`§ A Design Document § What Blocks What`](#what-blocks-what) |
| Validated | a `**Validated:**` field | true | | the stamp the validation review left once the document passed it, per [`§ A Stamp`](#a-stamp), leaving out the Validated and Status fields, the Design Log Entries section and the Observations section, but each entry naming a report the validation review reads; also hashing each distinct admitted original report by its repository path and its content with line endings normalized as that section specifies, in path order; or none; a stamp current while the design is approved |
| The Problem | a `## The Problem` section | true | | what is wrong, stated on its own, before any fix: only the harm and the evidence that it happened, never what led to it, since each sentence the design does not need is an edge a reviewer can challenge. What it says of the files holds of them as they stand when goals are proposed from it, in each major version, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the builder read it again. The Problem may cite one or more briefs by path for background ([`§ The Working Files`](#the-working-files)). It still states the harm and evidence itself |
| Design Goals | a `## Design Goals` record section ([`§ Design Goal`](#design-goal)) | until the design is complete or abandoned | | the design's goals, or `Not yet stated.` until the user agrees on them, which no design approved or further holds |
| Name Bindings | a `## Name Bindings` record section | on the first rename, retirement or reuse of a goal or step Objective name | | the identities behind the names used by earlier reports, as [`§ Design Goal § Name Binding`](#name-binding) sets |
| The Design Frame | a `## The Design Frame` section | true | | the design frame ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) the user agreed to ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame)), under level-three headings in this order: Scope, Assessed Areas, Research Carried Forward where the frame admits earlier evidence, Approach and Frame Outcomes. Scope holds the cases the change governs in its Cases field, each a record of [`§ A Design Document § Scope Case`](#scope-case), then the method of the research ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) that swept for affected content, never the whole of what it matched. Until it is stated, its Scope reads `Not yet stated.` Assessed Areas is a record section of the areas in the design's scope ([`§ A Design Document § Assessed Area`](#assessed-area)). Approach holds the principles the solution applies, one or more, in its Principles field, each a record of [`§ A Design Document § Approach Principle`](#approach-principle). Frame Outcomes is a record section of the frame's outcomes ([`§ A Design Document § Frame Outcome`](#frame-outcome)). Each case, each principle and each Frame Outcome names the goals it rests on, as [`§ A Design Document § Frame Part`](#frame-part) has it, and each Assessed Area names its contributing goals through its Assessment Sources. What the design assumes of a design its Depends On Designs names stands in its cases and its principles, and in no record of its own. What the change leaves out is its Out of Scope's. A part not yet stated reads `Not yet stated.`, which no design approved or further holds |
| Steering Decisions | a `## Steering Decisions` record section | once the user has steered the design | | each steer the user gave, per [`§ Steering Decision`](#steering-decision) |
| Design Plan Steps | a `## Design Plan Steps` record section ([`§ Design Plan Step`](#design-plan-step)) | true | | the plan's steps, or `Not yet drafted.` until drafting states them, which no design approved or further holds |
| Retired Phrases | a `## Retired Phrases` record section ([`§ Retired Phrase`](#retired-phrase)) | false | none | the wording the design retires, each phrase with its replacement and the places it stays right, a phrase the user turned down while steering among them |
| Impact on the Application Specs | a `## Impact on the Application Specs` section | in a canon design | | the application work the canon change hands on, as [`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds) has it handed on, in a list of items, with what that section has the part hold beside them. An application area whose effective verdicts include `changes` takes an item opening with a bold lead-in, then the area's place, citing the reports holding the contributing verdicts. An application finding that the post-apply review or the audit hands on at the apply takes an item opening with a bold lead-in, then citing the report holding the finding, and the finding. Each item says what the application work must do there and what it is handed on to, a design or a follow-up, in words that need no report to be taken up, since the design's folder goes as the design finishes |
| Design Log Entries | a `## Design Log Entries` record section ([`§ Design Log Entry`](#design-log-entry)) | once the design's first entry is appended | | the design's log: an entry for each check of its work and each event of its workflow, in the order they came |
| Out of Scope | a `## Out of Scope` section | true | | only what the design's own words could be read to include but that it leaves out, so a reviewer spends no time on it, and nothing else, however unrelated. Each item is a part kept unchanged on purpose, a change declined, a known problem on the design's path left no worse, or a stage of a goal handed on. Work handed on is a change declined or a stage, the code a design changing the specs leaves out of sync among it. An area whose effective verdicts include `changes` and that the design leaves out is a change declined, named by an item holding its place right after the item's bold lead-in. Where the change leaves such an area false, its item hands the area's update on. Each item gives its reason. It names no other working file. It names where it goes only where it is a stage or hands work on, the work held where the skill's step handing it on sends it. Each item is the user's call as it is written. The builder brings it in plain words with its recommendation, and writes it only once the user approves it. The item cites the steer approving it, whose Changes holds `Out of Scope item`. Work the design waits on is named in its Depends On Designs instead, and the application work a canon design leaves is in its Impact on the Application Specs, an application area its chosen research found among it |
| Observations | a `## Observations` record section ([`§ Kept Observation`](#kept-observation)) | once the builder keeps its first observation | | each review observation the builder keeps, per [`§ Kept Observation`](#kept-observation), standing last, apart from the plan |

### Semantic Checks

**Records:**
  - **Name:** plan-cites-what-it-keeps \
    **Tests:** a design's plan, its frame, its steps' Objectives and its Drafts, states what the design changes and cites the canon's home for each rule it relies on and leaves as it is; each frame principle that relies on a standing rule cites it where the principle uses it and shows how it supports the conclusion for each materially different case. The frame distinguishes cases where a condition changes the conclusion. A passage restating such a rule is a second statement of a fact with a home, judged as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) judges one, a Draft's copy of the place it stands for aside \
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
    **Tests:** each item of a design's Out of Scope names what the design's own words could be read to include but that it leaves out, a part kept unchanged on purpose, a change declined, a known problem on the design's path left no worse or a stage of a goal handed on, and names where it goes only where it is a stage or hands work on, as this section's Out of Scope row has an item \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per Out of Scope item

  - **Name:** problem-holds-what-the-user-asked \
    **Tests:** a design's Problem and its frame's Scope, read beside the user's words its Source and its Steering Decisions quote, leave out nothing those words ask for; where the user said all, every or everywhere, the Scope's cases bound a kind of place and its research's method says how the places were found, and no list of the builder's stands in for them, as [`§ A Design Document`](#a-design-document) has the Problem and the Scope hold them \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design document

### The Standing Objective

Every step of a design carries one Objective the canon keeps rather than each step stating it: every passage in the reach the post-apply review reads, within the steps' bound or outside it, stays true with the step's change. The builder meets it at the apply, and the post-apply review checks it there, never passage by passage in the steps. What the change made false is told from what stood false before as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) tells a finding the work's, and a passage outside the steps' bound is settled as [`§ A Design Document § Changes After Approval`](#changes-after-approval) has it.

### The Design's Version

A design's version says which state of the design an entry or a report stands at. So an agent or a script finds the reports of the design's current major version from the header and the entries alone. The canon adopts Semantic Versioning for it ([`specs/methodology/external-references.md § External References [Name: Semantic Versioning]`](/specs/methodology/external-references.md#external-references)). The version is written in the standard's form, and its major and minor mean what the standard says, so the rules on which reports bind read in the standard's terms.

A design's goals stand for its public interface. A design with only its problem is in initial development, at 0.1.0, as the standard starts one. The `goals-agreed` entry appended as the user agrees to the goals raises a design in initial development to 1.0.0, as [`§ A Design Document § The Design's Version [Semantic Versioning Elements.Semantic Versioning: 1.0.0]`](#the-designs-version) maps the standard's 1.0.0 onto that agreement ([`§ Design Log Entry`](#design-log-entry)). Each major version's rebuilt goals are agreed the same way, and no check's report stands before the agreement of its major version's goals. After 1.0.0, each counter is raised by its own kind of change:
- **Major.** A design reassessment starts a new major version. Each report remains evidence of the version it read. The rebuilt design identifies the research it carries forward under [`§ A Design Document § Assessed Area`](#assessed-area). Its reviews begin with the new major version.
- **Minor.** A set of steers changing the goals raises it, the reports of its major version still binding the design across it, as [`§ A Design Document § The Design's Version [Semantic Versioning Elements.Semantic Versioning: MINOR]`](#the-designs-version) departs from the standard's minor. The frame, stated after the research the goals direct, is the design's working out of its interface rather than a part of it. A set changing the frame raises the minor too, as the standard lets a substantial change within the private code raise it.
- **Revision.** A revision of the steps raises it, the goals and the frame standing, the standard's PATCH as [`§ A Design Document § The Design's Version [Semantic Versioning Elements.Semantic Versioning: PATCH]`](#the-designs-version) names it.

Comparing two versions' majors is the standard's precedence. A design a split spawns starts at 0.1.0.

The design script alone works the version out from the log, by the entries raising it in the order they stand, a raised counter clearing each counter after it. It writes the version to the header, leaving it out at 0.1.0, its default, and refuses a header version the log does not give. Each entry is stamped at the version of the design its work read, as [`§ Design Log Entry`](#design-log-entry) has it stamped. Each entry raises the counter its row gives:
- **Entry.** The entry's kind.
- **Starts a major version?** Whether the entry is a `design-reassessment` entry, or an old `reassessment` entry whose Decision is other than `go on`. Each records a design reassessment, which starts a major version as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has one start a major version.
- **In initial development?** Whether the version's major is 0.
- **Changes the goals or the frame?** Whether the highest part the Changes of the Steering Decisions a `steer` entry names hold is the goals or a part of the frame ([`§ Steering Decision`](#steering-decision)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Entry, Starts a major version?, In initial development?, Changes the goals or the frame? \
**Annotations:** Why

| Entry | Starts a major version? | In initial development? | Changes the goals or the frame? | Raises | Why |
|---|---|---|---|---|---|
| "design-reassessment", "reassessment" | true | false | - | major | |
| "design-reassessment", "reassessment" | true | true | - | nothing | a design with no report has nothing to make afresh |
| "design-reassessment", "reassessment" | false | - | - | nothing | an old `reassessment` entry whose Decision is `go on` records no design reassessment |
| "goals-agreed" | - | true | - | major | |
| "goals-agreed" | - | false | - | nothing | the major version whose goals it agrees was already raised by the design reassessment before it |
| "steer" | - | - | true | minor | a set of steers raises it once, since its one `steer` entry names each of its Steering Decisions |
| "steer" | - | - | false | nothing | a set changing the steps alone raises nothing of itself, since the `plan-change` its revision brings raises the revision counter, and a set changing nothing raises nothing |
| "plan-change" | - | - | - | revision | |
| not("design-reassessment", "reassessment", "goals-agreed", "steer", "plan-change") | - | - | - | nothing | no other entry changes what the version counts: the step back, the user's approval given there and every check among them |

The version departs from the standard only where a row of its mapping says, each departure deliberate as [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard) has one:

**Table Name:** Semantic Versioning Elements \
**Reference Key:** Semantic Versioning \
**Required:** Section, Treatment

| Semantic Versioning | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| PATCH | 2, 6 | differs: the third counter, named revision, raised by a revision of the steps | the canon's form | every change is a revision, never a patch, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it, so the counter takes the principle's name |
| version increment | 6, 7, 8 | differs: worked out from the design's log by the design script, never set by hand | the canon's form | the log records each event that raises a counter, so a version set by hand could say what the record does not |
| normal version | 2 | differs: 0.1.0 left out of the header, an entry and a report's Reading, as a field's default value is | the canon's form | a field at its default is left out, as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has a default left |
| 1.0.0 | 5 | differs: marks the user's agreement to the design's goals, never a release | the standard's gap | a design publishes no interface; its goals stand for one, and the user's agreement is what defines them, so that agreement marks the version |
| MINOR | 7 | differs: raised once by a set of steers changing the goals or the frame, which may change or drop a goal | the standard's gap | the standard's minor only adds, while a design's reports stay binding across a change to its goals, judged against the goals as they then stand, and no counter of the standard's holds that change |
| pre-release version | 9 | not written | no need yet | a design's state is its Status, and its log records each event, so no spec needs a pre-release part |
| build metadata | 10 | not written | no need yet | no spec needs to tell apart two builds of one version of a design |

### The Record's Checks

Before each adversarial round and before the user's approval, the validation review checks that the design document is a valid document. The design script of the skill writing the design makes it. It checks the document's structure alone. It reads the document, the canon's declarations, the specs needed by a Draft, the current research and the particular earlier reports admitted under [`§ A Design Document § Assessed Area § Research Carried Forward`](#research-carried-forward). It checks original stamps, the source area and renewed search ground before approval. Findings and review counts stay with their own major version. It leaves out each whose entry stands after the design's last `plan-approval` entry, except where an `entered` entry, or a `steer` entry whose set changes the goals or a part of the frame ([`§ A Design Document § The Design's Version`](#the-designs-version)), follows that approval. So research logged after the plan's approval, when the frame is frozen, leaves the validation as it stood, while a design sent back, or one whose goals or frame a steer changed after the approval, reads the research rebuilt for it. How the builder applied the user's steers, and whether the design is right, are the adversarial review's to read ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review)). The steers are that review's account of how the design was shaped. The checks:

**Reference Key:** Check \
**Required:** What The Record Holds, Why

| Check | What The Record Holds | Why |
|---|---|---|
| Form | its heading, its fields and its sections in the order and the form [`§ A Design Document`](#a-design-document)'s table of parts gives them, each block of fields and each list a field holds as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has them, read by its one reader, each blank line placed as [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) has it, with all goals and frame parts stated at either validation. Frame validation accepts an undrafted step section and disregards steps retained from an earlier agreement. Plan validation requires drafted steps and bars constructs and tables in a step Objective ([`§ Design Plan Step § Step Objective`](#step-objective)) | a reader and a script find each part where the form puts it |
| Records | its design goals, its steering decisions, its design plan steps and each other record section, each record holding the fields its type declares, a Type among the values it declares, a steering decision's Changes holding `application research` only as [`§ Steering Decision`](#steering-decision) has it held, beside `the Assessed Areas` and cited by the design's Impact on the Application Specs, and that Impact citing no other steer, and each Name used once; each design log entry's count counting its kind from 1 in the order the entries stand, and each Timestamp no earlier than the one before it; its Version the one its log gives ([`§ A Design Document § The Design's Version`](#the-designs-version)), and the Design Version each entry holds one the log held as the entry was appended; and each check's entry standing after a `goals-agreed` entry of its major version ([`§ Design Log Entry § Script Checks [Name: goals-agreed-before-checks]`](#script-checks)) | a record out of its form is one no script can read |
| References | for either reading, every case, principle and outcome names existing goals. Names within the reading are unique across the parts. For a plan, each Objective names existing goals and outcomes, every goal is served and every outcome upheld by at least one Objective, and each step depends only on earlier steps. Step and Objective references are checked only in the plan | a proposal must stand before steps can support it, and a plan must account for every agreement |
| Lineage | at either stage, each area's combined Impact, sources and placement agree with its effective verdicts. At step review and approval, each area holding a `changes` verdict of its own is reached by a step naming it or a place within it. A change a place only inherits, as [`§ A Design Document § Assessed Area`](#assessed-area) has a place inherit it, is reached through the area it inherits from and asks no entry of the place. Each standing place a step names rests on effective change evidence for a goal it serves. A directory a step names as created under holds no text to assess, so it reaches no area and rests on none. | the proposal rests on research and the plan accounts for the changes it supports |
| Drafts | The checker reports identical replacements and unnecessary file or section Drafts of independently keyed non-logic items against each step's input. [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) determines which files it reads and which findings belong to the step, including surviving references to removed items. The checker reads each complete affected construct against the definition tables the step leaves, with the facts and record types its file declares. A draft changing a binary convention of a construct declares its two literals in [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) in a table with columns Role, True and False. Its Reference Key is Role and its Required list is True, False in that order. The keys are `Field.Required`, `Record.Unique`, `State.Initial`, `State.Terminal`, `State Machine.Protocol`, `Fact.May Be Absent` and `Task.Tolerated`. Each denotes that declaration’s decision wherever inherited. `Field.Required` covers the presence column of field and part declarations. It leaves lists of required columns alone. Each key accepts two distinct unquoted words of letters in the stated order. A field’s Values list quotes each word as [`specs/methodology/modeling-constructs.md § Constructs § Construct § Values`](/specs/methodology/modeling-constructs.md#values) requires. A role without a row keeps its current convention. A malformed table, an unknown or repeated key and a conflict with a definition are errors. Under a changed presence convention, an answer outside the pair is a condition only when it starts with `where`, `when`, `for`, `once`, `in`, `unless`, `while`, `until`, `on` or `if` followed by a space and nonblank text. Each check uses the same interpretation for acceptance and consequences. Other rules in prose and Checks retain their meaning in the specifications in force. The checker reads only the spec annotations of proposed code. A heading citation resolves in the resulting files. Within a self-contained worked example, the depicted file owns its local headings ([`specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction`](/specs/methodology/spec-style/clear-prose.md#example-introduction)). A named file supplies its own targets. A keyed citation selects exactly one part under [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation). [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Fixture Citations in a Draft`](#fixture-citations-in-a-draft) governs fixture citations. | A reviewer can see violations of the proposed rules even when their evidence lies outside the edited item. |
| Draft Places | each Draft's Place lying within its own step's What: a place the What names, a section beneath it or a keyed item within either, or, under a directory the What names, a file not yet standing at that path or a section of such a file | a Draft standing for a place its step does not change drafts text no apply of that step writes |
| Research | of a design not yet approved alone, the research reports it reads, read together: each current evidence match and each affected citer covered for each goal the Search serves by an effective verdict in current or admitted research, whichever share supplies it ([`§ A Check's Report § Script Checks [Name: research-covers-its-matches]`](#script-checks-1)); and each goal the design holds named by Searches by terms that together leave no file of the sweep's bound out, which search every such file for it, and by Searches by meaning that together leave none out, which search only the files their places show, the bound the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives, read as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it read ([`§ A Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]`](#script-checks-1)). Of a design approved, applying or complete, it checks no research against the files | research shared among several cold agents is whole only as a union, so a gap between shares, in what they assessed or in the files their Searches reached, is found before a round reads the frame. Once the plan is approved the frame is frozen, and the files come to hold the apply's own writing, so research taken in from then on is held as the report of the round taking it in is validated, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it held |
| Out of Scope | each item of its Out of Scope citing a steer of its Steering Decisions whose Changes holds `Out of Scope item`, read only of the design the review runs on | an item no steer approves is one the user never made the call on |

Whether the design's citations of other files resolve, and the places its steps' What names against its Scope, are the adversarial review's to judge, beside the design script's `--check-cited-headings` and `--check-scope`, which the builder runs at drafting. `--check-cited-headings` resolves a Draft's Place and the citations its Snippet makes in the files [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) names for each. Whether a step Objective serves its goals and states an outcome, and whether the steps uphold a Frame Outcome, are the semantic checks standing under [`§ Design Plan Step § Step Objective`](#step-objective) and [`§ A Design Document § Frame Outcome`](#frame-outcome). The design's place in the workstack is `--check-workstack`'s, which runs before each validation. The builder takes what it reports in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It puts right what it reports of the design as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) has validating run. A problem it reports of another design is left to that design's builder, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has no builder write a design it is not working.

The validation review reports each problem it finds. The builder takes each problem in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The builder fixes each problem in place, or leaves it to the design's revision, by the kind of its fix, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) has validating settle it. Each attempt has a result in [`§ Design Log Entry`](#design-log-entry). A successful validation for approval also stamps the document ([`§ A Stamp`](#a-stamp)). Before an adversarial round the result alone records the review. A change to the material covered by the stamp requires fresh validation. The builder leaves the earlier stamp in place so the mismatch remains visible.

### Spawning a Change of Its Own

Spawning keeps a design focused, and fixing what stands on its path keeps work from piling up behind it. A design may turn up a problem it did not cause. The design's own breach is never such a problem. That includes an older breach of the canon's rules in text the design's steps rewrite, since the design writes that text. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) decides the design's own breach before the plan's approval, and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) with [`§ A Design Document § Changes After Approval`](#changes-after-approval) decide it after. A problem the design did not cause is on the design's path where it stands in a place the design's steps change and breaks no rule of the canon, such as a case the text misses or a decision gone wrong that the rewrite carries over. It is on the path too where it keeps one of the design's goals from being delivered. Work no goal reaches is a change of its own. A migration of files a rule change leaves out of sync is one, and so is a line of fixes the user hands on at a tertiary finding or place.

The builder recommends a route for each such problem, and the user decides it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a call brought. The questions mean these:
- **Tertiary?** Whether it is a tertiary finding, or a change reaching a tertiary place ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)).
- **Kept by the Out of Scope?** Whether an item of the design's Out of Scope keeps it, a known problem left no worse or a stage of a goal handed on, whichever check reports it.
- **Off any path by its Scope?** Whether it is work of another Scope, as [`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds) splits it, or work in another product module ([`§ A Design Document § A Design Changing Code § One Product Module`](#one-product-module)).
- **Keeps a goal from being delivered?** Whether one of the design's goals cannot be delivered while it stands.
- **In a place the steps change?** Whether it stands in the text the design's steps rewrite: a unit their change is written whole in, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has a unit, never all that a heading a step's What cites holds.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Tertiary?, Kept by the Out of Scope?, Off any path by its Scope?, Keeps a goal from being delivered?, In a place the steps change?

| Tertiary? | Kept by the Out of Scope? | Off any path by its Scope? | Keeps a goal from being delivered? | In a place the steps change? | The Builder Recommends |
|---|---|---|---|---|---|
| true | - | - | - | - | the call the tertiary stop brings, with the options [`§ A Check's Report § Settlement § User Decisions`](#user-decisions) marks as a Tertiary Option |
| false | true | - | - | - | nothing: it is recorded against the item keeping it, or where the item hands its stage on |
| false | false | true | - | - | spawning a design or logging a follow-up, whichever suits how the user means to work it |
| false | false | false | true | - | fixing it by the steps: the frame names it, the steps remove it, and the goal is unchanged; once the plan is approved, the design is sent back for it |
| false | false | false | false | true | widening the goals to take it in, by the route any steer changing the goals takes, the problem joining the design's Problem |
| false | false | false | false | false | spawning a design or logging a follow-up, whichever suits how the user means to work it |

The builder fixes the problems on the path in dependency order. The user may choose another route in every case. A goal's blocker the design cannot remove now may be staged: an Out of Scope item hands a stage of the goal on, to a design or a follow-up. Before the plan's approval, any other problem may be left in the Out of Scope as a known problem the design leaves no worse. After the approval, a problem the user leaves is ignored, as [`§ A Design Document § Changes After Approval`](#changes-after-approval) has it. Work that changes only working files is logged as a follow-up, never spawned, since no design changes a working file ([`§ The Working Files`](#the-working-files)). The user approves each spawned design before it is written, with its text shown first, and each follow-up as [`§ A Follow-up`](#a-follow-up) has it. Nothing is spawned, logged or taken in on the builder's own call, so a migration of specs or code to a new rule or standard is always the user's deliberate choice. Work is spawned or logged when it is deferred, not when the design completes. A spawned design's Spawned By names the design it came from, so each design, and each review of it, holds one change. The design's research still reaches what the spawned change touches, and only the spawned design's steps change it.

### What Blocks What

A design's Depends On Designs is the one record of what blocks what. It names each design that must finish before the design naming it is worked past its frame, spawned or not, as an application design names the canon design whose rule it follows. A spawned design is named in the Depends On Designs of the design it came from where that design cannot finish without it. A spawned design that can be worked before or after the design it came from is not named there. A workstack is worked from the designs nothing blocks, back toward the design it began from. The design script's `--show-workstack` shows beside each design in a plans folder the count of its kept observations whose Triage is open ([`§ Kept Observation`](#kept-observation)), and nothing beside a design holding none.

**What a name means.** A name in a design's Depends On Designs is read from the plans folders as they stand, each time it is read, and never from an event having reached the design naming it. The working files are plain files. The user may move or delete any design at any time, and nothing done as one design finishes can be counted on to reach every design naming it. A plans folder is a skill's plans directory, as [`§ The Working Files`](#the-working-files) has one, and a design stands in it where its file sits directly in that directory. A design document standing anywhere else, in an `archive/` beneath a plans folder among them, is no design of the workstack: no action of the design script reads it as one, and none writes it. What a name means is decided by its answers to the questions:
- **Stands in a plans folder?** Whether a design of that name stands in a plans folder as the name is read.
- **The named design's Status.** The Status of the design so standing: a state of [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through), or, written as none of them or left out, no state.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stands in a plans folder?, The named design's Status

| Stands in a plans folder? | The named design's Status | The Name |
|---|---|---|
| true | "not-started", "in-progress", "approved", "applying" | names an unfinished design, which blocks the design naming it |
| true | "complete", "abandoned" | names a finished design, so the foundation of the design naming it has changed |
| true | not("not-started", "in-progress", "approved", "applying", "complete", "abandoned") | names an unfinished design whose Status is no state, which blocks the design naming it until its own builder brings the Status to a state |
| false | - | names a gone design, so the foundation of the design naming it has changed |

A gone design is one moved to an `archive/` or elsewhere, deleted, or never there under that name. A name means what the table gives it wherever it is read, however and whenever the named design came to stand as it does. A name that a complete or an abandoned design holds is that design's history: no check reports it, and nothing follows from it.

**A blocked design.** A design is blocked while its Depends On Designs names an unfinished design. A blocked design may reach joint agreement through the proposal review in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design). Its goals and its frame are agreed, which shows how the designs fit together, and then it waits. A blocked design may still be found past its framing, having come to name the design after its frame was agreed, or having been worked under the earlier rules. Its work then stops, and it goes to waiting. Every transition of a design's Status, of its work and of its apply follows from the rule. Work past a design's framing begins only once it names no unfinished design. It takes no step back: the user reshapes it by steers at its framing, or abandons it. A design is applied only once its Depends On Designs names none, so designs apply in dependency order.

A design that comes to name an unfinished design after its frame is agreed stops where its work stands and goes to waiting, by the route the machine governing it gives. [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) routes a design in progress, a round already handed back being settled first. [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) routes an approved design, which goes back to in-progress. [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) routes an applying design, which is sent back, its changes kept as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) keeps a send-back's.

While the proposal is open a blocked design can complete its self-review, validation, independent review and settlement. Agreement leaves it waiting. The design script refuses work on steps, plan approval and application throughout the block. It accepts the result of an attempt already under way and the user's decisions about the work. The builder takes each refusal in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The script's `--check-workstack` reports an approved or applying design naming an unfinished one.

**A changed foundation.** A design whose Depends On Designs names a finished or gone design waits to be freed. What it was framed against has changed: a finished design's apply wrote the files, or the design it waited on was dropped or is no longer there. Its builder frees it as it next works it, before any other act on it, as [`§ A Design Document § What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed. Until the design is freed, `--log-entry` accepts only `observation-triaged` ([`§ Kept Observation`](#kept-observation)). The script records the history boundary with that entry if the log has none. `--show-workstack` shows the design as waiting to be freed. A named design that a design reassessment makes afresh, without its finishing, changes nothing in the design naming it. That design holds only its goals and its frame, and is reassessed as the named design finishes.

**One design written.** No action of the design script writes a design document other than the one it is run on. So a design's finishing writes nothing in the designs naming it, and no builder releases, moves back or otherwise writes a design it is not working.

**A finished design.** A design finishes as its Status enters complete or abandoned ([`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through)). As it finishes, its builder archives it by the design script's `--archive-design`, a complete design once its changes are committed. The action deletes the design's folder under `.ai/tmp/` whole, none of it archived, then moves its design document to the `archive/` beneath its plans folder, which keeps its record of what was decided and why. It refuses a design not yet finished, so no agent deletes a design's files by hand. No design reads a finished design for anything but its Status, and an archived design stands in no plans folder, so every design naming it reads it as gone. `--show-workstack` lists each finished design not yet archived, to be archived. When a design is abandoned, each open design it spawned goes on as a design of its own, or is abandoned with it, as the user decides. A Spawned By naming a design since archived or deleted stays, as the spawned design's history.

The user's choice about cited briefs follows [`§ A Design Document § What Blocks What § Cited Briefs`](#cited-briefs). The design's own archive proceeds independently.

#### Cited Briefs

The builder uses this table for each distinct brief the design cites. Take in each script result and the user's answer as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) directs.
- **Complete?** Whether the design finished as complete.
- **Active match?** Whether the lookup in [`§ The Working Files`](#the-working-files) returned a `Selection`.
- **Choice.** Whether the user has yet to be asked, chose to archive this brief or gave no such approval. The builder may ask about several briefs together.
- **Move accepted?** The result of `--archive-brief ./NAME SELECTION` on the shared design script. For the user's archive choice, pass the filename and the `Selection` from the lookup. The script rechecks the selected file and refuses a changed match or occupied destination.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Complete?, Active match?, Choice, Move accepted? \
**Input Values:**
  - Choice: "unasked", "archive", "no approval"

| Complete? | Active match? | Choice | Move accepted? | Outcome |
|---|---|---|---|---|
| false | - | - | - | Skip the lookup and leave the brief alone. |
| true | false | - | - | No choice or move is due. |
| true | true | "unasked" | - | Ask the user once whether to archive this brief. |
| true | true | "no approval" | - | Leave the brief in place, including when the user gives no answer. |
| true | true | "archive" | false | Report the refusal. Leave the files in place. |
| true | true | "archive" | true | The brief moves to `.ai/plans/briefs/archive/` under its original name. Earlier references still work. |

#### Freeing a Design

A design is freed by an act made on that design alone, before any other act on it, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-order-of-a-designs-work) has the freeing come first. Recording a kept observation's triage is no act of its work and waits on no freeing ([`§ Kept Observation`](#kept-observation)). Two actions of the design script make it. Its `--check-design-names` writes nothing. It reports the design's own Status where that is no state, written as none of the states [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) gives or left out, and each of the design's own names that is finished or gone, and which of the two, so a misspelled name is seen before anything is written. The builder takes what it reports in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. A design whose own Status is no state is freed of nothing until its Status is a state, as [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) has such a Status settled. Its `--free-design` then frees the design by its state. What the freeing writes is decided by its answers to the questions:
- **The design's Status.** The Status of the design being freed, as it is freed.
- **Goals agreed?** Whether the user's agreement to the design's goals stands in its log in its current major version, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: goals agreed?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The design's Status, Goals agreed? \
**Input Values:**
  - The design's Status: "not-started", "in-progress", "approved", "applying", "complete", "abandoned"

| The design's Status | Goals agreed? | The Freeing |
|---|---|---|
| "complete", "abandoned" | - | writes nothing |
| "not-started", "in-progress", "approved", "applying" | false | removes each name of a finished or gone design from the design's Depends On Designs, recording the removed names as `dependencies-cleared` in a design using the current history |
| "not-started", "in-progress" | true | removes each name of a finished or gone design from the design's Depends On Designs, and appends the `design-reassessment` entry |
| "approved", "applying" | true | removes each name of a finished or gone design from the design's Depends On Designs, appends the `design-reassessment` entry, moves the design's Status to in-progress, and appends the `entered` entry of that move |

A design freed with its goals agreed is reassessed. Its `design-reassessment` entry holds its Cause, a changed foundation with each design it was freed from, as [`§ Design Log Entry`](#design-log-entry) has the Cause written, and starts a major version ([`§ A Design Document § The Design's Version`](#the-designs-version)). The design reassessment is made with no step back and no diagnosis, since no flaw of the design caused it. In every other way it is made as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a design made afresh: its work begins at framing, its goals are agreed again, its frame re-establishes the earlier verdicts and search coverage it can use. An applying design so freed has its apply end as a send-back ends, its uncommitted changes kept as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) keeps a send-back's. Each check of the design whose settling has not ended as it is freed is cut short, as [`§ A Check's Report § Check Ending`](#check-ending) has it. A design freed before its goals are agreed takes no major version, and its work goes on from its Problem.

#### A Design Written Under the Earlier Rules

Designs written under the earlier dependency rules stand in the plans folders. Nothing writes one before its own builder next works it, as [`§ The Working Files`](#the-working-files) has a working file brought to the form in force. Until then, each state those rules left a design in has one reading. Its builder takes in the report naming it as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in:

**Reference Key:** State The Earlier Rules Left \
**Required:** Reported By, Reading

| State The Earlier Rules Left | Reported By | Reading |
|---|---|---|
| its frame's Scope holds a Reliance | `--check-design-form`, naming each design a Reliance names that its Depends On Designs does not | its builder brings it to the form in force as it next works it: each design a Reliance names is written into its Depends On Designs where it is not there, and the Reliances are removed |
| it is approved or applying while its Depends On Designs names an unfinished design | `--check-workstack` | its builder moves it back to in-progress as it next works it, an applying one sent back, and it then waits at its agreed goals and frame |
| its steps were drafted or reviewed while its Depends On Designs names an unfinished design | no check | nothing is wrong with it as it stands: its work goes no further, and `--log-entry` refuses each further entry of that work |
| its log holds an `entered` entry whose Reason is a dependency's finishing or its move back | no check | the entry stands as it was written, read under the values it was written with, and the design script appends no such entry |

Once a design holds the form in force, its Depends On Designs alone decides it, as that field decides every design. A name of an unfinished design has it wait at its frame. A name of a finished or gone design has it freed and, its goals agreed, reassessed. So a design the earlier rules held to revise, for a finished design they had removed from its Depends On Designs, names that design again once its Reliance becomes a name, and is reassessed.

### A Form the Methodology Is Still Adding

A design changing the methodology may add a form, such as a part of a design document or a record type. While it is designed and reviewed, its own record keeps the forms in force, as [`§ The Working Files`](#the-working-files) has a design's own working files keep them. So the validation review checks it as it checks any design, and no design is validated by hand. It takes the form as its apply lands it. Another design whose record would use that form names the design adding it in its Depends On Designs, and takes the form once that design's apply lands it.

#### A Design Changing the Process

A design changing how the work is done runs under the process rules it writes. Before the apply, it is reviewed and settled by those rules wherever they differ from the rules in force. They reach its adversarial review's criteria, the marks, the runs and convergence among them, and the reviewer reads them from the design's steps. Only its record's form waits for the apply: its working files keep the form in force and meet each rule in force that the design script checks, as [`§ The Working Files`](#the-working-files) has them keep it. At the apply, each rule holds once its text is written, and the design's own working files take the forms it lands. So the post-apply review and the audit are settled by the rules the apply wrote, and the rules are tried on the design that writes them before they land. A self-hosting compiler is built the same way, with the syntax it adds.

### A Change Needing Both Kinds

A change needing both kinds of specs is split. The change's canon design, the design whose Scope is `canon-specs`, edits none of the application specs. Its sweep reads them only as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) has its bound set. Where the user chose to research the application, that research finds what the change leaves out of sync there. Where the user did not, the run of the audit on its own given `application-specs` finds it, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) has a canon change's impact there assessed. The canon design's Impact on the Application Specs holds each application change found before the commit as an item, in the form [`§ A Design Document`](#a-design-document) gives one, and holds beside its items:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research of the application chosen?, An item stands?

| Research of the application chosen? | An item stands? | The Impact also holds |
|---|---|---|
| true | true | a citation of the steer recording the choice |
| true | false | a citation of the steer recording the choice, and how that research covered the application specs, finding nothing |
| false | - | the run of the audit on its own given `application-specs`, named as where the change's impact on the application specs is assessed |

That application work goes to the application design the canon design was spawned from, where there is one. Otherwise it is spawned or logged as [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) has it. An application design naming the canon design in its Depends On Designs waits at its frame until the canon design finishes, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a blocked design wait. A design changing the specs that leaves code out of sync edits none of the code either. It records the code it leaves out of sync in its Out of Scope, and that work goes to a design changing code, spawned or logged the same way. What the post-apply review or the audit in the canon design's apply finds in the application specs is settled by [`§ A Design Document § Changes After Approval`](#changes-after-approval). What that table hands on is application work too. It is held in the Impact on the Application Specs and handed on the same way, so the canon design completes without editing the application specs. Where the application work finds the canon design wrong, the canon design takes the change while it is in-progress or approved, the user reopening an approved one. For any other canon change the application work needs, the application design spawns a canon design, which blocks it. A change to the canon design once that design is applying or complete is such a change too. An approved application design so blocked goes back to in-progress and waits, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a design that comes to name an unfinished design wait. An application design already applying keeps to what was approved. The canon change is then spawned or logged without blocking it, as the user decides.

### Applying and Committing

A design's apply begins only as [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) lets the design move into applying. The user's approval of the plan authorizes the builder to write within the steps' bound, no edit asking its own approval. The steps' bound is each standing file holding a place a step's What names, which the builder may edit whole, and each directory a step's What names as created under, beneath which the builder creates the files and folders the steps' Objectives need, though no part of the plan names them. It never takes in a file already standing under such a directory that holds no place a step's What names. Every rule and check naming what the apply may write reads this one bound. A design's changes are:
- the writing its steps reach, within the steps' bound;
- each direct edit a `direct-edit` entry of its log names, in a file a step's What could name by the design's Scope;
- each edit of the user's a `user-edit` entry names, wherever it lies outside a working file, since the user confirmed it intended ([`§ Design Log Entry`](#design-log-entry), [`§ Steering Decision § Telling a Steer Apart`](#telling-a-steer-apart)).

A design's changes are read one way, wherever a rule reads which files a design changed. With version control, they are the files changed against the last commit, the files created among them, read once the writing has kept or removed each uncommitted change, as [`§ A Design Document § Uncommitted Changes`](#uncommitted-changes) has it, so the diff holds the design's changes alone. With none, they are the standing files holding a place a step's What names, each file the builder names as created under a directory a step's What names, and the places the design's `direct-edit` and `user-edit` entries name. A script, which cannot know what the builder created, reads such a directory in place of the files created under it. What a rule reads within those files, a diff, a whole file or what a file held before the apply, stays that rule's own.

Every change the design makes is one of them. The design's changes are committed on their own, one commit for each design even where a branch holds several, so a revert takes exactly that design's changes, and the commit's message names each direct edit and each edit of the user's among them. [`§ A Design Document § Uncommitted Changes`](#uncommitted-changes) sets what becomes of them, and of every other change uncommitted in the project the design is worked in, at each event: a send-back, entering applying, the writing, the commit and an abandonment. An abandonment reverts through version control or, where the project has none, by hand.

### The Scope a Design Declares

A design declares its Scope as it is formed, and keeps it. The scopes a design may declare are the rows of this section's table, each a scope of the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)). What each Scope bounds a change to:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope

| Scope | Bounds the change to |
|---|---|
| `canon-specs` | the files of `canon-specs`, and the overviews of `specs` above it |
| `application-specs` | the files of `application-specs`, and the overviews of `specs` above it |
| `code` | the files of `code`, the application's code, which the application specs govern ([`specs/methodology/code.md`](/specs/methodology/code.md)); a design changing code's only Scope |
| `documentation` | the files of `documentation` |
| `other` | the files of `other`, and any file outside the scope |

Every standing file holding a place a step's What names, and every directory a step's What names as created under, lies within the bound of the design's Scope, or is a file of `documentation` or `other` or a file outside the scope, or is code whose annotation lines alone the design edits, as [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has a design retitling a heading. No step names a working file ([`§ The Working Files`](#the-working-files)). The bound is read from the design's Scope alone, never from the scope of a file it names.

### Frame Part

A Frame Part is a named part of a design frame: a case of its Scope, a principle of its Approach or one of its Frame Outcomes. Each names the goals it rests on in its record, rather than citing them inside its sentences, so a change to a goal finds each part to re-evaluate, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) has a change rebuild what names what it changed. A part states what the design changes, and cites the canon's home for each rule it relies on and leaves as it is, as [`§ A Design Document`](#a-design-document) has the plan cite it. Each kind of part is a record type of its own extending this one, adding the Description its kind holds, so a field naming a part of one kind, such as a step Objective's Upholds Frame Outcomes, takes no part of another. A Frame Part is always a case, a principle or a Frame Outcome, so this type holds no records of its own:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Frame Parts \
**Modifier:** Abstract \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the part's slug, in kebab-case as a design document's Name is ([`§ A Design Document`](#a-design-document)), by which a field names it |
| Goals | false | true | | text | the goals it rests on, a list, one goal's Name to an item, as [`§ Design Goal`](#design-goal) has a field name a goal |

A frame part leaves to the steps every way of delivering the result within the user's constraints. When two ways differ, ask what the user would lose by choosing either. Where both deliver the promised result, the operational choice belongs in the steps. Where one loses a required result or constraint, the frame identifies that difference.

#### Semantic Checks

**Records:**
  - **Name:** frame-part-leaves-the-means-to-the-steps \
    **Tests:** each frame part describes a situation, a constraint or a property whose meaning survives a different way of meeting the user's need. A means prescribed in the part is justified by the result or constraint that replacing it would lose, as this section has the frame leave each means to the steps \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Frame the change
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Write the design
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per frame part

### Scope Case

A case the change governs, one of the cases of a design frame's Scope ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Its records sit in the Cases field of the frame's Scope ([`§ A Design Document`](#a-design-document)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ A Design Document § Frame Part` \
**Plural Name:** Scope Cases

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | a situation distinguished by the result the user needs or the constraint it must satisfy |

### Assessed Area

The frame lists, for each area, the union of the impacts of the verdicts it holds of its own and gives the original report for each goal contributing one. Read eligible verdicts in log order. Only a later verdict for the same exact area and same goal replaces its predecessor. At a particular place, take the most specific verdict separately for each goal before combining them. Keep an explicit `none` in the evidence even when an area has no contribution to list. A verdict a place only inherits from an area covering it is answered at that area, by the area's entry and a step naming it, and asks no entry of the place. Each place a step changes needs surviving `changes` evidence for a goal an Objective of that step serves. A change declined goes to the user for the Out of Scope. An application change a canon design's chosen research found is handed on as [`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds) has it. The approval boundary established in [`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record) freezes the evidence.

A design's Assessed Areas sit in its frame's record section of this type, after the frame's Scope, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessed Areas \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area, a file or a section, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Impact | false | true | | text | the combined list of the impacts, other than `none`, of the effective verdicts the area holds of its own |
| Assessments | false | true | | a list of [`§ A Design Document § Assessed Area § Assessment Source`](#assessment-source) | every contributing goal with all its original reports |

#### Assessment Source

The original evidence for one current goal at an area. Keep the goal once. The report list contains exactly the distinct original reports with surviving contributions. Two earlier questions from one report share its citation and retain their own attribution through the question links. Read an older single Report as a list of one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessment Sources \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the current name of the contributing goal |
| Reports | false | true | | text | a nonempty list of original report citations, one per source, as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) gives a list |

#### Research Carried Forward

The builder records the question each agreed goal carries and why the earlier answer can still bear on it. Keep one record per link in the design's Research Carried Forward. An omitted link grants no reuse across major versions. A split or combined goal can have several links. Judge each independently.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Question Links \
**Reference Key:** Link

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Link | true | true | | text | the link's key |
| Earlier Major | false | true | | text | the original major version number |
| Original Goal | false | true | | text | the goal name under which the question was judged |
| Goal | false | true | | text | the agreed goal that carries the question |
| Basis | false | true | | text | which question survives, why and what it depends on |

The design script derives the evidence behind a link from the original reports, files and search requests. Keep the detail in the design's temporary folder under [`§ The Working Files`](#the-working-files). A reader can inspect an answer by goal and place. Missing or stale detail is rebuilt from verified inputs. A missing input leaves the corresponding question open.

For each contribution apply [`§ A Design Document § Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict). A place newly reached by one search can already be covered by another assignment. Check the question against all current support before calling it a gap. A current verdict supersedes the corresponding earlier one. No contribution can hide another's gap.

The original report keeps its historical reading. Older plans with Verdicts and Searches retain their original interpretation and validation inputs. Approval freezes the verified inputs for that plan. Reassessment, freeing and a step back carry no findings, misses, settlements or round counts through a link.

##### Verdict Admission

A historical verdict admission. Preserve this form for records written before Question Links.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Verdict Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report cited as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Area | false | true | | text | the exact area the source judged |
| Evidence Fingerprint | false | true | | text | the source area's SHA-256 fingerprint when research was taken up |
| Impact | false | true | | text | the components supported for this goal |
| Searches | false | true | | text | supporting renewed search keys, or `none` for a directly assigned area |
| Attribution | false | for an older joint verdict | | text | words from the original Reason identifying this goal's contribution |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

##### Search Admission

A historical search admission. Preserve this form for records written before Question Links.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Search Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report cited as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Search | false | true | | text | the original Search key, including a Search that returned no matches |
| Rerun Report | false | for a rerun | | text | the current report recording the search on changed ground |
| Rerun Search | false | for a rerun | | text | the key of the corresponding current Search |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

##### Eligibility of an Earlier Verdict

A surviving goal has an agreed counterpart. An eligible source is the last supported verdict for its original area and goal. Its basis covers the question, the attribution, the cited evidence and the scope searched. A gap is a newly reachable place or question.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Surviving goal?, Eligible source?, Established basis?, Gap?

| Surviving goal? | Eligible source? | Established basis? | Gap? | Next work |
|---|---|---|---|---|
| false | - | - | - | retire the contribution |
| true | false | - | - | research the question |
| true | true | false | - | research the question |
| true | true | true | true | admit the supported verdict and research the gap |
| true | true | true | false | admit the supported verdict |

### Approach Principle

A principle the solution applies, one of the principles of a design frame's Approach ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). Its records sit in the Approach's Principles field ([`§ A Design Document`](#a-design-document)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ A Design Document § Frame Part` \
**Plural Name:** Approach Principles

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | a constraint on admissible solutions and what it protects |

### Frame Outcome

A Frame Outcome states an observable property of successful applied work and how to recognize it. The property holds wherever the goals and Scope require it, including relevant cases first encountered while working out the steps. The reviewer judges it against the steps before the apply and against the applied work afterward. The outcome names its goals as [`§ A Design Document § Frame Part`](#frame-part) requires. The step Objectives that uphold it name it as [`§ Design Plan Step § Step Objective`](#step-objective) requires.

A design's Frame Outcomes sit in its frame's record section of this type, after its Approach:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Extends:** `§ A Design Document § Frame Part` \
**Plural Name:** Frame Outcomes

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | false | true | | text | the observable property the applied work must have and how a reader can judge it |

#### Semantic Checks

**Records:**
  - **Name:** outcome-upheld \
    **Tests:** a Frame Outcome's Description identifies an observable property of successful applied work and how it is judged, and the step Objectives naming it in their Upholds Frame Outcomes together achieve that, judged as it says, in the steps before the apply and in the applied work after it, as this section has a Frame Outcome upheld \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Check what you wrote, then the post-apply review, the audit and the commit
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Check what you wrote, then the post-apply review, the audit and the commit

    **Unit:** per Frame Outcome

### Changes After Approval

Once the user approves the plan, the apply may leave false a passage outside the steps' bound. The builder takes each finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The kind of the passage's fix decides how it is fixed, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells the kind. A tactical fix is made as [`§ A Design Document § Changes After Approval § A Tactical Fix After the Apply`](#a-tactical-fix-after-the-apply) has one made. A finding the post-apply review makes is placed as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places one. This section's table settles each of these as it settles an audit's finding:
- a post-apply review's finding outside the steps' bound;
- a post-apply review's finding placed as handed on;
- each finding the builder's self-review makes over the work and does not fix where it is made, in the writing or in a pass proving the fixes.

The builder triages and marks an audit's findings, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has an audit read. Before this section's table, the builder applies [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) to each finding the table would settle, recording each kept finding's two indicators, and what requires each finding the test drops, as [`§ A Check's Report § Settlement`](#settlement) has them. It records each finding the test drops in its triage. It orders each finding, and each place a fix it makes changes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has them ordered, bringing the user a tertiary finding's call before any fix is made there. Each finding the test keeps is presented to the user and settled by the row its answers meet, to the questions that sort it:
- **Caused by the design?** The builder's triage answers it, and a post-apply review's finding outside that bound is triaged as an audit's is, by the one test [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) states, which also gives what holds the files as they stood, with or without version control.
- **On the design's path?** Whether a finding the design did not cause stands on the design's path, as [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) has a path.
- **Judged wrong by the user?** The user's judgment as the finding is presented.
- **In a file the design's Scope lets it change?** Whether the finding lies in a file the design's Scope bounds its change to, as [`§ A Design Document § The Scope a Design Declares`](#the-scope-a-design-declares) has a Scope bound one: a canon design's finding in the application specs, and a code design's in the specs, answer false.
- **Handed on by the frame?** Whether the frame hands the finding on. It hands on a migration: a rule the design changed finding a breach in text the apply carried over, where the design's Out of Scope hands the text's migration to a design of its own or a follow-up, as [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) has such work handed on. It hands on a cleanup needing a decision: an older breach in a unit the apply rewrote whose fix is a design fix or a step fix, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](/specs/methodology/design-workflow/design-refactor-refine.md#a-rule-written-whole) has such a cleanup handed on. It answers false for a migration the goals take in, since the migration is then the steps', and for one the frame missed, having handed nothing on. A script check's finding and a semantic check's are answered alike.
- **A cleanup?** Whether a finding the frame hands on is a cleanup needing a decision rather than a migration.
- **Kind of Fix.** The kind of the finding's fix: a design fix, a step fix or a tactical fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) gives it.

The table distinguishes existing findings from those caused by the design. For a finding the design caused and the user accepts, the kind of its fix and any handoff determine whether the design owns the fix.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Caused by the design?, On the design's path?, Judged wrong by the user?, In a file the design's Scope lets it change?, Handed on by the frame?, A cleanup?, Kind of Fix \
**Input Values:**
  - Kind of Fix: "design fix", "step fix", "tactical fix"

| Caused by the design? | On the design's path? | Judged wrong by the user? | In a file the design's Scope lets it change? | Handed on by the frame? | A cleanup? | Kind of Fix | Settles |
|---|---|---|---|---|---|---|---|
| false | true | - | - | - | - | - | settled by the route [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) recommends, a fix in the design sending it back to in-progress with its changes kept, or as the user chooses instead: ignored; given a design spawned for it; or logged as a follow-up; each recorded in the builder's triage |
| false | false | - | - | - | - | - | settled as the user chooses, and recorded in the builder's triage: ignored; given a design spawned for it; or logged as a follow-up ([`§ A Follow-up`](#a-follow-up)) |
| true | - | true | - | - | - | - | set aside, and recorded in the builder's triage with the reason |
| true | - | false | false | - | - | - | handed on as work of another Scope, as [`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds) has it |
| true | - | false | true | true | false | - | recorded in the builder's triage against the design or follow-up the Out of Scope hands the migration to |
| true | - | false | true | true | true | - | settled as the user chooses, and recorded in the builder's triage: ignored; given a design spawned for it; or logged as a follow-up ([`§ A Follow-up`](#a-follow-up)), holding up nothing |
| true | - | false | true | false | - | "tactical fix" | made in place, as [`§ A Design Document § Changes After Approval § A Tactical Fix After the Apply`](#a-tactical-fix-after-the-apply) has it, each nit settled as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Nit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-nit) settles it |
| true | - | false | true | false | - | "design fix", "step fix" | sends the design back to in-progress, its changes kept, as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) has one |

#### A Tactical Fix After the Apply

After the apply, the builder makes a tactical fix in place, as one of the design's changes. It makes the fix whatever its size, at every place its defect stands. It makes it whichever check or feedback brings it: a post-apply round's finding, an audit's, or the user's feedback on the applied result. A fix made outside the steps' bound is logged as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits) has an edit outside that bound logged. The builder proves the fixes by the passes [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) runs in proving the fixes. The user is shown those passes as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What the User Is Shown`](/specs/methodology/design-workflow/design-refactor-refine.md#what-the-user-is-shown) has them shown. The user approves a fix with what the user next approves. Each nit is fixed or left as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Nit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-nit) settles it.

### Uncommitted Changes

What becomes of each uncommitted change in a design's project, at each event of the design's work, by what the change is, sorted by its answers to the questions:
- **Written by the builder?** Whether the builder wrote the change, in this apply or in one a send-back kept.
- **Reached by a step?** Whether a step of the plan as it now stands reaches it, the change lying within the steps' bound ([`§ A Design Document § Applying and Committing`](#applying-and-committing)).
- **Logged?** Whether a `direct-edit` or a `user-edit` entry names it ([`§ Design Log Entry`](#design-log-entry)).

So the steps' writing, a logged direct edit and a logged user's edit are the design's changes, as [`§ A Design Document § Applying and Committing`](#applying-and-committing) has them. The builder's writing that no step reaches and no entry logs is none of them. At the writing state, the builder removes it, so none of it is left at the commit. A change the builder did not write that no entry logs is confirmed with the user, as [`§ Steering Decision § Telling a Steer Apart`](#telling-a-steer-apart) has an edit of the user's confirmed:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Written by the builder?, Reached by a step?, Logged?, Event \
**Input Values:**
  - Event: "a send-back", "entering applying", "the writing", "the commit", "an abandonment"

| Written by the builder? | Reached by a step? | Logged? | Event | What Becomes Of It |
|---|---|---|---|---|
| true | - | - | "a send-back" | kept in place |
| false | - | true | "a send-back" | kept in place |
| false | - | false | "a send-back", "the writing", "the commit" | confirmed with the user |
| true | - | - | "entering applying" | admitted |
| false | - | true | "entering applying" | admitted |
| false | - | false | "entering applying" | refused, the design held in approved |
| - | - | true | "the writing" | kept |
| true | true | false | "the writing" | kept |
| true | false | false | "the writing" | removed |
| - | - | true | "the commit" | committed in the design's commit |
| true | true | false | "the commit" | committed in the design's commit |
| true | false | false | "the commit" | left out of the commit |
| true | - | - | "an abandonment" | reverted |
| false | - | true | "an abandonment" | reverted or kept, as the user chooses |
| false | - | false | "an abandonment" | left as it stands |

### The States It Moves Through

The states a design document's Status moves through, and what moves it from one to the next:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Reads:**
  - blocked?: [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: blocked?]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts)

**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| not-started | recorded, often by the design that spawned it, and not yet worked | true | false |
| in-progress | its work under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Work of a Design`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-work-of-a-design) | false | false |
| approved | validated and its plan approved by the user, its adversarial review converged or ended by that approval, and not yet applied, awaiting the go-ahead to apply | false | false |
| applying | its apply under way, governed by [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) | false | false |
| complete | applied, each audit it must run settled or bypassed on the user's word; what it decided lives on in the specs it changed, and its document is archived once its changes are committed, its folder deleted, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a finished design archived | false | true |
| abandoned | withdrawn by the user, and archived as it is withdrawn, its folder deleted | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| not-started | in-progress | the work is taken up | none |
| in-progress | approved | none | none |
| approved | in-progress | the user reopens it | none |
| approved | in-progress | when blocked? | none |
| approved | in-progress | the design is freed | none |
| approved | in-progress | the user asks to step back | not(blocked?) |
| approved | applying | the user gives the go-ahead to apply | its Depends On Designs names none, [`§ A Design Document § Uncommitted Changes`](#uncommitted-changes) admits every uncommitted change, and no other design is applying in the project |
| applying | in-progress | none | exit = "sent back" |
| applying | in-progress | the user asks to step back | not(blocked?) |
| applying | in-progress | the design is freed | none |
| applying | complete | none | exit = "applied" |
| not-started | abandoned | the user abandons it | none |
| in-progress | abandoned | the user abandons it | none |
| approved | abandoned | the user abandons it | none |
| applying | abandoned | the user abandons it | none |

A Status written as none of these states, or left out, is no state. The builder takes the design script's report of it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Only the user knows which state it meant, so the builder brings the Status to the user and writes the state the user names before any other act on the design. Until then every action writing the design refuses it, as [`§ Design Log Entry § Script Checks [Name: status-a-state-of-a-design]`](#script-checks) has it.

A design's plan is written against the files as they stood before its apply, and while the design is applying the files as they stand hold the apply's writing. So a reading of the plan's citations made then reads the durable files as the last commit held them, as [`§ Design Plan Step § Step Objective`](#step-objective) has a design cite the files, and the validation review checks no research against the files, as [`§ A Design Document § The Record's Checks`](#the-records-checks) has it. The applied work is read as the files stand.

#### A Send-back

A design sent back, from applying by its apply or from approved or applying to step back, goes back to in-progress with the changes [`§ A Design Document § Uncommitted Changes`](#uncommitted-changes) keeps in place at a send-back, never set aside or reverted, since they are the plan's work with flaws to rework, not work to undo. A change the builder did not write that no entry logs is confirmed with the user first, as that section has it. These, with each edit of the user's a `user-edit` entry logs since, are the changes a send-back kept, and that section says what becomes of them at each later event. Its steps are revised against the last commit, as any design's are. The kept changes are its apply's unfinished writing, never a baseline: as the design applies again, the builder, at the writing state, keeps what the revised steps reach and removes only what is none of the design's changes, so the post-apply review finds nothing outside them. While kept changes stand in a project, every reading for a design in it, a review's, the builder's self-review and another design's among them, reads the files at the last commit wherever it would otherwise read the files as they stand, a working file, which no commit holds, alone read as it stands. It reads the kept changes as the apply's unfinished writing, from their diff against that commit.

A design is sent back only once the check sending it is settled and its passes have ended, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has a check run. It carries only what the kept changes do not hold, each taken into its rebuilt goals, frame or steps. Where each finding the check left unresolved goes is sorted by its answers to the questions:
- **Its fix changes the design plan?** True where its fix is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one.
- **In text the rework replaces?** Whether the finding stands in text a change sending the design back reworks.
- **A flaw?** Whether it is marked a design flaw or an implementation flaw.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Its fix changes the design plan?, In text the rework replaces?, A flaw?

| Its fix changes the design plan? | In text the rework replaces? | A flaw? | Goes |
|---|---|---|---|
| true | - | - | carried into the rebuilt goals, frame or steps, its Settlement giving Lies In `the design plan` |
| false | true | false | with the text, carried by nothing |
| false | true | true | carried as an outcome of the step reworking the text, unless the design plan already states it, its Settlement naming that step in its Carried By |
| false | false | - | with the kept changes, read from the report binding while they stand ([`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record)), and fixed in the reapply's writing |

A fix in text the rework replaces is not made, since the rework replaces that text. A finding may stand in text the rework keeps, with no pass having resolved it. That finding takes a tactical fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, so the fix stays with the kept changes. Each fix the builder made stays one of the design's changes through the reapply. So the reapply's writing keeps the fix, and the design's commit holds it.

The kept changes occupy the project as an apply's changes do. The design enters applying again as [`§ A Design Document § Uncommitted Changes`](#uncommitted-changes) admits, and no other design applies in that project, so each commit holds one design's changes. A design that must apply while they stand, such as a dependency the sent-back design gains, applies in the same project on a branch of its own, made as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A New Branch`](/specs/methodology/design-workflow/design-refactor-refine.md#a-new-branch) has a new branch made. The kept changes are stashed meanwhile, so nothing is uncommitted as it enters applying. They are restored as the sent-back design applies again, its writing reconciling them with that design's commit. The working files, untracked, stay in place for both. An abandonment of the sent-back design while they are stashed restores them first, so the rows for an abandonment act on them. Where the project has no version control, nothing is stashed, so a sent-back design takes on no dependency its kept changes would block: the change it needs joins its own steps, or the design is abandoned.

### A Design Changing Code

A design changing code starts from applied specs, rather than from a problem in them. Where a design has yet to apply the specs it carries out, it names that design in its Depends On Designs, has its goals and its frame agreed, and waits until that design finishes, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a blocked design wait. It designs the code and the tests that bring the specs to life. It takes the form [`§ A Design Document`](#a-design-document) sets, the Design, Refactor, Refine process, the validation review, the adversarial review, the stamp and the post-apply review, as a design changing the specs does. It differs only where code does. Its parts differ so:

**Reference Key:** Part \
**Required:** In A Design Changing Code

| Part | In A Design Changing Code |
|---|---|
| The Problem | what the code of the product module it carries out lacks, the harm, citing the specs it carries into code as the evidence. It may also point to briefs for background as [`§ A Design Document`](#a-design-document) allows |
| Scope | `code` |
| Design Plan Steps | its steps' Objectives state, by their meaning, what the applied code does for the specs it carries out and what its tests check, as [`§ Design Plan Step § Step Objective`](#step-objective) has an Objective state an outcome. The builder writes at the apply the units of governed code, the app-spec annotations each carries ([`specs/methodology/code.md § Citing the Specs From Code`](/specs/methodology/code.md#citing-the-specs-from-code)), the wiring that connects the units ([`specs/methodology/code.md § Governed Code and Wiring Code`](/specs/methodology/code.md#governed-code-and-wiring-code)) and the tests that check the specs ([`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests)), as a design changing the specs writes its constructs there |

The audit in its apply is the one [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a design run, [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation)'s run for its code, beside a run over the sub-scopes the user settles, where the user settles any.

#### One Product Module

A design changing code carries out one product module. It reads what [`specs/methodology/spec-placement/product-module.md § A Product Module`](/specs/methodology/spec-placement/product-module.md#a-product-module) sets, in the order [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) sets. Work reaching several modules is a design for each. A technical section several modules need, such as a shared data model's, is carried out by the first design changing code that takes it up. A later design names that design in its Depends On Designs while that design is unfinished, and builds on that design's code once it is applied.

#### The Builder Designs, the User Steers

The builder designs the code from the specs on its own, with the specs as its starting point. The user approves the design or steers it. The builder takes each steer in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. A steer about how the code carries out the specs is this design's. A steer changing what a spec states is spawned as a design changing the specs and named in this design's Depends On Designs. This design then waits on the spawned design, from whatever state its work stands in, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a design that comes to name an unfinished design wait. Once the spawned design finishes, this design's builder frees this design as it next works it, and the design is reassessed against the specs as they then stand, as [`§ A Design Document § What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed.

## Design Goal

A design's goals ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) are agreed on before its design frame, and changed and weighed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has them. A goal is named, never numbered, so a record speaks of a goal by its Name however the list changes. A design's goals, the cases of its frame's Scope and the principles of its Approach, its Frame Outcomes, steps and step Objectives each take a Name no other part of the design takes. A field naming any of them holds each by its Name alone, a list, one Name to an item, and the design script resolves each in the version its writer read. A report's references to a goal or step Objective follow [`§ Design Goal § Name Binding`](#name-binding). Prose cites a goal as a record is cited, by its record section and its Name ([`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation)).

A goal states the change the user needs and admits any means that delivers it within the user's constraints. A tool or method can belong in a goal when replacing it would deprive the user of something they require, as a directive of theirs states it; an agreement takes up the builder's framing and requires nothing ([`§ Steering Decision § A Steer's Type`](#a-steers-type)). For a tool that can lead a reviewer to the correct source lines with either order of range endpoints, reaching those lines is the outcome. When the user needs to choose who installs prerequisites, an installation that eliminates the choice fails the goal. An outcome already achieved in full wherever Spec of Record governs states no change. An outcome achieved only in part, including one that the canon requires but the work does not deliver, still states a change.

A design's goals sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Goals \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the goal's slug, in kebab-case as a design document's Name is ([`§ A Design Document`](#a-design-document)), by which a field names it and prose cites it |
| Description | false | true | | text | what the goal asks of the change: an outcome removing a root cause of the harm the Problem states, written as this section has a goal written |

### Semantic Checks

**Records:**
  - **Name:** goal-states-an-outcome \
    **Tests:** each goal states the result the user needs across ways to deliver it, with a particular means required only where replacing it would lose a user requirement, as this section has a goal written \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per goal

  - **Name:** goal-states-a-change \
    **Tests:** each goal's outcome is a change, something new, updated or removed, and fails where its outcome already holds in full wherever Spec of Record governs, as this section has a goal state a change \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per goal

### Name Binding

A goal or step Objective keeps its identity when its name changes. The design records the original binding and each subsequent change in the same revision as the rename or retirement. The builder updates references within the current plan to the current spelling. A report keeps the spelling and version it recorded. An unchanged name needs no history until it is renamed, retired or reused.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Name Bindings \
**Reference Key:** Binding

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Binding | true | true | | text | a unique slug identifying this binding |
| Record | false | true | | text | a stable slug for one record within its major version, kept across its bindings |
| Kind | false | true | | "goal", "objective" | the kind of record named |
| From | false | true | | text | the first design version at which this binding holds |
| Name | false | while the record is active | | text | the spelling effective from that version. Omission retires the record |

Read the most recent binding in effect at the report's version. Its identity leads to the current name, or to the record as retired. A new record using an earlier spelling has its own identity and start version. One spelling identifies at most one record at a time. Two bindings for one record at the same version, a binding after retirement, or an unverified earlier identity cannot establish a reference. Where existing reports predate the history, record an original binding only for the interval the design's surviving evidence establishes. Bring an unresolved identity to the builder with the reference that needs it.

## Design Plan Step

Each step of a design's plan states what it changes and, in its Objectives, the state the applied work holds once it is changed. The text or the code that brings the state about is written at the apply, from the Objectives ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). A step carries a Draft of that means for each place where [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has one owed, worked out before the apply for its reviewers to read, which binds nothing ([`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft)). A step reaches as many files as its change does. Its What names each standing place it changes and each directory it creates a file or folder under, so the steps' What is a design's one statement of where it changes and creates, and no step's What or Objective names a file or folder the design creates ([`§ A Design Document`](#a-design-document)). A Draft's Place, which binds nothing, names the one place its Draft stands for, which may be a file or a section its step creates ([`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft)).

A design's steps sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Steps \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the step's slug, in kebab-case as a design document's Name is ([`§ A Design Document`](#a-design-document)), by which a field names it and the record cites it |
| What | false | true | | text | where the step changes and creates: each area it changes, and each directory it creates a file or folder under, named as [`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on) has a What name them |
| Why | false | true | | text | why the step is needed |
| Depends On Steps | false | true | | text | the steps it builds on, a list, one step's Name to an item, as [`§ Design Goal`](#design-goal) has a field name a step, or `none` |
| Drafts | false | where [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has the step owe one | | a list of [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) | the means its builder works out for the change its Objectives reach, a Draft for each place it drafts |
| Objectives | false | true | | a list of [`§ Design Plan Step § Step Objective`](#step-objective) | the states the applied work holds once the step is applied |

### What a Step Rests On

A step's What names each area the step changes, as a place. Each such place is an area the frame's Assessed Areas ([`§ A Design Document § Assessed Area`](#assessed-area)) hold with an Impact holding `changes`, never a place read only to confirm the builder's understanding. Beside its places, the What names each directory the step creates a file or folder under, by its path ending in a slash, the project's root written `./`. Such a directory is no area: it holds no text to assess, so it rests on no Assessed Area and answers for none. Within the areas it names, the step's change is written whole, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](/specs/methodology/design-workflow/design-refactor-refine.md#a-rule-written-whole) has a rule written whole. Its Why holds why the step is needed alone, and the step serves the goals its Objectives name. A step names the steps it builds on in its Depends On Steps, and stands after each of them, so the steps are read and built in the order they build on each other. Its Objectives state the outcomes it achieves, each written as [`§ Design Plan Step § Step Objective`](#step-objective) has an Objective written.

### Step Objective

A report names a step Objective as [`§ Design Goal § Name Binding`](#name-binding) specifies. A step Objective is an Objective ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)): it states the outcome its step achieves toward the goals it names, by its meaning, held to the rule that a goal states only an outcome and never the means ([`§ Design Goal`](#design-goal)), and for the same reason, but not to the rule that a goal's outcome is a change. It never states the work to reach the outcome, nor the means carrying it out. It holds no construct, no table, no row and no quoted wording, but wording or a name the user chose as the outcome itself, quoted as the steer gives it ([`§ Steering Decision § When a Steer Is Recorded`](#when-a-steer-is-recorded)), and never the name of a file or folder the design creates, which guides the apply without freezing it even where the builder and the user talked it over as the design was shaped. It names no place in a file: it says by its meaning what its outcome concerns. It cites the canon's home for each rule it relies on and leaves as it is, as [`§ A Design Document`](#a-design-document) has the plan cite it, and such a citation names no place its outcome is placed at. It fixes no name the apply writes, so text carrying the same outcome under another name meets it. Each citation in a design names a heading its reader finds in the files as the citation reads them. A Draft's Place and its Snippet cite the files [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) names for each. Every other part of a design cites the files as they stood before its apply. So it cites no heading its own apply or a dependency's has yet to write, and it goes on citing a heading its own apply removes or retitles. Until the design is applying, those are the files as they stand, or the last commit's while kept changes stand ([`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back)). While the design is applying, they are the durable files as the last commit held them, a working file, which no commit holds, read as it stands. Every reading of a design's citations reads them so, the design script's check of the headings a design cites among them, and none reports a heading the design's own apply removed or retitled.

An Objective states its outcome at the grain of what its step decides. It never states the outcome at the grain of the text carrying it. An Objective is written too specifically where one wording alone meets it, wording or a name the user chose aside. It is written too specifically, too, where it lists the edits its step makes: the passages the step rewrites, the sentences it keeps or the clauses it adds. Such an Objective is a second draft of the text. It fails as an Objective stating a means fails.

Within the areas the step's What names, a part of the design plan may already make a decision. The apply writes it as that part of the design plan decides it, whether or not the step's Objectives state it, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has such writing change no step. Every other decision the step's Objectives leave unstated stands as it is. Only the text carrying that decision is the apply's to rewrite. So an Objective lists neither what stays in those areas nor how their text changes. The Objective the canon keeps for every step ([`§ A Design Document § The Standing Objective`](#the-standing-objective)) is never listed in the step.

The step's What names the places the step changes ([`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on)). The builder writes the means at the apply: the text, the names it writes and each construct, whose form is chosen there by [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which). The builder writes them from the step, its Objectives and the steps' bound ([`§ A Design Document § Applying and Committing`](#applying-and-committing)). It consults no other statement of the design's places. So a step's Objectives freeze the outcomes they state, whatever the design's Scope. They never freeze the text carrying those outcomes. A tactical fix writes only what the design plan already decides, so it lies in the applied work, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places it.

A step's Objectives sit in its Objectives field, records of this type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Step Objectives \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the Objective's slug, in kebab-case as a design document's Name is ([`§ A Design Document`](#a-design-document)), by which a field names it |
| Goals | false | true | | text | the goals the Objective serves, a list, one goal's Name to an item, as [`§ Design Goal`](#design-goal) has a field name a goal |
| Upholds Frame Outcomes | false | true | | text | the Frame Outcomes the Objective upholds, a list, one Frame Outcome's Name to an item, as [`§ Design Goal`](#design-goal) has a field name one |
| State | false | true | | text | the state the applied work holds once the step is applied, written as this section has an Objective's text written |

#### Semantic Checks

**Records:**
  - **Name:** objective-serves-its-goals \
    **Tests:** each step Objective's State achieves something each goal its Goals names asks of the change, as this section has an Objective state the outcome its step achieves toward the goals it names \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective

  - **Name:** objective-states-an-outcome \
    **Tests:** each step Objective states the outcome its step achieves, by its meaning, at the grain of what its step decides, and never how the step is implemented: it fails where other text carrying the same outcome, in other wording, under another name or in another form, would leave it unmet, wording or a name the user chose aside, and where it lists the edits its step makes, as this section has an Objective written too specifically \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective

### Design Plan Step Draft

A Draft shows one way to meet a step's Objectives. While shaping the design, the builder revises the Draft with its step and validates and stamps it with the plan ([`§ A Design Document § The Record's Checks`](#the-records-checks)). At apply, the builder consults the Draft as a starting point and chooses the means that meet the step's Objectives in the files as they stand. The post-apply reviewer judges the applied work against those Objectives ([`§ Design Plan Step § Step Objective`](#step-objective)). Neither the post-apply reviewer nor the auditor reads the Draft.

During design, the builder and the adversarial reviewer read the proposed means verbatim ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review)). Each Draft shows one place. A step owes them in a design changing the specs and in one changing code alike, as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has it. A Draft cites the canon's home for each rule it relies on and leaves as it is, as [`§ A Design Document`](#a-design-document) has the plan cite it, the place it stands for aside.

A Draft's Place cites the files as the Drafts of the steps before it leave them, before any Draft of its own step stands. A section its step retitles is cited by the title the files hold, and a place its step creates by the path it will stand at. No order among a step's Drafts changes where one stands. Its Snippet cites the files as its own step's Drafts and those of the steps before it leave them. A heading its own step's Drafts create resolves, so a check can stand under a new section stating the rule it enforces, the records citing the check drafted in the same step. A heading only a later step's Drafts create resolves nowhere. The design script's `--check-cited-headings` and `--check-design` read a Draft's citations so, in the files [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) reads each Draft in. The adversarial review judges the Drafts ([`§ A Design Document § The Record's Checks`](#the-records-checks)).

A step's Drafts sit in its Drafts field, records of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Step Drafts \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the full citation of the place the Draft changes within its step's What: a file, section or independently cited item of a keyed non-logic construct, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) identifies it |
| Operation | false | where Place cites a keyed item | | "add", "replace", "remove" | the change the reviewer will see for this key. The operation and Snippet follow [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). |
| Snippet | false | unless Operation is remove | | text | one fenced block naming its language. Markdown holds the whole file, the section's own text, or one complete item including values it owns. Code holds the means the step writes in the cited file, read for its spec annotations. |

The builder reads the cited place fresh and drafts its resulting text at the same unit. A Draft proposing a change of identity shows the old key removed and the proposed key added. A whole-file Draft includes its sections. A section Draft includes its heading and own text up to the next heading. A step creating a section drafts any missing parent too. Code Drafts show the contract or algorithm the step would write. The builder checks the Drafts against the Objectives and settles each problem the design script reports, taken in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before review ([`§ A Design Document § The Record's Checks`](#the-records-checks)).

#### When a Draft Earns Its Place

Count the constructs a change creates or updates, including changes to their definitions, under [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which). Means are in doubt when a reviewer cannot judge them from the step's Objectives. Read the table for each distinct change. Where a complete file or section is already owed, it includes every affected item within its own text. Its items require no separate Drafts.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Changes a construct or its definition?, Means in doubt?, Kind of place, Whole text file owed?, Confined to independently keyed non-logic items? \
**Input Values:**
  - Kind of place: "text", "code"

**Why:** A change owing no Draft can also match a row for its kind of place. The first row settles whether to omit the Draft before the remaining rows select its unit.

| Changes a construct or its definition? | Means in doubt? | Kind of place | Whole text file owed? | Confined to independently keyed non-logic items? | Owes |
|---|---|---|---|---|---|
| false | false | - | - | - | no Draft |
| - | - | "code" | - | - | a Draft of the means in the cited file |
| - | - | "text" | true | - | the complete new or wholly rewritten file |
| - | - | "text" | false | true | one Draft per addition, changed item or removal, named by its complete declared key |
| - | - | "text" | false | false | the holding section's own text, including unkeyed collections, section structure and logic constructs |

For "Confined to independently keyed non-logic items?", every changed item must be independently identified under [`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct). The owning construct must also lie outside [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs). A change to a construct's definition uses its definition section.

Preserve all values each affected item owns, including nested examples. An edit elsewhere in the file gives no reason to include unaffected siblings. Even a change to every item leaves the definition and structure independent. The step's Why explains which change requires a wider unit.

Take a failed operation in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Determine whether the submitted key, its declaration or the operation is at fault. Correct a demonstrated input error. For an unsupported operation, report the target key, intended change and reason for failure. Leave the operation unresolved until it can be addressed at the unit the table assigns.

#### Where a Draft Stands

The design script places each step's Drafts together in the files left by earlier steps. It checks the proposed result before reading the next step. A keyed Place follows the decision in [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). For a file or section Draft, placement starts from the files its Place cites under [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft). A Draft of a place those files do not hold stands once its step's Drafts of the places they hold stand, and a parent its step creates stands before the sections beneath it. The conditions ask:
- **Within its What?** The Place lies within its step's What, as [`§ A Design Document § The Record's Checks`](#the-records-checks) has a Place checked.
- **Text?** The Snippet's fenced block names `markdown`.
- **A section?** The Place cites a section, a heading after its file.
- **Its own text alone?** The Snippet holds one heading, its first line, and no other.
- **Held by the files?** The files hold the place the Place cites, as they stand or as the Drafts of the steps before it leave them.
- **Its parent stands?** The place's parent, the section or the file its Place's citation names without its last title, is held by the files as the Drafts of the steps before it leave them, or another Draft of its step stands for it.

Where each Draft stands:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within its What?, Text?, A section?, Its own text alone?, Held by the files?, Its parent stands?

| Within its What? | Text? | A section? | Its own text alone? | Held by the files? | Its parent stands? | Stands |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | nowhere, a problem of its step |
| true | false | - | - | - | - | in no file, its spec annotations read in the files as its own step's and the earlier steps' Drafts leave them |
| true | true | true | false | - | - | nowhere, a problem of its step |
| true | true | true | true | true | - | in place of that section's own text |
| true | true | true | true | false | true | after the last section beneath its parent, as its step's Drafts leave that parent |
| true | true | true | true | false | false | nowhere, a problem of its step |
| true | true | false | - | true | - | in place of that file, whole |
| true | true | false | - | false | - | as a new file at that path |

For every change to a keyed collection, each check reads the complete resulting collection. Compare incoming references whenever the available targets change, whether through an item, section or file Draft. A citation repaired in the same step is read in the combined result. A finding newly caused by the change belongs to that step wherever its evidence stands, including a surviving citation in another file whose target the step removes. Earlier problems outside the change are distinguished by their cause and identity across the two states. For local findings in file and section Drafts, retain the ordinary Snippet-line checks. A section removed at the apply stands until then.

Read each worked example with the declarations in its resulting block. Form templates hold placeholders and supply no records to check.

Check the review unit separately from placement. Compare each replacement with its complete item before the step, ignoring only surrounding blank lines and line-ending convention. Report an identical replacement at its Place. Keep it in the projection so the combined result is checked.

##### Application Migration

For each new finding, compare the earlier files under their original boolean spellings with the same files under only the proposed spellings. Count each additional occurrence once. A broken incoming citation still belongs to the step that removes its target. The conditions ask:
- **Research excluded?** The canon design leaves application research out.
- **Unchanged application file?** The finding lies in an application file the step leaves untouched.
- **Spelling alone?** An unmatched additional occurrence has the same rule, file, message and source line as the finding.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research excluded?, Unchanged application file?, Spelling alone?

| Research excluded? | Unchanged application file? | Spelling alone? | Treatment |
|---|---|---|---|
| false | - | - | report against the step |
| true | false | - | report against the step |
| true | true | false | report against the step |
| true | true | true | report separately as application migration work and continue |

##### Wider Draft Review

Compare each independently keyed non-logic collection in its own section before and after the step. A new file, a new owner or a changed declaration needs its wider context. For a continuing collection, the structure is the section text outside the items, ignoring surrounding blank lines. Compare the order of the keys surviving in both versions. Identify unchanged items by the replacement comparison in [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands). A change confined to another section cannot justify copying this one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same owner?, Same structure?, Same surviving order?, Repeats unchanged items?

| Same owner? | Same structure? | Same surviving order? | Repeats unchanged items? | Result |
|---|---|---|---|---|
| false | - | - | - | context |
| true | false | - | - | context |
| true | true | false | - | context |
| true | true | true | false | report place |
| true | true | true | true | report place and keys |

Context permits the section's complete text. A report names the wider Place and, where the result calls for keys, every unchanged item it contains.

##### Keyed Item Operations

The checker resolves the complete key against one eligible collection as it stands before the step. An ambiguous owner, an incomplete key or overlapping Drafts prevents placement. The match count is the number of existing items with that key. A complete Snippet holds exactly one valid item whose entire key matches the Place. A replacement can be complete and still repeat its source. Redundancy is checked independently of placement under [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Operation, Match count, Snippet \
**Input Values:**
  - Operation: "add", "replace", "remove"
  - Match count: "zero", "one", "many"
  - Snippet: "complete", "absent", "invalid"

| Operation | Match count | Snippet | Result |
|---|---|---|---|
| "add" | "zero" | "complete" | addition |
| "replace" | "one" | "complete" | replacement |
| "remove" | "one" | "absent" | removal |
| "add" | "one", "many" | - | invalid |
| "add" | "zero" | "absent", "invalid" | invalid |
| "replace", "remove" | "zero", "many" | - | invalid |
| "replace" | "one" | "absent", "invalid" | invalid |
| "remove" | "one" | "complete", "invalid" | invalid |

The checker resolves annotations from untouched code and from code Snippets against the resulting collection. A partial code Snippet leaves the rest of its file unspecified. At apply, the builder chooses the final key and placement and checks references in the actual files against the step Objectives.

##### Fixture Citations in a Draft

The draft checks classify each citation before resolving it. A fixture Snippet is the input of a well-formed record as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture) defines it. A catalog quotation matches when the listed file, as the step leaves it, contains the quoted citation in such a Snippet.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Citation location, Matches the listed fixture? \
**Input Values:**
  - Citation location: "fixture Snippet", "fixture index description", "elsewhere"

| Citation location | Matches the listed fixture? | Resolve against the project? |
|---|---|---|
| "fixture Snippet" | - | false |
| "fixture index description" | true | false |
| "fixture index description" | false | true |
| "elsewhere" | - | true |

#### Semantic Checks

**Records:**
  - **Name:** draft-owed \
    **Tests:** each step carries a Draft of each place [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has it owe one for. What a Draft holds is [`§ Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](#semantic-checks-5)'s to test \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design plan step

  - **Name:** construct-drafted-whole \
    **Tests:** each text Draft presents its complete reviewable unit as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) assigns it, including the owned values of a keyed record, or identifies a removal explicitly at the item's Place. A finding identifies the Place and the missing or extraneous part \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design plan step

## Design Log Entry

A design's log records what happened in the design's work, an entry for each check of its work and each event of its workflow, so it shows the journey. The process drives the log's entries, and the log never drives the process. Each entry is appended as its event happens, and no rule places an entry before or after another so that a check can find it. The process reads earlier entries to decide which options are valid from where the work stands, as the design script's refusals, the version worked out from the log and the routing of the work read them. Entries are only appended: no entry's record of its event is edited, moved or inserted after it, and a change to the log's form reaches the log as it reaches every working file ([`§ The Working Files`](#the-working-files)). Since each entry stands where its event happened, the log's order is what happened, and a rule reads it as it reads any record.

This section declares the log's form alone: what an entry means to a check or a state is stated where that check or state is. An entry holds values alone. Each entry is appended through the design script of the skill writing the design, by its `--log-entry`. The script counts the entry among its kind and stamps it with the UTC time of appending, so the timestamps stand in the order the entries were appended, and a check holds the entries' order to them. It stamps each entry with the version of the design its work read ([`§ A Design Document § The Design's Version`](#the-designs-version)). A check's entry takes the version its report's Reading records, and the script refuses a version the log never held. An entry with no report takes the version as it is appended. So research handed off before a set of steers and handed back after it stands after the set's entry, at the version before the set. A round settled after a set stands at the version its reviewers read. A report whose Reading records no version, written before the Reading held one, is read at the version of the entry naming it.

A design's log sits in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Log Entries \
**Reference Key:** Entry

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Entry | true | true | | text | its kind, one of this section's kinds table, a hyphen and its count among its kind from 1, as `adversarial-review-2` |
| Timestamp | false | true | | text | the UTC time it was appended, as [`§ A Stamp`](#a-stamp) writes a timestamp |
| Design Version | false | false | 0.1.0 | text | the version of the design its work read, written as [`§ A Design Document § The Design's Version`](#the-designs-version) has a version written |
| Model | false | where its kind gives it | | text | the model supplied at launch, or an indication that the agent managed model selection |
| Effort | false | where its kind gives it | | "light", "medium", "high", "as the agent allows" | the reasoning effort supplied at launch, one of the levels [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Each Review's Model and Effort`](/specs/methodology/design-workflow/design-refactor-refine.md#each-reviews-model-and-effort) names, or `as the agent allows` where the agent manages effort internally, or where, for a builder's own check, no level it ran at is named |
| Design Flaws | false | where its kind gives it | | text | the count of design flaws the check found, a whole number |
| Implementation Flaws | false | where its kind gives it | | text | the count of implementation flaws the check found, a whole number |
| Nits | false | where its kind gives it | | text | the count of nits the check found, a whole number |
| Dropped | false | where its kind gives it | | text | the count of findings its report holds dropped, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding dropped and [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) has them counted, a whole number |
| Led To | false | where its kind gives it | | text | the state the work went into as the check's settling ended, whatever took it there |
| Settled Judgments | false | where its kind gives it | | text | the entry keys of the handed-off judgments settled with this review round ([`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round)), in numeric order, separated by semicolons, or `none` |
| Reason | false | where its kind gives it | | text | why the design entered in-progress, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: entry reason]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Approval | false | where its kind gives it | | "approved", "approved and apply" | the user's approval of the plan |
| Cause | false | where its kind gives it | | text | what caused the design reassessment, written in one of two forms. For a changed foundation it is `changed foundation:`, then each design the design was freed from, by the name its Depends On Designs held, followed by `finished` or `gone`, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has a name of each read, separated by semicolons, as `changed foundation: {design} finished; {design} gone`. For one chosen at the step back it is `step back:`, then what brought the design to the step back, one of `a run of flaws`, `a run of send-backs`, `passes that did not converge` and `the user's word`, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has the step back reached. An entry appended before the entry held a Cause holds none, stands as it was written, and is read as one chosen at the step back |
| Decision | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | what the user decided at the step back, one of the values of [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts [Name: design reassessment]`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts) |
| Diagnosis | false | where its kind gives it, in a `design-reassessment` entry only where its Cause is a step back | | text | the diagnosis the design reassessment recorded, the path of its file in the design's folder, sitting as [`§ The Working Files`](#the-working-files) has a diagnosis sit |
| Places | false | where its kind gives it | | text | where the edit lies, each a path, its section after it where the edit lies in one, separated by semicolons |
| Steering Decision | false | where its kind gives it | | text | the Name of each Steering Decision ([`§ Steering Decision`](#steering-decision)) of the set of steers it logs, separated by semicolons |
| Cuts Short | false | false | none | text | an old log's field, which no entry appended holds: in a log written before a check's report stated how it ended, the Entry of each check a `steer` or `reassessment` entry cut short, read only for a report holding no such statement ([`§ A Check's Report § The Reading and the Settlement`](#the-reading-and-the-settlement)) |
| Running Work | false | false | none | text | each researcher and reviewer still working as the set closed or the step back was reached, and the user's call on it, `stopped` or `continued`, or `cut short` where a run reaching its length cut it short, separated by semicolons: a check named by the Entry it takes, and work stopped before it handed anything back by its kind and its brief |
| Choice | false | where its kind gives it | | "keep revising", "feedback", "good enough" | the user's choice after passes that did not converge, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it made |
| Settled Sub-scopes | false | where its kind gives it, in an audit's entry only where its Audit Kind is `full` | | text | each sub-scope settled for a full audit, by the user, a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given, separated by semicolons |
| Audit Kind | false | where its kind gives it | | "targeted", "full" | the kind of run the request commissions, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) has an audit's kind. An entry appended before the entry held an Audit Kind holds none, stands as it was written, and is read as a full audit's |
| Audit | false | where its kind gives it | | "specs", "code" | which audit the event concerns |
| Audit Report | false | where its kind gives it | | text | the repository-relative path chosen under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: an audit]`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles), spelled identically throughout the run. A specs path starts with `.ai/tmp/audit-specs/`. A code path starts with `.ai/tmp/audit-spec-implementation/` |
| Request | false | where its kind gives it | | text | the Entry of the request for this run, such as `audit-requested-1` |
| Unanswered | false | where its kind gives it, in an audit's entry only where its Audit is `specs` | | text | the count of judgments the audit's report names as unanswered, a whole number, which the design script takes from the report |
| Audit Choice | false | where its kind gives it | | "accept", "answer the rest", "start again" | the user's choice on an audit handed back with judgments unanswered, a Choice of [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) |
| Words | false | where its kind gives it | | text | the user's words enabling or disabling the autopilot, quoted |
| Call | false | where its kind gives it | | text | the call the user answered while the autopilot was enabled, at a stop or on the user's own word, named as exactly as the call itself: its kind, a value of The call in the table of [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls), a colon, and what it was made of, the key of each Finding it settles with the report holding it where the call is a finding's, or the part of the design or the state it was answered at otherwise |
| Activity | false | where its kind gives it | | text | one JavaScript Object Notation (JSON) object on one line. The object uses the keys defined in this section. Each reference identifies one occurrence. |
| Review Basis | false | false | none | text | the decision and fingerprint recorded by the script for a pre-apply reading, its validation, launch or joint agreement. Earlier entries keep their recorded form |

An audit run's report belongs to the audit's skill, and Audit Report names it even before the file exists. The design script takes Audit and Audit Report for each later event of a run from the request the event names. The one check report a run has is the triage the builder writes, which `audit-triaged` names. In earlier logs `audit-specs` and `verify-spec-implementation` remain triages with their original fields, numbering, report directories and Reads, and neither kind can be appended.

The kinds of entry, each with the fields it gives beside Entry, Timestamp and Design Version, the report it names, and when it is appended:

**Reference Key:** Kind \
**Required:** Fields, Report, Appended

| Kind | Fields | Report | Appended |
|---|---|---|---|
| `design-refactor-refine` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity | the builder's own report | as the pass ends. The script names its report and records the plan digest for the self-review that follows. Earlier entries without Activity remain readable |
| `self-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Activity, Review Basis | the builder's own report | as the self-review ends. The script names the report as subject and records the reviewed proposal basis before agreement or the preceding pass’s verified plan digest for steps. Over applied work record the passing stamp or the verified failure receipt identifier prefixed by failed. A failure counts as a pass attempt but cannot qualify a launch. Earlier entries without Activity remain readable |
| `handed-off-judgment` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped | the builder's own report | as the settling of a judgment the builder handed off ends: for research, as the builder takes its Read Assessments in; for one settled with a round, as the round's settling ends ([`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round)) |
| `adversarial-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments | a review's report | as the round's settling ends |
| `post-apply-review` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Settled Judgments | a review's report | as the round's settling ends |
| `audit-requested` | Audit, Audit Report, Audit Kind, Settled Sub-scopes | none | when the builder commissions one run, with its destination chosen, before dispatch or assignment preparation |
| `audit-completed` | Audit, Audit Report, Request, Unanswered | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-completed` |
| `audit-failed` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-failed` |
| `audit-interrupted` | Audit, Audit Report, Request | none | when [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § Audit Outcome`](/specs/methodology/design-workflow/design-refactor-refine.md#audit-outcome) selects `audit-interrupted` |
| `audit-unfinished-call` | Audit, Audit Report, Request, Audit Choice | none | as the user chooses what follows an audit handed back with judgments unanswered, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has the choice |
| `audit-triaged` | Model, Effort, Design Flaws, Implementation Flaws, Nits, Dropped, Led To, Audit, Audit Report, Request | the builder's triage of an audit | as the builder finishes settling the completed run |
| `entered` | Reason | none | as the design enters in-progress |
| `goals-agreed` | none | none | as the user agrees to the goals of a major version |
| `plan-change` | none | none | as the builder's revision of the steps at drafting or changing ends, before its Design, Refactor, Refine pass and its self-review |
| `plan-approval` | Approval | none | as the user approves the plan |
| `steer` | Steering Decision, Running Work | none | as the set of steers closes ([`§ Steering Decision § When a Steer Is Recorded`](#when-a-steer-is-recorded)) |
| `user-edit` | Places | none | in any state of the apply, or while the design is sent back with its changes kept, as the user confirms the edit intended |
| `step-back` | Running Work | none | as the step back is reached, the user's calls on the work then running made, whatever the user then decides there |
| `design-reassessment` | Cause, Decision, Diagnosis | none | as the design reassessment is made, so it starts the major version the design is then worked in. One chosen at the step back is appended as the diagnosis is recorded in diagnosing, before the rebuild's goals are agreed. One made for a changed foundation is appended by the design script's action freeing the design, as that action removes each name of a finished or gone design from its Depends On Designs |
| `reassessment` | Decision, Cuts Short, Running Work | none | none is appended: an old log's entry, read under the fields it was written with, starting a major version where its Decision is other than `go on`, as [`§ A Design Document § The Design's Version`](#the-designs-version) has it |
| `another-round` | none | none | as the user requests another adversarial round before approval |
| `passes-choice` | Choice | none | as the user chooses to keep revising, gives feedback at the choice, or chooses to accept the last pass's fixes as good enough |
| `apply` | none | none | as applying begins |
| `direct-edit` | Places, Activity | none | when the authorized edit is made, naming the authorization and the place or places actually edited |
| `audit-bypass` | Audit | none | as the user gives the word bypassing that audit, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it given, one entry for each audit bypassed |
| `autopilot-enabled` | Words | none | as the user enables the autopilot, once the goals and the frame of the design's current major version are agreed |
| `autopilot-disabled` | Words | none | as the user disables the autopilot. A design reassessment, which disables it as [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling`](/specs/methodology/autopilot.md#enabling-and-disabling) has it, takes none, its `design-reassessment` entry standing for it |
| `autopilot-user-answer` | Call | none | as the autopilot stops the work for the user at a call, whether the call has no action in the autopilot's table or its action cannot be taken within the goals and the frame, as [`specs/methodology/autopilot.md § Autopilot § What the Autopilot Leaves to the User`](/specs/methodology/autopilot.md#what-the-autopilot-leaves-to-the-user) has a call stop the work, or as the user answers on the user's own word, while the autopilot is enabled, a call its table answers |
| `history-started` | Activity | none | at the first use of this form, identifying the last earlier entry or none and the established progress at that boundary |
| `frame-agreed` | Review Basis | none | as the user agrees to the current goals and frame together, including renewed agreement |
| `drafting-finished` | none | none | at the end of drafting, after the builder's checks and any choice of review settings |
| `frame-invalidated` | Activity | none | as a send-back requires changed goals or framing, naming the cause before the return to in-progress |
| `dependencies-cleared` | Activity | none | as freeing removes dependencies before agreement on goals, naming each removed dependency |
| `review-settings` | Activity | none | as review settings are chosen, naming the requested model and effort for each phase |
| `review-started` | Activity, Model, Effort, Review Basis | none | before dispatch, naming the coming review entry as subject. The script supplies the qualifying self-review Entry and its checked revision as value, in that order, only after [`§ Design Log Entry § Script Checks [Name: activity-evidence-complete]`](#script-checks) succeeds |
| `review-stopped` | Activity | none | as a review ends without a report, identifying the launch |
| `validation-passed` | Activity, Review Basis | none | as a validation review succeeds, identifying the purpose and the attempt |
| `validation-failed` | Activity | none | as a validation review fails, identifying the purpose and the attempt |
| `validation-interrupted` | Activity | none | on recovery of an attempt that ended without a result, identifying its purpose and attempt |
| `plan-declined` | none | none | as the user declines the plan |
| `step-back-choice` | Activity | none | as the user answers the step back, naming its Entry and the choice `design reassessment`, `approved` or `steer` |
| `apply-authorized` | none | none | as the user authorizes applying an approved plan, including when the same answer approves the plan |
| `result-reviewed` | Activity | none | as the user answers a review of the applied result, naming the apply and the answer `approved`, `another round` or `feedback` |
| `feedback-received` | Activity | none | as each piece of feedback on the applied result arrives, holding the user's words even when its treatment waits |
| `feedback-resolved` | Activity | none | as a piece of feedback is taken up or released on return from the apply, naming its receipt and disposition |
| `commit-authorized` | Activity | none | as the user gives permission to commit, identifying the apply and the full Git tree ID offered |
| `commit-failed` | Activity | none | as an attempted commit fails, naming the authorization |
| `committed` | Activity | none | as the commit succeeds, naming the authorization and the full commit ID whose tree was authorized |
| `applied-without-commit` | Activity | none | as the user accepts the settled result in a project without version control, identifying the apply |
| `abandonment-chosen` | none | none | as the user abandons the design |
| `abandoned` | none | none | as the design becomes abandoned |
| `handoff-chosen` | Activity | none | as the user chooses a handoff, giving the work as subject and the destination as value before writing it. For an update use the work's identifying text as it will appear in the destination. The design script saves the destination’s contents at the choice and checks for an added occurrence of that text when recording the update |
| `design-spawned` | Activity | none | as the builder records a new linked design, identifying its name and the decision |
| `follow-up-logged` | Activity | none | as the builder logs a follow-up, identifying the follow-up and the decision |
| `handoff-updated` | Activity | none | as the builder places the work in an existing design or follow-up, identifying its destination and the decision |
| `summary-returned` | Activity | none | as a summary for an index returns, identifying the subject |
| `observation-triaged` | Activity | none | as the user triages or changes the triage of an observation, identifying it and the choice |
| `edit-reverted` | Activity | none | as an accidental user edit is undone, identifying the affected places |
| `review-requested` | Activity | none | as a further post-apply review is requested, identifying the apply |
| `audit-repeated` | Activity | none | as a further audit is chosen, identifying the previous attempt |
| `finding-decided` | Activity | none | as a finding is decided, identifying the report, finding and answer |
| `change-authorized` | Activity | none | for each independently authorized edit, naming its apply and places, even when one answer grants several permissions |
| `branch-authorized` | Activity | none | as the user authorizes a new branch, giving its name as subject and the full base commit ID as value |
| `branch-created` | Activity | none | as the branch is created, naming the authorization and giving the new branch name and its starting commit ID in that order |
| `work-discarded` | Activity | none | as work is discarded on send-back or abandonment, identifying the decision and the affected edits |
| `work-retained` | Activity | none | as work is retained on send-back or abandonment, identifying the decision and the affected edits |
| `review-lapse-decided` | Activity | none | when the user personally chooses how to proceed after acknowledgement. Name that acknowledgement as subject and record the user's words and choice of repeat or continue in that order. Record any separate approval or request by its own kind |
| `review-lapse-acknowledged` | Activity | none | when the user acknowledges a review that ran without a proven start. Name the review Entry as subject and quote the acknowledgement as value. This acknowledgement alone leaves the decision pending |

So the log alone tells which calls the autopilot settled: each call settled after an `autopilot-enabled` entry and before the next `autopilot-disabled` or `design-reassessment` entry is the autopilot's, but for each call an `autopilot-user-answer` entry names, which the user answered.

Every Activity identifies its subject by `subject`, a nonempty string. For a reference to a log entry, use its full Entry. For a reference outside the log, use the recorded key of the subject, qualified by its report or design where needed. For an activity with no separate record, use the work it concerns. An answer, outcome, disposition, choice, revision, list of places or other detail required beside the subject in Appended is held in `value`. A single detail is a string, several are a list of strings in the order given. Encode line breaks inside strings. Feedback uses the current apply as its subject and the original words as its value. A resolution names the receipt as its subject. For an action tied to a decision, use the authorizing Entry as subject and its result as value. For a decision applying to one attempt or apply, use that attempt or apply as subject and the answer as value. A decision and its execution have separate identities even where one answer authorizes several actions. A reference to a decision or request must resolve to the corresponding earlier occurrence for the same work. The script supplies the evidence for each self-review and launch from the work it checks. An acknowledgement belongs to one returned review and cannot stand in for its launch or its outcome.

The subject of `history-started` is the last earlier Entry or `none`. Its value gives agreement and drafting in that order, each `yes`, `no` or `unknown`, followed by the evidence for the two readings. At creation both answers are `no`. At conversion read only what the earlier form establishes. Read old evidence in order. An approval establishes both at approval. A reset withdraws them, and a send-back whose reach cannot be established leaves them uncertain. A settled check stamped against a complete draft proves only what was required before that check began. A current agreement or approval cannot be inferred from the presence of written text. A revision alone establishes neither completion nor continuing agreement. Report any uncertainty to the builder before relying on the fact. Renew agreement or finish drafting where the work needs a fact that cannot be recovered. Preserve the boundary on every later reading ([`§ The Working Files`](#the-working-files)).

A direct edit takes one unused authorization for the same apply and the same places. Its Activity names the authorizing Entry as subject. Places holds the result. Two permissions for the same place remain distinguishable by Entry. A repeated action takes its own permission. A permission alone requires no execution. Direct edits before conversion keep their original fields.

An actual validation reserves an attempt identifier and purpose before it starts. The validator establishes its result by durably recording the identifier, purpose and outcome before returning, displaying a result or making a successful stamp visible. The log takes the purpose as subject and the identifier as value. Recovery records a saved outcome once, even when the entry was written before the interruption. Only a reservation without a result and without a live writer establishes an interruption. A retry takes a fresh identifier. When recording fails the builder receives the failure and resumes the pending work before another action. Diagnostic readings outside validation do not count.

An entry falls due when the work establishing its occurrence completes. The writer checks the resulting state before releasing it. At resumption, validation and archival, reconcile that state with surviving evidence. Compare only evidence belonging to the design and later than conversion. At conversion keep the identities already present for linked designs, follow-ups, outstanding reports and the current revision. A child naming the parent or a follow-up naming the design establishes the corresponding handoff once its record exists. Match its destination and decision. A repeated placement at the same destination needs its own witnessed decision and completed write. A choice alone does not prove a write. A returned report establishes that a review ran. It cannot prove when it started or whether the prerequisites held. Reconcile its assignment under [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before treating the absence of a start as an unresolved lapse. A saved validation result proves the outcome for its attempt. A terminal status proves the corresponding finish, with a commit required only for work under version control. A commit for this work identifies the accepted revision and must match its authorization. A recorded execution requires its own authorization wherever the action requires one.

Use the identity of the source occurrence across witnesses. Count it once even when both a report and a later action establish it. Compare each witnessed occurrence with its own entry before evidence is removed or overwritten. If either identity or timing cannot be established, report uncertainty separately from omissions. A pending action or a historical record alone cannot establish a new omission.

### Readiness for Review

The builder runs `--check-activities` before changing work. The script checks a launch through `--log-entry` before dispatch. It refuses an attempted revision entry or launch during a required stop without writing anything. Read the history up to that action. Use the two consecutive counts and limits in [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts`](/specs/methodology/design-workflow/order-of-a-designs-work.md#facts). Apply [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length`](/specs/methodology/design-workflow/design-refactor-refine.md#a-run-at-its-length) to the round that completed a run. Use the approval that ended that round, never an approval of an earlier round. A stop stays due through interruption, a send-back or a new request. A step back resets only the runs that brought it about. It leaves the answer due until the user chooses a route, including abandonment. Only the user's choice at that stop permits the corresponding route. Recording reports, the choice and the work of diagnosis stays possible.

For a proposal, use its Review Basis and require successful validation of the same complete reading before launch. Retained steps are outside that reading. For a plan, take the latest settled self-review of the steps in this phase. The script captures the plan at the end of the Design, Refactor, Refine pass, before the self-review begins. The builder reads that revision. Its digest covers the design's header, goals, frame, steps and other design text as read, excluding the Status, Version and Validated header fields and the entire Design Log Entries section. Use [`§ A Stamp`](#a-stamp) for that digest. Compare the live plan with that pass at self-review stamping, append and launch. A missing baseline, intervening revision or new phase sends the work back through the pass and self-review. Even an edit before stamping requires another reading. For applied work, use [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks), including any later passes it accepts. Record an unsuccessful pass against its verified receipt and count it once under the existing pass limit. An older success cannot cover it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stop due or unanswered?, Launch?, Current self-review?

| Stop due or unanswered? | Launch? | Current self-review? | Action |
|---|---|---|---|
| true | - | - | stop for the user's decision |
| false | false | - | allow revision |
| false | true | false | refuse dispatch and return to the missing reading |
| false | true | true | record the start before dispatch |

A retry needs its own start. The script refuses a launch for an assignment whose report already exists. A stopped attempt proves nothing about a retry. A later edit cannot invalidate an earlier start. A review already run keeps its report and actual outcome. Where its start is missing or unearned, bring the lapse to the user before further review, approval or completion, even if no further round follows. Wait for both the acknowledgement and the user's subsequent choice, even across interruption or under autopilot. A repeat requires a new eligible launch in its phase. A pending post-apply repeat waits through a send-back and is due again when the next apply begins. Continuing retains the result. Neither choice supplies a missing reading, grants approval or clears a stop. No automatic approval may answer either call. Treat unknown earlier evidence as unknown. Do not invent starts or rewrite earlier logs.

### Admission of an Audit Request

For a well-formed request of a named audit type, `--log-entry` checks whether the request can start a new attempt.
- **Applying?** Is the design in an apply?
- **Pending?** Does this type already have an unanswered request, a completion awaiting the user's choice on its unanswered judgments, or a completion awaiting triage in this apply?
- **Open?** Has the apply remained open to new runs without a set of steers closing?
- **Valid path?** Does Audit Report name a file under the designated audit directory without a path alias?
- **Available?** Are the report and its assignment unused across requests and absent on disk, with no file in the way?
- **Scope covered?** Does the request include every required sub-scope? Code alone has no sub-scope choice and meets this condition.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Applying?, Pending?, Open?, Valid path?, Available?, Scope covered? \
**Why:** Only an accepted request can start a history. A refused request must leave any earlier attempt intact.

| Applying? | Pending? | Open? | Valid path? | Available? | Scope covered? | Disposition |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | refuse outside an apply |
| true | true | - | - | - | - | refuse overlapping attempts |
| true | false | false | - | - | - | refuse after a set of steers closes |
| true | false | true | false | - | - | refuse the path |
| true | false | true | true | false | - | refuse the unavailable destination |
| true | false | true | true | true | false | refuse the incomplete scope |
| true | false | true | true | true | true | append the request |

### An Audit Attempt

An `audit-requested` entry starts one attempt. Read its state from the subsequent entries naming that request in log order. Freeing the design ends each attempt still outstanding in the apply, as [`§ A Design Document § What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed. Each retry starts a separate history. Neither a bypass nor a change to the evidence rewrites a recorded outcome.

The fact judgments unanswered? holds when the `audit-completed` entry gives an Unanswered above zero. A code audit's entry gives no Unanswered, and the fact is false for it. The fact audit choice is the Audit Choice the `audit-unfinished-call` entry gives.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Protocol:** true \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| requested | the outcome is unknown | true | false |
| returned unfinished | the report names unanswered judgments and awaits the user's choice | false | false |
| returned | the report awaits triage | false | false |
| settled | the completed attempt has a triage | false | true |
| failed | the attempt ended in failure | false | true |
| interrupted | the attempt ended by a confirmed stop | false | true |
| set aside | the user had the audit run again | false | true |
| unanswered at exit | the outcome remains unknown in the former apply | false | true |
| returned at exit | the former apply retains the completion without a triage | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| requested | returned | the builder records `audit-completed` | not(judgments unanswered?) |
| requested | returned unfinished | the builder records `audit-completed` | judgments unanswered? |
| returned unfinished | returned | the builder records `audit-unfinished-call` | audit choice = "accept" |
| returned unfinished | set aside | the builder records `audit-unfinished-call` | audit choice = "answer the rest" |
| returned unfinished | set aside | the builder records `audit-unfinished-call` | audit choice = "start again" |
| returned unfinished | returned at exit | the builder frees the design | none |
| requested | failed | the builder records `audit-failed` | none |
| requested | interrupted | the builder records `audit-interrupted` | none |
| requested | unanswered at exit | the builder frees the design | none |
| returned | settled | the builder records `audit-triaged` | none |
| returned | returned at exit | the builder frees the design | none |

### Audit Credit

`--check-audits` decides, for each type of audit the design owes, whether the type has its credit for the commit. It reads the type's records in the log since the last apply entry: an explicit bypass, a historical triage and the targeted attempts. A historical triage provides its own scope and report. A full audit earns the commit no credit.
- **Decision.** What governs this type? The latest of the type's records governs. It is "missing" where the log holds none. It is "bypass" for an explicit bypass. It is "settled" for a historical triage. For a targeted attempt it is the attempt's state, as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) gives an attempt its state. An attempt that freeing the design ended belongs to a former apply, so its two states at exit are no Decision.
- **Scope covered?** Does the settled scope cover the scope required today?
- **Current evidence?** For the code audit, does the saved report meet [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) for the current revision and its assigned scope? For the audit of the specs, do the files stand as they stood at the Revision the type's last targeted run read, and is each judgment accounted for? The judgments are those on the list each of the type's targeted runs saved. A judgment is accounted for where, as the files stand, it holds a good kept answer, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer good. It is also accounted for where it stands with its text unchanged among the unanswered judgments of a report the user accepted.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Decision, Scope covered?, Current evidence? \
**Input Values:**
  - Decision: "missing", "bypass", "requested", "returned unfinished", "set aside", "returned", "failed", "interrupted", "settled"

**Why:** Credit rests on what the design's targeted runs read. A settled attempt keeps its place in the log when the audited files change, and it gives no credit until a fresh run has read the change. A change after an audit of the specs leaves each answer good whose judgment's text the change did not touch, so the fresh run reads only what changed. `--check-audits` takes each list of judgments as its targeted run saved it. It does not build the list again from the files. Building the list makes every search that pairs a unit with another place. Those searches take minutes over a large project, and `--check-audits` runs many times in an apply. It still checks the settled scope against the scope required today. It still checks each listed judgment's answer as the files stand, and that the files have not changed since the Revision the last targeted run read. One case goes unchecked. A change to how units are paired can add a judgment to a list while that Revision stands, and `--check-audits` does not see it.

| Decision | Scope covered? | Current evidence? | Result |
|---|---|---|---|
| "missing" | - | - | no credit, first run needed |
| "bypass" | - | - | credit for this type |
| "requested" | - | - | no credit, outcome unknown |
| "returned unfinished" | - | - | no credit, awaiting the user's choice |
| "set aside" | - | - | no credit, the run the user chose is needed |
| "returned" | - | - | no credit, awaiting triage |
| "failed", "interrupted" | - | - | no credit, awaiting a retry decision |
| "settled" | false | - | no credit, a fresh run is needed |
| "settled" | true | false | no credit, a fresh run is needed |
| "settled" | true | true | credit for this type |

### When an Entry Is Appended

The script identifies the review from the work at launch. Initial agreement on goals allows research. Until joint agreement the proposal comprises the problem, goals, frame with its supporting assessments and the decisions defining its reach. A plan reading includes the agreed proposal and the steps. The script records the Review Basis it computes for the decision in hand. It uses that same basis through self-review, successful validation and independent review. It checks the launch when a report returns, so a later change cannot give an earlier reading credit for work it never judged.

A new joint agreement or an offer of approval requires a completed independent reading of the current work. A stopped reading, an interrupted settlement or a change to the reviewed work leaves the decision open. An approval initiated by the user follows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review § The Plan's Approval`](/specs/methodology/design-workflow/design-refactor-refine.md#the-plans-approval). Earlier entries establish the milestones they recorded. They supply no review of a new revision.

Each entry is appended when [`§ Design Log Entry`](#design-log-entry)'s kinds table has it appended, at the skill's step where its event ends, never in a sweep of the log after the work. A check's entry is appended by the step running the check, as its settling ends with its report in hand. A report a cold agent wrote is taken up and settled as [`§ A Check's Report § Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) has it, and the design script checks each report with `--stamp-settled-report` before its entry is appended ([`§ A Check's Report § A Report's Stamp`](#a-reports-stamp)). The builder takes each refusal of an entry in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. The design script's `--log-entry` refuses a check's entry whose report does not stand where [`§ Design Log Entry § The Report an Entry Names`](#the-report-an-entry-names) has it. A check needs a current stamp except for a completed unsuccessful pass proving fixes. That pass requires a counted finding and a failure receipt matching the original report and inputs. Logging it grants no approval.

**What the appending reads.** Appending an entry reads the design's header, log and steering decisions. It reads the counts and the version in the Reading. It verifies the failure receipt for a completed unsuccessful pass proving fixes. For other checks it verifies the stamp. For a review round it also selects the eligible judgments under [`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round). It reads the candidate reports to identify the judgments and research. It uses the same selected contents to verify the stamp and records the corresponding keys, or `none` for an empty selection. For each other file the stamp covers, the appending reads its contents to verify the hash. The other refusals kept with the appending read only what bears on that entry, so a design whose other parts do not parse still takes one. Appending runs no test.

No check's entry is appended before the `goals-agreed` entry of its major version, since no check's report stands before the agreement of the goals it is judged against ([`§ A Design Document § The Design's Version`](#the-designs-version)). Whatever moves the work on while a check runs or is settled, the user's approval, a set of steers, a send-back, the step back or a design reassessment among them, the builder settles each of the check's findings in its report before the check's entry is appended. Each Settlement says what became of its findings ([`§ A Check's Report § Settlement`](#settlement)). Where the report owes the statement, its Settlement states how the check ended ([`§ A Check's Report § Check Ending`](#check-ending)). The entry's Led To is the state the work went into. So every check that handed back a report has its entry, and no entry is appended while its report holds a finding it does not settle. No stop by itself yields a check report or a check entry. For work stopped by a set or at the step back, the Running Work of the set's `steer` entry or of the `step-back` entry records the call, or the cut a run's length made, so the log shows the work ran and was stopped. The `step-back` entry is appended as the step back is reached, whatever the user then decides there, so an approval given at the step back is a `plan-approval` entry after it.

### The Report an Entry Names

A check's entry names its report, in the design's folder as [`§ The Working Files`](#the-working-files) has it. The report takes the form [`§ A Check's Report`](#a-checks-report) gives it.

### What a Check Counts

Each count of a check's entry is taken from its report, never given by the builder. Each finding the report holds is counted once, by the verdict of the Settlement settling it ([`§ A Check's Report § Settlement`](#settlement)), in the count [`§ A Check's Report § Verdicts`](#verdicts) gives that verdict, a reviewer's own drop the builder upholds counted in Dropped. The builder marks what its own Design, Refactor, Refine pass, self-review and handed-off judgment found as a review's findings are marked, and appends each entry with its Model and Effort as defined in [`§ Design Log Entry`](#design-log-entry).

### Script Checks

**Records:**
  - **Name:** counts-taken-from-the-report \
    **Tests:** each count of a check's entry is the count its report gives, each finding counted once by the verdict of the Settlement settling it, as [`§ Design Log Entry § What a Check Counts`](#what-a-check-counts) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** goals-agreed-before-checks \
    **Tests:** no check's entry stands before a `goals-agreed` entry of its major version, as [`§ Design Log Entry § When an Entry Is Appended`](#when-an-entry-is-appended) has it: `--log-entry` refuses such an entry as it is appended, and the validation review reads the order over the whole log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** entry-at-the-version-read \
    **Tests:** a check's entry is stamped at the version its report's Reading records, a version the log held by the time the entry is appended, and an entry with no report at the version as it is appended, as [`§ Design Log Entry`](#design-log-entry) has an entry stamped \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** sub-scopes-named \
    **Tests:** each sub-scope an entry's Settled Sub-scopes holds, taken one at a time, is a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given: `--log-entry` refuses an entry naming anything else as it is appended, and the design's check reads the whole log \
    **Reads:**
      - `core-canon`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** settled-sub-scopes-keep-what-changed \
    **Tests:** sub-scopes settled for a design's full specs audit hold each of the design's sub-scopes, read as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) has them read, whoever settles them. Both `--show-audit-choice` and `--log-entry` at a specs request refuse a choice that drops a required sub-scope. At hand-back, if an assignment exists, `--log-entry` requires its scope to match the request exactly. For specs the assignment must name the settled sub-scopes. For code it must name code alone. An unreadable or mismatched scope leaves the request open. At triage the scope is the request's. The scope required today is checked again at the commit. \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-audit-choice`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-audit-choice`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** audits-run-or-bypassed \
    **Tests:** before the builder brings the user the commit, or, where the project has no version control, before the design becomes applied, each targeted audit the design owes since the last apply has its targeted runs or an explicit `audit-bypass` entry naming it. The design owes the specs audit where it changed a file lying in a sub-scope for which [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) gives a run of that audit. The design owes the code audit as that section gives a design changing code its code audit. The design's changes are read as [`§ A Design Document § Applying and Committing`](#applying-and-committing) has them read. The targeted runs' changes join: the first run's Base Revision is what [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § What a Run's Change Is Read Against`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-runs-change-is-read-against) gives a first run, each later run's Base Revision is the Revision the run before it read, and the last run's Revision is the revision committed. Each owed audit's evidence is current as [`§ Design Log Entry § Audit Credit`](#audit-credit) has it. `--check-audits` refuses a design holding neither for an owed audit, naming each targeted audit neither run nor bypassed. After commit only the record of completion is checked against the authorization and resulting revision \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-audits`

  - **Name:** post-apply-review-started-after-the-self-review \
    **Tests:** before the builder starts a post-apply review's cold agent, the design's log, after its last `apply` entry, holds a `self-review` entry whose reading still stands: either no unit of the work has changed since that self-review read it, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has its stamped report keep what it read, or a `passes-choice` entry after it accepts its fixes as good enough and its stamp still holds the work. `--check-self-review` reports a design whose log holds no such entry, or whose work holds a unit changed since it was read, the builder's fix or the user's edit, as a problem, naming the rule and each such unit, and writes nothing; no other action reads the order, and the check judges only a review about to start, never one a log already records, and rewrites no log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** commit-offered-after-the-last-reading \
    **Tests:** before the builder, at awaiting the commit, shows the user the work for the commit, and again as it acts on the user's approval of the commit, a `self-review` entry after the design's last `apply` entry still stands, as [`§ Design Log Entry § Script Checks [Name: post-apply-review-started-after-the-self-review]`](#script-checks) has a reading stand, so no edit of the user's, said or unsaid, nor any other change, reaches the commit unread: `--check-self-review` reports a design whose work holds such a unit as a problem, naming the rule and each such unit, and writes nothing; it judges only a commit about to be offered or made, never one a log already records, and rewrites no log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** status-a-state-of-a-design \
    **Tests:** a design's own Status is a state [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) lists: the first check run on a design, before any other act on it, reports a Status that is missing or is no state, naming it and the states, beside each name it reports, and writes nothing; and while the Status stands so, every action writing the design document refuses it, naming the Status, and writes nothing, as [`§ A Design Document § The States It Moves Through`](#the-states-it-moves-through) has such a design's Status brought to the user; and the workstack lists each design whose Status stands so apart, naming its Status, and never among the designs ready to work \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-names`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--free-design`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-validation`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-workstack`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-names`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--free-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-workstack`

  - **Name:** entry-names-a-stamped-report \
    **Tests:** a completed unsuccessful pass proving fixes may be logged once with a verified failure record and a counted finding. This grants no approval. Every other check entry requires its current report stamp, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has a report stamped, and the appending makes no other check of the report than the refusals the canon keeps with it, the entry's version read from the report's Reading among them, and runs no test \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** autopilot-entries-where-the-log-allows \
    **Tests:** each autopilot entry is appended with its fields only where the log allows it, the autopilot enabled from an `autopilot-enabled` entry until the next `autopilot-disabled` or `design-reassessment` entry, as [`§ Design Log Entry`](#design-log-entry)'s kinds table has them appended: `--log-entry` refuses an `autopilot-enabled` entry standing without agreement to the current frame or while the autopilot is enabled, and an `autopilot-disabled` or `autopilot-user-answer` entry while it is not \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** activity-evidence-complete \
    **Tests:** on recording, resumption, validation and archival, each activity follows the prerequisites for the work and decision it names. Initial agreement on goals precedes research and requires no review. Joint agreement on the goals and frame follows a complete self-review and independent round on the current proposal. Every builder offer of plan approval follows both readings of its steps. A prior stage, superseded reading or unfinished round supplies neither. Conversion preserves the milestones evidenced at conversion under [`§ Design Log Entry`](#design-log-entry). Enforce [`§ Design Log Entry § Readiness for Review`](#readiness-for-review) before revision and dispatch. Reconcile a returned review at its original start even after an edit or a send-back \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-activities`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-activities`

  - **Name:** audit-events-identify-one-run \
    **Tests:** at dispatch `--log-entry` checks [`§ Design Log Entry § Admission of an Audit Request`](#admission-of-an-audit-request). The script checks the order of events for each request under [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt). A response naming another audit or another report than its request names is refused. A response recording a completed hand-back names a report that exists, and triage reads that exact report. While a request has no response, its audit is not bypassed and its apply does not end, except by freeing the design. Freeing the design, as [`§ A Design Document § What Blocks What § Freeing a Design`](#freeing-a-design) has a design freed, ends each of the apply's attempts as [`§ Design Log Entry § An Audit Attempt`](#an-audit-attempt) has an attempt ended. No attempt of that apply earns credit in the next one. A bypass needs no request, and it changes nothing the log holds of earlier runs. The script reads the log for its order and its identities alone, so no file an earlier run wrote need remain. A triage entry of an older kind is read and never written. \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** unfinished-audit-has-the-users-choice \
    **Tests:** each `audit-completed` entry of an audit of the specs holds as its Unanswered the count its report names. Where that count is above zero, no `audit-triaged` entry names that `audit-completed` entry's Request and the run earns no credit, until an `audit-unfinished-call` entry naming that Request holds the Audit Choice `accept`. The choice is the user's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`

## A Check's Report

A check's report records what a check of a design found and how its findings were settled, what the builder's own work in the check read, searched, traced and asked, and, for research, how each area the cold agent doing it read bears on the design. So nothing a later step, a later round, a review or a session taking the design up fresh needs lies in one agent's context alone, and the design script checks each record against what it works out from the files. This section is the one home of a report's form. The form reaches every report a design's log entry names. It reaches no audit run's own report, which keeps its own skill's form and folder, and no file a log entry does not name. Whatever its skill's form, an audit run's report holds its review observations under a `## Review Observations` part, `none` where it noticed none, each as a review's report holds a Finding, its Verdict a review observation. So the builder's triage of the run names that report in its Reads, and holds each of its review observations as a Finding of its own, under the key the run's report gives it. A report is one of these, the Report its entry's row of [`§ Design Log Entry`](#design-log-entry)'s kinds table gives:
- a review's report, recording a cold reviewer's check of the design;
- the builder's own report, recording its Design, Refactor, Refine pass, its self-review, or a judgment it handed off to a cold agent;
- the builder's triage of an audit, holding each audit finding it settles.

These tell whose check a report records and which checks read it, never who writes a part, which [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) gives for every kind of report. Each takes its parts from one table and its records from the same record types. A report holds these parts, in this order, each part's Holds citing the rule whose result it holds. A part not required where it holds nothing is left out with its heading, so a round that found nothing passes. A report holds no summary of its counts, since its log entry takes them from it:

**Reference Key:** Part \
**Required:** Heading, Required, Holds

| Part | Heading | Required | Holds |
|---|---|---|---|
| Title | `# Check's Report`, with the fields Design, Entry, Stopped At, Goal Comparison and Frame Comparison as owed | true | Design and Entry identify the report. [`§ A Check's Report § Evidence Owed for Goals`](#evidence-owed-for-goals) gives its other title fields |
| Reading | `## Reading` | true | what the check read, each file read fresh as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh) has it, in a review's passes as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) orders them |
| Goal Judgments | `## Goal Judgments`, a record section of Goal Judgments | where [`§ A Check's Report § Evidence Owed for Goals`](#evidence-owed-for-goals) requires goal judgments | the wording, both answers and the reason for the directional judgment of every goal, as [`§ A Check's Report § Goal Judgment`](#goal-judgment) has a judgment made |
| Frame Judgments | `## Frame Judgments`, a record section of Frame Judgments | where [`§ A Check's Report § Evidence Owed for Goals`](#evidence-owed-for-goals) requires frame judgments | the wording, answer and reason for every case, principle and Frame Outcome, as [`§ A Check's Report § Frame Judgment`](#frame-judgment) has a judgment made |
| Findings | `## Findings`, a record section of Findings | where the check found anything | each finding, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) and the audit's settling in [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-audit) have one reported |
| Searches | `## Searches`, a record section of Searches | where a search was run | each search the builder or a reviewer ran for its own check, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) has a fact's home sought and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has a tactical fix made at every place its defect stands, and each search a cold agent ran doing research, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research done |
| Read Assessments | `## Read Assessments`, a record section of Read Assessments | where research assessed at least one area | each area the cold agent doing the research assessed, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research assessed |
| Traces | `## Traces`, a record section of Traces | where the builder traced a mechanism | each trace, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a mechanism traced and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) has its test asked |
| Check Inventory | `## Check Inventory`, text | for an applied self-review | the revision, scope and independently identified judgments under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Check Evidence Records | `## Check Evidence Records`, a record section of Check Evidence Records | for an applied self-review | judgments made over the applied change under [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) |
| Builder Checks | `## Builder Checks`, a record section of Builder Checks | where the builder made a check of its own | each check only the builder makes, as [`§ A Check's Report § Kinds of Builder Check`](#kinds-of-builder-check) has it recorded |
| Delivery Records | `## Delivery Records`, a record section of Delivery Records | for an applied self-review, a pass proving the fixes aside | where the applied work delivers each goal, step Objective and Frame Outcome of the design, as [`§ A Check's Report § Delivery Record`](#delivery-record) has each recorded |
| Hand-back | `## Hand-back`, text | once the builder takes up a report a cold agent wrote | a fingerprint of each part the cold agent wrote and, for a research report, the content of each verifiable source area at take-up, as [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) has the builder take a report up |
| Script Output | `## Script Output`, text | where the report is a self-review's | the output of the design script's checks the self-review runs for its phase, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) gives them, and, over applied work, the digest of each unit its stamp takes in, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has them written, all written by `--stamp-settled-report` as the report is validated |
| Causes | `## Causes`, a record section of Causes | where the report's Ending is `its own settling` and the round is one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes`](/specs/methodology/design-workflow/design-refactor-refine.md#the-round-at-its-causes) settles at its causes and a finding it settles, its own or a handed-off judgment's settled with it, takes a mark | the round's causes, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose) has them stated |
| Settlement | `## Settlement` | once the report is validated | how the check ended, where the report owes the statement, the earlier reports read and the builder's reading at settling, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-the-earlier-reports) and [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Group`](/specs/methodology/design-workflow/design-refactor-refine.md#group) have them read before grouping, and how each finding was settled, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Propose`](/specs/methodology/design-workflow/design-refactor-refine.md#propose), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test), [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) and [`§ A Design Document § Changes After Approval`](#changes-after-approval) have it recorded |

**A report not in the form.** A report not in the form keeps the form it was written in, and a check reading the design's earlier reports reads one not in the form as holding no records.

### Who Writes Each Part

A report is written by more than one hand, each writing only its own parts, and no hand changes a record another wrote. Which hand writes each part of each kind of report:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kind of report, Part \
**Input Values:**
  - Kind of report: "a review's", "research", "another handed-off judgment's", "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage"

| Kind of report | Part | Written by |
|---|---|---|
| - | "Script Output" | the design script, as the report is validated |
| - | "Causes" | the builder |
| - | "Settlement" | the builder, but for its Validated field, which the design script writes as the report is validated |
| - | "Hand-back" | the design script, as the builder takes the report up |
| "a review's" | "Searches" | the cold reviewer, the builder adding its own after the reviewer's |
| "a review's" | not("Script Output", "Causes", "Settlement", "Hand-back", "Searches") | the cold agent |
| "research", "another handed-off judgment's" | not("Script Output", "Causes", "Settlement", "Hand-back") | the cold agent |
| "a Design, Refactor, Refine pass's", "a self-review's", "an audit's triage" | not("Script Output", "Causes", "Settlement", "Hand-back") | the builder |

The Reading's Design Version is written by the agent that read the design's header, with the rest of the Reading, never by the builder at settling nor by `--log-entry` as the entry is appended, since either can come after a set of steers has raised the version.

The design script checks each part while the hand that wrote it holds the report, as [`§ A Check's Report § Who Writes Each Part § Which Action Checks a Part`](#which-action-checks-a-part) has each part checked.

Once the builder takes a report up, no check reads a part its cold agent wrote against the design or the files again. The part stands as it was taken up, held only to the fingerprint the take-up wrote of it ([`§ A Check's Report § Script Checks [Name: cold-parts-kept]`](#script-checks-1)), which `--check-settled-report` and `--stamp-settled-report` confirm. A check of the builder's parts reads a cold agent's records for what they hold, as a Settlement names the Findings it settles, and holds those records to nothing. The builder changes files after the take-up, the design document while settling among them. A fix can write a searched phrase somewhere new, and a change to the design can remove a goal, a Frame Outcome or a step Objective a Finding names. So no later change refuses a part that was right as it was taken up, no taken-up report is left with the builder unable to be settled, and a report goes back to its cold agent only as [`§ A Check's Report § Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) returns one.

The research binding the design is still read together as a report is validated, the report of each entry [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) names. That reading is no check of a research report: it refuses no research report and returns none.

#### Which Action Checks a Part

Which action of the design script checks a part of a report turns on whose part it is. What it checks of a report is [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks)'s to say:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Written by \
**Input Values:**
  - Written by: "a cold agent", "the builder", "no one hand"

| Written by | Checked by |
|---|---|
| "a cold agent" | `--check-handed-back`, as the cold agent hands the report back, and `--take-up-report`, which runs that check again as the builder takes the report up |
| "the builder" | `--check-settled-report`, each time it is run, and `--stamp-settled-report`, which runs that check before it stamps |
| "no one hand" | each of those actions |

The part no one hand wrote is the order of a report's parts. In a report the builder writes alone, every other part is the builder's. In a report a cold agent wrote, the builder's parts are the Causes, the Settlement and, in a review's report, each Search the builder adds after the reviewer's. The two actions checking a cold agent's part each read it against the design and the files as they then stand: its form and its layout, the form of each value holding places, each key it cites, each part of the design a Finding names, each place its Reads hold and each cause it names for assessing an area again where the report holds Read Assessments, and each Search it recorded, read as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has a cold agent's Search read at each.

#### The Report's Workflow

The fact independent author? holds when a cold agent writes part of the report. It stays fixed through rechecks.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| being written | its first hand writes its parts: the cold agent of a review or of a judgment handed off, or the builder of a report it writes alone | true | false |
| handed back | the cold agent's check passed, and the builder has yet to take the report up | false | false |
| with the builder | the builder took the report up, and writes its parts | false | false |
| settled | the report's validation passed, and its stamp is current | false | false |
| unsuccessful | a completed pass proving fixes has a counted finding and a verified failure receipt, without approval | false | false |
| entered | the report's entry is appended | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| being written | handed back | `--check-handed-back` reports no problem | independent author? |
| being written | settled | `--stamp-settled-report` stamps the report | not(independent author?) |
| being written | unsuccessful | `--stamp-settled-report` records the unsuccessful pass | a pass proving fixes has a counted finding |
| unsuccessful | entered | `--log-entry` appends the unsuccessful pass | the failure receipt matches the report and inputs |
| handed back | with the builder | `--take-up-report` reports no problem | none |
| handed back | being written | `--take-up-report` reports a problem | none |
| with the builder | settled | `--stamp-settled-report` stamps the report | none |
| settled | being written | the report, or a file its stamp takes in, changes | not(independent author?) |
| settled | with the builder | the report, or a file its stamp takes in, changes | independent author? |
| settled | entered | `--log-entry` appends the report's entry | the report's stamp is current |
| with the builder | being written | the design script returns the report to its cold agent, clearing every part the builder and the take-up wrote | a part the cold agent wrote no longer matches the fingerprint the take-up wrote of it |

Each action checks the parts [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) gives it. `--check-handed-back` holds the cold agent's parts to everything the design script checks of them, and refuses any other part the report holds. `--take-up-report` runs that check again and, where it passes, writes the report's Hand-back part, a fingerprint of each part the cold agent wrote. `--check-settled-report` holds the builder's parts to everything the design script checks of them, a report the builder writes alone in every part. It confirms that each part the cold agent wrote still matches its fingerprint, the builder's own Searches after a review's Searches aside, and checks nothing else of such a part. `--stamp-settled-report` makes each check `--check-settled-report` makes and stamps the report where they pass, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has a report stamped.

A report goes back to its cold agent as [`§ A Check's Report § Who Writes Each Part § The Report's Workflow`](#the-reports-workflow) moves it, with what the check reports. So the builder never edits or strips a cold part. The builder takes a refusal of its report in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. A report refused for a fault in the builder's own parts stays with the builder, who leaves the cold parts and the settlement as they stand and puts the builder's own parts right. Where the agent in use cannot continue a report that goes back, its check is run again with the same brief. The cold agent puts the refused part right and hands the report back, and `--take-up-report` reads it as a report newly handed back, so a research share so returned binds once it is taken up again.

### The Reading and the Settlement

The Reading opens with the field Design Version: the version of the design the check read, from the design's header as the check began. It is left out at 0.1.0, its default. Where the report is a review's, the Reading then holds the field Reviewer Readings, a list of [`§ A Check's Report § Reviewer Reading`](#reviewer-reading) records, one for each reviewer. Where the report is any other check's, it holds the field Reads: the places the check read, or `none` where it read nothing. A research report follows Reads with Research Scope (`initial sweep` for every share of the first sweep or `focused research`) and Assignments. Copy the Research Scope from the brief. When a search-only assignment returns no matches, keep its Searches and omit Read Assessments. List each directly assigned Place and its Goals as given in the brief, or write `none` for a search-only assignment. Each Search records the goals it serves. For an initial sweep every assigned area is judged against every agreed goal. The Settlement holds these fields, in this order:
- Validated, the report's stamp, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has it written, held once the report is validated and written by the design script alone;
- Ending, held where the report owes the statement ([`§ A Check's Report § Ending Statement Owed`](#ending-statement-owed)), whether or not it holds a Finding: `its own settling`, or `decided` or `cut short`, a comma, and what ended it in words, as [`§ A Check's Report § Check Ending`](#check-ending) gives the ending; left out of a report written before the statement was owed;
- Earlier Reports, places, `none` where the round's phase holds no report before it; in a report of research handed off while a round is settled, that round's report among them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research name it;
- Settling Reads, places, the builder's reading at settling, held where the report is a review's, `none` where no Finding holds a mark;
- Settlements, a list of [`§ A Check's Report § Settlement`](#settlement) records, held where the report holds a Finding.

### A Report's Stamp

A report is validated by the design script's `--stamp-settled-report`, once the builder has settled it. The action makes every check `--check-settled-report` makes of the report. Where the report's entry is one at which the research binding the design is read together, it reads that research ([`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks)). For a self-review over applied work it runs the tests and the checks made with their run, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) has them run, and writes what they gave into the report's Script Output. It writes there too, before the stamp is taken, the digest of each unit of each file the stamp takes in, the first sixteen hexadecimal digits of the SHA-256 of the unit's text in UTF-8, a unit as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) has one, each the digest the unit had as the reading read it, so a later check names each unit changed since it was read. A unit the reading owed takes the digest the reading's assignment holds, so a fix the reading's own settling made is named. Any other unit takes its digest as it stands, unless it changed while the reading ran. Such a unit keeps the digest it had at the last stamp, or, for the apply's first self-review, at the last commit, and a unit new since then keeps none. Without version control, the first self-review has no commit to go back to, so each such unit takes its digest as it stands. The action holds the report's evidence to its units as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks) has it. Where nothing is reported, it writes the report's stamp into the Validated field of its Settlement, in the form [`§ A Stamp`](#a-stamp) gives, a part no cold agent writes, so taking a report up and stamping it leave each part a cold agent wrote as it was handed back. Where anything is reported, it writes no stamp, and it clears a stamp the report held.

The stamp covers the report's text with its own field left out. It includes the paths and contents of any further files under [`§ A Stamp`](#a-stamp). A change to the report, the selection of files or their contents requires validation again before append. The design script alone writes the stamp.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Review round?, Self-review?, Over applied work?

| Review round? | Self-review? | Over applied work? | Further files covered |
|---|---|---|---|
| true | - | - | the judgment reports selected under [`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round) |
| false | true | true | the durable files in the design's changes under [`§ A Design Document § Applying and Committing`](#applying-and-committing) |
| false | true | false | for the steps, the plan digest under [`§ Design Log Entry § Readiness for Review`](#readiness-for-review), taken from the preceding pass and checked against the live plan until append, then held by the self-review entry. For a proposal or an earlier entry without a digest, no further files or digest. The proposal’s Review Basis is recorded in the log |
| false | false | - | none |

`--check-settled-report` makes the same checks of the report, writes nothing and runs no test, so the builder may check its settling as often as it likes before it validates.

### Ending Statement Owed

Which kinds of report state, in their Settlement, how their check ended. A report stating none is read for whether it binds as [`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record) reads it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage", "a self-review", "a Design, Refactor, Refine pass"

| Check | Owes the statement? |
|---|---|
| "a review's round", "a research share", "another handed-off judgment", "the audit's triage" | true |
| "a self-review", "a Design, Refactor, Refine pass" | false |

### Check Ending

What a check's ending decides, for each kind of check owing the statement: how it ended, the change it makes, its Causes, whether it binds and where its findings, nits among them, go, each known as the check is settled. A judgment settled with a round takes its round's ending, as [`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round) has it settled. So another handed-off judgment in this table is one settled on its own. The user stops or continues each check at a set's close, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has the call made, and at the step back, where a check is also cut short, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has it. A design reassessment for a changed foundation cuts short every check of the design whose settling has not ended as the design is freed, one still running, one handed back and not yet taken up and one being settled alike, on no call of the user's: the builder stops each researcher and reviewer still working as it frees the design, and each such check binds nothing, its findings going nowhere.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Check, Ended by \
**Input Values:**
  - Check: "a review's round", "a research share", "another handed-off judgment", "the audit's triage"
  - Ended by: "its own settling", "a set ending the round, its settling continued", "the plan's approval", "a set's close, the check stopped", "the step back, the check stopped", "a run's length", "a design reassessment chosen at the step back", "a design reassessment for a changed foundation"

| Check | Ended by | Ending | Change made | Causes | Binds? | Findings go to |
|---|---|---|---|---|---|---|
| "a review's round" | "its own settling" | its own settling | its own | as the Causes part of [`§ A Check's Report`](#a-checks-report) has them | true | its own change |
| "a review's round" | "a set ending the round, its settling continued" | decided | none | none | true | the set's change |
| "a review's round" | "the plan's approval" | decided | none | none | true | the approved plan |
| "a research share", "another handed-off judgment", "the audit's triage" | "its own settling" | its own settling | none | none | true | its own settlement |
| - | "a set's close, the check stopped" | cut short | none | none | false | the set's change |
| - | "the step back, the check stopped" | cut short | none | none | false | what the user decides at the step back, or the set's change where a set of steers closes there instead |
| - | "a run's length" | cut short | none | none | false | what the user decides at the step back, or the set's change where a set of steers closes there instead |
| - | "a design reassessment chosen at the step back" | cut short | none | none | false | the diagnosis |
| - | "a design reassessment for a changed foundation" | cut short | none | none | false | nowhere |
| "a research share", "another handed-off judgment", "the audit's triage" | "a set ending the round, its settling continued", "the plan's approval" | no such ending | none | none | false | nowhere |

### A Value Holding Places

A field of a report holding places holds them as a list, one place to an item, each a citation, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) writes one, of a file, of a section within one or of a part a keyed instance holds, or, where the field holds one place, that citation alone. One place covers another where it is that place or holds it:
- a file covers each of its sections;
- a section covers each section beneath it;
- a part a keyed instance holds covers itself alone.

Each place is matched as it is cited.

A place names what its check read, so it resolves where its file, the section it names and the part it names exist in a version of the files that check could read: the files as they stand, as the last commit held them, or, for a Search's places, as the commit that Search names held them. A part a design document's keyed instance holds is not looked up: no earlier version of a working file is kept, so a design document is read for its sections, and not for a part one holds. A check before the apply that reads a step's Draft cites the Draft in the design document. A report cut short binds nothing ([`§ A Check's Report § Check Ending`](#check-ending)), so it is settled and its entry appended whatever its places name, a place it cites that any design has since removed among them.

### Over Applied Work, and a Phase's Record

A report lies over an apply where its entry stands after that `apply` entry and before the next `entered` entry, and over applied work where its entry stands after the design's last `apply` entry, with no `entered` entry after that. A report is of the design's current major version where the entry naming it holds that major version ([`§ A Design Document § The Design's Version`](#the-designs-version)). The reports a design is held to, for its findings, the lineage of its fixes, its phase's record and its runs, are its own reports of its current major version. Another design's reports never bind it, and neither a commit nor a steer unbinds one of its own. A line of fixes is read through every report of the current major version, so it runs on across a send-back and a later apply.

A report's findings bind the design while what it read stands, sorted by its answers to the questions:
- **Of the current major version?** Whether the report is of the design's current major version.
- **Cut short?** Whether the report's Settlement states its check was cut short, as [`§ A Check's Report § The Reading and the Settlement`](#the-reading-and-the-settlement) has the statement made; for a report owing no statement, or written before the statement, whether a `reassessment` or `steer` entry's Cuts Short names its entry ([`§ Design Log Entry`](#design-log-entry)).
- **Over an apply?** Whether the report lies over an apply.
- **Replaced by a later apply?** Whether a `post-apply-review` entry stands after an `apply` entry later than the one it lies over, the next apply's writing having replaced what it read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Of the current major version?, Cut short?, Over an apply?, Replaced by a later apply?

| Of the current major version? | Cut short? | Over an apply? | Replaced by a later apply? | Binds the Design |
|---|---|---|---|---|
| false | - | - | - | false |
| true | true | - | - | false |
| true | false | true | true | false |
| true | false | true | false | true |
| true | false | false | - | true |

So a design reassessment unbinds every report before it, since it starts a major version and the design it read is made afresh. A check cut short binds nothing, kept as history, and a set's rebuild hands its brief again where it needs the check. A report no longer binding the design stays in the design's folder as the record of how the design came to be while the design is worked, read as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading the Earlier Reports`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-the-earlier-reports) has it read. Once the design is archived its folder is gone, and its log still names its reports and diagnoses as the history of how it came to be, which nothing reads.

A phase's record is the reports binding the design whose entries stand in the phase, those of its review entries and of each `handed-off-judgment` entry among them, so the Misses of the phase are those its record holds. An adversarial review's phase starts after the design's last `design-reassessment` entry, or its last `entered` entry whose Reason is a send-back's, `sent back`, `sent back for a dependency` or `sent back to the step back`, whichever stands later, or at the log's start, and a post-apply review's after the design's last `apply` entry. So a report over an apply the design was sent back from joins the record of no phase after the send-back. The builder's self-review before the plan's next approval reads it for the findings it carries, as [`§ A Check's Report § Kinds of Builder Check`](#kinds-of-builder-check) has a carried finding checked. The runs are not bounded by a phase: an adversarial round counts in them across a send-back, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a run set back only by a round finding no flaw of its kind or by the step back. A self-review follows a round's change where the last review entry of its phase before it, after the design's last `self-review` entry, names a report holding a Proposed Change.

### A Judgment Settled with a Round

At first settlement a round takes the nonresearch judgments whose reports identify this design and judgment and whose keys no earlier judgment entry or review's Settled Judgments has recorded. A research judgment settles on its own when the builder takes in its Read Assessments. A judgment handed off after the last round also settles on its own ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § After the Last Round`](/specs/methodology/design-workflow/design-refactor-refine.md#after-the-last-round)). The log records each judgment's entry when [`§ Design Log Entry`](#design-log-entry) requires it.

Rechecking an entered round reads the keys on its entry, each naming a distinct report eligible at the time of that round. An entry of the earlier form supplies no recorded keys. A primary Changed Place must name findings its change settles. Where ownership was unrecorded, a key outside the round's own Findings cannot by itself establish that the change failed this check.

Where the round holds Causes, each marked Settlement of a judgment it owns cites its Cause by the round's report and the Cause's key. A judgment settled with a round that holds no Causes omits the Cause citation.

### What the Design Script Checks

The design script checks of a report what it works out from the files, and nothing of what a record must cover beyond it. An item this section lists that names its own moment is asked then. Every other item is asked of a part only while the hand that wrote the part holds the report, at the moments [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) gives: of a cold agent's part as its report is handed back and as it is taken up, and of the builder's parts at each check of the settled report. Of every report:
- it holds the form [`§ A Check's Report`](#a-checks-report) gives and the layout [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) and [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) give;
- each key it cites names a record a report of the design's current major version holds, or one the report's own Earlier Reports names, as [`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record) has a design's reports bind it, each Lands On, a Finding's as it is handed back and a Settlement's as it is settled, naming a Cause or a Settlement;
- each Finding is settled by exactly one Settlement;
- each Settlement's Carried By, but `none`, names a step the design holds;
- each Finding whose Verdict is a mark names in its Affected Goals, Affected Frame Outcomes or Affected Step Objectives what it bears on, each Name resolved as [`§ A Check's Report § Finding`](#finding) requires, or cites in its Broken Rules the rules it breaks;
- each Search read as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has one read.

For the goal and frame evidence [`§ A Check's Report § Evidence Owed for Goals`](#evidence-owed-for-goals) requires, the checker compares each available set with the review's Names and complete Descriptions. The current design supplies a set when it belongs to the same major version and no later change to that set intervened. A change of Scope, Approach or Frame Outcomes affects the frame comparison. A change of goals can rebuild their frame, so it affects both. A review that can establish only its author's account says so for that set.

In a full review each judged item has a distinct Name, wording, the answers its record requires and a reason. A failed answer names a design flaw upheld by the reviewer for the same item. For a frame part the finding's evidence identifies that part by its keyed citation in the reviewed design. For a goal the finding names it in Affected Goals. A structural stop requires a marked finding identifying a structural rule, affected step Objective or Frame Outcome. Whether the evidence supports an answer, including whether a reason actually weighs an alternative, takes a reader.

The cold reviewer's evidence is checked at hand-back and take-up and then preserved as [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) requires. The builder's self-review is checked before entry. Entered reports retain the judgments and comparison basis their form required when entered. Absence of evidence in an older form establishes no directional judgment of the frame.

Of a report holding Read Assessments:
- each place its Reads holds lying within the Area of one of its Read Assessments, as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has one place cover another, so each report is held to the places it was given to read;
- each Goal Verdict replacing an eligible verdict for the same exact Area and goal holding its Assessed Again For, naming a cause that postdates the previous verdict for that pair. A cause counts against an earlier report only where that report could not have weighed it. A set counts where its `steer` entry stands after the earlier report's entry, or its version is past the version the earlier report read. A finding counts where it is a finding of a report the earlier report's Earlier Reports does not name. The finding is read from the report it names: one a check's entry of the design's current major version names, or one standing in the design's folder that no entry names yet, the round being settled, whose report stands handed back while its entry waits.

Of the research binding the design, the union of the research reports binding it, as [`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record) has a report bind: each place that a Search of one of them giving every place gives, and each place that a Search of one of them of the Kind "meaning" holds, read as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has a Search read where the research is read together, covered by an effective verdict for each goal the Search serves. Another share can supply any of those verdicts. Assess each remaining goal at the place. The union is read where the binding research is read together:
- as the report of the builder's first check after research is taken in is validated, other than a handed-off judgment's, so a gap is found before a round reads the frame;
- in the validation review of a design not yet approved, over the research reports it reads;
- for research taken in after the plan's last approval, as the report of the round whose settling took that research in is validated.

The validation review reads the union only of a design not yet approved. The frame is frozen at the plan's approval, and once the design applies the files hold its apply's own writing, which a Search run then would give as places no research assessed. So research taken in at the apply is held as the report of the round taking it in is validated, and by no validation review.

Of that union too, each goal the design holds is searched over the sweep's bound by terms, and asked over it by meaning, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has each goal searched ([`§ A Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]`](#script-checks-1)). The bound is the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives. The design script takes the user's choice to research the application as made where a canon design's Impact on the Application Specs cites a steer of its Steering Decisions whose Changes holds `application research`, the choice recorded as [`§ Steering Decision`](#steering-decision) has it and cited as [`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds) has it. A Search counts toward a goal where its Goals name the goal, its Kind is "meaning" or "terms", and its Target is "current-operative-files", or "committed-operative-files" with no Commit. A Target logged under an earlier name is read as [`§ A Check's Report § Search`](#search) gives that name, and its Search counts as a Search of the target it is read as. The Searches of each of those Kinds counting toward a goal are narrowed to paths that together leave no file of the bound out, a Search narrowed to none asked over every file. A Search by terms gives every place, so the files it was asked over are the files it searched. A Search by meaning gives a part of a ranking, so it counts as searching only the files its Places hold, however few: it is asked over every file of the bound so that each is ranked, and the goal's Searches by terms search every such file. A Search of the fixture files, a Search of the working files, a Search holding a Commit, a Search of any other Kind and a Search logged before a Search held a Kind count toward no goal. The check runs no Search. It reads the paths each was narrowed to against the operative files the last commit holds, or against those standing where the project is under no version control. So a file an apply has written and not committed is asked of none of them. It reads those files as the scope names them at the check, whenever a Search was logged. So a design in flight whose Searches were narrowed by path is asked for Searches of each file of its bound the scope has gained since. The check is made as the report of each of those entries is validated, and in the validation review of a design not yet approved. A design approved before it takes research in is asked only as a report after that research is validated, and then for every goal.

Of a self-review:
- the Traces owed under [`§ A Check's Report § What the Design Script Checks § Trace Obligations at Review Time`](#trace-obligations-at-review-time);
- each Builder Check required of it, as [`§ A Check's Report § Kinds of Builder Check`](#kinds-of-builder-check) gives it, its Places Checked covering each item it is required for;
- among them, a `problem re-evaluation` in a major version's first self-review alone: the one whose entry no `self-review` entry stands before since the `design-reassessment` entry starting that major version ([`§ A Design Document § The Design's Version`](#the-designs-version)), or since the log's start in a design's first. Its Places Checked cover each citation holding a path that the design's Problem holds as the report is validated. A self-review appended to a major version whose first self-review the log already holds owes none;
- for one following a round's change, its Reads covering each place a Miss of the phase names;
- over applied work, a pass proving the fixes aside, a Delivery Record naming a place for each goal, step Objective and Frame Outcome, as [`§ A Check's Report § Delivery Record`](#delivery-record) has each recorded;
- its Script Output, written by `--stamp-settled-report`;
- over applied work, its inventory and evidence checked against the assigned units before testing, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks) has it;
- over applied work, after semantic checks pass, the design script verifying results for each affected case and writing the outcome into Script Output ([`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]`](/specs/methodology/skills/authoring-a-skill.md#script-checks)).

Of a round's settlement:
- its Earlier Reports listing each report of the phase's record before the round;
- its Settling Reads, or the Area of a Read Assessment in the report of a handed-off judgment the design's log names, covering each place the Evidence of a Finding whose Verdict is a mark names;
- each Cause settling a flaw holding its Misses;
- each Cause settling a flaw holding its Proposed Change, unless the round is a post-apply round and a Settlement naming the Cause gives Lies In the design plan or handed on;
- a Cause continuing an earlier one holding its Outcome;
- a Proposed Change that is a tactical fix citing a Search, its own Places covering each place the Searches [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) requires of a tactical fix found.

Of each Settlement, its two indicators:
- what requires its findings: its Justifying Goals and its Justifying Rules held as its Required By names them, each goal one the design holds, and, at whatever order it stands, its User Decision `approved under its goal` only where its Required By names the goals, the fix made under a goal its Justifying Goals name, and `fix approved` only where its Required By names none, so each fix approved as it is settled records whether a goal of the design requires it;
- whose authority their fix is, held only where its Verdict is other than dropped, since a finding The Test drops has no fix: its User Decision held where its Fix Authority is the user's, and its Fix Authority the user's where the report or its entry shows [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) giving the user the call, which it shows where:
  - the report is the builder's triage of an audit, its entry's kind `audit-triaged` or a historical audit triage kind under [`§ Design Log Entry`](#design-log-entry);
  - its Verdict is a design flaw, a review observation, set aside or not caused;
  - the Verdict of a finding it settles is a review observation, set aside or not caused, or is a design flaw for which its Confirmed By names no research report confirming another verdict;
  - its Lies In, or the Lies In of a finding it settles, is the plan or handed on;
  - its Order is tertiary, or a change settling its findings reaches a tertiary place;
  - such a change is made, its Places or its Cause's Proposed Change recording it, and its Required By is nothing.

Of each Settlement and each Changed Place, the order its lineage gives:
- a Settlement's Order as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage § A Finding's Order`](/specs/methodology/design-workflow/design-refactor-refine.md#a-findings-order) gives it, worked out from its own Lands On and from the Lands On of each finding it settles, taking the deeper. The fix a Lands On names is a Cause's Proposed Change or a Settlement's Places, and that fix's order is the shallowest Order among the Settlements naming its Cause, or the Order of the Settlement holding its Places. The order is read from the lineage alone, so no decision settling a fix up the line starts it again;
- a Changed Place's Order primary where it holds Settles, each Finding one its change settles, secondary where it Follows a primary place of its own change, and tertiary where it Follows a secondary one.

Of each Settlement:
- each departure from a finding it settles, in Verdict, in Lies In or in Lands On, holding its Departure Reason, a verdict its Confirmed By's research confirmed being no departure;
- where it settles a finding its writer marked a design flaw as another verdict on the builder's authority, dropped or with its Fix Authority the builder's, its Confirmed By naming a research report a `handed-off-judgment` entry of the design's log names.

A report whose entry the log holds is read under the field names it was written with, its Weighs Again as its Lands On, and a Search holding a Pattern as it was read before the record held a Kind: the design script runs that expression by its own reading, `^` and `$` matching where a file's text starts and ends, over the ground such a Search had then: the operative files of each scope a design may declare whose readers read a file or directory its design's steps' What names, a file outside the scope read as `other`'s, the scopes being those [`§ A Design Document § The Scope a Design Declares`](#the-scope-a-design-declares) lets a design declare, a canon design's own Scope among them whatever its steps' What names, the code where `application-specs` is among the scopes, and, where `canon-specs` is among them, the files of each sub-scope the `Search Sub-scopes` field of its design frame's Scope names, a field a canon design's frame held under an earlier rule of the sweep, read for this ground alone, the design document with them but for a Search in a report of research. A fixture file is read only where a reader names the fixture files ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)), so that ground holds none. A frame's Scope reading `Not yet stated.` with that field alone after it is read as not yet stated. Where a Search it holds has no Snapshot, none is asked of it, and one holding no Goals outside a report of research is asked for none. Where none of its Settlements holds a field, nothing that field is checked for is refused in it. So where none holds an Order, each earlier change it records is read as primary. Where none holds a Required By, neither indicator is refused, where none holds a Departure Reason, no departure is, and where none holds a Confirmed By, no confirmation is asked.

**What no check decides.** When a place was read; which facts' homes a pass or a self-review sought, or whether a search was the one a fact needed; whether a finding lands on the change its lineage names; what a Builder Check found; which findings in text the rework replaces a send-back carries; whether a Settlement's account of what became of its findings is true; whether the goals and rules a Settlement names justify its findings as its Assessment says, or a fix it records was made; whether a fix needs a call of the user's that no field of the report shows; whether a change settles less than a finding's Possible Fix reaches; whether a place states or reads the decision it aligns with; whether a finding bears on the parts it names, or a Read Assessment's Impact is right; and whether a cause or a verdict is right. Each is a judgment, checked for its presence and the keys it cites alone, and the next review's and the user's to read.

#### Trace Obligations at Review Time

The check asks which evidence establishes one mechanism or one path for this self-review. It asks separately for each, so evidence for one remains usable when evidence for another is missing.

**Entered?** The design log holds this self-review's entry.

**Established at review?** Independent evidence from this review identifies the mechanism or path it owed. A later heading or a later path set by itself supplies no such evidence.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Entered?, Established at review?

| Entered? | Established at review? | Basis for checking the obligation |
|---|---|---|
| false | - | the mechanisms and paths selected for the current review by its phase |
| true | true | the mechanism or path established at the time of this review |
| true | false | no missing-trace or missing-path finding for this obligation |

A proposal reading selects no step mechanisms. For a step reading, the steps' What selects the Decision Tables and State Machines. Each selected mechanism takes the Outcome its Trace requires. Over applied work the changed sections select those constructs, with each row or transition identified by its cells. A pass proving fixes narrows that selection to its Reads.

Without a baseline commit, the file scope comes from [`§ A Design Document § Applying and Committing`](#applying-and-committing). A construct-choice judgment can identify a changed mechanism within that scope. Where the mechanism's text is available, its rows or transitions supply the current paths. The selection is partial because the changed lines are unknown.

Validation records the selection used by the check at the start of the report's own Script Output. It identifies the review, its phase, the constructs at their headings and the paths owed. A complete empty selection establishes that the review owed none. A partial empty selection leaves the obligations unknown. The stamp covers that output under [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp).

On recheck that selection supplies the expected mechanisms and paths independently of the builder's Traces. A malformed selection is reported. Where the earlier form lacks the selection, its applied construct-choice Builder Checks can establish individual mechanisms. An affirmative result identifying the construct at each cited section establishes those mechanisms within the review's scope. A result that names two tables and gives no row identities establishes neither table's paths. An ambiguous assignment stays open. A quoted result from another report supplies no evidence for this one.

#### Reading a Search

Check a Search with its own report at the moments [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) gives. Separately check evidence when reading the research binding the design together. In the table, a check of a cold report after take-up concerns the original report alone. A search by meaning gives a ranked window. Other kinds give every place.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Read, Its Kind Gives \
**Input Values:**
  - Read: "builder checking own report", "other cold report at hand-back or take-up", "research at hand-back or take-up", "cold report after take-up", "navigation when reading research together", "evidence when reading research together"
  - Its Kind Gives: "every place", "a part of a ranking"

| Read | Its Kind Gives | The Search is run | Held to |
|---|---|---|---|
| "builder checking own report" | "every place" | as asked | Places cover each result |
| "builder checking own report" | "a part of a ranking" | not run | record form |
| "other cold report at hand-back or take-up" | "every place" | as asked | Places cover each result |
| "other cold report at hand-back or take-up" | "a part of a ranking" | not run | record form |
| "research at hand-back or take-up" | "every place" | as asked | verify the request and its complete result, including an empty result |
| "research at hand-back or take-up" | "a part of a ranking" | as asked with the Requested Window | verify the positions and ordered Places, including a short or empty result |
| "cold report after take-up" | - | not run | original fingerprint under [`§ A Check's Report § Script Checks [Name: cold-parts-kept]`](#script-checks-1) |
| "navigation when reading research together" | - | not run | no evidence or coverage credit |
| "evidence when reading research together" | - | reuse a verified current result or repeat the original request | coverage for each current match and continuing support for each dependent answer |

Run a terms search with its recorded Exact. Keep Query, Target, Commit and path limits. Run a ranked request with the original start and count even if it previously gave fewer places. A verified equivalent result can serve a run only when the request and all inputs still agree, including the index and ranking behavior across targets. A Snapshot alone proves neither the request nor that agreement. Never widen a request or infer its size from returned places.

A run reads the files the Search's Target asks of, the Target [`§ A Check's Report § Search`](#search) has a search made in a design's work ask. A Target logged under an earlier name is read as the table of earlier names in [`§ A Check's Report § Search`](#search) gives it. Its Search is then run and held as every Search of that target is, over the files the target reads as they stand at the run, so it reaches each file the scope has gained since it was logged. A Search naming "current-operative-files" or "current-fixture-files" is run over the files the design works from as every reading of the files as they stand is made: as they stand, the design's work in flight among them once it applies, and at the last commit wherever [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) has such a reading take it. A Search naming "committed-operative-files" or "committed-fixture-files" and holding no Commit is run over the last commit as it stands at the run, whatever state the design is in. While a design applies, that commit holds the files before the design's work. One holding a Commit is run over that commit, always. No run of a Search of a commit's files gives a design's own uncommitted writing, whenever it is run: that writing is found by the searches each later check makes afresh. No check refuses a Search for the Target it names, the design script reading nothing that shows a design's own changes are kept, so a Search of the files as they stand made while a design's uncommitted changes are kept is read as any Search of that Target is. The working files a Search names are read as they stand.

At hand-back and take-up reject an invalid request, a refused run or a result that no longer agrees. A term or passage must yield a word, a citation must resolve and each path must hold a target file. Each research share reports its own results even when another share provides judgments. Keep the original verified facts for each answer at take-up. A navigation lookup must be reproducible but requires no verdicts.

When reading research together, include working-file evidence within its recorded bounds. Check the search facts each answer relied on independently of whether its current matches have coverage. A missing request, uncertain input or failed replay leaves a gap. A lost match removes that discovery route alone. Check current shares alongside the linked earlier shares before rejecting support. A new match may already have a supported judgment. Even a share with an empty result and no verdicts retains its replay obligation. Preserve the original report and resolve only gaps in current work. Read historical forms under their own rules. Where a legacy request lacks proof for reuse, obtain current evidence without changing an approved record.

At approval the script saves the verified results by original report and search key in the design's temporary folder under `research/{version}.json`. The validation stamp covers those results. Inspection after approval uses them to recover the routes that stood at approval. A missing or changed original leaves a gap. Rebuilding a derived inspection view never substitutes the original hits or a search of the applied files for those results.

Outside research a ranked result is held to its form alone. No ranked window establishes exhaustive coverage. A tactical fix cannot use a search by meaning.

A tactical fix's Search reads the files of Spec of Record's scope its defect can stand in. In a report over applied work its Target is "current-operative-files" and it is narrowed to no path, so its run reads every operative file. Where a step's What names a fixture file or a directory holding one, a Search asking the same of "current-fixture-files", narrowed to no path, stands beside it in the report's Searches. The fix's Places cover each place those Searches found, so a defect standing in a fixture file is fixed at every place it stands. A file within the steps' bound ([`§ A Design Document § Applying and Committing`](#applying-and-committing)) outside the scope is read by no Search, and the builder reads it for the defect itself. In any other report, where a round's fix changes the design document alone, its Target is "working-files" and its Narrowed To names the design document. A tactical fix naming a Search of any other Target is refused.

A Search giving every place, in a report other than research's, is held at each run to the files as the run then reads them, whatever Snapshot it holds: a place it gives outside its Places refuses the report, until the search is made again and recorded. One the search refuses refuses the report too, and one that asks nothing gives no place and is held as any. The run holds the record, and nothing of whether a fix reached the places the record lists.

Once its report is taken up, a Search a cold agent recorded is run by no check of that report. The files go on changing after the take-up, by the builder's fixes among others, and a run made then would read words the cold agent's search never met. So no check refuses the report, or returns it to its cold agent, for what such a run would give. A research's Search is still run where the research binding the design is read together, and that reading is no check of the report holding it: it refuses that report for nothing, and returns none.

A Search in a report other than research's is read with its own report and never after: a cold agent's up to the take-up, and the builder's own until its report's entry is appended. So no later cycle runs it. A search narrowed to some paths cannot show it found every place outside them.

### Reviewer Reading

What one reviewer of a review read, its records in a review's report's Reading, each written by its reviewer:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Reviewer Readings \
**Reference Key:** Reviewer

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Reviewer | true | true | | text | its key, the name of the reviewer's file |
| Collecting Reads | false | true | | text | the places it read collecting its findings, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, `none` where it read none |
| Earlier Reports | false | true | | text | the earlier reports it read between its passes, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, `none` where it read none |
| Weighing Reads | false | true | | text | the places it read weighing its findings, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, `none` where it read none |

### Evidence Owed for Goals

An entered report retains its original evidence. For new reports the stage is the decision under review when the check began, even if the design changes while the report is outstanding. Both the builder and the independent reviewer give the evidence below. Only a reading of steps can stop at the structure under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review). The findings at that stop identify the failed checks and the affected Objectives or outcomes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Review of, Stopped at the structure? \
**Input Values:**
  - Review of: "proposal", "steps", "other"

| Review of | Stopped at the structure? | Evidence owed |
|---|---|---|
| "proposal" | - | both comparisons and judgments of every goal and frame part against the problem, directions and research. A structural stop is invalid |
| "steps" | true | Stopped At holding `the structure` and the findings explaining the stop |
| "steps" | false | both comparisons and judgments showing how the steps together meet each goal and frame part, identifying gaps and excess commitments |
| "other" | - | no judgments of goals or frame and no comparison or structural stop |

### Goal Judgment

A full review states its comparison basis for goals and for frame parts separately. Goal Comparison holds `compared with reviewed goals` when the reviewed set of goals can be verified. Frame Comparison holds `compared with reviewed frame` when the reviewed set of frame parts can be verified. Each otherwise holds `reviewer's account only`. [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) determines which comparison is available. Each answer is `met` or the key of a design flaw the reviewer upheld on that item and question in this report. A single finding may establish more than one failure.

For a directional judgment the reviewer gives a reason tied to the wording read in this version. For wording that restricts the means, weigh an alternative that relaxes the restriction. Identify the result or constraint that the user would lose, or acknowledge that the alternative delivers both and the wording excludes it. For wording that leaves the means to the steps, show how another means would fit. An earlier pass alone gives no reason to pass again. One worked alternative may support several judgments when each explains its bearing on the part it judges. Where a finding supplies the explanation, the reason can refer to that finding. The review distinguishes the user's own requirement from a route originally offered by the builder as [`§ Steering Decision § A Steer's Type`](#a-steers-type) provides.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Judgments \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the Name of the goal judged |
| Wording | false | true | | text | the full Description the reviewer judged |
| Outcome Only | false | true | | text | the answer to [`§ Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](#semantic-checks-3) |
| Genuine Change | false | true | | text | the answer to [`§ Design Goal § Semantic Checks [Name: goal-states-a-change]`](#semantic-checks-3) |
| Reason | false | true | | text | the reason for the Outcome Only answer |

### Frame Judgment

A Frame Judgment is the reviewer's judgment of one Scope case, Approach principle or Frame Outcome in the version read. The part's Name identifies it across the three kinds. The reason is read as [`§ A Check's Report § Goal Judgment`](#goal-judgment) has a directional judgment explained. A failed judgment identifies the part in its finding's evidence and relates the failure to the goal the part serves.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Frame Judgments \
**Reference Key:** Part

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Part | true | true | | text | the Name of the case, principle or Frame Outcome judged |
| Wording | false | true | | text | the full Description as reviewed |
| Direction | false | true | | text | the directional judgment's answer |
| Reason | false | true | | text | the reason for that answer |

### Finding

A finding a check reports, of any verdict, its records in a report's Findings. A Finding may hold a mark as its Verdict and be anchored in the design plan. Such a Finding names the parts of the design plan it bears on in its Affected Goals, its Affected Frame Outcomes and its Affected Step Objectives. Each Name resolves in the version its report read, a goal or step Objective as [`§ Design Goal § Name Binding`](#name-binding) specifies. For a goal judgment, the Finding refers to the goal as it stood in the version reviewed. When the earlier frame is known only from the reviewer's account, a failed Frame Judgment and the Finding's keyed evidence together identify the affected Frame Outcome in that version. Where the original goal set is unavailable, the Goal Judgment that cites the Finding supplies the goal's Name and wording, as [`§ A Check's Report § Goal Judgment`](#goal-judgment) has the comparison disclosed. A Finding showing the work's breach cites each rule the work breaks in its Broken Rules, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) sorts a finding. A Finding names no steer. A review judges the design, so a finding pressing on a steer names the part of the design carrying the steer's choice. At settling, the builder takes the finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It then finds the steers behind the parts the finding names ([`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer)). A triage's Finding may stand for the audit rows one decision settles, and is counted once:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Findings \
**Reference Key:** Finding

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Finding | true | true | | text | its key, its reviewer's file's name before it |
| Verdict | false | true | | [`§ A Check's Report § Verdicts`](#verdicts) | its writer's word on it |
| Decision | false | where its Verdict is a mark | | text | the decision of the design it touches, in its writer's words |
| Affected Goals | false | false | none | text | the goals of the design it bears on, a list, one goal's Name to an item, as [`§ Design Goal`](#design-goal) has a field name a goal |
| Affected Frame Outcomes | false | false | none | text | the Frame Outcomes of the design it bears on, a list, one Frame Outcome's Name to an item, as [`§ Design Goal`](#design-goal) has a field name one |
| Affected Step Objectives | false | false | none | text | the step Objectives of the design it bears on, a list, one step Objective's Name to an item, as [`§ Design Goal`](#design-goal) has a field name one |
| Broken Rules | false | false | none | text | the rules of the canon the work's breach it shows breaks, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Description | false | true | | text | the finding, or the observation |
| Evidence | false | where its Verdict is not a review observation | | a list of [`§ A Check's Report § Report Evidence`](#report-evidence) | its evidence |
| Rationale | false | true | | text | what goes wrong in the work if it is left, or why it was dropped, set aside, set apart or found not caused |
| Possible Fix | false | where its Verdict is a mark | | [`§ A Check's Report § Possible Fix`](#possible-fix) | its possible fix, in the form [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives it |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`§ A Check's Report § Where a Finding Lies`](#where-a-finding-lies) | where it lies, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Lands On | false | false | none | text | the earlier change of the design's current major version it lands on, as its writer traces it, cited as [`§ A Check's Report § Settlement`](#settlement) has a Lands On cite one |

### Report Evidence

A piece of a finding's evidence, its records in a Finding's Evidence:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Report Evidence Items \
**Reference Key:** Description

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Description | true | true | | text | the evidence, the words quoted among it |
| Places | false | true | | text | the places it is drawn from, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |

### Possible Fix

A finding's possible fix, in one of the two forms [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Weighing a Review's Findings`](/specs/methodology/design-workflow/design-refactor-refine.md#weighing-a-reviews-findings) gives, its record in a Finding's Possible Fix:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Possible Fixes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`§ A Check's Report § Kinds of Fix`](#kinds-of-fix) | its form |
| Fix | false | where its Kind is tactical fix | | text | the tactical fix |
| Delivers | false | where its Kind is design fix or step fix | | text | what the fix of its Finding's Decision must deliver |

### Search

A search the builder or a reviewer ran for its own check, or a cold agent ran doing research, its records in a report's Searches:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Searches \
**Reference Key:** Search

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Search | true | true | | text | its key, its reviewer's file's name before it where a reviewer ran it |
| For | false | true | | text | the fact whose home it sought, the defect whose every place it found, or what the research it serves sought: a rule's reach, the frame's sweep or what restates a change |
| Navigation | false | false | false | "true", "false" | true only for a lookup used solely to locate text during research |
| Goals | false | true | | text | a list, each item the Name of a design goal ([`§ Design Goal`](#design-goal)) the search serves, so a change at the goals finds the searches it reaches; or `none` alone, where Navigation is true or the Search was made for a check, a finding or a defect naming no goal of the design |
| Kind | false | true | | "citers", "cited sections", "lines", "terms", "code structure", "meaning", "pattern" | the kind of search made, a Kind of a search's result, whose form [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) states |
| Query | false | true | | text | what was asked, as it was given the search: a citation, a term, a structure with its name, a passage, or, where the Kind is "pattern", a regular expression |
| Exact | false | false | false | "true", "false" | of a Search of the Kind "terms", whether the search was asked for exact, as its result states it, so a run of the Search asks the same, each kind of search asking as [`§ A Check's Report § Search § Who Asks for Exact`](#who-asks-for-exact) has it |
| Target | false | false | "current-operative-files" | "current-operative-files", "committed-operative-files", "current-fixture-files", "committed-fixture-files", "working-files" | the target the search was run with, one target to a Search, which a run of the Search reads; a Search logged under an earlier name of a target holds that name, read as the table of earlier names beside this type gives it and measured against the files that target reads as they then stand |
| Commit | false | false | none | text | the Commit the search's result holds, which a result holds only where its asker named a commit to the search, by its full name; a run of the Search reads that commit, and the last commit as it stands at the run where a Search of "committed-operative-files" or of "committed-fixture-files" holds none |
| Narrowed To | false | where the Target is "working-files" | | text | a list, the paths the search was narrowed to, which a search of the working files always names; a Search a tactical fix names holds no path of the operative files or of the fixture files |
| Requested Window | false | for a research search by meaning | | text | the requested first position and maximum count, both positive integers, written as `start 1 count 40` even for an empty result |
| Ranking Part | false | where the Kind is "meaning" | | text | the part of the ranking read, by the numbers its places hold in the ranking, as `1 to 40`; `none` where the ranking held no place there, the Places then `none` |
| Snapshot | false | true | | text | the snapshot code the search's result carried, in the form a search's result writes one, which [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) states, standing for the files of its Target as the search was made, so Searches holding one code were made against the same files |
| Places | false | true | | text | the places the search gave, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, `none` where it gave none; where the Kind is "meaning", no more places than its Ranking Part spans |

The Required column is asked of a Search written in this form. A Search of a report logged before the form stood is read under the field names it was written with, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has a logged report read, so nothing the column requires is asked of it.

A Search logged before a target took its present name holds the name it was logged with, read as the target this table gives:

**Reference Key:** Earlier Name \
**Required:** Read As

| Earlier Name | Read As |
|---|---|
| "current-durable-files" | "current-operative-files" |
| "committed-durable-files" | "committed-operative-files" |

The design script reads the earlier names from this table, so no code holds one.

A search made in a design's work asks a target of the files as they stand, "current-operative-files" or "current-fixture-files", for the files the design works from. It asks a target of a commit's files, "committed-operative-files" or "committed-fixture-files", for the files before a design's work, naming a commit only to ask of that one commit. A search naming no target reads the operative files, and the fixture files are read only by a search asking for them, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) has a fixture file read. While a design's uncommitted changes are kept, as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) has a send-back keep them, each search of the operative files or of the fixture files made for that design asks the target of a commit's files and names no commit, since the files as they stand then hold an apply's unfinished writing. A Search's Target is the target its search was run with, and its Commit the one its asker named. Which target is asked rests with whoever makes the search: no check holds a recorder to it, as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has it.

Each Search names in its Goals the goals of the design it serves, each the Name of a goal the design holds: the goals the research it serves was made for, or the goals of the part of the design its check or its tactical fix bears on. A Search serving no goal of the design holds `none` alone, and only these may: a research lookup with Navigation true, a reviewer's Search, its key opening with its Reviewer Reading's key and a hyphen, made for a check or a finding that rests on a rule alone; a Search in the report of an audit's triage, made for a defect the design did not cause; and a Search a tactical fix's Proposed Change names, where each Finding its Cause settles names no goal in its Affected Goals. Whether a reviewer's or a triage's Search serves no goal rests on its recorder's word. A Search holding `none` counts toward no goal's Searches. In research, Navigation is true exactly when Goals holds `none`. A lookup supporting a conclusion or a coverage claim must instead name its goals and account for its matches. The requested window controls replay. The returned positions must lie within it.

#### Who Asks for Exact

Whether a search by terms asks for exact is decided by its purpose, as this table has each kind of search ask:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Search \
**Annotations:** Why \
**Input Values:**
  - Search: "research's", "the builder's, a reviewer's or another cold agent's own, for its check", "a reader's search by wording for replaced wording", "a round's tactical fix's", "a tactical fix's made outside a round's Causes", "`--check-retired-wording`", "`--show-reach`"

| Search | Asks for exact | Why |
|---|---|---|
| "research's" | false | research asks where the files say something, a sentence with words between can say it, and a place research leaves out is an area no one assessed |
| "the builder's, a reviewer's or another cold agent's own, for its check" | false | it looks for where a fact already stands, to find its home or a second statement of it, so it needs every way the fact is worded |
| "a reader's search by wording for replaced wording" | false | it looks for each passage still stating the old fact, and a passage holding the phrase's words apart can still state it |
| "a round's tactical fix's" | true | the fix starts from a known defect in wording, and its Searches prove it reached every place the defect's exact wording stands. A sentence holding the words apart is other wording that may still use the term, as "the operative and fixture files" uses "operative files". The builder reads such a use for the defect itself, and the Searches hold only the exact wording |
| "a tactical fix's made outside a round's Causes" | false | the fix names no Search and no check holds it to one, so a search the builder makes for it is its own, finding every place the wording stands, together and apart; the builder fixes each place the exact wording stands and reads each place marked words apart for the defect itself |
| "`--check-retired-wording`" | true | asked in the design script's code, it proves a retired phrase's exact wording no longer stands; words standing apart are other wording, which a reader's search by wording reads for the old fact |
| "`--show-reach`" | true | asked in the design script's code, it lists the lines a change must rewrite because they hold the exact wording of the phrase it retires; a line holding the words apart is other wording, which a reader's search by wording reads for the old fact |

### Read Assessment

The cold agent records each exact Area once and gives a Verdict for each goal assigned there. For each goal, the most specific Area containing a place decides its Impact there. An explicit `none` masks a broader verdict for that goal. An area holding both `applies` and `changes` is followed as changed. The builder determines its placement under [`§ A Design Document § Assessed Area`](#assessed-area).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Read Assessments \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area it judges, a file or a section, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Verdicts | false | true | | a list of [`§ A Check's Report § Read Assessment § Goal Verdict`](#goal-verdict) | one supported judgment per assigned goal |

#### Goal Verdict

The evidence and Impact for one goal at the exact Area of its Read Assessment.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Verdicts \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the goal under its name at the report's Design Version |
| Impact | false | true | | text | a list of members of [`§ A Check's Report § Read Assessment § Read Assessment Impacts`](#read-assessment-impacts), `none` alone or one or both of `applies` and `changes` |
| Reason | false | true | | text | how the quoted evidence supports this Impact for this goal |
| Context | false | true | | text | other passages this answer relies on, cited as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) gives them, or `none` |
| Search Evidence | false | true | | text | a list of facts about searches in this report, or `none`. Each item gives the search key and the observation to compare, such as `callers empty` or `reach rank 7` |
| Assessed Again For | false | when replacing an eligible verdict for this exact Area and goal | | text | the later steer entry or Finding that warrants replacement under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) |

The Area itself is always evidence. At take-up preserve its fingerprint and each cited context fingerprint for this verdict. For each search fact, preserve the original report, search key, exact request, observation and its verified value. Compare only the fact relied on within the request's proven reach. An empty window cannot prove global absence.

Use `empty` for whether the result is empty, `count` for its size, `members` for its set of places, `contains` with a place for its presence or absence, and `rank` with an observed absolute position for the place there. For example, an answer that relies on no callers cites `callers empty` against a complete caller search. An answer resting on a passage alone needs no claim about how the search found it. If the required fact cannot be captured or verified, record the dependency as `unverified` and grant no reuse for that answer. The reader identifies the facts. The checker never infers them from Reason.

An explicit `none` means the reader found no additional dependency of that kind. A missing field in an older report cannot establish independence. Where the original evidence cannot establish the answer's basis, obtain a fresh judgment for the affected question.

#### Read Assessment Impacts

How an area bears on the design, held by a Read Assessment and an Assessed Area:

**Reference Key:** Impact \
**Required:** Means

| Impact | Means |
|---|---|
| none | the area bears on the design in no way |
| applies | the design follows the area, as a rule or a form it is shaped by |
| changes | the design changes the area |

### Trace

A Trace records the builder's judgment of coverage before the apply and the paths it traces through the applied mechanism afterward. Its records sit in a report's Traces:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Traces \
**Reference Key:** Trace

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Trace | true | true | | text | its key |
| Mechanism | false | true | | text | the mechanism traced or asked of, cited by the section holding it, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Outcome | false | where the report is a self-review's before the apply, unless a `plan-approval` entry of the phase stands before it with no `another-round` entry after it | | [`§ A Check's Report § Mechanism Outcomes`](#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives it, asked of a mechanism the steps change, from the steps' What and Objectives, with no rows |
| Paths | false | where the report lies over applied work | | a list of [`§ A Check's Report § Trace Path`](#trace-path) | each path traced through the text the apply wrote |

### Trace Path

A path of a traced mechanism, its records in a Trace's Paths:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Trace Paths \
**Reference Key:** Path

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Path | true | true | | text | the path, named by its row's or its transition's cells where the mechanism is a Decision Table or a State Machine, and otherwise by the route it takes |
| Result | false | true | | text | what the path does, and whether it upholds what its check judges the mechanism against, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Tracing a Mechanism`](/specs/methodology/design-workflow/design-refactor-refine.md#tracing-a-mechanism) has a path judged after the apply |

### Builder Check

A check only the builder makes, its records in a report's Builder Checks:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Builder Checks \
**Reference Key:** Check

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Check | true | true | | text | its key |
| Kind | false | true | | [`§ A Check's Report § Kinds of Builder Check`](#kinds-of-builder-check) | which check it is |
| Places Checked | false | true | | text | what it was made of, citing the item it is required for where [`§ A Check's Report § Kinds of Builder Check`](#kinds-of-builder-check) requires one for each, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Result | false | true | | text | what it found, a miss's question with the answer the work gave it |

### Delivery Record

What the builder's self-review of applied work, a pass proving the fixes aside, records of the work's delivery, one record for each goal, step Objective and Frame Outcome of the design, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has the record made, in its report's `## Delivery Records`. The report is validated only holding every record, as [`§ A Check's Report § Script Checks [Name: report-in-its-form]`](#script-checks-1) has it checked. A post-apply review's finding against a record is settled as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review) has it settled.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Delivery Records \
**Reference Key:** Delivers

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Delivers | true | true | | text | the Name of the goal, step Objective or Frame Outcome the record answers for |
| Kind | false | true | | "goal", "step Objective", "Frame Outcome" | which of the design's outcomes it names |
| Places | false | true | | text | the places in the applied work, read as they stand, that deliver it, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Account | false | true | | text | how those places deliver it, in the builder's words |

### Cause

A cause of a round settled at its causes, its records in a report's Causes, each holding its Misses and its Proposed Change. A Cause's Proposed Change is the change the round proposes at it, made once the round is settled. Where the Cause settles a tertiary finding, or its Proposed Change reaches a tertiary place, the change waits for the user's call there, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop. The change is then made as the user's decision has it, and each Settlement naming the Cause records that decision in its User Decision. Where the user's call hands the line on or cuts it off, the Proposed Change holds nothing the call leaves out.

A Cause holds no Proposed Change where its nits are left, or where a Settlement naming it places its findings in `the design plan` or `handed on`. Such a Cause says why in the How Settled of each Settlement naming it. A Cause continuing an earlier round's Cause cites that Cause by the round's report and the Cause's key. The citation is one place, written as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Causes \
**Reference Key:** Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Cause | true | true | | text | its key |
| Decision | false | true | | text | the name the builder gives the concept the findings it settles touch, kept across the phase's rounds |
| Continues | false | false | none | text | the earlier round's cause it continues |
| Outcome | false | where Continues is held | | [`§ A Check's Report § Mechanism Outcomes`](#mechanism-outcomes) | the outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives it |
| Conflicting Steers | false | false | none | text | each steer it presses on, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Round at Its Causes § Weigh the Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#weigh-the-steers) has it weighed, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Misses | false | where it settles a design flaw or an implementation flaw | | a list of [`§ A Check's Report § Miss`](#miss) | why the builder's pass and self-review let each flaw through, checked under [`§ A Check's Report § Cause § When a Cause Holds Misses`](#when-a-cause-holds-misses) |
| Proposed Change | false | where it settles a flaw, no Settlement naming it giving Lies In the design plan or handed on in a post-apply round | | [`§ A Check's Report § Proposed Change`](#proposed-change) | the change the round proposes at it, a Cause settling only nits holding one where the round fixes them |

#### When a Cause Holds Misses

The Settlements available to check a Cause are the round's own and those of its selected judgments under [`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round). Ownership is known at first settlement and on recheck of an entry with Settled Judgments. A flaw in this decision is a design flaw or an implementation flaw.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A flaw cites this Cause?, Ownership known?

| A flaw cites this Cause? | Ownership known? | Misses on this Cause |
|---|---|---|
| true | - | required |
| false | true | absent |
| false | false | optional |

### Miss

Why the builder's own pass and self-review let a flaw through, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines a miss, its records in a Cause's Misses:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Misses \
**Reference Key:** Miss

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Miss | true | true | | text | its key |
| Kind | false | true | | "place not read", "place read stale", "place read in part", "question not asked" | the miss's kind |
| Place | false | where its Kind is not `question not asked` | | text | the place missed, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Reads | false | where its Kind is not `question not asked` | | text | the places the builder then read for it, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Question | false | where its Kind is question not asked | | text | the question not asked |
| Answer | false | where its Kind is question not asked | | text | the answer the work gave the question, asked before the round's change was proposed |

### Proposed Change

The change a round proposes at a cause, its record in a Cause's Proposed Change. Each place it changes is ordered and traced as [`§ A Check's Report § Proposed Change § Changed Place`](#changed-place) has it:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Proposed Changes \
**Reference Key:** Kind

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Kind | true | true | | [`§ A Check's Report § Kinds of Fix`](#kinds-of-fix) | the change's kind |
| Search | false | where its Kind is tactical fix | | text | the search that found every place its defect stands |
| Reason | false | where its Kind is tactical fix | | text | why its fix is a tactical one |
| Decision Rewritten | false | where its Kind is design fix or step fix | | text | the decision it rewrites whole |
| Places | false | true | | a list of [`§ A Check's Report § Proposed Change § Changed Place`](#changed-place) | the places it changes |

#### Changed Place

A place a change the builder makes changes, its records in a Proposed Change's Places and a Settlement's Places, ordered as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) orders a change's places:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Changed Places \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the place changed, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Order | false | true | | [`§ A Check's Report § Settlement § Orders`](#orders) | its order |
| Settles | false | where its Order is primary | | text | the findings whose fix it is, a list, one Finding's key to an item |
| Follows | false | where its Order is secondary or tertiary | | text | the place of the same change it follows, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written: a secondary place's the primary place it aligns with, and a tertiary place's the secondary place whose change made it needed |

### Settlement

How the builder settled one or more findings sharing a verdict, its records in a report's Settlement's Settlements. Whatever became of a kept finding, its Settlement holds the finding's two indicators ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), in fields of their own and in the builder's own words. A finding The Test drops has no fix, so its Settlement holds what requires it, as The Test justified it, and the reason it is dropped, and no authority over a fix. A review observation takes no fix either: its Settlement holds the builder's sift of it, as [`§ A Check's Report § Settlement § Sifts`](#sifts) has one sifted, and no authority over a fix but where that section gives one. Each Settlement holds its findings' order and lineage too, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) gives them. Where they land on an earlier change of the design's current major version, its Lands On cites that change by its report and its key, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written: the Cause whose Proposed Change made it, or the Settlement whose Places record it. Its Lands On is the builder's own word on the lineage. It answers each earlier change a finding it settles names, whether the finding lands on that change, on another or on none. Where it settles a finding its writer marked a design flaw as another verdict, its Confirmed By names the research report confirming that verdict, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed. A verdict so confirmed is no departure from the finding's writer, and the Settlement holds the Fix Authority that verdict gives. Where it departs from a finding it settles, in its Verdict, its Lies In or its Lands On, or in a change settling less than the finding's Possible Fix reaches, its Departure Reason holds why, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has a departure weighed. Where its findings' fix is made with no Cause of the report carrying it, as in an audit's triage, a nit fixed after the apply or a self-review's fix, each place the fix changes is a record of its Places:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Settlements \
**Reference Key:** Settlement

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Settlement | true | true | | text | its key |
| Settled Findings | true | true | | text | the findings it settles, one or more sharing its other fields, a list, one Finding's key to an item |
| Verdict | false | true | | [`§ A Check's Report § Verdicts`](#verdicts) | the builder's last word on them |
| Required By | false | true | | [`§ A Check's Report § Settlement § Requirements`](#requirements) | what requires them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding justified |
| Justifying Goals | false | where its Required By names the goals | | text | the goals of the design their fix helps deliver, a list, one goal's Name to an item, as [`§ Design Goal`](#design-goal) has a field name a goal. Resolve the builder's names at the version when this settlement entered the log |
| Justifying Rules | false | where its Required By names the rules | | text | the rules of the canon the design's own text breaks without their fix, a list as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written |
| Assessment | false | true | | text | the builder's assessment of them: how their fix helps deliver each goal it names and how the design's own text breaks each rule it names, or, where nothing requires them, why, a review observation's saying why it is kept or passed over |
| Order | false | true | | [`§ A Check's Report § Settlement § Orders`](#orders) | their order |
| Fix Authority | false | where its Verdict is other than dropped or a review observation, or is a review observation departing from a writer's mark | | [`§ A Check's Report § Settlement § Fix Authorities`](#fix-authorities) | whose authority they are fixed or left on: where their fix is made or proposed, whose [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) gives it; where they are left, whose call left them |
| User Decision | false | where its Fix Authority is the user's | | [`§ A Check's Report § Settlement § User Decisions`](#user-decisions) | the decision the user made on them |
| Sift | false | where its Verdict is a review observation | | [`§ A Check's Report § Settlement § Sifts`](#sifts) | the builder's sift of them |
| Kept As | false | where its Sift is kept | | text | the records of the design's Observations keeping them, a list, one record's Name to an item ([`§ Kept Observation`](#kept-observation)) |
| Lies In | false | where its Verdict is a mark and the report lies over applied work | | [`§ A Check's Report § Where a Finding Lies`](#where-a-finding-lies) | the builder's last word on where they lie, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| Cause | false | where the report holds Causes and its Verdict is a mark | | text | the cause they lie in |
| Lands On | false | where they land on an earlier change of the design's current major version, or a finding it settles names one | | text | the earlier change they land on, whatever their order, or `none` where a finding names one they do not land on |
| Departure Reason | false | where it departs from a finding it settles, other than by a verdict its Confirmed By's research confirmed | | text | why the builder departs from the finding's writer |
| Confirmed By | false | where it settles a finding its writer marked a design flaw as a verdict other than a design flaw or set aside | | text | the research report confirming its verdict, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-flaw) has a reported design flaw confirmed |
| Carried By | false | false | none | text | the Name of the step whose rework carries them into the rebuilt plan, where a send-back leaves their fix to the rework of their text, as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) has it |
| Places | false | where its findings' fix is made and no Cause of the report carries it | | a list of [`§ A Check's Report § Proposed Change § Changed Place`](#changed-place) | the places their fix changes |
| How Settled | false | true | | text | what became of them, whatever moved the work on: the fix made, or proposed and left unmade; the design plan's outcome carrying them; the text the rework replaced; the user's choice, the user's answer to each call the builder brought among it; or that the design did not cause them |

#### Orders

A finding's or a changed place's order, held by a Settlement and a Changed Place:

**Reference Key:** Order \
**Required:** Means

| Order | Means |
|---|---|
| primary | a primary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) tells one |
| secondary | a secondary finding or place, as that section tells one |
| tertiary | a tertiary finding or place, as that section tells one |

#### Requirements

What requires the findings a Settlement settles, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) has a finding justified, held by a Settlement:

**Reference Key:** Required By \
**Required:** Means

| Required By | Means |
|---|---|
| the goals | goals of the design their fix helps deliver, which its Justifying Goals name |
| the rules | rules of the canon the design's own text breaks without their fix, which its Justifying Rules name |
| the goals and the rules | both, each named in its field |
| nothing | no such goal and no such rule, its Assessment saying why |

#### Fix Authorities

Whose authority a Settlement's findings are fixed or left on, held by a Settlement:

**Reference Key:** Fix Authority \
**Required:** Means

| Fix Authority | Means |
|---|---|
| the builder's | the builder's own, within the calls [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives it |
| the user's | the user's decision, on a call that section gives the user |

#### Sifts

The builder's sift of a review observation, held by a Settlement. The sift is the builder's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)), so a Settlement holding one holds no Fix Authority and no User Decision. The one exception is a Settlement departing from a finding its writer marked, a verdict its Confirmed By's research confirmed being no departure ([`§ A Check's Report § Settlement`](#settlement)). No departure moves a fix to the builder's authority ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage)), so such a Settlement's Fix Authority is the user's, with the User Decision it holds, beside its sift. A review observation that may merit a change of its own is a problem the design did not cause, and its route is the user's call ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides)). So it is kept and never passed over. Its Recommended Triage is the one the route [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) recommends calls for: `folded in` for a route taking it into the design, `handed on` for one handing it to a design or a follow-up, and `ignored` where the route is nothing. The user takes the route as the user triages it:

**Reference Key:** Sift \
**Required:** Means

| Sift | Means |
|---|---|
| kept | the builder judges the user should be made aware of it, and keeps it in the design, as [`§ Kept Observation`](#kept-observation) has one kept |
| passed over | the builder judges it not worth the user's attention, its Settlement's Assessment saying why |

#### User Decisions

The decisions made on findings whose Fix Authority is the user's, by the user or, while the autopilot is enabled, by the autopilot on the user's behalf, as [`specs/methodology/autopilot.md § Autopilot § The Design Workflow's Calls`](/specs/methodology/autopilot.md#the-design-workflows-calls) has each call answered, held by a Settlement. A fix approved as it is settled is approved under its goal where a goal the design holds requires it, and is a fix approved where none does, so its decision records which. Those whose Tertiary Option is `true` are the options the builder brings at a tertiary finding or place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Order and Lineage`](/specs/methodology/design-workflow/design-refactor-refine.md#order-and-lineage) has the builder stop:

**Reference Key:** User Decision \
**Required:** Tertiary Option, Means

| User Decision | Tertiary Option | Means |
|---|---|---|
| fix approved | false | the user approves a fix no goal the design holds requires, the builder's recommendation or one the user gives, and it is made |
| left as it stands | false | the user leaves them as they stand, and no fix is made |
| sent back | false | the user sends the design back, and its rework carries them, as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) has it |
| carried by the approval | false | the user's approval of the plan or of the applied result ends the round, and they stand as the approved text has them; or, after the apply, their fix is made in place as a tactical fix, and the approval that next follows it, the applied result's or the settled audit's at the commit, approves it |
| taken by the step back | false | the check holding them was stopped at the step back, cut short by a run reaching its length, or cut short by the design reassessment the user chose after it was continued past the step back, and what the user decides at the step back takes them: a design reassessment's diagnosis, the plan's approval or abandoning, or, where a set of steers closes there instead, the set's change |
| taken by a changed foundation | false | the check holding them had not ended its settling as the design was freed from a name of a finished or gone design, whether it was still running, handed back and not yet taken up, or being settled, and was cut short by that design reassessment: they bind nothing and go to no diagnosis and no round, the design being made afresh |
| carried by a steer | false | a steer the user gives decides them, recorded as [`§ Steering Decision § When a Steer Is Recorded`](#when-a-steer-is-recorded) has it |
| approved under its goal | true | the user approves a fix a goal the design holds requires, the goal its Settlement's Justifying Goals names, at whatever order it stands, and it is made under that goal, the goals unchanged |
| cut at the secondary | true | the line is cut off at its secondary: no tertiary fix is made, and the secondary stands |
| remove at the root | true | the change at the line's primary is removed, and each change down the line with it |
| hand on | true | the line is handed on as a migration, spawned as a design or logged as a follow-up, as [`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own) has a change of its own handed on |

### Verdicts

A finding's verdict, held by a Finding and a Settlement:

**Reference Key:** Verdict \
**Required:** Counted In, Means

| Verdict | Counted In | Means |
|---|---|---|
| design flaw | Design Flaws | a design flaw, as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines one |
| implementation flaw | Implementation Flaws | an implementation flaw, as the glossary defines one |
| nit | Nits | a nit, as the glossary defines one |
| dropped | Dropped | a finding [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § The Test`](/specs/methodology/design-workflow/design-refactor-refine.md#the-test) drops |
| set aside | none | a finding the user judged wrong, before the plan's approval or after it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round § Whose Fix It Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-fix-it-is) sets one aside |
| review observation | none | a review observation, as the glossary defines one |
| not caused | none | an audit's finding the design did not cause |

### Where a Finding Lies

Where a finding over applied work lies, held by a Finding and a Settlement:

**Reference Key:** Lies In \
**Required:** Means

| Lies In | Means |
|---|---|
| the design plan | it lies in the design plan, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places a finding |
| the applied work | it lies in the applied work, as that section places a finding |
| handed on | the frame hands it on, or it lies in a file the design's Scope does not let it change, as [`§ A Design Document § Changes After Approval`](#changes-after-approval) has each handed on |

### Kinds of Fix

A fix's kind, held by a Possible Fix and a Proposed Change:

**Reference Key:** Kind \
**Required:** Means

| Kind | Means |
|---|---|
| design fix | a design fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, the decision of the goals or the frame it changes revised whole |
| step fix | a step fix, as that section tells one, the decision of the step it changes revised whole |
| tactical fix | a tactical fix, as that section tells one, made at every place its defect stands |

### Mechanism Outcomes

The outcome [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § Whether a Changed Mechanism Serves a Goal`](/specs/methodology/design-workflow/design-refactor-refine.md#whether-a-changed-mechanism-serves-a-goal) gives, held by a Trace and a Cause:

**Reference Key:** Outcome \
**Required:** Means

| Outcome | Means |
|---|---|
| cover the mechanism | the Trace or Cause records that the mechanism is covered |
| miss the mechanism, a design flaw | the Trace or Cause records a gap that requires design-flaw triage |
| not asked | the coverage test does not apply to this case |

### Kinds of Builder Check

The checks only the builder makes, held by a Builder Check, each with the self-reviews it is required in, a kind no self-review now requires kept for the reports that hold it:

**Reference Key:** Check Kind \
**Required:** Means, Required

| Check Kind | Means | Required |
|---|---|---|
| steers against the user's messages | each steer's quoted words and its decision checked against every message of the user's the builder still holds | in every self-review |
| linked work | the work the design hands on, each item of its Out of Scope handing work on and each item of its Impact on the Application Specs, checked as held where the step handing it on sends it. Work handed to a spawned design is read only from the design script's `--show-design`, which shows that design's header and its goals, and never from the design itself, since a builder opens no design but the one it is working. The builder takes what the showing reports in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Where it names a field as missing or not valid, the builder treats that design as old and suspect and goes on with the design it is working. Nothing brings the other design to the form in force before its own builder takes it up ([`§ The Working Files`](#the-working-files)). Work logged as a follow-up is read from `.ai/follow-ups.md`. The lineage of both is checked by the workstack check of the skill writing the design, as its validating state runs it | in every self-review |
| user edit | an edit a `user-edit` entry names checked against the design and the rest of the applied work, each concern brought to the user with the builder's recommendation, an Objective the edit leaves unmet among them, the user keeping the edit or having it adjusted | in every self-review, for each `user-edit` entry since the design's last `self-review` entry, citing its places |
| worked case | a case worked through the actual change. For a design or step fix, explain which decision failed, how it changed and why the revision resolves the cause across the cases it governs. A passing example alone leaves the check unfinished | in the first self-review covering each change, including a final or carried fix, citing each Cause holding a Proposed Change and each settled implementation flaw. One case may answer several items if it names and answers each |
| miss's question | a question a Miss names asked of the work, with the answer the work gave, showing what the builder's reading lacked | in every self-review of a phase holding a Miss naming a question, for each Question a Miss of the phase names, citing its Cause |
| construct choice | in a report written while the builder counted the constructs over applied work, the record of that count: each passage the count reached, with the form [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) gives it. Where none of the work falls in the files [`specs/methodology/modeling-constructs.md § Purpose`](/specs/methodology/modeling-constructs.md#purpose) sets the constructs for, it holds the work's places and states that none falls in them | in no self-review; one an earlier report holds is read as [`§ A Check's Report § What the Design Script Checks § Trace Obligations at Review Time`](#trace-obligations-at-review-time) has it read |
| differential test | A comparison of a changed skill entry point or shared implementation with the last commit on the same inputs chosen by the builder, as an ephemeral differential test ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The obligation follows the implementation on either side of the change. Test modules, test setup and fixtures have no comparison obligation of their own. | In a self-review over applied work, for each changed script, citing it. In a pass proving fixes, for each such script its Reads cover. |
| problem re-evaluation | the builder's reading of each place the design's Problem cites against the files as they stand, made before goals are proposed in a major version, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the Problem read again, with what the files no longer bore out and how the Problem was brought to them | in the first self-review of each major version, its Places Checked covering each place the Problem cites |
| diagnosis answered | what in the rebuilt design answers a root cause or a flaw of the diagnosis it is rebuilt from, a flaw a later change fixed among them | in the self-review before a rebuilt design's first adversarial round, for each Root Cause and each Flaw of that diagnosis |
| carried finding | account for each finding carried as [`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back) requires. For the proposal, check what the rebuilt goals and frame resolve and identify what remains for steps. For the plan, check the complete resolution including every deferred obligation | in every self-review after a send-back and before the plan's next approval, for each Finding of such a report, while it binds the design ([`§ A Check's Report § Over Applied Work, and a Phase's Record`](#over-applied-work-and-a-phases-record)), whose Settlement gives Lies In `the design plan` or a Carried By, citing it |
| cycle's changes | the trace of each line a Refactor and Refine cycle's changes show, as [`.ai/skills/design-specs/`](/.ai/skills/design-specs) has a cycle trace them | where a cycle's changes are traced, citing each place `--show-refactor-and-refine-of-existing-specs` lists |

### Script Checks

**Records:**
  - **Name:** report-stamped-only-where-its-checks-pass \
    **Tests:** a settled report is stamped only where every check of it the design script makes passes, the tests of a self-review over applied work run and passing among them, and a report holding a stamp is cleared of it where they no longer pass, as [`§ A Check's Report § A Report's Stamp`](#a-reports-stamp) has a report stamped \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** cold-parts-kept \
    **Tests:** a report a cold agent wrote holds, as it is handed back, no part the builder or the design script writes; and, once the builder takes it up, a Hand-back holding a fingerprint of each part the cold agent wrote, each such part still matching it, the builder's own Searches after a review's Searches aside, as [`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part) has each hand write only its own parts \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** report-in-its-form \
    **Tests:** each report a check's entry names holds the parts required by its kind, phase and stopping point in their order, with the fields and records their form gives them. An applied self-review's report, a pass proving the fixes aside, holds a Delivery Record naming a place for each goal, step Objective and Frame Outcome of the design. Each judgment of a goal or frame part holds the wording, required answers, reason and comparison basis [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** findings-anchored-in-the-design \
    **Tests:** each Finding whose Verdict is a mark, in a report a check's entry names, names in its Affected Goals, Affected Frame Outcomes or Affected Step Objectives what it bears on, each Name resolved as [`§ A Check's Report § Finding`](#finding) requires, or cites in its Broken Rules the rules it breaks, as [`§ A Check's Report § Finding`](#finding) has a finding name what it bears on \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** report-laid-out \
    **Tests:** each report a check's entry names is laid out as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) and [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) have a block of fields laid out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** findings-settled-once \
    **Tests:** each Finding of a report a check's entry names is settled by exactly one Settlement \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** audit-observations-carried \
    **Tests:** the settled report check applies during validation before stamping and when checking the triage for entry. Reads names the audit report being settled. While that report stands, it must have a `## Review Observations` part containing `none` or records in a Finding's form. The triage carries every review observation as a Finding with its original key \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** settlements-justified \
    **Tests:** each Settlement of a report a check's entry names holds its two indicators as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) reads them: its Justifying Goals and Justifying Rules as its Required By names them, each goal one the design holds, its Required By naming the goals where its User Decision is `approved under its goal` and naming none where it is `fix approved`, at whatever order it stands. Where its Verdict is a review observation, it holds its Sift and no Fix Authority, unless it departs from its writer's mark on a Finding it settles: then its Fix Authority is the user's, and it holds the User Decision; a kept Sift names in its Kept As, for each Finding it settles, a record of the design's Observations whose Source names that Finding. Where its Verdict is dropped, it holds no Fix Authority. Otherwise it holds its Fix Authority, the user's wherever the report shows the call the user's, with the User Decision it holds \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** orders-follow-their-lineage \
    **Tests:** each Settlement and each Changed Place of a report a check's entry names states the order its lineage gives, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) works it out, each Settles naming findings its change settles, and each Follows naming a place of its own change \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** recorded-judgments-name-eligible-reports \
    **Tests:** on recheck of an entered review, its recorded judgment keys have the order given by [`§ Design Log Entry`](#design-log-entry) and each identifies a distinct eligible report under [`§ A Check's Report § A Judgment Settled with a Round`](#a-judgment-settled-with-a-round) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** report-keys-name-records \
    **Tests:** each key a report cites names a record a report of the design's current major version holds, each Lands On a Cause or a Settlement, and each Settlement's Carried By names a step the design holds, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`

  - **Name:** departures-reasoned \
    **Tests:** each Settlement of a report a check's entry names holds its Departure Reason wherever it departs from a finding it settles in Verdict, in Lies In or in Lands On, a verdict its Confirmed By's research confirmed being no departure, and holds a Confirmed By naming a research report wherever it settles a finding its writer marked a design flaw as another verdict on the builder's authority, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) finds a departure and a confirmation \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** searches-cover-their-matches \
    **Tests:** each Search a report holds whose Kind gives every place covers in its Places each place the search it records gives, each place counting as its citation alone, run asking for exact where its Exact is `true` and as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has it run: the builder's own as its report is checked, and one a cold agent recorded, research's among them, as its report is handed back and as it is taken up, and by no check after the take-up; each Search in a report of research whose Kind gives every place is one the search can run whose term or passage reduces to some word, and one whose citation names a place and whose paths each hold a file; each Search of the Kind "terms" holds, written or read as its default, the Exact the table of [`§ A Check's Report § Search`](#search) gives its kind of search, a Search being a round's tactical fix's where a Proposed Change that is a tactical fix names it or it is the Search of "current-fixture-files" standing beside one so named, research's where it stands in a report of research, and otherwise the builder's, a reviewer's or another cold agent's own; each Search of the Kind "meaning" holds no more Places than its Ranking Part spans, and `none` only where its Ranking Part is `none`; each Search's Snapshot is in the form of a snapshot code; and each Search's Goals name goals the design holds, or hold `none` alone for research navigation or where the Search is a reviewer's, stands in the report of an audit's triage, or is named by a tactical fix each of whose settled Findings names no goal. Only a research lookup may declare Navigation true. In research it is true exactly when Goals holds `none`. At hand-back and take-up verify each research request against its result under [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search). A research search by meaning must give a positive start and count. Its Ranking Part and ordered Places must agree with the returned positions in that window, including an empty result. Reject a search used for evidence with Navigation true \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** reads-assessed \
    **Tests:** each directly assigned place outside the design has a verdict for every assigned goal, with each exact Area and goal appearing once and only within its assignment \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** area-reassessments-name-their-cause \
    **Tests:** each replacement for an exact Area and goal cites a qualifying cause that postdates the earlier judgment for that pair \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** research-covers-its-matches \
    **Tests:** each place outside the design reached for a goal by an evidence search or its current replay has an effective verdict for that question across direct assignments, searches and shares. Each newly reached citer of a changing area has the same coverage for the affected goals. Navigation contributes neither matches requiring assessment nor proof of coverage. A missing or uncertain basis leaves a gap. \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** goals-searched-over-the-sweeps-bound \
    **Tests:** among the research binding a design, read together where [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it read, each goal the design holds is named in the Goals of Searches of the Kind "terms" whose Target is "current-operative-files", or "committed-operative-files" with no Commit, and whose Narrowed To together leave no file of the sweep's bound out, so that every such file is searched for the goal, and in the Goals of Searches of the Kind "meaning" of those Targets whose Narrowed To together leave no file of the sweep's bound out, so that each is ranked over every such file, a Search of the Kind "meaning" counting as searching only the files its Places hold, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has each goal searched, the sweep's bound being the one [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) gives over the operative files the last commit holds, or those standing where the project is under no version control, the user's choice read as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it read, a Target logged under an earlier name read as the table of earlier names gives it, no Search run, and a Search logged before a Search held a Kind counting for nothing \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** traces-name-their-paths \
    **Tests:** a self-review's report holds a Trace of each mechanism and path established for that review, as [`§ A Check's Report § What the Design Script Checks § Trace Obligations at Review Time`](#trace-obligations-at-review-time) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** builder-checks-required \
    **Tests:** a self-review's report holds each Builder Check required of it, covering each item it is required for, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** reads-cover-the-misses \
    **Tests:** a self-review's report following a round's change covers in its Reads each place a Miss of the phase names, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** earlier-reports-listed \
    **Tests:** a round's settlement lists in its Earlier Reports each report of the phase's record before the round, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** settling-reads-cover-the-evidence \
    **Tests:** a round's settlement covers each place the Evidence of a Finding whose Verdict is a mark names, by its Settling Reads or by the Area of a Read Assessment in the report of a handed-off judgment the design's log names, as [`§ A Check's Report § What the Design Script Checks`](#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** tactical-fixes-cover-their-searches \
    **Tests:** a Proposed Change that is a tactical fix names a Search whose Kind gives every place, whose Target is "current-operative-files" with no Narrowed To in a report over applied work, a Search of "current-fixture-files" standing beside it where a step's What names a fixture file or a directory holding one, and "working-files" with the design document among its Narrowed To in any other, and covers in its Places each place those Searches found, as [`§ A Check's Report § What the Design Script Checks § Reading a Search`](#reading-a-search) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`

  - **Name:** places-in-their-form \
    **Tests:** each value holding places in a report a check's entry names is in the form [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) gives it, and each place it holds resolves as that section has a place resolve. The actions reading the cold agent's parts refuse a place there that does not resolve, as the report is handed back and as it is taken up, since no check after the take-up reads those parts against the files again ([`§ A Check's Report § Who Writes Each Part`](#who-writes-each-part)). The actions reading the builder's parts refuse one in them, as the settlement is checked and as it is stamped. A report cut short is refused for no place it cites \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

## A Diagnosis

The record a design reassessment chosen at the step back keeps of what it found, a working file of its own in the design's folder, sitting as [`§ The Working Files`](#the-working-files) has a diagnosis sit. The `design-reassessment` entry whose Cause is a step back names it, and a design reassessment made for a changed foundation keeps none ([`§ Design Log Entry`](#design-log-entry)). It takes its parts from this table, each required, and its template is [`specs/methodology/working-files/diagnosis-form-template.md`](/specs/methodology/working-files/diagnosis-form-template.md).

**Reference Key:** Part \
**Required:** Heading, Holds

| Part | Heading | Holds |
|---|---|---|
| Title | `# Diagnosis`, with the fields Design, Design Reassessment, Flaw Set and Earlier Diagnoses | the design, by its Name; the `design-reassessment` entry naming the diagnosis, by its kind and its count; the reports of every major version its flaws are read from; and the diagnoses it read, each a path as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has a value holding places written, or none |
| Flaws | `## Flaws`, a record section of Flaws | each flaw of the flaw set, as [`§ A Diagnosis § Flaw`](#flaw) has it |
| Root Causes | `## Root Causes`, a record section of Root Causes | each root cause the flaws fall under, as [`§ A Diagnosis § Root Cause`](#root-cause) has it |
| Scope | `## Scope`, with the fields Question and Answer | its answer to whether the scope is too narrow or too wide |

### Flaw

A flaw of a diagnosis's flaw set, the findings [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a diagnosis collect, its records in a diagnosis's Flaws.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Flaws \
**Reference Key:** Flaw

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Flaw | true | true | | text | its key, the citation of a finding of the flaw set |
| Still Applies | false | true | | "true", "false" | whether the flaw still applies, as the diagnosis judges it, so the rebuild knows whether it must still remove it |
| Why Not | false | where its Still Applies is `false` | | text | why the flaw no longer applies, the change that fixed it |
| Root Cause | false | true | | text | the Root Cause it falls under, whether or not the flaw still applies |

### Root Cause

A root cause a design reassessment found reading its flaws together, its records in a diagnosis's Root Causes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Root Causes \
**Reference Key:** Root Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Root Cause | true | true | | text | its key |
| Question | false | true | | text | the question that found it, one of those [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a diagnosis ask or another the builder asks of the flaws |
| Description | false | true | | text | what it is |
| Account | false | true | | text | how the rebuild is to answer it, which the rebuilt design's self-review holds it to |

### Script Checks

**Records:**
  - **Name:** diagnosis-whole-and-in-form \
    **Tests:** each `design-reassessment` entry whose Cause is a step back, an entry holding no Cause read as one, names a diagnosis standing in the design's folder, numbered by its count among the design's diagnoses as [`§ The Working Files`](#the-working-files) has a diagnosis named, and holding the header fields and the parts its form gives it, its Scope part among them; a [`§ A Diagnosis § Flaw`](#flaw) record for each finding of its flaw set, read from the reports of every major version, each holding its Still Applies, its Root Cause, that Root Cause one the diagnosis holds, and its Why Not where its Still Applies is `false`; and each [`§ A Diagnosis § Root Cause`](#root-cause) record holding its Question, its Description and its Account; an entry whose Cause is a changed foundation asked for no diagnosis, and an entry written before the diagnosis asked for none \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

## Retired Phrase

A design retiring wording records it, so the builder's tools, not a rereading, find every place the wording stands. The design script's `--show-reach` lists each place the wording stands at drafting, in whatever form it takes, a plural and an identifier among them, found as [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) finds a term asked for exact, as [`§ A Check's Report § Search § Who Asks for Exact`](#who-asks-for-exact) has `--show-reach` ask. Its `--check-retired-wording` reports any left within the steps' bound ([`§ A Design Document § Applying and Committing`](#applying-and-committing)), a file created under a directory a step's What names among it, found the same way. Both read the operative files, and each fixture file within the design's steps' bound. A fixture file within no design's steps' bound is read for no design's wording. A fixture keeping the wording on purpose is named in the phrase's Stays Right. The showing reads those files as they stand and, while a design's uncommitted changes are kept, as the last commit held them ([`§ A Design Document § The States It Moves Through § A Send-back`](#a-send-back)). The check reads them as they stand. Neither reads a file within the steps' bound outside Spec of Record's scope, which the builder reads itself. Both are run as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has it. A phrase the user turned down while steering is recorded as one too.

A design's retired wording sits in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Retired Phrases \
**Reference Key:** Phrase

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Phrase | true | true | | text | a word or phrase the design stops using in one sense, found as the search finds a term asked for exact, in whatever form it takes |
| Replacement | false | true | | text | what the design uses instead |
| Stays Right | false | false | none | text | the places the phrase stays right, each a path, its section after it where the place is one, separated by semicolons |

## Steering Decision

A design's Steering Decisions record only the user's steers, the decisions a steering decision records ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), such as new scope or a design flaw's fix. A steer differs from the user's direction about how the work proceeds, from the user's feedback on the applied result and from a decision about other work, as [`§ Steering Decision § Telling a Steer Apart`](#telling-a-steer-apart) tells them apart.

**A go-ahead to take in findings.** It is a steer for the findings that change what the design is, and direction for the tactical fixes ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). An answer carrying both is recorded for the part that decides the design.

A design's steering decisions sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Steering Decisions \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a short name for what was decided |
| Prompted By | false | true | | text | what the steer answered: a question, proposal or account the builder gave, with the options it offered where it offered any, a review's finding named by its ID, or the user's own initiative |
| Type | false | true | | "agreement", "directive" | an agreement or a directive, as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has it |
| Steer | false | true | | text | the user's own words, quoted |
| Decision | false | true | | text | the essence of what the steer decided, in a sentence or two |
| Changes | false | where a `steer` entry ([`§ Design Log Entry`](#design-log-entry)) names it | | "the goals", "the Scope", "the Assessed Areas", "the Approach", "the Frame Outcomes", "the steps", "Out of Scope item", "application research", "none" | a list, an item to each part of the design whose decision the steer changes, or `none` where it changes no decision, a single value a list of one. The parts rank from the highest in the order these values list them. `Out of Scope item` is held where the steer approves an item of the design's Out of Scope as it is written. `application research` is held where the steer is the user's choice to research the application in a canon design, which the design's Impact on the Application Specs cites ([`§ A Design Document § A Change Needing Both Kinds`](#a-change-needing-both-kinds)). That value names no part of its own: it is held only beside `the Assessed Areas`, the part the research it chooses changes, and ranks with that part. The highest part the steers its set's entry names change shows where the design is rebuilt from |

### When a Steer Is Recorded

Each steer is recorded once, in the Steering Decisions, when it is given. The steers the user gives are gathered into a set of steers ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)), gathered, weighed and closed as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § A Set of Steers`](/specs/methodology/design-workflow/design-refactor-refine.md#a-set-of-steers) has a set closed. The set's one `steer` entry logs it as it closes, naming each of its Steering Decisions, appended as [`§ Design Log Entry`](#design-log-entry)'s kinds table has it. A steer recorded whose set has not yet closed has no entry, so it ends no round and raises nothing. The design is then rebuilt once, from the highest part the set's steers change, before its work goes on, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts`](/specs/methodology/design-workflow/design-refactor-refine.md#the-order-of-a-designs-parts) has a change rebuild, so the design carries how it was formed and never lags a steer it records. A set of steers changing the goals or the frame is confirmed with the user, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has it. The steers of any other set are recorded as given, a steer choosing wording a step quotes as its outcome or a name in code among them. The record tells the adversarial review the user chose each. Where the steer differs from another choice only by preference, it stands. Where it breaks a rule, the review raises a finding on the part of the design carrying the steer's choice, naming that part and no steer ([`§ A Check's Report § Finding`](#finding)). At settling, the builder takes the finding in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It then finds the steers behind the parts a finding names, in the order [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) gives them. It presents the conflict to the user with a wording or a name that follows the rule, and the user chooses either. The record is history. A later steer revising what an earlier one decided is recorded after it, and its Decision says which steer it revises. The earlier one stays as it was given, and the design follows the later one, so the records, read in order, show how the design was shaped. The builder revises what an agreement decided as [`§ Steering Decision § Revisiting a Steer`](#revisiting-a-steer) has it revised. A question the user leaves unanswered is asked again, never read as agreed. The reviews read the steers as [`§ Steering Decision § A Steer's Type`](#a-steers-type) has them read. The request that opened the design is its Source.

### A Steer's Type

A steer is an agreement where the user only agrees to one of the options the builder framed, a literal selection. Every other steer is a directive, whatever its form, such as emphasis, a negative remark, a nudge or a strong direction for the design. An agreement takes up the builder's own framing, while a directive originates with the user. So the builder's triage, its recommendations, its revisions and its design reassessments answer to the directives, never to an earlier agreement. The reviews hold the design to its directives, reading its agreements as how the design came to be. A steer's type takes no call from the user: every call [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) gives the user stays the user's, whatever steer stands behind the part it changes. A design whose steers hold the types selection and perspective, written before these, is read as holding agreements and directives. Its steers are brought to these names as [`§ The Working Files`](#the-working-files) has a working file brought to the form in force.

### Telling a Steer Apart

#### Steer, Direction, Feedback, Other Work or the User's Edit

The builder takes in what the user says as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before it tells it apart. During an apply, or while the design is sent back with its changes kept, a steer, direction about the work, feedback on the applied result, a decision about other work and the user's own edit are each recorded by its row. What the user asks of the applied result is feedback where a tactical fix carries it out. Where the fix it asks for is a design fix or a step fix, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) tells one, it is a steer. The design then goes back to in-progress. An answer carrying more than one is taken a part at a time:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What the user decides \
**Annotations:** Sounds Like

| What the user decides | Recorded | Tells a reviewer | Sounds Like |
|---|---|---|---|
| A steer | in Steering Decisions, its Steer quoting every part of the user's words that decides the design, never only the last of them | how the design was formed | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recording a steering decision`](#example-of-recording-a-steering-decision). |
| Direction about the work | not as a steer; where the record needs it, as an entry of the design's log ([`§ Design Log Entry`](#design-log-entry)), or in the Status field | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing workflow direction`](#example-of-recognizing-workflow-direction). |
| Feedback on the applied result | not as a steer; made by the builder in place, as [`§ A Design Document § Changes After Approval § A Tactical Fix After the Apply`](#a-tactical-fix-after-the-apply) has a tactical fix made, and taken in at proving the fixes, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has it | nothing about what the design is | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing applied feedback`](#example-of-recognizing-applied-feedback). |
| A decision about other work | where that work is held | nothing about the design being worked | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of placing a decision about future work`](#example-of-placing-a-decision-about-future-work). |
| The user's own edit | not as a steer; the builder confirms with the user whether it was intended, since it may be accidental, and reverts an accidental edit; an intended one it takes in as it stands and logs as a `user-edit` entry naming its places ([`§ Design Log Entry`](#design-log-entry)), one of the design's changes ([`§ A Design Document § Applying and Committing`](#applying-and-committing)), checking it as [`§ A Check's Report § Kinds of Builder Check [Check Kind: user edit]`](#kinds-of-builder-check) has it, in the self-review that next reads it: the writing's self-review for an edit made while writing or while the design is sent back, and otherwise the pass at proving the fixes to which [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) sends the work wherever it moved on since the last reading | nothing about what the design is; the reviews read a change in its places as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Whose a Finding Is`](/specs/methodology/design-workflow/design-refactor-refine.md#whose-a-finding-is) has it read | See example [`§ Steering Decision § Telling a Steer Apart § Steer, Direction, Feedback, Other Work or the User's Edit § Example of recognizing a user edit`](#example-of-recognizing-a-user-edit). |

##### Example of recording a steering decision

###### Example Introductions

**Records:**
  - **Name:** recording-a-steering-decision \
    **Purpose:** Example to follow \
    **Expected Behavior:** Quote the words that decide the design.

###### Specimen

"split the canon and application work", "count each review phase apart", "yes, take in the new scope we found", "call it Kind, not Type".

##### Example of recognizing workflow direction

###### Example Introductions

**Records:**
  - **Name:** recognizing-workflow-direction \
    **Purpose:** Example to follow \
    **Expected Behavior:** Record the authorized action in its workflow.

###### Specimen

"yes, fold in the tactical fixes", "rerun the validation review", "approved and apply", "the applied result is approved", "create the branch", "medium effort", "G1 to G6 are design flaws", "approve it" or "rescope it" at the step back, the new scope then steered at framing.

##### Example of recognizing applied feedback

###### Example Introductions

**Records:**
  - **Name:** recognizing-applied-feedback \
    **Purpose:** Example to follow \
    **Expected Behavior:** Treat wording feedback as a revision to the applied result.

###### Specimen

"that paragraph buries the rule", "say it in fewer words", "the example reads wrong".

##### Example of placing a decision about future work

###### Example Introductions

**Records:**
  - **Name:** placing-a-decision-about-future-work \
    **Purpose:** Example to follow \
    **Expected Behavior:** Record a decision with the work it concerns.

###### Specimen

"the implement-specs design should weigh renaming the workstack", "keep the billing service stateless when we design it".

##### Example of recognizing a user edit

###### Example Introductions

**Records:**
  - **Name:** recognizing-a-user-edit \
    **Purpose:** Example to follow \
    **Expected Behavior:** Confirm intent and record an intended edit.

###### Specimen

"I reworded that sentence in the README", "I fixed the typo in the brief myself".

### A Decision About Other Work

A decision about other work is recorded where that work is held, so whoever takes the work up finds it in the files rather than in one agent's memory. A decision about more than one design is recorded in each. What becomes of the decision, by where the work is held:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Where the work is held

| Where the work is held | The decision |
|---|---|
| "a not-started design", "an in-progress design" | is its steer, applied when that design is worked |
| "an approved design", "an applying design" | is put to the user, who decides whether to reopen that design for it, an applying one only by a steer, which sends it back ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)): reopened, the design takes it as its steer; not reopened, it is dropped, or, where the user wants it kept for later, logged as a follow-up |
| a follow-up, and no open design | goes in the follow-up's body ([`§ A Follow-up`](#a-follow-up)), and the design taking up the follow-up records it as its steer |
| no follow-up, and no open design, only a complete or abandoned design or nothing | the user chooses between a not-started design recorded for it, the decision its Source where it asks for the work and its steer otherwise, and a new follow-up |

### Revisiting a Steer

A design's path is not straight. Working toward an elegant solution takes loops, detours and pivots, and a steer is part of what may need to move. While settling a round ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round)), the builder may find that a change fixing a cause would go against one or more steers, of either Type. Those are the steers the cause presses on. Where that serves the goals better, the builder revises what an agreement among them decided, on its own call and with no stop for the user. It records the revision in the Settlement or the change making it, citing the agreement. The steer's record stands as it was given. Only the user revises a directive. The builder brings the user a directive the cause presses on, the findings pressing on it and what revising it would change, only where revising the agreements cannot fix the cause. The user decides.

## Kept Observation

A design document keeps each review observation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) its builder judges the user should be made aware of, so no agent's context, and no report the design's folder takes with it as the design finishes, is the observation's only home. The builder keeps one a check reports as its Settlement's sift keeps it ([`§ A Check's Report § Settlement § Sifts`](#sifts)). One it notices outside any check, which it would report as a review observation were a check making it, it judges as it notices it, and keeps one the user should be made aware of by writing its record then, whatever state the design stands in. One it passes over is written nowhere, as nothing the builder notices and does not write down is. Each kept observation is a record of this type in the design's Observations, written by the builder working the design ([`§ A Design Document § What Blocks What`](#what-blocks-what)). Where a user takes part in the work, the builder tells the user of each observation as it keeps it, and that its triage is the user's whenever the user chooses, or never. While the autopilot is enabled on the design, each observation kept waits instead for the user's review at the end, as [`specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`](/specs/methodology/autopilot.md#what-the-user-is-shown-at-the-end) has it shown, its triage still the user's whenever the user chooses, or never. Either way the builder goes on: no triage is asked, and nothing in the design's work waits on one.

A kept observation's record holds the latest triage the user gave it, with the user's words, recorded by the builder working the design as the user gives it. Each triage has its own `observation-triaged` entry so a later choice leaves the earlier one visible. Recording a triage waits on no freeing of the design, whatever its Status ([`§ A Design Document § What Blocks What § Freeing a Design`](#freeing-a-design)). A triage changing the design or other work takes the route the canon has for that change. Folding the observation into the design is a steer ([`§ Steering Decision`](#steering-decision)), which waits for the freeing as any steer does. Handing it on hands on a change of its own ([`§ A Design Document § Spawning a Change of Its Own`](#spawning-a-change-of-its-own)). The workstack shows how many of a design's kept observations stand open, as [`§ A Design Document § What Blocks What`](#what-blocks-what) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Observations \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the observation's slug, in kebab-case as a design document's Name is ([`§ A Design Document`](#a-design-document)), by which a Settlement's Kept As names it |
| Source | false | true | | text | where it came from: the Finding holding it, one place as [`§ A Check's Report § A Value Holding Places`](#a-value-holding-places) has one written, or, for one the builder noticed outside a check, the Entry standing last in the design's log as it noticed it |
| Description | false | true | | text | the observation, in words needing no report to be read |
| Recommended Triage | false | true | | [`§ Kept Observation § Triages`](#triages) | the triage the builder recommends |
| Recommendation Reason | false | true | | text | why the builder recommends it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation go with its reason |
| Triage | false | false | open | [`§ Kept Observation § Triages`](#triages) | the latest triage the user gave it |
| Route | false | where its Triage is folded in or handed on | | text | the Steering Decision folding it in, by its Name, or the design or follow-up it was handed on to |
| User's Words | false | where its Triage is other than open | | text | the user's words giving its latest triage, quoted |

### Triages

The triages the user gives a kept observation, held by its record:

**Reference Key:** Triage \
**Required:** Means

| Triage | Means |
|---|---|
| open | the user has given it no triage, or has chosen to give none yet; it blocks nothing |
| ignored | the user leaves it, and nothing is done |
| folded in | the user takes it into the design, by the steer its Route names |
| handed on | the user hands it on, to the design or the follow-up its Route names |

### Script Checks

**Records:**
  - **Name:** kept-observations-in-their-form \
    **Tests:** each record of a design's Observations stands in this section's record form, its Source naming a Finding of a report standing in the design's folder or an Entry of the design's log, read whenever the design's form is checked and whenever an entry is appended to the design, through its apply as before it, `--log-entry` refusing an entry while a record stands out of that form \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-form`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-form`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

## A Stamp

A stamp lets a later reader tell whether content has changed since a check passed on it, so nothing has to be cleared by hand. It is written as a UTC timestamp and a content hash separated by a space. See example [`§ A Stamp § Example of writing a validation stamp`](#example-of-writing-a-validation-stamp). The fields are:
- **The timestamp.** A date and time as RFC 3339 writes one ([`specs/methodology/external-references.md § External References [Name: RFC 3339]`](/specs/methodology/external-references.md#external-references)), in UTC, to the second, ending in `Z`, as `YYYY-MM-DDThh:mm:ssZ`, so stamps written on different machines compare without a time zone.
- **The content hash.** SHA-256 of the file's text, encoded as UTF-8 with line-feed line endings, after dropping the lines that hold the fields and the sections the form leaves out. Where the form takes in other files beside the one holding the stamp, the hash runs on over each of them in turn after that text, in the sorted order of their paths, each path written from the project's root with forward slashes on a line of its own and followed by the file's text, encoded the same way, a file gone taken as its path alone. It is written as `sha256:` followed by the digest's first sixteen hexadecimal characters, lowercase. The hash detects a change, and is not meant to resist tampering.

The form a stamp is used in names the field holding the stamp, the fields the stamp leaves out and the other files it takes in. The stamp always leaves out its own field, since writing the stamp must not change the hash. It also leaves out any field whose change the check does not concern, as a design document's Validated field leaves out its Status ([`§ A Design Document`](#a-design-document)). It may leave out a section too, its heading through the next heading of its level, but for lines its form keeps, as a design document's stamp leaves out its Design Log Entries but each entry naming a report the validation review reads ([`§ A Design Document`](#a-design-document)). So an entry appended after the stamp leaves it current, unless the validation review reads the report it names. It takes in another file where what the check passed on lies in that file too, as a self-review's stamp over applied work takes in the files the design's changes hold ([`§ A Check's Report § A Report's Stamp`](#a-reports-stamp)).

### Example of writing a validation stamp

#### Example Introductions

**Records:**
  - **Name:** writing-a-validation-stamp \
    **Purpose:** Example to follow \
    **Expected Behavior:** Separate the UTC timestamp from the digest with a space.

#### Specimen

`2026-09-29T14:05:12Z sha256:3f9a0c1b2d4e5f60`

## A Follow-up

A follow-up records work on the specs, the code or the working files that should be done and is not yet, with enough context for someone arriving cold to take it up. It is kept until the work is done, however many changes pass in between, so nothing that should be worked is lost. A follow-up is written, or amended, only once the user approves its text, shown first. `.ai/follow-ups.md` opens with a short header naming what the file holds and citing this file. The follow-ups follow that header. Each follow-up sits under a priority heading:
- `## High`, the work to take up next;
- `## Medium`, which waits until High is settled;
- or `## Low`, worth doing once nothing more pressing is open.

Each follow-up holds these parts, in this order:

**Reference Key:** Part \
**Required:** Form, Required, Holds

| Part | Form | Required | Default Value | Holds |
|---|---|---|---|---|
| Name | a `###` heading, a kebab-case slug ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)) | true | | the name the follow-up is referred to by |
| Status | a `**Status:**` field | true | | where the follow-up is in this section's life cycle |
| Category | a `**Category:**` field | true | | what kind of gap it is, such as under-developed, stale wording, a missing citation, or an open scope decision |
| Location | a `**Location:**` field | true | | the file, section or files it concerns |
| Body | prose | true | | the work and the context needed to take it up, stated in the follow-up itself or as operative files to read fresh, never as a file under `.ai/tmp/`; and, where known, what found it, naming the design that handed the work on where one did |

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| not-started | recorded, and not yet taken up | true | false |
| in-progress | taken up, usually as a design document | false | false |
| done | resolved, and removed from the file | false | true |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| not-started | in-progress | the work is taken up |
| in-progress | not-started | [`§ A Design Document § The States It Moves Through [States.State: abandoned]`](#the-states-it-moves-through) of the design document taking it up is entered |
| in-progress | done | the change that resolves it lands |
| in-progress | done | the user decides nothing needs to change |
| not-started | done | a change made for another reason resolves it |
| not-started | done | the user decides nothing needs to change |
