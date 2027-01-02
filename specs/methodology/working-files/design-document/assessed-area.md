## Assessed Area

An Assessed Area holds the verdicts the design's research gave of one area.

**Where the evidence stands.** The active design identifies one reading of its assessments and any earlier questions it carries. The design holds a reference in place of the record section. Its Assessed Areas heading takes a single Research file field. The value gives the lowercase SHA-256 of the complete sections, from the heading of Assessed Areas up to the heading of Approach, in UTF-8 with LF endings. The file sits in [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder). It holds those sections in order. A new reading replaces the identifier only once its evidence stands. Repeating the change with the same evidence keeps the same reading.

**Earlier designs.** The older sections can still stand inline. When the builder takes up the design, the script moves the sections together, leaving each source, attribution, admission and explanation intact. For an earlier reading it restores the original sections at their original position before comparing agreement or an earlier stamp. A missing file, conflicting readings, a different owner or a changed identifier prevents reliance on that evidence. A failed move leaves the design intact. The builder resolves any discrepancy under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) before proceeding. No other design moves with this one.

**Refresh.** The builder has the design script write the frame's Assessed Areas from the reports of its research. The script leaves out an area whose change is declined. It also leaves out an area whose change goes to a separate application design. Where that leaves no area, it writes `Not yet stated.` It keeps any prose the builder wrote beside the areas. At validation the script derives the areas again from the same reports, and refuses a frame that differs, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Lineage]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it checked.

**Combined effects.** Follow an area with both `applies` and `changes` as a change.

**A verdict whose evidence was not kept.** A report's take-up keeps evidence of each place the report judged. It writes that evidence in the report's Hand-back, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has the Hand-back written. A verdict takes no effect where its report was taken up and the Hand-back holds no evidence of the verdict's Area. No text was held to tell whether what it judged still stands. Its report stands as it was logged. The place it judged still needs a verdict for each goal the research is asked about, and a verdict then given there replaces none. A verdict of a report not yet taken up is read as it stands. So is an older verdict lacking both its Context and its Search Evidence, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has an older report lack them, since no take-up kept evidence for it.

**A verdict a place inherits.** A place may hold a verdict only by inheriting it from an area covering the place. The covering area's entry, and a step naming that area, answer such a verdict. The place needs no entry of its own.

**What a step needs.** Each place a step changes needs surviving `changes` evidence for a goal an Objective of that step serves. Bring proposed omissions to the user under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame).

Pass application changes found during canon research to a separate design under [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds). For the evidence kept at approval see [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § The Results Kept at Approval`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-results-kept-at-approval).

An Assessed Area is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). The Assessed Areas section in the research file holds these records.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessed Areas \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area, a file or a section, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Impact | false | true | | text | the combined list of the impacts, other than `none`, of the effective verdicts the area holds of its own |
| Assessments | false | true | | a list of [`§ Assessed Area § Assessment Source`](#assessment-source) | every contributing goal with all its original reports |

### Effective Impact

For one place take the eligible answers covering it. Apply the replacement rule in [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict) before computing impact. Each surviving answer supplies its goal, source, impacts and specificity. A file is less specific than any of its sections. A child section is more specific than its parent.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Order:** Take answers in log order. Group contributions by first appearance of the goal, retaining log order within each group. Give impacts in order of first appearance in the contributions. \
**Inputs:**
  - answers

**Output:**
  - contributions
  - impact

**Runs When:** the script derives the effective verdicts at a place \
**Why:** Selecting by specificity first lets a narrower `none` mask a broader verdict for the same goal.

| Step | Action |
|---|---|
| 1 | Set goals to distinct values(answers.goal) |
| 2 | Set contributions to flatten(for g in goals return answers[goal = g and specificity = max(answers[goal = g].specificity)]) |
| 3 | Set effects to distinct values(flatten(contributions.impacts)) |
| 4 | Set impact to effects[item != "none"] |
| 5 | End |

Keep every source in contributions even when the resulting impact is empty.

### Assessment Source

An Assessment Source holds the original evidence for one contributing goal at an area. A contributing goal is a current goal for which the area holds an effective verdict other than `none`. The records sit in an Assessed Area's Assessments field, one for each contributing goal. The Reports list holds once each original report that gave a verdict still in effect for the goal. Two earlier questions may come from one report. They then share one reference to it, and each question's link keeps its own attribution ([`§ Assessed Area § Research Carried Forward`](#research-carried-forward)). An older record holding a single Report is read as holding a list of one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessment Sources \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the current name of the contributing goal |
| Reports | false | true | | text | a nonempty list of the original reports, one per source, as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) gives a list |

### Research Carried Forward

At a design reassessment, the builder may carry research forward from an earlier major version. For each agreed goal that carries an earlier question, the builder records the question and why its earlier verdicts can still bear on the goal. The records are Question Links ([`§ Assessed Area § Research Carried Forward § Question Link`](#question-link)). An omitted link grants no reuse across major versions. A split or combined goal can have several links. Each is judged independently.

**What a link carries.** Apply the following test to each [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search) in the original reports of the linked major version, including searches with no matches.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Assigned to original goal?, Navigation? \
**Default Output:** false

| Assigned to original goal? | Navigation? | Carry search? |
|---|---|---|
| true | false | true |

Judge the original answers independently under [`§ Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict).

