## Delivery Record

A Delivery Record connects one outcome of the design to what the participants can achieve together. For the first applied self-review under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review), the builder uses a script to lay out one record per goal, step Objective and Frame Outcome. The script fills Delivers and Kind from the design under [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest). The builder judges which places deliver each outcome and explains how in the Account. A pass proving the fixes writes none. The report is validated only where it holds every record, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks) has it checked. A post-apply review's finding against a record is settled as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review) has it settled.

The records sit in a self-review's Delivery Records:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Delivery Records \
**Reference Key:** Delivers

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Delivers | true | true | | text | the Name of the goal, step Objective or Frame Outcome the record answers for |
| Kind | false | true | | "goal", "step Objective", "Frame Outcome" | which of the design's outcomes it names |
| Places | false | true | | text | the places in the applied work, read as they stand, that deliver it, a list as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Account | false | true | | text | how the named places contribute to what each participant can do and verify from the ordinary starting point at realistic volume. Account for any necessary handoff or recovery and any gap. A shared account of the task may serve several outcomes where each record makes its own contribution clear |
