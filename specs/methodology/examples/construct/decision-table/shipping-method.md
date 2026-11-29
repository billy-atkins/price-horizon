## Shipping Method

A Unique table whose rows each state their whole case, written whole as a file would hold it. No row relies on another, so each is read and changed apart from the rest:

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
