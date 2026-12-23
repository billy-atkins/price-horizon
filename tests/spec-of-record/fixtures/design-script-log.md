## Test Fixtures

**Records:**
  - **Fixture:** ferry-diagnosis-holding-no-scope \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, and no Scope part \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.
      ```

  - **Fixture:** ferry-diagnosis-its-scope-holding-no-answer \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, and a Scope holding its Question alone \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide?
      ```

  - **Fixture:** ferry-diagnosis-naming-the-fourth-reassessment \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide whose Design Reassessment is design-reassessment-4, one Flaw citing a finding of an adversarial review's report, one Root Cause the Flaw names, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-4 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-its-flaw-naming-another-root-cause \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, one-season-assumed, the Flaw naming the Root Cause another-cause, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** another-cause

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-its-flaw-perhaps-still-applying \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, the Flaw's Still Applies perhaps, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** perhaps \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-resolved \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, the Flaw's Still Applies false and a Why Not, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** false \
          **Why Not:** The guide now includes winter crossings. \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-contradictory-reason \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, the Flaw's Still Applies true and a Why Not, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Why Not:** The guide now includes winter crossings. \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-its-flaw-no-longer-applying \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, the Flaw's Still Applies false and no Why Not, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** false \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-its-root-cause-holding-no-account \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw citing a finding of an adversarial review's report and one Root Cause, the Root Cause holding its Question and Description and no Account, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-of-the-second-reassessment \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide whose Design Reassessment is design-reassessment-2, one Flaw citing a finding of an adversarial review's report, one Root Cause the Flaw names, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-2 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-diagnosis-its-flaw-citing-another-finding \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment: one Flaw citing the finding reviewer-1-another-finding of its first adversarial review's report, one Root Cause the Flaw names, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-another-finding]` \
          **Still Applies:** true \
          **Root Cause:** one-season-assumed

      ## Root Causes

      **Records:**
        - **Root Cause:** one-season-assumed \
          **Question:** What did every flaw take for granted? \
          **Description:** The design took the ferry to keep one set of hours all year. \
          **Account:** The rebuilt goals name each season.

      ## Scope

      **Question:** Is the scope too narrow or too wide? \
      **Answer:** Too narrow: it left the seasons out.
      ```

  - **Fixture:** ferry-design-drafted-its-review-logged \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, naming no other design, and a log of four entries: entered, goals-agreed, plan-change and an adversarial-review at version 1.0.1 \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## The Problem

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor reads the guide to plan a crossing. What tells it apart is that the visitor has not yet left the mainland.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The times stand in the section naming the ferry, and nowhere else.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor plans a crossing from the guide alone. It is judged by reading the section naming the ferry.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** adversarial-review-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-proposal-researched \
    **Holds:** the ferry proposal with the research judgment entered and steps still open \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## The Problem

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      Not yet drafted.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-steps-awaiting-completion \
    **Holds:** steps written under an earlier agreement, before the completion event \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## The Problem

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      **Records:**
        - **Name:** ferry-times-stated \
          **What:** `docs/guide.md § The Ferry` \
          **Why:** The section names the ferry and gives no time. \
          **Depends On Steps:** none \
          **Objectives:**
            - **Name:** section-gives-the-first-and-last-crossing \
              **Goals:**
                - guide-says-when-the-ferry-runs

              **Upholds Frame Outcomes:**
                - crossing-planned-from-the-guide

              **State:** The section naming the ferry gives the time of the first crossing and of the last.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** log-of-a-reassessment-at-the-step-back \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a design-reassessment whose Cause is a step back for a run of flaws, holding its Decision and its Diagnosis, and a goals-agreed \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** step back: a run of flaws \
          **Decision:** split \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 2.0.0
      ```

  - **Fixture:** log-of-a-reassessment-for-a-changed-foundation \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a design-reassessment whose Cause is a changed foundation naming quay-rebuilt finished and pier-closed gone, holding neither a Decision nor a Diagnosis, and a goals-agreed \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt finished; pier-closed gone

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 2.0.0
      ```

  - **Fixture:** log-of-a-reassessment-holding-no-cause \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a design-reassessment holding no Cause, its Decision and its Diagnosis alone, and a goals-agreed \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Decision:** rescope \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 2.0.0
      ```

  - **Fixture:** log-of-a-reassessment-entry-of-an-old-log \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a reassessment entry holding a Decision and a Running Work, a goals-agreed, and an entered entry whose Reason is sent back for a dependency \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Decision:** rescope \
          **Running Work:** none

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 2.0.0

        - **Entry:** entered-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 2.0.0 \
          **Reason:** sent back for a dependency
      ```

  - **Fixture:** log-of-a-changed-foundation-holding-a-decision \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a design-reassessment whose Cause is a changed foundation naming quay-rebuilt finished and pier-closed gone, holding a Decision \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt finished; pier-closed gone \
          **Decision:** rescope
      ```

  - **Fixture:** log-of-a-step-back-holding-no-diagnosis \
    **Holds:** an earlier step-back reassessment with a decision and no diagnosis, testing that the missing diagnosis is still detected \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** step back: a run of flaws \
          **Decision:** split
      ```

  - **Fixture:** log-of-a-reassessment-of-a-cause-in-neither-form \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered, goals-agreed and plan-change, then a design-reassessment whose Cause is it seemed time, holding a Decision and a Diagnosis \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.1

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** it seemed time \
          **Decision:** split \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`
      ```

  - **Fixture:** log-early-autopilot \
    **Holds:** an earlier log with agreed goals and autopilot enabled before approval \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** autopilot-enabled-1 \
          **Timestamp:** 2026-01-01T00:00:01Z
      ```

  - **Fixture:** log-frame-withdrawn \
    **Holds:** a drafted frame withdrawn after a change to the goals \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** frame-invalidated-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Activity:** {"subject":"changed goals"}
      ```

  - **Fixture:** log-frame-renewed \
    **Holds:** agreement renewed after the earlier draft was withdrawn \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** frame-invalidated-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Activity:** {"subject":"changed goals"}

        - **Entry:** frame-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:05Z
      ```

  - **Fixture:** log-draft-renewed \
    **Holds:** drafting finished again under the renewed agreement \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** frame-invalidated-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Activity:** {"subject":"changed goals"}

        - **Entry:** frame-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:05Z

        - **Entry:** drafting-finished-2 \
          **Timestamp:** 2026-01-01T00:00:06Z
      ```

  - **Fixture:** log-reassessment-unanswered \
    **Holds:** a reassessment following a step back without a recorded answer \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Running Work:** none

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md
      ```

  - **Fixture:** log-reassessment-declined \
    **Holds:** a reassessment following a step back with the answer `do not reassess` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Running Work:** none

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"do not reassess"}

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md
      ```

  - **Fixture:** log-reassessment-chosen \
    **Holds:** a reassessment following a step back with the answer `design reassessment` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Running Work:** none

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"design reassessment"}

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md
      ```

  - **Fixture:** log-feedback-without-words \
    **Holds:** a feedback receipt naming the apply alone \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** feedback-received-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1"}
      ```

  - **Fixture:** log-feedback-pending \
    **Holds:** feedback held while the apply is in progress \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** feedback-received-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"Change the departure time"}
      ```

  - **Fixture:** log-return-with-feedback \
    **Holds:** return from the apply with a receipt still open \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** feedback-received-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"Change the departure time"}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Reason:** sent back
      ```

  - **Fixture:** log-return-after-resolution \
    **Holds:** return from the apply after the receipt was resolved \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** feedback-received-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"Change the departure time"}

        - **Entry:** feedback-resolved-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"feedback-received-1","value":"taken up"}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Reason:** sent back
      ```

  - **Fixture:** log-commit-without-review \
    **Holds:** a commit without a review of the result \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** commit-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** committed-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"commit-authorized-1","value":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}
      ```

  - **Fixture:** log-commit-another-round \
    **Holds:** a commit following the answer `another round` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** result-reviewed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"another round"}

        - **Entry:** commit-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"apply-1","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** committed-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Activity:** {"subject":"commit-authorized-1","value":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}
      ```

  - **Fixture:** log-commit-approved \
    **Holds:** a commit following the answer `approved` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** result-reviewed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"approved"}

        - **Entry:** commit-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"apply-1","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** committed-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Activity:** {"subject":"commit-authorized-1","value":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}
      ```

  - **Fixture:** log-completion-without-review \
    **Holds:** completion without version control without a review of the result \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** applied-without-commit-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1"}
      ```

  - **Fixture:** log-completion-another-round \
    **Holds:** completion without version control following the answer `another round` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** result-reviewed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"another round"}

        - **Entry:** applied-without-commit-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"apply-1"}
      ```

  - **Fixture:** log-completion-approved \
    **Holds:** completion without version control following the answer `approved` \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** result-reviewed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"apply-1","value":"approved"}

        - **Entry:** applied-without-commit-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"apply-1"}
      ```

  - **Fixture:** log-branch-unknown-base \
    **Holds:** a branch authorization with unknown as the base \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** branch-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"guide","value":"unknown"}
      ```

  - **Fixture:** log-branch-other-name \
    **Holds:** creation of the other branch at the chosen base after authorization of guide \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** branch-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"guide","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** branch-created-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"branch-authorized-1","value":["other","aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"]}
      ```

  - **Fixture:** log-branch-other-base \
    **Holds:** creation of the guide branch at another base after authorization of guide \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** branch-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"guide","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** branch-created-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"branch-authorized-1","value":["guide","cccccccccccccccccccccccccccccccccccccccc"]}
      ```

  - **Fixture:** log-branch-as-chosen \
    **Holds:** creation of the guide branch at the chosen base after authorization of guide \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** branch-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"guide","value":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}

        - **Entry:** branch-created-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"branch-authorized-1","value":["guide","aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"]}
      ```

  - **Fixture:** ferry-proposal \
    **Holds:** the ferry proposal after initial agreement on the goal, before joint agreement and drafting \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## The Problem

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      Not yet drafted.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** blocked-ferry-proposal \
    **Holds:** the ferry proposal waiting for the quay to be rebuilt \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** quay-rebuilt \
      **Validated:** none

      ## The Problem

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs.

      ## Design Goals

      **Records:**
        - **Name:** guide-says-when-the-ferry-runs \
          **Description:** The guide says when the ferry runs.

      ## The Design Frame

      ### Scope

      **Cases:**
        - **Name:** visitor-planning-a-crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor uses the guide to plan a crossing.

      The sweep read the guide whole.

      ### Assessed Areas

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      ### Approach

      **Principles:**
        - **Name:** times-stated-where-the-ferry-is-named \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can find the current ferry times in the guide.

      ### Frame Outcomes

      **Records:**
        - **Name:** crossing-planned-from-the-guide \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** A visitor can choose an available crossing using the guide alone.

      ## Design Plan Steps

      Not yet drafted.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

      ## Out of Scope

      Nothing the research found is left out.
      ```
