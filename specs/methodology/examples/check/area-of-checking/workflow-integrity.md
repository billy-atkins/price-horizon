## Workflow Integrity

### Example of checking whether a design is ready for approval

#### Example Introductions

**Records:**
  - **Name:** workflow-integrity \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each step of a design ready for approval names the files it changes.

#### Worked Example

The example invents a methodology with a rule of when a design may go to approval. The script check that reads the design stands under the rule. The example is written whole, as a file would hold it:

```markdown
## Ready for Approval

A design goes to approval only once each of its steps names the files it changes. The approver then sees the whole of what the design will touch before saying yes.

### Script Checks

**Records:**
  - **Name:** steps-name-their-files \
    **Tests:** each step of a design going to approval names the files it changes, as this section has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - `.ai/skills/plan-depot-changes/` `--check-plan-steps`
```

The unit of the invented skill's script that carries out the check:

```python
# @canon-spec specs/methodology/depot-changes.md § Ready for Approval § Script Checks [Name: steps-name-their-files]
def plan_step_findings(design):
    """Each step of the design names the files it changes."""
    return [(design.path, step.line, f"the step {step.name} names no file it changes") for step in design.steps if not step.files]
```

The rule guards that a design moves through its work validly. Its check falls in workflow integrity, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. A design is a working file, so the check's Reads holds `working-files`. The record does not say when the check runs, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has it. In the invented methodology, the workflow step that sends a design to approval runs the check and cites its record. The script's unit cites the record too.
