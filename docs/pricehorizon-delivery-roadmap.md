# PriceHorizon delivery roadmap

Use this checklist to pick up the next piece of work. The [portfolio strategy](pricehorizon-portfolio-strategy.md) explains the priorities. The [product](../specs/application/product/architecture.md) and [technical](../specs/application/technical/architecture.md) specifications govern behavior.

## Keeping the list current

- Update this checklist in the change that completes an item. Link the relevant code, test or walkthrough so the evidence is available before the PR merges. Recheck the remaining findings, design count and next step.
- Each checkbox can close independently. Check it with `[x]` and link the merged change or recorded result, or remove the line once that evidence is available elsewhere.
- Close a design item when the design is complete. Leave its build and verification items open until their own outcomes are demonstrated. If a design splits, replace its item with the remaining pieces.
- Move any unresolved audit references to the item that will address them before removing a line. Remove empty headings. Keep design approvals and daily progress in the project’s existing records.

## Remaining implementation audit work

Start with **Unit Administration and Review**. Build on the [source review API](../backend/control-plane-service/SourceReviewApi.cs) and its [authorization tests](../tests/backend/control-plane-service/SourceReviewContract.cs). The [local developer experience](#local-developer-experience) can proceed in parallel.

Four findings from the December 2026 implementation audit remain across three designs. Check each against the merged code before agreeing on its scope. The F numbers in [Completed application spec designs](#completed-application-spec-designs) belong to a separate audit.

- [ ] **Unit Administration and Review** (finding 7). Complete management of unit claims, settings, reference data and sources. Connect the administration UI to the review queues and verify who can make each change. Keep installation routing under customer infrastructure control.
- [ ] **Realized Forecast Accuracy** (finding 9). Compare published forecasts with synthetic actuals and expose the evidence and accuracy report. Verify boundary verdicts and coverage gaps. Score a reused forecast once while counting deliveries and receipts separately.
- [ ] **Operational Audit History** (findings 10 and 20). Check writer attribution separately from the actor on each event. Complete refresh and release history, authorized search, export, retention and telemetry forwarding. Verify which details each role can see.

## Completed application spec designs

The December 2026 application spec audit reached a clean baseline in [PR #218](https://github.com/billy-atkins/price-horizon/pull/218). These links record the design decisions. The implementation checklist and walkthroughs track what runs locally.

- [x] Settle support authorization and administrative authority (F1, F18, F19, F32). [PR #203](https://github.com/billy-atkins/price-horizon/pull/203).
- [x] Define provider payloads, residency boundaries and installation checks (F3, F23, F38). [PR #204](https://github.com/billy-atkins/price-horizon/pull/204).
- [x] Define answer commitment, delivery lineage and receipts (F4, F5, F9). [PR #205](https://github.com/billy-atkins/price-horizon/pull/205).
- [x] Specify audit visibility, retention, receipt coverage and realized accuracy (F10, F13, F30, F31, F37). [PR #206](https://github.com/billy-atkins/price-horizon/pull/206) and [PR #207](https://github.com/billy-atkins/price-horizon/pull/207).
- [x] Separate local forecast coverage from Brand A eligibility (F2, F24, F34). [PR #208](https://github.com/billy-atkins/price-horizon/pull/208).
- [x] Reconcile forecast inputs, routing, monetary precision and evidence (F12, F22, F26, F28, F33). [PR #210](https://github.com/billy-atkins/price-horizon/pull/210).
- [x] Settle confidence, unavailable inputs and simultaneous validation issues (F11, F25, F29, F36). [PR #211](https://github.com/billy-atkins/price-horizon/pull/211).
- [x] Define positioning, grouping, option evidence, recovery and request error precedence (F17, F27, F35, F47). [PR #212](https://github.com/billy-atkins/price-horizon/pull/212).
- [x] Resolve product and technical decisions across publication, reference data and their consumers (F39, F40). [PR #213](https://github.com/billy-atkins/price-horizon/pull/213) and [PR #218](https://github.com/billy-atkins/price-horizon/pull/218).
- [x] Align evidence diagrams, counterpart references, local environments, shared rules and editorial guidance (F6, F7, F8, F14, F15, F16, F20, F21, F41, F42, F43, F44, F45, F46). [PR #218](https://github.com/billy-atkins/price-horizon/pull/218).

## Local developer experience

Start with the baseline and the Aspire design. The [planned profiles](pricehorizon-portfolio-strategy.md#planned-startup-profiles) can then progress independently. Demo has priority.
- [ ] Measure the starting point. On a clean checkout, try the [Model Service setup](../backend/model-service/README.md), [first publication](../backend/materialization-service/README.md) and [browser setup](../backend/query-service/README.md). Record elapsed time, machine requirements, manual steps and the first blocker in each.
- [ ] Design the Aspire local developer experience. Settle what AppHost manages, how a developer signs in, how readiness is reported and which data a reset may remove.
- [ ] Build the default Demo profile. Launch from the repository root with fixture-backed inference and deterministic interpretation. Prepare the images and sample publication without manual builds, a model download or a provider key.
- [ ] Verify Demo on a second machine or clean checkout. Have another engineer sign in, submit the sample question, diagnose a blocked dependency, stop and restart without duplicate data, then reset only demo-owned state. Compare with the baseline.
- [ ] Deliver the Development profile. Demonstrate a service edit and retry with only its required dependencies and no manual rebuild of unrelated images.
- [ ] Deliver the optional AI-enabled profile. Show which interpreter ran, diagnose a missing model and demonstrate an explicit return to Demo. Keep external calls opt-in.

## Access and data boundaries

- [x] Implement installation identity, support sign-in, emergency access and withdrawal. [PR #233](https://github.com/billy-atkins/price-horizon/pull/233).
- [x] Enforce customer consent for outbound model calls and record routing changes. [PR #234](https://github.com/billy-atkins/price-horizon/pull/234) verifies the three permitted payloads with synthetic providers. The [source preparation tests](../tests/backend/materialization-service/SourceContract.cs) also exercise extraction before and after consent withdrawal.
- [x] **Forecast Source Preparation** (implementation finding 6). [PR #236](https://github.com/billy-atkins/price-horizon/pull/236) added [synthetic source preparation](../backend/materialization-service/README.md#prepare-synthetic-sources), including product and geography matching, currency conversion, signal extraction and review decisions. The [hosted tests](../tests/backend/materialization-service/SourceContract.cs) verify publication, replay and vector isolation between business units.
- [ ] Decide who may compare retained answers. Identify the intended operator and record the access decision before exposing a comparison.

## Answer delivery and history

Use the same [sample question](pricehorizon-portfolio-strategy.md#planned-walkthrough) for the browser exercises.

- [x] Capture question inputs and current price evidence on forecast reuse. [PR #226](https://github.com/billy-atkins/price-horizon/pull/226).
- [x] Commit and display the answer, then reopen the saved link with the original figures and wording. [PR #228](https://github.com/billy-atkins/price-horizon/pull/228) and the [acceptance scenarios](../tests/acceptance/Intake.feature).
- [x] Check interrupted confirmation and duplicate receipts. The [browser tests](../tests/frontend/web/session.test.ts) keep the answer after a failed acknowledgement. The [Query contract](../tests/backend/query-service/ForecastSelectionContract.cs) records one receipt for concurrent confirmations.
- [x] Preserve local measures, confidence issues and explanations of zero contributions on replay. [PR #229](https://github.com/billy-atkins/price-horizon/pull/229).
- [ ] Trace one displayed figure through forecast selection, positioning, simulation and grouping in the browser. Record the evidence a reviewer can follow.
- [ ] After a publication refresh, compare the saved figures and wording with a fresh answer and explain any differences.

## Recovery and isolation

Keep redacted evidence and recovery instructions with each result.

- [x] Revoke access during clarification and verify denial and its audit record in the [acceptance scenario](../tests/acceptance/Intake.feature).
- [x] Race two live requests and verify that both answers reference the same winning forecast in the [Query contract](../tests/backend/query-service/ForecastSelectionContract.cs).
- [x] Withdraw the asker's grant and verify that the [saved answer request](../tests/backend/query-service/ForecastSelectionContract.cs) returns `403`.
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
