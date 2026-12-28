## Kept Observation

A design document keeps each review observation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) its builder judges the user should be made aware of. An agent's context ends. A report goes with the design's folder, which [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has deleted as the design finishes. So neither may be an observation's only home. The builder keeps an observation a check reports as the check's Settlement sifts it ([`specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts`](/specs/methodology/working-files/checks-report/settlement.md#sifts)). The builder may also notice, outside any check, what a check would report as a review observation. It judges each such observation as it notices it. Where the user should be made aware of the observation, the builder writes its record then, whatever state the design stands in. Where not, the builder writes nothing of it.

Each kept observation is a record of this type in the design's Kept Observations, written by the builder working the design ([`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what)). Where a user takes part in the work, the builder tells the user of each observation as it keeps it. While the autopilot is enabled on the design, each observation waits instead for the user's review at the end, as [`specs/methodology/autopilot.md § Autopilot § What the User Is Shown at the End`](/specs/methodology/autopilot.md#what-the-user-is-shown-at-the-end) has it shown.

The triage is the user's to give, at any time or never. The builder tells the user so as it shows the observation. The builder asks for no triage. Nothing in the design's work waits on one.

The builder working the design takes the user's triage in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. It records the triage as the user gives it. Each triage has its own `observation-triaged` entry. So a later choice leaves the earlier one visible. A triage is recorded whether or not the design is still to be freed, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Freeing a Design`](/specs/methodology/working-files/design-document/what-blocks-what.md#freeing-a-design) has it. A triage changing the design or other work takes the route the canon has for that change. Folding the observation into the design is a steer ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)), which waits for the freeing as any steer does. An observation handed on becomes a change of its own ([`specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md § Spawning a Change of Its Own`](/specs/methodology/working-files/design-document/spawning-a-change-of-its-own.md#spawning-a-change-of-its-own)). The workstack shows how many of a design's kept observations stand open, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Kept Observations \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the observation's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a Settlement's Kept As names it |
| Source | false | true | | text | where it came from. For an observation a check reported, it is the Finding holding it, one place as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has one written. For one the builder noticed outside a check, it is the Entry standing last in the design's log as the builder noticed it |
| Description | false | true | | text | the observation, in words needing no report to be read |
| Recommended Triage | false | true | | [`§ Kept Observation § Triages`](#triages) | the triage the builder recommends |
| Recommendation Reason | false | true | | text | why the builder recommends it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Decides`](/specs/methodology/design-workflow/design-refactor-refine.md#who-decides) has a recommendation go with its reason |
| Triage | false | false | open | [`§ Kept Observation § Triages`](#triages) | the latest triage the user gave it |
| Route | false | where its Triage is folded in or handed on | | text | the Steering Decision folding it in, by its Name, or the design or follow-up it was handed on to |
| User Words | false | where its Triage is other than open | | text | the user's words giving its latest triage, quoted |

### Triages

The triages the user gives a kept observation, held by its record:

**Reference Key:** Triage \
**Required:** Means

| Triage | Means |
|---|---|
| open | the user has given it no triage, or has chosen to give none yet |
| ignored | the user leaves it, and nothing is done |
| folded in | the user takes it into the design, by the steer its Route names |
| handed on | the user hands it on, to the design or the follow-up its Route names |

### Script Checks

**Records:**
  - **Name:** kept-observations-in-their-form \
    **Tests:** each record of a design's Kept Observations takes the form [`§ Kept Observation`](#kept-observation) gives it. Its Source names a Finding of a report in the design's folder or an Entry of the design's log \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-form`, `--check-design`, `--stamp-validation`, `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-form`, `--check-design`, `--stamp-validation`, `--log-entry`
