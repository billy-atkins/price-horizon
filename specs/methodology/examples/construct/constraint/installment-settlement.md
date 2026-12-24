## Installment Settlement

### Example of settling a payment up to the amount due

#### Example Introductions

**Records:**
  - **Name:** installment-settlement \
    **Purpose:** Example to follow \
    **Expected Behavior:** A payment preserves the amount already paid and caps the result at the amount due.

#### Worked Example

A payment settles one of a schedule's installments. The Constraint's invariant bounds the paid amount. The Constraint's postcondition compares the result with the amount paid before settlement. The example is written whole, as a file would hold it:

```markdown
## Installment Settlement

A payment received, settled against its installment up to what is due.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - installment
  - payment

**Output:**
  - installment

**Runs When:** a payment is received

| Step | Action |
|---|---|
| 1 | Set installment.paid to min([installment.paid + max([payment, 0]), installment.due]) |
| 2 | End |

## Settlement Rules

What holds of a schedule's installments as payments settle them.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

| Constraint | Applies To | Enforced By |
|---|---|---|
| every i in installments satisfies i.paid <= i.due | always | `§ Installment Settlement [Step: 1]` |
| installment.paid >= paid before | after `§ Installment Settlement` | `§ Installment Settlement [Step: 1]` |

## Facts

**Records:**
  - **Name:** installments \
    **Type:** list<context<due: number, paid: number>> \
    **Means:** the schedule's installments, each with what it is due and what has been paid of it

  - **Name:** installment \
    **Type:** context<due: number, paid: number> \
    **Means:** the installment a payment settles, initially paid at most what is due

  - **Name:** payment \
    **Type:** number \
    **Means:** the amount tendered, a nonpositive amount leaving settlement unchanged

  - **Name:** paid before \
    **Type:** number \
    **Means:** what the installment had paid as the settlement began
```

For an installment with 20 paid and 100 due, a payment of 90 brings the paid amount to 100. A payment of zero or −5 leaves it at 20.

### Example of relying on a nightly total after settlement

#### Example Introductions

**Records:**
  - **Name:** stale-nightly-total \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A total promised after every payment equals the sum of the current paid amounts. \
    **Warning Sign:** The stored total is refreshed only at night. \
    **Consequence:** A reader can receive a stale total after a payment.

#### Specimen

The last nightly run stored 20 paid. Settlement adds 80 during the day. The installments now total 100 while the stored total still reads 20.

```text
| schedule.total paid = sum(for i in installments return i.paid) | always | nothing: the total is written by a nightly job and lags the installments between its runs |
```
