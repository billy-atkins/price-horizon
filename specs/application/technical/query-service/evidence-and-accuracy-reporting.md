## Bulk Evidence and Accuracy Report

Use the same report for [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy) and [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification). Resolve the person’s current business unit access under [`specs/application/technical/identity-and-access.md § Business unit access, federated`](/specs/application/technical/identity-and-access.md#business-unit-access-federated). Read each grant under [`specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping`](/specs/application/technical/data-model.md#idp-claim-mapping). Platform access follows [`specs/application/technical/identity-and-access.md § Platform admin access`](/specs/application/technical/identity-and-access.md#platform-admin-access).

### Who sees which business units

Apply the selected unit filter within the permitted scope. For an escalation, the Platform admin examines the same unit records the Control plane admin reviewed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Role \
**Input Values:**
  - Role: "Control plane admin", "Platform admin"

| Role | Business units in scope |
|---|---|
| Control plane admin | The selected business unit for which the administrator holds the grant |
| Platform admin | Every business unit the installation hosts |

### Report assembly

Select successfully published batch forecasts and committed live forecasts, one per immutable ID in the authorized unit selection. Resolve their rationale and retrieval trace, origin, target window and dated comparison state. For a scored forecast, use its immutable outcome for observed price, actuals vintage, signed error and verdict. For an unscored forecast with a retained check, use that check’s latest state, reason and any known signed error, with no verdict. Before the first scheduled check, supply the initial state and reason under [`§ Bulk Evidence and Accuracy Report § Initial comparison`](#initial-comparison) in the forecast rows. Freeze them with the report snapshot so a later check affects only new reports. Missing historical errors remain unknown. Only distinct scored outcomes enter the accuracy denominator.

Associate each retained forecast-bearing question with its committed delivery and forecast within the same unit. Use the first accepted receipt under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance) for confirmation. Both counts use the original question time. For each measure show the total for the requested interval and split that same set of delivery IDs by original question time at the measure’s covered start. Show the count before that instant as earlier retained evidence and the rest as the certified count. With no certified interval all retained matches belong to the earlier group. Restrict access to individual questions under [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility). Identify incomplete coverage for each count under [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - permitted units
  - forecast rows
  - delivered activity
  - activity interval
  - retained since
  - receipts retained since
  - confirmed activity

**Output:**
  - accuracy report

**Runs When:**
  - an authorized administrator requests the evidence and accuracy report

| Step | Action |
|---|---|
| 1 | Set report rows to for f in forecast rows[list contains(permitted units, item.unit)] return {forecast: f.id, unit: f.unit, evidence: f.evidence, state: f.state, reason: f.reason, signed error: f.signed error, outcome: f.outcome, deliveries: delivered activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end].delivery, confirmations: confirmed activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end].delivery, earlier commitments: count(delivered activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end and item.at < retained since]), certified commitments: count(delivered activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end and item.at >= retained since]), earlier confirmations: count(confirmed activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end and item.at < max([retained since, receipts retained since])]), certified confirmations: count(confirmed activity[item.unit = f.unit and item.forecast = f.id and item.at >= activity interval.start and item.at < activity interval.end and item.at >= max([retained since, receipts retained since])])} |
| 2 | Set accuracy report to {rows: report rows, requested: activity interval, covered from: if retained since > activity interval.start then min([retained since, activity interval.end]) else activity interval.start, covered until: activity interval.end, complete: retained since <= activity interval.start, confirmations covered from: min([activity interval.end, max([retained since, receipts retained since, activity interval.start])]), confirmations complete: max([retained since, receipts retained since]) <= activity interval.start} |
| 3 | End |

### Initial comparison

