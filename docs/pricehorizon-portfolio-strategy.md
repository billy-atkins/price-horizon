# PriceHorizon portfolio strategy

A pricing leader asks where a competitor’s price is headed and what Brand A could do about it. A platform engineer reviewing the answer should be able to explain who could see it, where each figure came from and what happens when a dependency fails.

PriceHorizon uses that question to demonstrate a greenfield build with [Spec of Record](../README.md). The goal is for another engineer to reproduce the result on one machine, trace a decision from a product promise to a test and see how the system responds when the rule changes.

## What a reviewer can inspect today

The following examples describe source code at [revision b3cdfcd](https://github.com/billy-atkins/price-horizon/commit/b3cdfcd48f9583e2862d818cc9ac1729c91d02cd). The linked tests show what the authors check. A recorded run is still needed to demonstrate the results.

**Current limit.** [Question intake](../backend/query-service/IntakeApi.cs) returns `503 delivery-unavailable` after successful forecast selection. The [selection contract](../tests/backend/query-service/ForecastSelectionContract.cs) expects that response. The planned walkthrough depends on completing that delivery path.

**Access changes during a question.** Start with [Decision Context](../specs/application/product/answer-engine/decision-context.md) and [federated access](../specs/application/technical/identity-and-access.md). Follow the grant lookup and denial in [IntakeApi.cs](../backend/query-service/IntakeApi.cs). The [browser scenario](../tests/acceptance/Intake.feature) and [step definitions](../tests/acceptance/IntakeSteps.cs) exercise clarification, withdraw mappings in the disposable database, and assert a denial and one denial event. The browser uses a mock interpreter. Reopening a saved answer needs a separate test against [Retained Answer Access](../specs/application/product/identity-and-access/retained-answer-access.md).

**Publication under failure.** Read the [materialization contract](../specs/application/technical/materialization-service/forecast-materialization.md) alongside [FirstPublication.cs](../tests/backend/materialization-service/FirstPublication.cs). The test examines staged rows, exhausted retries and publication identity. A worker crash and restart is a separate experiment. Capture the old and new publication IDs and what a concurrent reader observed.

**Model substitution.** [Forecast.cs](../backend/predict/Forecast.cs) and [Simulation.cs](../backend/query-service/Simulation.cs) use the same inference abstraction. The [Python service](../backend/model-service/service.py) looks up exact requests and [the loader](../backend/model-service/fixtures.py) expects 50 pairs. Keep missing-fixture failures visible. A silent fallback to generated numbers would mask broken contracts.

## Local developer experience comes first

Run PriceHorizon on one developer machine. Defer CI/CD, cloud infrastructure and release automation. A reviewer should be able to start the example, run a local check, inspect a failure and stop the services without a cloud account.

Make [Aspire AppHost](../app-host/Program.cs) the entry point for someone opening the repository for the first time. The [current local instructions](../specs/application/technical/environments.md#local) require five application image builds before launch. The goal is for this command to handle those builds after the developer installs the prerequisites. The profiles and startup behavior described here are planned work.

```powershell
dotnet run --project app-host
```

### Planned startup profiles

| Profile | Workload | Verification |
|---|---|---|
| Demo (default) | The application with real local authentication, storage and workflows, synthetic data, deterministic question interpretation and fixture-backed quantitative inference. Skip Ollama and external calls. | A reviewer can sign in and submit the supplied question without a model download, provider key or separate seed command. Identify simulated inputs in the walkthrough. |
| Development | The services needed for the selected task and their dependencies. Support debugging and a short edit, rebuild and retry cycle. | A developer can change a service and observe the change without manually rebuilding unrelated images. Document which tasks need the full environment. |
| AI-enabled | The application with a real language model. Provision or verify the configured local model on demand. Use an external provider only when explicitly configured and authorized. | Identify the active interpreter. If it is unavailable, explain the missing model or configuration and offer a deliberate switch to Demo. Never silently substitute a fixture. |

### First-run goals

- **Prepare.** One guide lists prerequisites, supported profile choices, local addresses and troubleshooting. Check the container engine, tool versions and port conflicts early. Name the failing prerequisite and its remedy.
- **Build and start.** AppHost coordinates builds from the checkout, supplies endpoints and generates disposable local credentials. Give the reviewer a safe way to sign in. Keep secrets out of shared logs, screenshots and source control.
- **Seed.** Load the synthetic identities and publish the sample grid through the application workflow. Repeating startup must leave one usable demo dataset without overwriting developer changes.
- **Check readiness.** Distinguish a responding process, a ready dependency and a usable demonstration. Surface the selected profile, publication state and a corrective action for failures. A stored forecast can remain readable during an inference outage. Show that limited availability accurately.
- **Recover and stop.** Use the dashboard to identify a failed resource and retry it. Document normal shutdown separately from an explicit reset of demo-owned state. Preserve unrelated containers, volumes and developer data.

### Proof before expanding the demo

Record a cold start and a repeat start on the same machine. Capture prerequisites, elapsed time to sign-in and publication, peak memory, disk use and any manual intervention. Test a missing image, an occupied port and an unavailable interpreter. Verify recovery without clearing unrelated data. Run publication and browser checks separately so each failure has an identifiable cause.

Use the existing access-denial scenario as the first browser check. Until answer commitment is implemented, report the delivery limitation explicitly. A successful startup alone cannot establish that a reviewer received an answer.

## Planned walkthrough

Use the [synthetic publication](../backend/materialization-service/fixtures/first-publication.json) for demo-unit, demo-brand and demo-market-1. Start with a one-month strategic pricing decision. The checked-in simulation examples cover November 2026 for this market. Confirm the entire request against the pinned inputs before recording a walkthrough.
- Sign in and ask “Forecast demo-brand in demo-market-1 for 1 month.” Select the strategic decision if prompted. Show the selected unit, forecast window and source publication.
- Open a forecast driver. Trace the displayed amount to its inputs, model version and computation. Show how a suggested price changes projected volume and margin. Label the quantitative outputs as illustrative.
- Reopen the saved answer after a publication changes. Compare the original figures and wording with a fresh answer. Show which values belong to the forecast and which belong to the delivery.
- Remove the asker's grant and retry the saved link. Demonstrate denial without disclosing the saved question or figures. Show the permitted audit evidence separately.
- Interrupt a refresh before publication. Show that readers still see the last complete publication. Recover the worker and demonstrate one complete successor with no mixed versions.

## What to build, simulate and defer

| Area | Decision | Evidence |
|---|---|---|
| Question, forecast and options | Keep scheduled forecasts, live selection, positioning, simulation, grouping and confidence. Finish one browser path before expanding coverage. | A reviewer follows an option through its price, projected metrics and evidence. A failed later stage leaves completed results available. |
| Data and publication | Use synthetic observations and a repeatable feed. Exercise real storage, orchestration, retries and publication. | An interrupted refresh cannot reveal partial data. A stale run cannot overwrite a newer publication. |
| Identity and administration | Use real sign-in, current grants and isolated units. Prioritize revocation and one audited configuration change. | A second unit cannot see the first unit's evidence. A change affects the next eligible calculation and leaves the saved answer intact. |
| Language processing | Keep a real pretrained interpreter for interaction and a deterministic interpreter for acceptance tests. Retain a hosted-provider option for later demonstration. | Document which provider processed each input. Exercise external calls only with synthetic data and verified permissions. |
| Quantitative inference | Keep exact fixtures for regression tests. Add a separately selected synthetic provider for exploration when the fixed example works. | A new price yields a repeatable, explainable result. The recorded provider and version distinguish an illustration from a trained prediction. |
| Accuracy governance | Exercise the comparison pipeline with dated synthetic actuals. | A reused forecast is scored once. Deliveries and confirmed receipts are counted separately. Synthetic verdicts demonstrate accounting only. |
| Local operations | Document prerequisites, startup, readiness, shutdown and recovery using the existing tools. | A second engineer can identify which local dependency failed, restart it and verify the result using existing logs and stored state. |
| Later learning | Defer proprietary training, commercial feeds, a broad provider matrix and additional deployment targets. | Replace one synthetic model behind the existing contract. Compare it with a baseline on held-out periods and retain the old version for replay. |

These choices prioritize demonstration work. Existing product promises remain in force. Changing a promise requires a separate specification decision.

## How to measure robustness

| Exercise | Evidence |
|---|---|
| Disconnect after commitment, before acknowledgement | One committed delivery and no confirmed receipt. A valid repeated acknowledgement counts once. |
| Race two eligible live misses for the same key | One reusable forecast wins. Each committed delivery references it and contains projections derived from it. |
| Stop inference | A stored forecast remains readable. A live miss reports its failure. Missing simulation results are labeled and retain the available earlier stages. |
| Revoke access | Both a fresh request and a saved link enforce current grants. The denial exposes no protected content. |
| Restart a local service | Stop and restart Query while its database stays up. Verify readiness, sign in again and reopen a committed answer with the same figures. |
| Repeat from a clean checkout | Record prerequisites, setup time, failed steps, recovery instructions and cleanup. Keep secrets out of the evidence. |

For each run, keep the commit, data and model versions, command, expected outcome, observed result and a redacted trace or database assertion. Measure browser response time separately for published hits and live misses. Report sample size, hardware, median and 95th percentile, plus failures and timeouts. Treat the vision's ten-second example as a hypothesis until measured. State which components were simulated and which tests did not run.

## Review priorities

Use the [product overview](../specs/application/product/architecture.md) and [technical overview](../specs/application/technical/architecture.md) to decide what each change must preserve. Review the following questions with the capability they affect. Recheck the current revision before treating an earlier finding as unresolved.

| Area | Review Question |
|---|---|
| Access and data boundaries | Does support require both a current role and client permission? Which data can leave the installation, and what happens when permission is withdrawn? |
| Answer history | Can the reviewer distinguish the forecast, committed delivery and confirmed receipt? Who may search, compare or reopen each record? |
| Forecast and simulation integrity | Can a user still see a supported competitor price when the comparison is unavailable? Are rounding, missing inputs and every reason for unavailable confidence explicit? |
| Decisions and contracts | When several checks fail, which outcome wins? Can a reviewer follow that decision from the product promise to the technical rule and its test? |
| Consistency | Do the overview, diagrams and scenarios preserve the conditions in the governing rule? |

## Local milestones

- **Make local development repeatable.** Establish the baseline with the [Model Service test instructions](../backend/model-service/README.md), publication contract and [browser test instructions](../backend/query-service/README.md). Prioritize the default Demo path, then verify Development and AI-enabled separately. Compare first-run effort with the baseline before expanding application functionality.
- **Deliver one answer.** Trace the commitment rule from product promise to transaction, API response, browser and receipt test. Include a disconnected client. Preserve the prior failing example and the passing result on the new revision.
- **Prove recovery and isolation locally.** Start with access revocation and a service restart. Add the remaining exercises one at a time. Keep the commands, sanitized evidence and recovery notes alongside each example so another engineer can repeat it on demand.
- **Show how the system evolves.** Introduce a synthetic provider through a reviewed change. Retain the fixture suite. Show the decision record, reviewed specification changes, implementation annotations, tests and independent audit results. Publish a concise account of what changed after review.

A reviewer should leave with a runnable example, a traceable engineering decision and a failure they can reproduce. Claims about predictive quality, production scale and operational readiness require separate evidence.
