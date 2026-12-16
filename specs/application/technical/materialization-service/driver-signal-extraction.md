## Vector and semantic mapping, with structured extraction

A qualifying event in an ingested document produces a Driver Signal ([`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal`](/specs/application/technical/data-model.md#driver-signal)). The Driver Signal is stored as metadata on the embedded source chunk in the same vector database, so there is no separate structured store to keep in sync. These are the facts [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do) describes as read and recorded before anyone asks.

Read every document at ingestion before chunking. Assess each event independently. A usable event is unambiguous, has a governed type, effective date and direction, and has resolved product scope. For a direct rate, usability also requires the documented conversion base in [`specs/application/technical/data-model.md § Core Data Model § Vector Database Schema § Driver Signal [Field: measurement_basis]`](/specs/application/technical/data-model.md#driver-signal). The magnitude exception applies only to launches and capacity changes sized by the response model.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Driver event present?, Usable event?, Response model sizes the event?, Magnitude available?

| Driver event present? | Usable event? | Response model sizes the event? | Magnitude available? | Disposition |
|---|---|---|---|---|
| false | - | - | - | Skip the document without chunking, embedding or review |
| true | false | - | - | Flag the event for review and withhold its signal |
| true | true | true | - | Chunk and embed the source and record the trigger for the response model |
| true | true | false | true | Chunk and embed the source and record the reported signal |
| true | true | false | false | Flag the missing magnitude for review and withhold the signal |

Resolve the products covered by the event against the business unit's governed product references. Preserve each brand the source names. Record portfolio-wide or market-wide coverage only when the source establishes it. An ambiguous product reference or a source that leaves the applicable products unclear goes to the existing review queue. The same rule applies before an older signal with no recorded product scope can enter a new forecast.

A figure a reviewer supplies or corrects cites a document that states it, ingested through its own path. A figure from the reviewer's own market knowledge is written as an internal analyst note, ingested through that path. Either way, the Driver Signal written on resolution takes that document's source_type and cites its own chunk, as [`specs/application/product/tenant-administration/review-queues.md § Review Queues`](/specs/application/product/tenant-administration/review-queues.md#review-queues) promises. The chunk's text remains in the same record only as the citation behind the rationale trace. Triangulation and driver attribution read the structured fields and do not re-interpret the prose.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § From Evidence to Answer`](/specs/application/technical/architecture.md#from-evidence-to-answer) renders this.
