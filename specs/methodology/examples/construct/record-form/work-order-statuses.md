## Work Order Statuses

### Example of defining work order statuses

#### Example Introductions

**Records:**
  - **Name:** work-order-statuses \
    **Purpose:** Example to follow \
    **Expected Behavior:** Each status record gives every field the Work Order Status type requires.

#### Worked Example

A product spec defines a work order's statuses as a closed set. A fact takes its values from the set, and a workflow draws on it. The example is written whole, as a file would hold it:

```markdown
## Work Order Status

A status a work order can hold. Each status has a code, which integrations exchange for it. The product owner settles the set of statuses before, and apart from, the workflows that move a work order between them. The status records sit in this spec.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Work Order Statuses \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the status as users read it |
| Description | false | true | | text | what it means for a work order to hold it |
| Is Active | false | false | true | "true", "false" | whether a work order may still be given it |
| Code | true | true | | text | the identifier integrations exchange for it, never changed once published |

## Work Order Statuses

**Records:**
  - **Name:** Open \
    **Description:** raised, not yet given to a technician \
    **Code:** WO-OPEN

  - **Name:** Assigned \
    **Description:** given to a technician to carry out \
    **Code:** WO-ASGN

  - **Name:** On Hold \
    **Description:** paused awaiting parts, retired, no workflow giving it any longer \
    **Is Active:** false \
    **Code:** WO-HOLD

  - **Name:** Completed \
    **Description:** carried out and signed off \
    **Code:** WO-DONE

  - **Name:** Canceled \
    **Description:** withdrawn before it was carried out \
    **Code:** WO-CANC

## Facts

**Records:**
  - **Name:** work order status \
    **Type:** string \
    **Values:** `§ Work Order Statuses` \
    **Means:** the status a work order holds

## Work Order

The workflow of a work order raised through the portal.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Recorded In:** work order status: `§ Facts [Name: work order status]` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| Open | `§ Work Order Statuses [Name: Open]`, waiting in the portal's queue for a dispatcher | true | false |
| Assigned | `§ Work Order Statuses [Name: Assigned]`, its technician notified by the portal | false | false |
| Completed | `§ Work Order Statuses [Name: Completed]` | false | true |
| Canceled | `§ Work Order Statuses [Name: Canceled]` | false | true |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| Open | Assigned | a dispatcher assigns it |
| Open | Canceled | the requester cancels it |
| Assigned | Completed | the technician signs it off |
| Assigned | Canceled | the requester cancels it |
```

The statuses are records, not a Basic Table's rows, since Is Active takes a default and is held to its Values, and Code is unique on its own ([`specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct`](/specs/methodology/modeling-constructs.md#a-tables-construct)). The section titled with the type's name declares the type. The type's Plural Name titles the record section. The type's Reference Key is Name, so a citation of a status gives its Name. Code is never cited. On Hold writes Is Active, since its value differs from the default. The fact's Values cite the record section, so the fact's values are the statuses' Names. The State Machine recorded in the fact uses all but the retired On Hold. Each state's description opens with its status's record, then says what goes on in that state in this workflow.
