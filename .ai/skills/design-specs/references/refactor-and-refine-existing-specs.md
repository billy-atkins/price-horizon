# Refactoring and refining existing specs

These are the steps a Refactor and Refine cycle (`specs/methodology/glossary/glossary.md`) over the canon's specs or the application's owes beyond the Workflow of `.ai/skills/design-specs/SKILL.md`. They are read at `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`. `.ai/skills/design-specs/SKILL.md § Workflow § Fork on the kind of specification` says how they join the Workflow. Each judgment a step hands off has its report taken up, stamped and logged by `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § A Cold Agent's Report`.

## Workflow

**One kind, the whole or a part.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, a cycle covers one kind of specification, the canon's or the application's. The cycle covers all of that kind's specs, or a part named in its design frame's Scope, such as a domain, or a rule's file and the skills citing it. Its baseline and sweep then cover that part. If the user requests a cycle over both kinds, propose two linked designs, as `specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds` has such a change split. The canon's design comes first. The application's design is spawned by it and names it in Depends On Designs. The application's then waits for the canon's, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has a blocked design wait. Propose that pair to the user as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.

**Start from a baseline commit.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, record in the design frame's Scope the commit the cycle starts from, never a copy of the specs. Check the record as you run `--show-refactor-and-refine-of-existing-specs` by `§ Workflow § Show What the Cycle Changed`: give it the commit read from the Scope, since the action takes the commit you give and reads no design. Every review diffs the work against that commit with `git diff <baseline> -- specs .ai/skills` and reads an original with `git show <baseline>:<path>`.

A cycle may carry out what canon designs handed on in their Impact on the Application Specs. Copy that hand-off whole into the cycle's design as you create it, because the folder of a finished design is deleted with its reports, as `specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What` has it.

**Sweep the baseline, and wide.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Frame the change`, research the sweep over the files as they stand at the baseline, handed off as `specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Researching the Sweep` has research handed off. The cold agent reads them fresh rather than recalling an earlier survey, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh` has it. For each placement rule, the agent works out what its words require of the files, and reports each file that does not meet it.

For each file or section that moves or goes, choose Searches finding every reference to it:
- a search for its citers in the committed files at the baseline;
- a search for its citers in the working files, whose results take in a same-file reference, which gives no path.

Take in the research as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Draw the move map from it before stating the steps: each reference in the files the move reaches, by file and line, and where it goes. A reference in a working file the move leaves stale is rewritten as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Stale Reference` has a stale reference handled, and the design names none.

**Take each change to what the specs state to the user.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Record each steer and apply it`, take these to the user:
- content removed;
- an entry a gathered file held, stated at its home;
- an open question's provisional answer;
- a disagreement found between two passages.

Ask each as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked. Take in the user's answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Each changes what the specs state, which a Refactor and Refine cycle leaves as it is (`specs/methodology/glossary/glossary.md`). So each is recorded as the user's steer, as `specs/methodology/working-files/steering-decision.md § Steering Decision` has one. A change to where a passage sits or how it reads stays your call, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides § The Builder's Calls [Call: where a passage sits and how it reads]` has it.

