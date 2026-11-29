## Discount Applied

### Example of explaining discount precedence

#### Example Introductions

**Records:**
  - **Name:** discount-applied \
    **Purpose:** Example to follow \
    **Expected Behavior:** Explain why row order determines which discount applies when several qualify.

#### Specimen

```markdown
## Discount Applied

Which one discount an order takes, where several could apply.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** staff order?, promotion code valid?, basket total \
**Why:** An order takes one discount alone, and the pricing policy ranks them: a staff discount before a promotion, and a promotion before a bulk discount. A staff order with a valid promotion code matches two rows, and the first row it matches takes precedence. The policy itself is that ranking of discounts an order may qualify for together, so First states it as the policy does, the rows' order its one home. Written Unique, each row would state it again, holding as a condition that no discount ranked above it applies, so a change to the ranking would rewrite each row it moves past.

| staff order? | promotion code valid? | basket total | Discount |
|---|---|---|---|
| true | - | - | the staff discount |
| - | true | - | the promotion's discount |
| - | - | >= 1000 | the bulk discount |
| - | - | - | none |
```
