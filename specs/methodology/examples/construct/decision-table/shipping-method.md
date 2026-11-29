## Shipping Method

### Example of assigning a parcel shipping method

#### Example Introductions

**Records:**
  - **Name:** shipping-method \
    **Purpose:** Example to follow \
    **Expected Behavior:** Match each parcel to exactly one row using its weight and destination.

#### Specimen

```markdown
## Shipping Method

How a parcel is shipped, by its weight and its destination.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** weight in kg, destination \
**Input Values:**
  - destination: "domestic", "international"

| weight in kg | destination | Method |
|---|---|---|
| <= 2 | domestic | letter post |
| > 2 | domestic | a parcel courier |
| <= 2 | international | international letter post |
| > 2 | international | international freight |
```
