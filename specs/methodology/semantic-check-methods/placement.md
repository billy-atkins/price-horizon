## Placement

This check reads whether each file sits where the rules of placement put it, and is named as they name it.

For the application's project structure, trace each capability to its responsible projects and tests. Check their locations against the stack's code roots. Compare the stated build, runtime, release and contract boundaries with the technical specs for that capability. Judge the arrangement the engineer chose by [`specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure`](/specs/methodology/spec-placement/product-module.md#project-structure).

[`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives an audit's reader what it is handed for this check. In a targeted audit, a part of a file the change wrote may stand in the whole file's place, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has it. What each reader reads and judges is as [`§ Placement § What the Reader Judges`](#what-the-reader-judges) decides.

What is easy to miss:
- one particular file named by a bare filename that another directory also uses, against [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference);
- a kind of file named by a path, against [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference);
- an open question recorded in a file that cannot refer to everything it affects, against [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question);
- a spec of a system that already exists saying what its author intended. [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question) has such a spec say what is built, and record a suspected defect as an open question.

### What the Reader Judges

What a reader reads and judges is decided by the questions:
- **For an audit?** Whether the reader reads for an audit.
- **A changed part handed?** Whether the audit hands the reader a part of the file the change wrote, in the whole file's place.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** For an audit?, A changed part handed?

| For an audit? | A changed part handed? | Reads | Judges |
|---|---|---|---|
| false | - | a directory together with its `index.md` and every file in it | where each file sits and how it is named |
| true | false | what the reader is handed | where the file sits and how it is named |
| true | true | what the reader is handed | only whether what the part now says leaves the file where it no longer belongs or under a name it no longer fits. The reader does not judge the rest of the file |
