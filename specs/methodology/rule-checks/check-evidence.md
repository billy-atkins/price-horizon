## Check Evidence

**Rule.** [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence)

### Script Checks

**Records:**
  - **Name:** audit-report-matches-assignment \
    **Tests:** the code audit's saved report supplies the required evidence for its independent assignment at the selected scope and revision, including the declared Examined identifiers for each judgment \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) `--check-report`

  - **Name:** applied-evidence-holds-its-units \
    **Tests:** the evidence in an applied self-review's or a pass's report answers each judgment its independent assignment gives the units it owes. The stamped report keeps for each unit the digest the unit had as the reading read it, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`, `--stamp-settled-report`

  - **Name:** applied-assignment-owes-its-units \
    **Tests:** the independent assignment of an applied self-review or a pass owes the judgments and comparisons of each unit [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over`](/specs/methodology/design-workflow/design-refactor-refine.md#the-scope-a-check-runs-over) gives the reading, and of no other unit \
    **Reads:**
      - `spec-of-record`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--prepare-assignment`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--prepare-assignment`

  - **Name:** kept-answer-good-only-on-its-text \
    **Tests:** a kept finding or satisfied answer counts only under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § When a Kept Answer Is Good`](/specs/methodology/working-files/check-evidence.md#when-a-kept-answer-is-good). \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`, `--join-answers`

  - **Name:** audit-report-accounts-for-every-judgment \
    **Tests:** the report accounts for the verified list of judgments exactly once across reader answers, reused answers, coverage by other judgments and unanswered entries, with all findings, gaps and repair dispositions documented under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** reader-answers-in-their-form \
    **Tests:** the script accepts only lines in the form for their kind and share under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers), reports the reason for each refusal and credits only judgments answered under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers § An Unanswered Judgment`](/specs/methodology/working-files/check-evidence.md#an-unanswered-judgment) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--join-answers`

  - **Name:** shares-cover-owed-questions \
    **Tests:** each outstanding judgment that fits has exactly one assignment per pass with its evidence from the assigned revision under [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § A Share`](/specs/methodology/design-workflow/audit-assignment.md#a-share) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--pack-shares`, `--show-share`, `--join-answers`
