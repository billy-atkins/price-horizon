## A Diagnosis

The record a design reassessment chosen at the step back keeps of what it found, a working file of its own in the design's folder, sitting as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has a diagnosis sit. The `design-reassessment` entry whose Cause is a step back names it, and a design reassessment made for a changed foundation keeps none ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). It takes its parts from this table, each required, and its template is [`specs/methodology/working-files/diagnosis-form-template.md`](/specs/methodology/working-files/diagnosis-form-template.md).

**Reference Key:** Part \
**Required:** Heading, Holds

| Part | Heading | Holds |
|---|---|---|
| Title | `# Diagnosis`, with the fields Design, Design Reassessment, Flaw Set and Earlier Diagnoses | the design, by its Name; the `design-reassessment` entry naming the diagnosis, by its kind and its count; the reports of every major version its flaws are read from; and the diagnoses it read, each a path as [`specs/methodology/working-files/checks-report/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/checks-report/value-holding-places.md#a-value-holding-places) has a value holding places written, or none |
| Flaws | `## Flaws`, a record section of Flaws | each flaw of the flaw set, as [`§ A Diagnosis § Flaw`](#flaw) has it |
| Root Causes | `## Root Causes`, a record section of Root Causes | each root cause the flaws fall under, as [`§ A Diagnosis § Root Cause`](#root-cause) has it |
| Scope | `## Scope`, with the fields Question and Answer | its answer to whether the scope is too narrow or too wide |

### Flaw

A flaw of a diagnosis's flaw set, the findings [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a diagnosis collect, its records in a diagnosis's Flaws.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Flaws \
**Reference Key:** Flaw

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Flaw | true | true | | text | its key, the citation of a finding of the flaw set |
| Still Applies | false | true | | "true", "false" | whether the flaw still applies, as the diagnosis judges it, so the rebuild knows whether it must still remove it |
| Why Not | false | where its Still Applies is `false` | | text | why the flaw no longer applies, the change that fixed it |
| Root Cause | false | true | | text | the Root Cause it falls under, whether or not the flaw still applies |

### Root Cause

A root cause a design reassessment found reading its flaws together, its records in a diagnosis's Root Causes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Root Causes \
**Reference Key:** Root Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Root Cause | true | true | | text | its key |
| Question | false | true | | text | the question that found it, one of those [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a diagnosis ask or another the builder asks of the flaws |
| Description | false | true | | text | what it is |
| Account | false | true | | text | how the rebuild is to answer it, which the rebuilt design's self-review holds it to |

### Script Checks

**Records:**
  - **Name:** diagnosis-whole-and-in-form \
    **Tests:** each `design-reassessment` entry whose Cause is a step back, an entry holding no Cause read as one, names a diagnosis standing in the design's folder, numbered by its count among the design's diagnoses as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has a diagnosis named, and holding the header fields and the parts its form gives it, its Scope part among them; a [`§ A Diagnosis § Flaw`](#flaw) record for each finding of its flaw set, read from the reports of every major version, each holding its Still Applies, its Root Cause, that Root Cause one the diagnosis holds, and its Why Not where its Still Applies is `false`; and each [`§ A Diagnosis § Root Cause`](#root-cause) record holding its Question, its Description and its Account; an entry whose Cause is a changed foundation asked for no diagnosis, and an entry written before the diagnosis asked for none \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
