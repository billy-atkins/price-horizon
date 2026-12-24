## Goal Judgment

A Goal Judgment is a reader's judgment of one goal of the design, in the version read. The reader is the reviewer of a review, or the builder in its self-review. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) says which reports owe the judgments. The records sit in a report's Goal Judgments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Judgments \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the Name of the goal judged |
| Wording | false | true | | text | the full Description the reader judged |
| Outcome Only | false | true | | text | the directional judgment's answer, to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Genuine Change | false | true | | text | the answer to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Reason | false | true | | text | the reason for the Outcome Only answer |

**An answer.** Each answer is `met` or the key of a design flaw. The flaw is one the reader upheld in the same report, on that item and that question. A single finding may establish more than one failure.

**The comparison bases.** A full review states how the design's goals were compared with the goals an earlier review read. It states the same of the design's frame parts, apart from the goals. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of the Goal and Frame Evidence § Which Comparison Is Available`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#which-comparison-is-available) decides which comparison is available:
- **Goal Comparison.** It holds `compared with reviewed goals` where the reviewed set of goals can be verified.
- **Frame Comparison.** It holds `compared with reviewed frame` where the reviewed set of frame parts can be verified.

Each otherwise holds `reviewer's account only`.

### A Directional Judgment

A directional judgment asks whether a part of the design states the result wanted and leaves the means to the steps. Of a goal, it is the Outcome Only answer. Of a frame part, it is the Direction of its Frame Judgment ([`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment)), which answers [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks).

The reader gives a reason tied to the wording read in this version:
- **Wording that restricts the means.** The reader weighs an alternative that relaxes the restriction. It identifies the result or the constraint the user would lose. Where the alternative delivers both, the reader acknowledges that the wording excludes it.
- **Wording that leaves the means to the steps.** The reader shows how another means would fit.

An earlier pass alone gives no reason to pass again. One worked alternative may support several judgments where each explains its bearing on the part it judges. Where a finding supplies the explanation, the reason can refer to that finding. The reader tests a restriction introduced to settle a finding on the same terms as one present from the start. The reader tells the user's own requirement from a route the builder first offered, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) provides.
