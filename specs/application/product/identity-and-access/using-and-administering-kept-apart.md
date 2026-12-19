---
technical-specs:
  - specs/application/technical/engineering-and-production-considerations.md
---

## Using and Administering Kept Apart

PriceHorizon separates answering questions from changing configuration. The query path has no credentials to change thresholds or reference data. Even a person who holds both roles must use the administrative path to change a setting.

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) renders this.

### Test Scenarios

```gherkin
Scenario: The path that answers a question cannot change configuration.
  Given a Query user in North America Snacks
  When they ask where Competitor Brand's effective price will be in Texas in 6 months
  Then the path that answers them holds no credential to change North America Snacks' thresholds or reference data

Scenario: Holding both roles does not join the two paths.
  Given a person holds both the Query user and Control plane admin roles in North America Snacks
  When they ask where Competitor Brand's effective price will be in Texas in 6 months
  Then the path that answers them holds no credential to change North America Snacks' thresholds or reference data

Scenario: A person holding both roles changes configuration only on the administrative path.
  Given a person holds both the Query user and Control plane admin roles in North America Snacks
  When they raise North America Snacks' stable-price threshold from 1% to 2% of today's price
  Then the change is made on the administrative path
  And not on the path that answers their questions
```
