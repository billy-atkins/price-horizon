## Expense Approval

A Decision Table whose rows state their why only where they need one, written whole as a file would hold it. Its annotation headed `Why` closes its table, filled only for the row whose amount does not show why it is routed as it is:

```markdown
## Expense Approval

Who approves an expense claim, by its amount and its category.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** amount, category \
**Annotations:** Why \
**Input Values:**
  - category: "travel", "equipment", "entertainment"

| amount | category | Approver | Why |
|---|---|---|---|
| < 500 | not(entertainment) | the claimant's manager | |
| >= 500 | not(entertainment) | the finance team | |
| - | entertainment | the finance team | entertainment is taxed as a benefit to the guests, so finance records each claim whatever its amount |
```
