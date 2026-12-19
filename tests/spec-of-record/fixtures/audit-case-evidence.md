## Test Fixtures

**Records:**
  - **Fixture:** ferry-report-complete \
    **Holds:** a report with the assigned schedule comparison and its passing trial \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-conflicting-examined \
    **Holds:** a saved schedule judgment declaring both empty and complete examined lists \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** [] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-reworded \
    **Holds:** a complete schedule evidence record whose explanation names the compared units \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** I compared ferry and guide under compare schedules and found the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-prose-only \
    **Holds:** a schedule judgment with its assigned identifiers in Basis and its required Examined field absent \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** I compared ferry and guide under compare schedules and found the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-assignment-complete \
    **Holds:** an assignment with the documentation scope, the schedule comparison and the ferry case \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": ["ferry-time"], "Scope membership": []}}
      ```

  - **Fixture:** ferry-assignment-recording-skills-alone \
    **Holds:** an assignment with the skills scope alone, the schedule comparison and the ferry case \
    **Snippet:**

      ```json
      {"scope": ["skills"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": ["ferry-time"], "Scope membership": []}}
      ```

  - **Fixture:** ferry-assignment-recording-core-canon-and-documentation \
    **Holds:** an assignment with the core-canon and documentation scopes, the schedule comparison and the ferry case \
    **Snippet:**

      ```json
      {"scope": ["core-canon", "documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": ["ferry-time"], "Scope membership": []}}
      ```

  - **Fixture:** ferry-trial-complete \
    **Holds:** a trial with a passing ferry trial on the report revision \
    **Snippet:**

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "basis": "The two ferry times agree."}}}
      ```

  - **Fixture:** ferry-report-partial \
    **Holds:** a report with a schedule examination listing the ferry alone \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-omit-both \
    **Holds:** a report with a schedule inventory and examination both omitting the timetable comparison \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide"] \
          **Examined:** ["ferry","guide"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-added-unit \
    **Holds:** a report with a pier in the report’s inventory and records beyond the assigned schedule \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules","pier"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules","pier"] \
          **Examined:** ["ferry","guide","compare schedules","pier"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-repeated-unit \
    **Holds:** a report with the guide appearing twice in the schedule reading \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules","guide"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules","guide"] \
          **Examined:** ["ferry","guide","compare schedules","guide"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-assignment-foreign-eval \
    **Holds:** an assignment with the ferry trial associated with scope membership as well as the schedule \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": ["ferry-time"], "Scope membership": ["ferry-time"]}}
      ```

  - **Fixture:** ferry-assignment-undeclared-case \
    **Holds:** an assignment with a second trial identity assigned to scope membership \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": ["ferry-time"], "Scope membership": ["another-ferry"]}}
      ```

  - **Fixture:** ferry-report-failed-unreported \
    **Holds:** a report with a failed ferry trial beside a satisfied schedule judgment \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "failed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-trial-failed-unreported \
    **Holds:** a trial with a failed ferry trial whose timetables disagree \
    **Snippet:**

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "failed", "basis": "The ferry times disagree."}}}
      ```

  - **Fixture:** ferry-report-failed-reported \
    **Holds:** a report with a failed ferry trial beside a schedule finding \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** finding \
          **Basis:** The graded trial found different crossing times.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "failed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-trial-blank-grade \
    **Holds:** a trial with a grade whose basis contains only spaces \
    **Snippet:**

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "basis": "  "}}}
      ```

  - **Fixture:** ferry-report-duplicate-case-key \
    **Holds:** a report with two cases keys in the result object \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {}, "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-omit-eval \
    **Holds:** a report with a schedule with no assigned or reported ferry case \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {}}
      ```
      ````

  - **Fixture:** ferry-assignment-omit-eval \
    **Holds:** an assignment with no ferry case assigned to the schedule check \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}, "cases": {"schedule": [], "Scope membership": []}}
      ```

  - **Fixture:** ferry-report-skipped \
    **Holds:** a report with a ferry case with skipped status \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "skipped", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** ferry-report-missing-results \
    **Holds:** a report with the two reading judgments without a Case Results section \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide","compare schedules"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.
      ````

  - **Fixture:** ferry-report-comparison \
    **Holds:** a report with a schedule examination listing the ferry and guide alone \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope": ["documentation"], "revision": "REVISION", "judgments": {"schedule": ["ferry", "guide", "compare schedules"], "Scope membership": ["docs/guide.md"]}}
      ```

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
          **Required Evidence:** ["ferry","guide","compare schedules"] \
          **Examined:** ["ferry","guide"] \
          **Result:** satisfied \
          **Basis:** Both timetables give the same crossing time.

      ## Case Results

      ```json
      {"revision": "REVISION", "cases": {"ferry-time": {"status": "passed", "evidence": "ferry.trial.json"}}}
      ```
      ````

  - **Fixture:** quay-assignment-pytest \
    **Holds:** an assignment of the quay case to the schedule on the pytest revision \
    **Snippet:**

      ```json
      {"revision": "pytest", "judgments": {"schedule": ["guide"]}, "cases": {"schedule": ["scripts.guide.test_guide::test_the_quay_is_named"]}}
      ```

  - **Fixture:** quay-results-pytest-xml \
    **Holds:** a completed quay case on the pytest revision naming the XML receipt \
    **Snippet:**

      ````markdown
      ## Case Results

      ```json
      {"revision": "pytest", "cases": {"scripts.guide.test_guide::test_the_quay_is_named": {"status": "passed", "evidence": "run.xml"}}}
      ```
      ````

  - **Fixture:** quay-results-pytest-json \
    **Holds:** a completed quay case on the pytest revision naming the JSON receipt \
    **Snippet:**

      ````markdown
      ## Case Results

      ```json
      {"revision": "pytest", "cases": {"scripts.guide.test_guide::test_the_quay_is_named": {"status": "passed", "evidence": "run.json"}}}
      ```
      ````

  - **Fixture:** quay-assignment-next \
    **Holds:** an assignment of the quay case to the schedule on the next revision \
    **Snippet:**

      ```json
      {"revision": "next", "judgments": {"schedule": ["guide"]}, "cases": {"schedule": ["scripts.guide.test_guide::test_the_quay_is_named"]}}
      ```

  - **Fixture:** quay-results-next-xml \
    **Holds:** a completed quay case on the next revision naming the XML receipt \
    **Snippet:**

      ````markdown
      ## Case Results

      ```json
      {"revision": "next", "cases": {"scripts.guide.test_guide::test_the_quay_is_named": {"status": "passed", "evidence": "run.xml"}}}
      ```
      ````

  - **Fixture:** quay-passing-grade \
    **Holds:** a grade recording the named quay with its basis on the pytest revision \
    **Snippet:**

      ```json
      {"revision": "pytest", "cases": {"scripts.guide.test_guide::test_the_quay_is_named": {"status": "passed", "basis": "The quay is named."}}}
      ```

  - **Fixture:** ferry-empty-schedule-reading \
    **Holds:** a schedule judgment with empty inventory and examination lists \
    **Snippet:**

      ````markdown
      # Ferry audit

      ## Check Inventory

      ```json
      {"scope":["documentation"],"revision":"REVISION","judgments":{"schedule":[]}}
      ```

      ## Check Evidence Records

      **Records:**
        - **Judgment:** schedule \
          **Required By:** documentation reading \
          **Required Evidence:** [] \
          **Examined:** [] \
          **Result:** satisfied \
          **Basis:** The selected scope contains no timetable.
      ````

  - **Fixture:** crossing-classes-with-the-same-method-name \
    **Holds:** two test classes whose identically named methods cite different ferry checks \
    **Snippet:**

      ```python
      class TestArrival:
          # @canon-spec specs/methodology/ferry.md § Script Checks [Name: arrival-time]
          def test_time(self):
              pass


      class TestDeparture:
          # @canon-spec specs/methodology/ferry.md § Script Checks [Name: departure-time]
          def test_time(self):
              pass
      ```

  - **Fixture:** ferry-case-reporting-one-of-two-cited-checks \
    **Holds:** a collected ferry case with two cited checks and a reporting marker naming the arrival check and its action \
    **Snippet:**

      ```json
      [{
        "test": "scripts/ferry/test_times.py::test_time[arrival]",
        "file": "tests/spec-of-record/scripts/ferry/test_times.py",
        "script_checks": ["arrival-time", "departure-time"],
        "actions": ["--check-time"],
        "ways": {"reports": ["arrival-time", "--check-time"]},
        "reads": []
      }]
      ```

  - **Fixture:** ferry-reading-catalog \
    **Holds:** a project's specification reading table requiring its placement check for canon files \
    **Snippet:**

      ```markdown
      ## Semantic Check Methods

      ### Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Placement | `canon-specs` | Ferry placement rules |
      ```

  - **Fixture:** ferry-fares-guide \
    **Holds:** a guide holding a logic construct, a decision table of fares, and a collection of entries, a keyed table of stops, each in a section of its own \
    **Snippet:**

      ```markdown
      ## Ferry Fares

      ### Fare by Day

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Day

      | Day | Fare |
      |---|---|
      | "weekday" | 4 |
      | "weekend" | 6 |

      ### Ferry Stops

      **Reference Key:** Stop \
      **Required:** Opens

      | Stop | Opens |
      |---|---|
      | Harbour | 06:00 |
      | Point | 07:00 |
      ```

  - **Fixture:** ferry-fares-guide-opening-the-harbour-earlier \
    **Holds:** the guide of fares and stops, the Harbour stop opening at half past five \
    **Snippet:**

      ```markdown
      ## Ferry Fares

      ### Fare by Day

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Day

      | Day | Fare |
      |---|---|
      | "weekday" | 4 |
      | "weekend" | 6 |

      ### Ferry Stops

      **Reference Key:** Stop \
      **Required:** Opens

      | Stop | Opens |
      |---|---|
      | Harbour | 05:30 |
      | Point | 07:00 |
      ```

  - **Fixture:** ferry-fares-guide-raising-the-weekday-fare \
    **Holds:** the guide of fares and stops, its weekday fare raised to 5 \
    **Snippet:**

      ```markdown
      ## Ferry Fares

      ### Fare by Day

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Day

      | Day | Fare |
      |---|---|
      | "weekday" | 5 |
      | "weekend" | 6 |

      ### Ferry Stops

      **Reference Key:** Stop \
      **Required:** Opens

      | Stop | Opens |
      |---|---|
      | Harbour | 06:00 |
      | Point | 07:00 |
      ```

  - **Fixture:** unit-table-giving-an-entry-its-whole-section \
    **Holds:** the table of what a change's unit is, as the canon's A Unit gives it but for a changed entry of a collection, given its whole section \
    **Snippet:**

      ```markdown
      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** Where the change lies \
      **Input Values:**
        - Where the change lies: "a part of a collection of entries", "a part of a logic construct", "a section's own text outside its parts", "a file's text before its first heading", "a unit of code the search reads", "any other file"

      | Where the change lies | The Unit |
      |---|---|
      | "a part of a collection of entries" | the whole section |
      | "a part of a logic construct" | the whole construct |
      | "a section's own text outside its parts" | that text |
      | "a file's text before its first heading" | that text |
      | "a unit of code the search reads" | that unit of code |
      | "any other file" | the whole file |
      ```

  - **Fixture:** ferry-guide-assignment \
    **Holds:** the self-review assignment covering the guide in the form written before an assignment held each unit's digest, its revision one placeholder for the whole scope's \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md"]}}
      ```

  - **Fixture:** ferry-guide-review \
    **Holds:** the applied self-review recording its examination of the guide, its Check Inventory in the form written before an assignment held each unit's digest, its revision one placeholder for the whole scope's \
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

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-guide-and-notes-assignment \
    **Holds:** the self-review assignment covering the guide and fixture instructions file \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"]}}
      ```

  - **Fixture:** ferry-guide-and-notes-review \
    **Holds:** the applied self-review recording its examination of the guide and fixture instructions file \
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

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-spring-tides-assignment \
    **Holds:** the self-review assignment covering the spring tides file \
    **Snippet:**

      ```json
      {"scope": ["docs/tides/spring.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/tides/spring.md"]}}
      ```

  - **Fixture:** ferry-spring-tides-review \
    **Holds:** the applied self-review recording its examination of the spring tides file \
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

      ## Settlement

      **Earlier Reports:**
        - none
      ```

  - **Fixture:** ferry-season-assignment \
    **Holds:** the self-review assignment for the guide and its season judgment \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"schedule": ["docs/guide.md \u00a7 The Ferry"], "Scope membership": ["docs/guide.md"]}}
      ```

  - **Fixture:** reader-only-assignment \
    **Holds:** a self-review assignment for the guide test file, listing the changed file for skill form \
    **Snippet:**

      ```json
      {"scope":["tests/spec-of-record/scripts/guide/test_guide.py"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/scripts/guide/test_guide.py"],"Skill form":["tests/spec-of-record/scripts/guide/test_guide.py"]}}
      ```

  - **Fixture:** reader-only-review \
    **Holds:** the inventory and evidence records for the guide test file, recording examinations of the changed file \
    **Snippet:**

      ```markdown
      ## Check Inventory

      ~~~json
      {"scope":["tests/spec-of-record/scripts/guide/test_guide.py"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/scripts/guide/test_guide.py"],"Skill form":["tests/spec-of-record/scripts/guide/test_guide.py"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the applied change \
          **Required Evidence:** ["tests/spec-of-record/scripts/guide/test_guide.py"] \
          **Examined:** ["tests/spec-of-record/scripts/guide/test_guide.py"] \
          **Result:** satisfied \
          **Basis:** The changed file belongs to the guide test project.
        - **Judgment:** Skill form \
          **Required By:** the applied change to the guide test project \
          **Required Evidence:** ["tests/spec-of-record/scripts/guide/test_guide.py"] \
          **Examined:** ["tests/spec-of-record/scripts/guide/test_guide.py"] \
          **Result:** satisfied \
          **Basis:** The changed file is part of the guide test project.
      ```

  - **Fixture:** fixture-only-assignment \
    **Holds:** a self-review assignment for the guide fixture file, listing the changed file for skill form \
    **Snippet:**

      ```json
      {"scope":["tests/spec-of-record/fixtures/guide.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/guide.md"],"Skill form":["tests/spec-of-record/fixtures/guide.md"]}}
      ```

  - **Fixture:** fixture-only-review \
    **Holds:** the inventory and evidence records for the guide fixture file, recording examinations of the changed file \
    **Snippet:**

      ```markdown
      ## Check Inventory

      ~~~json
      {"scope":["tests/spec-of-record/fixtures/guide.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/guide.md"],"Skill form":["tests/spec-of-record/fixtures/guide.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the applied change \
          **Required Evidence:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Examined:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Result:** satisfied \
          **Basis:** The changed file belongs to the guide test project.
        - **Judgment:** Skill form \
          **Required By:** the applied change to the guide test project \
          **Required Evidence:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Examined:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Result:** satisfied \
          **Basis:** The changed file is part of the guide test project.
      ```

  - **Fixture:** fixture-with-reader-assignment \
    **Holds:** a self-review assignment for the guide fixture file, including its collected reader comparison \
    **Snippet:**

      ```json
      {"scope":["tests/spec-of-record/fixtures/guide.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/guide.md"],"Skill form":["tests/spec-of-record/fixtures/guide.md","tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"]}}
      ```

  - **Fixture:** fixture-with-reader-review \
    **Holds:** the inventory and evidence records for the guide fixture file, recording the fixture and its reader \
    **Snippet:**

      ```markdown
      ## Check Inventory

      ~~~json
      {"scope":["tests/spec-of-record/fixtures/guide.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/guide.md"],"Skill form":["tests/spec-of-record/fixtures/guide.md","tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the applied change \
          **Required Evidence:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Examined:** ["tests/spec-of-record/fixtures/guide.md"] \
          **Result:** satisfied \
          **Basis:** The changed file belongs to the guide test project.
        - **Judgment:** Skill form \
          **Required By:** the applied change to the guide test project \
          **Required Evidence:** ["tests/spec-of-record/fixtures/guide.md","tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"] \
          **Examined:** ["tests/spec-of-record/fixtures/guide.md","tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"] \
          **Result:** satisfied \
          **Basis:** The guide test reads the quay-line record of the guide fixture.
      ```

  - **Fixture:** index-only-assignment \
    **Holds:** a self-review assignment for the guide fixture index, listing the changed file for skill form \
    **Snippet:**

      ```json
      {"scope":["tests/spec-of-record/fixtures/index.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/index.md"],"Skill form":["tests/spec-of-record/fixtures/index.md"]}}
      ```

  - **Fixture:** index-only-review \
    **Holds:** the inventory and evidence records for the guide fixture index, recording examinations of the changed file \
    **Snippet:**

      ```markdown
      ## Check Inventory

      ~~~json
      {"scope":["tests/spec-of-record/fixtures/index.md"],"revision":"REVISION","judgments":{"Scope membership":["tests/spec-of-record/fixtures/index.md"],"Skill form":["tests/spec-of-record/fixtures/index.md"]}}
      ~~~

      ## Check Evidence Records

      **Records:**
        - **Judgment:** Scope membership \
          **Required By:** the applied change \
          **Required Evidence:** ["tests/spec-of-record/fixtures/index.md"] \
          **Examined:** ["tests/spec-of-record/fixtures/index.md"] \
          **Result:** satisfied \
          **Basis:** The changed file belongs to the guide test project.
        - **Judgment:** Skill form \
          **Required By:** the applied change to the guide test project \
          **Required Evidence:** ["tests/spec-of-record/fixtures/index.md"] \
          **Examined:** ["tests/spec-of-record/fixtures/index.md"] \
          **Result:** satisfied \
          **Basis:** The changed file is part of the guide test project.
      ```
