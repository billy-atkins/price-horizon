## Model Semantics

### Example of a missing Monday shift

#### Example Introductions

**Records:**
  - **Name:** duplicate-only-rota \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Every scheduled shift has one named crew. \
    **Warning Sign:** Monday is on the schedule and absent from the rota, yet the duplicate check passes. \
    **Consequence:** No crew has the Monday assignment.

#### Rota Under Test

The schedule requires Monday and Tuesday. The submitted rota lists Tuesday once with Crew B. Its rows have no duplicate, so the duplicate-only check returns no finding.

### Example of checking the complete rota

#### Example Introductions

**Records:**
  - **Name:** complete-rota \
    **Purpose:** Example to follow \
    **Expected Behavior:** Every scheduled shift has exactly one assigned crew and every rota row corresponds to a scheduled shift.

#### Worked Check

The example invents a methodology, and a file of it that defines a construct. The file states a rule of the construct's soundness. The script check that holds each instance to the rule stands under it. The example is written whole, as a file would hold it:

```markdown
## Shift Rota

A rota assigns each shift of a week to one crew. The weekly schedule supplies the required shifts, independently of the rota's rows. Each row names a shift the schedule requires. No shift is assigned twice. A crew reading the rota then finds one answer for the shift it asks about.

### Script Checks

**Records:**
  - **Name:** shift-assigned-once \
    **Tests:** each required shift has exactly one row with one named crew, and each row names a required shift, as this section has it \
    **Reads:**
      - `canon-specs`
      - `application-specs`

    **Carried Out By:**
      - `.ai/skills/check-depot-files/` `--check-shift-rotas`
```

The unit of the invented skill's script that carries out the check:

```python
# @canon-spec specs/methodology/rotas.md § Shift Rota § Script Checks [Name: shift-assigned-once]
def rota_findings(root):
    for path, rota in rotas(root):
        required = set(scheduled_shifts(rota.week))
        rows = rota.rows
        for shift in sorted(required | {(row.get("Shift") or "") for row in rows}):
            assigned = [row for row in rows if (row.get("Shift") or "") == shift]
            if shift not in required or len(assigned) != 1 or not (assigned[0].get("Crew") or "").strip():
                yield path, rota.line, f"invalid assignment for {shift}"
```

The rule guards that a construct's instance is complete and unambiguous. Its check falls in model semantics, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. The check stands under the construct's definition, and that place links it to what it checks. A rota may stand in the methodology's worked examples or in the application specs, so the check's Reads names both scopes. The script's unit cites the check's record.
