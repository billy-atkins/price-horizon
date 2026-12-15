# PriceHorizon delivery roadmap

Use this checklist to pick up the next piece of work. The [portfolio strategy](pricehorizon-portfolio-strategy.md) explains the priorities. The [product](../specs/application/product/architecture.md) and [technical](../specs/application/technical/architecture.md) specifications govern behavior.

## Keeping the list current

- Each checkbox can close independently. Check it with `[x]` and link the merged change or recorded result, or remove the line once that evidence is available elsewhere.
- Close a design item when the design is complete. Leave its build and verification items open until their own outcomes are demonstrated. If a design splits, replace its item with the remaining pieces.
- Move any unresolved audit references to the item that will address them before removing a line. Remove empty headings. Keep design approvals and daily progress in the project’s existing records.

## Local developer experience

Start with the baseline and the Aspire design. The [planned profiles](pricehorizon-portfolio-strategy.md#planned-startup-profiles) can then progress independently. Demo has priority.
- [ ] Measure the starting point. On a clean checkout, try the [Model Service setup](../backend/model-service/README.md), [first publication](../backend/materialization-service/README.md) and [browser setup](../backend/query-service/README.md). Record elapsed time, machine requirements, manual steps and the first blocker in each.
- [ ] Design the Aspire local developer experience. Settle what AppHost manages, how a developer signs in, how readiness is reported and which data a reset may remove. Reconcile the project map, test instructions and local environment boundaries (F16, F21, F46).
- [ ] Build the default Demo profile. Launch from the repository root with fixture-backed inference and deterministic interpretation. Prepare the images and sample publication without manual builds, a model download or a provider key.
- [ ] Verify Demo on a second machine or clean checkout. Have another engineer sign in, submit the sample question, diagnose a blocked dependency, stop and restart without duplicate data, then reset only demo-owned state. Compare with the baseline. Record any answer-delivery limitation separately.
- [ ] Deliver the Development profile. Demonstrate a service edit and retry with only its required dependencies and no manual rebuild of unrelated images.
- [ ] Deliver the optional AI-enabled profile. Show which interpreter ran, diagnose a missing model and demonstrate an explicit return to Demo. Keep external calls opt-in.

## Access and data boundaries

These reviews can proceed alongside local setup. Settle access to retained content before exposing it in the browser.
- [ ] Design support authorization. Reconcile the current role mapping, installation permission, emergency access and withdrawal rules. Cover federated sign-in and denial in scenarios (F1, F32).
- [ ] Clarify administrative authority. Check who can change mappings and retention, and give denial and override decisions one authoritative home (F18, F19).
- [ ] Review data leaving the installation. Align residency claims with authorized provider payloads. Cover onboarding, local rendering and upgrade compatibility in the relevant scenarios and overview (F3, F23, F38).
- [ ] Decide who may compare retained answers. Identify the intended operator and record the access decision before exposing a comparison.

## Answer delivery and history

At the [December 2026 baseline](https://github.com/billy-atkins/price-horizon/commit/bef068f), the [question endpoint](../backend/query-service/IntakeApi.cs) returns `503 delivery-unavailable` after successful selection. The [selection test](../tests/backend/query-service/ForecastSelectionContract.cs) expects that response. Use the same [sample question](pricehorizon-portfolio-strategy.md#planned-walkthrough) throughout.
- [ ] Design answer commitment and receipts. Distinguish the original forecast from each delivery, questions without deliveries and confirmed receipts. Settle the audit attribution and lineage references (F4, F5, F6, F9).
- [ ] Build answer commitment. Replace the expected delivery failure with a committed answer and expose it through the question endpoint.
- [ ] Verify receipts. Disconnect before acknowledgement and show that a repeated valid acknowledgement counts once.
- [ ] Design the evidence view. Establish how a reviewer traces an option price to its evidence. Align the answer diagram, sources and rendered layout (F7, F8, F47).
- [ ] Display an answer. Trace a figure in the browser through forecast selection, positioning, simulation and grouping.
- [ ] Reopen a saved answer. After a refresh, compare the original figures and wording with a fresh answer and explain any differences.
- [ ] Review audit visibility and retention. Settle search filters, permitted detail, logging and retention scenarios. Check that failures before a forecast and unconfirmed deliveries remain distinguishable (F10, F13, F30, F37).
- [ ] Verify accuracy reporting. Exercise boundary verdicts and coverage gaps with synthetic actuals. Score a reused forecast once while counting deliveries and receipts separately (F31).

## Forecast and simulation integrity

Take up each item with the design that touches the corresponding calculation or display.
- [ ] Preserve local competitor evidence. Separate forecast coverage from Brand A comparison eligibility. Check allocation limits, metric pivots and the drill-down diagram (F2, F24, F34).
- [ ] Reconcile forecast inputs. Check monetary precision, announcement routing, question embedding and the live forecast decision. Exercise unsupported requests and zero contributions (F12, F22, F26, F28, F33).
- [ ] Reconcile confidence and missing inputs. Align optional fields with unavailable outcomes, preserve simultaneous validation issues and verify scoring dates, warnings and evidence on replay (F11, F25, F29, F36).
- [ ] Clarify positioning and grouping. Separate threshold configuration from eligibility. Test ordering, missing measures, parity and historical grouping (F27, F35).

## Recovery and isolation

Begin with the existing access and publication tests. Use committed deliveries for the saved-answer exercises. Keep redacted evidence and recovery instructions with each result.
- [ ] Revoke access mid-question. Reproduce the [clarification scenario](../tests/acceptance/Intake.feature) and verify denial and its audit record.
- [ ] Interrupt publication. Extend the [publication exercise](../tests/backend/materialization-service/FirstPublication.cs) with a worker restart. Show the previous publication remains readable until a complete successor takes over.
- [ ] Race two live requests. Show that one reusable forecast wins and both deliveries reference it.
- [ ] Stop inference. Compare a stored forecast, a live miss and an incomplete simulation. Record the user-visible result and the recovery steps.
- [ ] Restart Query. Confirm an authorized user can reopen the original answer after restart.
- [ ] Verify saved-link access. Withdraw the original asker’s grant and show that the saved link reveals no protected content.

## Model evolution

Begin after the fixed example can be replayed. Keep quantitative inference independent of language-model selection.
- [ ] Design a synthetic alternative for one model. Define its supported inputs, version and disclosure. Preserve exact fixture matching for regression tests.
- [ ] Demonstrate substitution. Change an input beyond the fixtures, identify the illustrative result and its version, then replay the original example.
- [ ] Publish the engineering walkthrough. Connect the decision, specification change, review finding, implementation, tests and independent verification in a reproducible example.

## Shared audit follow-ups

The F references come from the December 2026 application audit. [PR #200](https://github.com/billy-atkins/price-horizon/pull/200) resolved the citation links. Recheck each remaining issue against the current files. Work on these items alongside the relevant designs.
- [ ] Resolve request errors. Establish which response wins when several checks fail and verify it with a concrete request (F17).
- [ ] Review product decisions. Separate the bundled cases for access, pricing, delivery and administration. Assign each unresolved decision to its own capability design (F39).
- [ ] Review technical decisions. Split publication, extraction, routing, calculation and reporting cases among their service designs (F40).
- [ ] Reconcile counterpart references. Check both directions between product promises and their technical mechanisms, including the engineering overview and service contracts (F14, F15, F41).
- [ ] Consolidate shared rules. Place open questions at the level shared by their consumers and remove duplicate infrastructure and API rules (F42, F44).
- [ ] Finish the editorial review. Replace directional references, clarify service prose and place citations beside the claims they support (F20, F43, F45).

## Deferred work

Keep CI/CD, cloud infrastructure and release automation for a later phase. Revisit commercial feeds and trained models when the synthetic example supports a meaningful comparison. Predictive accuracy needs separate evidence from held-out observations.
