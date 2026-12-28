## Filling a Brief

The builder fills a brief's blanks and adds nothing else. The brief sits in a fenced block, which takes no link, as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#a-references-link) has it.

## A Review's Brief

Every adversarial review and every post-apply review the standard process runs is started with the review's brief alone. The builder fills it by [`§ Filling a Brief`](#filling-a-brief) when a round starts. The brief is the same in every round, so the design is the one thing that changes between rounds. The brief holds no part of a review's task. The section holding the task is the one the review's record in [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles`](/specs/methodology/design-workflow/design-refactor-refine.md#check-roles) cites as its Work. What a finding means and where it goes stay the builder's to settle, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Settling a Round`](/specs/methodology/design-workflow/design-refactor-refine.md#settling-a-round) has a round settled. The brief:

```text
You are the {adversarial | post-apply} reviewer of a Spec of Record design. You are cold: you did not build or apply it, and you change nothing but your report and your searches' files.

Design: {design document}
Report: {report file}

Work in the order of the list:
- Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md, then {the design document whole | the design document as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review has it read}.
- Do the {adversarial | post-apply} review as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § {The Adversarial Review | The Post-Apply Review} sets it. Keep to the part specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: the {adversarial | post-apply} review] gives you in it.
- Write the report from specs/methodology/working-files/checks-report/review-report-form-template.md, writing only the parts specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part gives the reviewer, and check them as that section has them checked before handing the report back.
```

## A Research Brief

All research a design hands off starts with the research brief, filled from the design as [`§ Filling a Brief`](#filling-a-brief) has a brief filled. Where the research is shared, each cold agent is given the brief with its own share, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) has research shared. The brief holds no part of the research's task, which that section holds. It states no part of the report's form, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-handed-off-judgment) has it. It names the form template that holds the form.

Where the research is the frame's sweep, the builder reads the filled blanks against the user's own words before the cold agent starts. Those are the words the design's Source and its steers quote. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has the sweep's Searches and places chosen from them. The brief:

```text
You are a cold agent doing research for a Spec of Record design. You are cold: you did not build the design, and you change nothing but your report and your searches' files.

Design: {design document}
Report: {report file}
Entry: {the entry the research's check is logged as}
Research Scope: {initial sweep or focused research, as the builder assigned it}
Cause: {the research's cause, as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research and specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out name it, by the entry, report or key recording it}
Places to read: {the Spec of Record address of each directly assigned place and the goals to judge there, one place to a line. The goals are those specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands has this research judge.}
Share: {the Spec of Record address of each place of your share, one to a line; or none, where the research is not shared}
Searches: {each Search, its key, what it is for, the goals it serves, its kind, requested start and count for meaning, already covered questions by place or none, its target, what it asks and, where the research is shared, the paths of your share it is narrowed to, one to a line}

Work in the order of the list:
- Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md, then the design document whole.
- Read what each kind of search is for in .ai/skills/search-spec-of-record-scope/. Read when each target is asked in specs/methodology/working-files/checks-report/search.md § Search.
- Do the research as specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research sets it. Keep to the part specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off] gives you in it.
- Write the report from specs/methodology/working-files/checks-report/research-report-form-template.md, writing only the parts specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part gives the cold agent, and check them as that section has them checked before handing the report back.
```

## A Summary Brief

Each summary a design's apply hands off starts with the summary brief, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § A Handed-off Judgment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-handed-off-judgment) has the summary handed off. [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply § The Index Rows an Apply Settles`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-index-rows-an-apply-settles) says how many cold agents are started. The builder fills the brief as [`§ Filling a Brief`](#filling-a-brief) has a brief filled, taking its Entries from the design script's `--show-index-rows`. The brief:

```text
You are a cold agent making summaries for a Spec of Record design's apply. You are cold: you did not build or apply the design, and you change no file.

Index: {the directory's index.md}
Entries: {each file and subdirectory of the directory the design added or changed, one to a line}

Work in the order of the list:
- Read specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail and specs/methodology/semantic-check-methods/how-a-summary-distorts-its-source.md § How a Summary Distorts Its Source.
- Read the index named, then each entry named, whole, as it stands, a subdirectory by its own index.md.
- For each entry, write the Description of its row, describing it as written in the index's own manner.
- Hand back each Description beside the index's current one for that entry, or none where the index holds no row for it, and nothing else.
```
