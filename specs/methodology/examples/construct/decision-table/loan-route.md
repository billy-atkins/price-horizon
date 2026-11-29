## Loan Route

A tree of questions written Unique, written whole as a file would hold it. Each leaf is a row of its own, each row writing out the answers before it:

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

No credit check is asked of an application of 10000 or less. The applicant's history is asked only of one that passed its credit check, as the tree would ask them. Each row writes out the answers before it. A change to one route then leaves the others as they stood. Each leaf is a row, an application over 10000 that passed its credit check with no prior default among them, so the check finds a case a change leaves no row matching.
