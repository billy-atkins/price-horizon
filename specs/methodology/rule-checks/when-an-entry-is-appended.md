## When an Entry Is Appended

**Rule.** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended)

### Script Checks

**Records:**
  - **Name:** goals-agreed-before-checks \
    **Tests:** no check's entry stands before a `goals-agreed` entry of its major version, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-validation`

  - **Name:** entry-names-a-stamped-report \
    **Tests:** a check's entry is appended only where its report has a current stamp, or is a completed unsuccessful pass proving the fixes with a flaw found and a verified failure receipt, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended`](/specs/methodology/working-files/design-log-entry.md#when-an-entry-is-appended) has it. An unsuccessful pass has one entry, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review § What Qualifies a Launch`](/specs/methodology/working-files/design-log-entry.md#what-qualifies-a-launch) has it recorded \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`
