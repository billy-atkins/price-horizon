## Assessed Area

The frame lists, for each area, the union of the impacts of the verdicts it holds of its own and gives the original report for each goal contributing one. Read eligible verdicts in log order. Only a later verdict for the same exact area and same goal replaces its predecessor. At a particular place, take the most specific verdict separately for each goal before combining them. Keep an explicit `none` in the evidence even when an area has no contribution to list. A verdict a place only inherits from an area covering it is answered at that area, by the area's entry and a step naming it, and asks no entry of the place. Each place a step changes needs surviving `changes` evidence for a goal an Objective of that step serves. A change declined goes to the user for the Out of Scope. An application change a canon design's chosen research found is handed on as [`specs/methodology/working-files/design-document/change-needing-both-kinds.md § A Change Needing Both Kinds`](/specs/methodology/working-files/design-document/change-needing-both-kinds.md#a-change-needing-both-kinds) has it. The approval boundary established in [`specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md § Over Applied Work, and a Phase's Record`](/specs/methodology/working-files/checks-report/over-applied-work-and-a-phases-record.md#over-applied-work-and-a-phases-record) freezes the evidence.

A design's Assessed Areas sit in its frame's record section of this type, after the frame's Scope, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessed Areas \
**Reference Key:** Area

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Area | true | true | | text | the area, a file or a section, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Impact | false | true | | text | the combined list of the impacts, other than `none`, of the effective verdicts the area holds of its own |
| Assessments | false | true | | a list of [`§ Assessed Area § Assessment Source`](#assessment-source) | every contributing goal with all its original reports |

### Assessment Source

The original evidence for one current goal at an area. Keep the goal once. The report list contains exactly the distinct original reports with surviving contributions. Two earlier questions from one report share its citation and retain their own attribution through the question links. Read an older single Report as a list of one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessment Sources \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the current name of the contributing goal |
| Reports | false | true | | text | a nonempty list of original report citations, one per source, as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) gives a list |

### Research Carried Forward

The builder records the question each agreed goal carries and why the earlier answer can still bear on it. Keep one record per link in the design's Research Carried Forward. An omitted link grants no reuse across major versions. A split or combined goal can have several links. Judge each independently.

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

The design script derives the evidence behind a link from the original reports, files and search requests. Keep the detail in the design's temporary folder under [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file). A reader can inspect an answer by goal and place. Missing or stale detail is rebuilt from verified inputs. A missing input leaves the corresponding question open.

For each contribution apply [`§ Assessed Area § Research Carried Forward § Eligibility of an Earlier Verdict`](#eligibility-of-an-earlier-verdict). A place newly reached by one search can already be covered by another assignment. Check the question against all current support before calling it a gap. A current verdict supersedes the corresponding earlier one. No contribution can hide another's gap.

The original report keeps its historical reading. Older plans with Verdicts and Searches retain their original interpretation and validation inputs. Approval freezes the verified inputs for that plan. Reassessment, freeing and a step back carry no findings, misses, settlements or round counts through a link.

#### Verdict Admission

A historical verdict admission. Preserve this form for records written before Question Links.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Verdict Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report cited as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Area | false | true | | text | the exact area the source judged |
| Evidence Fingerprint | false | true | | text | the source area's SHA-256 fingerprint when research was taken up |
| Impact | false | true | | text | the components supported for this goal |
| Searches | false | true | | text | supporting renewed search keys, or `none` for a directly assigned area |
| Attribution | false | for an older joint verdict | | text | words from the original Reason identifying this goal's contribution |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

#### Search Admission

A historical search admission. Preserve this form for records written before Question Links.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Search Admissions \
**Reference Key:** Admission

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Admission | true | true | | text | a unique key for this admission within the frame |
| For Major | false | true | | text | the major version admitting the evidence |
| Original Goal | false | true | | text | the spelling the source judged |
| Goal | false | true | | text | the rebuilt goal |
| Report | false | true | | text | the original logged report cited as a place |
| Fingerprint | false | true | | text | the SHA-256 fingerprint of the report's lines |
| Search | false | true | | text | the original Search key, including a Search that returned no matches |
| Rerun Report | false | for a rerun | | text | the current report recording the search on changed ground |
| Rerun Search | false | for a rerun | | text | the key of the corresponding current Search |
| Basis | false | true | | text | the comparison of the question, evidence and search ground with the rebuilt design |

#### Eligibility of an Earlier Verdict

A surviving goal has an agreed counterpart. An eligible source is the last supported verdict for its original area and goal. Its basis covers the question, the attribution, the cited evidence and the scope searched. A gap is a newly reachable place or question.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Surviving goal?, Eligible source?, Established basis?, Gap?

| Surviving goal? | Eligible source? | Established basis? | Gap? | Next work |
|---|---|---|---|---|
| false | - | - | - | retire the contribution |
| true | false | - | - | research the question |
| true | true | false | - | research the question |
| true | true | true | true | admit the supported verdict and research the gap |
| true | true | true | false | admit the supported verdict |
