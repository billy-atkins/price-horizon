## Test Fixtures

**Records:**
  - **Fixture:** review-handed-back \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-weighing-a-section-the-guide-lacks \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, as review-handed-back holds it but for its reviewer's Weighing Reads, which name the section The Winter Timetable of docs/guide.md, a section the guide does not hold \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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
            - `docs/guide.md § The Winter Timetable`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** goals-all-met \
    **Holds:** an adversarial review of the ferry design where both questions are met for the design’s one goal and there are no findings \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** goals-upheld-failure \
    **Holds:** an adversarial review of the ferry design where one answer names a design flaw upheld on the goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** reviewer-1-last-crossing-in-winter \
          **Genuine Change:** met \
          **Reason:** The wording excludes an alternative that the linked finding evaluates.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** goals-historical-account \
    **Holds:** an adversarial review of the ferry design where the reviewer names an earlier goal through its own account and upholds a flaw on it \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** reviewer's account only \
      **Frame Comparison:** reviewer's account only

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** reviewer-1-last-crossing-in-winter \
          **Genuine Change:** met \
          **Reason:** The wording excludes an alternative that the linked finding evaluates.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** goals-structure \
    **Holds:** an adversarial review of the ferry design where the reviewer stopped at the structure \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Stopped At:** the structure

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
        - **Finding:** objective-specifies-typesetting \
          **Verdict:** implementation flaw \
          **Decision:** The result the ferry step promises. \
          **Affected Step Objectives:**
            - section-gives-the-first-and-last-crossing

          **Description:** The Objective specifies typesetting the section in blue ink. \
          **Evidence:**
            - **Description:** The section can be printed in blue without giving any ferry times. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Design Plan Steps`

          **Rationale:** The Objective prescribes a means and leaves the intended change untested. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective stating the crossing times the visitor can learn from the guide.
      ```

  - **Fixture:** goals-missing \
    **Holds:** an adversarial review of the ferry design where the goal judgments are absent \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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
      ```

  - **Fixture:** goals-repeated \
    **Holds:** an adversarial review of the ferry design where the same goal is judged twice \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** goals-stale \
    **Holds:** an adversarial review of the ferry design where the wording differs from the reviewed goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide names the quay. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A map could identify the departure point while leaving its name out of the text.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** goals-misattributed \
    **Holds:** an adversarial review of the ferry design where the judgment names a different goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-names-the-quay \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** goals-unsubstantiated \
    **Holds:** an adversarial review of the ferry design where the second answer names no finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** reviewer-1-no-change \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** goals-dropped \
    **Holds:** an adversarial review of the ferry design where the answer names a finding the reviewer dropped \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** reviewer-1-last-crossing-in-winter \
          **Genuine Change:** met \
          **Reason:** The wording excludes an alternative that the linked finding evaluates.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** dropped \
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
      ```

  - **Fixture:** goals-different-goal \
    **Holds:** an adversarial review of the ferry design where the finding supports a different goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** reviewer-1-last-crossing-in-winter \
          **Genuine Change:** met \
          **Reason:** The wording excludes an alternative that the linked finding evaluates.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - another-ferry-goal

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.
      ```

  - **Fixture:** goals-structure-with-answers \
    **Holds:** an adversarial review of the ferry design where a stopped review nevertheless gives goal judgments \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Stopped At:** the structure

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met
      ```


  - **Fixture:** goals-unexplained-stop \
    **Holds:** an adversarial review claiming a structural stop with no finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Stopped At:** the structure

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
      ```

  - **Fixture:** goals-before-agreement \
    **Holds:** an adversarial review naming a version from before the agreement of any goals \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** reviewer's account only \
      **Frame Comparison:** reviewer's account only

      ## Reading

      **Design Version:** 0.1.0 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Goal Judgments

      **Records:**
        - **Goal:** earlier-ferry-goal \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** reviewer-1-last-crossing-in-winter \
          **Genuine Change:** met \
          **Reason:** The wording excludes an alternative that the linked finding evaluates.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - earlier-ferry-goal

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.
      ```

  - **Fixture:** goals-future \
    **Holds:** an adversarial review of the ferry design where the review names a later version \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.9 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** research-handed-back \
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0: its Reads the guide's section The Ferry, one Search by meaning naming the design's goal and one Read Assessment of that section, and no part the builder writes \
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

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** review-handed-back-making-no-search \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal, no Searches part, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-titled-for-another-entry \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its title's Entry adversarial-review-7 \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-7 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-titled-for-another-design \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its title's Design another-design \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** another-design \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-holding-no-reading \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; it holds no Reading part \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-its-parts-out-of-order \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its Searches part standing before its Findings part \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-holding-a-part-of-no-form \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; and a last part Afterthoughts \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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

      ## Afterthoughts

      None.
      ```

  - **Fixture:** review-handed-back-its-marked-finding-holding-no-decision \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its Finding holding no Decision \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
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
      ```

  - **Fixture:** review-handed-back-its-verdict-out-of-its-values \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding whose Verdict is a worry naming the design's goal and one Search by meaning, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** a worry \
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
      ```

  - **Fixture:** review-handed-back-holding-the-builders-part \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, followed by the builder's Causes and Settlement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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

  - **Fixture:** review-handed-back-its-finding-naming-a-goal-not-held \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the goal guide-says-what-the-ferry-costs and one Search by meaning, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-what-the-ferry-costs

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
      ```

  - **Fixture:** review-handed-back-its-marked-finding-naming-nothing \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw holding no Affected Goals and citing no rule and one Search by meaning, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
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
      ```

  - **Fixture:** review-handed-back-its-reads-holding-no-citation \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its reviewer's Collecting Reads holding the words the guide in place of a citation of the guide \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - the guide

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** review-handed-back-landing-on-a-change-not-cited \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its Finding's Lands On naming times-by-season, a change no report it cites holds \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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

          **Lands On:** times-by-season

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
      ```

  - **Fixture:** review-handed-back-citing-a-report-no-entry-names \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its Evidence citing a Finding of the design's ninth adversarial review's report \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season, as `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/9.md § Findings [Finding: reviewer-1-another]` found. \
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
      ```

  - **Fixture:** review-handed-back-its-ranking-part-none \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning whose Ranking Part is none and whose Places hold one place, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
          **Ranking Part:** none \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`
      ```

  - **Fixture:** review-handed-back-its-snapshot-no-code \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning whose Snapshot is yesterday, and no part the builder writes \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
          **Snapshot:** yesterday \
          **Places:**
            - `docs/guide.md § The Ferry`
      ```

  - **Fixture:** review-handed-back-a-field-line-unbroken \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; its Finding's Verdict line ending with no backslash before the field after it \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-last-crossing-in-winter \
          **Verdict:** implementation flaw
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
      ```

  - **Fixture:** review-handed-back-no-blank-line-after-a-list \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its Reading, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes; no blank line after its Finding's Affected Goals list, before its Description \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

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
      ```

  - **Fixture:** ferry-and-fares-missing-verdict \
    **Holds:** initial research assigned to the timetable and fare goals with only the timetable verdict \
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
            - passenger-fares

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
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** ferry-and-fares-both-verdicts \
    **Holds:** initial research with a change verdict for times and a verdict of none for fares \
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
            - passenger-fares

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
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand.

            - **Goal:** passenger-fares \
              **Impact:**
                - none

              **Reason:** The ferry section gives no fare.
      ```

  - **Fixture:** ferry-assessment-broader-than-assignment \
    **Holds:** research assigned the ferry section whose verdict names the whole guide \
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
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** initial-ferry-claiming-focused \
    **Holds:** a first research report whose scope is focused research \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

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

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** first-ferry-verdict-with-cause \
    **Holds:** an initial ferry verdict naming steer-999 as its replacement cause \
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

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Assessed Again For:** steer-999
      ```

  - **Fixture:** no-ferry-matches \
    **Holds:** an initial search-only assignment with no places and no Read Assessments \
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
          **Query:** The ferry makes its first crossing in the morning and its last in the evening. \
          **Ranking Part:** none \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none
      ```

  - **Fixture:** ferry-verdict-for-keyed-search-hit \
    **Holds:** a keyed ferry search hit assessed at its containing section for the assigned goal \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry [Name: winter]`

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
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry [Name: winter]`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** keyed-part-as-verdict-area \
    **Holds:** a keyed ferry search hit repeated as the Area of the verdict \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** handed-off-judgment-1

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `docs/guide.md § The Ferry [Name: winter]`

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
          **Ranking Part:** 1 to 20 \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - `docs/guide.md § The Ferry [Name: winter]`

      ## Read Assessments

      **Records:**
        - **Area:** `docs/guide.md § The Ferry [Name: winter]` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand.
      ```

  - **Fixture:** frame-part-missing \
    **Holds:** a full review missing the judgment on its Scope case \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** frame-part-stale \
    **Holds:** a full review judging a former wording of the Approach principle \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** The times can appear anywhere. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** frame-part-unsubstantiated \
    **Holds:** a failed frame judgment with no supporting finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** absent-finding \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** frame-part-repeated \
    **Holds:** a full review with two judgments of the same part \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** frame-only-historical \
    **Holds:** a full review whose goals can be compared and whose earlier frame is known from the reviewer’s account \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** reviewer's account only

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** frame-upheld-failure \
    **Holds:** a failed judgment on the Approach principle that requires exclusive placement \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** The times stand in the section naming the ferry, and nowhere else. \
          **Direction:** reviewer-1-needless-route \
          **Reason:** A trip planner can repeat the same timetable and still give visitors accurate ferry hours. Exclusive placement rules out that solution.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-needless-route \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The principle rules out displaying the same authoritative ferry hours in the guide’s trip planner. \
          **Evidence:**
            - **Description:** The words “and nowhere else” exclude a second display of the same timetable. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Design Frame § Approach [Name: times-stated-where-the-ferry-is-named]`

          **Rationale:** The visitor can find the correct time in either location. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** A principle that leaves the location of the timetable open.
      ```

  - **Fixture:** frame-wrong-finding \
    **Holds:** a failed frame judgment pointing to evidence about another part \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** The times stand in the section naming the ferry, and nowhere else. \
          **Direction:** reviewer-1-needless-route \
          **Reason:** A trip planner can repeat the same timetable and still give visitors accurate ferry hours. Exclusive placement rules out that solution.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-needless-route \
          **Verdict:** design flaw \
          **Decision:** the times the section gives \
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The principle rules out displaying the same authoritative ferry hours in the guide’s trip planner. \
          **Evidence:**
            - **Description:** The words “and nowhere else” exclude a second display of the same timetable. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Design Frame § Scope [Name: another-case]`

          **Rationale:** The visitor can find the correct time in either location. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** A principle that leaves the location of the timetable open.
      ```

  - **Fixture:** frame-former-outcome \
    **Holds:** a full review naming a restrictive outcome that a frame steer has since removed \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** reviewer's account only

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** departure-in-the-ferry-entry \
          **Wording:** A visitor must choose a departure from the ferry entry alone. \
          **Direction:** reviewer-1-entry-only \
          **Reason:** The trip planner can show the same departures as the ferry entry. Either gives the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-entry-only \
          **Verdict:** design flaw \
          **Decision:** where the visitor must choose a departure \
          **Affected Frame Outcomes:**
            - departure-in-the-ferry-entry

          **Description:** The reviewed outcome confines the visitor to a single ferry entry. \
          **Evidence:**
            - **Description:** The earlier outcome required the ferry entry alone. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Design Frame § Frame Outcomes [Name: departure-in-the-ferry-entry]`

          **Rationale:** A visitor can choose a crossing in the guide’s trip planner as well. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An outcome that admits either presentation.
      ```

  - **Fixture:** ferry-proposal-reading \
    **Holds:** an independent reading of the proposal with a judgment on each goal and frame part \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.0 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** crossing-planned-from-the-guide \
          **Wording:** A visitor can choose an available crossing using the guide alone. \
          **Direction:** met \
          **Reason:** A seasonal timetable and a departure selector can each give the visitor enough information to choose a crossing.
      ```

  - **Fixture:** ferry-proposal-missing-outcome \
    **Holds:** an independent reading of the proposal ending after its principle \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.0 \
      **Reviewer Readings:**
        - **Reviewer:** reviewer-1 \
          **Collecting Reads:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
            - `docs/guide.md`

          **Earlier Reports:**
            - none

          **Weighing Reads:**
            - `docs/guide.md § The Ferry`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.
      ```

  - **Fixture:** frame-former-outcome-unrelated \
    **Holds:** a historical review whose finding names a different removed outcome from its judgment and evidence \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** reviewer's account only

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** departure-in-the-ferry-entry \
          **Wording:** A visitor must choose a departure from the ferry entry alone. \
          **Direction:** reviewer-1-entry-only \
          **Reason:** The trip planner can show the same departures as the ferry entry. Either gives the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-entry-only \
          **Verdict:** design flaw \
          **Decision:** where the visitor must choose a departure \
          **Affected Frame Outcomes:**
            - an-unrelated-outcome

          **Description:** The reviewed outcome confines the visitor to a single ferry entry. \
          **Evidence:**
            - **Description:** The earlier outcome required the ferry entry alone. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Design Frame § Frame Outcomes [Name: departure-in-the-ferry-entry]`

          **Rationale:** A visitor can choose a crossing in the guide’s trip planner as well. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An outcome that admits either presentation.
      ```

  - **Fixture:** frame-former-outcome-current-only \
    **Holds:** a historical review whose finding names the current outcome in place of the one its reviewer read \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** reviewer's account only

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

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

      ## Frame Judgments

      **Records:**
        - **Part:** visitor-planning-a-crossing \
          **Wording:** A visitor uses the guide to plan a crossing. \
          **Direction:** met \
          **Reason:** A visitor reading on either shore can plan an outward or a return crossing.

        - **Part:** times-stated-where-the-ferry-is-named \
          **Wording:** A visitor can find the current ferry times in the guide. \
          **Direction:** met \
          **Reason:** The same hours can appear in the ferry entry, in the guide’s trip planner, or in both places.

        - **Part:** departure-in-the-ferry-entry \
          **Wording:** A visitor must choose a departure from the ferry entry alone. \
          **Direction:** reviewer-1-entry-only \
          **Reason:** The trip planner can show the same departures as the ferry entry. Either gives the visitor enough information to choose a crossing.

      ## Findings

      **Records:**
        - **Finding:** reviewer-1-entry-only \
          **Verdict:** design flaw \
          **Decision:** where the visitor must choose a departure \
          **Affected Frame Outcomes:**
            - crossing-planned-from-the-guide

          **Description:** The reviewed outcome confines the visitor to a single ferry entry. \
          **Evidence:**
            - **Description:** The earlier outcome required the ferry entry alone. \
              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Design Frame § Frame Outcomes [Name: departure-in-the-ferry-entry]`

          **Rationale:** A visitor can choose a crossing in the guide’s trip planner as well. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An outcome that admits either presentation.
      ```
