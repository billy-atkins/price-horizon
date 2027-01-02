---
name: ensure-spec-format
description: Check or correct formatting in the Spec of Record canon, application specs or selected files. Use for line endings, blank lines, list indentation and markers, tabs, field breaks and spacing, curly marks, the order of Sources and Diagrams lists, the spacing of addresses and annotations, and checkout protection.
---

# Checking and correcting spec formatting

## Workflow

### Select the files

Run `python .ai/skills/ensure-spec-format/scripts/ensure-spec-format.py` from the project root under `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`. Choose `--scope canon-specs`, `--scope application-specs`, `--scope specs` or `--files PATH ...` under `specs/methodology/spec-style/formatting.md § Formatting`. For a design, pass only the authorized files. Name no working file: the script refuses the whole selection. For an external exclusion add `--exclude PATH "line-endings, tabs"` with the required names under `specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions`.

### Check or correct

Use `--check-format` for a preview or `--fix-format` for an authorized repair. Use `--check-checkout` to check Git attributes and stored line endings separately under `specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text`. Report the totals, each place left as written with its line and cause, and any files that need renormalization in Git. A place left as written keeps no correction from the rest of its file, as `specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules` has it. The script leaves the index untouched. Leave a judgment about meaning to the author.

## What the script checks

**Reference Key:** Check \
**Required:** Enforces

| Check | Enforces |
|---|---|
| Selection | `specs/methodology/spec-style/formatting.md § Formatting` |
| Corrections | `specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules` |
| Exclusions | `specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions` |
| Delivery and checkout | `specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text` |