An earlier verdict is a verdict the original report gave at one area for the original goal, a `none` among them.

**How it is derived.** The script rebuilds each link from the original reports, files and search requests. It keeps the inspection by goal and place in [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder). During the apply, inspection shows the frozen approval and a separate live view of assignments and gaps. The script refuses a missing or corrupt approval basis or protected report. Show any limitation when writing starts without a stamp. Check the preserved basis under [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks). Take in gaps under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) before judging whether a verdict still stands.

**What is left to research.** Use the Gap condition in [`§ Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict) for each question. Apply replacements under [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment § Goal Verdict`](/specs/methodology/working-files/checks-report/read-assessment.md#goal-verdict).

A link leaves the original report as it was written. An older design that carried research by the records of [`§ Assessed Area § Research Carried Forward § Verdict Admission`](#verdict-admission) and [`§ Assessed Area § Research Carried Forward § Search Admission`](#search-admission) is still read and validated by those records. The verified inputs a link's detail is derived from freeze with the evidence, as [`§ Assessed Area`](#assessed-area) has the evidence freeze at the plan's approval. A link carries no finding, miss, settlement or round count. Those stay with the major version they were made in.

#### Question Link

A question that one agreed goal carries from an earlier major version. The Question Links section holds them in Records in the research file. Earlier readings use Links as the collection name. An older design titles that part `Research Carried Forward`, and is read under that title.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Question Links \
**Reference Key:** Link

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Link | true | true | | text | the link's key |
| Earlier Major | false | true | | text | the original major version number |
| Original Goal | false | true | | text | the goal name under which the question was judged |
| Goal | false | true | | text | the agreed goal that carries the question |
| Basis | false | true | | text | which question survives, why and what it depends on |

#### Verdict Admission

The builder's admission of one earlier verdict into a rebuilt frame. Its records sit in the Verdicts field of the Research Carried Forward of a design written before [`§ Assessed Area § Research Carried Forward § Question Link`](#question-link) was declared. No new record is written in this form. It is kept so those designs can be read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Verdict Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report, written as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Area | false | true | | text | the exact area the source judged |
| Evidence Fingerprint | false | true | | text | the source area's SHA-256 fingerprint when research was taken up |
| Impact | false | true | | text | the components supported for this goal |
| Searches | false | true | | text | supporting renewed search keys, or `none` for a directly assigned area |
| Attribution | false | for an older joint verdict | | text | words from the original Reason identifying this goal's contribution |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

#### Search Admission

The builder's admission of one earlier search into a rebuilt frame. Its records sit in the Searches field of the Research Carried Forward of a design written before [`§ Assessed Area § Research Carried Forward § Question Link`](#question-link) was declared. No new record is written in this form. It is kept so those designs can be read.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Search Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report, written as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Search | false | true | | text | the original Search key, including a Search that returned no matches |
| Rerun Report | false | for a rerun | | text | the current report recording the search on changed ground |
| Rerun Search | false | for a rerun | | text | the key of the corresponding current Search |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

#### Eligibility of an Earlier Verdict

Consider the answers still in effect at the end of the earlier version, separately for each question. Omit an answer already superseded for that question. A later answer to a different question at the same area and goal leaves the earlier one in effect. Decide what each answer contributes by the following questions.
- **Surviving goal?** Whether an agreed goal of the current major version carries the question of the verdict's goal.
- **Eligible source?** Whether it is the latest answer to that question at its original area and goal and has an intact source. A later comparison can preserve that source without giving a new verdict.
- **Still holds?** Whether the builder judges that the answer still holds for the current goal, under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Order of a Design's Parts § What a Change Reaches in the Research`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-change-reaches-in-the-research). Keep the question's original goal distinct from the current one.
- **Gap?** Whether any question still due for this state remains unanswered after considering current and admitted answers together. Include unresolved interruptions even at a place either covers.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Surviving goal?, Eligible source?, Still holds?, Gap?

| Surviving goal? | Eligible source? | Still holds? | Gap? | Due |
|---|---|---|---|---|
| false | - | - | - | nothing: the verdict is carried no further |
| true | false | - | - | research of the question |
| true | true | false | - | research of the question |
| true | true | true | true | admission of the answer, and research of the gap |
| true | true | true | false | admission of the answer |
