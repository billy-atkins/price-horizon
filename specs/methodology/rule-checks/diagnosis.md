## A Diagnosis

**Rule.** [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)

### Script Checks

**Records:**
  - **Name:** diagnosis-whole-and-in-form \
    **Tests:** each `design-reassessment` entry whose Cause is a step back names a diagnosis that sits where [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) has it sit. The diagnosis takes the form [`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis) gives it, with a [`specs/methodology/working-files/diagnosis.md § A Diagnosis § Flaw`](/specs/methodology/working-files/diagnosis.md#flaw) record for each finding of its flaw set, read from the reports of every major version. Each Flaw record names a [`specs/methodology/working-files/diagnosis.md § A Diagnosis § Root Cause`](/specs/methodology/working-files/diagnosis.md#root-cause) record the diagnosis holds. An entry holding no Cause is read as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it read \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
