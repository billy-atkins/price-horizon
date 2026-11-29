## Order Hold

### Example of holding an order at its first failed check

#### Example Introductions

**Records:**
  - **Name:** order-hold \
    **Purpose:** Example to follow \
    **Expected Behavior:** Return the first failed check in the order the warehouse runs them.

#### Specimen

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
