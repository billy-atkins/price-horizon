## Test Fixtures

**Records:**
  - **Fixture:** research-handed-back-reading-the-lighthouse \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its Reads the guide's sections The Ferry and The Lighthouse and its one Read Assessment of The Ferry \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

        - **Place:** `docs/guide.md § The Lighthouse` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** research-handed-back-reading-the-design \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its Reads the guide's section The Ferry and the design document and its one Read Assessment of The Ferry \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** research-handed-back-its-impact-none-beside-changes \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its Goal Verdict's Impact holding none beside changes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes
                - none

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** research-handed-back-naming-a-goal-not-held \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its Goal Verdict naming guide-says-what-the-ferry-costs, no goal of the design \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-what-the-ferry-costs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-design-agreed-researched \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame and one step written, The Ferry assessed as changes with one Assessment pointing to the first report, and a log of three entries: entered, goals-agreed and a handed-off-judgment \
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

  - **Fixture:** ferry-design-agreed-researched-with-prose-beside-its-areas \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame and one step written, a sentence before and one after the records of its Assessed Areas, and a log of three entries: entered, goals-agreed and a handed-off-judgment \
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

      The lighthouse was read too.

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Assessment:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      The harbor was not.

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

  - **Fixture:** ferry-design-agreed-researched-holding-no-assessed-areas \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame and one step written, the heading of its frame's Assessed Areas reading Areas, and a log of three entries: entered, goals-agreed and a handed-off-judgment \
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

      ### Areas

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

  - **Fixture:** ferry-design-agreed-researched-and-approved \
    **Holds:** the design ferry-times-in-the-guide approved at version 1.0.0, its goal, frame and one step written, and its stamp current, and a log of four entries: entered, goals-agreed, a handed-off-judgment and plan-approval \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.0 \
      **Status:** approved \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:03Z sha256:74ef9c5b92c0f071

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Approval:** approved

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-agreed-researched-logging-no-research \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame and one step written, and a log of two entries: entered and goals-agreed \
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

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-agreed-researched-declining-the-ferrys-section \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame and one step written, its Out of Scope declining a change to the ferry's section, and a log of three entries: entered, goals-agreed and a handed-off-judgment \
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

      - **The ferry's times.** `docs/guide.md § The Ferry` stays as it is.
      ```

  - **Fixture:** ferry-design-agreed-researched-and-steered \
    **Holds:** the design ferry-times-in-the-guide in progress, its Steering Decisions section holding one steer, winter-hours-count, and a log of four entries: entered, goals-agreed, a handed-off-judgment naming its first research report and a set of steers, steer-1 \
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

      ## Steering Decisions

      **Records:**
        - **Name:** winter-hours-count \
          **Prompted By:** the first share's assessment \
          **Type:** directive \
          **Steer:** "Give the winter hours too." \
          **Decision:** The guide gives each season's hours. \
          **Changes:**
            - none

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.0 \
          **Steering Decision:** winter-hours-count

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** second-research-handed-back-assessing-the-ferry-again \
    **Holds:** the second handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its one Read Assessment assessing the guide's section The Ferry again, naming no cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** second-research-handed-back-assessing-the-ferry-again-for-steer-1 \
    **Holds:** the second handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its one Read Assessment assessing the guide's section The Ferry again, its replacing Goal Verdict naming steer-1 in Assessed Again For \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** steer-1
      ```

  - **Fixture:** second-research-handed-back-assessing-the-ferry-again-for-a-second-look \
    **Holds:** the second handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its one Read Assessment assessing the guide's section The Ferry again, its replacing Goal Verdict giving the words a second look in Assessed Again For \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** a second look
      ```

  - **Fixture:** second-research-handed-back-assessing-the-lighthouse \
    **Holds:** the second handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0, its one Read Assessment assessing the guide's section The Lighthouse, naming no cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Lighthouse`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Lighthouse` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Lighthouse` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-design-entered \
    **Holds:** the design ferry-times-in-the-guide in progress, its header holding no Version, its goals, frame and steps written, and a log of one entry, entered \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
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

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** research-taken-up \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide taken up, read at version 1.0.0, its one Read Assessment of the guide's section The Ferry with an Impact of changes, its Hand-back part holding the fingerprint of each part its cold agent wrote, and a Settlement naming no earlier report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Reason:** The section names the ferry and is where its times are to stand. \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Hand-back

      - Title: bd170efe703e0fe9bfb4bb2282411467169c792819febf653416223ced887a59
      - Reading: d09c580559a7934a8b2489384503c29d1a108cb31eb8cced18358a9ceaf131e6
      - Searches: 3d18ae50349699601f677e84f16061bb905d64970f03d9cea049ae46d8c2e9c7
      - Read Assessments: 8c0b8bda58043e615846ef27d64154688b69cd2589e97a705d928a98851756ef

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** research-taken-up-reading-version-1-4-0 \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide taken up, read at version 1.4.0, its Hand-back part holding the fingerprint of each part its cold agent wrote, and a Settlement naming no earlier report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.4.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Impact:**
            - changes

          **Reason:** The section names the ferry and is where its times are to stand. \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Hand-back

      - Title: bd170efe703e0fe9bfb4bb2282411467169c792819febf653416223ced887a59
      - Reading: 02e522cdd60d63ad61cea963fe30388dfef2ef90854f0d2921356d428bd0f93a
      - Searches: 3d18ae50349699601f677e84f16061bb905d64970f03d9cea049ae46d8c2e9c7
      - Read Assessments: 8c0b8bda58043e615846ef27d64154688b69cd2589e97a705d928a98851756ef

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-design-researched-before-its-goals-agreed \
    **Holds:** the design ferry-times-in-the-guide in progress, a log of two entries: entered, and a handed-off-judgment with no goals-agreed entry before it \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:01Z \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-logging-research-at-a-version-never-held \
    **Holds:** the design ferry-times-in-the-guide in progress, a log of three entries: entered, goals-agreed and a handed-off-judgment at Design Version 1.4.0, a version the log never held \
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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.4.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-its-header-at-1-2-0 \
    **Holds:** the design ferry-times-in-the-guide in progress, a log of three entries giving version 1.0.1, and its header's Version 1.2.0 \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.2.0 \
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

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-audited-in-its-sub-scopes \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its log holding after its apply an audit-requested of one specs audit, its Settled Sub-scopes `documentation; other` \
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
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-requested-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/ferry.md \
          **Settled Sub-scopes:** documentation; other

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-audited-in-the-attic \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its log holding after its apply an audit-requested of one specs audit, its Settled Sub-scopes `documentation; the-attic` \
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
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1

        - **Entry:** audit-requested-1 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 1.0.1 \
          **Audit:** specs \
          **Audit Report:** .ai/tmp/audit-specs/ferry.md \
          **Settled Sub-scopes:** documentation; the-attic

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-drafted-researched \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of four entries: entered, goals-agreed, a handed-off-judgment naming its first research report, and plan-change, in the documentation scope with the ferry-times goal \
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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-choosing-no-research \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, holding no steering decision, and its Impact on the Application Specs naming the run of the audit given application-specs \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Impact on the Application Specs

      Its impact on the application specs is assessed by the run of the audit on its own given `application-specs`.

      ## Design Log Entries

      **Records:**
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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-researching-the-application \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, its steering decision research-the-island changing the Assessed Areas and holding application research, which its Impact on the Application Specs cites \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Steering Decisions

      **Records:**
        - **Name:** research-the-island \
          **Prompted By:** the builder's question whether the design researches the application \
          **Type:** agreement \
          **Steer:** "Research it" \
          **Decision:** The design researches the application. \
          **Changes:**
            - the Assessed Areas
            - application research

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

      ## Impact on the Application Specs

      The research of the application found nothing ([`§ Steering Decisions [Name: research-the-island]`](#steering-decisions)).

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Steering Decision:** research-the-island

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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-citing-a-steer-not-held \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, its steering decision research-the-island changing the Assessed Areas and holding application research, its Impact on the Application Specs citing the steer research-the-mainland, which it does not hold \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Steering Decisions

      **Records:**
        - **Name:** research-the-island \
          **Prompted By:** the builder's question whether the design researches the application \
          **Type:** agreement \
          **Steer:** "Research it" \
          **Decision:** The design researches the application. \
          **Changes:**
            - the Assessed Areas
            - application research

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

      ## Impact on the Application Specs

      The research of the application found nothing ([`§ Steering Decisions [Name: research-the-mainland]`](#steering-decisions)).

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Steering Decision:** research-the-island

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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-citing-a-steer-of-the-steps \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, its steering decision research-the-island changing the steps alone, which its Impact on the Application Specs cites \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Steering Decisions

      **Records:**
        - **Name:** research-the-island \
          **Prompted By:** the builder's question whether the design researches the application \
          **Type:** agreement \
          **Steer:** "Research it" \
          **Decision:** The design researches the application. \
          **Changes:**
            - the steps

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

      ## Impact on the Application Specs

      The research of the application found nothing ([`§ Steering Decisions [Name: research-the-island]`](#steering-decisions)).

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Steering Decision:** research-the-island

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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-holding-research-uncited \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, its steering decision research-the-island changing the Assessed Areas and holding application research, its Impact on the Application Specs citing no steer and naming the run of the audit given application-specs \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Steering Decisions

      **Records:**
        - **Name:** research-the-island \
          **Prompted By:** the builder's question whether the design researches the application \
          **Type:** agreement \
          **Steer:** "Research it" \
          **Decision:** The design researches the application. \
          **Changes:**
            - the Assessed Areas
            - application research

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

      ## Impact on the Application Specs

      Its impact on the application specs is assessed by the run of the audit on its own given `application-specs`.

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Steering Decision:** research-the-island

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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-canon-design-holding-research-alone \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, its Scope canon-specs, its steering decision research-the-island holding application research without the Assessed Areas, which its Impact on the Application Specs cites \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** in-progress \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** canon-specs \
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

      ## Steering Decisions

      **Records:**
        - **Name:** research-the-island \
          **Prompted By:** the builder's question whether the design researches the application \
          **Type:** agreement \
          **Steer:** "Research it" \
          **Decision:** The design researches the application. \
          **Changes:**
            - application research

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

      ## Impact on the Application Specs

      The research of the application found nothing ([`§ Steering Decisions [Name: research-the-island]`](#steering-decisions)).

      ## Design Log Entries

      **Records:**
        - **Entry:** entered-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Reason:** taken up

        - **Entry:** steer-1 \
          **Timestamp:** 2026-01-01T00:00:00Z \
          **Steering Decision:** research-the-island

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

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-applying-researched \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its Validated a stamp current with its content, and a log of six entries: entered, goals-agreed, a handed-off-judgment naming its first research report, plan-change, plan-approval and apply \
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
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** ferry-design-complete-researched \
    **Holds:** the design ferry-times-in-the-guide complete at version 1.0.1, its Validated a stamp current with its content, and a log of six entries: entered, goals-agreed, a handed-off-judgment naming its first research report, plan-change, plan-approval and apply \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 1.0.1 \
      **Status:** complete \
      **Source:** "The guide never says when the ferry runs." \
      **Scope:** documentation \
      **Spawned By:** none \
      **Depends On Designs:** none \
      **Validated:** 2026-01-01T00:00:00Z sha256:37bf62cecc4e9b72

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

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-01-01T00:00:02Z \
          **Design Version:** 1.0.0 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** plan-change-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1

        - **Entry:** plan-approval-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 1.0.1 \
          **Approval:** approved

        - **Entry:** apply-1 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 1.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** lighthouse-research-scope-absent \
    **Holds:** the second handed-off judgment's report of research for the design ferry-times-in-the-guide, its one Read Assessment of the guide's section The Lighthouse and its Reading holding no Research Scope \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Lighthouse`

      **Assignments:**
        - **Place:** `docs/guide.md § The Lighthouse` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Lighthouse` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** direct-ferry-verdict-admission \
    **Holds:** a frame with placeholders for the generated text around its admission and Approach heading, holding a section Research Carried Forward of one Admission, for major version 2, of the guide's section The Ferry, tokens standing for its two fingerprints, its Searches none, recording changes from the original ferry-times goal to that same goal in the rebuilt frame \
    **Snippet:**

      ```markdown
      FRAME-OPENING### Research Carried Forward

      **Verdicts:**
        - **Admission:** ferry-section \
          **For Major:** 2 \
          **Original Goal:** guide-says-when-the-ferry-runs \
          **Goal:** guide-says-when-the-ferry-runs \
          **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md` \
          **Fingerprint:** REPORT-DIGEST \
          **Area:** `docs/guide.md § The Ferry` \
          **Evidence Fingerprint:** AREA-DIGEST \
          **Impact:** changes \
          **Searches:** none \
          **Basis:** The agreed question and guide section still concern the ferry times.

      ### Approach
      FRAME-REMAINDER
      ```

  - **Fixture:** search-only-original-ferry-verdict \
    **Holds:** a report of an initial sweep with no Assignments, its one Search giving the section The Ferry, a verdict on that section for the times, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** focused-ferry-search-giving-no-place \
    **Holds:** a report of focused research read at version 2.0.0, its one Search giving no place, no Read Assessments, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 2.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** Today the ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** none \
          **Snapshot:** 0123456789abcdef \
          **Places:** none

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** direct-original-ferry-verdict \
    **Holds:** a report of an initial sweep assigned the section The Ferry for the times, its one Search giving that section, a verdict of changes for the times, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** direct-original-ferry-verdict-of-no-impact \
    **Holds:** a report of an initial sweep assigned the section The Ferry for the times, its one Search giving that section, a verdict on it of no impact for the times, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** direct-original-ferry-verdicts-on-two-goals \
    **Holds:** a report of an initial sweep assigned the section The Ferry for the times and the fares, a verdict on it for each, the one on the fares resting on the count of its one Search, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs
            - fares

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs
            - fares

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none

            - **Goal:** fares \
              **Impact:**
                - none

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** ferry-times-by-meaning count

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-and-folder-verdicts-settled \
    **Holds:** a report of an initial sweep assigned the section The Ferry and the folder `docs/` for the times, a Read Assessment whose Area is the section and one whose Area is the folder, an empty Hand-back part and a Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

        - **Place:** `docs/` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none

        - **Area:** `docs/` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The folder holds the guide. \
              **Context:** none \
              **Search Evidence:** none

      ## Hand-back

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** guide-verdicts-on-times-and-fares \
    **Holds:** a report of research assessing the whole guide, its verdict on the ferry's times being changes and the one on its fares applies \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md` \
          **Goals:**
            - guide-says-when-the-ferry-runs
            - passenger-fares

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The guide is where the times are to stand. \
              **Context:** none \
              **Search Evidence:** none

            - **Goal:** passenger-fares \
              **Impact:**
                - applies

              **Reason:** The guide sets the fare. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** later-ferry-verdict-on-times \
    **Holds:** a second report of research assessing the section The Ferry alone, its one verdict, on the ferry's times, being none \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The section already gives the times. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** later-ferry-verdicts-on-times-and-fares \
    **Holds:** a second report of research assessing the section The Ferry alone, its verdicts on the ferry's times and its fares both none \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs
            - passenger-fares

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The section already gives the times. \
              **Context:** none \
              **Search Evidence:** none

            - **Goal:** passenger-fares \
              **Impact:**
                - none

              **Reason:** The section gives no fare. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-answer-resting-on-its-text \
    **Holds:** a report of research whose Search for the places referring to the section The Ferry gave none, its verdict on the section resting on the section's text alone \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** callers \
          **For:** what cites the section \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** citers \
          **Query:** docs/guide.md § The Ferry \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-answer-resting-on-no-citer \
    **Holds:** a report of research whose Search for the places referring to the section The Ferry gave none, its verdict on the section resting on that absence \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** callers \
          **For:** what cites the section \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** citers \
          **Query:** docs/guide.md § The Ferry \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:**
                - callers empty
      ```

  - **Fixture:** ferry-answer-resting-on-a-navigation-search \
    **Holds:** a report of research whose verdict on the section The Ferry names as its evidence a Search marked as navigation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** callers \
          **For:** what cites the section \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** citers \
          **Query:** docs/guide.md § The Ferry \
          **Navigation:** true \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:**
                - callers empty
      ```

  - **Fixture:** ferry-answer-resting-on-a-rank \
    **Holds:** a report of research whose Search by meaning gave the sections The Ferry and The Lighthouse at ranks 7 and 8, its verdict on The Ferry resting on that section's rank and on a common page \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - none

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** when the ferry runs \
          **Requested Window:** start 7 count 2 \
          **Ranking Part:** 7 to 8 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:**
                - `docs/common.md`

              **Search Evidence:**
                - ferry-times-by-meaning rank 7
      ```

  - **Fixture:** ferry-answer-resting-on-a-page-of-no-evidence \
    **Holds:** a report of research whose verdict on the section The Ferry rests on the section's rank and on the page docs/new.md, which its Reads leave out \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - none

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** when the ferry runs \
          **Requested Window:** start 7 count 2 \
          **Ranking Part:** 7 to 8 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:**
                - `docs/new.md`

              **Search Evidence:**
                - ferry-times-by-meaning rank 7
      ```

  - **Fixture:** lighthouse-answer-resting-on-no-search \
    **Holds:** a second report of research whose Search by meaning gave the sections The Ferry and The Lighthouse, its verdict on The Lighthouse resting on the section's text and on a common page \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - none

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** when the light is lit \
          **Requested Window:** start 7 count 2 \
          **Ranking Part:** 7 to 8 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Lighthouse` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry. \
              **Context:**
                - `docs/common.md`

              **Search Evidence:** none
      ```

  - **Fixture:** search-of-the-working-files-giving-nothing \
    **Holds:** an initial report of research assigned no place, its one Search, by terms over the design's own document, giving no place \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - none

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** crossing-by-terms \
          **For:** where the design names the crossing \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** terms \
          **Query:** crossing \
          **Target:** working-files \
          **Narrowed To:** .ai/plans/design-specs/ferry-times-in-the-guide.md \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none
      ```

  - **Fixture:** navigation-of-the-working-files \
    **Holds:** an initial report of research assigned no place, its one Search, over the design's own document, marked as navigation and naming no goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - none

      **Research Scope:** initial sweep \
      **Assignments:** none

      ## Searches

      **Records:**
        - **Search:** crossing-by-terms \
          **For:** where the design names the crossing \
          **Navigation:** true \
          **Goals:**
            - none

          **Kind:** terms \
          **Query:** crossing \
          **Target:** working-files \
          **Narrowed To:** .ai/plans/design-specs/ferry-times-in-the-guide.md \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none
      ```

  - **Fixture:** ferry-admission-quoting-a-modern-verdict \
    **Holds:** a frame with placeholders for the generated text around its admission and Approach heading, holding a section Research Carried Forward of one Admission, for major version 2, of the guide's section The Ferry, tokens standing for its two fingerprints, its Attribution reading `These words were never in the research report.` \
    **Snippet:**

      ```markdown
      FRAME-OPENING### Research Carried Forward

      **Verdicts:**
        - **Admission:** ferry-section \
          **For Major:** 2 \
          **Original Goal:** guide-says-when-the-ferry-runs \
          **Goal:** guide-says-when-the-ferry-runs \
          **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md` \
          **Fingerprint:** REPORT-DIGEST \
          **Area:** `docs/guide.md § The Ferry` \
          **Evidence Fingerprint:** AREA-DIGEST \
          **Impact:** changes \
          **Searches:** none \
          **Attribution:** These words were never in the research report. \
          **Basis:** The agreed question and guide section still concern the ferry times.

      ### Approach
      FRAME-REMAINDER
      ```

  - **Fixture:** ferry-design-admitting-in-its-source-major \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.0, its goal, frame, one step and first research written, and a section Research Carried Forward of one Admission, for major version 1, of the guide's section The Ferry, tokens standing for its two fingerprints \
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

      ### Research Carried Forward

      **Verdicts:**
        - **Admission:** ferry-section \
          **For Major:** 1 \
          **Original Goal:** guide-says-when-the-ferry-runs \
          **Goal:** guide-says-when-the-ferry-runs \
          **Report:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md` \
          **Fingerprint:** REPORT-DIGEST \
          **Area:** `docs/guide.md § The Ferry` \
          **Evidence Fingerprint:** AREA-DIGEST \
          **Impact:** changes \
          **Searches:** none \
          **Basis:** The agreed question and guide section still concern the ferry times.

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

  - **Fixture:** ferry-verdict-after-noon \
    **Holds:** a later verdict of no impact (`none`) answering the hour and the days of service in one ferry section \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-3

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "at noon" give the hour and "every day" gives the days of service. \
              **Context:** none \
              **Search Evidence:** none \
              **Answers:**
                - handed-off-judgment-2, ferry-times-after-noon, departure-hour
                - handed-off-judgment-2, ferry-times-after-noon, sailing-days

              **Assessed Again For:** handed-off-judgment-2, ferry-times-after-noon
      ```

  - **Fixture:** ferry-verdict-hour-alone \
    **Holds:** a later verdict answering the hour alone from the same comparison of the hour and the days of service \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-3

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "at noon" give the hour. \
              **Context:** none \
              **Search Evidence:** none \
              **Answers:**
                - handed-off-judgment-2, ferry-times-after-noon, departure-hour

              **Assessed Again For:** handed-off-judgment-2, ferry-times-after-noon
      ```

  - **Fixture:** ferry-verdict-weekdays \
    **Holds:** the weekday restriction answering sailing-days for the weekday-times comparison alongside the retained hour \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-5

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "on weekdays" give the days of service. \
              **Context:** none \
              **Search Evidence:** none \
              **Answers:**
                - handed-off-judgment-4, weekday-times, sailing-days

              **Assessed Again For:** handed-off-judgment-4, weekday-times
      ```

  - **Fixture:** ferry-verdict-after-loss \
    **Holds:** a fresh answer for the surviving hour after loss of support, with loss-hour-key in Assessed Again For to receive the issued key \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-5

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "at noon" give the hour. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** loss-hour-key
      ```

  - **Fixture:** ferry-original-before-take-up \
    **Holds:** the first timetable reading before take-up, with a search reaching the ferry and a verdict of changes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** initial sweep \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Searches

      **Records:**
        - **Search:** ferry-times-by-meaning \
          **For:** every place saying when the ferry runs \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-verdict-days-alone \
    **Holds:** a separate answer of changes to the days of service after the noon comparison \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-4

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The days of service belong in the timetable. \
              **Context:** none \
              **Search Evidence:** none \
              **Answers:**
                - handed-off-judgment-2, ferry-times-after-noon, sailing-days

              **Assessed Again For:** handed-off-judgment-2, ferry-times-after-noon
      ```

  - **Fixture:** ferry-direct-after-loss \
    **Holds:** a direct answer for the noon timetable after verified loss, with a place for the loss key \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-3

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "at noon" give the hour and "every day" gives the days of service. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** loss-at-noon
      ```

  - **Fixture:** ferry-first-hour \
    **Holds:** the first answer to the newly discovered hour, with an explicit none impact and no replacement cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-4

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - none

              **Reason:** The words "at noon" give the hour. \
              **Context:** none \
              **Search Evidence:** none \
              **Answers:**
                - handed-off-judgment-3, ferry-times-after-noon, departure-hour
      ```

  - **Fixture:** empty-protected-input \
    **Holds:** an empty object in place of the saved report, basis or supporting text \
    **Snippet:**

      ```json
      {}
      ```

  - **Fixture:** ferry-original-settlement \
    **Holds:** the first research settlement with no earlier reports \
    **Snippet:**

      ```markdown
      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** fourth-ferry-verdict-by-choice \
    **Holds:** a fourth verdict replacing earlier answers by the builder’s choice \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-4

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** builder's choice
      ```

  - **Fixture:** unassigned-replacement-by-choice \
    **Holds:** a replacement for The Ferry assigned only The Lighthouse \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Lighthouse` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** builder's choice
      ```

  - **Fixture:** mismatched-assignment-and-reads \
    **Holds:** a verdict for The Lighthouse assigned The Ferry, listing the whole guide as a supporting read \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md`
        - `docs/guide.md § The Lighthouse`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Ferry` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Lighthouse` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** unassigned-fare-verdict \
    **Holds:** a verdict on passenger fares where the assignment asks about ferry times \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Lighthouse`

      **Research Scope:** focused research \
      **Assignments:**
        - **Place:** `docs/guide.md § The Lighthouse` \
          **Goals:**
            - guide-says-when-the-ferry-runs

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Lighthouse` \
          **Verdicts:**
            - **Goal:** passenger-fares \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** drafted-ferry-without-frame \
    **Holds:** a drafted ferry plan with the entire design frame absent \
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

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** two-pending-designs \
    **Holds:** the dependency field after the validated design becomes blocked \
    **Snippet:**

      ```markdown
      **Depends On Designs:** one; two
      ```
