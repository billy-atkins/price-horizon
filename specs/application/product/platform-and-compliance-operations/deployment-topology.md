---
technical-specs:
  - specs/application/technical/control-plane-service/control-plane.md
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/environments.md
  - specs/application/technical/identity-and-access.md
  - specs/application/technical/model-registry.md
  - specs/application/technical/secrets-management.md
---

## Deployment Topology

PriceHorizon deploys as a versioned, self-hosted installation inside each customer's own environment, co-located with the customer's data. Competitor pricing intelligence and a brand's internal pricing and margin data both carry real competitive sensitivity. Keeping that data inside the customer's own infrastructure, rather than in a shared service spanning multiple customers, is the primary protection against the data ever leaving the customer's control. An installation signs people in through the customer's own identity provider, which sits inside that same environment. The installation runs entirely within the customer's security boundary, air-gapped where the customer requires. Where the client lets no kind of model call reach a frontier model provider, the installation needs no connection outside that boundary. Where the client lets some kinds of model call reach a frontier model provider, those calls leave the boundary ([`§ Deployment Topology § Frontier Models`](#frontier-models)).

Named Acme AI staff use the Platform admin role to support, monitor and upgrade an installation ([`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles)). The client can review that access through [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility).

The client provisions staff accounts in its own identity provider. For federated sign-in, the installation checks whether the provider authenticated the named operator. The current mapping of asserted claims determines the Platform admin grant. The installation verifies emergency credentials against its isolated vault. Both paths stay inside the customer's environment. Support counts as enabled only when the installation can confirm the client's enabled setting. Each withdrawal advances the permission version, called its generation. The installation must be able to identify the current generation even when it can confirm the setting.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Support enabled?, Generation known?, Provider reachable?, Operator authenticated?, Platform admin granted?, Vault credential verified?

| Support enabled? | Generation known? | Provider reachable? | Operator authenticated? | Platform admin granted? | Vault credential verified? | Support sign-in |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | Deny |
| true | false | - | - | - | - | Deny |
| true | true | true | false | - | - | Deny |
| true | true | true | true | false | - | Deny |
| true | true | true | true | true | - | Admit through the client's provider |
| true | true | false | - | - | false | Deny |
| true | true | false | - | - | true | Admit locally |

The client's infrastructure team can withdraw support access at any time, including during an identity-provider outage. Active sessions lose privileged access immediately. Only the client can restore support, after which staff must sign in again. A client raises support cases through Acme AI's own portal independently of the installation.

Wherever PriceHorizon holds a credential, the credential lives in an isolated, access-controlled vault. Such credentials include Acme AI's break-glass access, the secret behind a federated identity integration, and a client's data source connection provided through the self-service control plane ([`specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections`](/specs/application/product/tenant-administration/data-source-connections.md#data-source-connections)). No credential is stored in the same database as the installation's configuration or reference data. A vulnerability in ordinary application data can then never expose the credentials that protect it.

Each business unit manages its own brand, competitor set, category, geography, thresholds and aliases for installation-governed terms. The installation governs the shared vocabulary, audit retention and permitted external model destinations. Clients administer their units through [`specs/application/product/tenant-administration/reference-data-management.md`](/specs/application/product/tenant-administration/reference-data-management.md), [`specs/application/product/tenant-administration/business-unit-settings.md`](/specs/application/product/tenant-administration/business-unit-settings.md) and [`specs/application/product/tenant-administration/review-queues.md`](/specs/application/product/tenant-administration/review-queues.md).

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) renders this.

### Test Scenarios

```gherkin
Scenario: Competitively sensitive data stays inside the customer's own environment.
  Given North America Snacks' installation holds competitor pricing intelligence and Brand A's own internal pricing and margin data
  And its configuration lets no kind of model call reach a frontier model provider
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then every piece of that data stays inside the customer's own infrastructure to answer it
  And none of it is held in a shared store spanning more than one customer

Scenario: The client withdraws support while federation is available.
  Given a named Acme AI engineer is monitoring the installation through a federated support session
  When the client's infrastructure team disables support locally
  Then the live monitoring stream ends and the session cannot read more diagnostics
  And a new sign-in with that engineer's valid federated account is denied

Scenario: Withdrawing support access during an identity-provider outage ends existing and future access.
  Given a federated Acme AI support session was open before the client's identity provider became unreachable
  And a second support session opened locally during the outage
  When the client disables support access inside its installation
  Then both sessions lose access to the next protected action and a fresh local sign-in is denied
  And when the identity provider returns, a fresh federated sign-in is denied
  And after the client restores permission, only a fresh sign-in can regain support access

Scenario: A unit can change its alias without changing the shared term.
  Given North America Snacks and Europe Beverages have distinct aliases for the same governed term and maintain their own thresholds
  When a Control plane admin changes the North America Snacks alias and its materiality threshold
  Then the shared term, Europe Beverages' alias and Europe Beverages' threshold retain their original values

Scenario: A credential lives in an isolated vault regardless of whose it is.
  Given Acme AI provisions its own break-glass credential for a client's installation, and that same client's Control plane admin separately provides credentials connecting ScanTrack, a new data source
  When both credentials are stored
  Then both live in the same isolated, access-controlled vault
  And neither is stored in the same database as the installation's own configuration or reference data

Scenario: An installation can run entirely inside the customer's security boundary.
  Given North America Snacks' installation runs air-gapped inside the customer's own environment
  When a Query user signs in
  Then they are signed in through the customer's own identity provider inside that environment
  And when they ask where Competitor Brand's effective price will be in Texas in 6 months, they are answered

Scenario: Acme AI's staff sign in through the client's own identity provider.
  Given the client has provisioned an account for a named Acme AI engineer, mapped an asserted claim to Platform admin, and enabled installation support
  And the installation knows the current permission generation
  When that Platform admin signs in to support North America Snacks' installation
  Then their access comes through the client's own identity provider
  And the client can end it by revoking that account, without Acme AI's involvement

Scenario: A reachable provider rejects a support sign-in.
  Given the installation confirms support is enabled and knows the current permission generation
  And an Acme AI Platform admin has a valid break-glass credential
  When the client's reachable identity provider rejects the sign-in
  Then the installation denies a support session
  And the break-glass credential cannot be used to sign in locally

Scenario: A previously enabled setting cannot establish current support permission.
  Given a named Acme AI engineer has a current Platform admin grant
  And the installation last recorded support as enabled
  But the installation cannot confirm the client's current permission
  When the client's identity provider authenticates the engineer
  Then the installation denies the engineer a support session

Scenario: An enabled setting with an unknown permission generation blocks federated support.
  Given a named Acme AI operator has a current Platform admin grant
  And the installation confirms support is enabled
  But it cannot establish the current permission generation
  When the client's identity provider authenticates the operator
  Then the installation denies a support session

Scenario: An unknown permission generation blocks emergency access during an outage.
  Given the client's identity provider is unreachable
  And an Acme AI Platform admin needs access
  And the installation confirms support is enabled
  But it cannot establish the current permission generation
  When the Platform admin presents a valid break-glass credential
  Then the installation denies a support session

Scenario: A removed role blocks a new support session.
  Given the installation confirms support is enabled and knows the current permission generation
  And the client removed the only mapping granting a named Acme AI engineer Platform admin
  When the client's provider authenticates the engineer for support
  Then the installation denies the engineer a support session

Scenario: Break-glass credentials are not used while the client's own identity provider can be reached.
  Given the client's own identity provider can be reached
  And the current mapping grants a named Acme AI engineer Platform admin
  And the installation confirms support is enabled and knows the current permission generation
  When that engineer signs in to support North America Snacks' installation
  Then they sign in through the client's own identity provider
  And break-glass credentials are not used

Scenario: Break-glass access stays inside the customer's environment.
  Given the client's own identity provider cannot be reached during an incident
  And the installation confirms support is enabled and knows the current permission generation
  And an Acme AI Platform admin needs access
  When the Platform admin presents a valid break-glass credential from the installation's vault
  Then the installation grants the Platform admin a support session
  And signing them in reaches nothing outside the customer's environment
  And that access is recorded

Scenario: An invalid emergency credential cannot open a support session.
  Given the client's identity provider is unreachable
  And the installation confirms support is enabled and knows the current permission generation
  And an Acme AI Platform admin needs access
  When the Platform admin presents an invalid break-glass credential
  Then the installation denies the Platform admin a support session

Scenario: Raising a support case needs no connection from the installation.
  Given a Control plane admin has a direct login to Acme AI's own support portal
  When they raise a support case about North America Snacks' installation there
  Then North America Snacks' installation makes no connection to the portal
```

### Frontier Models

Every model an installation calls runs inside the customer's own infrastructure by default: Acme AI provides the models, and the installation hosts them. The client can instead choose to let some kinds of model call reach a frontier model provider outside that infrastructure. The client's own infrastructure team makes that choice, in the installation's configuration. Neither Acme AI, nor any role inside PriceHorizon, nor an upgrade makes it. An installation that must stay air-gapped never makes it.

Each kind that can be chosen sends something different:
- Reasoning over a question sends the question and the facts and model results it cites, the forecasts and Brand A's own targets among them.
- Reading the qualitative corpus sends each document being read and the codes to which the installation resolves its entities and geographies.
- Rendering a forecast explanation sends the rationale it explains. PriceHorizon renders candidate, group and simulated figures inside the installation from the records actually delivered.

Searching the qualitative corpus and matching product catalogs always stay inside the installation. Only the kinds the client names leave it. Each carries only what it sends. Each named kind is served by a model version the client pins. Every answer records the version of each language model that served it, whether Acme AI's own or a frontier provider's.

Acme AI's own models compute every forecast and simulated outcome inside the installation. Where the client names reading the qualitative corpus, what a frontier model reads from documents feeds those forecasts as any reading does. A Control plane admin can see which kinds are named. A Control plane admin cannot change them. The audit log records every change to the choice, with the call kinds, providers and dated versions before and after it, as the client's own change, never Acme AI's.

#### Test Scenarios

```gherkin
Scenario: By default every model call stays inside the customer's environment.
  Given North America Snacks' installation configuration names no kind of model call for a frontier model provider
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then every model call answering it runs inside the customer's own infrastructure

Scenario: Only the kinds of model call the client names reach a frontier model provider.
  Given North America Snacks' installation configuration names only rendering an explanation for a frontier model provider
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then only the rationale being explained reaches the frontier model provider
  And the question itself, and the documents read for it, stay inside the customer's own infrastructure

Scenario: Searching the qualitative corpus never reaches a frontier model provider.
  Given North America Snacks' installation configuration names every kind of model call it can for a frontier model provider
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the search of the qualitative corpus for it runs inside the customer's own infrastructure

Scenario: Matching product catalogs never reaches a frontier model provider.
  Given North America Snacks' installation configuration names every kind of model call it can for a frontier model provider
  When a new product in Competitor Brand's catalog is matched to North America Snacks' own
  Then the matching runs inside the customer's own infrastructure

Scenario: Forecasts are computed inside the installation whatever the client names.
  Given North America Snacks' installation configuration names every kind of model call it can for a frontier model provider
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the forecast, its confidence, and the simulated outcomes are computed inside the installation

Scenario: An answer shows which frontier model served it.
  Given North America Snacks' installation configuration names rendering an explanation for a frontier model provider, pinned to one model version
  When a Query user asks where Competitor Brand's effective price will be in Texas in 6 months
  Then the record of how the answer was built names that model version

Scenario: Only the client's own infrastructure team can name a kind of model call for a frontier model provider.
  Given North America Snacks' installation configuration names no kind of model call for a frontier model provider
  When a Control plane admin, an Identity admin, or a Platform admin looks for a way to name one
  Then none of them can

Scenario: An upgrade leaves the client's choice unchanged.
  Given North America Snacks' installation configuration names only rendering an explanation for a frontier model provider
  When Acme AI's staff apply an upgrade the client elected
  Then the installation still names only rendering an explanation
  And the audit log records no change to the choice

Scenario: A Control plane admin sees which kinds of model call reach a frontier model provider.
  Given North America Snacks' installation configuration names rendering an explanation for a frontier model provider
  When a Control plane admin views the installation's settings
  Then they see that rendering an explanation is named
  And they cannot change it

Scenario: Changing just the provider redirects only the permitted call kind.
  Given the installation sends only forecast narrative rendering to provider A at a client-selected model version
  When the client's infrastructure team changes rendering to provider B at the same version label and restarts the installation
  Then the next rendering call goes to provider B after the change is recorded with both provider identities
  And reasoning, document search, matching and quantitative computation remain local

Scenario: A change to the choice is recorded as the client's own.
  Given the client's own infrastructure team names rendering an explanation for a frontier model provider in North America Snacks' installation configuration
  When the installation next starts
  Then the audit log records the change, with the call kinds, providers and dated versions before and after it
  And the change is recorded as the client's own, not Acme AI's
```
