## Test Fixtures

**Records:**
  - **Fixture:** ferry-run-ended-over-documentation \
    **Holds:** the record of a run of the audit of the specs that has ended over the documentation scope, no judgment listed and none left unanswered \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "ended": true, "judgments": {}, "unanswered": {}, "afresh": false, "accounted": 0, "answered": {}, "covered": [], "initial": [], "origins": {}, "boundaries": {}, "complete inventory": true}
      ```

  - **Fixture:** ferry-run-ended-over-skills-alone \
    **Holds:** the record of a run of the audit of the specs that has ended over the skills scope alone, no judgment listed and none left unanswered \
    **Snippet:**

      ```json
      {"scope": ["skills"], "ended": true, "judgments": {}, "unanswered": {}, "afresh": false, "accounted": 0, "answered": {}, "covered": [], "initial": [], "origins": {}, "boundaries": {}, "complete inventory": true}
      ```

  - **Fixture:** ferry-run-ended-over-core-canon-and-documentation \
    **Holds:** the record of a run of the audit of the specs that has ended over the core-canon and documentation scopes, no judgment listed and none left unanswered \
    **Snippet:**

      ```json
      {"scope": ["core-canon", "documentation"], "ended": true, "judgments": {}, "unanswered": {}, "afresh": false, "accounted": 0, "answered": {}, "covered": [], "initial": [], "origins": {}, "boundaries": {}, "complete inventory": true}
      ```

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
          # @canon-spec: specs/methodology/ferry.md § Script Checks [Name: arrival-time]
          def test_time(self):
              pass


      class TestDeparture:
          # @canon-spec: specs/methodology/ferry.md § Script Checks [Name: departure-time]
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
      ## Specification Reading Checks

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

      The fare a passenger pays, by the day of the crossing.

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

      The fare a passenger pays, by the day of the crossing.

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

      The fare a passenger pays, by the day of the crossing.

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
    **Holds:** a Decision Table of what a change's unit is, of six rows, one for each place a change can lie, giving a changed part of a collection of entries its whole section \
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

  - **Fixture:** ferry-guide-assignment \
    **Holds:** the self-review assignment covering the guide in the form written before an assignment held each unit's digest, its revision one placeholder for the whole scope's \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md"]}}
      ```

  - **Fixture:** ferry-guide-and-notes-assignment \
    **Holds:** the self-review assignment covering the guide and fixture instructions file \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/guide.md", "tests/spec-of-record/fixtures/notes/agents.md"]}}
      ```

  - **Fixture:** ferry-spring-tides-assignment \
    **Holds:** the self-review assignment covering the spring tides file \
    **Snippet:**

      ```json
      {"scope": ["docs/tides/spring.md"], "revision": "REVISION", "judgments": {"Scope membership": ["docs/tides/spring.md"]}}
      ```

  - **Fixture:** ferry-season-assignment \
    **Holds:** an assignment whose scope is the guide, at a revision named REVISION, with a schedule judgment over the guide's section The Ferry and a scope membership judgment over the guide \
    **Snippet:**

      ```json
      {"scope": ["docs/guide.md"], "revision": "REVISION", "judgments": {"schedule": ["docs/guide.md \u00a7 The Ferry"], "Scope membership": ["docs/guide.md"]}}
      ```

  - **Fixture:** ferry-unlisted-obligation \
    **Holds:** a Deep run claiming an empty inventory for citation support with no discovery proof for that inventory \
    **Snippet:**

      ```json
      {"scope":["skills"],"selection":{"depth":"deep","include":["citation-support"]},"ended":true,"complete inventory":true,"initial":[],"judgments":{},"unanswered":{},"answered":{},"covered":[],"origins":{},"boundaries":{}}
      ```

  - **Fixture:** ferry-run-selecting-repeated-rules \
    **Holds:** an ended documentation assignment with an empty inventory and no answers, selecting repeated rules for its deep reading \
    **Snippet:**

      ```json
      {"scope": ["documentation"], "ended": true, "judgments": {}, "unanswered": {}, "afresh": false, "accounted": 0, "answered": {}, "covered": [], "initial": [], "origins": {}, "boundaries": {}, "complete inventory": true, "selection": {"depth": "deep", "include": ["repeated-rules"]}}
      ```
