---
name: manage-follow-ups
description: Show, check and change the to-dos in .ai/follow-ups.md, with or without an active design. Use when the user asks what is left to do, or asks to add, amend, remove or tidy a to-do. Use it too when a design hands on work to take up later, when work about to start may already stand on the list, or when a check reports the list's Markdown schema broken.
---

# Managing follow-ups

## Workflow

Use `python .ai/skills/manage-follow-ups/scripts/manage-follow-ups.py` from the project root as `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill` directs. The script handles all file operations under `specs/methodology/working-files/follow-up.md § A Follow-up`.

### Read or check

Use `--show-follow-ups [NAME]` to read the list or one named item. Run `--check-follow-ups` under `specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]`. Assess the output under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`.

### Decide what belongs on the list

Take in the user's request, and each answer the user gives in this step, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Apply `specs/methodology/working-files/follow-up.md § A Follow-up` to the proposed change. Could someone new tell what the work is, where it belongs and which design handed it on, if any? Clarify missing context and the intended boundaries of any unclosed example with the user. For removal, identify whether the user requested deletion or the work was resolved.

Before approval, run the proposed change with `--preview` and the current revision. The script formats each supplied body under `specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text` and shows the resulting list without writing it. Show the user the proposed wording and priority together. Use the approved body exactly as previewed in the write.

### Write an approved change

Use the revision printed by the read or check as `--revision REV` under `specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]`. For the first addition to a missing list use `--revision missing`. The action and the flags each operation takes:

**Reference Key:** Operation \
**Required:** Action, Also Give

| Operation | Action | Also Give |
|---|---|---|
| Add an entry | `--add-follow-up NAME` | `--priority` with the approved priority, `--category TEXT`, `--location TEXT` and `--body TEXT` |
| Amend an entry | `--update-follow-up NAME` | the flag of each part to change: `--status`, `--priority`, `--category`, `--location`, `--body`, or `--rename NEW-NAME` for a new name |
| Remove an entry | `--delete-follow-up NAME` | nothing more |
| Amend or remove one of several entries sharing a name | `--update-follow-up NAME` or `--delete-follow-up NAME` | `--line N`, the line of the entry's heading, and what the amendment or the removal takes |
| Close an example's fence | `--update-follow-up` with no name | `--close-fence-before LINE`, the line the closing fence goes before |
| Restore the introduction | `--update-follow-up` with no name | `--fix-header` |

One write can carry further approved repairs beside its operation:
- `--fix-header` restores the introduction.
- `--repair` corrects one entry. Repeat it for each entry, never for a second correction of the same one. It takes a JSON object holding the entry's `name` and each field to change. The object's `line` is needed only where several entries share the name. It is the line of the entry's heading in the list as you read it, before the write.

Assess the result under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Explain any refusal. If the revision changed, read the current list and reassess the proposed text under `specs/methodology/working-files/follow-up.md § A Follow-up`.

### Record a design handoff

Follow `specs/methodology/working-files/design-log-entry.md § Design Log Entry`. Pass the recorded choice to the approved write with `--handoff DESIGN_PATH handoff-chosen-N`. Once the write is made, log the entry that section has for a handoff placed. The design script checks the placement as it logs the entry. Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.
