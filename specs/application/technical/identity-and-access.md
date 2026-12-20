## Business unit access, federated

Identity federates from the customer's own IdP, per [`specs/application/product/identity-and-access/identity-federation.md § Identity Federation`](/specs/application/product/identity-and-access/identity-federation.md#identity-federation). PriceHorizon does not pick an IdP and ask every customer to bridge it. The customer's own IdP sits inside the customer's own environment, so federating with it needs no connection outside that environment. An installation can therefore run entirely within the customer's security boundary, as [`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#deployment-topology) promises. The IdP asserts claims or group memberships. The [`specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping`](/specs/application/technical/data-model.md#idp-claim-mapping) resolves a claim to its current grants. [`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles) defines the authority of each role. An Identity admin can add, correct or remove mappings afterward. Each question resolves the authenticated claims under the mappings then in effect.

Intent parsing, described in [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked)`](/specs/application/technical/query-service/intent-and-retrieval.md#dynamic-retrieval-and-weighting-when-the-question-is-asked), admits only units for which the current mapping grants the Query user role. A Control plane admin's ordinary grant applies to an existing unit. For a new unit, the installation checks a separate client-controlled creation permission on the authenticated Control plane admin. Its scope covers the unit registration described in [`specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management`](/specs/application/product/tenant-administration/reference-data-management.md#reference-data-management). The transaction creates the unit and its audit event without inserting a membership or role grant. For registration, scope the `Idempotency-Key` to the installation, authenticated identity and registration operation. Retain committed keys, request contents and results for the installation’s lifetime. Recheck the creation permission and apply [`specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay`](/specs/application/technical/rest-api-style-guide.md#operation-replay) before returning a result. A different unit under the same retained key conflicts with the original request. The control plane service ([`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations`](/specs/application/technical/engineering-and-production-considerations.md#engineering-and-production-considerations)) checks the claim against whichever business unit's reference data or configuration a request tries to write. An admin for one business unit cannot write another's, even when the admin's token also grants query access to it. An Identity admin claim is scoped to no single business unit, for the same reason [`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles) gives that role. [`specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path`](/specs/application/technical/control-plane-service/control-plane.md#configuration-change-path) requires the Identity admin claim for editing the claim mapping itself, the self-service capability [`specs/application/product/identity-and-access/identity-administration.md § Identity Administration`](/specs/application/product/identity-and-access/identity-administration.md#identity-administration) describes. Platform admin, the remaining role, is described in [`§ Platform admin access`](#platform-admin-access).

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries) render this.

### Reopening a retained answer

Resolve the requested delivery to its original `question_asked` audit entry ([`specs/application/technical/data-model.md § Core Data Model § Audit Log § Audit Log Entry`](/specs/application/technical/data-model.md#audit-log-entry)). Compare the authenticated person's issuer and subject under [`§ Writer identity`](#writer-identity) with the actor on that entry. Evaluate the caller's current Query grant for the business unit recorded on the same entry. Apply [`specs/application/product/identity-and-access/retained-answer-access.md § Retained Answer Access`](/specs/application/product/identity-and-access/retained-answer-access.md#retained-answer-access) to those results before returning the saved question or answer.

## Writer identity

Take both values from the trusted context for the write. Configure the identity namespaces accepted by an installation so that a pair identifies at most one writer across its access paths.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Writer context

| Writer context | Issuer | Subject |
|---|---|---|
| Person signed in through OIDC | ID token `iss` | ID token `sub` |
| Person signed in through SAML | Validated assertion's issuer entity ID | Full scoped value of `urn:oasis:names:tc:SAML:attribute:pairwise-id` in that assertion |
| Authenticated workload | Authority that authenticated the workload | Stable identifier of the authenticated principal |
| Emergency support session | Authority that verified the emergency credential | Stable identifier of the emergency principal |
| Installation-owned automation with no distinct authenticated caller, including initial enum seeding in that context | Installation's reserved issuer namespace | Fixed system subject |

To verify attribution across sign-ins under [`specs/application/product/identity-and-access/identity-federation.md § Identity Federation`](/specs/application/product/identity-and-access/identity-federation.md#identity-federation), SAML onboarding compares two independently validated sign-ins by the same person. Both must yield the same issuer and full scoped subject. The trusted provider releases one valid pairwise identifier for PriceHorizon under the [OASIS SAML Subject Identifier Attributes Profile](https://docs.oasis-open.org/security/saml-subject-id-attr/v1.0/cs01/saml-subject-id-attr-v1.0-cs01.html). A missing, malformed or ambiguous identifier fails onboarding verification and prevents an attributed write.

## Platform admin access

[`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles) defines what Platform admins may do. Both support sign-in paths stay within the client's environment.

A named Acme AI operator obtains the installation-wide Platform admin claim through the client's own identity provider. When that provider is unreachable, the operator authenticates locally with the installation's break-glass credential ([`specs/application/technical/secrets-management.md § Secrets management`](/specs/application/technical/secrets-management.md#secrets-management)). Both identities remain subject to the client's installation-wide support permission under [`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#deployment-topology).

The client's infrastructure team alone can change this permission, using customer-controlled local administration even during an identity-provider outage. The installation durably advances the permission generation on withdrawal. Each service enforces the current permission and generation at sign-in and on every privileged operation, including operations through support tooling. Withdrawal also terminates live privileged streams before they can deliver further data. Restoring support requires a fresh sign-in. Identity-provider recovery and installation restarts preserve the client's choice.

Support counts as enabled only when the service can confirm the client's enabled setting. The generation is known only when the service can establish the current value. For sign-in, authentication concerns the named operator at the client's provider. The role grant comes from the current mapping of the asserted claims. For a protected action, compare the live session's generation with the current permission generation.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Support enabled?, Generation known?, New sign-in?, Provider reachable?, Operator authenticated?, Platform admin granted?, Vault credential verified?, Session live?, Session generation matches?

| Support enabled? | Generation known? | New sign-in? | Provider reachable? | Operator authenticated? | Platform admin granted? | Vault credential verified? | Session live? | Session generation matches? | Support access |
|---|---|---|---|---|---|---|---|---|---|
| false | - | - | - | - | - | - | - | - | Deny |
| true | false | - | - | - | - | - | - | - | Deny |
| true | true | true | true | false | - | - | - | - | Deny |
| true | true | true | true | true | false | - | - | - | Deny |
| true | true | true | true | true | true | - | - | - | Issue a support session for the current permission generation |
| true | true | true | false | - | - | false | - | - | Deny |
| true | true | true | false | - | - | true | - | - | Issue a support session for the current permission generation |
| true | true | false | - | - | - | - | false | - | Deny |
| true | true | false | - | - | - | - | true | false | Deny |
| true | true | false | - | - | - | - | true | true | Allow within the Platform admin scope |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries) renders this.
