## Test Fixtures

**Records:**
  - **Fixture:** test-runner-settings \
    **Holds:** the settings of a runner of tests written for pytest: no cache, and four markers declared, action, passes, reports and reads \
    **Snippet:**

      ```ini
      [pytest]
      addopts = -p no:cacheprovider
      markers =
          action: an action of its script the test holds
          passes: the test holds what it names where that passes
          reports: the test holds what it names where that reports
          reads: the fixtures the test takes
      ```

  - **Fixture:** test-runner-conftest \
    **Holds:** the conftest.py of a runner of tests written for pytest, standing beside its settings: given --test-links and a file, it writes into that file, as JSON, a row of each test found, its node id, its file from the project's root, the actions it names, no Script Check, the ways its markers give with the names each holds, and the fixtures its reads markers name; and it hands a test fixtures, the whole text of each fixture file the test names under each key the test names of it, and check, a function asserting that what it is given holds \
    **Snippet:**

      ```python
      import json
      from pathlib import Path

      import pytest

      TESTS = Path(__file__).resolve().parent
      ROOT = TESTS.parent.parent


      def pytest_addoption(parser):
          parser.addoption("--test-links", default=None)


      def named(item, marker):
          return [str(a) for m in item.iter_markers(marker) for a in m.args]


      def pytest_collection_modifyitems(config, items):
          links = config.getoption("--test-links")
          if links:
              rows = [{"test": item.nodeid, "file": Path(str(item.path)).resolve().relative_to(ROOT).as_posix(),
                       "actions": named(item, "action"), "script_checks": [],
                       "ways": {way: named(item, way) for way in ("passes", "reports") if item.get_closest_marker(way)},
                       "reads": [[str(m.args[0]), str(key)] for m in item.iter_markers("reads") for key in m.args[1:]]}
                      for item in items]
              Path(links).parent.mkdir(parents=True, exist_ok=True)
              Path(links).write_text(json.dumps(rows), encoding="utf-8")


      @pytest.fixture
      def fixtures(request):
          return {str(key): (TESTS / "fixtures" / str(m.args[0])).read_text(encoding="utf-8")
                  for m in request.node.iter_markers("reads") for key in m.args[1:]}


      @pytest.fixture
      def check():
          def holds(what, held, detail=""):
              assert held, what
          return holds
      ```

  - **Fixture:** ferry-departures \
    **Holds:** a file of one test written for pytest, marked passes and naming the action `--show-guide` \
    **Snippet:**

      ```python
      import pytest


      @pytest.mark.action("--show-guide")
      @pytest.mark.passes
      def test_departure():
          assert 8 < 12
      ```

  - **Fixture:** ferry-return \
    **Holds:** a file of one test written for pytest, marked passes and naming the action `--show-guide`, comparing two numbers \
    **Snippet:**

      ```python
      import pytest


      @pytest.mark.action("--show-guide")
      @pytest.mark.passes
      def test_return():
          assert 9 < 12
      ```

  - **Fixture:** ferry-teardown \
    **Holds:** a file with one pytest test marked reports for `--show-guide`. Its assertion holds and its fixture raises an error with the message `late arrival` during teardown. \
    **Snippet:**

      ```python
      import pytest


      @pytest.fixture
      def crossing():
          yield "quay"
          raise RuntimeError("late arrival")


      @pytest.mark.action("--show-guide")
      @pytest.mark.reports
      def test_return(crossing):
          assert crossing == "quay"
      ```

  - **Fixture:** guide-set-tests-one-failing \
    **Holds:** a file of two tests written for pytest, each naming the action `--show-guide`: one marked passes, reading the fixture quay-line of the fixture file guide.md and checking that it names a quay, and one marked reports, checking that two and two make five under the message `two and two make four` \
    **Snippet:**

      ```python
      import pytest


      @pytest.mark.action("--show-guide")
      @pytest.mark.passes
      @pytest.mark.reads("guide.md", "quay-line")
      def test_the_quay_is_named(fixtures, check):
          check("the line names the quay", "quay" in fixtures["quay-line"], fixtures["quay-line"])


      @pytest.mark.action("--show-guide")
      @pytest.mark.reports
      def test_no_pier_is_named(check):
          check("two and two make four", 2 + 2 == 5)
      ```

  - **Fixture:** guide-set-tests-holding-no-test-where-it-reports \
    **Holds:** a file of two tests written for pytest, each naming the action `--show-guide`: one marked passes, reading the fixture quay-line of the fixture file guide.md and checking that it names a quay, and one marked neither passes nor reports, checking a sum \
    **Snippet:**

      ```python
      import pytest


      @pytest.mark.action("--show-guide")
      @pytest.mark.passes
      @pytest.mark.reads("guide.md", "quay-line")
      def test_the_quay_is_named(fixtures, check):
          check("the line names the quay", "quay" in fixtures["quay-line"], fixtures["quay-line"])


      @pytest.mark.action("--show-guide")
      def test_no_pier_is_named(check):
          check("two and two make four", 2 + 2 == 4)
      ```

  - **Fixture:** guide-set-tests-citing-a-script-check \
    **Holds:** a file of two tests written for pytest, the first under a comment of its own and then two canon-spec annotations, one citing the section Proving of specs/methodology/loaves.md and one its Script Check record loaf-proved-an-hour, above its decorators, and the second under no annotation \
    **Snippet:**

      ```python
      import pytest


      # the quay, as the guide names it
      # @canon-spec: specs/methodology/loaves.md § Proving
      # @canon-spec: specs/methodology/loaves.md § Proving § Script Checks [Name: loaf-proved-an-hour]
      @pytest.mark.action("--show-guide")
      @pytest.mark.passes
      def test_the_quay_is_named(check):
          check("the guide names the quay", True)


      @pytest.mark.action("--show-guide")
      @pytest.mark.reports
      def test_no_pier_is_named(check):
          check("two and two make four", 2 + 2 == 4)
      ```

  - **Fixture:** ledger-set-conftest-naming-its-code-as-one-path \
    **Holds:** the conftest.py of a set of tests naming the file of its script's code, `tools/ledger.py`, as one path and not as a tuple of paths, no file a form is read from, and `tools/ledger.py` as the file stating the script's actions \
    **Snippet:**

      ```python
      SCRIPT_FILES = "tools/ledger.py"
      FORM_FILES = ()
      ACTIONS_IN = "tools/ledger.py"
      ```

  - **Fixture:** tests-file-holding-no-test \
    **Holds:** a Python file importing pytest and holding nothing else \
    **Snippet:**

      ```python
      import pytest
      ```

  - **Fixture:** tests-file-of-no-python \
    **Holds:** a line opening a Python function whose parameters are never closed, so the file is no Python \
    **Snippet:**

      ```python
      def test_broken(:
      ```

  - **Fixture:** guide-script-stating-two-actions \
    **Holds:** a Python script stating two actions, `--show-guide` and `--check-guide`, in a tuple named FLAGS at its top level \
    **Snippet:**

      ```python
      FLAGS = (
          ("--show-guide", "", None, "show the guide"),
          ("--check-guide", "", None, "check the guide"),
      )
      ```

  - **Fixture:** guide-script-stating-its-actions-under-another-name \
    **Holds:** a Python script stating one action, `--show-guide`, in a tuple named ACTIONS at its top level, and no tuple named FLAGS \
    **Snippet:**

      ```python
      ACTIONS = (
          ("--show-guide", "", None, "show the guide"),
      )
      ```

  - **Fixture:** test-report-of-two-tests \
    **Holds:** a run's report in the JUnit XML form of one suite of two tests of scripts.guide.test_guide: test_the_quay_is_named, passed in 0.010 seconds, and test_no_pier_is_named, failed in 0.030 seconds with an assertion that two and two make four \
    **Snippet:**

      ```xml
      <?xml version="1.0" encoding="utf-8"?>
      <testsuites>
        <testsuite name="pytest" errors="0" failures="1" tests="2">
          <testcase classname="scripts.guide.test_guide" name="test_the_quay_is_named" time="0.010" />
          <testcase classname="scripts.guide.test_guide" name="test_no_pier_is_named" time="0.030">
            <failure message="AssertionError: two and two make four">AssertionError: two and two make four</failure>
          </testcase>
        </testsuite>
      </testsuites>
      ```

  - **Fixture:** inconsistent-wrapper-total \
    **Holds:** a passing suite inside a report that declares a failure \
    **Snippet:**

      ```xml
      <testsuites failures="1"><testsuite name="run" tests="1" failures="0" errors="0"><testcase name="retry"/></testsuite></testsuites>
      ```

  - **Fixture:** inconsistent-test-total \
    **Holds:** a passing case whose suite claims a failure \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="1" errors="0"><testcase name="retry"/></testsuite>
      ```

  - **Fixture:** test-report-holding-an-undeclared-attribute \
    **Holds:** a run's report in the JUnit XML form of one suite of one passed test, whose testcase holds an attribute ferry beside its own \
    **Snippet:**

      ```xml
      <?xml version="1.0" encoding="utf-8"?>
      <testsuites name="pytest tests">
        <testsuite name="pytest" errors="0" failures="0" skipped="0" tests="1" time="0.010">
          <testcase classname="scripts.guide.test_guide" name="test_the_quay_is_named" time="0.010" ferry="north quay" />
        </testsuite>
      </testsuites>
      ```

  - **Fixture:** test-report-holding-an-undeclared-element \
    **Holds:** a run's report in the JUnit XML form of one suite of one passed test, whose testcase holds an element crossing \
    **Snippet:**

      ```xml
      <?xml version="1.0" encoding="utf-8"?>
      <testsuites name="pytest tests">
        <testsuite name="pytest" errors="0" failures="0" skipped="0" tests="1" time="0.010">
          <testcase classname="scripts.guide.test_guide" name="test_the_quay_is_named" time="0.010">
            <crossing />
          </testcase>
        </testsuite>
      </testsuites>
      ```

  - **Fixture:** test-report-of-a-test-lacking-its-name \
    **Holds:** a run's report in the JUnit XML form of one suite of one passed test, whose testcase holds a classname and a time and no name \
    **Snippet:**

      ```xml
      <?xml version="1.0" encoding="utf-8"?>
      <testsuites name="pytest tests">
        <testsuite name="pytest" errors="0" failures="0" skipped="0" tests="1" time="0.010">
          <testcase classname="scripts.guide.test_guide" time="0.010" />
        </testsuite>
      </testsuites>
      ```

  - **Fixture:** test-report-that-is-no-xml \
    **Holds:** the opening of a run's report in the JUnit XML form, cut off within its second element, so it is no XML \
    **Snippet:**

      ```xml
      <?xml version="1.0" encoding="utf-8"?>
      <testsuites name="pytest tests">
        <testsuite name="pytest" errors="0" fail
      ```

  - **Fixture:** guide-audit-assignment-of-a-later-revision \
    **Holds:** an audit's assignment as JSON, holding the revision later alone \
    **Snippet:**

      ```json
      {"revision": "later"}
      ```

  - **Fixture:** guide-audit-assignment-of-two-cases \
    **Holds:** an audit's assignment as JSON, holding the revision current, the judgment guide of no file and that judgment's two cases, the guide's tests of the quay and of no pier \
    **Snippet:**

      ```json
      {"revision": "current", "judgments": {"guide": []}, "cases": {"guide": ["scripts.guide.test_guide::test_the_quay_is_named", "scripts.guide.test_guide::test_no_pier_is_named"]}}
      ```

  - **Fixture:** guide-audit-report-of-its-case-results \
    **Holds:** the Case Results of an audit's report, its fenced block holding CASES, which a test fills with the results its run left \
    **Snippet:**

      ````markdown
      ## Case Results

      ```json
      CASES
      ```
      ````

  - **Fixture:** address-of-a-serving-process \
    **Holds:** the address a serving process records, as JSON: a port, a key, and PID and STARTED, which a test fills with the process's number and the time it started \
    **Snippet:**

      ```json
      {"port": 1, "key": "k", "pid": "PID", "started": "STARTED"}
      ```

  - **Fixture:** saved-search-results-of-no-route \
    **Holds:** a design's saved search results as JSON, one report's one search giving no place \
    **Snippet:**

      ```json
      {
        ".ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/1.md": {
          "ferry-times-by-meaning": []
        }
      }
      ```

  - **Fixture:** test-report-rerun-failure \
    **Holds:** a JUnit report with two rerunFailure attempts preceding a successful retry \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="0" errors="0"><testcase name="retry"><rerunFailure type="one"><stackTrace>first</stackTrace></rerunFailure><rerunFailure type="two"><stackTrace>second</stackTrace></rerunFailure></testcase></testsuite>
      ```

  - **Fixture:** test-report-rerun-error \
    **Holds:** a JUnit report with two rerunError attempts preceding a successful retry \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="0" errors="0"><testcase name="retry"><rerunError type="one"><stackTrace>first</stackTrace></rerunError><rerunError type="two"><stackTrace>second</stackTrace></rerunError></testcase></testsuite>
      ```

  - **Fixture:** test-report-flaky-failure \
    **Holds:** a JUnit report with two flakyFailure attempts preceding a successful retry \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="0" errors="0"><testcase name="retry"><flakyFailure type="one"><stackTrace>first</stackTrace></flakyFailure><flakyFailure type="two"><stackTrace>second</stackTrace></flakyFailure></testcase></testsuite>
      ```

  - **Fixture:** test-report-flaky-error \
    **Holds:** a JUnit report with two flakyError attempts preceding a successful retry \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="0" errors="0"><testcase name="retry"><flakyError type="one"><stackTrace>first</stackTrace></flakyError><flakyError type="two"><stackTrace>second</stackTrace></flakyError></testcase></testsuite>
      ```

  - **Fixture:** test-report-both \
    **Holds:** a JUnit report with a test failure and a teardown error in one case \
    **Snippet:**

      ```xml
      <testsuite name="run" tests="1" failures="1" errors="1"><testcase name="both"><failure>first</failure><error>second</error></testcase></testsuite>
      ```
