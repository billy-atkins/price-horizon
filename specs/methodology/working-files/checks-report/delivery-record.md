## Delivery Record

A Delivery Record says which places of the applied work deliver one outcome the design set out to reach, and how. The builder writes one for each goal, step Objective and Frame Outcome of the design. It writes them in its self-review of applied work, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review) has the record made. A pass proving the fixes writes none. The report is validated only where it holds every record, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#script-checks) has it checked. A post-apply review's finding against a record is settled as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Post-Apply Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-post-apply-review) has it settled.

The records sit in a self-review's Delivery Records:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Delivery Records \
**Reference Key:** Delivers

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Delivers | true | true | | text | the Name of the goal, step Objective or Frame Outcome the record answers for |
| Kind | false | true | | "goal", "step Objective", "Frame Outcome" | which of the design's outcomes it names |
| Places | false | true | | text | the places in the applied work, read as they stand, that deliver it, a list as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Account | false | true | | text | how those places deliver it, in the builder's words |
