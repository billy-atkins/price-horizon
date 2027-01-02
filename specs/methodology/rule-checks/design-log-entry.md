## Design Log Entry

**Rule.** [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)

### Script Checks

**Records:**
  - **Name:** counts-taken-from-the-report \
    **Tests:** each check entry derives its counts under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What a Check Counts`](/specs/methodology/working-files/design-log-entry.md#what-a-check-counts) from the same accepted reports as its version, proof and digests under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** entry-at-the-version-read \
    **Tests:** a check's entry carries the version its report's Reading records. The log must have held that version by the time of entry. An entry with no report carries the version at append, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has an entry stamped \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-design-form`, `--check-design`, `--stamp-design`

  - **Name:** sub-scopes-named \
    **Tests:** each sub-scope an entry's Settled Sub-scopes holds, taken one at a time, is a sub-scope [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run given \
    **Reads:**
      - `core-canon`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`

  - **Name:** settled-sub-scopes-keep-what-changed \
    **Tests:** each specifications request covers the sub-scopes required under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews § The Sub-scopes a Design Settles § The Sub-scopes of a Design's Audit`](/specs/methodology/design-workflow/designs-reviews.md#the-sub-scopes-of-a-designs-audit) and matches the returned evidence under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-audit-choice`, `--log-entry`, `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-audit-choice`, `--log-entry`, `--check-audits`

  - **Name:** audits-run-or-bypassed \
    **Tests:** each audit due under [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) for the apply has credit under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-audits`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-audits`

  - **Name:** post-apply-review-started-after-the-self-review \
    **Tests:** a post-apply review's cold agent starts only while a reading of the applied work stands, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](/specs/methodology/working-files/design-log-entry.md#when-a-reading-of-the-applied-work-stands) has one stand \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`, `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`, `--log-entry`

  - **Name:** commit-offered-after-the-last-reading \
    **Tests:** the work a commit is offered for, or made of, is work a reading stands over, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review § When a Reading of the Applied Work Stands`](/specs/methodology/working-files/design-log-entry.md#when-a-reading-of-the-applied-work-stands) has one stand. So no change reaches the commit unread, an edit the user did not mention among them \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-self-review`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-self-review`

  - **Name:** status-a-state-of-a-design \
    **Tests:** the effective state follows the frozen history where present. Otherwise a design's own Status is a state [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) lists. No action writes the document of a design whose Status is no state, as that section has it. The workstack lists each such design as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has it listed \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design-names`, `--free-design`, `--direct-apply`, `--log-entry`, `--stamp-design`, `--show-workstack`, `--check-workstack`, `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design-names`, `--free-design`, `--direct-apply`, `--log-entry`, `--stamp-design`, `--show-workstack`, `--check-workstack`, `--check-design`

  - **Name:** autopilot-entries-where-the-log-allows \
    **Tests:** each autopilot entry is permitted from the state immediately before it under [`specs/methodology/autopilot.md § Autopilot § Enabling and Disabling § The Autopilot on a Design`](/specs/methodology/autopilot.md#the-autopilot-on-a-design) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** activity-evidence-complete \
    **Tests:** each activity on append and replay has the evidence required at its position under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records`](/specs/methodology/working-files/design-log-entry.md#what-an-activity-records), including the original direction, its continuation, the interrupted attempts and the prerequisites for a reading or launch under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--direct-apply`, `--log-entry`, `--check-activities`, `--check-design`, `--stamp-design`, `--stamp-settled-report`, `--check-self-review`, `--archive-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--direct-apply`, `--log-entry`, `--check-activities`, `--check-design`, `--stamp-design`, `--stamp-settled-report`, `--check-self-review`, `--archive-design`

  - **Name:** saved-validations-match \
    **Tests:** each saved validation credited to the plan has exactly one matching log entry when the script reconciles the history under [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § The Evidence a Log Is Reconciled With`](/specs/methodology/working-files/design-log-entry.md#the-evidence-a-log-is-reconciled-with) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-activities`, `--check-design`, `--stamp-design`, `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-activities`, `--check-design`, `--stamp-design`, `--log-entry`

  - **Name:** activity-state-read-only \
    **Tests:** `--check-activities` shows the recorded state without changing files, including when it reports a discrepancy \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-activities`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-activities`

  - **Name:** audit-events-identify-one-run \
    **Tests:** a request is admitted only as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request`](/specs/methodology/working-files/design-log-entry.md#admission-of-an-audit-request) has it. The events of each request stand only in the order [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § An Audit Attempt`](/specs/methodology/working-files/design-log-entry.md#an-audit-attempt) gives. A response names the audit and the report its request names. A response recording a completed hand-back names a report that exists, a code audit's being complete as that section has one complete. Triage reads that exact report. While an attempt stands in a state that is not terminal, its apply ends only by the design being freed. No audit is bypassed while an attempt of it bars the bypass, as that section has it. A triage entry of an older kind is read and never appended, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`, `--check-settled-report`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`, `--check-settled-report`, `--stamp-settled-report`

  - **Name:** unfinished-audit-has-the-users-choice \
    **Tests:** each `audit-completed` entry of an audit of the specs holds as its Unanswered the count its report names. Where that count is above zero, no `audit-triaged` entry names that `audit-completed` entry's Request and the run earns no credit, until an `audit-unfinished-call` entry naming that Request holds the Audit Choice `accept`. The choice is the user's, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § An Audit § An Unfinished Audit`](/specs/methodology/design-workflow/design-refactor-refine.md#an-unfinished-audit) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`, `--check-audits`, `--check-activities`, `--check-design-form`, `--check-design`, `--stamp-design`
