## Frame Judgment

A Frame Judgment is a reader's judgment of one frame part ([`specs/methodology/working-files/design-document/frame-part.md § Frame Part`](/specs/methodology/working-files/design-document/frame-part.md#frame-part)), in the version read. The reader is the reviewer of a review, or the builder in its self-review. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) says which reports owe the judgments. The records sit in a report's Frame Judgments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Frame Judgments \
**Reference Key:** Part

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Part | true | true | | text | the Name of the frame part judged |
| Wording | false | true | | text | the full Description as reviewed |
| Direction | false | true | | text | the answer of the directional judgment ([`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment)). Use the form [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) gives an answer |
| Reason | false | true | | text | the reason for that answer, given as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment) has it given. Explain how the part serves the Purpose through the goals. Identify the research supporting the part. Where the steps are reviewed, it says how they deliver the part |

A failed judgment's finding identifies the part in its evidence, by the part's keyed Spec of Record address in the reviewed design. The finding relates the failure to the goal the part serves.
