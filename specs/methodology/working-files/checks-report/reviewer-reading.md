## Reviewer Reading

A Reviewer Reading is what one reviewer of a review read. Each reviewer writes its own. The records sit in the Reading of a review's report:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Reviewer Readings \
**Reference Key:** Reviewer

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Reviewer | true | true | | text | its key, the name of the reviewer's file |
| Collecting Reads | false | true | | text | the places it read collecting its findings, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it read none |
| Earlier Reports | false | true | | text | the earlier reports it read between its passes, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it read none |
| Weighing Reads | false | true | | text | the places it read weighing its findings, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, `none` where it read none |