**Check a gathered file entry by entry.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Find the fact's existing home`, run the check before a file that gathers what other files state, such as a table of constraints, is moved or removed. A cold agent checks each entry against the home the entry cites, giving a verdict and a quote for each. The check is a cold agent's because whether an entry is stated there is judgment, a judgment the builder hands off (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`). Take its report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Settle each entry by `§ What Becomes of a Gathered Entry`.

**Check the plan against the baseline.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Verify mechanically`, run `--check-cited-headings` on the design before each validation, where a move's steps name old paths that resolve at the baseline. Those old paths go on resolving once the apply has moved them, since the check then reads the last commit, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read` has it. Take in what the check reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Build moved text from the baseline.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Write the text in the form the rules give it`, copy a moved passage from the baseline's own text, never retyping it. Raise or lower its headings as its new place needs. `--show-refactor-and-refine-of-existing-specs` checks this as `§ Workflow § Show What the Cycle Changed` has it run, since it lists each line the copying lost or changed.

**Choose the construct again.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Check whether a construct applies before writing prose`, weigh again the prose holding a required script input or additional routing conditions. `specs/methodology/modeling-constructs.md § When to Use Which` decides its construct. Fold prose adding conditions to a construct into that construct. Choose the construct again where the combined logic fits another better. A Decision Table whose later conditions turn out to make sense only once an earlier one has been answered, say, is written as `specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Tree of Questions` has one written.

A construct can expose a combination of conditions the baseline's text never settled. That combination is a decision about what the specs state, so it goes to the user, or is recorded as `specs/methodology/spec-placement/open-question.md § Open Question` has an open question, never filled in as craft. Prose disagreeing with the construct it joins is a disagreement between two passages, and goes to the user before the merge. Ask each as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides` has a call asked.

Whether the construct states exactly what the text it replaces stated is judgment, a judgment the builder hands off (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`). So a cold agent checks both ways against that text at the baseline. It checks that every outcome the text gave survives, and that the construct states none the text did not. Take its report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Refine the prose.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Strip drafting residue, and write clearly`, reword a passage that can state the same in plainer words, or in an order a reader follows more easily, toward the prose `specs/methodology/spec-style/clear-prose.md § Clear Prose` describes, never changing what it states. Split a sentence holding several cases, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact § One Case to a Sentence` has it. Whether a rewording states what the passage did is judgment, a judgment the builder hands off (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § Check Roles [Check: a judgment the builder hands off]`). A cold agent compares each rewording with its text at the baseline, and confirms it states the same. The agent runs at the apply, once the rewordings are written, and takes each from the diff of the written files against the baseline. Take its report in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Check the rewritten references.** Within `.ai/skills/design-specs/SKILL.md § Workflow § Check what you wrote, then the post-apply review, the audit and the commit`, once every reference the move map lists is rewritten, run `--check-cited-headings` on each file the apply wrote, read as it stands, where each reference then resolves. Take in what the check reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

### Show What the Cycle Changed

Within `.ai/skills/design-specs/SKILL.md § Workflow § Check what you wrote, then the post-apply review, the audit and the commit`, run `--show-refactor-and-refine-of-existing-specs <baseline>`. Run it at writing, once the design's changes are written and before the post-apply review, and again after each change written in answer to a finding or the user's feedback. Take in what it lists as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Trace each line it lists, and record the traces as `specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: cycle's changes]` has them recorded:
- A line repeated is a second home, as `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has it, unless it repeats by design, such as a reference back to a diagram.
- Each line lost or new traces to a steer, the move map, a rewording or a construct chosen again.
- A rewritten reference shows as one line lost and one line new.

## What Becomes of a Gathered Entry

Check each disposition against the home, the mechanism search, any open question and the follow-up record. Compare the result with the applicable row before making the change.

What becomes of an entry of a gathered file is decided by its answers to the questions:
- **Stated at its home?** Whether the home the entry cites states it, by the cold agent's verdict.
- **Enforced by a mechanism?** Whether something already holds the files or the product to the entry, such as a script check, a semantic check or a database's constraint. You find it by a search.
- **An open question?** Whether what the entry states is not yet decided.
- **Held by a follow-up?** Whether an entry of `.ai/follow-ups.md` already holds its work.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stated at its home?, Enforced by a mechanism?, An open question?, Held by a follow-up?

| Stated at its home? | Enforced by a mechanism? | An open question? | Held by a follow-up? | The entry |
|---|---|---|---|---|
| true | - | - | - | needs nothing |
| false | true | - | - | is stated where the mechanism lives |
| false | false | true | - | is recorded at its home as `specs/methodology/spec-placement/open-question.md § Open Question` has one |
| false | false | false | true | is recorded in the design's Out of Scope, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has an item |
| false | false | false | false | is recorded in the design's Out of Scope, as `specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document` has an item. It is also handed on by `.ai/skills/design-specs/SKILL.md § Workflow § Decide whether the problem blocks delivery` |
