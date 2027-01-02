## Evidence Owed for Goals

The builder's self-review and the independent review that follows it owe the same evidence of how each judged the design's goals and frame.

Where a review owes findings explaining a stop at the structure, those findings identify the failed checks and the step Objectives or Frame Outcomes affected.

A report's title holds these fields where the evidence calls for them:
- **Stopped At.** It holds `the structure` where the review stopped there, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) has it stop.
- **Goal Comparison.** It holds the comparison basis [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) gives the goals.
- **Frame Comparison.** It holds the comparison basis [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#goal-judgment) gives the frame parts.

Which evidence a review owes is decided by its answers to the questions:
- **Review of.** What the check judged. The answer is `proposal` where it judged the goals and the frame for agreement. Steps retained from earlier work are history in that reading. The answer is `steps` where it judged the drafted steps before the plan's approval. Any other check is `other`. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review) has the decision at launch determine the reading.
- **Stopped at the structure?** Whether the review of the steps stopped at the structure.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Review of, Stopped at the structure? \
**Input Values:**
  - Review of: "proposal", "steps", "other"

| Review of | Stopped at the structure? | Evidence owed |
|---|---|---|
| "proposal" | - | Goal Comparison, Frame Comparison and judgments of every goal and frame part against the Purpose, directions and research. Account for the necessity of each goal and the sufficiency of the set. Give the reasons under [`specs/methodology/working-files/checks-report/goal-judgment.md § Goal Judgment § A Directional Judgment`](/specs/methodology/working-files/checks-report/goal-judgment.md#a-directional-judgment). A structural stop is invalid |
| "steps" | true | Stopped At, and the findings explaining the stop |
| "steps" | false | Goal Comparison, Frame Comparison and judgments of how the steps together meet each goal and frame part. Explain how each participant could finish at project scale, including any handoff or recovery needed, any gap and any needless work under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) |
| "other" | - | no judgments of goals or frame, no comparison and no structural stop |
