---
technical-specs:
  - specs/application/technical/data-model.md
  - specs/application/technical/engineering-and-production-considerations.md
  - specs/application/technical/predict-computation.md
  - specs/application/technical/query-service/evidence-and-accuracy-reporting.md
---

## Onboarding Verification

A Platform admin checks onboarding in the bulk view ([`specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy`](/specs/application/product/accuracy-governance.md#tracking-forecast-accuracy)). A published forecast with its evidence and confidence verifies forecast production. A committed answer verifies that the service prepared a response. Both checks can succeed before actual prices become available.

For each forecast-bearing committed delivery, count the first matching authenticated receipt as evidence of client use. Evaluate each acknowledgement against the delivery.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Authenticated recipient matches?, Unit matches?, Question matches?, Committed delivery matches?, Already confirmed?

| Authenticated recipient matches? | Unit matches? | Question matches? | Committed delivery matches? | Already confirmed? | Receipt count |
|---|---|---|---|---|---|
| false | - | - | - | - | Unchanged |
| true | false | - | - | - | Unchanged |
| true | true | false | - | - | Unchanged |
| true | true | true | false | - | Unchanged |
| true | true | true | true | true | Unchanged |
| true | true | true | true | false | Increase by one |

A disconnect leaves the commitment intact. The report identifies the period it can certify for committed answers and for confirmed receipts separately. It labels each count with incomplete coverage "retained only". A zero in such a count cannot establish inactivity during the missing period.

### Test Scenarios

```gherkin
Scenario: Calculation alone cannot verify production.
  Given an onboarding forecast has been computed with evidence and confidence
  When the Platform admin checks before publication
  Then the forecast does not verify production

Scenario: Publication verifies forecast production and authenticated receipt verifies use.
  Given a recently onboarded business unit has published a forecast with signal evidence and confidence
  When the Platform admin inspects it before any question has been answered
  Then the forecast verifies production and the fully retained interval has no committed answers or receipts
  When a Query user asks for that forecast and the service commits the answer
  Then the report shows one prepared answer and zero confirmed receipts
  When the intended user's authenticated client receives the answer and acknowledges that unit, question and delivery
  Then the first matching receipt verifies use while the forecast still awaits comparable actual prices

Scenario: A gap in retention limits the onboarding evidence.
  Given a published forecast has no linked deliveries remaining for a partly purged interval
  When the Platform admin reviews that interval
  Then the report states the certified period for committed answers and for confirmed receipts, and labels each incomplete count as retained only

Scenario: Only receipt coverage is incomplete.
  Given all commitments for May remain and confirmed receipts are covered only from May 15
  And one answer was committed in May and no receipt remains
  When the Platform admin reviews May
  Then the report certifies one commitment for all of May
  And it shows zero receipts for May 15 through May 31 with the label "retained only"
  And it cannot establish whether the client received the answer earlier in May

Scenario: No history remains for the interval.
  Given neither commitments nor receipts are covered for April
  When the Platform admin reviews April
  Then both counts show zero retained only with no certified period

Scenario: Delivery identifiers alone cannot confirm receipt.
  Given a Platform admin reviews one committed forecast answer for North America Snacks with no receipt
  When an acknowledgement matches its unit, question and delivery but has no authenticated recipient
  Then a fresh report with complete history shows one commitment and zero confirmations
  When the intended authenticated recipient acknowledges the same delivery twice
  Then a fresh report shows one commitment and one confirmation

Scenario Outline: A mismatched acknowledgement cannot confirm a delivery.
  Given one committed answer has no receipt and its history is fully retained
  When an authenticated acknowledgement differs only in the <field>
  Then the report still shows one commitment and zero receipts

  Examples:
    | field |
    | recipient |
    | business unit |
    | question |
    | delivery identifier |

Scenario: A disconnected client leaves a committed answer unconfirmed.
  Given a forecast-bearing answer has committed for the unit and the client disconnects before receipt
  When a Platform admin inspects the fully retained question interval
  Then the report shows one committed answer and zero confirmed receipts
  When the same authenticated client receives the answer and acknowledges that delivery twice
  Then the report shows one committed answer and one confirmed receipt
```
