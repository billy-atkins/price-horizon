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
**Why:** An order takes one discount alone, and the pricing policy ranks them: a staff discount before a promotion, and a promotion before a bulk discount. A staff order with a valid promotion code matches the staff row and the promotion row, and the staff row, standing first, takes precedence. The policy itself is that ranking of discounts an order may qualify for together. First states the ranking as the policy does, and the rows' order is its one home. Under Unique, each row would have to state the ranking again. Each would hold, as a condition, that no discount ranked above its own applies. Moving one discount in the ranking would then rewrite every row the discount moves past.

| staff order? | promotion code valid? | basket total | Discount |
|---|---|---|---|
| true | - | - | the staff discount |
| - | true | - | the promotion's discount |
| - | - | >= 1000 | the bulk discount |
| - | - | - | none |
```
