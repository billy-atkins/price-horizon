---
technical-specs:
  - specs/application/technical/control-plane-service/control-plane.md
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/query-service/evidence-and-accuracy-reporting.md
---

## Audit Log Visibility

[`specs/application/product/logging-and-traceability.md § Logging and Traceability`](/specs/application/product/logging-and-traceability.md#logging-and-traceability) distinguishes the audit trail from diagnostics and answer lineage. The client reviews activity according to the roles in [`specs/application/product/roles.md § Roles`](/specs/application/product/roles.md#roles).

Classify an entry as a change to a role or business unit grant, a question refused because the asker has no Query user grant in any unit, or other activity. An unresolved question has no business unit. An installation event concerns the installation as a whole.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reader, Scope, Event \
**Input Values:**
  - Reader: "Control plane admin", "Identity admin"
  - Scope: "Unit", "Installation", "Unresolved"
  - Event: "Grant change", "No Query user grant", "Other activity"

| Reader | Scope | Event | Visible entries |
|---|---|---|---|
| Control plane admin | Unit | - | Entries for the selected authorized unit |
| Control plane admin | Installation | - | Installation-wide entries including upgrades, Platform admin grant changes and external routing |
| Control plane admin | Unresolved | - | None |
| Identity admin | - | Grant change | All affected scopes |
| Identity admin | - | No Query user grant | That refusal |
| Identity admin | - | Other activity | None |

A grant in another unit does not expand the selection. The selected unit's activity includes
- Acme AI's access
- every configuration change made to the business unit's settings, and who made it
- the unit's questions and their outcomes, including the options, simulations and exact wording of each committed answer

Opening a retained question shows its recorded outcome. If the service committed an answer, the detail shows its original wording, option labels and order, figures, evidence links and receipt status. A client disconnect can leave that delivery unconfirmed. The first matching acknowledgement confirms receipt under [`specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification`](/specs/application/product/platform-and-compliance-operations/onboarding-verification.md#onboarding-verification). A question that failed before a forecast completed has no delivery to display.

The history preserves completed upgrades throughout the retention period under [`specs/application/product/platform-and-compliance-operations/versioned-upgrades.md § Versioned Upgrades`](/specs/application/product/platform-and-compliance-operations/versioned-upgrades.md#versioned-upgrades).

For each installation-wide external routing change made by the client's infrastructure team, the audit entry identifies the call kinds, providers and dated versions authorized before and after the change, including a change of provider or version for an existing call kind ([`specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models`](/specs/application/product/platform-and-compliance-operations/deployment-topology.md#frontier-models)).

Each grant entry identifies who made the change and which role and business unit it affects. A Platform admin grant applies across the installation.

A reviewer can open the committed answer within the authorized view. The activity record itself excludes underlying competitor pricing data, document contents and credentials.

The record covers every access Acme AI takes through PriceHorizon's own systems. That includes Acme AI's engineers reading the application log in the observability viewer shipped alongside PriceHorizon, where a client runs no observability system of its own. A business unit may instead grant Acme AI a scoped credential into the business unit's own external observability platform, to triage a specific issue using application log detail forwarded there. That access happens entirely outside PriceHorizon and does not appear here. The same residency choice that keeps that data off Acme AI's infrastructure in the first place also puts the record of that access outside what this audit log can promise to cover. Scoping that grant to what the issue needs, rather than to a standing account, is the business unit's responsibility to hold. It is the same discipline the business unit would apply to its own workforce's access to its own tools.

The Control plane admin initially sees the last 30 days. Filters select the actor, action and time window. A reviewer can select configuration changes by the setting changed and search retained answer wording by keyword. Competitor and geography filters use the forecast competitor and the originally requested geography. An unknown historical geography cannot match a specific geography. The view shows matching counts by day, identifies an empty result and preserves the selection when an entry opens.

The filtered set, exactly the entries matching, can be exported to hand to a security or compliance reviewer of the client's own. That reviewer needs no PriceHorizon access to receive it. The export never carries the exact narrative wording or the positioning-and-simulation figures a Query user saw. An exported question includes its delivery and forecast identifiers only when a delivery exists. The wording and figures stay viewable in the product, never inside a file that leaves it.

A Control plane admin can read the installation's current retention period. An authorized Platform admin raises the period to meet the client's contractual requirement. From the moment the raise takes effect, it protects every still-retained entry within the longer period and its delivered answer. Previously removed history stays unavailable.

### Test Scenarios

```gherkin
Scenario: A Control plane admin can see Acme AI's own access to their business unit at any time.
  Given Acme AI's Platform admin staff has accessed North America Snacks for a support session
  When a Control plane admin for North America Snacks reviews the audit log
  Then the admin sees who accessed it, what kind of action it was, and when
  And the admin does not see the content of what was viewed, since none is recorded

Scenario: A Control plane admin can see which of their own Query users asked what, and what the client confirmed receiving.
  Given a Query user for North America Snacks has asked where Competitor Brand's effective price will be in Texas in 6 months, and received and acknowledged an answer including positioning options and simulated outcomes
  When a Control plane admin for North America Snacks reviews the audit log
  Then the admin sees who asked, when, which forecast was actually returned, the positioning options and simulated outcomes actually shown, and the exact narrative text the Query user was shown
  And the underlying forecast's own substance is shown by a reference to that forecast, not a duplicate of its values
  And the admin sees confirmed receipt for the acknowledged delivery

Scenario: An administrator can trace a settings change within its business unit.
  Given Control plane admin Dana changed North America Snacks' simulated-share materiality threshold from 1 point to 2 points at 14:00 UTC
  When Control plane admins for North America Snacks and Europe Beverages review their respective audit records
  Then the North America Snacks admin sees Dana, the business unit, the setting, both values and 14:00 UTC
  And the admin scoped only to Europe Beverages cannot see the edit

Scenario: An Identity admin can see every change to who is granted access.
  Given an Identity admin mapped the IdP group EU-Pricing-Analysts to the Query user role for Europe Beverages yesterday
  When an Identity admin reviews the audit log
  Then the Identity admin sees who made the change, the business unit and role it granted, and when

Scenario: An Identity admin sees a question refused because its asker has no business unit in which they can ask questions.
  Given a person signed in through the customer's identity provider, with an administrative grant in West and no Query user grant in any unit, asked a question yesterday and was refused
  When an Identity admin reviews the audit log
  Then the Identity admin sees who asked, that the question was refused, and when, with no business unit or delivery attached

Scenario: A change to access for one business unit is not shown to another business unit's admin.
  Given an Identity admin mapped the IdP group EU-Pricing-Analysts to the Query user role for Europe Beverages yesterday
  When a Control plane admin for Europe Beverages and a Control plane admin for North America Snacks each review their audit log
  Then the Europe Beverages admin sees the change
  And the North America Snacks admin does not

Scenario: Every Control plane admin sees a change to who holds the Platform admin role.
  Given an Identity admin mapped the IdP group Acme-Support to the Platform admin role yesterday
  When a Control plane admin for North America Snacks reviews the audit log
  Then the admin sees who made the change, the role it granted, and when

Scenario: Filtering narrows the audit log to a specific actor and time window.
  Given North America Snacks' audit log has entries spanning more than a year, including several from a specific Platform admin support engagement last month
  When a Control plane admin for North America Snacks filters by that Platform admin's own access and last month's date range
  Then only entries matching both the actor and the time range are shown

Scenario: A cluster of activity is visible before reading individual entries.
  Given a Control plane admin for North America Snacks lowered several configuration settings within the same hour last week
  When a Control plane admin for North America Snacks reviews the audit log for that week
  Then the day-by-day view shows that hour's cluster of configuration_changed entries as a visible spike
  And the admin does not need to open each entry individually to notice the cluster

Scenario: Requested geography and competitor filters survive opening a delivery.
  Given a Control plane admin can see retained deliveries for Northern Rival in Texas and Ohio, a second competitor in Texas, and an older Northern Rival delivery with unknown requested geography
  When the admin filters for Northern Rival and Texas
  Then only the Northern Rival delivery requested for Texas appears
  When the admin opens that delivery and returns to the list
  Then both filters remain selected and the same delivery appears

Scenario: A filter matching nothing says so plainly.
  Given no configuration_changed entry exists for North America Snacks in the past 24 hours
  When a Control plane admin for North America Snacks filters the audit log to configuration_changed entries in the past 24 hours
  Then the view states plainly that no entries match
  And the view is not shown as broken or left loading indefinitely

Scenario: Exporting the audit log produces exactly the filtered rows, not a sample.
  Given a Control plane admin for North America Snacks has filtered the audit log to a specific date range
  When the admin exports the filtered audit log
  Then the export contains every entry matching that filter
  And no entry outside the filtered range is included

Scenario: Exporting the audit log never carries the protected content it references.
  Given a Query user for North America Snacks asked a question and received an answer with narrative text and positioning and simulation figures
  When a Control plane admin for North America Snacks exports that entry as part of a filtered audit log
  Then the export includes who asked, when, and a reference to the forecast returned
  And the export does not include the narrative text or the positioning and simulation figures themselves

Scenario: A longer retention period protects an answer still present when the change takes effect.
  Given two 18-month-old North America Snacks questions each have a delivered answer under one-year retention
  And the first question and its answer have been removed while the second pair is still present
  When an authorized Platform admin raises retention to two years during the purge
  Then the unit's Control plane admin sees the two-year setting and can open the second question and its original answer after the purge retries
  And the first question and its answer remain unavailable
  And the retention setting is read-only for the Control plane admin

Scenario: Acme AI reading the application log in the viewer shipped alongside PriceHorizon is recorded.
  Given North America Snacks' installation runs no observability system of its own, so its application log goes to the viewer shipped alongside PriceHorizon
  When a Platform admin reads that application log in the viewer
  Then a Control plane admin for North America Snacks sees that access in the audit log, who made it, and when

Scenario: Acme AI's scoped access to a client's own external observability platform is outside this record.
  Given North America Snacks has granted Acme AI's Platform admin staff a scoped credential into North America Snacks' own external observability platform to triage a specific issue using forwarded application log detail, entirely outside PriceHorizon
  When a Control plane admin for North America Snacks reviews the audit log
  Then that access does not appear in the audit log, since it never touched PriceHorizon at all

Scenario: An administrator in another business unit sees a provider-only routing change.
  Given forecast explanation rendering is the only external call kind in the installation and uses provider A at version 2026-09-01
  When the client's infrastructure team switches rendering to provider B at the same dated version
  Then the Control plane admin for Europe Beverages sees the change recorded as the client infrastructure team's
  And the entry shows rendering at provider A before the change and provider B after it, both at 2026-09-01

Scenario: A disconnected client leaves a partial answer unconfirmed.
  Given North America Snacks committed Query user Maya's Texas forecast with Match then Hold and their evidence links
  And Simulate failed and the client disconnected before acknowledging the answer
  When the unit's Control plane admin opens Maya's entry
  Then the admin sees unconfirmed receipt and the original wording identifying Simulate as missing
  And Match still precedes Hold with the original evidence links

Scenario: A failed prediction leaves only the question outcome.
  Given Query user Luis asked a Texas question for North America Snacks and Predict exhausted its retries
  When the unit's Control plane admin opens the question
  Then the admin sees the failed prediction without an answer, forecast or receipt

Scenario: An exported question has no identifiers for a missing answer.
  Given Query user Luis asked about Texas in North America Snacks and Predict failed before commitment
  When the unit's Control plane admin exports that question
  Then the row identifies Luis and the failure and omits both delivery and forecast identifiers

Scenario: A reviewer searches only the selected unit.
  Given a Control plane admin has grants for North America Snacks and Europe Beverages
  And both units have retained answers containing "harvest" from yesterday
  And Snacks has a matching answer from 45 days ago
  When the admin opens the default Snacks view and searches for "harvest"
  Then only yesterday's Snacks answer matches within the last 30 days
  And its export identifies the delivery and forecast without the answer wording or figures

Scenario: Review only changes to a selected setting.
  Given a North America Snacks Control plane admin changed the stable-price threshold and another Control plane admin changed logging detail yesterday
  When the unit's Control plane admin filters changes by the stable-price threshold
  Then only the threshold edit appears

Scenario: The same audit entries reach their authorized readers.
  Given the client's infrastructure team completed an installation upgrade yesterday
  And an Identity admin granted the North America Snacks Query user role to a group
  And a person without any Query user grant was refused before unit resolution
  When the North America Snacks and Europe Beverages Control plane admins and the Identity admin review yesterday's activity
  Then both Control plane admins see the upgrade and neither sees the refusal
  And only the North America Snacks Control plane admin and the Identity admin see the grant change
  And the Identity admin sees the refusal and no upgrade
```
