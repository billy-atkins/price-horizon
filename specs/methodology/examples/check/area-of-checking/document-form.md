## Document Form

### Example of checking the form of a due date

#### Example Introductions

**Records:**
  - **Name:** document-form \
    **Purpose:** Example to follow \
    **Expected Behavior:** The check reports a Due Date field whose date is written in the wrong form.

#### Worked Example

The example invents a methodology with a style file. The file states a rule of a field's form. The example shows the rule and check as excerpts. The rule's Check Reference leads to `Due Dates` in `specs/methodology/rule-checks/due-dates.md`.

```markdown
## Due Dates

A work order's Due Date field holds a calendar date written year, month and day, as in `2026-11-02`. It never holds a weekday or a date relative to another. Every reader and every script then reads the same day from it.

```

The separate file `specs/methodology/rule-checks/due-dates.md` identifies the rule once for the checks it holds. Its Rule citation leads to `Due Dates` in `specs/methodology/work-orders.md`.

```markdown
## Due Dates

### Script Checks

**Records:**
  - **Name:** due-date-written-whole \
    **Tests:** every Due Date field holds a date written year, month and day, as the governing section has it \
    **Reads:**
      - `application-specs`

    **Carried Out By:**
      - `.ai/skills/check-depot-files/` `--check-due-dates`
```

The unit of the invented skill's script that carries out the check:

```python
# @canon-spec: specs/methodology/rule-checks/due-dates.md § Due Dates § Script Checks [Name: due-date-written-whole]
def due_date_findings(root):
    """Every Due Date field holds a date written year, month and day."""
    return [(path, line, "a Due Date not written year, month and day")
            for path, line, value in due_date_fields(root) if not WHOLE_DATE.fullmatch(value)]
```

The rule guards the shape of a field's text. Its check falls in document form, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. The rule identifies its checks at the point of use. A reader applying the rule need not read how it is tested. A script decides the date's form from the files alone, so the check is a Script Check. Its record gives the fields every check gives and no other.

The script's unit cites the check's record, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has it. The citation opens with the path of the invented file holding the check. A reader of the script then finds which check the unit carries out.
