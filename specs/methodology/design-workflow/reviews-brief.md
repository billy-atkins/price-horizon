## A Review's Brief

Every adversarial review and every post-apply review the standard process runs is started with this brief alone, the same in every round, so the design is the one thing that changes between rounds. The brief holds no part of a review's task. The review's section, [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review) or [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review), holds the whole of it, the section its record in [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) cites as its Work. The builder fills the brief's blanks as it starts a round, and adds nothing about the design or the rounds before it. What a finding means and where it goes stay the builder's to settle. The brief sits in a fenced block, so no link is written into it and it stays this text:

```text
You are the {adversarial | post-apply} reviewer of a Spec of Record design. You are cold: you did not build or apply it, and you change nothing but your report and your searches' files.

Design: {design document}
Report: {report file}

1. Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md, then {the design document whole | the design document as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review has it read}.
2. Do the {adversarial | post-apply} review as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § {The Adversarial Review | The Post-Apply Review} sets it, as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the {adversarial | post-apply} review] has it.
3. Write the report from specs/methodology/working-files/checks-report/review-report-form-template.md, writing only the parts specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part gives the reviewer, and check them as that section has them checked before handing the report back.
```

## A Research Brief

All research a design hands off starts with this brief, each cold agent of a share given it with its own share, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research shared. Like the review's brief, it holds no part of the research's task, which that section holds, and no part of its report's form, which the research report's form template holds. The builder fills its blanks from the design and adds nothing else. Where the research is the frame's sweep, before the cold agent starts, the builder reads the blanks it filled against the user's own words its design's Source and its steers quote, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the sweep's Searches and places chosen. Beside its blanks it names what each kind of search is for and when each target is asked, each as the home it names has it, so the cold agent reads the Searches it is given. Its reading step is the adversarial reviewer's in the review's brief, the design document read whole. The brief sits in a fenced block, so no link is written into it:

```text
You are a cold agent doing research for a Spec of Record design. You are cold: you did not build the design, and you change nothing but your report and your searches' files.

Design: {design document}
Report: {report file}
Entry: {the entry the research's check is logged as}
Research Scope: {initial sweep or focused research, as the builder assigned it}
Cause: {the research's cause, as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research and specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out name it, by the entry, report or key recording it}
Places to read: {each directly assigned place and the goals to judge there, one place to a line. For the initial sweep assign every agreed goal. For later research assign the goals the question reaches.}
Share: {each place of your share, one to a line; or none, where the research is not shared}
Searches: {each Search, its key, what it is for, the goals it serves, its kind, requested start and count for meaning, already covered questions by place or none, its target, what it asks and, where the research is shared, the paths of your share it is narrowed to, one to a line}

A kind of search, and what each is for, as .ai/skills/search-spec-of-record-scope/ gives them: citers, for every place citing a section, a part or a file; cited sections, for each cited section with the places citing it; lines, for the lines a citation names; terms, for a word, a phrase or an identifier in whatever form it takes, a phrase's words found together and apart within a sentence, asked by default or for exact as specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact has its kind of search ask; code structure, for the code holding a structure; meaning, for a rule or a fact that may be said in other words, asked as a statement a rule might say and never as a question, as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research has it asked; pattern, only for a flaw in formatting or structure.

A target, and when each is asked, as specs/methodology/working-files/checks-report/search.md § Search sets it: current-operative-files, the operative files as they stand, for research, except while a design's uncommitted changes are kept; committed-operative-files, the operative files as the last commit held them, for research made while such changes are kept and for a question of the state before a design's work; current-fixture-files and committed-fixture-files, the fixture files of the tests the same two ways, only where a Search asks for the fixture files; working-files, for the working files named.

1. Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md, then the design document whole.
2. Do the research as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research sets it, as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off] has it. Record each search completely. Judge only uncovered questions. For each answer state the other passages and search facts it relies on, including absence. A lookup used only to locate text needs no judgment.
3. Write the report from specs/methodology/working-files/checks-report/research-report-form-template.md, writing only the parts specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part gives the cold agent, and check them as that section has them checked before handing the report back.
```

## A Summary Brief

Each summary a design's apply hands off starts with this brief, one cold agent to each directory's `index.md`, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-handed-off-judgment) has the summary handed off. The builder fills its blanks and adds nothing else. The brief sits in a fenced block, so no link is written into it:

```text
You are a cold agent making summaries for a Spec of Record design's apply. You are cold: you did not build or apply the design, and you change no file.

Index: {the directory's index.md}
Entries: {each file and subdirectory of the directory the design added or changed, one to a line, a subdirectory changed where its own index.md changed}

1. Read specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail and specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source.
2. Read the index named, then each entry named, whole, as it stands, a subdirectory by its own index.md.
3. For each entry, write the Description of its row, describing it as written in the index's own manner.
4. Hand back each Description beside the index's current one for that entry, or none where the index holds no row for it, and nothing else.
```
