## Read Assessment

A Read Assessment is what a cold agent's research found of one area, for each goal it was asked about. Which verdict governs a place, how an area holding several impacts is followed, and where the builder places what the research found are as [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) has them.

The records sit in a research report's Read Assessments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Read Assessments \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the Spec of Record address of the area it judges, a file or a section, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Verdicts | false | true | | a list of [`§ Read Assessment § Goal Verdict`](#goal-verdict) | one supported judgment per assigned goal |

### Goal Verdict

A Goal Verdict is the evidence and the Impact for one goal, at the exact Area of its Read Assessment. The records sit in a Read Assessment's Verdicts:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Goal Verdicts \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the goal under its name at the report's Design Version |
| Impact | false | true | | text | a list of members of [`§ Read Assessment § Read Assessment Impacts`](#read-assessment-impacts), `none` alone or one or both of `applies` and `changes` |
| Reason | false | true | | text | how the quoted evidence supports this Impact for this goal |
| Context | false | true | | text | other passages this answer relies on, referred to as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) gives them, or `none` |
| Search Evidence | false | true | | text | a list of facts about searches in this report, or `none`. Each item gives a fact of [`§ Read Assessment § Search Facts`](#search-facts), after the Search's key unless that section has the fact written without it, such as `callers empty` or `reach rank 7` |
| Assessed Again For | false | when replacing an eligible verdict for this exact Area and goal | | text | the later steer entry or Finding that warrants replacement under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research`](/specs/methodology/design-workflow/design-refactor-refine.md#research) |

**What `none` says.** An explicit `none` in Context or Search Evidence means the reader found no further dependency of that kind. An older report may lack the field, and its absence establishes no independence. Where the original evidence cannot establish what an answer rests on, the builder obtains a fresh judgment of that question.

**What the take-up keeps.** The Area itself is always evidence. For each verdict, the take-up keeps the fingerprint of the Area and of each passage its Context refers to. For each search fact, it keeps the original report, the Search's key, the exact request, the fact and the fact's verified value.

### Search Facts

The reader identifies the facts an answer rests on, and the design script never infers them from the Reason. An answer resting on a passage alone needs no claim about how the search found the passage.

Each fact about a search that an answer may rest on, held by a Goal Verdict's Search Evidence:

**Reference Key:** Search Fact \
**Required:** Means, Written With

| Search Fact | Means | Written With |
|---|---|---|
| empty | whether the result is empty. An answer relying on there being no callers gives `callers empty`, against a complete search for callers | nothing more |
| count | the size of the result | nothing more |
| members | the result's set of places | nothing more |
| contains | whether the result holds a place | the place |
| rank | the place standing at an absolute position of the result | the position |
| unverified | the answer rests on a fact that cannot be captured or verified. The answer is given no reuse | nothing more, not even the Search's key |

A fact is compared only within the reach its request is proven to have. So a result of a search by meaning proves nothing of the places outside its Requested Window ([`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search)), and an empty one never proves that nothing stands anywhere.

### Read Assessment Impacts

Each way an area may bear on the design, held by a Read Assessment and an Assessed Area:

**Reference Key:** Impact \
**Required:** Means

| Impact | Means |
|---|---|
| none | the area bears on the design in no way |
| applies | the design follows the area, as a rule or a form it is shaped by |
| changes | the design changes the area |
