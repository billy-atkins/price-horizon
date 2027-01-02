## Implementation Conformance

### Example of finding a unit without a spec reference

#### Example Introductions

**Records:**
  - **Name:** implementation-conformance \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each governed unit carries a first-line reference to an existing spec section.

#### Worked Example

The example invents a methodology with a rule of how code names the specs it carries out. The example shows the rule and check as excerpts. The rule's Check Reference leads to `Annotated Units` in `specs/methodology/rule-checks/annotated-units.md`.

```markdown
## Annotated Units

Each unit of the governed code that carries out a spec names the section it carries out, on the unit's first line. A reader of the code then finds the promise the unit keeps.

```

The separate file `specs/methodology/rule-checks/annotated-units.md` identifies the rule once for the checks it holds. Its Rule citation leads to `Annotated Units` in `specs/methodology/depot-code.md`.

```markdown
## Annotated Units

### Script Checks

**Records:**
  - **Name:** unit-names-its-spec \
    **Tests:** each governed unit has an annotation at its start naming an existing section, as the governing section has it \
    **Reads:**
      - `application-specs`
      - `code`

    **Carried Out By:**
      - `.ai/skills/verify-depot-code/` `--check-unit-annotations`
```

The unit of the invented skill's script that carries out the check:

```python
# @canon-spec: specs/methodology/rule-checks/annotated-units.md § Annotated Units § Script Checks [Name: unit-names-its-spec]
def annotation_findings(root, sections):
    for unit in governed_units(root):
        target = annotation_at_start(unit)
        if target is None or target not in sections:
            yield unit.path, unit.line, "expected a first-line reference to an existing section"
```

The rule guards that code carries out what the specs state. Its check falls in implementation conformance, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. An annotation links the two, held where the unit it marks starts. Each governed unit's annotation names an application spec, and the check reads it. The script unit's own annotation names the check that unit carries out.

The rule governing annotations cites its checks. The check reads the governed code and the application specs the code's annotations name, so the check's Reads holds both scopes. The check's Carried Out By names the invented skill that checks the code.
