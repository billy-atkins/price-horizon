# PriceHorizon: Product Specifications

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `vision.md` | The RGM vision: the narrative destination this product delivers |
| `architecture.md` | How PriceHorizon's capability domains fit together across business units and roles, with diagrams of how the answer takes shape, how evidence supports it, how using and administering stay apart, and what the user sees when an answer falls short |
| `roles.md` | The roles PriceHorizon defines, distinguishing everyday use from administration, which every domain relies on and no domain holds |
| `answer-engine/` | How each question's business unit and kind of decision are resolved, how Predict forecasts a competitor's effective price, Position frames Brand A's options and Simulate compares their projected outcomes, and what Drill-down shows as a Query user changes granularity or metric at any stage. See `answer-engine/index.md`. |
| `trust-and-explainability/` | When PriceHorizon asks for clarification, when figures repeat, how each stage shows its evidence and limits its confidence, what PriceHorizon saves and shows when recording, calculation, grouping or narration fails, what users see on reopening and how Control plane admins check what happened during grouping. See `trust-and-explainability/index.md`. |
| `accuracy-governance.md` | How PriceHorizon compares forecasts with observed prices, why a verdict may be unavailable, and how a Platform admin across the installation or a Control plane admin for one authorized business unit at a time reviews forecast evidence, model accuracy, and separate counts and coverage for committed deliveries and confirmed receipts |
| `tenant-administration/` | How the client registers business units, manages settings, reference data and source connections, resolves review queues and reviews audit events by role, and how a Control plane admin checks answer commitments and receipt status, requests a rerun of scheduled forecasts or requests more detailed application logging without gaining additional log access. See `tenant-administration/index.md`. |
| `identity-and-access/` | How PriceHorizon keeps using and administering apart, uses customer sign-in and claim mappings to govern access, and decides who can reopen a saved answer. See `identity-and-access/index.md`. |
| `platform-and-compliance-operations/` | Self-hosted deployment, data residency, client control of support access, frontier model calls and independent application and model upgrades, and what a Platform admin can verify from retained evidence of forecast publication, answer commitment and authenticated receipt during onboarding. See `platform-and-compliance-operations/index.md`. |
| `logging-and-traceability.md` | Who can read each record, how the audit log tracks actions and outcomes, where application logs go for diagnosis, and how a Query user traces a figure to the forecast and evidence behind it |
