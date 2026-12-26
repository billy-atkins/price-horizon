# Spec of Record: Decision Tables, Worked Examples

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `shipping-method.md` | A Unique table whose rows each state their whole case: how a parcel is shipped, by its weight and its destination |
| `loan-route.md` | A tree of questions written Unique. It decides where a loan application is sent, by its amount, then a credit check, then the applicant's history. Each leaf of the tree is a row of its own, writing out the answers that lead to it |
| `order-hold.md` | A request turned away under First. An order is held for the first of the warehouse's payment, address and stock checks it fails. The `Why` names the sequence the checks run in, and says an order failing several is told only of the first |
