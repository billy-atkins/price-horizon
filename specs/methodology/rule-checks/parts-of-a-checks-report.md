## Parts of a Check's Report

**Rule.** [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)

### Script Checks

**Records:**
  - **Name:** report-stamped-only-where-its-checks-pass \
    **Tests:** a settled report is stamped only where it passes every check the design script makes of it. For a self-review over applied work, the tests' run is one of those checks. Where a check fails, a stamp the report holds is cleared, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) has it cleared \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** cold-parts-kept \
    **Tests:** each part of a report is written by the hand [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#who-writes-each-part) gives it. A report handed back holds no part the builder or the design script writes. A report taken up holds a Hand-back whose fingerprint of each part the cold agent wrote still matches that part. [`specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part § The Report's Workflow`](/specs/methodology/working-files/checks-report/who-writes-each-part.md#the-reports-workflow) says what the fingerprint leaves out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-in-its-form \
    **Tests:** each report a check's entry names holds, in their order, the parts its kind, phase and stopping point require, with the fields and records their form gives them. The report holds a Delivery Record and a judgment of a goal or a frame part wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has one checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** findings-anchored-in-the-design \
    **Tests:** each Finding whose Verdict is a mark, in a report a check's entry names, names what it bears on, the parts of the design plan or the rules the work breaks, as [`specs/methodology/working-files/checks-report/finding.md § Finding`](/specs/methodology/working-files/checks-report/finding.md#finding) has a finding name them \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-laid-out \
    **Tests:** each block of fields in a report a check's entry names is laid out as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has a block laid out. Each blank line falls where [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) has one fall \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** findings-settled-once \
    **Tests:** each Finding of a report a check's entry names is settled as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Every Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-every-report) has it settled once \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** audit-observations-carried \
    **Tests:** an audit's triage names in its Reads the audit report it settles. The triage carries every review observation of that report, as [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#an-audit-runs-own-report) has the triage hold them. Check both while that section requires the report to remain available \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** audit-findings-carried \
    **Tests:** during the retention period in [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#an-audit-runs-own-report), check that each finding in the run has exactly one corresponding Finding in the triage. Each Audit Finding identifies its source as that section requires. The triage supplies no second description or evidence for it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--log-entry`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--log-entry`

  - **Name:** settlements-justified \
    **Tests:** each Settlement of a report a check's entry names holds the Justifying Goals and the Justifying Rules its Required By names, and each goal is one the design holds, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has them checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** fixes-on-their-authority \
    **Tests:** each Settlement of a report a check's entry names holds the user's Fix Authority wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement § When a Report Shows the Call the User's`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#when-a-report-shows-the-call-the-users) has the call shown to be the user's. Its Fix Authority and its User Decision stand only as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has each stand \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** observations-sifted \
    **Tests:** each Settlement of a review observation, in a report a check's entry names, holds its Sift. Each kept Sift names the records keeping its findings, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has them named \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** orders-follow-their-lineage \
    **Tests:** each Settlement and each Changed Place of a report a check's entry names states the order its lineage gives, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § The Order a Lineage Gives`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#the-order-a-lineage-gives) works it out \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** recorded-judgments-name-eligible-reports \
    **Tests:** the judgment keys an entered review records stand in the order [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) gives them. Each names a distinct report the round could take, as [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) has a round take one \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** report-keys-name-records \
    **Tests:** each key a report refers to, a Lands On and a Carried By among them, names a record [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Every Report`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-every-report) lets such a key name \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** departures-reasoned \
    **Tests:** each Settlement of a report a check's entry names holds its Departure Reason and its Confirmed By wherever [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of Each Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-each-settlement) has one checked \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** searches-cover-their-matches \
    **Tests:** each Search a report holds agrees with what its search gives, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#reading-a-search) has a Search held. Its fields hold what [`specs/methodology/working-files/checks-report/search.md § Search`](/specs/methodology/working-files/checks-report/search.md#search) has them hold \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** reads-assessed \
    **Tests:** the report fulfills its reading and comparison assignments under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** area-reassessments-name-their-cause \
    **Tests:** each answer has the evidence and attribution its role requires under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Report Holding Read Assessments`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-report-holding-read-assessments) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** research-covers-its-matches \
    **Tests:** the binding research accounts for all questions due under [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § Coverage of Research's Matches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#coverage-of-researchs-matches) \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-design`

  - **Name:** goals-searched-over-the-sweeps-bound \
    **Tests:** among the research binding a design, each goal the design holds is searched over the sweep's bound by terms, and asked over it by meaning, by the Searches [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Which Searches Count Toward a Goal`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#which-searches-count-toward-a-goal) counts toward the goal \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-design`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-design`

  - **Name:** traces-name-their-paths \
    **Tests:** a self-review's report holds a Trace of each mechanism and path established for that review, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Trace Obligations at Review Time`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#trace-obligations-at-review-time) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** builder-checks-required \
    **Tests:** a self-review's report holds each Builder Check required of it, covering each item it is required for, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** reads-cover-the-misses \
    **Tests:** a self-review's report following a round's change covers in its Reads each place a Miss of the phase names, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** earlier-reports-listed \
    **Tests:** a round's settlement lists in its Earlier Reports each report of the phase's record before the round, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks) has it \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** settling-reads-cover-the-evidence \
    **Tests:** each place the evidence of a marked Finding names is covered by the round's settling, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Round's Settlement`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-rounds-settlement) has it covered \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** tactical-fixes-cover-their-searches \
    **Tests:** each Proposed Change that is a tactical fix names the Searches [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § A Tactical Fix's Searches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#a-tactical-fixs-searches) requires of it. Each match satisfies [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Reading a Search § A Tactical Fix's Searches § Accounting for Matches`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#accounting-for-matches) \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`

  - **Name:** quoted-words-stand-at-their-places \
    **Tests:** each item of a Finding's Quoted Words stands at one of the Places beside it, as [`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks § Of a Finding's Quoted Words`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#of-a-findings-quoted-words) has it found \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`

  - **Name:** places-in-their-form \
    **Tests:** each value holding places in a report a check's entry names is written as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) has one written. Each place in it resolves as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places § Whether a Place Resolves`](/specs/methodology/working-files/value-holding-places.md#whether-a-place-resolves) has it resolve \
    **Reads:**
      - `spec-of-record`
      - `fixture-files`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-handed-back`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--take-up-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-settled-report`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-handed-back`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--take-up-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--stamp-settled-report`
