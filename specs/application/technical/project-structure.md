## Project Structure

This map defines the intended source layout for implementation. The project locations refine the code roots in [`specs/application/technical/stack.md § Technical Stack`](/specs/application/technical/stack.md#technical-stack). Each container row produces one image. One application release selects the application images together. Registered quantitative models keep their own versions. The backend solution builds the backend service executables, their shared libraries, the local AppHost and the backend tests. The acceptance solution builds its runner separately. The Local Tasks in [`specs/application/technical/environments.md § Environments § Local`](/specs/application/technical/environments.md#local) specify how to build and start the system.

**Reference Key:** Project \
**Required:** Location, Runs As, Responsibility, Verification

| Project | Location | Runs As | Responsibility | Verification |
|---|---|---|---|---|
| Web UI | `web` | Container | Renders answers, scoped reports and administration screens. Calls Query for forecast answers and scoped accuracy reports. Calls Control Plane for administrative reads and authorized changes. | Vitest under `web`, browser scenarios under `acceptance-tests`. |
| Query Service | `backend/PriceHorizon.Query` | Container | Owns the live question path, authorization at read time, answer commitment, acknowledgements and scoped accuracy reporting. | Backend tests exercise publication selection, scope, commitment and receipt handling. |
| Materialization Service | `backend/PriceHorizon.Materialization` | Container | Owns ingestion, scheduled computation, publication and comparison with realized outcomes. | Backend tests exercise publication atomicity, scheduled calculations and outcome comparisons. |
| Control Plane Service | `backend/PriceHorizon.ControlPlane` | Container | Owns authorized configuration changes and administrative operations, including role and scope mappings. | Backend tests exercise authorized writes and denied operations. |
| Model Service | `model-serving` | Container | Serves versioned quantitative models through FastAPI. The calling computation identifies the model version and supplies the model inputs. | Python tests under `model-serving` check inference contracts and model-version selection. |
| Aspire AppHost | `backend/PriceHorizon.AppHost` | Local executable | Starts the containers and supplied dependencies, provides endpoints and settings, declares readiness dependencies and exposes the dashboard. | Whole-system tests start this composition through Aspire testing support. |
| Acceptance tests | `acceptance-tests/PriceHorizon.AcceptanceTests` | Test runner | Drives the running application with product-file scenario tags and synthetic data. | The acceptance solution runs from `acceptance-tests`. |

The shared Predict library lives at `backend/PriceHorizon.Predict`. Query and Materialization invoke it in process. It ships in both consumers' images.

AppHost supplies configuration, service addresses and readiness dependencies to the local containers. The Web UI uses Query and Control Plane through the application API. The Model Service handles quantitative inference. Ollama supplies local language-model inference as an external dependency. The acceptance runner uses the same AppHost composition with synthetic data. The corresponding service relationships appear in [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) and [`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Trust Boundaries`](/specs/application/technical/architecture.md#trust-boundaries).

### Contract Verification

**Reference Key:** Contract \
**Required:** Producer Verification, Consumer Verification, Whole-System Check

| Contract | Producer Verification | Consumer Verification | Whole-System Check |
|---|---|---|---|
| Completed forecast publication | `backend/tests/Materialization` verifies atomic publication with pinned inputs, versions and rationale. | `backend/tests/Query` verifies selection of the last complete authorized publication, including the first-publication case. | The tagged forecast scenario observes the published result through the UI. |
| Shared Predict computation | `backend/tests/Predict` verifies the computation against pinned inputs. | `backend/tests/Materialization` and `backend/tests/Query` verify scheduled and eligible live callers supply the required context. | The forecast scenarios exercise the scheduled and live paths. |
| Quantitative inference | `model-serving/tests` verifies the FastAPI request, version and response contract. For the local collection in [`specs/application/technical/environments.md § Environments § Local`](/specs/application/technical/environments.md#local), exercise every pair at that boundary, including repeated and reordered calls. Vary object field order and insignificant whitespace while preserving the match. Starting from a match, separately vary only the model identity, only its pinned version and only one input difference (array order, field presence, JSON type or value). Each valid variation must return its own paired response or identify the missing fixture. Send a valid request whose full key is absent from the collection and verify that the missing-fixture error identifies the requested model, pinned version and input key. Exercise each local fixture readiness outcome. | `backend/tests/Predict` verifies versioned responses and inference failure. `backend/tests/Query` verifies simulation requests for every candidate, pinned versions and metric availability when a call fails on a reused forecast. | Through the AppHost-hosted service, exercise fresh Predict inference and verify that a published forecast hit invokes simulation for every candidate with zero fresh Predict calls. Keep the fixture results identifiable as integration evidence. |
| Answer and receipt | `backend/tests/Query` verifies the committed answer, provenance and duplicate acknowledgement handling. | `web/tests` verifies rendering and acknowledgement behavior. | Browser scenarios exercise delivery and evidence visibility. |
| Administrative operations | `backend/tests/ControlPlane` verifies authorized installation-version, retention and routing views, permitted and denied writes, and the resulting scoped settings. | `web/tests` checks display of administrative values and submission of authorized changes. `backend/tests/Query` checks grant enforcement and immediate use of the saved stable-price threshold in new live computations. `backend/tests/Materialization` checks that scheduled forecasts adopt the threshold on their next computation. | Identity and administration scenarios exercise both authorized and denied paths. |
| Scoped accuracy reporting | `backend/tests/Materialization` verifies realized-outcome comparisons; `backend/tests/Query` verifies scoped aggregation and distinct answer and receipt counts. | `web/tests` verifies display of results and unavailable comparisons. | Accuracy scenarios exercise the report with synthetic data from multiple units. |

### Capability Ownership

The domains follow [`specs/application/product/architecture.md`](/specs/application/product/architecture.md). A tagged acceptance test exercises a product scenario across the participating projects. The project tests in [`§ Project Structure § Contract Verification`](#contract-verification) verify each side of an internal contract.

**Reference Key:** Product Domain \
**Required:** Participating Projects, Trace

| Product Domain | Participating Projects | Trace |
|---|---|---|
| Answer Engine | Web UI, Query, Materialization, Model | Follow scheduled publication into a scoped answer. Exercise live reuse and recomputation against the same pinned inputs. Backend golden-question tests and tagged acceptance scenarios verify the answer. |
| Trust & Explainability | Materialization, Query, Web UI | Trace evidence and versions from publication to the answer and its displayed rationale. Check provenance in backend tests and the visible result in acceptance tests. |
| Accuracy Governance | Materialization, Query, Web UI | Trace comparisons against actuals into the permission-filtered accuracy report. Check committed answers and confirmed receipts separately. |
| Tenant Administration | Control Plane, Web UI, Query, Materialization | Trace privileged changes and audit visibility from the admin screen to the authorized writer. Follow the Administrative operations contract to the live and scheduled threshold tests. |
| Identity & Access | Control Plane, Query, Web UI | Trace identity mapping to request-time role and scope enforcement. Test denied writes and cross-unit reads as well as allowed paths. |
| Platform & Compliance Operations | Web UI, Query, Materialization, Control Plane, AppHost | For synthetic onboarding, follow the Scoped accuracy reporting contract from Materialization through Query to the bulk view in the Web UI and its acceptance scenario. AppHost supplies local settings. Control Plane exposes the installed version. Distinguish locally exercised scenarios from proposed customer operations. |
| Logging & Traceability | Query, Materialization, Control Plane, Web UI | Locate the audit record, application telemetry and forecast lineage separately. Verify access, correlation and retention at the component that owns each record. |
