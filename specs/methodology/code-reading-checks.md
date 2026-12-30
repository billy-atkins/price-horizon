## Code Reading Checks

The table gives each check [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) makes of an implementation, how it is made and the rule it enforces. A flag named under How is one of that skill's script. Where Reads Changes is `true`, a run reading a change also reads each unit the change wrote against the text it replaced.

**Reference Key:** Check \
**Required:** How, Reads Changes, Enforces

| Check | How | Reads Changes | Enforces |
|---|---|---|---|
| Annotations | `--check-annotations`, then reading | false | [`specs/methodology/code.md § Citing the Specs From Code`](/specs/methodology/code.md#citing-the-specs-from-code) and [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack) |
| Governed code and wiring | reading, from `--list-candidates` | false | [`specs/methodology/code.md § Governed Code and Wiring Code`](/specs/methodology/code.md#governed-code-and-wiring-code) |
| Tests | reading | false | [`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests) |
| American English in code | reading | false | [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) |
| Revise, Never Patch | reading, by [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: unit-reads-as-written]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks). A run reading a change also reads by [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: change-revised-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks). It reads each fix by [`specs/methodology/rule-checks/revise-never-patch.md § Revise, Never Patch § Semantic Checks [Name: case-decided-whole]`](/specs/methodology/rule-checks/revise-never-patch.md#semantic-checks) too | true | [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) |
| Do the Least That Reaches the Goal | reading, by [`specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md § Do the Least That Reaches the Goal § Semantic Checks [Name: unit-has-no-excess]`](/specs/methodology/rule-checks/do-the-least-that-reaches-the-goal.md#semantic-checks) | false | [`specs/AGENTS.md § Constitutional Principles § Do the Least That Reaches the Goal`](/specs/AGENTS.md#do-the-least-that-reaches-the-goal) |
| The technical overview's account of the code | reading | false | [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) |
