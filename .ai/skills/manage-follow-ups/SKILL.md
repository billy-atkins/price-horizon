---
name: manage-follow-ups
description: List, read, add, update or permanently delete to-dos in .ai/follow-ups.md and check its Markdown schema, with or without an active design.
---

# Managing follow-ups

## Workflow

Use `python .ai/skills/manage-follow-ups/scripts/manage-follow-ups.py` from the project root as `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill` directs. The script handles all file operations under `specs/methodology/working-files/follow-up.md § A Follow-up`.

### Read or check

Use `--show-follow-ups [NAME]` to read the list or one named item. Run `--check-follow-ups` under `specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]`. Assess the output under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`.

### Decide what belongs on the list

Apply `specs/methodology/working-files/follow-up.md § A Follow-up` to the proposed change. Could someone new tell what the work is, where it belongs and which design handed it on, if any? Show the proposed wording and priority together. For removal, identify whether the user requested deletion or the work was resolved.

Clarify missing context and the intended boundaries of any unclosed example with the user. Assess the answer under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`.

### Write an approved change

Use the revision printed by the read or check as `--revision REV` under `specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]`. For the first addition to a missing list use `--revision missing`.
- Add with `--add-follow-up NAME --priority High --category TEXT --location TEXT --body TEXT`. Supply the chosen priority.
- Amend with `--update-follow-up NAME` and the fields to change. Use `--rename NEW-NAME` for a new name. Use `--status STATE` for a change in status.
- Remove with `--delete-follow-up NAME`.
- Select a duplicate by its heading line with `--line N`.
- Close an example with `--update-follow-up --close-fence-before LINE`.
- Restore the introduction with `--update-follow-up --fix-header`.

For additional approved repairs in the same write, include `--fix-header`. Repeat `--repair` for each field correction. Supply a JSON object containing `name`, an optional `line` and the fields to change. Give the original heading lines.

Assess the result under `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`. Explain any refusal. If the revision changed, read the current list and reassess the proposed text under `specs/methodology/working-files/follow-up.md § A Follow-up`.

### Record a design handoff

Follow `specs/methodology/working-files/design-log-entry.md § Design Log Entry`. Pass the recorded choice to the approved write with `--handoff DESIGN_PATH handoff-chosen-N`. Use the resulting revision to verify the placement.
