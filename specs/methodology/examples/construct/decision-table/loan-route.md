## Loan Route

### Example of routing a loan application

#### Example Introductions

**Records:**
  - **Name:** loan-route \
    **Purpose:** Example to follow \
    **Expected Behavior:** State each route as one row with all the answers it depends on.

#### Specimen

```markdown
## Loan Route

Where a loan application is sent: by its amount, then a credit check, then the applicant's history.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** amount, credit check passed?, prior default?

| amount | credit check passed? | prior default? | Route |
|---|---|---|---|
| <= 10000 | - | - | an automatic approval |
| > 10000 | false | - | a decline |
| > 10000 | true | true | an underwriter's review |
| > 10000 | true | false | an approval |
```

The table is a tree of questions, written as [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Tree of Questions`](/specs/methodology/modeling-constructs.md#a-tree-of-questions) has one. No credit check is asked of an application of 10000 or less. The applicant's history is asked only of one that passed its credit check. An application over 10000 that passed its credit check with no prior default is a leaf with a row of its own, left to no Default Output.
