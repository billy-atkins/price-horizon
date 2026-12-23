## Read Assessment

The cold agent records each exact Area once and gives a Verdict for each goal assigned there. For each goal, the most specific Area containing a place decides its Impact there. An explicit `none` masks a broader verdict for that goal. An area holding both `applies` and `changes` is followed as changed. The builder determines its placement under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Read Assessments \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area it judges, a file or a section, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Verdicts | false | true | | a list of [`§ Read Assessment § Goal Verdict`](#goal-verdict) | one supported judgment per assigned goal |

### Goal Verdict

The evidence and Impact for one goal at the exact Area of its Read Assessment.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Verdicts \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the goal under its name at the report's Design Version |
| Impact | false | true | | text | a list of members of [`§ Read Assessment § Read Assessment Impacts`](#read-assessment-impacts), `none` alone or one or both of `applies` and `changes` |
| Reason | false | true | | text | how the quoted evidence supports this Impact for this goal |
| Assessed Again For | false | when replacing an eligible verdict for this exact Area and goal | | text | the later steer entry or Finding that warrants replacement under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) |

### Read Assessment Impacts

How an area bears on the design, held by a Read Assessment and an Assessed Area:

**Reference Key:** Impact \
**Required:** Means

| Impact | Means |
|---|---|
| none | the area bears on the design in no way |
| applies | the design follows the area, as a rule or a form it is shaped by |
| changes | the design changes the area |
