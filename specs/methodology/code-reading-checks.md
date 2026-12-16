## Code Reading Checks

These checks identify the rules enforced when examining an implementation, and the reach each declares, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a reading audit's reach declared.

**Reference Key:** Check \
**Required:** How, Reach, Enforces

| Check | How | Reach | Enforces |
|---|---|---|---|
| Annotations | `--check-annotations`, then reading | `compared` | [`specs/methodology/code.md § Citing the Specs From Code`](/specs/methodology/code.md#citing-the-specs-from-code) |
| Governed code and wiring | reading, from `--list-candidates` | `local` | [`specs/methodology/code.md § Governed Code and Wiring Code`](/specs/methodology/code.md#governed-code-and-wiring-code) |
| Tests | reading | `compared` | [`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests) |
| American English in code | reading | `local` | [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) |
| Revise, Never Patch | reading, by [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/AGENTS.md#semantic-checks), and, where the run reads a change, by [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/AGENTS.md#semantic-checks) and [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/AGENTS.md#semantic-checks), each change read against what it replaced | `local` | [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) |
| The technical overview's account of the code | reading | `compared` | [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) |
