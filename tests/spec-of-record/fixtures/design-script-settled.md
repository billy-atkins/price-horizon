## Test Fixtures

**Records:**
  - **Fixture:** review-taken-up-and-settled \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-and-settled-reading-a-section-the-guide-lacks \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up and settled, its Settling Reads naming the guide's section The Ferry and a section The Winter Timetable \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Winter Timetable`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-and-stamped \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority, its Settlement's Validated a stamp current with its text \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Validated:** 2026-11-25T21:41:45Z sha256:a72d424c84c6a348 \
      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** ferry-design-drafted-after-its-first-round \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of four entries: entered, goals-agreed, plan-change and an adversarial-review counting one implementation flaw \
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
          **Timestamp:** 2026-11-25T21:41:45Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** review-taken-up-its-finding-dropped \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, no Causes section, and a Settlement dropping the finding, giving its reason and naming no Cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** dropped \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Departure Reason:** The ferry keeps one set of hours. \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-rationale-changed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; the Rationale of its Finding changed since the take-up to say a visitor in winter is left on the quay \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter is left on the quay. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: d6abcb124a030a819207797c7e369642db26ccd7497be747687ca1a138e62475
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-searches-removed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Searches part removed since the take-up \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-settling-its-finding-twice \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; a second Settlement, times-by-season-again, settling the same finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** times-by-season-again \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-settlement-naming-a-cause-not-held \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement naming the Cause times-by-tide, which the report does not hold \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-tide \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-settlement-carried-by-a-step-not-held \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement carried by no-such-step, a step the design does not hold \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **Carried By:** no-such-step \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-justified-by-a-goal-not-held \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement's Justifying Goals naming guide-says-what-the-ferry-costs, no goal of the design \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-what-the-ferry-costs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-required-by-the-rules-justified-by-goals \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement's Required By the rules, holding Justifying Goals and no Justifying Rules \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the rules \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-on-the-users-authority-with-no-decision \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the user's authority, holding no User Decision \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-keeping-a-design-flaw-on-the-builders-authority \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement's Verdict design flaw \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** design flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-settlement-stating-order-secondary \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement stating Order secondary, its finding landing on no earlier change \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** secondary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-changed-place-stating-order-tertiary \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; the place its Cause's change changes stating Order tertiary \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** tertiary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-departing-from-its-verdict-unreasoned \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement's Verdict nit, departing from the Finding's with no Departure Reason \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** nit \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-settling-reads-leaving-out-the-evidence \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settling Reads the guide's section The Lighthouse alone, leaving out The Ferry its Finding's Evidence names \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Lighthouse`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-holding-no-causes \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, no Causes part, and a Settlement naming no Cause keeping the finding on the builder's authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-settlement-stating-no-ending \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Settlement stating no Ending \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-cause-holding-no-misses \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Cause holding no Misses \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-revision-rewriting-no-decision \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; its Cause's revision naming no Decision Rewritten \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-tactical-fix-naming-a-search-by-meaning \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause whose change is a tactical fix naming each-season-named, a Search by meaning the builder added to the Searches part after the reviewer's, and a Settlement keeping the finding on the builder's authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

        - **Search:** each-season-named \
          **For:** every place naming one season alone \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry keeps one set of hours. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** tactical fix \
              **Search:** each-season-named \
              **Reason:** The Objective's meaning stands, and only its wording names one season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-its-tactical-fix-citing-a-search-not-held \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause whose change is a tactical fix naming no-such-search, which the report does not hold, beside a Search by meaning the builder added to the Searches part, and a Settlement keeping the finding on the builder's authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

        - **Search:** each-season-named \
          **For:** every place naming one season alone \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry keeps one set of hours. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** tactical fix \
              **Search:** no-such-search \
              **Reason:** The Objective's meaning stands, and only its wording names one season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** second-review-taken-up-landing-on-the-first \
    **Holds:** the second adversarial review's report on the design ferry-times-in-the-guide taken up, its reviewer reviewer-2, its Earlier Reports naming the first round's report, its one Finding landing on that round's Cause times-by-season, and its Settlement stating Order secondary \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-2

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-2 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md`

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-2-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`

      ## Searches

      **Records:**
        - **Search:** reviewer-2-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: b029c728a2c79129051116cc17b29052d3a7fca766c1d99923cba2af931ea448
      - Reading: 7c5eede6bc1b565fcafc36abc47c93ace5979e65fbc402ea95bbc235c6a36b3d
      - Findings: 9880d224de4c1dc3d45b33b78cdb203273abdee2379a7609b171a21065e4a1f2
      - Searches: 485198e8bf97f28b126fb36588c2efe78f6674ece38343fea15f6bdc121b254c, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season-again \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-2-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md`

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-again-kept \
          **Settled Findings:**
            - reviewer-2-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** secondary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season-again \
          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]` \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** second-review-taken-up-listing-no-earlier-report \
    **Holds:** the second adversarial review's report on the design ferry-times-in-the-guide taken up, its reviewer reviewer-2, its Earlier Reports none, its one Finding landing on the first round's Cause times-by-season, and its Settlement stating Order secondary \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-2

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-2 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-2-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`

      ## Searches

      **Records:**
        - **Search:** reviewer-2-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: b029c728a2c79129051116cc17b29052d3a7fca766c1d99923cba2af931ea448
      - Reading: dc12480570b1cac2e9ef315b189f996f3b6c29f225304d565ce805d96db4769d
      - Findings: 9880d224de4c1dc3d45b33b78cdb203273abdee2379a7609b171a21065e4a1f2
      - Searches: 485198e8bf97f28b126fb36588c2efe78f6674ece38343fea15f6bdc121b254c, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season-again \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-2-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-again-kept \
          **Settled Findings:**
            - reviewer-2-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** secondary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season-again \
          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]` \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** second-review-taken-up-stating-primary \
    **Holds:** the second adversarial review's report on the design ferry-times-in-the-guide taken up, its reviewer reviewer-2, its Earlier Reports naming the first round's report, its one Finding landing on that round's Cause times-by-season, and its Settlement stating Order primary \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-2

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-2 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md`

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-2-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`

      ## Searches

      **Records:**
        - **Search:** reviewer-2-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: b029c728a2c79129051116cc17b29052d3a7fca766c1d99923cba2af931ea448
      - Reading: 7c5eede6bc1b565fcafc36abc47c93ace5979e65fbc402ea95bbc235c6a36b3d
      - Findings: 9880d224de4c1dc3d45b33b78cdb203273abdee2379a7609b171a21065e4a1f2
      - Searches: 485198e8bf97f28b126fb36588c2efe78f6674ece38343fea15f6bdc121b254c, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season-again \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-2-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md`

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-again-kept \
          **Settled Findings:**
            - reviewer-2-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season-again \
          **Lands On:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]` \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** research-taken-up-its-searches-added-after \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide, read at version 1.0.0, handed back holding no Searches part and taken up, its Hand-back part holding no fingerprint of one, and a Searches part of one Search by meaning added after the take-up \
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
      - Read Assessments: 8c0b8bda58043e615846ef27d64154688b69cd2589e97a705d928a98851756ef

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```

  - **Fixture:** review-taken-up-its-reviewers-search-changed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement keeping the finding on the builder's authority; the For of the reviewer's Search changed since the take-up to every place giving the hours the ferry keeps \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-making-no-search-its-builder-adding-one-and-its-rationale-changed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide whose reviewer handed no Searches part back, taken up and settled, a Searches part holding the builder's own Search by meaning each-season-named added after it, and the Rationale of its Finding changed since the take-up \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter is left on the quay. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** each-season-named \
          **For:** every place naming one season alone \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** meaning \
          **Query:** The ferry keeps one set of hours. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: d6abcb124a030a819207797c7e369642db26ccd7497be747687ca1a138e62475

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-settling-the-winter-judgment \
    **Holds:** an adversarial review's report taken up and settled, the place its Cause's step fix changes settling its own Finding and winter-crossing, a finding it does not hold \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter
                    - winter-crossing

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** winter-judgment-adversarial-cause \
    **Holds:** a handed-off judgment's report holding its Settlement alone, one settlement of the finding winter-crossing as an implementation flaw, its Cause cited in the first adversarial review's report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - winter-crossing

          **Verdict:** implementation flaw \
          **Cause:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`
      ```

  - **Fixture:** winter-judgment-post-apply-cause \
    **Holds:** a handed-off judgment's report holding its Settlement alone, one settlement of the finding winter-crossing as an implementation flaw, its Cause cited in the first post-apply review's report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - winter-crossing

          **Verdict:** implementation flaw \
          **Cause:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/post-apply-review/1.md § Causes [Cause: times-by-season]`
      ```

  - **Fixture:** winter-judgment-another-rounds-cause \
    **Holds:** a handed-off judgment's report holding its Settlement alone, one settlement of the finding winter-crossing as an implementation flaw, its Cause cited in the second adversarial review's report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - winter-crossing

          **Verdict:** implementation flaw \
          **Cause:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/2.md § Causes [Cause: times-by-season]`
      ```

  - **Fixture:** winter-judgment-no-cause \
    **Holds:** a handed-off judgment's report holding its Settlement alone, one settlement of the finding winter-crossing as an implementation flaw, naming no Cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - winter-crossing

          **Verdict:** implementation flaw
      ```

  - **Fixture:** winter-judgment-later-no-cause \
    **Holds:** the second handed-off judgment's report holding its Settlement alone, one settlement of the finding winter-crossing as an implementation flaw, naming no Cause \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-2

      ## Settlement

      **Settlements:**
        - **Settlement:** winter-hours \
          **Settled Findings:**
            - winter-crossing

          **Verdict:** implementation flaw
      ```

  - **Fixture:** adversarial-round-before-independent-judgment \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of five entries ending in an adversarial-review and then a handed-off-judgment, each counting one implementation flaw \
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
          **Timestamp:** 2026-11-25T21:41:45Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-11-25T21:42:45Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** post-apply-round-before-independent-judgment \
    **Holds:** the design ferry-times-in-the-guide applying at version 1.0.1, its one step naming the guide and docs/notes.md, its log ending in a post-apply-review and then a handed-off-judgment, each counting one implementation flaw \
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
      **Validated:** 2026-01-01T00:00:00Z sha256:5687f03b9dbabfb5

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
          **What:** `docs/guide.md § The Ferry`; `docs/notes.md` \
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

        - **Entry:** post-apply-review-1 \
          **Timestamp:** 2026-11-25T21:41:45Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0 \
          **Led To:** validating

        - **Entry:** handed-off-judgment-1 \
          **Timestamp:** 2026-11-25T21:42:45Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 1 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** review-holding-misses-for-the-judgments-cause \
    **Holds:** an adversarial review's report taken up and settled, holding a second Cause, night-crossing, of a Decision and a Miss, with no Proposed Change, which no Settlement names \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

        - **Cause:** night-crossing \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-changing-the-guide-for-the-judgment-alone \
    **Holds:** an adversarial review's report holding no Findings and no Settlements, the place its Cause's step fix changes settling winter-crossing, a finding it does not hold \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - winter-crossing

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`
      ```

  - **Fixture:** review-taken-up-and-stamped-approving-its-fix-under-its-goal \
    **Holds:** the first adversarial review's report on the design ferry-times-in-the-guide, taken up and stamped, its Settlement times-by-season-kept holding Fix Authority the user's and User Decision approved under its goal, its Required By the goals \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Validated:** 2026-11-25T21:41:45Z sha256:a72d424c84c6a348 \
      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** approved under its goal \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-approving-its-fix-under-its-goal-required-by-nothing \
    **Holds:** the first adversarial review's report on the design ferry-times-in-the-guide, taken up and stamped, its Settlement times-by-season-kept holding User Decision approved under its goal while its Required By is nothing, naming no goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Validated:** 2026-11-25T21:41:45Z sha256:a72d424c84c6a348 \
      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** nothing \
          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** approved under its goal \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-holding-fix-approved-where-a-goal-requires-it \
    **Holds:** the first adversarial review's report on the design ferry-times-in-the-guide, taken up, its Settlement times-by-season-kept holding Fix Authority the user's and User Decision fix approved while its Required By is the goals, naming the goal guide-says-when-the-ferry-runs \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** fix approved \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-holding-fix-approved-required-by-nothing \
    **Holds:** the first adversarial review's report on the design ferry-times-in-the-guide, taken up, its Settlement times-by-season-kept holding Fix Authority the user's and User Decision fix approved, its Required By nothing \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** nothing \
          **Assessment:** The design's goal asks when the ferry runs, which the one first and one last crossing already say; the season's hours are a visitor's convenience no goal names. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** fix approved \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-approving-its-tertiary-fix-under-its-goal \
    **Holds:** the first adversarial review's report on the design ferry-times-in-the-guide, taken up, its Settlement times-by-season-kept stating Order tertiary and holding Fix Authority the user's and User Decision approved under its goal, its Required By the goals \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 3b1e20819290a948c271ef99ea08901606c8d45df7f80b8bcae3cf952f187cef
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** tertiary \
          **Fix Authority:** the user's \
          **User Decision:** approved under its goal \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-settling-a-design-flaw-as-the-research-confirmed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked a design flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement settling the finding as an implementation flaw on the builder's authority, its Confirmed By naming the design's first research report and holding no Departure Reason \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: b3ba4b39d2ddbab7a434aa50af4006266fddc9b8656df3e6c2872e354ca9a38c
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **Confirmed By:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md` \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-settling-a-design-flaw-unconfirmed \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked a design flaw, the reviewer's one Search by meaning, one Cause revising the design's step, and a Settlement settling the finding as an implementation flaw on the builder's authority, its departure reasoned and holding no Confirmed By \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: b3ba4b39d2ddbab7a434aa50af4006266fddc9b8656df3e6c2872e354ca9a38c
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md`

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **Departure Reason:** The goal already asks for each season's hours, so the step alone falls short of it. \
          **How Settled:** The Objective was revised to give each season's first and last crossing.
      ```

  - **Fixture:** review-taken-up-keeping-a-review-observation \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, its Hand-back part holding the fingerprint of each part its cold agent wrote, read at version 1.0.1: one Finding marked an implementation flaw and one a review observation of the quay cafe's hours, the reviewer's one Search by meaning, one Cause revising the design's step, a Settlement keeping the flaw on the builder's authority, and a Settlement sifting the review observation kept, its Kept As naming the design's observation cafe-hours-stale \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe's hours lie outside the design, and a visitor reading them stale is worth the user's knowing. \
          **Order:** primary \
          **Sift:** kept \
          **Kept As:**
            - cafe-hours-stale

          **How Settled:** Kept in the design's Kept Observations, its triage the user's.
      ```

  - **Fixture:** review-taken-up-passing-the-observation-over \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, holding a flaw and a review observation of the quay cafe's hours, the flaw kept on the builder's authority and the review observation sifted passed over, holding no Kept As and no Fix Authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe posts its own hours at the quay, so the guide's leave no visitor waiting. \
          **Order:** primary \
          **Sift:** passed over \
          **How Settled:** Passed over, written nowhere.
      ```

  - **Fixture:** review-taken-up-sifting-no-observation \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, holding a flaw and a review observation of the quay cafe's hours, the Settlement of the review observation holding no Sift \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe's hours lie outside the design. \
          **Order:** primary \
          **How Settled:** Left with the report.
      ```

  - **Fixture:** review-taken-up-sifting-the-observation-on-an-authority \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, holding a flaw and a review observation of the quay cafe's hours, the Settlement of the review observation holding a Fix Authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe posts its own hours at the quay, so the guide's leave no visitor waiting. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Sift:** passed over \
          **How Settled:** Passed over, written nowhere.
      ```

  - **Fixture:** review-taken-up-keeping-the-observation-as-no-record \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, holding a flaw and a review observation of the quay cafe's hours, the Settlement of the review observation naming in its Kept As the observation cafe-hours-unnoted \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** implementation flaw \
          **Required By:** the goals \
          **Justifying Goals:**
            - guide-says-when-the-ferry-runs

          **Assessment:** The guide says when the ferry runs only where it gives each season's hours. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Cause:** times-by-season \
          **How Settled:** The Objective was revised to give each season's first and last crossing.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe's hours lie outside the design, and a visitor reading them stale is worth the user's knowing. \
          **Order:** primary \
          **Sift:** kept \
          **Kept As:**
            - cafe-hours-unnoted

          **How Settled:** Kept in the design's Kept Observations, its triage the user's.
      ```

  - **Fixture:** review-taken-up-departing-to-an-observation-on-the-builders-authority \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide taken up, holding a flaw and a review observation of the quay cafe's hours, the flaw settled as a review observation on the builder's authority \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.

        - **Finding:** reviewer-1-quay-cafe-hours \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours in a section the design does not touch, and they read as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Searches

      **Records:**
        - **Search:** reviewer-1-winter-hours \
          **For:** every place giving the hours the ferry keeps in winter \
          **Goals:**
            - none

          **Kind:** meaning \
          **Query:** In winter the ferry makes fewer crossings than in summer. \
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Hand-back

      - Title: 995211494468f397e04f1afc8673dc0b73832bdfee063eae0b341f25ef92381e
      - Reading: b3717fe41e62ad79543a93fdbdf93b42650fdb0f7fc56982b7e8eafd7fc54c2f
      - Findings: 4756913d97ce2d9a986a7143067140db5fa17d74787a4572f2a5b723b54d4cdd
      - Searches: f65373ca24a6137d34ca60e8f006d7b17385ff594e8437e93baf4190dffa4068, 14 lines

      ## Causes

      **Records:**
        - **Cause:** times-by-season \
          **Decision:** the times the section gives \
          **Misses:**
            - **Miss:** winter-hours-not-read \
              **Kind:** place not read \
              **Place:** `docs/guide.md § The Ferry` \
              **Reads:**
                - `docs/guide.md § The Ferry`

          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the first and the last crossing of each season. \
              **Places:**
                - **Place:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps [Name: ferry-times-stated]` \
                  **Order:** primary \
                  **Settles:**
                    - reviewer-1-last-crossing-in-winter

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settling Reads:**
        - `docs/guide.md § The Ferry`

      **Settlements:**
        - **Settlement:** times-by-season-kept \
          **Settled Findings:**
            - reviewer-1-last-crossing-in-winter

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The guide's section gives the winter hours already, beyond the design's step. \
          **Order:** primary \
          **Fix Authority:** the builder's \
          **Sift:** passed over \
          **Departure Reason:** The winter hours stand in the section as it is, so the step misses nothing a visitor reads. \
          **How Settled:** Passed over, written nowhere.

        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - reviewer-1-quay-cafe-hours

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe posts its own hours at the quay, so the guide's leave no visitor waiting. \
          **Order:** primary \
          **Sift:** passed over \
          **How Settled:** Passed over, written nowhere.
      ```

  - **Fixture:** post-apply-review-revising-a-step \
    **Holds:** the parts of a post-apply review's report naming what its round changed: one Finding, an implementation flaw, and two Causes, one of them holding a step fix and the other no Proposed Change \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** post-apply-review-1

      ## Findings

      **Records:**
        - **Finding:** last-crossing \
          **Verdict:** implementation flaw

      ## Causes

      **Records:**
        - **Cause:** winter \
          **Proposed Change:**
            - **Kind:** step fix \
              **Decision Rewritten:** The Objective gives the last crossing of each season.

        - **Cause:** fares-unread \
          **Decision:** the fares stay out of the design
      ```

  - **Fixture:** second-adversarial-review-making-a-tactical-fix \
    **Holds:** the parts of a second adversarial review's report naming what its round changed: no Finding, and one Cause holding a tactical fix \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-2

      ## Findings

      **Records:** none

      ## Causes

      **Records:**
        - **Cause:** spelling \
          **Proposed Change:**
            - **Kind:** tactical fix \
              **Fix:** The seasonal rule is correct. Restore the winter time copied as 16:50 to 16:05. Summer stays at 18:00.
      ```

  - **Fixture:** ferry-design-drafted-keeping-the-cafe-hours \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1 with two Kept Observations, one on the cafe's hours with no Triage and one on the fares triaged ignored in the user's words \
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

      ## Kept Observations

      **Records:**
        - **Name:** cafe-hours-stale \
          **Source:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-quay-cafe-hours]` \
          **Description:** The guide's section on the quay cafe gives last summer's hours, and this design changes only the ferry's. \
          **Recommended Triage:** handed on \
          **Recommendation Reason:** It is a change of its own outside the ferry's times, so a follow-up carries it.

        - **Name:** fares-unlisted \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide gives no fare for the crossing. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The ferry's office posts the fares, and the guide never gave them. \
          **Triage:** ignored \
          **User Words:** "Leave the fares out."
      ```

  - **Fixture:** ferry-design-drafted-keeping-observations-under-former-names \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1 with a section Observations of two records, one on the cafe's hours with no Triage and one on the fares triaged ignored, its words in a field User's Words \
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

      ## Observations

      **Records:**
        - **Name:** cafe-hours-stale \
          **Source:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-quay-cafe-hours]` \
          **Description:** The guide's section on the quay cafe gives last summer's hours, and this design changes only the ferry's. \
          **Recommended Triage:** handed on \
          **Recommendation Reason:** It is a change of its own outside the ferry's times, so a follow-up carries it.

        - **Name:** fares-unlisted \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide gives no fare for the crossing. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The ferry's office posts the fares, and the guide never gave them. \
          **Triage:** ignored \
          **User's Words:** "Leave the fares out."
      ```

  - **Fixture:** ferry-design-drafted-keeping-observations-under-former-names-out-of-form \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1 with a section Observations of one record, triaged ignored with no words of the user \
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

      ## Observations

      **Records:**
        - **Name:** fares-unlisted \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide gives no fare for the crossing. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The ferry's office posts the fares, and the guide never gave them. \
          **Triage:** ignored
      ```

  - **Fixture:** ferry-design-drafted-keeping-observations-out-of-form \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1 with four Kept Observations: one holding no Recommendation Reason, one triaged handed on with no Route and no words of the user, one whose Recommended Triage is fixed at once, and one whose Source names the Finding reviewer-1-gulls \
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

      ## Kept Observations

      **Records:**
        - **Name:** cafe-hours-stale \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide's section on the quay cafe gives last summer's hours. \
          **Recommended Triage:** handed on

        - **Name:** fares-unlisted \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide gives no fare for the crossing. \
          **Recommended Triage:** handed on \
          **Recommendation Reason:** The fares are a change of their own. \
          **Triage:** handed on

        - **Name:** quay-renamed \
          **Source:** `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Log Entries [Entry: plan-change-1]` \
          **Description:** The guide still calls the quay by its old name. \
          **Recommended Triage:** fixed at once \
          **Recommendation Reason:** It is one word.

        - **Name:** gull-warning \
          **Source:** `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-gulls]` \
          **Description:** The guide gives no warning of the gulls on the quay. \
          **Recommended Triage:** ignored \
          **Recommendation Reason:** The gulls are no part of a crossing.
      ```

  - **Fixture:** audit-run-noticing-the-cafe-hours \
    **Holds:** the report a specs audit run wrote of the guide, its Review Observations part holding one record in a Finding's form: the quay cafe's hours read as stale \
    **Snippet:**

      ```markdown
      # Audit Report: docs/guide.md

      ## Findings

      none

      ## Review Observations

      **Records:**
        - **Finding:** cafe-hours-stale \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.
      ```

  - **Fixture:** audit-run-noticing-nothing \
    **Holds:** the report a specs audit run wrote of the guide, its Review Observations part holding `none` \
    **Snippet:**

      ```markdown
      # Audit Report: docs/guide.md

      ## Findings

      none

      ## Review Observations

      none
      ```

  - **Fixture:** audit-run-writing-its-observations-as-notes \
    **Holds:** the report a specs audit run wrote of the guide, its observations written as prose under another heading, so it holds no Review Observations part \
    **Snippet:**

      ```markdown
      # Audit Report: docs/guide.md

      ## Findings

      none

      ## Other Notes

      The quay cafe's hours read as last summer's.
      ```

  - **Fixture:** audit-run-writing-its-observations-as-prose \
    **Holds:** the report a specs audit run wrote of the guide, its Review Observations part holding prose, neither `none` nor records \
    **Snippet:**

      ```markdown
      # Audit Report: docs/guide.md

      ## Findings

      none

      ## Review Observations

      The quay cafe's hours read as last summer's.
      ```

  - **Fixture:** audit-triage-holding-the-runs-observation \
    **Holds:** the builder's triage of a specs audit of the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the guide and its audit run's report, one Finding holding the run's review observation cafe-hours-stale under its key, and a Settlement sifting it passed over \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-triaged-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `docs/guide.md`
        - `.ai/tmp/audit-specs/ferry-guide-2026-01-01.md`

      ## Findings

      **Records:**
        - **Finding:** cafe-hours-stale \
          **Verdict:** review observation \
          **Description:** The guide gives the quay cafe's hours as last summer's. \
          **Rationale:** A visitor waiting for the last crossing may find the cafe shut.

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settlements:**
        - **Settlement:** cafe-hours-sifted \
          **Settled Findings:**
            - cafe-hours-stale

          **Verdict:** review observation \
          **Required By:** nothing \
          **Assessment:** The cafe posts its own hours at the quay, so the guide's leave no visitor waiting. \
          **Order:** primary \
          **Sift:** passed over \
          **How Settled:** Passed over, written nowhere.
      ```

  - **Fixture:** audit-run-finding-a-term-and-a-blank-line \
    **Holds:** the report a specs audit run wrote of the guide, holding one finding of a reader on the section The Ferry, one of a script check whose rule names a keyed part, and no review observation \
    **Snippet:**

      ```markdown
      # Audit of the specs

      ## Findings

      - **Terms defined | docs/guide.md § The Ferry.** The section names a quay the glossary does not define.

      ## Script Checks

      - `docs/guide.md:5` docs/rules.md § Rules [Name: blank-lines]: a blank line is missing before the heading

      ### Warnings

      none

      ## Review Observations

      none
      ```

  - **Fixture:** audit-triage-naming-each-finding-of-its-run \
    **Holds:** the builder's triage of a specs audit of the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the guide and its audit run's report, one Finding, not caused, its Audit Findings naming both findings of the run, and a Settlement leaving it as it stands \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-triaged-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `docs/guide.md`
        - `.ai/tmp/audit-specs/ferry-guide-2026-01-01.md`

      ## Findings

      **Records:**
        - **Finding:** guide-unkempt-before-the-change \
          **Verdict:** not caused \
          **Description:** The guide's section on the ferry names an undefined quay and misses a blank line. \
          **Evidence:**
            - **Description:** Both stood before the change. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** The change touched neither. \
          **Audit Findings:**
            - Terms defined | docs/guide.md § The Ferry
            - `docs/guide.md:5` docs/rules.md § Rules [Name: blank-lines]

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settlements:**
        - **Settlement:** guide-left-as-it-stands \
          **Settled Findings:**
            - guide-unkempt-before-the-change

          **Verdict:** not caused \
          **Required By:** nothing \
          **Assessment:** No goal of the design asks for either. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** left as it stands \
          **How Settled:** The user left the guide as it stands.
      ```

  - **Fixture:** audit-triage-naming-a-finding-its-run-lacks \
    **Holds:** the builder's triage of a specs audit of the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the guide and its audit run's report, one Finding, not caused, its Audit Findings naming one finding of the run and one the run does not hold, and a Settlement leaving it as it stands \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-triaged-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `docs/guide.md`
        - `.ai/tmp/audit-specs/ferry-guide-2026-01-01.md`

      ## Findings

      **Records:**
        - **Finding:** guide-unkempt-before-the-change \
          **Verdict:** not caused \
          **Description:** The guide's section on the ferry names an undefined quay and misses a blank line. \
          **Evidence:**
            - **Description:** Both stood before the change. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** The change touched neither. \
          **Audit Findings:**
            - Terms defined | docs/guide.md § The Ferry
            - Terms defined | docs/guide.md § The Lighthouse

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settlements:**
        - **Settlement:** guide-left-as-it-stands \
          **Settled Findings:**
            - guide-unkempt-before-the-change

          **Verdict:** not caused \
          **Required By:** nothing \
          **Assessment:** No goal of the design asks for either. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** left as it stands \
          **How Settled:** The user left the guide as it stands.
      ```

  - **Fixture:** audit-triage-naming-no-finding-of-its-run \
    **Holds:** the builder's triage of a specs audit of the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the guide and its audit run's report, one Finding, not caused, holding no Audit Findings, and a Settlement leaving it as it stands \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-triaged-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `docs/guide.md`
        - `.ai/tmp/audit-specs/ferry-guide-2026-01-01.md`

      ## Findings

      **Records:**
        - **Finding:** guide-unkempt-before-the-change \
          **Verdict:** not caused \
          **Description:** The guide's section on the ferry names an undefined quay and misses a blank line. \
          **Evidence:**
            - **Description:** Both stood before the change. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** The change touched neither. 

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none

      **Settlements:**
        - **Settlement:** guide-left-as-it-stands \
          **Settled Findings:**
            - guide-unkempt-before-the-change

          **Verdict:** not caused \
          **Required By:** nothing \
          **Assessment:** No goal of the design asks for either. \
          **Order:** primary \
          **Fix Authority:** the user's \
          **User Decision:** left as it stands \
          **How Settled:** The user left the guide as it stands.
      ```

  - **Fixture:** audit-triage-naming-no-run \
    **Holds:** the builder's triage of a specs audit of the design ferry-times-in-the-guide, read at version 1.0.1, holding no finding: its Reads the guide alone, naming no report of the audit run it triages \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** audit-triaged-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `docs/guide.md`

      ## Settlement

      **Ending:** its own settling \
      **Earlier Reports:**
        - none
      ```
