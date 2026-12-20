## Principles Held

This check reads the files against the constitutional principles. The reader makes the semantic checks that stand under [`specs/AGENTS.md § Constitutional Principles`](/specs/AGENTS.md#constitutional-principles) and under each principle.

What is easy to miss:
- a unit that was amended and never written again: a clause or a case forced in beside text left as it was, where each sentence reads true on its own. [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) says what a patch is. A targeted run reads each change against what it replaced, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks) asks. It reads so too each case the change decides, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks) asks. A full run has no change to compare against, and reads the unit as it stands, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks) asks;
- a rule below the principles that relaxes one by an exception for its own case and names no principle.
