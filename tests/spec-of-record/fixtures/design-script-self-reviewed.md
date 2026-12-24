## Test Fixtures

**Records:**
  - **Fixture:** ferry-plan-reading \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: a Goal Judgment and three Frame Judgments, each met, three Builder Checks, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** entered-ferry-review-missing-the-recorded-table \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: a Goal Judgment with no Reason, no Frame Judgments, three Builder Checks, and a Script Output whose Trace obligations name the ferry's Decision Table, with no Traces \
    **Snippet:**

      ````markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Script Output

      ```text
      Trace obligations: {"review":"self-review-1","basis":"before apply","required":[{"place":"docs/guide.md § The Ferry","kind":"Decision Table","paths":[]}]}
      ```

      ## Settlement

      **Earlier Reports:**
        - none
      ````

  - **Fixture:** applied-ferry-review-owing-the-season-table \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: four Builder Checks, one a construct choice naming the ferry section's new decision table, and no judgments, Traces or Script Output \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

        - **Check:** hours-table \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The new decision table distinguishes winter from the other seasons.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** unchanged-proposal-second-review \
    **Holds:** the second self-review's report on the design ferry-times-in-the-guide, read at version 1.0.0: a Goal Judgment and three Frame Judgments, each met, and two Builder Checks, of steers against the user's messages and of linked work \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-2 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-proposal-self-review \
    **Holds:** the first self-review's report on the design ferry-times-in-the-guide, read at version 1.0.0: a Goal Judgment and three Frame Judgments, each met, and three Builder Checks \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.0 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** applied-ferry-review-tracing-the-season-table \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: a Trace of the ferry's table through winter and every other season, an inventory and evidence records of the judgments Scope membership and schedule, four Builder Checks, one a construct choice, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Traces

      **Records:**
        - **Trace:** ferry-season \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** "winter" \
              **Result:** The ferry runs twice a day in winter.

            - **Path:** not("winter") \
              **Result:** The ferry runs hourly in other seasons.

      ## Check Inventory

      ~~~json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"schedule": ["docs/guide.md \u00a7 The Ferry"], "Scope membership": ["docs/guide.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** workflow scope \
          **Required Evidence:** ["docs/guide.md"] \
          **Examined:** ["docs/guide.md"] \
          **Result:** satisfied \
          **Basis:** The selected guide is present.

        - **Judgment:** schedule \
          **Required By:** documentation reading \
          **Required Evidence:** ["docs/guide.md § The Ferry"] \
          **Examined:** ["docs/guide.md § The Ferry"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

        - **Check:** hours-table \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The new decision table distinguishes winter from the other seasons.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** historical-field-in-command-output \
    **Holds:** one line giving a field Weighs Again \
    **Snippet:**

      ```markdown
      **Weighs Again:** the ferry evidence
      ```

  - **Fixture:** old-guide-review-with-disjoint-table-rows \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice saying both of two cited sections contain a Decision Table with no overlapping rows, and its one Trace the ferry's \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** Both sections contain a Decision Table with no overlapping rows.
      ```

  - **Fixture:** old-guide-review-with-independent-row-comment \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice saying in one sentence that both of two cited sections contain a Decision Table and in another that the rows do not overlap, and its one Trace the ferry's \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** Both sections contain a Decision Table. The rows do not overlap.
      ```

  - **Fixture:** old-guide-review-mentioning-another-table \
    **Holds:** the Builder Checks of a self-review with no Traces, its construct choice citing the ferry's section and saying the new Decision Table covers neither that section nor its rules \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The new Decision Table covers neither the cited section nor its rules.
      ```

  - **Fixture:** old-guide-review-quoting-a-multisentence-choice \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice quoting an earlier reviewer's three sentences, the second saying both sections contain a Decision Table, and its one Trace the ferry's \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** The earlier reviewer wrote “Two places changed. Both sections contain a Decision Table. The rows overlap.”
      ```

  - **Fixture:** two-sections-have-tables \
    **Holds:** one sentence saying both sections now have a First decision table \
    **Snippet:**

      ```markdown
      Both sections now have a First decision table.
      ```

  - **Fixture:** self-review-holding-no-check-of-linked-work \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and two Builder Checks, of steers against the user's messages and of the problem's re-evaluation, none of linked work \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** old-guide-review-tracing-both-tables \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice saying both of two cited sections now have a First decision table, and its two Traces of those sections \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

        - **Trace:** lighthouse-hours \
          **Mechanism:** `docs/guide.md § The Lighthouse` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** The two choices each depend on more than one fact. Both now have a First decision table with an explicit result for each combination of facts.
      ```

  - **Fixture:** old-guide-review-missing-one-table \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice saying both of two cited sections now have a First decision table, and its one Trace the ferry's \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** The two choices each depend on more than one fact. Both now have a First decision table with an explicit result for each combination of facts.
      ```

  - **Fixture:** old-guide-review-reading-the-ferry-alone \
    **Holds:** the Traces and Builder Checks of a self-review, its Reads and its one Trace the ferry's alone, its construct choice saying both of two cited sections now have a First decision table \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** The two choices each depend on more than one fact. Both now have a First decision table with an explicit result for each combination of facts.
      ```

  - **Fixture:** old-guide-review-with-an-unassigned-table \
    **Holds:** the Traces and Builder Checks of a self-review, its construct choice citing two sections and saying one of the two places has a decision table, and its one Trace the ferry's \
    **Snippet:**

      ```markdown
      ## Reading

      **Reads:**
        - `docs/guide.md § The Ferry`
        - `docs/guide.md § The Lighthouse`

      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

      ## Builder Checks

      **Records:**
        - **Check:** choices-in-the-guide \
          **Kind:** construct choice \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** One of the two places now has a decision table. The other uses prose.
      ```

  - **Fixture:** guide-review-with-an-owed-ferry-path \
    **Holds:** a line of Trace obligations, on the basis applied, owing the ferry's Decision Table by its two paths, true and false \
    **Snippet:**

      ```text
      Trace obligations: {"review":"self-review-3","basis":"applied","required":[{"place":"docs/guide.md § The Ferry","kind":"Decision Table","paths":["true","false"]}]}
      ```

  - **Fixture:** guide-review-with-an-empty-selection \
    **Holds:** a line of Trace obligations, on the basis applied, owing nothing \
    **Snippet:**

      ```text
      Trace obligations: {"review":"self-review-3","basis":"applied","required":[]}
      ```

  - **Fixture:** guide-review-quoting-another-selection \
    **Holds:** the output of a command, an indented line of it holding the obligations of the ferry's Decision Table with no Trace obligations label \
    **Snippet:**

      ```text
      $ comparison
        + {"review":"self-review-3","basis":"applied","required":[{"place":"docs/guide.md § The Ferry","kind":"Decision Table","paths":["true","false"]}]}
      ```

  - **Fixture:** guide-review-tracing-both-ferry-paths \
    **Holds:** a Traces part of one Trace, of the ferry's section, holding a Result for the path true and one for the path false \
    **Snippet:**

      ```markdown
      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.

            - **Path:** false \
              **Result:** The guide gives the weekend time.
      ```

  - **Fixture:** guide-review-missing-the-weekend-path \
    **Holds:** a Traces part of one Trace, of the ferry's section, holding a Result for the path true alone \
    **Snippet:**

      ```markdown
      ## Traces

      **Records:**
        - **Trace:** ferry-hours \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Paths:**
            - **Path:** true \
              **Result:** The guide gives the weekday time.
      ```

  - **Fixture:** self-review-holding-no-check-of-steers \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and two Builder Checks, of linked work and of the problem's re-evaluation, none of steers against the user's messages \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-holding-no-re-evaluation \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and two Builder Checks, of steers against the user's messages and of linked work, none of the problem's re-evaluation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-re-evaluating-the-ferry-and-the-lighthouse \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and three Builder Checks, of steers against the user's messages, of linked work and of the problem's re-evaluation, its re-evaluation checking the guide's sections The Ferry and The Lighthouse \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`
            - `docs/guide.md § The Lighthouse`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-design-drafted-its-problem-citing-the-lighthouse \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of three entries, its Problem citing the guide's section The Lighthouse beside The Ferry \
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

      The guide tells a visitor how to reach the island, and `docs/guide.md § The Ferry` names the ferry without saying when it runs, though `docs/guide.md § The Lighthouse` gives the keeper's hours.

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
      ```

  - **Fixture:** ferry-design-drafted-self-reviewed \
    **Holds:** the design ferry-times-in-the-guide in progress at version 1.0.1, a log of four entries: entered, goals-agreed, plan-change and self-review-1 \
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

        - **Entry:** self-review-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** second-self-review-holding-no-re-evaluation \
    **Holds:** the second self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and two Builder Checks, of steers against the user's messages and of linked work, none of the problem's re-evaluation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-2 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-design-reassessed-after-a-self-review \
    **Holds:** the design ferry-times-in-the-guide in progress at version 2.0.1, its log holding a self-review at version 1.0.1, then a design-reassessment, a goals-agreed and a plan-change of the second major version, and no self-review after them \
    **Snippet:**

      ```markdown
      # Design Document

      **Name:** ferry-times-in-the-guide \
      **Version:** 2.0.1 \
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

        - **Entry:** self-review-1 \
          **Timestamp:** 2026-01-01T00:00:03Z \
          **Design Version:** 1.0.1 \
          **Model:** a model \
          **Effort:** medium \
          **Design Flaws:** 0 \
          **Implementation Flaws:** 0 \
          **Nits:** 0 \
          **Dropped:** 0

        - **Entry:** design-reassessment-1 \
          **Timestamp:** 2026-01-01T00:00:04Z \
          **Design Version:** 2.0.0 \
          **Cause:** changed foundation: quay-rebuilt finished

        - **Entry:** goals-agreed-2 \
          **Timestamp:** 2026-01-01T00:00:05Z \
          **Design Version:** 2.0.0

        - **Entry:** plan-change-2 \
          **Timestamp:** 2026-01-01T00:00:06Z \
          **Design Version:** 2.0.1

      ## Out of Scope

      Nothing the research found is left out.
      ```

  - **Fixture:** second-self-review-at-the-next-major-version-holding-no-re-evaluation \
    **Holds:** the second self-review's report on the design ferry-times-in-the-guide, read at version 2.0.1: its Reads the design and the guide, and two Builder Checks, of steers against the user's messages and of linked work, none of the problem's re-evaluation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-2 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 2.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-tracing-the-hours \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, a Traces part tracing the mechanism at the guide's section The Ferry, its Outcome that the goals and the frame cover the mechanism, and three Builder Checks, of steers against the user's messages, of linked work and of the problem's re-evaluation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Traces

      **Records:**
        - **Trace:** hours-by-season \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Outcome:** cover the mechanism

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-tracing-the-hours-with-no-outcome \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, a Traces part tracing the mechanism at the guide's section The Ferry and holding no Outcome, and three Builder Checks, of steers against the user's messages, of linked work and of the problem's re-evaluation \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Traces

      **Records:**
        - **Trace:** hours-by-season \
          **Mechanism:** `docs/guide.md § The Ferry`

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-working-the-rounds-case \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and four Builder Checks: of steers against the user's messages, of linked work and of the problem's re-evaluation, and a worked case of the first adversarial review's Cause times-by-season and its Finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

        - **Check:** round-worked \
          **Kind:** worked case \
          **Places Checked:**
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]`

          **Result:** A single last crossing put winter visitors on a cancelled sailing. The guide now gives the first and last sailing for each season. At the winter cutoff the visitor takes the earlier boat, while the summer visitor still sees the later one.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-working-the-rounds-case-reading-no-guide \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design alone, and four Builder Checks: of steers against the user's messages, of linked work and of the problem's re-evaluation, and a worked case of the first adversarial review's Cause times-by-season and its Finding \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

        - **Check:** round-worked \
          **Kind:** worked case \
          **Places Checked:**
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Findings [Finding: reviewer-1-last-crossing-in-winter]`

          **Result:** The seasonal rule already sets winter at 16:05 and summer at 18:00. I corrected the transposed winter time of 16:50. The summer departure stays at 18:00.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-working-the-rounds-cause-alone \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: its Reads the design and the guide, and four Builder Checks: of steers against the user's messages, of linked work and of the problem's re-evaluation, and a worked case of the first adversarial review's Cause times-by-season alone \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

        - **Check:** round-worked \
          **Kind:** worked case \
          **Places Checked:**
            - `.ai/tmp/design-specs/ferry-times-in-the-guide/reports/adversarial-review/1.md § Causes [Cause: times-by-season]`

          **Result:** Moving the last boat to 16:05 all year fixes the winter example but hides the summer sailing at 18:00. A single cutoff still gives the wrong answer for one season.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** self-review-missing-directional-reason \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: a Goal Judgment with no Reason, three Frame Judgments and three Builder Checks \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals \
      **Frame Comparison:** compared with reviewed frame

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met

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

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** entered-ferry-goal-only-review \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: a Goal Judgment with no Reason, no Frame Judgments, a Trace of the ferry's section, three Builder Checks, and a Script Output whose Trace obligations name the ferry's Decision Table \
    **Snippet:**

      ````markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1 \
      **Goal Comparison:** compared with reviewed goals

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Goal Judgments

      **Records:**
        - **Goal:** guide-says-when-the-ferry-runs \
          **Wording:** The guide says when the ferry runs. \
          **Outcome Only:** met \
          **Genuine Change:** met

      ## Traces

      **Records:**
        - **Trace:** hours-by-season \
          **Mechanism:** `docs/guide.md § The Ferry` \
          **Outcome:** cover the mechanism

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Script Output

      ```text
      Trace obligations: {"review":"self-review-1","basis":"before apply","required":[{"place":"docs/guide.md § The Ferry","kind":"Decision Table","paths":[]}]}
      ```

      ## Settlement

      **Earlier Reports:**
        - none
      ````

  - **Fixture:** ferry-guide-review \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: an inventory and an evidence record of the judgment Scope membership over docs/guide.md, three Builder Checks, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Check Inventory

      ~~~json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the files changed in the project \
          **Required Evidence:** ["docs/guide.md"] \
          **Examined:** ["docs/guide.md"] \
          **Result:** satisfied \
          **Basis:** The changed files are the guide.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-guide-review-examining-nothing \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: an inventory and an evidence record of the judgment Scope membership over docs/guide.md, the record's Examined list empty, three Builder Checks, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Check Inventory

      ~~~json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the files changed in the project \
          **Required Evidence:** ["docs/guide.md"] \
          **Examined:** [] \
          **Result:** satisfied \
          **Basis:** The changed files are the guide.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-self-review-report-missing-a-delivery-record \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: an inventory and an evidence record of the judgment Scope membership over docs/guide.md, three Builder Checks, and the Delivery Records of the goal and the step Objective, none of the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Check Inventory

      ~~~json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the files changed in the project \
          **Required Evidence:** ["docs/guide.md"] \
          **Examined:** ["docs/guide.md"] \
          **Result:** satisfied \
          **Basis:** The changed files are the guide.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-guide-and-notes-review \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: an inventory and an evidence record of the judgment Scope membership over docs/guide.md and tests/spec-of-record/fixtures/notes/agents.md, three Builder Checks, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Check Inventory

      ~~~json
      {"scope": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the files changed in the project \
          **Required Evidence:** ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"] \
          **Examined:** ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"] \
          **Result:** satisfied \
          **Basis:** The changed files are the guide and fixture instructions file.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-spring-tides-review \
    **Holds:** a self-review's report on the design ferry-times-in-the-guide, read at version 1.0.1: an inventory and an evidence record of the judgment Scope membership over docs/tides/spring.md, three Builder Checks, and the Delivery Records of the goal, the step Objective and the Frame Outcome \
    **Snippet:**

      ```markdown
      # Check's Report

      **Design:** ferry-times-in-the-guide \
      **Entry:** self-review-1

      ## Reading

      **Design Version:** 1.0.1 \
      **Reads:**
        - `.ai/plans/design-specs/ferry-times-in-the-guide.md`
        - `docs/guide.md`

      ## Check Inventory

      ~~~json
      {"scope": ["docs/tides/spring.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/tides/spring.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the files changed in the project \
          **Required Evidence:** ["docs/tides/spring.md"] \
          **Examined:** ["docs/tides/spring.md"] \
          **Result:** satisfied \
          **Basis:** The changed files are the spring tides file.

      ## Builder Checks

      **Records:**
        - **Check:** steers-read-against-the-messages \
          **Kind:** steers against the user's messages \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md`

          **Result:** The design records no steer, and the user gave none.

        - **Check:** work-handed-on \
          **Kind:** linked work \
          **Places Checked:**
            - `.ai/plans/design-specs/ferry-times-in-the-guide.md § Out of Scope`

          **Result:** The design hands no work on.

        - **Check:** problem-read-against-the-guide \
          **Kind:** problem re-evaluation \
          **Places Checked:**
            - `docs/guide.md § The Ferry`

          **Result:** The section still names the ferry and gives no time.

      ## Delivery Records

      **Records:**
        - **Delivers:** guide-says-when-the-ferry-runs \
          **Kind:** goal \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section gives the ferry's crossing times.

        - **Delivers:** section-gives-the-first-and-last-crossing \
          **Kind:** step Objective \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** The section names the first and the last crossing.

        - **Delivers:** crossing-planned-from-the-guide \
          **Kind:** Frame Outcome \
          **Places:**
            - `docs/guide.md § The Ferry`

          **Account:** A reader plans a crossing from the section alone.

      ## Settlement

      **Earlier Reports:**
        - none
      ```
