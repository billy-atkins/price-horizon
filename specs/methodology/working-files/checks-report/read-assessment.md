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
| Context | false | true | | text | other passages this answer relies on, cited as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) gives them, or `none` |
| Search Evidence | false | true | | text | a list of facts about searches in this report, or `none`. Each item gives the search key and the observation to compare, such as `callers empty` or `reach rank 7` |
| Assessed Again For | false | when replacing an eligible verdict for this exact Area and goal | | text | the later steer entry or Finding that warrants replacement under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) |

The Area itself is always evidence. At take-up preserve its fingerprint and each cited context fingerprint for this verdict. For each search fact, preserve the original report, search key, exact request, observation and its verified value. Compare only the fact relied on within the request's proven reach. An empty window cannot prove global absence.

Use `empty` for whether the result is empty, `count` for its size, `members` for its set of places, `contains` with a place for its presence or absence, and `rank` with an observed absolute position for the place there. For example, an answer that relies on no callers cites `callers empty` against a complete caller search. An answer resting on a passage alone needs no claim about how the search found it. If the required fact cannot be captured or verified, record the dependency as `unverified` and grant no reuse for that answer. The reader identifies the facts. The checker never infers them from Reason.

An explicit `none` means the reader found no additional dependency of that kind. A missing field in an older report cannot establish independence. Where the original evidence cannot establish the answer's basis, obtain a fresh judgment for the affected question.

### Read Assessment Impacts

How an area bears on the design, held by a Read Assessment and an Assessed Area:

**Reference Key:** Impact \
**Required:** Means

| Impact | Means |
|---|---|
| none | the area bears on the design in no way |
| applies | the design follows the area, as a rule or a form it is shaped by |
| changes | the design changes the area |
