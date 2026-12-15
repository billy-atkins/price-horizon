# PriceHorizon: Product Specifications

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `vision.md` | The RGM vision: the narrative destination this product delivers |
| `architecture.md` | The product as a whole: every domain PriceHorizon's capabilities are organized around and how they compose, and the diagrams of how the answer composes, how it is built from evidence, how using and administering stay apart, and what an answer shows when it falls short |
| `roles.md` | The roles PriceHorizon defines, distinguishing everyday use from administration, which every domain relies on and no domain holds |
| `answer-engine/` | Predict, Position, Simulate, Drill-down, and the decision context they are asked in: the core answer capability. See `answer-engine/index.md`. |
| `trust-and-explainability/` | The guarantees the answer engine makes, the ceiling on certainty across stages, and what PriceHorizon saves and shows when a stage fails, including what the user sees on reopening. See `trust-and-explainability/index.md`. |
| `accuracy-governance.md` | How forecast accuracy is tracked against what actually happened, and reviewed in bulk by both a Platform admin and a Control plane admin |
| `tenant-administration/` | The client's own self-service configuration, review, and record-visibility surface. See `tenant-administration/index.md`. |
| `identity-and-access/` | How PriceHorizon keeps using and administering apart, uses customer sign-in and claim mappings to govern access, and decides who can reopen a saved answer. See `identity-and-access/index.md`. |
| `platform-and-compliance-operations/` | Deployment, versioning, and onboarding verification. See `platform-and-compliance-operations/index.md`. |
| `logging-and-traceability.md` | The different records PriceHorizon keeps about itself (audit log, application log, and answer lineage), what each answers and for whom, and why they are kept apart |