For a newly published or committed forecast awaiting its first check, compare the report opening time with the exclusive end of the target interval. Use the original terms under [`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § When a comparison is possible`](/specs/application/product/accuracy-governance.md#when-a-comparison-is-possible). No comparison has produced an outcome, signed error or verdict yet. Leave those values absent and exclude the forecast from the scored denominator.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Report opened before target interval end?

| Report opened before target interval end? | State | Reason |
|---|---|---|
| true | pending period | Target window still open |
| false | pending actuals | Awaiting the first scheduled check of comparable observations |

### History available for counting

Determine the earliest certified instant for each history at the report snapshot. The collection start is the beginning of uninterrupted recording for the evidence in question. The installation boundary advances under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit log purge`](/specs/application/technical/engineering-and-production-considerations.md#audit-log-purge) even when a completed scan removes no entries. An increase in retention cannot recover a deleted interval. Where purge history is incomplete, use only a continuous period that can still be established. Apply [`§ Bulk Evidence and Accuracy Report § Report assembly`](#report-assembly) to limit confirmation coverage to the intersection with question history.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Collection start and purge history known?, Continuous history otherwise established?

| Collection start and purge history known? | Continuous history otherwise established? | Earliest certified instant |
|---|---|---|
| true | - | Later of collection start and greatest applied purge cutoff, or collection start when no cutoff applies |
| false | true | First instant of the provably continuous retained period |
| false | false | Report snapshot |

## Facts

**Records:**
  - **Name:** receipts retained since \
    **Type:** number \
    **Means:** earliest certified instant for receipt evidence in UTC epoch milliseconds under [`§ Bulk Evidence and Accuracy Report § History available for counting`](#history-available-for-counting)

  - **Name:** confirmed activity \
    **Type:** list<context<unit: string, forecast: number, delivery: number, at: number>> \
    **Means:** distinct retained links with a receipt accepted under [`specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance`](/specs/application/technical/engineering-and-production-considerations.md#security-and-governance) by the report snapshot, carrying the unit, forecast, delivery and original question time in UTC epoch milliseconds

  - **Name:** permitted units \
    **Type:** list<string> \
    **Means:** business-unit codes permitted by the role and selected report filter. An empty scope produces no rows

  - **Name:** forecast rows \
    **Type:** list<context<id: number, unit: string, evidence: number, state: string, reason: string, signed error: number, outcome: number>> \
    **Means:** one forecast per immutable ID, with its rationale, comparison state and reason, optional scored outcome ID and the signed error from the selected outcome or check. The signed error is null when unknown

  - **Name:** delivered activity \
    **Type:** list<context<unit: string, forecast: number, delivery: number, at: number>> \
    **Means:** distinct retained audit-to-delivery links with question time in UTC epoch milliseconds permitted for the requested scope. A qualifying delivery references this forecast. A partial answer containing Predict qualifies

  - **Name:** report rows \
    **Type:** list<context<forecast: number, unit: string, evidence: number, state: string, reason: string, signed error: number, outcome: number, deliveries: list<number>, confirmations: list<number>, earlier commitments: number, certified commitments: number, earlier confirmations: number, certified confirmations: number>> \
    **Means:** one row per forecast in scope, preserving all eligible delivery and confirmation IDs and the earlier and certified counts for each measure

  - **Name:** activity interval \
    **Type:** context<start: number, end: number> \
    **Means:** the requested nonempty interval of question times through the report snapshot, in UTC epoch milliseconds, including start and excluding end

  - **Name:** retained since \
    **Type:** number \
    **Means:** earliest certified instant for question evidence in UTC epoch milliseconds under [`§ Bulk Evidence and Accuracy Report § History available for counting`](#history-available-for-counting)

  - **Name:** accuracy report \
    **Type:** context<rows: list<context<forecast: number, unit: string, evidence: number, state: string, reason: string, signed error: number, outcome: number, deliveries: list<number>, confirmations: list<number>, earlier commitments: number, certified commitments: number, earlier confirmations: number, certified confirmations: number>>, requested: context<start: number, end: number>, covered from: number, covered until: number, complete: boolean, confirmations covered from: number, confirmations complete: boolean> \
    **Means:** the forecast rows, requested and retained bounds, and whether counts cover the entire request. Equal covered bounds denote no certified coverage
