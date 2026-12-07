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
| Control plane admin | Manages a business unit's own configuration, reference data, thresholds, and review queues, reviews forecast evidence and accuracy in bulk for that business unit, sees its audit log, Acme AI's own access included ([`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility)), and can temporarily raise PriceHorizon's application logging detail for it ([`specs/application/product/tenant-administration/application-log-control.md § Application Log Control`](/specs/application/product/tenant-administration/application-log-control.md#application-log-control)), scoped to that business unit alone. It can also see which application and model versions the installation as a whole currently runs ([`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades)). A client may separately authorize this role to register a business unit for the installation. Registration confers no access to the unit. | |
| Identity admin | Manages the mapping between the customer's own identity system and PriceHorizon's business units and roles, and sees the record of every change to it, not scoped to any single business unit | A mistake in that mapping could affect access across every business unit |
| Platform admin | Acme AI's own staff, onboarding an installation, executing an Acme AI-managed upgrade for a customer (a self-managed upgrade's own execution is described in [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades) instead), diagnostic support access, seeing which application and model versions an installation currently runs ([`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades)), and reviewing evidence and forecast accuracy in bulk across every business unit an installation hosts. It never reviews the client's business configuration itself | Acme AI tunes the platform from that bulk review |

[`specs/application/product/architecture.md § Diagrams § Using and Administering`](/specs/application/product/architecture.md#using-and-administering) renders this.
