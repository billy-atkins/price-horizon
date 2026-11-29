## Invoice Lines

A Constraint holding why its rule exists and the why of one of its rows, written whole as a file would hold it. Its `Why` field holds why the rule exists, and its table's closing `Why` column holds the why of the one row whose consequence is not evident:

```markdown
## Invoice Lines

What holds of every line of an invoice.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint` \
**Why:** The tax authority audits an invoice line by line. An invoice holding one line that fails the audit fails it whole.

| Constraint | Applies To | Enforced By | Why |
|---|---|---|---|
| every l in invoice.lines satisfies l.tax code != null | always | nothing: lines are keyed by hand, and a nightly report lists each line missing its code | the tax authority taxes a line holding no tax code at the highest rate, so a line missing its code overcharges the customer |
| every l in invoice.lines satisfies l.quantity > 0 | always | nothing: lines are keyed by hand, and the nightly report lists each line of no quantity | |

## Facts

**Records:**
  - **Name:** invoice \
    **Type:** context<lines: list<context<tax code: string, quantity: number>>> \
    **Means:** the invoice, with each of its lines, the tax code a line holds and the quantity it bills
```
