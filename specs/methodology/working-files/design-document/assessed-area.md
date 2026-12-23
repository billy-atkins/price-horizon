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
| Assessments | false | true | | a list of [`§ Assessed Area § Assessment Source`](#assessment-source) | the original report for each contributing goal |

### Assessment Source

The original report supporting one contributing goal in a frame area.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Assessment Sources \
**Reference Key:** Goal

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Goal | true | true | | text | the current name of the contributing goal |
| Report | false | true | | text | the original report containing the effective verdict the area holds of its own for this goal |

### Research Carried Forward

After agreement to rebuilt goals, the builder judges which rebuilt goal carries the question of each earlier goal. The design script's `--draft-admissions`, given those pairs, records the admissions in the frame under Research Carried Forward, after Assessed Areas. It reads every field but the Basis from the files and lists for research each area and goal it cannot admit, with why. The builder then compares the question, the area and its surrounding evidence, dependencies and the ground of each search, and revises each Basis where the question differs. The current major's verdicts supersede an admission for the same area and goal. The same comparison applies after a step back and after freeing a changed dependency. Carry no findings, misses, settlements or round counts through an admission.

The Verdicts field holds [`§ Assessed Area § Research Carried Forward § Verdict Admission`](#verdict-admission) records. Compare the area's present fingerprint with the one captured at the original take-up. For a report predating that fingerprint, an original search covering the area can establish that the target still has the same contents. Where the original state or an older joint verdict's attribution cannot be verified, send that question to focused research.

The Searches field holds [`§ Assessed Area § Research Carried Forward § Search Admission`](#search-admission) records. Reuse a search on unchanged ground. On changed ground record the corresponding rerun and research newly reached places. For a ranked rerun, compare the requested starting position and limit with the original request and record that comparison in Basis. Ranking Part describes the positions actually returned. If the original request cannot be established, research the outstanding question. The approved frame freezes the verified inputs. An already approved plan keeps its historical validation inputs.

#### Verdict Admission

One verdict admission from an original research report.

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

One search admission from an original research report.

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
