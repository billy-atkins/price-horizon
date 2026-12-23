# PriceHorizon delivery roadmap

Use the [portfolio strategy](pricehorizon-portfolio-strategy.md) to set priorities. The [product](../specs/application/product/architecture.md) and [technical](../specs/application/technical/architecture.md) specifications govern behavior.

## Local developer experience

Start with the baseline and the Aspire design. The [planned profiles](pricehorizon-portfolio-strategy.md#planned-startup-profiles) can then progress independently. Demo has priority.
- [ ] Measure the starting point. On a clean checkout, try the [Model Service setup](../backend/model-service/README.md), [first publication](../backend/materialization-service/README.md) and [browser setup](../backend/query-service/README.md). Record elapsed time, machine requirements, manual steps and the first blocker in each.
- [ ] Design the Aspire local developer experience. Settle what AppHost manages, how a developer signs in, how readiness is reported and which data a reset may remove.
- [ ] Build the default Demo profile. Launch from the repository root with fixture-backed inference and deterministic interpretation. Prepare the images and sample publication without manual builds, a model download or a provider key.
- [ ] Verify Demo on a second machine or clean checkout. Have another engineer sign in, submit the sample question, diagnose a blocked dependency, stop and restart without duplicate data, then reset only demo-owned state. Compare with the baseline.
- [ ] Deliver the Development profile. Demonstrate a service edit and retry with only its required dependencies and no manual rebuild of unrelated images.
- [ ] Deliver the optional AI-enabled profile. Show which interpreter ran, diagnose a missing model and demonstrate an explicit return to Demo. Keep external calls opt-in.

## Answer delivery and history

Use the same [sample question](pricehorizon-portfolio-strategy.md#planned-walkthrough) for the browser exercises.
- [ ] Decide who may compare retained answers. Identify the intended operator and record the access decision before exposing a comparison.
- [ ] Trace one displayed figure through forecast selection, positioning, simulation and grouping in the browser. Record the evidence a reviewer can follow.
- [ ] After a publication refresh, compare the saved figures and wording with a fresh answer and explain any differences.

## Recovery and isolation

Keep redacted evidence and recovery instructions with each result.
- [ ] Interrupt publication. Extend the [publication exercise](../tests/backend/materialization-service/FirstPublication.cs) with a worker restart. Show the previous publication remains readable until a complete successor takes over.
- [ ] Stop inference. Compare a stored forecast, a live miss and an incomplete simulation. Record the user-visible result and the recovery steps.
- [ ] Restart Query. Confirm an authorized user can reopen the original answer after restart.

## Model evolution

Begin after the fixed example can be replayed. Keep quantitative inference independent of language-model selection.
- [ ] Design a synthetic alternative for one model. Define its supported inputs, version and disclosure. Preserve exact fixture matching for regression tests.
- [ ] Demonstrate substitution. Change an input beyond the fixtures, identify the illustrative result and its version, then replay the original example.
- [ ] Publish the engineering walkthrough. Connect the decision, specification change, review finding, implementation, tests and independent verification in a reproducible example.

## Deferred work

Keep CI/CD, cloud infrastructure and release automation for a later phase. Revisit commercial feeds and trained models when the synthetic example supports a meaningful comparison. Predictive accuracy needs separate evidence from held-out observations.

## Completed work

The [application spec audit](https://github.com/billy-atkins/price-horizon/pull/218) reached a clean baseline in December 2026. The next local milestone is the [developer experience baseline](#local-developer-experience).

| Area | Evidence |
| --- | --- |
| Operational audit history (findings 10 and 20) | From the repository root with Docker running, use [VerifyHistory.ps1](../tests/backend/control-plane-service/VerifyHistory.ps1) to start isolated fresh and pre-migration databases, apply the upgrade twice across a restart and [check activation replay, rollback and retention](../tests/backend/control-plane-service/OperationalHistory.sql). The baseline commit must be available locally. [Hosted refresh tests](../tests/backend/control-plane-service/RefreshContract.cs) trace exported outcomes to manual requests and verify local collection. [Support checks](../tests/backend/control-plane-service/InstallationContract.cs) cover withdrawal and audit failures. [Browser tests](../tests/acceptance/AuditHistory.cs) cover delayed responses. [Interpreter checks](../tests/backend/query-service/ReleaseInterpreter.cs) use a local test double. Distribution, cloud operations and CI/CD remain deferred. |
| Answer delivery and replay | [Question evidence](https://github.com/billy-atkins/price-horizon/pull/226), [saved answers](https://github.com/billy-atkins/price-horizon/pull/228) and [explanations on replay](https://github.com/billy-atkins/price-horizon/pull/229). [Browser tests](../tests/frontend/web/session.test.ts) cover interrupted confirmation. |
| Access and concurrent requests | [Acceptance scenarios](../tests/acceptance/Intake.feature) cover withdrawal during clarification. [Query tests](../tests/backend/query-service/ForecastSelectionContract.cs) cover revoked access, concurrent forecast selection and duplicate receipts. |
| Installation controls | [Support access](https://github.com/billy-atkins/price-horizon/pull/233) and [outbound consent and routing](https://github.com/billy-atkins/price-horizon/pull/234). |
| Forecast Source Preparation (finding 6) | [PR #236](https://github.com/billy-atkins/price-horizon/pull/236) added [synthetic source preparation](../backend/materialization-service/README.md#prepare-synthetic-sources). [Hosted tests](../tests/backend/materialization-service/SourceContract.cs) verify publication, replay, consent withdrawal and vector isolation. |
| Refresh authorization and responses | [Grant checks](../backend/control-plane-service/RefreshAuthorization.cs) and [refresh methods](../backend/control-plane-service/RefreshApi.cs) now cite the rules they enforce. The [refresh contract](../tests/backend/control-plane-service/RefreshContract.cs) covers withdrawal, challenges and status responses. |
| Identity and unit administration (finding 7) | The [identity](../tests/acceptance/Identity.feature) and [unit](../tests/acceptance/Unit.feature) scenarios cover grants, registration without membership and enabling ScanTrack. Hosted tests check [configuration and replay](../tests/backend/control-plane-service/UnitContract.cs), [review decisions](../tests/backend/control-plane-service/SourceReviewContract.cs), [logging overrides](../tests/backend/query-service/UnitLogging.cs) and [retrieval and publication](../tests/backend/materialization-service/SourceContract.cs). |
| Realized forecast accuracy (finding 9) | [Synthetic comparisons](../tests/backend/materialization-service/AccuracyContract.cs) verify verdict boundaries, cutoffs and retries. [Coverage tests](../tests/backend/query-service/AccuracyCoverage.cs) distinguish retained and certified counts. The [browser scenario](../tests/acceptance/Accuracy.feature) checks separate receipts for two deliveries of one forecast, unit isolation and audited report pages. These checks establish accounting behavior. Predictive quality still needs held-out observations. |

## Maintaining this checklist

Update the roadmap in the change that completes an item. Link the code, test or walkthrough, move unresolved findings to the work that will address them, and confirm what to tackle next. Remove completed entries when their evidence is easy to find elsewhere. Keep design approval separate from implementation and verification.
