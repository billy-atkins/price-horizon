---
technical-specs:
  - specs/application/technical/control-plane-service/control-plane.md
  - specs/application/technical/data-model.md
  - specs/application/technical/identity-and-access.md
---

## Roles

PriceHorizon's roles distinguish everyday use from administration:

**Reference Key:** Role \
**Required:** Description

| Role | Description | Why |
|---|---|---|
| Query user | Asks questions and explores answers in the business units where the person holds Query access. Opening a saved answer follows [`specs/application/product/identity-and-access/retained-answer-access.md § Retained Answer Access`](/specs/application/product/identity-and-access/retained-answer-access.md#retained-answer-access). | |
| Control plane admin | Manages configuration, reference data, thresholds and review queues for authorized units. Reviews forecast evidence and accuracy in bulk for one selected authorized unit at a time under [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy). Sees unit and installation events under [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility). Can request temporary diagnostic detail for an authorized unit under [`specs/application/product/tenant-administration/application-log-control.md § Application Log Control`](/specs/application/product/tenant-administration/application-log-control.md#application-log-control). Can inspect installed versions under [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades). A separate client permission allows unit registration without granting access to the new unit. | |
| Identity admin | Manages the mapping between the customer's own identity system and PriceHorizon's business units and roles, and sees the record of every change to it, not scoped to any single business unit | A mistake in that mapping could affect access across every business unit |
| Platform admin | Acme AI staff onboard installations and provide authorized diagnostic support. They execute upgrades the client assigns to Acme AI under [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades). They can inspect the current application and model versions under [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades). Their bulk review covers forecast evidence and accuracy across the installation and excludes client business configuration. | Acme AI uses the review to evaluate forecast quality. |

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) renders this.
