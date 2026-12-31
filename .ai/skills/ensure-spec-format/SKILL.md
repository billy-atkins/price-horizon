---
name: ensure-spec-format
description: Check or correct formatting in the Spec of Record canon, application specs or selected files. Use for line endings, blank lines, list indentation, tabs, field breaks and checkout protection.
---

# Checking and correcting spec formatting

## Workflow

### Select the files

Run `python .ai/skills/ensure-spec-format/scripts/ensure-spec-format.py` from the project root under `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`. Choose `--scope canon-specs`, `--scope application-specs`, `--scope specs` or `--files PATH ...` under `specs/methodology/spec-style/formatting.md § Formatting`. For a design, pass only the authorized files. For an external exclusion add `--exclude PATH "line-endings, tabs"` with the required names under `specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions`.

### Check or correct

Use `--check-format` for a preview or `--fix-format` for an authorized repair. Keep saved evidence out of the selection. Use `--check-checkout` to check Git attributes and stored line endings separately under `specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text`. Report the totals, any unresolved locations and any files that need renormalization in Git. The script leaves the index untouched. Leave a judgment about meaning to the author.
