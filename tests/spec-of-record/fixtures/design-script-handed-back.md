## Test Fixtures

**Records:**
  - **Fixture:** review-handed-back \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1: its Reading, a Goal Judgment, three Frame Judgments, one Finding marked an implementation flaw naming the design's goal and one Search by meaning, and no part the builder writes \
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

  - **Fixture:** review-handed-back-quoting-the-guide \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its one Finding quoting a sentence of the guide's section The Ferry and a run of words of the design's section The Problem, each beside the place holding it \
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
              **Quoted Words:**
                - "The ferry leaves from the north quay."

              **Places:**
                - `docs/guide.md § The Ferry`

            - **Description:** The design's problem names no season either. \
              **Quoted Words:**
                - "names the ferry without saying when it runs"

              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Problem`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.
      ```

  - **Fixture:** review-handed-back-reading-a-first-version \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 0.1.0, its one Finding quoting a sentence of the guide and a run of words of the design's section The Problem \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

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
              **Quoted Words:**
                - "The ferry leaves from the north quay."

              **Places:**
                - `docs/guide.md § The Ferry`

            - **Description:** The design's problem names no season either. \
              **Quoted Words:**
                - "names the ferry without saying when it runs"

              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Problem`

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

  - **Fixture:** review-handed-back-quoting-beside-a-directory-and-its-file \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding quoting a sentence of the guide beside two places, the directory holding the guide and the guide itself \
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
              **Quoted Words:**
                - "The ferry leaves from the north quay."

              **Places:**
                - `docs/`
                - `docs/guide.md`

            - **Description:** The design's problem names no season either. \
              **Quoted Words:**
                - "names the ferry without saying when it runs"

              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Problem`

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

  - **Fixture:** review-handed-back-quoting-beside-a-directory \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding quoting a sentence of the guide beside the directory holding the guide alone \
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
              **Quoted Words:**
                - "The ferry leaves from the north quay."

              **Places:**
                - `docs/`

            - **Description:** The design's problem names no season either. \
              **Quoted Words:**
                - "names the ferry without saying when it runs"

              **Places:**
                - `.ai/plans/design-specs/ferry-times-in-the-guide.md § The Problem`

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

  - **Fixture:** review-handed-back-quoting-words-its-place-lacks \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.1, its one Finding quoting, beside the guide's section The Ferry alone, a sentence naming a south quay, words of the guide's section The Lighthouse and words outside quotation marks \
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
              **Quoted Words:**
                - "The ferry leaves from the south quay."
                - "The lighthouse stands at the western point"
                - The ferry leaves

              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make. \
          **Possible Fix:**
            - **Kind:** step fix \
              **Delivers:** An Objective giving the first and the last crossing of each season.
      ```

  - **Fixture:** review-handed-back-leaving-out-its-design-version \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its Reading giving no Design Version \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** adversarial-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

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

  - **Fixture:** review-handed-back-weighing-a-section-the-guide-lacks \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its reviewer's Weighing Reads naming the section The Winter Timetable of docs/guide.md \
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
      ```

  - **Fixture:** goals-all-met \
    **Holds:** an adversarial review of the ferry design where both questions are met for the design's one goal and there are no findings \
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
    **Holds:** an adversarial review of the ferry design whose judgment of the design's one goal names under Outcome Only its Finding, a design flaw of that goal \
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
    **Holds:** an adversarial review of the ferry design whose comparisons of goals and frame are the reviewer's account only, its Goal Judgment naming under Outcome Only its Finding, a design flaw of that goal \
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
    **Holds:** an adversarial review of the ferry design stopped at the structure, with one Finding, an implementation flaw of a step Objective that specifies typesetting, and no judgments \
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
    **Holds:** an adversarial review of the ferry design holding a Frame Judgment of each part and no Goal Judgments \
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
    **Holds:** an adversarial review of the ferry design whose Goal Judgment gives the goal guide-says-when-the-ferry-runs the Wording `The guide names the quay.` \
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
    **Holds:** an adversarial review of the ferry design whose one Goal Judgment names the goal guide-names-the-quay \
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
    **Holds:** an adversarial review of the ferry design whose Goal Judgment names under Genuine Change a finding reviewer-1-no-change, which the report does not hold \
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
    **Holds:** an adversarial review of the ferry design whose Goal Judgment names under Outcome Only its one Finding, whose Verdict is dropped \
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
          **Affected Goals:**
            - guide-says-when-the-ferry-runs

          **Description:** The step's Objective gives one first and one last crossing, and the ferry keeps other hours in winter. \
          **Evidence:**
            - **Description:** The section names one quay and no season. \
              **Places:**
                - `docs/guide.md § The Ferry`

          **Rationale:** A visitor in winter plans a crossing the ferry does not make.
      ```

  - **Fixture:** goals-different-goal \
    **Holds:** an adversarial review of the ferry design whose Goal Judgment names under Outcome Only its one Finding, whose Affected Goals name another-ferry-goal \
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
    **Holds:** an adversarial review of the ferry design stopped at the structure, holding a Goal Judgment and the marked Finding explaining the stop \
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
          **Genuine Change:** met \
          **Reason:** A timetable or a sentence giving the operating hours would both tell the visitor when the ferry runs.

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

  - **Fixture:** goals-unexplained-stop \
    **Holds:** an adversarial review of the ferry design stopped at the structure, holding its Reading alone \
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
    **Holds:** an adversarial review of the ferry design read at version 0.1.0, its one Goal Judgment, answered met, naming the goal earlier-ferry-goal \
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

  - **Fixture:** goals-future \
    **Holds:** an adversarial review of the ferry design read at version 1.0.9 \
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
    **Holds:** a handed-off judgment's report of research for the design ferry-times-in-the-guide as its cold agent hands it back, read at version 1.0.0: its Reads the guide's section The Ferry, one Search by terms naming the design's goal and one Read Assessment of that section, and no part the builder writes \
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
        - **Search:** ferry-quay-by-terms \
          **For:** the quay the ferry leaves from \
          **Goals:**
            - guide-says-when-the-ferry-runs

          **Kind:** terms \
          **Query:** north quay \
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

  - **Fixture:** review-handed-back-making-no-search \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding marked an implementation flaw naming the design's goal, and no Searches part \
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
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its title's Entry adversarial-review-7 \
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
      ```

  - **Fixture:** review-handed-back-titled-for-another-design \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its title's Design another-design \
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
      ```

  - **Fixture:** review-handed-back-holding-no-reading \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, holding no Reading part \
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
      ```

  - **Fixture:** review-handed-back-its-parts-out-of-order \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its Searches part standing before its Findings part \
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
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its last part one named Afterthoughts \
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

      ## Afterthoughts

      None.
      ```

  - **Fixture:** review-handed-back-its-marked-finding-holding-no-decision \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding marked an implementation flaw and holding no Decision \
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
      ```

  - **Fixture:** review-handed-back-its-verdict-out-of-its-values \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding's Verdict `a worry` \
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
      ```

  - **Fixture:** review-handed-back-holding-the-builders-part \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, followed by the builder's Causes and Settlement \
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
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding marked an implementation flaw and naming the goal guide-says-what-the-ferry-costs, which its Goal Judgments do not name \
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
      ```

  - **Fixture:** review-handed-back-its-marked-finding-naming-nothing \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Finding marked an implementation flaw, holding no Affected Goals and citing no rule \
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
      ```

  - **Fixture:** review-handed-back-its-reads-holding-no-citation \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its reviewer's Collecting Reads holding the words the guide in place of a citation of the guide \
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
      ```

  - **Fixture:** review-handed-back-landing-on-a-change-not-cited \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its Finding's Lands On naming a change times-by-season, no report cited in the Finding \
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
      ```

  - **Fixture:** review-handed-back-citing-a-report-no-entry-names \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its Evidence citing a Finding of the design's ninth adversarial review's report \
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
      ```

  - **Fixture:** review-handed-back-its-ranking-part-none \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Search by meaning, whose Ranking Part is none and whose Places hold one place \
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
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its one Search by meaning, whose Snapshot is yesterday \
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
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, its Finding's Verdict line ending with no backslash before the field after it \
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
      ```

  - **Fixture:** review-handed-back-no-blank-line-after-a-list \
    **Holds:** an adversarial review's report on the design ferry-times-in-the-guide as its cold agent hands it back, no blank line after its Finding's Affected Goals list, before its Description \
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

  - **Fixture:** ferry-and-fares-missing-verdict \
    **Holds:** a report of an initial sweep assigned the section The Ferry for the goals of the timetable and the fares, its Read Assessment giving a verdict for the timetable alone \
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

  - **Fixture:** ferry-and-fares-both-verdicts \
    **Holds:** a report of an initial sweep assigned the section The Ferry for the goals of the timetable and the fares, holding one Search by meaning, for the timetable, and a Read Assessment giving the timetable an Impact of changes and the fares one of none \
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

            - **Goal:** passenger-fares \
              **Impact:**
                - none

              **Reason:** The ferry section gives no fare. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** ferry-assessment-broader-than-assignment \
    **Holds:** a report of an initial sweep assigned the section The Ferry, its Read Assessment's Area the whole of docs/guide.md \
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
        - **Area:** `docs/guide.md` \
          **Verdicts:**
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** initial-ferry-claiming-focused \
    **Holds:** the report of a first handed-off judgment, assigned the section The Ferry, its Research Scope focused research \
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

  - **Fixture:** first-ferry-verdict-with-cause \
    **Holds:** a report of an initial sweep of the section The Ferry, its one verdict's Assessed Again For naming steer-999 \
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
            - **Goal:** guide-says-when-the-ferry-runs \
              **Impact:**
                - changes

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none \
              **Assessed Again For:** steer-999
      ```

  - **Fixture:** no-ferry-matches \
    **Holds:** a report of an initial sweep with no Assignments, one Search giving no Places, and no Read Assessments \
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
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** none \
          **Snapshot:** 0123456789abcdef \
          **Places:**
            - none
      ```

  - **Fixture:** ferry-verdict-for-keyed-search-hit \
    **Holds:** a report of an initial sweep with no Assignments, its Search giving the place `docs/guide.md § The Ferry [Name: winter]` and its Read Assessment's Area the section The Ferry \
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
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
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

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** keyed-part-as-verdict-area \
    **Holds:** a report of an initial sweep with no Assignments, its Search giving the place `docs/guide.md § The Ferry [Name: winter]` and its Read Assessment's Area that keyed part \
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
          **Requested Window:** start 1 count 20 \
          **Ranking Part:** 1 to 1 \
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

              **Reason:** The section names the ferry and is where its times are to stand. \
              **Context:** none \
              **Search Evidence:** none
      ```

  - **Fixture:** frame-part-missing \
    **Holds:** an adversarial review of the ferry design with its one goal met, its Frame Judgments naming the Approach principle and the Frame Outcome and not the Scope case \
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
    **Holds:** an adversarial review of the ferry design with its one goal met, its Frame Judgment of the Approach principle giving the Wording `The times can appear anywhere.` \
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
    **Holds:** an adversarial review of the ferry design with its one goal met, its Frame Judgment of the Scope case naming under Direction a finding absent-finding, which the report does not hold \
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
    **Holds:** an adversarial review of the ferry design with its one goal met, its Frame Judgments judging the Scope case twice, in the same words, and each other part once \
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

  - **Fixture:** frame-only-historical \
    **Holds:** an adversarial review of the ferry design with its one goal met, its Goal Comparison made with the reviewed goals and its Frame Comparison the reviewer's account only \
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
    **Holds:** an adversarial review of the ferry design whose Frame Judgment of the Approach principle, worded as the times standing in one section and nowhere else, names under Direction its Finding, a design flaw whose Evidence cites that principle \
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
    **Holds:** an adversarial review of the ferry design whose Frame Judgment of the Approach principle names under Direction its Finding, whose Evidence cites a Scope case another-case \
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
    **Holds:** an adversarial review of the ferry design whose Frame Comparison is the reviewer's account only, its Frame Judgment, its Finding and that Finding's Evidence naming the outcome departure-in-the-ferry-entry \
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
    **Holds:** an adversarial review of the ferry design read at version 1.0.0, its judgments of the one goal and of each of the three frame parts met \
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
    **Holds:** an adversarial review of the ferry design read at version 1.0.0, its Frame Judgments naming the Scope case and the Approach principle and not the Frame Outcome \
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
    **Holds:** an adversarial review of the ferry design whose Frame Comparison is the reviewer's account only, its Frame Judgment and its Finding's Evidence naming the outcome departure-in-the-ferry-entry, and that Finding's Affected Frame Outcomes naming an-unrelated-outcome \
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
    **Holds:** an adversarial review of the ferry design whose Frame Comparison is the reviewer's account only, its Frame Judgment and its Finding's Evidence naming the outcome departure-in-the-ferry-entry, and that Finding's Affected Frame Outcomes naming crossing-planned-from-the-guide \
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

  - **Fixture:** ferry-comparison-after-bench \
    **Holds:** a comparison of the timetable question after a bench appears, retaining the earlier answer \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```

  - **Fixture:** ferry-comparison-after-noon \
    **Holds:** a comparison of the timetable question after a time appears, calling for a reading of the hour and the days \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-noon \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

            - **Question:** sailing-days \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the days of service?

          **Reason:** The earlier judgment relied on the absence of a time. The added words give a daily departure.
      ```

  - **Fixture:** ferry-comparison-after-interruption \
    **Holds:** the interrupted timetable reading after service changes to weekdays with the prior hour answer retained and the days of service still unanswered \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** weekday-times \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** weekday-noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

            - **Question:** sailing-days \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the days of service?

          **Interrupted Questions:**
            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, departure-hour \
              **Current:**
                - departure-hour

              **Retained:** handed-off-judgment-3, departure-hour \
              **Reason:** The change from every day to weekdays leaves the hour at noon. The earlier answer relies only on the stated hour.

            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, sailing-days \
              **Current:**
                - sailing-days

              **Retained:** none \
              **Reason:** The days were unanswered. The current claim concerns weekdays.

          **Reason:** The last complete answer found no timetable. The guide now gives a weekday departure at noon.
      ```

  - **Fixture:** ferry-comparison-after-removal \
    **Holds:** a comparison retiring the question about a section that was removed \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-removed \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** ferry-section-removed \
          **Result:** no reading \
          **Reason:** The section and its claims were removed. No question about its timetable remains.
      ```

  - **Fixture:** ferry-interruption-after-loss \
    **Holds:** a missing earlier source, a retired timetable question and an hour needing a fresh answer \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** weekday-times \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** weekday-noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

          **Interrupted Questions:**
            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, departure-hour \
              **Current:**
                - departure-hour

              **Retained:** none \
              **Reason:** The earlier grounds are unavailable. Verify the hour from the current timetable.

            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, sailing-days \
              **Current:**
                - none

              **Retained:** none \
              **Reason:** The new question asks solely about departure time. The earlier question about days falls away.

          **Reason:** Only the current departure hour still calls for an answer.
      ```

  - **Fixture:** ferry-comparison-wrong-goal \
    **Holds:** the bench comparison with a foreign Goal and the other assignment fields intact \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** wrong-guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```

  - **Fixture:** ferry-comparison-wrong-source \
    **Holds:** the bench comparison with a foreign Source and the other assignment fields intact \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** wrong-handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```

  - **Fixture:** ferry-comparison-wrong-change \
    **Holds:** the bench comparison with a foreign Change and the other assignment fields intact \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** wrong-bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```

  - **Fixture:** ferry-comparison-wrong-comparison \
    **Holds:** the bench comparison with a foreign Comparison and the other assignment fields intact \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** wrong-ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```

  - **Fixture:** ferry-interruption-wrong-current \
    **Holds:** the weekday comparison with a foreign Current reference on the interrupted return \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** weekday-times \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** weekday-noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

            - **Question:** sailing-days \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the days of service?

          **Interrupted Questions:**
            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, departure-hour \
              **Current:**
                - yesterday

              **Retained:** handed-off-judgment-3, departure-hour \
              **Reason:** The change from every day to weekdays leaves the hour at noon. The earlier answer relies only on the stated hour.

            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, sailing-days \
              **Current:**
                - sailing-days

              **Retained:** none \
              **Reason:** The days were unanswered. The current claim concerns weekdays.

          **Reason:** The last complete answer found no timetable. The guide now gives a weekday departure at noon.
      ```

  - **Fixture:** ferry-interruption-wrong-earlier \
    **Holds:** a weekday comparison with a foreign Earlier entry for the returned departure hour and the original Earlier entry for the unanswered sailing days \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** weekday-times \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** weekday-noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

            - **Question:** sailing-days \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the days of service?

          **Interrupted Questions:**
            - **Earlier:** wrong-off-judgment-2, ferry-times-after-noon, departure-hour \
              **Current:**
                - departure-hour

              **Retained:** handed-off-judgment-3, departure-hour \
              **Reason:** The change from every day to weekdays leaves the hour at noon. The earlier answer relies only on the stated hour.

            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, sailing-days \
              **Current:**
                - sailing-days

              **Retained:** none \
              **Reason:** The days were unanswered. The current claim concerns weekdays.

          **Reason:** The last complete answer found no timetable. The guide now gives a weekday departure at noon.
      ```

  - **Fixture:** ferry-interruption-wrong-retained \
    **Holds:** the weekday comparison with a foreign Retained reference on the interrupted return \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** weekday-times \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** weekday-noon-at-north-quay \
          **Result:** reread \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

            - **Question:** sailing-days \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the days of service?

          **Interrupted Questions:**
            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, departure-hour \
              **Current:**
                - departure-hour

              **Retained:** wrong-off-judgment-3, departure-hour \
              **Reason:** The change from every day to weekdays leaves the hour at noon. The earlier answer relies only on the stated hour.

            - **Earlier:** handed-off-judgment-2, ferry-times-after-noon, sailing-days \
              **Current:**
                - sailing-days

              **Retained:** none \
              **Reason:** The days were unanswered. The current claim concerns weekdays.

          **Reason:** The last complete answer found no timetable. The guide now gives a weekday departure at noon.
      ```

  - **Fixture:** ferry-discovery-no-reading \
    **Holds:** a discovery at the covered ferry section with no new claim after adding a bench \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** no reading \
          **Reason:** The earlier reading already covers the timetable. No additional question arises.
      ```

  - **Fixture:** ferry-discovery-first-hour \
    **Holds:** a discovery at the covered ferry section calling for its first reading of the hour alone \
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

          **Comparison Only:**
            - guide-says-when-the-ferry-runs

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-noon \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** noon-at-north-quay \
          **Result:** first reading \
          **Questions:**
            - **Question:** departure-hour \
              **Place:** `docs/guide.md § The Ferry` \
              **Claim:** Does the guide give the hour of departure?

          **Reason:** The departure hour is a new claim.
      ```

  - **Fixture:** ferry-comparison-full-assignment \
    **Holds:** a comparison returning stands for a goal assigned a full reading \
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

      ## Change Comparisons

      **Records:**
        - **Comparison:** ferry-times-after-bench \
          **Goal:** guide-says-when-the-ferry-runs \
          **Area:** `docs/guide.md § The Ferry` \
          **Source:** handed-off-judgment-1, The Ferry, guide-says-when-the-ferry-runs \
          **Change:** bench-at-north-quay \
          **Result:** stands \
          **Reason:** The added bench says nothing about crossing times. The guide still lacks a timetable in the ferry section.
      ```
