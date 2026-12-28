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
| Answers | false | when answering questions a comparison assigned | | text | each reference answered by this verdict under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#question-for-reading), one to a list item. The reason accounts for each answer |
| Assessed Again For | false | when replacing an eligible answer to the same question at this exact Area and goal | | text | the later steer entry, Finding, verified comparison or key of the verified loss of support calling for a fresh reading of this answer under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands) |

**Which answer the verdict gives.** A first answer from discovery names its assigned reference in Answers and has no Assessed Again For. It adds to the answers at that Area and goal. Each fresh answer names the cause for the original answer it helps replace. The earlier report remains intact. A steer or finding that reaches one of several answers identifies that answer in the assignment. The script keeps this link through each replacement. A verdict given without assigned references is identified by its report, Area and goal.

**When a replacement takes effect.** A fresh reading of one original answer can call for several questions. Its assignment determines the full set of references before any answer arrives. Each report may give part of the set. All current references belong to that replacement. A retained part keeps its own source and the proof relating it to this assignment. Until the set is complete the original serves only to check the replacement. Its affected conclusion cannot be reused. Only the assignment for the requested inputs determines the references still due under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#interrupted-question). When the research is read together, one verified answer per current reference completes the replacement. It supersedes the original once. Each answer retains its own impact, evidence and report. The order of returns makes no difference. A further replacement needs its own cause.

**What `none` says.** An explicit `none` in Context or Search Evidence means the reader found no further dependency of that kind. An older report may lack the field, and its absence establishes no independence. Where the original evidence cannot establish what an answer rests on, the builder obtains a fresh judgment of that question.

**What the take-up keeps.** The Area itself is always evidence. For each verdict, the take-up keeps the fingerprint of the Area and of each passage its Context refers to. For each search fact, it keeps the original report, the Search's key, the exact request, the fact and the fact's verified value.

**Loss of support.** Check the original question and try to recover its evidence from authorized sources. The script applies [`§ Read Assessment § Goal Verdict § Evidence Available for a Reading`](#evidence-available-for-a-reading) at assignment and again at take-up.

For a direct reading, protect the identity of the original answer, the missing inputs, the recovery checks and their results, the current target and inputs and the assignment. If the question still matters, give a full verdict from current evidence. Name the direct key in Assessed Again For. If the question has fallen away, record `no reading` with its reason against the comparison key for that loss. For an interruption, account for each question under [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Interrupted Question`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#interrupted-question).

After a valid return, verify the protected record of the loss and use the new evidence as the starting point for this answer. Keep the earlier report and any saved approval intact.

**What a comparison needs.** The script preserves the question, its scope and the state of the authorized inputs at the reading. It can recover the text around additions, removals and edits, including changes beyond the evidence the answer names, and the search facts on both sides. For each comparison it binds the original answer and reason, any preceding verified comparison and both states to the change and assignment. The script checks these inputs again as it takes up a comparison. It keeps that support with the later comparison. The earlier report remains protected under [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part).

#### Evidence Available for a Reading

The original is identifiable when the report and question can be verified. Current evidence must be available for a reading. Earlier grounds are recoverable when the authorized sources establish the original answer’s support.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Original identifiable?, Current evidence available?, Earlier grounds recoverable?

| Original identifiable? | Current evidence available? | Earlier grounds recoverable? | Action |
|---|---|---|---|
| false | - | - | report a gap |
| true | false | - | report a gap |
| true | true | true | check the earlier answer against the change |
| true | true | false | issue a keyed fresh reading for this question alone |

#### Sharing a Verdict

One report gives one verdict per Area and goal. Keep the references distinct for later changes. A first answer and a replacement have different causes.

##### Eligibility for a Shared Verdict

Decide whether several references at one Area and goal can receive a single verdict.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same Impact?, Same support?, Same cause? \
**Default Output:** false

| Same Impact? | Same support? | Same cause? | May share a verdict? |
|---|---|---|---|
| true | true | true | true |

Keep the area in one share. Submit separate reports in turn on the same verified inputs where references need different verdicts.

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
