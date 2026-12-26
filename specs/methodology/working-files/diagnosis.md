## A Diagnosis

A diagnosis is the record of what a design reassessment chosen at the step back found. It is a working file of its own, sitting where [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has a diagnosis sit. The `design-reassessment` entry whose Cause is a step back names it ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). A diagnosis is written from its template, [`specs/methodology/working-files/diagnosis-form-template.md`](/specs/methodology/working-files/diagnosis-form-template.md). Its parts, each required:

**Reference Key:** Part \
**Required:** Heading, Holds

| Part | Heading | Holds |
|---|---|---|
| Title | `# Diagnosis`, with the fields Design, Design Reassessment, Flaw Set and Earlier Diagnoses | the design, by its Name. The `design-reassessment` entry naming the diagnosis, by its kind and its count. The reports of every major version its flaws are read from. The diagnoses it read, or none. Each report and each diagnosis is a path, as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has a value holding places written |
| Flaws | `## Flaws`, a record section of Flaws | each flaw of the flaw set, as [`§ A Diagnosis § Flaw`](#flaw) has it |
| Root Causes | `## Root Causes`, a record section of Root Causes | each root cause the flaws fall under, as [`§ A Diagnosis § Root Cause`](#root-cause) has it |
| Scope | `## Scope`, with the fields Question and Answer | its answer to whether the scope is too narrow or too wide |

### Flaw

A flaw is one finding of a diagnosis's flaw set. [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Design Reassessment`](/specs/methodology/design-workflow/design-refactor-refine.md#a-design-reassessment) gives the findings the flaw set holds. A diagnosis's Flaws section holds a record for each.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Flaws \
**Reference Key:** Flaw

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Flaw | true | true | | text | its key, the citation of a finding of the flaw set |
| Still Applies | false | true | | "true", "false" | whether the flaw still applies to the design as the step back left it. The builder uses this answer to distinguish corrections still needed from earlier fixes whose causes deserve investigation |
| Why Not | false | where its Still Applies is `false` | | text | why the flaw no longer applies, the change that fixed it |
| Root Cause | false | true | | text | the distinct Root Cause keys it falls under, one or more separated by semicolons, whether or not the flaw still applies |

### Root Cause

A root cause is a cause a design reassessment found by reading the design's flaws together. A diagnosis's Root Causes section holds a record for each root cause.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Root Causes \
**Reference Key:** Root Cause

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Root Cause | true | true | | text | its key |
| Question | false | true | | text | the question that found it, one of those [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has a diagnosis ask or another the builder asks of the flaws |
| Description | false | true | | text | the assumption, decision or omission behind the failures, why earlier corrections and diagnoses missed it and the work that depends on it |
| Account | false | true | | text | which decision must change, what stands and why, and the original and related cases that should demonstrate correction in the next self-review as [`specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check [Check Kind: diagnosis answered]`](/specs/methodology/working-files/checks-report/builder-check.md#kinds-of-builder-check) has it |

### Script Checks

**Records:**
  - **Name:** diagnosis-whole-and-in-form \
    **Tests:** each `design-reassessment` entry whose Cause is a step back names a diagnosis that sits where [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has it sit. The diagnosis takes the form [`§ A Diagnosis`](#a-diagnosis) gives it, with a [`§ A Diagnosis § Flaw`](#flaw) record for each finding of its flaw set, read from the reports of every major version. Each Flaw record names a [`§ A Diagnosis § Root Cause`](#root-cause) record the diagnosis holds. An older `design-reassessment` entry holding no Cause owes no diagnosis. It is read under the form it was written with, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) has an earlier record read \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
