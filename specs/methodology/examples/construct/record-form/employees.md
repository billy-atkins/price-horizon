## Employees

### Example of listing employees under their managers

#### Example Introductions

**Records:**
  - **Name:** employees \
    **Purpose:** Example to follow \
    **Expected Behavior:** The type holds itself through an optional field, so its records nest as a tree and each stands once.

#### Worked Example

An Employee type has an optional Direct Reports field, which holds a list of Employee records. The records of the Employees section then nest as a tree. Each employee's record stands once, beneath their manager's. The example is written whole, as a file would hold it:

```markdown
## Employee

An employee of the depot and, where they manage others, the employees reporting to them. The record of the depot's head sits in this spec, and every other employee's record sits beneath their manager's.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Employees \
**Reference Key:** Employee Number

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Employee Number | true | true | | text | the number payroll knows the employee by |
| Name | false | true | | text | the employee's name as the register holds it |
| Role | false | true | | text | the role they hold |
| Direct Reports | false | false | none | a list of `§ Employee` | the employees reporting to them, each a record |

## Employees

**Records:**
  - **Employee Number:** E-100 \
    **Name:** Priya Natarajan \
    **Role:** depot manager \
    **Direct Reports:**
      - **Employee Number:** E-210 \
        **Name:** Tomasz Nowak \
        **Role:** shift supervisor \
        **Direct Reports:**
          - **Employee Number:** E-311 \
            **Name:** Aisha Bello \
            **Role:** forklift operator

          - **Employee Number:** E-312 \
            **Name:** Marco Rossi \
            **Role:** loader

      - **Employee Number:** E-220 \
        **Name:** Hana Sato \
        **Role:** dispatcher
```

The Direct Reports field cites the Employee type's own definition after `a list of`. The type therefore holds itself, as [`specs/methodology/modeling-constructs.md § Constructs § Record Form § Held by Value`](/specs/methodology/modeling-constructs.md#held-by-value) has it. The field is not required, so a record may leave it absent. The records of the forklift operator, the loader and the dispatcher do, and the tree ends there.

The Employees section's Records holds one item, the depot manager's record. A Spec of Record address names that record by its Employee Number. It reaches every other employee's record through that one.
