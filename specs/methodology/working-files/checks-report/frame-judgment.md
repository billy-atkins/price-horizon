## Frame Judgment

A Frame Judgment is a reader's judgment of one frame part, in the version read. A frame part is a Scope case, an Approach principle or a Frame Outcome, and its Name identifies it whichever it is. The reader is the reviewer of a review, or the builder in its self-review. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) says which reports owe the judgments. The records sit in a report's Frame Judgments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Frame Judgments \
**Reference Key:** Part

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Part | true | true | | text | the Name of the case, principle or Frame Outcome judged |
| Wording | false | true | | text | the full Description as reviewed |
| Direction | false | true | | text | the answer of the directional judgment ([`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment)): `met`, or the key of a design flaw the reader upheld in the same report on that part |
| Reason | false | true | | text | the reason for that answer, given as [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment) has it given. It also says how the part addresses the problem and rests on the research. Where the steps are reviewed, it says how they deliver the part |

A failed judgment's finding identifies the part in its evidence, by the part's keyed citation in the reviewed design. The finding relates the failure to the goal the part serves.
