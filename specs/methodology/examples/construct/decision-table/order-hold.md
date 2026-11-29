## Order Hold

A request turned away under First, written whole as a file would hold it. Its `Why` field names the order the warehouse checks in, and what that order costs a customer:

```markdown
## Order Hold

Why an order is held, for the first of the warehouse's checks it fails.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** payment authorized?, address verified?, in stock? \
**Why:** The warehouse checks an order's payment, then its address, then its stock, and acts on the first check that fails. An order is held for that check's reason alone, as `specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Request Turned Away` has the rows stand in the order the system checks. An order failing more than one check is told only of the first. It learns of the next once the first passes.

| payment authorized? | address verified? | in stock? | Outcome |
|---|---|---|---|
| false | - | - | held for payment |
| - | false | - | held for address |
| - | - | false | held for stock |
| - | - | - | released |
```
