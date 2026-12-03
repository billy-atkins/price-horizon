## Implementation Conformance

### Example of finding a unit without a spec reference

#### Example Introductions

**Records:**
  - **Name:** implementation-conformance \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each governed unit carries a first-line reference to an existing spec section.

#### Worked Example

A rule of code carrying out the specs in a methodology the example invents, with the script check reading the code for it standing under it, written whole as a file would hold it:

```markdown
## Annotated Units

Each unit of the governed code carrying out a spec names the section it carries out, on the unit's first line, so a reader of the code finds the promise it keeps.

### Script Checks

**Records:**
  - **Name:** unit-names-its-spec \
    **Tests:** each governed unit has an annotation at its start naming an existing section, as the Annotated Units rule has it \
    **Reads:**
      - `application-specs`
      - `code`

    **Carried Out By:**
      - `.ai/skills/verify-depot-code/` `--check-unit-annotations`
```

The unit of the invented skill's script carrying the check out:

```python
# @canon-spec specs/methodology/depot-code.md § Annotated Units § Script Checks [Name: unit-names-its-spec]
def annotation_findings(root, sections):
    for unit in governed_units(root):
        target = annotation_at_start(unit)
        if target is None or target not in sections:
            yield unit.path, unit.line, "expected a first-line reference to an existing section"
```

The rule guards that code carries out what the specs state, so its check falls in implementation conformance, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. The area's link is the annotation, held where the unit it marks starts: the governed code's annotations the check reads, and the one on the script's unit carrying the check out. The check stands under the rule the annotation keeps. It reads the governed code and the application specs its annotations name, so its Reads holds both scopes, and its Carried Out By names the invented skill checking the code.
