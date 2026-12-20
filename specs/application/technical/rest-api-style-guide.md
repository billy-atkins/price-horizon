## REST API Style Guide

Every PriceHorizon service that exposes a REST API follows this guide for both client-facing and internal endpoints.

### Requests and retries

Publish an OpenAPI 3.1 contract for each REST API. Include its internal operations. Each route declares its method, path, credential audience, required permission, request and response schema, query capabilities and failure codes. Use the PriceHorizon domain name for each resource, relationship, and business field exposed to callers. Take the term from the governing capability or its [`specs/application/technical/data-model.md § Core Data Model`](/specs/application/technical/data-model.md#core-data-model). Preserve meaningful qualifiers across routes, query parameters and representations. Use kebab-case for literal resource names in route paths. Use a plural name for a collection, such as `/delivered-answers`. Address a member with a single identifier in its own path segment. Each member route declares its identifier and scope in OpenAPI. A named singleton uses a singular path segment, such as `simulated-outcome` for the one outcome of a positioning candidate. Use lower camel case for JSON property names and query parameter names. Identifiers and other values retain the form defined by their contract, as in `businessUnit=BU-A`. Use `application/json` for resource representations. Define dates and units per field. Paths in the examples illustrate the contract.

A resource ID is the immutable UUIDv4 used to reference an entity through the API and in integrations. Assign it once and publish it as the JSON string `resourceId`. For example, a Delivered Answer is addressed at `/delivered-answers/{resourceId}`. Use the same value in links and integration records. Internal integer keys serve database joins. Even when storage uses a composite key, a caller supplies one identifier for the member. For a child collection the parent route supplies the collection scope. UUIDv4 follows [RFC 9562, section 5.4](https://www.rfc-editor.org/rfc/rfc9562.html#section-5.4).

For reference data shared across environments, use the domain’s reference code as the lookup key. Expose it as `code` on the reference resource. For example, `/business-units/BU-A` selects the same Business Unit in each environment where that code is defined. The [`specs/application/technical/data-model.md § Core Data Model`](/specs/application/technical/data-model.md#core-data-model) defines code normalization and when a code locks.

Offer only the operations the resource supports. Document the success disposition for each operation.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Operation

| Operation | HTTP method |
|---|---|
| Read without a business change | GET |
| Submit an operation or create a subordinate resource | POST |
| Replace an addressed resource | PUT |
| Apply a defined partial update | PATCH |
| Remove an addressed resource | DELETE |

#### Successful response

Use the operation’s documented success disposition to choose the response.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Success disposition

| Success disposition | Response |
|---|---|
| Representation available | 200 with the result |
| Resource created | 201 with Location |
| Work accepted | 202 with a status resource |
| Completed without a representation | 204 with an empty body |

#### Retry decision

An interruption can leave the outcome unknown. Treat a response as transient only when the operation contract identifies it. Apply the retry budget and honor `Retry-After` when present. Forecast reuse alone gives a question submission no duplicate-handling guarantee. For delivery acknowledgements apply [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Transient failure?, Idempotent operation?, Duplicate handling guaranteed?

| Transient failure? | Idempotent operation? | Duplicate handling guaranteed? | Client action |
|---|---|---|---|
| false | - | - | Stop |
| true | true | - | Retry within budget |
| true | false | true | Replay the original request within budget |
| true | false | false | Check the outcome before resubmitting |

#### Operation replay

For operations promising duplicate handling, supply one `Idempotency-Key` per logical operation. Retain the original identity and contents on every retry. The contract defines the key scope and retention window. Match a key within the authenticated identity and operation scope. A key outside its window offers no replay guarantee. Serialize identical concurrent submissions so only one takes effect. Wait for an in-flight attempt to settle before returning its result or retrying a rolled-back attempt.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Currently authorized?, Key retained in scope?, Same contents?, Committed result exists?

| Currently authorized? | Key retained in scope? | Same contents? | Committed result exists? | Service action |
|---|---|---|---|---|
| false | - | - | - | Deny access |
| true | false | - | - | Handle as a new submission |
| true | true | false | - | Return 409 |
| true | true | true | true | Return the original result |
| true | true | true | false | Attempt the operation once |

### Credentials and errors

Protected routes accept OAuth bearer access tokens in the `Authorization` header on connections permitted by [`specs/application/technical/stack.md § Technical Stack § Web transport`](/specs/application/technical/stack.md#web-transport). The interactive client obtains its API access token through authorization code with PKCE. The API verifies the access token intended for it. Internal calls use a credential issued for the calling workload and intended service audience. On every permitted transport, the receiving service validates the credential’s issuer, audience, expiry and permissions. A workload credential authenticates a service and confers only its granted operations. Where a service acts for a user, its operation also enforces current user and unit authority. For role mapping, support permission and emergency access, see [`specs/application/technical/identity-and-access.md`](/specs/application/technical/identity-and-access.md). A continuation, field selection or include never grants access to a record or attribute.

Return failures as RFC 9457 `application/problem+json`. Give each problem an absolute, stable type URI shared across producers. The `code` is its final identifier and remains stable across versions. Return type, title, status, detail, code and requestId. The status equals the HTTP status. A client branches on code or type. When validation can identify an invalid body member or query parameter, the problem includes an `errors` array of objects. Each has a string `code` and a `source` object containing exactly one string member: `pointer` for a JSON Pointer relative to the request body, or `parameter` for the decoded query parameter name. For example, `{"code":"out-of-range","source":{"parameter":"limit"}}` identifies an invalid page size. Clients ignore unknown extension members. The receiving service assigns a fresh opaque `requestId` to every HTTP request it receives, including a replay. It records that ID in request logs and returns it in the `X-Request-ID` response header. On failure the problem body carries the same value. Never echo credentials, raw claims or protected model inputs into diagnostics or telemetry.

For a protected request, evaluate only the checks reached. A refusal ends processing before any business change. A continuation cannot disclose whether its snapshot still exists to a caller whose grant has been withdrawn. For example, a valid credential with a withdrawn grant and an expired snapshot yields 403. An unexpected server failure interrupts processing with 500 and safe detail.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - Credential
  - OAuth scope sufficient?
  - Operation permitted?
  - Malformed request?
  - Unsupported query?
  - Forbidden operand?
  - Resource visible?
  - Continuation?
  - Cursor valid for request?
  - Same effective scope?
  - Snapshot available?
  - State conflict?
  - Processable?
  - Dependency available?

**Output:**
  - Response

**Runs When:**
  - A protected HTTP request arrives

| Step | Action |
|---|---|
| 1 | Run [`§ REST API Style Guide § Credentials and errors § Credential and grant checks`](#credential-and-grant-checks), giving Response |
| 2 | If Response != "Continue", End; otherwise, continue |
| 3 | Run [`§ REST API Style Guide § Credentials and errors § Request evaluation`](#request-evaluation), giving Response |
| 4 | If Response != "Continue", End; otherwise, continue |
| 5 | If Continuation?, Go to step 6; otherwise, Go to step 8 |
| 6 | Run [`§ REST API Style Guide § Collections`](#collections), giving Response |
| 7 | If Response != "Continue", End; otherwise, continue |
| 8 | Run [`§ REST API Style Guide § Credentials and errors § Operation result`](#operation-result), giving Response |
| 9 | End |

#### Credential and grant checks

Check the token's OAuth scope against the operation's required scopes. Operation permission concerns the caller's current grant. A Bearer challenge goes in the `WWW-Authenticate` header.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Credential, OAuth scope sufficient?, Operation permitted? \
**Why:** Check the credential before the grant so an unauthenticated caller learns nothing about permissions.

| Credential | OAuth scope sufficient? | Operation permitted? | Response |
|---|---|---|---|
| Absent | - | - | 401 with a bare Bearer challenge |
| Invalid | - | - | 401 with Bearer challenge `error="invalid_token"` |
| - | false | - | 403 with Bearer challenge `error="insufficient_scope"` |
| - | - | false | 403 |
| - | - | - | Continue |

#### Request evaluation

Malformed requests include invalid body syntax. An unsupported query violates the operation's published parameters, value constraints or combinations. A forbidden operand is a documented field or relationship the caller may not use in a filter, sort, include or projection, including required fields. Check permission without evaluating the operand. Resource visibility concerns the addressed resource in the current authorized scope. An empty collection is visible.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Malformed request?, Unsupported query?, Forbidden operand?, Resource visible? \
**Why:** Validate syntax and supported options first so unknown names disclose no permission information. Reject forbidden operands before looking up records to avoid revealing their existence.

| Malformed request? | Unsupported query? | Forbidden operand? | Resource visible? | Response |
|---|---|---|---|---|
| true | - | - | - | 400 |
| - | true | - | - | 400 |
| - | - | true | - | 403 |
| - | - | - | false | 404 |
| - | - | - | - | Continue |

#### Operation result

An authorized request reaching the business operation can still fail against current state, business constraints or a required dependency.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** State conflict?, Processable?, Dependency available? \
**Why:** Resolve current state conflicts before testing business inputs against that state. Check service availability only for an operation that can proceed.

| State conflict? | Processable? | Dependency available? | Response |
|---|---|---|---|
| true | - | - | 409 |
| - | false | - | 422 |
| - | - | false | 503 |
| - | - | - | Return the documented success disposition |

For example, a valid local inference request with no fixture returns HTTP 422 and `application/problem+json`. The response body carries the diagnostic identifiers.

```json
{
    "type":  "https://api.pricehorizon.example/problems/missing-inference-fixture",
    "title":  "Inference fixture missing",
    "status":  422,
    "detail":  "No fixture matches this request.",
    "code":  "missing-inference-fixture",
    "requestId":  "req-17",
    "model":  "volume",
    "version":  "v1",
    "inputKey":  "fixture-input-8"
}
```

The input key is a safe identifier of the unmatched inputs that lets the developer locate the mismatch. Real model failures retain their own failure types.

### Collections

Each collection declares its supported filters as named OpenAPI query parameters. A filter names the business criterion, such as `businessUnit`. Its schema defines the accepted values and comparison. Each collection documents a first request using its defaults and a filtered request with representative values. A range uses separately named bounds with documented inclusivity. Distinct filters combine with AND.

Unknown parameters, repeated scalar parameters, invalid values and unsupported combinations fail [`§ REST API Style Guide § Credentials and errors § Request evaluation`](#request-evaluation). Check all filters and sort keys even when the projection omits them. Apply authorized filters within the caller's row scope. A forbidden operand reveals no rows, counts or ordering.

List sort keys in precedence order, separated by commas. A bare key sorts ascending. A leading minus sorts descending. For example, `sort=businessUnit` orders report rows by business unit code. Each collection specifies a default order. End every effective order with a unique stable tie-breaker.

Use `limit` for page size, defaulting to 50 records. Accept integers from 1 through 100. The first request omits `cursor`. Return items in the `data` array. When another page exists, return a complete same-origin URL in `links.next`. Follow that URL with its opaque cursor to continue. On the final page return null in `links.next`. An authorized search with no matches returns 200 with `{"data":[],"links":{"next":null}}`.

Bind the opaque, tamper-resistant cursor to the principal, authorized scope, normalized query, projection, page size, order, tie-breaker and snapshot. Cursor bindings use the effective query for the original collection request, including defaults and excluding the continuation token itself. The report preserves the reading experience in [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy). Authenticate and check the operation grant on every page. A cursor is valid for a request only if its integrity, principal and query bindings match. Check current scope before retrieving the snapshot. Snapshot availability tests retention. A valid continuation proceeds to the operation checks. A temporary failure of the page reader returns 503 while the retained snapshot remains eligible. A successful continuation returns 200 with the next page from that snapshot.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Cursor valid for request?, Same effective scope?, Snapshot available? \
**Why:** Verify cursor integrity and bindings before trusting its scope. Check scope before testing snapshot availability so the caller cannot probe a lost scope.

| Cursor valid for request? | Same effective scope? | Snapshot available? | Response |
|---|---|---|---|
| false | - | - | 400 |
| - | false | - | 409 with code `collection-scope-changed`. Restart from the first page |
| - | - | false | 410. Restart from the first page |
| - | - | - | Continue |

For example, a Control plane admin requests Query's accuracy report with `GET /accuracy-reports?businessUnit=BU-A&limit=25`. The service first limits records to the authorized unit and applies the permitted filter and stable ordering at the report snapshot. Following `links.next` returns the next rows from that snapshot. For a Platform admin whose support permission was withdrawn after page one, the next privileged request returns 403 without report data, provided its access token remains valid.

### Partial representations

A plain GET returns the documented default representation. Use `include` to add relationships by their published paths relative to the root. A nested include names each relationship in sequence, separated by dots, and includes the ancestors needed to reach it. Use `fields` to select optional values by their fully qualified paths. Both parameters accept comma-separated entries. Without `fields`, the root and included relationships use their documented default projections. With `fields`, only the selected optional values and their required context are returned within that shape. Each field path starts with the singular lower camel case name of the root entity, follows the published relationship names from that root in order, and ends with the field name. Use a dot between segments. A collection uses its item entity as the root. Each operation lists its supported paths and the explicit includes they require. A selection preserves the normal response shape. A bare field name, an unknown field path or a missing required include identifies `fields` as invalid. An unknown relationship path identifies `include`. Check permission on every relationship in the path and on the field under [`§ REST API Style Guide § Credentials and errors § Request evaluation`](#request-evaluation). Restrict included records to those visible to the caller, throughout the requested relationships. Do not expose a forbidden value, its related record, or its existence through an include. Projecting a response cannot change the computation, provenance, committed business result or rules governing receipt of a complete delivery.

#### Field selection

The default projection or the supplied fieldset selects each optional field. A field is required when it carries mandatory identity, answer context, a product disclosure or a documented companion of a selected field. Apply field permissions before returning any part of the representation. Within an authorized projection, retain the specified reason for each unavailable metric. A partial business result uses the ordinary successful representation. HTTP 206 is reserved for range requests.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Selected?, Required?, Permitted?, Available?

| Selected? | Required? | Permitted? | Available? | Result |
|---|---|---|---|---|
| false | false | - | - | Omit the field |
| true | - | false | - | Deny the request |
| false | true | false | - | Deny the request |
| true | - | true | true | Return the value |
| false | true | true | true | Return the value |
| true | - | true | false | Return null with its specified reason |
| false | true | true | false | Return null with its specified reason |

For example, `GET /delivered-answers/7b33802e-5b9f-4ca0-9d15-d240f7f98b67?include=positioningCandidates.simulatedOutcome` includes each positioning candidate and its available simulated outcome using their default projections. `GET /delivered-answers/7b33802e-5b9f-4ca0-9d15-d240f7f98b67?include=positioningCandidates.simulatedOutcome&fields=deliveredAnswer.positioningCandidates.simulatedOutcome.volume` requests only the optional volume metric, under each candidate whose simulation produced an outcome. When simulation did not complete, the candidate retains its null `simulatedOutcome`. When an outcome exists but its selected volume is unavailable, the outcome carries the reason. A returned simulated outcome can contain `{"volume":null,"unavailableReasons":{"volume":"missing-model-input"}}`. An unselected optional margin field is absent. The answer still carries its business unit, decision context and required explanation of the unavailable value.

### Compatibility

For the integration guarantee, see [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades). Compare each candidate OpenAPI contract with the last published version and run existing consumer examples against the candidate producer. Read the schemas and the promised behavior, including authorization, default projections, default ordering and retries. Clients tolerate unknown optional response members.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Previously valid requests still accepted?, Published response and behavior guarantees preserved?

| Previously valid requests still accepted? | Published response and behavior guarantees preserved? | Release decision |
|---|---|---|
| false | - | Introduce a new major contract with a migration path |
| true | false | Introduce a new major contract with a migration path |
| true | true | Compatible in the current major version |

Adding an optional response description preserves an existing consumer that ignores unknown members. Requiring a previously optional request filter rejects an old request. Renaming a published field or changing its meaning, type or default order breaks a response guarantee. During migration, run the original request against the supported old version and check that it still succeeds.

### Standards and conventions

HTTP methods, statuses and retry semantics follow [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110). Error representations follow [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457). Bearer challenges and access-token handling follow [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750) and [OAuth Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700), with one development exception. Sending a bearer token over machine-local Aspire HTTP under [`specs/application/technical/stack.md § Technical Stack § Web transport`](/specs/application/technical/stack.md#web-transport) departs from the requirement for TLS or equivalent transport security.

The published interface uses [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.1.html). Opaque page tokens and fresh authorization on continuation follow [Google AIP-158](https://google.aip.dev/158). PriceHorizon defines its named filters, field selections, page limits, snapshot guarantees and required answer context.
