## Test Fixtures

**Records:**
  - **Fixture:** ferry-diagnosis-holding-no-scope \
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, and no Scope part \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, and a Scope holding its Question alone \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide whose Design Reassessment is design-reassessment-4, one Flaw referring to a finding of an independent review's report, one Root Cause the Flaw names, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-4 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, one-season-assumed, the Flaw naming the Root Cause another-cause, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, the Flaw's Still Applies perhaps, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** the first diagnosis referring to the logged independent review, the winter finding resolved with a reason \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, the Flaw's Still Applies true and a Why Not, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, the Flaw's Still Applies false and no Why Not, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** a diagnosis of the design ferry-times-in-the-guide for its first design reassessment, one Flaw referring to a finding of an independent review's report and one Root Cause, the Root Cause holding its Question and Description and no Account, and a Scope holding a question and its answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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
    **Holds:** the second reassessment after freeing the ferry design with no earlier diagnosis, no retained finding and a scope answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-2 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:** none

      ## Root Causes

      **Records:** none

      ## Scope

      **Question:** Are any trips omitted? \
      **Answer:** None of the checks found an omission.
      ```

  - **Fixture:** ferry-diagnosis-its-flaw-citing-another-finding \
    **Holds:** the first diagnosis referring to the logged independent review, another finding substituted for the retained winter finding \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-another-finding]` \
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
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, naming no other design, and a log of four entries: entered, goals-agreed, plan-change and an independent-review at version 1.0.1 of no flaws \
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

      ## Purpose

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

        - **Entry:** independent-review-1 \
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
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal and frame stated and its steps not yet drafted, and a log of four entries: history-started, entered, goals-agreed and a handed-off-judgment \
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

      ## Purpose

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
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its one step stated, and a log holding a handed-off-judgment, a frame-agreed at version 1.0.0 and then a plan-change, and no drafting-finished \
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

      ## Purpose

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
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment whose Cause is a step back for a run of flaws, holding its Decision and its Diagnosis \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** step back: a run of flaws \
          **Decision:** split \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`
      ```

  - **Fixture:** log-of-a-reassessment-for-a-changed-foundation \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment whose Cause is a changed foundation naming quay-rebuilt finished and pier-closed gone, holding neither a Decision nor a Diagnosis \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt finished; pier-closed gone
      ```

  - **Fixture:** log-of-an-impossible-date \
    **Holds:** a design's first entry with a Timestamp in the required format on a day outside the month \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-02-29T00:00:00Z \
          **Reason:** taken up
      ```

  - **Fixture:** log-of-a-reassessment-holding-no-cause \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment holding no Cause, its Decision and its Diagnosis alone \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Decision:** rescope \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`
      ```

  - **Fixture:** log-of-a-reassessment-entry-of-an-old-log \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a reassessment entry holding a Decision and a Running Work \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Decision:** rescope \
          **Running Work:** none
      ```

  - **Fixture:** log-of-a-changed-foundation-holding-a-decision \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment whose Cause is a changed foundation naming quay-rebuilt finished and pier-closed gone, holding a Decision \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt finished; pier-closed gone \
          **Decision:** rescope
      ```

  - **Fixture:** log-of-a-step-back-holding-no-diagnosis \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment whose Cause is a step back for a run of flaws, holding a Decision and no Diagnosis \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** step back: a run of flaws \
          **Decision:** split
      ```

  - **Fixture:** log-of-a-reassessment-of-a-cause-in-neither-form \
    **Holds:** the Records of a design's Design Log Entries section, holding the entries entered and goals-agreed, then a design-reassessment whose Cause is it seemed time, holding a Decision and a Diagnosis \
    **Snippet:**

      ```markdown
      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 2.0.0 \
          **Cause:** it seemed time \
          **Decision:** split \
          **Diagnosis:** `.ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md`
      ```

  - **Fixture:** log-early-autopilot \
    **Holds:** a Design Log Entries section of two entries, goals-agreed and then autopilot-enabled, neither naming a Design Version \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** autopilot-enabled-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Words:** "turn the autopilot on"
      ```

  - **Fixture:** log-review-settled-after-a-send-back \
    **Holds:** a Design Log Entries section with no history boundary: goals-agreed, plan-approval, apply, an `entered` entry sent back, then an independent-review entry of the version the design held before the send-back, with no start logged for it \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Reason:** sent back

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating
      ```

  - **Fixture:** log-review-settled-after-a-reassessment \
    **Holds:** a Design Log Entries section with no history boundary: goals-agreed, a design-reassessment for a changed foundation, then an independent-review entry of the major version before the reassessment, with no start logged for it \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt gone

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating
      ```

  - **Fixture:** log-review-settled-after-a-steer-to-the-frame \
    **Holds:** a Steering Decisions section holding one steer whose Changes names the Scope, and a Design Log Entries section with no history boundary: goals-agreed, a `steer` entry naming that steer, then an independent-review entry of the version before the steer, with no start logged for it \
    **Snippet:**

      ```markdown
      ## Steering Decisions

      **Records:**
        - **Name:** guide-covers-winter \
          **Prompted By:** the builder's question whether the guide covers the winter crossings \
          **Type:** directive \
          **Steer:** "Cover the winter too" \
          **Decision:** The guide covers the winter crossings. \
          **Changes:** the Scope

      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.1.0 \
          **Steering Decision:** guide-covers-winter

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating
      ```

  - **Fixture:** log-review-of-a-later-version-than-the-steer \
    **Holds:** a Steering Decisions section holding one steer whose Changes names the Scope, and a Design Log Entries section with no history boundary: goals-agreed, a `steer` entry naming that steer, then an independent-review entry of the version the steer raised, with no start logged for it \
    **Snippet:**

      ```markdown
      ## Steering Decisions

      **Records:**
        - **Name:** guide-covers-winter \
          **Prompted By:** the builder's question whether the guide covers the winter crossings \
          **Type:** directive \
          **Steer:** "Cover the winter too" \
          **Decision:** The guide covers the winter crossings. \
          **Changes:** the Scope

      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.1.0 \
          **Steering Decision:** guide-covers-winter

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.1.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating
      ```

  - **Fixture:** log-review-started-by-its-assignment-alone \
    **Holds:** a Design Log Entries section whose drafting is finished at its history boundary, then a self-review holding no Activity and a review-started of the same version whose Activity holds its subject alone \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0 \
          **Activity:** {"subject":"goals-agreed-1","value":["yes","yes","goals-agreed-1"]}

        - **Entry:** self-review-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** review-started-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Activity:** {"subject":"independent-review-1"}
      ```

  - **Fixture:** log-review-started-after-a-send-back \
    **Holds:** a Design Log Entries section with no history boundary: goals-agreed, apply, an `entered` entry sent back, a review-started naming the review, then that independent-review entry, all of one version \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Design Version:** 1.0.0

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Reason:** sent back

        - **Entry:** review-started-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Activity:** {"subject":"independent-review-1"}

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating
      ```

  - **Fixture:** log-frame-withdrawn \
    **Holds:** a Design Log Entries section whose goals-agreed, frame-agreed and drafting-finished entries are followed by a frame-invalidated naming changed goals \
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
    **Holds:** a Design Log Entries section whose frame-agreed and drafting-finished entries are followed by a frame-invalidated and then a second frame-agreed \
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
    **Holds:** a Design Log Entries section whose frame-agreed and drafting-finished entries are followed by a frame-invalidated, a second frame-agreed and a second drafting-finished \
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
    **Holds:** a Design Log Entries section whose step-back entry is followed at once by a design-reassessment, with no step-back-choice between them \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md
      ```

  - **Fixture:** log-reassessment-declined \
    **Holds:** a Design Log Entries section holding a step-back, a step-back-choice of `approved` and then a design-reassessment \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"approved"}

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md
      ```

  - **Fixture:** log-reassessment-chosen \
    **Holds:** a Design Log Entries section holding a step-back, a step-back-choice of `design reassessment`, a design-reassessment and then a goals-agreed \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"design reassessment"}

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Cause:** step back: a run of flaws \
          **Decision:** a different approach \
          **Diagnosis:** .ai/tmp/design-specs/ferry-times-in-the-guide/diagnosis/1.md

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:07Z
      ```

  - **Fixture:** log-goals-agreed-before-the-reassessment-chosen \
    **Holds:** a Design Log Entries section holding a step-back, a step-back-choice of `design reassessment` and then a goals-agreed, no design-reassessment between them \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"design reassessment"}

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:06Z
      ```

  - **Fixture:** log-feedback-without-words \
    **Holds:** a Design Log Entries section holding an apply, a history-started naming it, and a feedback-received whose Activity names the apply and no words \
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
    **Holds:** a Design Log Entries section holding an apply, a history-started naming it, and a feedback-received whose Activity names the apply and the words `Change the departure time` \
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
    **Holds:** a Design Log Entries section holding an apply, a history-started naming it, a feedback-received and then an entered whose Reason is sent back, with no feedback-resolved \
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
    **Holds:** a Design Log Entries section holding an apply, a history-started naming it, a feedback-received, a feedback-resolved and then an entered whose Reason is sent back \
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
    **Holds:** a Design Log Entries section holding an apply, a commit-authorized and a committed, with no result-reviewed \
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
    **Holds:** a Design Log Entries section holding an apply, a result-reviewed of `another round`, a commit-authorized and a committed \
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
    **Holds:** a Design Log Entries section holding an apply, a result-reviewed of `approved`, a commit-authorized and a committed \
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
    **Holds:** a Design Log Entries section holding an apply and an applied-without-commit, with no result-reviewed \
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
    **Holds:** a Design Log Entries section holding an apply, a result-reviewed of `another round` and an applied-without-commit \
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
    **Holds:** a Design Log Entries section holding an apply, a result-reviewed of `approved` and an applied-without-commit \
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

  - **Fixture:** log-apply-authorized-before-the-rebuilds-approval \
    **Holds:** a Design Log Entries section whose plan-approval stands before a design-reassessment, and whose apply-authorized and apply stand after it with no approval of the new major version \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Approval:** approved

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Cause:** changed foundation: quay-rebuilt gone

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Activity:** {"subject":"design-reassessment-1","value":["yes","yes","design-reassessment-1"]}

        - **Entry:** apply-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z
      ```

  - **Fixture:** log-apply-authorized-after-the-plans-approval \
    **Holds:** a Design Log Entries section whose plan-approval, apply-authorized and apply stand in order within one major version \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Approval:** approved

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"plan-approval-1","value":["yes","yes","plan-approval-1"]}

        - **Entry:** apply-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z
      ```

  - **Fixture:** log-plan-approved-during-its-apply \
    **Holds:** a Design Log Entries section whose plan-approval, apply-authorized and apply stand in order, then a second plan-approval with no `entered` entry between \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Approval:** approved

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"plan-approval-1","value":["yes","yes","plan-approval-1"]}

        - **Entry:** apply-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** plan-approval-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Approval:** approved
      ```

  - **Fixture:** log-apply-authorized-again-after-a-send-back \
    **Holds:** a Design Log Entries section whose plan-approval, apply-authorized and apply stand in order, then an `entered` entry sent back, a second apply-authorized and a second apply with no approval since \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Approval:** approved

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Activity:** {"subject":"plan-approval-1","value":["yes","yes","plan-approval-1"]}

        - **Entry:** apply-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:03Z

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Reason:** sent back

        - **Entry:** apply-authorized-2 \
          **Timestamp:** 2026-01-01T00:00:06Z

        - **Entry:** apply-2 \
          **Timestamp:** 2026-01-01T00:00:07Z
      ```

  - **Fixture:** log-branch-unknown-base \
    **Holds:** a Design Log Entries section holding a branch-authorized for the branch guide whose base is `unknown` \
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
    **Holds:** a Design Log Entries section holding a branch-authorized for the branch guide and a branch-created of the branch other, both at one base \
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
    **Holds:** a Design Log Entries section holding a branch-authorized for the branch guide and a branch-created of that branch at another base \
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
    **Holds:** a Design Log Entries section holding a branch-authorized for the branch guide and a branch-created of that branch, both at one base \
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

  - **Fixture:** log-edit-reverted-without-places \
    **Holds:** a Design Log Entries section whose edit-reverted names the edit undone and no places affected \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** edit-reverted-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"a fare typed into the guide"}
      ```

  - **Fixture:** log-summary-returned-with-a-detail \
    **Holds:** a Design Log Entries section whose summary-returned holds a value beside its subject \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** summary-returned-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"docs/guide.md","value":"the ferry guide"}
      ```

  - **Fixture:** log-audit-repeated-from-its-last-request \
    **Holds:** a Design Log Entries section whose audit-repeated names the second of two audit-requested entries for the audit of the specs \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** audit-requested-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-1.md \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

        - **Entry:** audit-failed-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-1.md \
          **Request:** audit-requested-1

        - **Entry:** audit-requested-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-2.md \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

        - **Entry:** audit-failed-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-2.md \
          **Request:** audit-requested-2

        - **Entry:** audit-repeated-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Activity:** {"subject":"audit-requested-2"}
      ```

  - **Fixture:** log-audit-repeated-from-an-earlier-request \
    **Holds:** a Design Log Entries section whose audit-repeated names the first of two audit-requested entries for the audit of the specs \
    **Snippet:**

      ```markdown
      ## Design Log Entries

      **Records:**
        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:00Z

        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Activity:** {"subject":"apply-1","value":["yes","yes","apply-1"]}

        - **Entry:** audit-requested-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-1.md \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

        - **Entry:** audit-failed-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-1.md \
          **Request:** audit-requested-1

        - **Entry:** audit-requested-2 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-2.md \
          **Audit Kind:** full \
          **Settled Sub-scopes:** documentation

        - **Entry:** audit-failed-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/run-2.md \
          **Request:** audit-requested-2

        - **Entry:** audit-repeated-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Activity:** {"subject":"audit-requested-1"}
      ```

  - **Fixture:** ferry-proposal \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal and frame stated and its steps not yet drafted, and a log of three entries: history-started, entered and goals-agreed \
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

      ## Purpose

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
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its Depends On Designs naming quay-rebuilt, its steps not yet drafted, and a log of three entries: history-started, entered and goals-agreed \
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

      ## Purpose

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

  - **Fixture:** log-apply-before-the-first-settlement \
    **Holds:** the entries for a step back and Apply while there are no findings, in an agreed design with a draft \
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
          **Timestamp:** 2026-01-01T00:00:04Z

        - **Entry:** step-back-choice-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Activity:** {"subject":"step-back-1","value":"apply"}
      ```

  - **Fixture:** ferry-before-inventory \
    **Holds:** the drafted ferry design with history started, goals and frame agreed and drafting complete before the first inventory \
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

      ## Purpose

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

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:03Z
      ```

  - **Fixture:** ferry-after-step-removal \
    **Holds:** the ferry design with its step removed and a placeholder for the log after capture of the first inventory \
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

      ## Purpose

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

      Not yet drafted.

      <captured-log>
      ```

  - **Fixture:** ferry-stop-before-draft \
    **Holds:** the ferry design stopped after frame agreement, without steps, drafting completion or an answer \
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

      ## Purpose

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

      Not yet drafted.

      ## Design Log Entries

      **Records:**
        - **Entry:** history-started-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Activity:** {"subject":"none","value":["no","no","new design"]}

        - **Entry:** goals-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:02Z

        - **Entry:** step-back-1 \
          **Timestamp:** 2026-01-01T00:00:04Z
      ```

  - **Fixture:** ferry-triage-log \
    **Holds:** a design header and empty log for the first settlement before a step back \
    **Snippet:**

      ```markdown
      # Design

      ## Design Log Entries

      **Records:**
      ```

  - **Fixture:** ferry-before-return \
    **Holds:** the ferry design after post-apply-review-1 records one implementation flaw and calls for proving the fixes. The first self-review and post-apply review have placeholders for their report digests. No later self-review stands in the log. \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:0b758aaf64036b2f

      ## Purpose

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

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1

        - **Entry:** self-review-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Report Digests:** <first>

        - **Entry:** post-apply-review-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** proving the fixes \
          **Settled Judgments:** none \
          **Report Digests:** <digest>

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-source-audit-specs \
    **Holds:** a audit-specs entry for the ferry design with one retained implementation flaw about winter hours and an unstamped settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-specs-1

      ## Reading

      **Design Version:** 1.0.1

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw
      ```

  - **Fixture:** ferry-source-verify-spec-implementation \
    **Holds:** a verify-spec-implementation entry for the ferry design with one retained implementation flaw about winter hours and an unstamped settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** verify-spec-implementation-1

      ## Reading

      **Design Version:** 1.0.1

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw
      ```

  - **Fixture:** ferry-source-post-apply-review \
    **Holds:** a post-apply-review entry for the ferry design with one retained implementation flaw about winter hours and an unstamped settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** post-apply-review-1

      ## Reading

      **Design Version:** 1.0.1

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw
      ```

  - **Fixture:** ferry-failed-at-reading-1 \
    **Holds:** the third self-review of the ferry design with one retained implementation flaw about winter hours referring to applied-reading-1 \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-3

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: applied-reading-1]`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw
      ```

  - **Fixture:** ferry-failed-at-reading-2 \
    **Holds:** the third self-review of the ferry design with one retained implementation flaw about winter hours referring to applied-reading-2 \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-3

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: applied-reading-2]`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw
      ```

  - **Fixture:** ferry-completed-pass-1 \
    **Holds:** the ferry design's first self-review with a validation stamp and no retained finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

      ## Settlement

      **Validated:** 2026-01-01T00:00:05Z sha256:1234567890abcdef
      ```

  - **Fixture:** ferry-completed-pass-2 \
    **Holds:** the validated self-review 2 of the ferry design referring to applied-reading-1 before any failed pass \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-2

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: applied-reading-1]`

      ## Settlement

      **Validated:** 2026-01-01T00:00:08Z sha256:1234567890abcdef
      ```

  - **Fixture:** ferry-completed-pass-4 \
    **Holds:** the validated self-review 4 of the ferry design referring to applied-reading-3 with verification of the winter crossing finding recovered after restart \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-4

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: applied-reading-3]`

      ## Builder Checks

      **Records:**
        - **Check:** self-review-3--1 \
          **Kind:** applied issue \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: self-review-3]`

          **Result:** verified the correction for reviewer-1-last-crossing-in-winter

      ## Settlement

      **Validated:** 2026-01-01T00:00:08Z sha256:1234567890abcdef
      ```

  - **Fixture:** ferry-diagnosis-empty \
    **Holds:** the first diagnosis of the drafted ferry design with no earlier diagnosis or retained flaw and a scope answer \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** none \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:** none

      ## Root Causes

      **Records:** none

      ## Scope

      **Question:** Are any trips omitted? \
      **Answer:** None of the checks found an omission.
      ```

  - **Fixture:** ferry-diagnosis-logged \
    **Holds:** the first diagnosis naming the logged independent review and its retained winter finding linked to one-season-assumed \
    **Snippet:**

      ```markdown
      # Diagnosis

      **Design:** ferry-times-in-the-guide \
      **Design Reassessment:** design-reassessment-1 \
      **Flaw Set:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md` \
      **Earlier Diagnoses:** none

      ## Flaws

      **Records:**
        - **Flaw:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/independent-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]` \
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

  - **Fixture:** ferry-design-approved-undrafted \
    **Holds:** the ferry design at 1.0.0 with both agreements recorded and its plan approved, its log holding no drafting-finished entry \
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

      ## Purpose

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

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-a-lapsed-independent-review \
    **Holds:** the ferry design at 1.0.0 with both agreements recorded, its drafting finished and autopilot enabled, its log ending with an independent-review no review-started entry precedes \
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

      ## Purpose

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

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0

        - **Entry:** autopilot-enabled-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Words:** enable autopilot

        - **Entry:** independent-review-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.0 \
          **Model:** agent managed \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** changing \
          **Settled Judgments:** none

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-with-a-lapsed-post-apply-review \
    **Holds:** the ferry design applying at 1.0.0 with autopilot enabled, its log ending with a post-apply-review no review-started entry precedes \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** applying \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** none

      ## Purpose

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

        - **Entry:** frame-agreed-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Design Version:** 1.0.0

        - **Entry:** drafting-finished-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0

        - **Entry:** autopilot-enabled-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Words:** enable autopilot

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.0 \
          **Approval:** approved

        - **Entry:** apply-authorized-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.0

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.0

        - **Entry:** post-apply-review-1 \
          **Timestamp:** 2026-01-01T00:00:07Z \
          **Design Version:** 1.0.0 \
          **Model:** agent managed \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** changing \
          **Settled Judgments:** none

      ## Out of Scope

      Nothing the research found is left out.
      ```
