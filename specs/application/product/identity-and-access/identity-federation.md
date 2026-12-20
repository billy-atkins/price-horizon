---
technical-specs:
  - specs/application/technical/identity-and-access.md
---

## Identity Federation

Access follows the customer's own identity system rather than a separate one PriceHorizon maintains. The installation federates with the customer's identity provider using OIDC or SAML, whichever the customer already runs. So integration adds no new login system for the customer's users to learn, and no new identity infrastructure for the customer's team to stand up.

The provider authenticates the person and supplies their claims. [`specs/application/product/identity-and-access/identity-administration.md § Identity Administration`](/specs/application/product/identity-and-access/identity-administration.md#identity-administration) determines access from the current mappings. Federated Acme AI support also requires installation support permission, as [`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#deployment-topology) describes.

SAML onboarding verifies that the same trusted provider supplies the same pairwise identifier for the writer across sign-ins. An attributed change through SAML requires that identifier. If the installation cannot identify the writer, it rejects the change and preserves the previous audit stamp.

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) shows federated sign-in and access.

### Test Scenarios

```gherkin
Scenario Outline: Access follows the customer's own identity provider, adding no new login.
  Given a customer already runs <protocol> as their identity provider
  When the installation federates with it
  Then a Query user signs in through that same identity provider
  And no separate PriceHorizon login is created for them

  Examples:
    | protocol |
    | OIDC     |
    | SAML     |

Scenario: A mapped support operator needs the client's permission.
  Given the current mapping grants a named Acme AI engineer Platform admin
  And the installation does not permit support
  When the client's identity provider authenticates the engineer for support
  Then the installation denies the engineer a support session

Scenario Outline: SAML onboarding checks the writer's identity across sign-ins.
  Given the first verified sign-in for a Control plane admin supplies the pairwise identifier "alpha@example.org"
  When the same admin signs in again and the same issuer supplies "<second_identifier>"
  Then the onboarding writer attribution check <result>

  Examples:
    | second_identifier | result |
    | alpha@example.org | passes |
    | bravo@example.org | fails  |

Scenario: A SAML assertion with only a transient NameID and email cannot authorize an attributed write.
  Given the trusted provider's assertion supplies a group mapped to Control plane admin for the review item's business unit but omits the pairwise identifier
  And the assertion supplies a transient NameID and an email address
  When the Control plane admin attempts to change the review item
  Then the change is rejected and the review item keeps its previous audit stamp

Scenario: Two mapped groups grant access across business units.
  Given the provider asserts two groups mapped to Query user access in North America Snacks and Europe Beverages
  When the person asks a question
  Then they can query both units and cannot query APAC Confectionery

Scenario: An authenticated administrator receives the role in the current mapping.
  Given the provider authenticates a person and asserts a group mapped to Control plane admin for North America Snacks
  When the person opens the control plane
  Then they have that role in North America Snacks

Scenario: Authentication with no mapped claims grants no access.
  Given the provider asserts only claims with no current mapping
  When the authenticated person attempts to open the control plane
  Then the installation denies access and grants no PriceHorizon role
```
