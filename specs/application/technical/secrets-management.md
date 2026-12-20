## Secrets management

Keep every credential in the isolated vault required by [`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#deployment-topology). This includes identity provider secrets and data source credentials. Restrict emergency credentials to the break-glass process in [`specs/application/technical/identity-and-access.md § Platform admin access`](/specs/application/technical/identity-and-access.md#platform-admin-access). Storing them in ordinary configuration or database backups would expose them through routine access to business data.

Each service uses a separately issued database credential. Query uses a separate vector credential for each business-unit namespace defined in [`specs/application/technical/data-model.md § Core Data Model § Harmonized quantitative foundation`](/specs/application/technical/data-model.md#harmonized-quantitative-foundation). For a question, use only the credential for the selected unit after checking the caller's current Query user grant under [`specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Intent parsing and decoupling`](/specs/application/technical/query-service/intent-and-retrieval.md#intent-parsing-and-decoupling). For an administrative report, authorize each page under [`specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Who sees which business units`](/specs/application/technical/query-service/evidence-and-accuracy-reporting.md#who-sees-which-business-units) with the current administrative grant and any required support permission. Resolve a referenced Driver Signal using only the credential for the authorized forecast’s own unit. Reject references outside that namespace. Report access requires no Query user grant and confers no permission to ask questions. Database grants enforce the exclusive reference writes in [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Service boundaries`](/specs/application/technical/engineering-and-production-considerations.md#service-boundaries).

The vault adapter supports the default vault in [`specs/application/technical/stack.md § Technical Stack`](/specs/application/technical/stack.md#technical-stack). Customer alternatives follow [`specs/application/technical/environments.md § Environments § Customer Installation`](/specs/application/technical/environments.md#customer-installation). The installation selects the provider. Require credential encryption, scoped access, rotation, a retrieval audit trail and version-addressed connector reads. Refuse startup and identify any missing guarantee.

For rotation under [`specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections`](/specs/application/product/tenant-administration/data-source-connections.md#data-source-connections), preserve the active credential until the replacement commits. A connector reads only the immutable vault version bound to its unit and connector. Use the stable rotation identifier as the `Idempotency-Key` within the authenticated identity, unit and connector. Retain the committed key, protected request comparison evidence and nonsecret result for the connector’s lifetime. Recheck the current rotation grant and apply [`specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay`](/specs/application/technical/rest-api-style-guide.md#operation-replay) before testing the expected binding. A matching authorized retry returns the original result even after a later rotation. Stage the secret in the vault. Commit its opaque version, the recorded result and the redacted configuration audit together only if the expected binding still matches. Concurrent attempts for one operation share one result. Resolve an uncertain commit from the operation record before retrying. Neither ordinary configuration nor audit history contains a secret.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Operation already committed?, Staging succeeded?, Binding transaction committed?

| Operation already committed? | Staging succeeded? | Binding transaction committed? | Rotation result |
|---|---|---|---|
| true | - | - | Return the recorded result without changing the current binding |
| false | false | - | Report failure and leave the current binding intact |
| false | true | false | Report failure and leave the current binding intact |
| false | true | true | Use the new binding and return the committed result |

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries) render this.

### Version cleanup

Check references again before deleting any staged or retired connector version.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Active binding references version?, Pending operation references version?

| Active binding references version? | Pending operation references version? | Disposition |
|---|---|---|
| true | - | Retain |
| false | true | Retain |
| false | false | Eligible for removal |
