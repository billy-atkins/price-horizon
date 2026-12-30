## Goal Judgment

A Goal Judgment is a reader's judgment of one goal of the design, in the version read. The reader is the reviewer of a review, or the builder in its self-review. [`specs/methodology/working-files/checks-report/evidence-owed-for-goals.md § Evidence Owed for Goals`](/specs/methodology/working-files/checks-report/evidence-owed-for-goals.md#evidence-owed-for-goals) says which reports owe the judgments. For goal and frame judgments, use a script to fill each item's Name and full Description from the version read ([`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest)). The reader judges the wording and explains the answer. The records sit in a report's Goal Judgments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Judgments \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the Name of the goal judged |
| Wording | false | true | | text | the full Description the reader judged |
| Outcome Only | false | true | | text | the directional judgment's answer, to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Genuine Change | false | true | | text | the answer to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Reason | false | true | | text | why the Name and Description earn the Outcome Only answer. Explain the benefit lost without this goal. Across the reasons, show whether the goals together fulfill the Purpose |

**An answer.** Each answer is `met` or the key of a design flaw. The flaw is one the reader upheld in the same report, on that item and that question. A single finding may establish more than one failure.

**The comparison bases.** A comparison basis says how what the reader judged was compared with what an earlier review read. The Goal Comparison compares the design's goals. The Frame Comparison compares its frame parts, apart from the goals. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of the Goal and Frame Evidence § Which Comparison Is Available`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#which-comparison-is-available) decides which of its values each holds:
- **Goal Comparison.** `compared with reviewed goals` or `reviewer's account only`.
- **Frame Comparison.** `compared with reviewed frame` or `reviewer's account only`.

### A Directional Judgment

A directional judgment asks whether a part of the design states the result wanted and leaves the means to the steps. Of a goal, it is the Outcome Only answer. Of a frame part, it is the Direction of its Frame Judgment ([`specs/methodology/working-files/checks-report/frame-judgment.md § Frame Judgment`](/specs/methodology/working-files/checks-report/frame-judgment.md#frame-judgment)). That judgment answers [`specs/methodology/working-files/design-document/frame-part.md § Frame Part § Semantic Checks [Name: frame-part-leaves-the-means-to-the-steps]`](/specs/methodology/working-files/design-document/frame-part.md#semantic-checks).

Apply the test that precedes each offer under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame). Tie the evidence to the Name and Description in this version. Explain what the task would lose by dropping or combining commitments. Judge whether meeting them all would suffice.

For unrestricted wording, distinguish a choice among viable means from a requirement only one means can meet. For a restriction, consider what would happen if it were lifted.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Wording restricts the means?, Several viable means?, Alternative preserves the result and the user's constraints?

| Wording restricts the means? | Several viable means? | Alternative preserves the result and the user's constraints? | Evidence for the judgment |
|---|---|---|---|
| false | true | - | An alternative that the wording admits and how it delivers the result. |
| false | false | - | Why the required result or a user constraint rules out other means. |
| true | - | false | The result or user constraint lost by relaxing the restriction. |
| true | - | true | Which words in the Name or Description exclude the viable alternative and what it would still deliver. |

An earlier pass alone gives no reason to pass again. One worked alternative may support several judgments where each explains its bearing on the part it judges. Where a finding supplies the explanation, the reason can refer to that finding. The reader tests a restriction introduced to settle a finding on the same terms as one present from the start. The reader tells the user's own requirement from a route the builder first offered, as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) provides.
