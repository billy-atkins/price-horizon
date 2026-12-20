---
technical-specs:
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/guarantees-mechanics.md
---

## Logging and Traceability

Use the audit log to check who acted and when, the application log to diagnose execution and answer lineage to explain a figure. Each record has its own readers and retention rules.

### Audit Log

PriceHorizon retains this compliance record for at least a year by default so a reviewer can inspect a complete annual cycle. Acme AI can review its access and installation activity through its engineering tools. The client's Control plane and Identity admins see the events permitted by [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility`](/specs/application/product/tenant-administration/audit-log-visibility.md#audit-log-visibility). A recorded question has an outcome even if prediction failed and there is no answer. A committed answer may still have unconfirmed receipt.

#### Test Scenarios

```gherkin
Scenario: Acme AI reviews its own support activity.
  Given an authorized Platform admin opened the shipped viewer for North America Snacks yesterday
  When Acme AI reviews yesterday's access through its engineering tools
  Then the audit record identifies the Platform admin, the viewer access and its time

Scenario: A Control plane admin reviews a failed question within the default retention period.
  Given Query user Maya asked about Texas for North America Snacks eleven months ago under default audit retention
  And Predict exhausted its retries and no answer was committed
  When the unit's Control plane admin reviews that question
  Then the entry identifies Maya, the time and the prediction failure without any delivered figures
  And the entry remains covered through the first year

Scenario: A disconnect after commitment leaves activity to review.
  Given Query user Luis's North America Snacks answer was committed yesterday but the client disconnected before acknowledging it
  When the unit's Control plane admin reviews the entry
  Then the admin sees the commitment with receipt unconfirmed
```

### Application Log

The application log records execution steps, duration, failures and retries. The client grants access at its own destination. In the shipped viewer a Platform admin uses the governed support access path. [`specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity`](/specs/application/product/tenant-administration/audit-log-visibility.md#reviewing-audit-activity) defines which reads the installation records. The Query user, Control plane admin and Identity admin roles provide no application log viewer. Operational traces and logs are kept for weeks to diagnose recent issues. They exclude forecast values, document contents, credentials and raw identity claims.

A scheduled job identifies its service, run, application version and business unit where applicable. An administrator-initiated job also identifies the authorized initiator.

PriceHorizon forwards the application log to the client's own observability system wherever the client chooses to run it. Where the client runs none, PriceHorizon forwards the log to an observability viewer shipped alongside PriceHorizon. PriceHorizon needs no connection outside the client's environment to forward the log. It never sends the log to anything Acme AI hosts. It never combines the log with another customer's.

The self-service capability, how much detail is captured and who can raise it, is [`specs/application/product/tenant-administration/application-log-control.md`](/specs/application/product/tenant-administration/application-log-control.md).

#### Test Scenarios

```gherkin
Scenario: A client with its own observability system diagnoses a scheduled refresh.
  Given the scheduled North America Snacks refresh R17 failed under application version 3.2
  And its source read timed out after two seconds and its only retry failed after three seconds
  When an operator authorized at the client's separately hosted observability destination opens the forwarded trace
  Then the trace identifies the refresh service, North America Snacks, R17 and version 3.2 without assigning the run to a Query user
  And the trace shows the failed source read lasting two seconds and the failed retry lasting three seconds
  And the trace excludes forecast values, document contents, credentials and raw identity claims
  And no copy goes to Acme AI or another customer

Scenario: The installation can diagnose a run without an external connection.
  Given a client has no observability system or outbound connection
  And Control plane admin Maya for North America Snacks starts refresh R18 for North America Snacks
  When a Platform admin with authorized support access to the shipped viewer opens the trace
  Then the local trace identifies Maya as the initiator alongside the service and run
  And the audit record identifies the Platform admin's read
  And the viewer contains only this customer's data
  And the trace follows the operational retention period of weeks

Scenario: Client roles cannot open the shipped application log.
  Given Maya holds only the Query user role and Luis holds only the Identity admin role
  When each requests North America Snacks application logs through the shipped viewer
  Then neither can read the log

Scenario: A diagnostic setting grants no log access.
  Given a North America Snacks Control plane admin has no access at the log destination
  When the admin raises diagnostic detail
  Then the admin still cannot read application logs through PriceHorizon
```

### Answer Lineage

A Query user can trace a number to the forecast actually used, whether it came from the published grid, a stored live forecast, or a live forecast computed for the question. Its evidence identifies the contributing sources and the versions of the models and rules that produced it. A Query user can open evidence for drivers and options inside the answer under [`specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes`](/specs/application/product/trust-and-explainability/guarantees.md#guarantees-this-answer-engine-makes). For a driver, [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do) explains the contribution. For an option, [`specs/application/product/answer-engine/position.md § Position: where Brand A should sit`](/specs/application/product/answer-engine/position.md#position-where-brand-a-should-sit) explains how the option inherits the forecast's confidence and rationale. Opening that evidence grants no audit or diagnostic access.

#### Test Scenarios

```gherkin
Scenario: A Query user follows an option back to the same forecast.
  Given a North America Snacks Query user received a low-confidence Texas forecast with a Match option
  And the forecast attributes a $0.20 increase to a tax filing
  When the user opens the tax driver and the Match option's confidence in the answer
  Then the driver identifies the filing and the $0.20 contribution
  And Match shows the forecast's low confidence and the same rationale

Scenario: A Query user traces a reused forecast after a version change.
  Given a North America Snacks Query user received a Texas answer based on a published forecast from model version 7 and rule version 3
  And the forecast includes a documented driver contributing $0.20
  When the user opens that driver after model version 8 becomes active
  Then the evidence identifies the published forecast, its source, the $0.20 contribution, model version 7 and rule version 3
  And the user gains no audit or application log access

Scenario: A live forecast keeps its evidence when reused.
  Given a North America Snacks Query user needs a Texas forecast with no published or stored match
  And the service computes a live forecast from a tax filing with model version 7 and rule version 3
  When the user opens the evidence in that answer and in the next answer reusing that stored live forecast
  Then both identify the same forecast, tax filing, model version 7 and rule version 3
```
