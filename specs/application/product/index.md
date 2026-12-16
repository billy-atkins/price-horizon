# PriceHorizon: Product Specifications

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `vision.md` | The RGM vision: the narrative destination this product delivers |
| `architecture.md` | How PriceHorizon's capability domains fit together across business units and roles, with diagrams of how the answer takes shape, how evidence supports it, how using and administering stay apart, and what the user sees when an answer falls short |
| `roles.md` | The roles PriceHorizon defines, distinguishing everyday use from administration, which every domain relies on and no domain holds |
| `answer-engine/` | How the business unit and kind of decision are resolved for each question, how Predict forecasts a competitor's effective price, Position frames Brand A's options and Simulate compares their business outcomes, and what Drill-down shows as a Query user changes geography or metric at any stage. See `answer-engine/index.md`. |
| `trust-and-explainability/` | When figures repeat, how each stage shows its evidence and limits its confidence, what PriceHorizon saves and shows when recording, calculation, grouping or narration fails, and what the user sees on reopening. See `trust-and-explainability/index.md`. |
| `accuracy-governance.md` | How PriceHorizon compares forecasts with observed prices, why a verdict may be unavailable, and how a Platform admin across the installation or a Control plane admin for one authorized business unit at a time reviews forecast evidence, model accuracy, and separate counts and coverage for committed deliveries and confirmed receipts |
| `tenant-administration/` | How the client manages business unit settings, reference data, and source connections, reruns scheduled forecasts, resolves review queues, reviews audit events by role, and requests more detailed application logging without gaining log access. See `tenant-administration/index.md`. |
| `identity-and-access/` | How PriceHorizon keeps using and administering apart, uses customer sign-in and claim mappings to govern access, and decides who can reopen a saved answer. See `identity-and-access/index.md`. |
| `platform-and-compliance-operations/` | Self-hosted deployment, data residency, client control of support access and upgrades, limits on what reaches frontier models, and how a Platform admin verifies forecast publication, answer commitment, and receipt during onboarding. See `platform-and-compliance-operations/index.md`. |
| `logging-and-traceability.md` | Who can read each record, how the audit log tracks actions and outcomes, where application logs go for diagnosis, and how a Query user traces a figure to the forecast and evidence behind it |
