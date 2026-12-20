---
technical-specs:
  - specs/application/technical/control-plane-service/control-plane.md
  - specs/application/technical/engineering-and-production-considerations.md
---

## Application Log Control

[`specs/application/product/logging-and-traceability.md § Logging and Traceability`](/specs/application/product/logging-and-traceability.md#logging-and-traceability) explains the separation between diagnostics, audit events and answer evidence. Increasing detail gives no additional permission to read logs.

A Control plane admin can request more logging detail for their own unit. The administrator sees the end time, 30 minutes after activation. The limit keeps a troubleshooting session from leaving verbose logging on indefinitely. A restart or retry never extends the window. Continuing requires a new authorized request. The window has time remaining only before the displayed deadline. If an override ends during that window, the unit receives only the remaining time.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Platform admin override active?, Unit window has time remaining?

| Platform admin override active? | Unit window has time remaining? | Effective detail |
|---|---|---|
| true | - | Platform admin override |
| false | true | Detail requested for the unit |
| false | false | Installation default |

### Test Scenarios

```gherkin
Scenario: A diagnostic window keeps its deadline across a restart.
  Given a Control plane admin for North America Snacks raises its logging detail at 14:00 UTC and sees an end time of 14:30 UTC
  And no platform override applies
  When PriceHorizon restarts at 14:20 UTC
  Then North America Snacks still receives the increased detail at 14:29 UTC and returns to its applicable level at 14:30 UTC
  And Europe Beverages keeps its own logging level throughout

Scenario: Extending diagnostic logging requires fresh unit authorization.
  Given the unit's diagnostic window ends at 14:30 UTC and its former admin no longer holds the unit's Control plane admin role
  When the former admin requests an extension
  Then the request is denied and the window expires at 14:30 UTC
  When the unit's authorized Control plane admin starts a new window at 14:32 UTC
  Then the unit receives increased detail until 15:02 UTC

Scenario: An override ends before the unit deadline.
  Given a Control plane admin raises North America Snacks detail to debug from 14:00 to 14:30 UTC
  When a Platform admin override sets the level to error from 14:05 to 14:20 UTC
  Then the effective level at 14:10 UTC is error
  And debug resumes at 14:20 UTC only until 14:30 UTC
  And the requesting admin gains no access to the log

Scenario: A platform override outlasts the temporary request.
  Given North America Snacks requested debug from 14:00 to 14:30 UTC and the installation default is info
  And an error override applies from 14:15 to 14:45 UTC
  When the unit retries the same request at 14:25 UTC
  Then the original deadline remains 14:30 UTC
  And the effective level at 14:30 UTC is error
  And at 14:45 UTC the unit returns to info
```
