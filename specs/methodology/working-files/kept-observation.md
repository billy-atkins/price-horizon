## Kept Observation

A design document keeps each review observation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) its builder judges the user should be made aware of, so no agent's context, and no report the design's folder takes with it as the design finishes, is the observation's only home. The builder keeps one a check reports as its Settlement's sift keeps it ([`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts)). One it notices outside any check, which it would report as a review observation were a check making it, it judges as it notices it, and keeps one the user should be made aware of by writing its record then, whatever state the design stands in. One it passes over is written nowhere, as nothing the builder notices and does not write down is. Each kept observation is a record of this type in the design's Observations, written by the builder working the design ([`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)). Where a user takes part in the work, the builder tells the user of each observation as it keeps it, and that its triage is the user's whenever the user chooses, or never. While the autopilot is enabled on the design, each observation kept waits instead for the user's review at the end, as [`specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`](/specs/methodology/autopilot.md#what-the-user-is-shown-at-the-end) has it shown, its triage still the user's whenever the user chooses, or never. Either way the builder goes on: no triage is asked, and nothing in the design's work waits on one.

A kept observation's record holds the latest triage the user gave it, with the user's words, recorded by the builder working the design as the user gives it. Each triage has its own `observation-triaged` entry so a later choice leaves the earlier one visible. Recording a triage waits on no freeing of the design, whatever its Status ([`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design)). A triage changing the design or other work takes the route the canon has for that change. Folding the observation into the design is a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)), which waits for the freeing as any steer does. Handing it on hands on a change of its own ([`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own)). The workstack shows how many of a design's kept observations stand open, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Observations \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the observation's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a Settlement's Kept As names it |
| Source | false | true | | text | where it came from: the Finding holding it, one place as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has one written, or, for one the builder noticed outside a check, the Entry standing last in the design's log as it noticed it |
| Description | false | true | | text | the observation, in words needing no report to be read |
| Recommended Triage | false | true | | [`§ Kept Observation § Triages`](#triages) | the triage the builder recommends |
| Recommendation Reason | false | true | | text | why the builder recommends it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation go with its reason |
| Triage | false | false | open | [`§ Kept Observation § Triages`](#triages) | the latest triage the user gave it |
| Route | false | where its Triage is folded in or handed on | | text | the Steering Decision folding it in, by its Name, or the design or follow-up it was handed on to |
| User's Words | false | where its Triage is other than open | | text | the user's words giving its latest triage, quoted |

### Triages

The triages the user gives a kept observation, held by its record:

**Reference Key:** Triage \
**Required:** Means

| Triage | Means |
|---|---|
| open | the user has given it no triage, or has chosen to give none yet; it blocks nothing |
| ignored | the user leaves it, and nothing is done |
| folded in | the user takes it into the design, by the steer its Route names |
| handed on | the user hands it on, to the design or the follow-up its Route names |

### Script Checks

**Records:**
  - **Name:** kept-observations-in-their-form \
    **Tests:** each record of a design's Observations stands in this section's record form, its Source naming a Finding of a report standing in the design's folder or an Entry of the design's log, read whenever the design's form is checked and whenever an entry is appended to the design, through its apply as before it, `--log-entry` refusing an entry while a record stands out of that form \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-form`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-form`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
