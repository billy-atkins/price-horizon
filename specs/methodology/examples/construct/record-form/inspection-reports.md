## Inspection Reports

### Example of recording defects in an inspection

#### Example Introductions

**Records:**
  - **Name:** inspection-reports \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each inspector and each defect is a record written inside the report holding it, under a field that cites the record's type.

#### Worked Example

An inspection report's record type has a field holding one record of another type and a field holding a list of records. One nested record ends with a list of plain items. One report holds more than one list, in the order its type gives them. Each type is declared once, in a section of its own. The example is written whole, as a file would hold it:

```markdown
## Inspector

The inspector who signed a report. Its records sit only where a report's Inspector field holds one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Inspectors \
**Reference Key:** Badge

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Badge | true | true | | text | the badge number the inspector signs with |
| Name | false | true | | text | the inspector's name as the register holds it |

## Defect

A defect an inspection found. Its records sit only where a report's Defects field holds them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Defects \
**Reference Key:** Code

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Code | true | true | | text | the defect's code in the inspection standard |
| Severity | false | true | | "minor", "major", "critical" | how serious the defect is |
| Photos | false | false | none | text | a list, the file name of each photo taken of it |

## Inspection Report

A report an inspector files after inspecting a site. Its records sit in this spec.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Inspection Reports \
**Reference Key:** Report

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Report | true | true | | text | the report's number |
| Site | false | true | | text | the site inspected |
| Inspector | false | true | | `§ Inspector` | the inspector who signed it, one record |
| Defects | false | false | none | a list of `§ Defect` | the defects found, each a record |
| Actions | false | false | none | text | a list, each action the site must take |

## Inspection Reports

**Records:**
  - **Report:** IR-1041 \
    **Site:** Northgate depot \
    **Inspector:**
      - **Badge:** 2231 \
        **Name:** Dana Okafor

  - **Report:** IR-1042 \
    **Site:** Riverside yard \
    **Inspector:**
      - **Badge:** 1187 \
        **Name:** Luis Ferreira

    **Defects:**
      - **Code:** D-14 \
        **Severity:** major \
        **Photos:**
          - riverside-d14-east.jpg
          - riverside-d14-west.jpg

      - **Code:** D-31 \
        **Severity:** minor

    **Actions:**
      - fence the east gate
      - file the repair order for D-14
```

The Inspector field holds one record. Its Values is the citation of the Inspector type's definition. The Defects field holds a list of records. Its Values is `a list of`, then the citation of the Defect type's definition. Neither type has a record section, and no Values cites one, so nothing bars either type from nesting. Each record nests as [`specs/methodology/modeling-constructs.md § Constructs § Record Form § Held by Value`](/specs/methodology/modeling-constructs.md#held-by-value) has a record held by value.

Defect D-14 of report IR-1042 ends with its Photos, a list of plain items. The report itself holds two lists, Defects and then Actions, in the order the Inspection Report type gives them. Each list stands two spaces beyond its key.

Blank lines fall as [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) has them. In the specimen, one stands between the records of the two reports and one between the records of the two defects. In report IR-1042, one stands before the Defects field and one before the Actions field.
