# PriceHorizon: Product Specifications

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `vision.md` | The RGM vision: the narrative destination this product delivers |
| `architecture.md` | How PriceHorizon's capability domains fit together across business units and roles, with diagrams of how the answer takes shape, how evidence supports it, how using and administering stay apart, and what the user sees when an answer falls short |
| `roles.md` | The roles PriceHorizon defines, distinguishing everyday use from administration, which every domain relies on and no domain holds |
| `answer-engine/` | Predict, Position, Simulate, Drill-down, and the decision context they are asked in: the core answer capability. See `answer-engine/index.md`. |
| `trust-and-explainability/` | The guarantees the answer engine makes, the ceiling on certainty across stages, and what PriceHorizon saves and shows when a stage fails, including what the user sees on reopening. See `trust-and-explainability/index.md`. |
| `accuracy-governance.md` | How PriceHorizon checks each forecast against what happened, and how a Platform admin across the installation or a Control plane admin for one business unit reviews evidence, accuracy, and separate counts and coverage for committed deliveries and confirmed receipts |
| `tenant-administration/` | How the client manages business unit settings, reference data, and source connections, resolves review queues, reviews audit events by role, and requests more detailed application logging. See `tenant-administration/index.md`. |
| `identity-and-access/` | How PriceHorizon keeps using and administering apart, uses customer sign-in and claim mappings to govern access, and decides who can reopen a saved answer. See `identity-and-access/index.md`. |
| `platform-and-compliance-operations/` | Deployment, versioning, and onboarding verification. See `platform-and-compliance-operations/index.md`. |
| `logging-and-traceability.md` | How the audit log records who acted and when, the application log helps diagnose execution, and answer lineage explains a figure, and who can see each record |
