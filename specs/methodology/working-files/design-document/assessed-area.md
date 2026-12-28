## Assessed Area

An Assessed Area holds the verdicts the design's research gave of one area. The builder has the design script write the frame's Assessed Areas from the reports of its research. The script leaves out an area whose change is declined. It leaves out an area whose change is handed on to a design of the application's too. Where that leaves no area, it writes `Not yet stated.` It keeps any prose the builder wrote beside the areas. At validation the script derives the areas again from the same reports, and refuses a frame that differs, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Lineage]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it checked.

**Which verdicts take effect.** Eligible verdicts are read in log order. A report's take-up keeps evidence of each place the report judged. It writes that evidence in the report's Hand-back, as [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) has the Hand-back written. A verdict is not eligible where its report was taken up and the Hand-back holds no evidence of the verdict's Area. No text was held to tell whether what it judged still stands. Such a verdict is passed over wherever the design's research is read. An earlier verdict a link carries is passed over the same way. Its report stands as it was logged. The place it judged still needs a verdict for each goal the research is asked about, and a verdict then given there replaces none. A verdict of a report not yet taken up is read as it stands. So is an older verdict lacking both its Context and its Search Evidence, as [`specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment`](/specs/methodology/working-files/checks-report/read-assessment.md#read-assessment) has an older report lack them, since no take-up kept evidence for it. Only a later verdict for the same exact area and the same goal replaces an earlier one. At any place, the most specific verdict is taken for each goal separately, before the goals' verdicts are combined. An area whose combined verdicts hold both `applies` and `changes` is followed as changed. An explicit `none` is such a verdict, so it masks a broader one for that goal. It is kept in the evidence even where the area lists no impact.

**A verdict a place inherits.** A place may hold a verdict only by inheriting it from an area covering the place. The covering area's entry, and a step naming that area, answer such a verdict. The place needs no entry of its own.

**What a step needs.** Each place a step changes needs surviving `changes` evidence for a goal an Objective of that step serves. A change the design would decline is brought to the user as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame`](/specs/methodology/design-workflow/design-refactor-refine.md#the-goals-and-the-frame) has it brought. An application change a canon design's chosen research found is handed on as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. The plan's approval freezes the evidence with the frame, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands`](/specs/methodology/design-workflow/design-refactor-refine.md#how-long-an-assessment-stands) has the frame freeze.

An Assessed Area is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A design's Assessed Areas sit in its frame's record section of that type, after the frame's Scope:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessed Areas \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area, a file or a section, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Impact | false | true | | text | the combined list of the impacts, other than `none`, of the effective verdicts the area holds of its own |
| Assessments | false | true | | a list of [`§ Assessed Area § Assessment Source`](#assessment-source) | every contributing goal with all its original reports |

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

**What a link carries.** From each original report of the link's earlier major version, a link carries, as research for the agreed goal:
- each Search assigned to the original goal, whether or not it returned a match, other than one whose Navigation is true ([`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search));
- each earlier verdict [`§ Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict) admits.

An earlier verdict is a verdict the original report gave at one area for the original goal, a `none` among them.

**How it is derived.** The design script derives what each link carries from the original reports, files and search requests. The detail is kept in the design's temporary folder under [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder). A reader can inspect each verdict by goal and place. The script rebuilds missing or stale detail from verified inputs. A missing input leaves the corresponding question open.

**What is left to research.** The builder settles each earlier verdict a link reaches by [`§ Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict). A place newly reached by one search can already be covered by another assignment. So the builder checks the question against all current support before calling it a gap. No earlier verdict can hide another's gap.

A link leaves the original report as it was written. An older design that carried research by the records of [`§ Assessed Area § Research Carried Forward § Verdict Admission`](#verdict-admission) and [`§ Assessed Area § Research Carried Forward § Search Admission`](#search-admission) is still read and validated by those records. The verified inputs a link's detail is derived from freeze with the evidence, as [`§ Assessed Area`](#assessed-area) has the evidence freeze at the plan's approval. A link carries no finding, miss, settlement or round count. Those stay with the major version they were made in.

#### Question Link

A question that one agreed goal carries from an earlier major version. Its records sit in the Links field of the Question Links of a design's frame. An older design titles that part `Research Carried Forward`, and is read under that title.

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

An earlier verdict may enter the rebuilt frame as it is, or leave a question to research. What is due for each earlier verdict is decided by its answers to the questions:
- **Surviving goal?** Whether an agreed goal of the current major version carries the question of the verdict's goal.
- **Eligible source?** Whether it is the last supported verdict for its original area and goal.
- **Established basis?** Whether the reason it still holds covers all of these: the question, its attribution to the goal, the evidence it refers to and the scope searched for it.
- **Gap?** Whether a place or a question it does not answer is now within reach.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Surviving goal?, Eligible source?, Established basis?, Gap?

| Surviving goal? | Eligible source? | Established basis? | Gap? | Due |
|---|---|---|---|---|
| false | - | - | - | nothing: the verdict is carried no further |
| true | false | - | - | research of the question |
| true | true | false | - | research of the question |
| true | true | true | true | admission of the verdict, and research of the gap |
| true | true | true | false | admission of the verdict |
