## Refund Route

A Decision Table holding the why of its rule as a whole, written whole as a file would hold it. Its `Why` field holds a fact the rule leaves out on purpose and why its Default Output is what it is:

```markdown
## Refund Route

Where a refund request is sent, by the reason the customer writes for it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** reason \
**Default Output:** a support agent \
**Why:** A customer's loyalty tier is no condition of the table. Consumer law gives every customer the same right to return an item, so no tier may change where a refund is sent. A request giving any reason the rows do not name goes to a support agent. A customer writes the reason in their own words, so the reasons cannot all be listed, and only a person may weigh one the rows do not name.

| reason | Route |
|---|---|
| "changed my mind" | an automatic refund |
| "arrived damaged" | a returns inspection |
```
