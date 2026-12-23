## Goal Judgment

A full review states its comparison basis for goals and for frame parts separately. Goal Comparison holds `compared with reviewed goals` when the reviewed set of goals can be verified. Frame Comparison holds `compared with reviewed frame` when the reviewed set of frame parts can be verified. Each otherwise holds `reviewer's account only`. [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) determines which comparison is available. Each answer is `met` or the key of a design flaw the reviewer upheld on that item and question in this report. A single finding may establish more than one failure.

For a directional judgment the reviewer gives a reason tied to the wording read in this version. For wording that restricts the means, weigh an alternative that relaxes the restriction. Identify the result or constraint that the user would lose, or acknowledge that the alternative delivers both and the wording excludes it. For wording that leaves the means to the steps, show how another means would fit. An earlier pass alone gives no reason to pass again. One worked alternative may support several judgments when each explains its bearing on the part it judges. Where a finding supplies the explanation, the reason can refer to that finding. The review distinguishes the user's own requirement from a route originally offered by the builder as [`specs/methodology/working-files/steering-decision.md § Steering Decision § A Steer's Type`](/specs/methodology/working-files/steering-decision.md#a-steers-type) provides.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Judgments \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the Name of the goal judged |
| Wording | false | true | | text | the full Description the reviewer judged |
| Outcome Only | false | true | | text | the answer to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-an-outcome]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Genuine Change | false | true | | text | the answer to [`specs/methodology/working-files/design-goal.md § Design Goal § Semantic Checks [Name: goal-states-a-change]`](/specs/methodology/working-files/design-goal.md#semantic-checks) |
| Reason | false | true | | text | the reason for the Outcome Only answer |
