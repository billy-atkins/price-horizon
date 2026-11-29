## Expense Approval

### Example of explaining an expense approval row

#### Example Introductions

**Records:**
  - **Name:** expense-approval \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give the entertainment row its reason and leave the self-explanatory rows blank.

#### Specimen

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
