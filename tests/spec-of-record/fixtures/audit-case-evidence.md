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
