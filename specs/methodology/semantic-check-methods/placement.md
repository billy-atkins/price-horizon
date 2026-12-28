## Placement

This check reads whether each file sits where the rules of placement put it, and is named as they name it.

For the application's project structure, trace each capability to its responsible projects and tests. Check their locations against the stack's code roots. Compare the stated build, runtime, release and contract boundaries with the technical specs for that capability. Judge the arrangement the engineer chose by [`specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`](/specs/methodology/spec-placement/product-module.md#project-structure).

[`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives an audit's reader what it is handed for this check. In a targeted audit, a part of a file the change wrote may stand in the whole file's place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it. What each reader reads and judges is as [`§ Placement § What the Reader Judges`](#what-the-reader-judges) decides.

Examples of placement errors follow.

**Reference Key:** Error \
**Required:** Rule

| Error | Rule |
|---|---|
| A bare filename used for one file when another directory uses the same name | [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) |
| A path used for a kind of file | [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) |
| An open question in the wrong area or at a level that cannot cover its impacts | [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question) determines which dependencies the owner can refer to and which must cite the question. |

A file can be in the right place while its account of current behavior is wrong. The checks of the claims, examples and unresolved intent belong to [`specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency`](/specs/methodology/semantic-check-methods/counterpart-currency.md#counterpart-currency) and [`specs/methodology/semantic-check-methods/scenario-coverage.md § Scenario Coverage`](/specs/methodology/semantic-check-methods/scenario-coverage.md#scenario-coverage).

### What the Reader Judges

In an audit of `application-specs`, compare each optional skill description with the stack's own terms for the same parts, technologies and work under [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills). A description may introduce a task. Compare it wherever the same task is named elsewhere, including another description. Different tasks can share a technology. Leave the project's choices and procedures to the project.

The reader answers these questions.
- **For an audit?** Whether the reader reads for an audit.
- **Skill description handed?** Whether the assigned unit is an authoring skill description in the application stack.
- **A changed part handed?** Whether the audit hands the reader a part of the file the change wrote, in the whole file's place.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** For an audit?, Skill description handed?, A changed part handed?

| For an audit? | Skill description handed? | A changed part handed? | Reads | Judges |
|---|---|---|---|---|
| false | - | - | a directory together with its `index.md` and every file in it | where each file sits and how it is named |
| true | true | - | the description with its assigned stack passages | agreement of terms under this section's comparison rule |
| true | false | false | the file and its assigned context | where the file sits and how it is named |
| true | false | true | the changed part and its assigned context | whether the change affects where the file belongs or how it is named |
