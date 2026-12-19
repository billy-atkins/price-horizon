"""--check-tests: the tests of each script a set of changed files holds a file of, and its test comparison,
run in a project of fixtures by that project's own runner, each result read from the run's report; and the units of a
run, each held by calling it: the sets read from their files, what the runner gives of each test it finds, the run's
report read and held to the registered schema, and the run leaving the machine to the person using it."""
import json
import subprocess
import sys
import threading
import time
import xml.etree.ElementTree as ET

import pytest

from design_script_set import (GUIDE_SET, GUIDE_TESTS, TEST_FOLDER, TEST_FIXTURES, TEST_RUN, acted, committed, design_documents as dd,
                               held, make_test_set, project, spec_text)
import search

TIDES = {"tides-script": "tools/tides.py", "tides-set-conftest": TEST_FOLDER + "/scripts/tides/conftest.py",
         "tides-set-tests": TEST_FOLDER + "/scripts/tides/test_tides.py"}
COMPARISON = GUIDE_SET + "/comparison.py"
OTHER_DESIGN = ".ai/plans/design-specs/other-design.md"
FAILED = "scripts.guide.test_guide::test_no_pier_is_named"


def ran_for(output):
    """-> {a script: the changed files its tests were run for} of what a run gave."""
    return dict(line[len("the tests of "):].split(", run for ", 1) for line in output.split("\n") if line.startswith("the tests of "))


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("changed, run", [
    (["docs/guide.md"], {"guide": "docs/guide.md"}),
    (["tools/tides.py", "docs/notes.md"], {"tides": "tools/tides.py"}),
    ([TEST_FIXTURES + "/guide.md"], {"guide": TEST_FIXTURES + "/guide.md"}),
    ([TEST_FOLDER + "/scripts/tides/test_tides.py"], {"tides": TEST_FOLDER + "/scripts/tides/test_tides.py"}),
    ([TEST_FOLDER + "/pytest.ini"], {"guide": TEST_FOLDER + "/pytest.ini", "tides": TEST_FOLDER + "/pytest.ini"}),
    ([TEST_FIXTURES + "/index.md"], {}),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file", "tides-script", "tides-set-conftest", "tides-set-tests")
def test_tests_of_each_script_a_change_holds_a_file_of_are_run_and_no_others(fixtures, work, changed, run):
    output, problems, listed = dd.tests_run(make_test_set(work, fixtures, TIDES), changed)
    assert problems == [] and listed is None
    assert ran_for(output) == run
    assert "the checks of %s as a whole were made\n" % TEST_FOLDER in output
    assert output.count("  2 tests, 0 failed\n") == len(run)


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("changed, said", [
    (["docs/notes.md", ".ai/skills/bake-bread/scripts/bake-bread.py"], "no set of tests names .ai/skills/bake-bread/scripts/bake-bread.py\n"),
    (["docs/notes.md"], "no changed file is a file of a script holding tests\n"),
])
@pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_change_holding_no_file_of_a_set_runs_no_test_and_says_so(fixtures, work, changed, said):
    root = make_test_set(work, fixtures, {"registry-of-one-skill": "specs/methodology/skills/registered-skills.md"})
    output, problems, _ = dd.tests_run(root, changed)
    assert output == said and problems == []


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_failing_test_is_named_with_what_it_reported_from_the_report(fixtures, work):
    output, problems, _ = dd.tests_run(make_test_set(work, fixtures, tests="guide-set-tests-one-failing"), ["docs/guide.md"])
    assert "  2 tests, 1 failed\n  FAILED %s\n" % FAILED in output and "two and two make four" in output
    assert "test_the_quay_is_named" not in output
    assert problems == [(dd.TESTS_RULE, "%s holds a test that fails: %s" % (GUIDE_TESTS, FAILED))]


@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("changes, code, said", [
    pytest.param({}, 0, "== check-tests, over 0 changed files\n", marks=pytest.mark.passes),
    pytest.param({"walkers-notes": ".ai/tmp/notes.md"}, 0, "== check-tests, over 0 changed files\n",
        marks=[pytest.mark.passes, pytest.mark.reads("design-script-pages.md", "walkers-notes")]),
    pytest.param({"island-guide": "docs/guide.md"}, 1, "the tests of guide, run for docs/guide.md\n",
        marks=[pytest.mark.reports, pytest.mark.reads("design-script-ferry.md", "island-guide")]),
    pytest.param({"island-guide": "docs/guide.md", "guide-set-tests": GUIDE_TESTS}, 0,
        "the tests of guide, run for docs/guide.md, %s\n" % GUIDE_TESTS, marks=[pytest.mark.passes, pytest.mark.reads("design-script-ferry.md",
        "island-guide"), pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")]),
])
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_given_no_file_the_files_changed_against_the_last_commit_are_read_the_working_files_aside(fixtures, work, monkeypatch, capsys, changes, code, said):
    root = committed(make_test_set(work, fixtures, tests="guide-set-tests-one-failing"))
    project(work, fixtures, changes)
    assert acted(monkeypatch, root, dd.check_tests, []) == code
    assert said in capsys.readouterr().out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("more, said", [
    pytest.param(more, said, marks=pytest.mark.reads("design-script-test-sets.md", more))
    for more, said in [
        ("test-ending-its-process", "the run left no report at report.xml, exit 3"),
        ("test-recording-a-property", "the run's report is out of the registered schema: testcase holds properties, which the schema does not declare within it, exit 0"),
    ]
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_file_whose_run_leaves_no_report_in_the_schema_could_not_be_run(fixtures, work, more, said):
    root = make_test_set(work, fixtures, {more: GUIDE_SET + "/test_more.py"})
    output, problems, _ = dd.tests_run(root, ["docs/guide.md"])
    assert problems == [(dd.TEST_REPORT_RULE, "%s/test_more.py could not be run: %s" % (GUIDE_SET, said))]
    assert "  2 tests, 0 failed\n" in output


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_run_leaves_one_report_in_the_registered_schema_holding_each_test_with_its_time(fixtures, work):
    root = make_test_set(work, fixtures, tests="guide-set-tests-one-failing")
    dd.tests_run(root, ["docs/guide.md"])
    report = ET.parse(root / TEST_RUN / "report.xml").getroot()
    assert dd.junit_problems(report) == []
    assert [case.attrib["name"] for case in report.iter("testcase")] == ["test_the_quay_is_named", "test_no_pier_is_named"]
    assert all(float(case.attrib["time"]) >= 0 for case in report.iter("testcase")) and len(list(report.iter("failure"))) == 1


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("tests", [pytest.param("guide-set-tests", marks=pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")),
    pytest.param("guide-set-tests-one-failing", marks=pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing"))])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_run_writes_within_its_folder_and_leaves_its_report_and_the_turns_file_there_alone(fixtures, work, tests):
    # what a run cut off left in the run's folder, which the next run clears as it starts
    root = make_test_set(work, fixtures, {"walkers-notes": TEST_RUN + "/work/cut-off/notes.md"}, tests=tests)
    before = {path: text for path, text in held(root).items() if not path.startswith(TEST_RUN + "/")}
    dd.tests_run(root, ["docs/guide.md"])
    assert {path: text for path, text in held(root).items() if not path.startswith(TEST_RUN + "/")} == before
    assert sorted(p.name for p in (root / TEST_RUN).iterdir()) == ["report.xml", spec_text.TEST_RUN_TURN]


# the runs of one project root taking turns at its run folder: each given a project of the guide's set of tests
TURNS = [pytest.mark.action("--check-tests"), pytest.mark.passes,
         pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                           "guide-set-tests", "index-listing-one-file")]


def turns(test):
    for mark in reversed(TURNS):
        test = mark(test)
    return test


class Running(threading.Thread):
    """A call made on a thread of its own, its result kept."""

    def __init__(self, call):
        super().__init__(daemon=True)
        self.call, self.result = call, None
        self.start()

    def run(self):
        self.result = self.call()


def standing(seconds=60):
    """-> a process standing until ended, as a serving process an earlier run left does, and when it started."""
    process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(%d)" % seconds], **spec_text.background_worker())
    until = time.monotonic() + 10
    while not search.process_started(process.pid) and time.monotonic() < until:
        time.sleep(0.05)
    return process, search.process_started(process.pid)


def unlocked(root):
    """-> {path: bytes} of each file of a project but a turn's file, which the system keeps a held lock's reader from."""
    return {p.relative_to(root).as_posix(): (b"" if p.name == spec_text.TEST_RUN_TURN else p.read_bytes())
            for p in sorted(root.rglob("*")) if p.is_file()}


def recorded(folder, process, started):
    """Record a process as a serving folder within `folder` records the process serving it."""
    serving = folder / search.PROCESS
    serving.mkdir(parents=True, exist_ok=True)
    (serving / search.ADDRESS).write_text(json.dumps({"port": 1, "key": "k", "pid": process.pid, "started": started}), encoding="utf-8")


@turns
def test_runs_of_one_project_root_started_at_once_each_give_what_it_gives_alone(fixtures, work):
    root = make_test_set(work, fixtures)
    alone = dd.tests_run(root, ["docs/guide.md"])
    both = [Running(lambda: dd.tests_run(root, ["docs/guide.md"])) for _ in range(2)]
    for running in both:
        running.join(300)
    assert [running.result for running in both] == [alone, alone]
    assert ET.parse(root / TEST_RUN / "report.xml").getroot() is not None


@turns
def test_a_run_started_while_another_of_its_root_runs_says_so_and_waits_for_it(fixtures, work, capsys):
    root = make_test_set(work, fixtures)
    other = spec_text.take_run_turn(root / TEST_RUN)
    waiting = Running(lambda: dd.tests_run(root, ["docs/guide.md"]))
    time.sleep(2)
    assert waiting.is_alive() and not (root / TEST_RUN / "report.xml").exists()
    other.free()
    waiting.join(300)
    assert waiting.result[1] == [] and (root / TEST_RUN / "report.xml").is_file()
    assert "another run of this project's tests is going on; waiting for it to end" in capsys.readouterr().out


@pytest.mark.action("--check-tests")
@pytest.mark.passes
def test_a_run_another_run_starts_waits_on_nothing_while_the_project_roots_turn_is_held(work):
    root = work
    turn = spec_text.take_run_turn(root / TEST_RUN)
    try:
        started = Running(lambda: spec_text.take_run_turn(root / TEST_RUN / "run-0", named=True))
        started.join(10)
        assert not started.is_alive() and (root / TEST_RUN / "run-0" / spec_text.TEST_RUN_TURN).is_file()
        started.result.free()
    finally:
        turn.free()


@turns
def test_a_run_waits_for_a_run_an_earlier_run_started_that_still_writes(fixtures, work, capsys):
    # the earlier run's starter cut off, the run it started going on within its own folder
    root = make_test_set(work, fixtures)
    mark = spec_text.take_run_turn(root / TEST_RUN / "run-0", named=True)
    waiting = Running(lambda: dd.tests_run(root, ["docs/guide.md"]))
    time.sleep(2)
    assert waiting.is_alive() and (root / TEST_RUN / "run-0").is_dir()
    mark.free()
    waiting.join(300)
    assert waiting.result[1] == [] and (root / TEST_RUN / "report.xml").is_file()
    assert "a run an earlier run of this project's tests started is still going on" in capsys.readouterr().out


@pytest.mark.action("--check-tests")
@pytest.mark.passes
def test_a_run_whose_starter_ended_before_it_marked_its_folder_writes_nothing(work):
    # its starter cut off before the run it started came to mark its folder, which the next run now writes in
    root = work
    ended = subprocess.Popen([sys.executable, "-c", "pass"], **spec_text.background_worker())
    started = search.process_started(ended.pid)
    ended.wait()
    folder = root / TEST_RUN / "run-0"
    folder.mkdir(parents=True)
    (folder / "next-runs.txt").write_text("the next run's", encoding="utf-8")
    assert spec_text.take_run_turn(folder, named=True, starter="%d %s" % (ended.pid, started)) is None
    assert sorted(p.name for p in folder.iterdir()) == ["next-runs.txt"]
    assert (folder / "next-runs.txt").read_text(encoding="utf-8") == "the next run's"
    mark = spec_text.take_run_turn(folder, named=True, starter=spec_text.run_starter()[spec_text.TEST_RUN_STARTER])
    assert mark is not None
    mark.free()


@turns
def test_a_run_ends_each_serving_process_an_earlier_run_left_and_leaves_another_project_roots_as_they_stand(fixtures, work):
    root, elsewhere = make_test_set(work / "here", fixtures), make_test_set(work / "elsewhere", fixtures)
    left, left_started = standing()
    theirs, theirs_started = standing()
    # the other root's run going on, holding its turn, and a process serving it standing within its run folder
    their_turn = spec_text.take_run_turn(elsewhere / TEST_RUN)
    recorded(root / TEST_RUN / "run-0" / "served", left, left_started)
    recorded(elsewhere / TEST_RUN / "run-0" / "served", theirs, theirs_started)
    before = unlocked(elsewhere)
    try:
        ran = Running(lambda: dd.tests_run(root, ["docs/guide.md"]))
        ran.join(300)
        assert not ran.is_alive() and ran.result[1] == []
        assert search.process_started(left.pid) != left_started
        assert search.process_started(theirs.pid) == theirs_started and unlocked(elsewhere) == before
    finally:
        their_turn.free()
        theirs.kill()


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "comparison-listing-one-design", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_comparison_is_run_beside_the_tests_and_fails_nothing_for_what_it_lists(fixtures, work, monkeypatch, capsys):
    root = make_test_set(work, fixtures, {"comparison-listing-one-design": COMPARISON})
    assert acted(monkeypatch, root, dd.check_tests, ["tools/guide.py"]) == 0
    out = capsys.readouterr().out
    assert "$ python -B %s\ndesign %s\n\n1 design read differently, of 1\nexit 0\n" % (COMPARISON, OTHER_DESIGN) in out
    assert out.index("$ python -B -m pytest " + GUIDE_TESTS) < out.index("$ python -B " + COMPARISON) and "\n0 problems\n" in out


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("changed, listed", [(["tools/guide.py"], [OTHER_DESIGN]), (["tools/tides.py"], None)])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "comparison-listing-one-design", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file", "tides-script", "tides-set-conftest", "tides-set-tests")
def test_comparison_is_run_where_a_file_of_its_script_changed_and_lists_its_designs(fixtures, work, changed, listed):
    root = make_test_set(work, fixtures, dict(TIDES, **{"comparison-listing-one-design": COMPARISON}))
    output, problems, got = dd.tests_run(root, changed)
    assert got == listed and problems == [] and ("comparison" in output) == bool(listed)


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "comparison-that-cannot-be-made", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_comparison_that_cannot_be_made_is_reported(fixtures, work):
    root = make_test_set(work, fixtures, {"comparison-that-cannot-be-made": COMPARISON})
    _, problems, listed = dd.tests_run(root, ["tools/guide.py"])
    assert problems == [(dd.TESTS_RULE, "%s could not be made, exit 2" % COMPARISON)] and listed is None


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("placed, left_out, said", [
    pytest.param({"ledger-set-conftest-naming-its-code-as-one-path": TEST_FOLDER + "/scripts/ledger/conftest.py", "test-standing-in": TEST_FOLDER + "/scripts/ledger/test_ledger.py"}, (),
     TEST_FOLDER + "/scripts/ledger cannot be run: its conftest.py names no SCRIPT_FILES as a tuple of paths at its top level",
         marks=[pytest.mark.reads("design-script-test-runs.md", "ledger-set-conftest-naming-its-code-as-one-path"),
         pytest.mark.reads("design-script-test-sets.md", "guide-set-tests", "test-standing-in")]),
    ({}, ("guide-set-tests",), GUIDE_SET + " holds no file of tests"),
    pytest.param({"tests-file-holding-no-test": GUIDE_SET + "/test_none.py"}, (), GUIDE_SET + "/test_none.py holds no test the runner finds",
        marks=[pytest.mark.reads("design-script-test-runs.md", "tests-file-holding-no-test"), pytest.mark.reads("design-script-test-sets.md",
        "guide-set-tests")]),
    pytest.param({"tests-file-of-no-python": GUIDE_SET + "/test_broken.py"}, (), "the runner could not find the tests, exit 2",
        marks=[pytest.mark.reads("design-script-test-runs.md", "tests-file-of-no-python"), pytest.mark.reads("design-script-test-sets.md",
        "guide-set-tests")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_set_that_cannot_be_run_is_reported(fixtures, work, placed, left_out, said):
    _, problems, _ = dd.tests_run(make_test_set(work, fixtures, placed, left_out=left_out), ["docs/guide.md"])
    assert [msg for rule, msg in problems if rule == dd.TESTS_RULE and msg.startswith(said)]


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "comparison-listing-one-design", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_set_is_read_from_its_files_never_run(fixtures, work):
    root = make_test_set(work, fixtures, {"comparison-listing-one-design": COMPARISON})
    assert dd.script_test_suites(root) == [{"script": "guide", "folder": GUIDE_SET, "files": ("tools/guide.py", "docs/guide.md"), "actions_in": "tools/guide.py",
                                      "why": None, "tests": [GUIDE_TESTS], "comparison": COMPARISON}]
    assert not (root / TEST_RUN).exists()


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings", "ledger-set-conftest-naming-its-code-as-one-path")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file", "test-standing-in")
def test_set_naming_its_code_as_one_path_cannot_be_read(fixtures, work):
    root = make_test_set(work, fixtures, {"ledger-set-conftest-naming-its-code-as-one-path": TEST_FOLDER + "/scripts/ledger/conftest.py",
                                     "test-standing-in": TEST_FOLDER + "/scripts/ledger/test_ledger.py"})
    ledger = next(one for one in dd.script_test_suites(root) if one["script"] == "ledger")
    assert ledger["files"] is None and ledger["why"] == "its conftest.py names no SCRIPT_FILES as a tuple of paths at its top level"


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "comparison-listing-one-design", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_runner_gives_what_each_test_names_and_runs_none(fixtures, work, monkeypatch):
    monkeypatch.setenv("PYTEST_ADDOPTS", "--ignore=" + GUIDE_TESTS)
    monkeypatch.setenv("PYTEST_PLUGINS", "unavailable_optional_plugin")
    root = make_test_set(work, fixtures, {"comparison-listing-one-design": COMPARISON})
    rows, why = dd.collect_test_links(root, root / TEST_RUN)
    assert why is None and rows == [
        {"test": "scripts/guide/test_guide.py::test_the_quay_is_named", "file": GUIDE_TESTS, "actions": ["--show-guide"], "script_checks": [],
         "ways": {"passes": []}, "reads": [["guide.md", "quay-line"]]},
        {"test": "scripts/guide/test_guide.py::test_no_pier_is_named", "file": GUIDE_TESTS, "actions": ["--show-guide"], "script_checks": [],
         "ways": {"reports": []}, "reads": []}]
    assert not list((root / TEST_RUN).rglob("report.xml"))


# @canon-spec specs/methodology/working-files/main.md § A Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.parametrize("changed, case, missing_reader", [
    pytest.param(GUIDE_TESTS, "reader-only", True, marks=[
        pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "reader-only-assignment", "reader-only-review")]),
    pytest.param(TEST_FIXTURES + "/guide.md", "fixture-only", True, marks=[
        pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "fixture-only-assignment", "fixture-only-review")]),
    pytest.param(TEST_FIXTURES + "/guide.md", "fixture-with-reader", False, marks=[
        pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "fixture-with-reader-assignment", "fixture-with-reader-review")]),
    pytest.param(TEST_FIXTURES + "/index.md", "index-only", False, marks=[
        pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "index-only-assignment", "index-only-review")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                   "guide-set-tests", "index-listing-one-file")
def test_applied_review_compares_a_fixture_with_its_collected_reader(fixtures, work, changed, case, missing_reader):
    root = make_test_set(work, fixtures)
    report = work / "review.md"
    revision = dd.evidence_revision(root, [changed])
    report.with_suffix(".assignment.json").write_text(fixtures[case + "-assignment"].replace("REVISION", revision), encoding="utf-8")
    text = fixtures[case + "-review"].replace("REVISION", revision)
    link = "tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"
    assert dd.assigned_evidence(root, report, text, [changed]) == (
        ["Skill form: inventory missing " + link] if missing_reader else [])


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings", "tests-file-of-no-python")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_runner_that_cannot_find_the_tests_says_why(fixtures, work):
    root = make_test_set(work, fixtures, {"tests-file-of-no-python": GUIDE_SET + "/test_broken.py"})
    rows, why = dd.collect_test_links(root, root / TEST_RUN)
    assert rows is None and why.startswith("the runner could not find the tests, exit 2: ")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
def test_report_is_read_test_by_test(fixtures, work):
    cases, root = dd.read_test_report(project(work, fixtures, {"test-report-of-two-tests": "report.xml"}) / "report.xml")
    assert root.tag == "testsuites" and cases == [
        {"test": "scripts.guide.test_guide::test_the_quay_is_named", "said": "", "time": "0.010", "outcome": "passed"},
        {"test": FAILED, "said": "AssertionError: two and two make four", "time": "0.030", "outcome": "failed"}]


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("report, why", [
    (None, "the run left no report at report.xml"),
    pytest.param("test-report-that-is-no-xml", "the run's report is no XML: ", marks=pytest.mark.reads("design-script-test-runs.md",
        "test-report-that-is-no-xml")),
    pytest.param("test-report-holding-an-undeclared-attribute",
        "the run's report is out of the registered schema: testcase holds the attribute ferry, which the schema does not declare of it",
        marks=pytest.mark.reads("design-script-test-runs.md", "test-report-holding-an-undeclared-attribute")),
])
def test_report_not_standing_no_xml_or_out_of_the_schema_is_not_read(fixtures, work, report, why):
    root = project(work, fixtures, {report: "report.xml"} if report else {})
    cases, said = dd.read_test_report(root / "report.xml")
    assert cases is None and said.startswith(why)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("report, problems", [
    pytest.param(report, problems, marks=[pytest.mark.passes if not problems else pytest.mark.reports, pytest.mark.reads("design-script-test-runs.md", report)])
    for report, problems in [
        ("test-report-of-two-tests", []),
        ("test-report-holding-an-undeclared-attribute", ["testcase holds the attribute ferry, which the schema does not declare of it"]),
        ("test-report-holding-an-undeclared-element", ["testcase holds crossing, which the schema does not declare within it"]),
        ("test-report-of-a-test-lacking-its-name", ["testcase lacks the attribute name"]),
    ]
])
def test_junit_testcase_requires_its_name_and_accepts_only_declared_attributes_and_children(fixtures, report, problems):
    assert dd.junit_problems(ET.fromstring(fixtures[report].split("?>", 1)[1])) == problems


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--show-test-times")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
def test_times_of_the_last_run_are_shown_the_slowest_first(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"test-report-of-two-tests": TEST_RUN + "/report.xml"})
    assert acted(monkeypatch, root, dd.show_test_times, None) == 0
    assert capsys.readouterr().out == ("== show-test-times, 2 tests\n    0.03 s  failed  %s\n"
                                       "    0.01 s  passed  scripts.guide.test_guide::test_the_quay_is_named\n\n" % FAILED)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--show-test-times")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    (None, "the run left no report at report.xml"),
    pytest.param("test-report-holding-an-undeclared-attribute",
        "the run's report is out of the registered schema: testcase holds the attribute ferry",
        marks=pytest.mark.reads("design-script-test-runs.md", "test-report-holding-an-undeclared-attribute")),
    pytest.param("test-report-that-is-no-xml", "the run's report is no XML", marks=pytest.mark.reads("design-script-test-runs.md",
        "test-report-that-is-no-xml")),
])
def test_times_are_refused_where_no_report_in_the_schema_stands(fixtures, work, monkeypatch, capsys, report, said):
    root = project(work, fixtures, {report: TEST_RUN + "/report.xml"} if report else {})
    assert acted(monkeypatch, root, dd.show_test_times, None) == 2
    assert "--show-test-times reads %s/report.xml: %s" % (TEST_RUN, said) in capsys.readouterr().err


# what a process prints of its own priority, setting none: on Windows its priority class, elsewhere how far it is niced
OWN_PRIORITY = ("import os\n"
                "if os.name == 'nt':\n"
                "    import ctypes\n"
                "    k = ctypes.windll.kernel32\n"
                "    k.GetCurrentProcess.restype = ctypes.c_void_p\n"
                "    k.GetPriorityClass.argtypes = (ctypes.c_void_p,)\n"
                "    k.GetPriorityClass.restype = ctypes.c_uint32\n"
                "    print('below' if k.GetPriorityClass(k.GetCurrentProcess()) in (0x4000, 0x40) else 'ordinary')\n"
                "else:\n"
                "    print('below' if os.getpriority(os.PRIO_PROCESS, 0) >= 10 else 'ordinary')\n")


@pytest.mark.action("--check-tests")
def test_run_stands_below_the_priority_of_a_persons_own_work_and_so_does_each_process_it_starts():
    assert spec_text.yield_the_machine() is True
    started = subprocess.run([sys.executable, "-c", OWN_PRIORITY], capture_output=True, text=True, **spec_text.background_worker())
    assert started.stdout.strip() == "below", started.stdout + started.stderr


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
                   "index-listing-one-file", "test-skipped-for-a-closed-quay")
def test_a_selected_case_skipped_by_pytest_leaves_its_named_result_open(fixtures, work):
    import xml.etree.ElementTree as ET
    path = GUIDE_SET + "/test_boarding.py"
    root = make_test_set(work, fixtures, {"test-skipped-for-a-closed-quay": path})
    output, problems, _ = dd.tests_run(root, ["docs/guide.md"])
    assert len(problems) == 1 and problems[0][0] == dd.TESTS_RULE
    assert path + " holds a selected test that was skipped:" in problems[0][1]
    assert "SKIPPED " in output and "test_the_ferry_boards" in problems[0][1]
    report = ET.parse(dd.test_run_folder(root) / "report.xml").getroot()
    assert dd.junit_problems(report) == []
    assert report.find(f"testsuite[@name='{path}']").get("skipped") == "1"


FARES = "docs/fares.md"


def units_changed(before, after):
    """-> the units of the fares guide whose digest the change from before to after moved."""
    old, new = dd.text_units(FARES, before), dd.text_units(FARES, after)
    return {unit for unit, (digest, _) in new.items() if old.get(unit, (None,))[0] != digest}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-fares-guide", "ferry-fares-guide-opening-the-harbour-earlier")
def test_a_changed_row_of_a_collection_owes_that_row_alone(fixtures):
    before, after = fixtures["ferry-fares-guide"], fixtures["ferry-fares-guide-opening-the-harbour-earlier"]
    assert units_changed(before, after) == {FARES + " § Ferry Fares § Ferry Stops [Stop: Harbour]"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-fares-guide", "ferry-fares-guide-raising-the-weekday-fare")
def test_a_changed_row_of_a_logic_construct_owes_the_whole_construct(fixtures):
    before, after = fixtures["ferry-fares-guide"], fixtures["ferry-fares-guide-raising-the-weekday-fare"]
    assert units_changed(before, after) == {FARES + " § Ferry Fares § Fare by Day"}
    assert not any(unit.startswith(FARES + " § Ferry Fares § Fare by Day [") for unit in dd.text_units(FARES, before))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-corpus-code.md", "ledger-typescript", "ledger-csharp")
def test_code_in_each_language_the_search_parses_owes_its_units_of_code(fixtures):
    assert set(dd.text_units("src/ledger.ts", fixtures["ledger-typescript"])) == {
        "src/ledger.ts", "src/ledger.ts::Auditable", "src/ledger.ts::Base", "src/ledger.ts::Ledger", "src/ledger.ts::appendEntry"}
    assert set(dd.text_units("src/Ledger.cs", fixtures["ledger-csharp"])) == {
        "src/Ledger.cs", "src/Ledger.cs::Base", "src/Ledger.cs::Ledger"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "unit-table-giving-an-entry-its-whole-section")
def test_a_unit_the_canons_table_gives_and_the_script_does_not_carry_out_is_refused(fixtures):
    # the action reports the table's fault, as it reports any canon table giving no decision it can carry out
    with pytest.raises(dd.CanonTableError, match="gives a part of a collection of entries the whole section"):
        dd.unit_table_held(fixtures["unit-table-giving-an-entry-its-whole-section"])
    assert dd.unit_table_held()
