"""--check-tests: the tests of each script a set of changed files holds a file of,
run in a project of fixtures by that project's own runner, each result read from the run's report; and the units of a
run, each held by calling it: the sets read from their files, what the runner gives of each test it finds, the run's
report read and held to the registered schema, and the run leaving the machine to the person using it."""
import json
import re
import subprocess
import sys
import threading
import time
import xml.etree.ElementTree as ET

import pytest

from design_script_set import (GUIDE_SET, GUIDE_TESTS, TEST_FOLDER, TEST_FIXTURES, TEST_RUN, acted, committed, design_documents as dd,
                               git, held, make_test_set, project, spec_text)
import design_evidence._earlier as design_documents_earlier
import design_evidence
import search

TIDES = {"tides-script": "tools/tides.py", "tides-set-conftest": TEST_FOLDER + "/scripts/tides/conftest.py",
         "tides-set-tests": TEST_FOLDER + "/scripts/tides/test_tides.py"}
FAILED = "scripts.guide.test_guide::test_no_pier_is_named"


def executed_cases(run):
    """Read the cases pytest actually executed from the latest run's report."""
    report = ET.parse(run / "report.xml")
    return [case.attrib["classname"] + "::" + case.attrib["name"] for case in report.iter("testcase")]


def ran_for(output):
    """-> {a script: the changed files its tests were run for} of what a run gave."""
    return dict(line[len("the tests of "):].split(", run for ", 1) for line in output.split("\n") if line.startswith("the tests of "))


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("changed, run, counts", [
    (["docs/guide.md"], {"guide": "docs/guide.md"}, ["2 tests"]),
    (["tools/tides.py", "docs/notes.md"], {"tides": "tools/tides.py"}, ["2 tests"]),
    ([TEST_FIXTURES + "/guide.md"], {"guide": TEST_FIXTURES + "/guide.md"}, ["1 test"]),
    ([TEST_FOLDER + "/scripts/tides/test_tides.py"], {"tides": TEST_FOLDER + "/scripts/tides/test_tides.py"}, ["2 tests"]),
    ([TEST_FOLDER + "/pytest.ini"], {"guide": TEST_FOLDER + "/pytest.ini", "tides": TEST_FOLDER + "/pytest.ini"}, ["2 tests"] * 2),
    ([TEST_FIXTURES + "/index.md"], {}, []),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file", "tides-script", "tides-set-conftest", "tides-set-tests")
def test_tests_of_each_script_a_change_holds_a_file_of_are_run_and_no_others(fixtures, work, changed, run, counts):
    output, problems = dd.tests_run(make_test_set(work, fixtures, TIDES), changed)
    assert problems == []
    assert ran_for(output) == run
    assert "the checks of %s as a whole were made\n" % TEST_FOLDER in output
    assert re.findall(r"  (\d+ tests?), 0 failed", output) == counts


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
    output, problems = dd.tests_run(root, changed)
    assert output == said and problems == []


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_failing_test_is_named_with_what_it_reported_from_the_report(fixtures, work):
    root = make_test_set(work, fixtures, tests="guide-set-tests-one-failing")
    output, problems = dd.tests_run(root, ["docs/guide.md"])
    assert "  2 tests, 1 failed\n  FAILED %s\n" % FAILED in output and "two and two make four" in output
    assert "FAILED scripts.guide.test_guide::test_the_quay_is_named" not in output
    assert "passed scripts/guide/test_guide.py::test_the_quay_is_named" in output
    assert problems == [(dd.TESTS_RULE, "%s holds a test that fails: %s" % (GUIDE_TESTS, FAILED))]


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_failing_test_is_run_again_beside_a_pass_reused(fixtures, work):
    root = make_test_set(work, fixtures, tests="guide-set-tests-one-failing")
    _, problems = dd.tests_run(root, ["docs/guide.md"])
    retry, failures = dd.tests_run(root, ["docs/guide.md"])
    assert "1 executed, 1 reused" in retry and problems and failures == problems
    assert executed_cases(root / TEST_RUN) == [FAILED]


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


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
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
    output, problems = dd.tests_run(root, ["docs/guide.md"])
    assert problems == [(dd.TEST_REPORT_RULE, "%s/test_more.py could not be run: %s" % (GUIDE_SET, said))]
    assert "  2 tests, 0 failed\n" in output


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes("test-results-read-from-the-report")
@pytest.mark.reports("--check-tests")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_run_leaves_one_report_in_the_registered_schema_holding_each_test_with_its_time(fixtures, work):
    root = make_test_set(work, fixtures, tests="guide-set-tests-one-failing")
    output, problems = dd.tests_run(root, ["docs/guide.md"])
    assert problems == [(dd.TESTS_RULE, "%s holds a test that fails: %s" % (GUIDE_TESTS, FAILED))]
    report = ET.parse(root / TEST_RUN / "report.xml").getroot()
    assert dd.junit_problems(report) == []
    assert [case.attrib["name"] for case in report.iter("testcase")] == ["test_the_quay_is_named", "test_no_pier_is_named"]
    assert all(float(case.attrib["time"]) >= 0 for case in report.iter("testcase")) and len(list(report.iter("failure"))) == 1


@pytest.mark.action("--check-tests")
@pytest.mark.parametrize("tests, failures", [
    pytest.param("guide-set-tests", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")]),
    pytest.param("guide-set-tests-one-failing", [(dd.TESTS_RULE, "%s holds a test that fails: %s" % (GUIDE_TESTS, FAILED))],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_run_keeps_evidence_report_and_turn_in_its_own_folder(fixtures, work, tests, failures):
    # what a run cut off left in the run's folder, which the next run clears as it starts
    root = make_test_set(work, fixtures, {"walkers-notes": TEST_RUN + "/work/cut-off/notes.md"}, tests=tests)
    before = {path: text for path, text in held(root).items() if not path.startswith(TEST_RUN + "/")}
    _, problems = dd.tests_run(root, ["docs/guide.md"])
    assert problems == failures
    assert {path: text for path, text in held(root).items() if not path.startswith(TEST_RUN + "/")} == before
    assert sorted(p.name for p in (root / TEST_RUN).iterdir()) == ["evidence", "report.xml", spec_text.TEST_RUN_TURN]


# the runs of one project root taking turns at its run folder: each given a project of the guide's set of tests
TURNS = [pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings"),
         pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                           "guide-set-tests", "index-listing-one-file")]


def turns(test):
    return turn_inputs(pytest.mark.passes(test))


def turn_inputs(test):
    return pytest.mark.action("--check-tests")(turn_reads(test))


def turn_reads(test):
    for mark in reversed(TURNS):
        test = mark(test)
    return test


@turns
def test_empty_selection_and_reuse_preserve_the_completed_report(fixtures, work):
    root = make_test_set(work, fixtures)
    run = root / TEST_RUN
    first, errors = dd.tests_run(root, ["docs/guide.md"])
    assert not errors and "2 executed, 0 reused" in first
    original = (run / "report.xml").read_bytes()
    assert dd.tests_run(root, ["docs/notes.md"])[1] == []
    retry, errors = dd.tests_run(root, ["docs/guide.md"])
    assert not errors and "0 executed, 2 reused" in retry
    assert (run / "report.xml").read_bytes() == original


@turns
def test_a_pass_is_reused_whatever_identifiers_the_caller_runs_under(fixtures, work, monkeypatch):
    root = make_test_set(work, fixtures)
    assert "2 executed, 0 reused" in dd.tests_run(root, ["docs/guide.md"])[0]
    monkeypatch.setenv("TRACE_TOOL_CALL_ID", "second-invocation")
    monkeypatch.setenv("TRACE_THREAD_ID", "reviewer")
    monkeypatch.setenv("TRACE_SESSION_ID", "other-session")
    assert "0 executed, 2 reused" in dd.tests_run(root, ["docs/guide.md"])[0]


@turns
def test_manual_attempt_invalidates_only_its_case_across_design_folders(fixtures, work):
    root = make_test_set(work, fixtures)
    designs = [root / ".ai/plans/design-specs" / name for name in ("guide.md", "return.md")]
    for design in designs:
        assert not dd.tests_run(root, [GUIDE_TESTS], design=design)[1]
    node = "scripts/guide/test_guide.py::test_no_pier_is_named"
    marker = spec_text.manual_attempt(root, GUIDE_TESTS, node)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_bytes(b"interrupted")
    for design in designs:
        output, errors = dd.tests_run(root, [GUIDE_TESTS], design=design)
        assert not errors and "1 executed, 1 reused" in output
        assert executed_cases(dd.design_folder(design) / "tests") == ["scripts.guide.test_guide::test_no_pier_is_named"]


@turns
def test_pending_case_alone_runs_again(fixtures, work):
    root = make_test_set(work, fixtures)
    run = root / TEST_RUN
    assert not dd.tests_run(root, ["docs/guide.md"])[1]
    state = dd.read_results(run)
    node = "scripts/guide/test_guide.py::test_the_quay_is_named"
    state[node]["status"] = "pending"
    dd.write_results(run, state)
    retry, errors = dd.tests_run(root, ["docs/guide.md"])
    assert not errors and "1 executed, 1 reused" in retry
    assert executed_cases(run) == ["scripts.guide.test_guide::test_the_quay_is_named"]


@turns
def test_reused_outcomes_match_a_fresh_run(fixtures, work):
    root = make_test_set(work, fixtures)
    run = root / TEST_RUN
    assert not dd.tests_run(root, ["docs/guide.md"])[1]
    output, errors = dd.tests_run(root, ["docs/guide.md"])
    assert not errors and "0 executed, 2 reused" in output
    actual = {node: record["status"] for node, record in dd.read_results(run).items()}
    fresh, errors = dd.tests_run(root, ["docs/guide.md"], full=True)
    assert not errors and "2 executed, 0 reused" in fresh
    assert actual == {node: record["status"] for node, record in dd.read_results(run).items()}


@turns
def test_design_results_do_not_leak_into_other_runs(fixtures, work):
    root = make_test_set(work, fixtures)
    plans = root / ".ai/plans/design-specs"
    first, second = plans / "first.md", plans / "second.md"
    for design in (first, second):
        output, errors = dd.tests_run(root, ["docs/guide.md"], design=design)
        assert not errors and "2 executed, 0 reused" in output
        assert (dd.design_folder(design) / "tests/report.xml").is_file()
    assert not (root / TEST_RUN / "report.xml").exists()
    assert not (root / TEST_RUN / "evidence").exists()
    assert (root / TEST_RUN / spec_text.TEST_RUN_TURN).is_file()


PASSED = "scripts.guide.test_guide::test_the_quay_is_named"


def audited_with_one_failing(work, fixtures):
    """-> (the project's root, the audit's report, its assignment, the problems) of an audit's run of the guide's two
    cases, one of them failing."""
    root = make_test_set(work, fixtures, tests="guide-set-tests-one-failing")
    report = root / ".ai/tmp/audit-specs/guide.md"
    report.parent.mkdir(parents=True)
    manifest = json.loads(fixtures["guide-audit-assignment-of-two-cases"])
    assignment = report.with_suffix(".assignment.json")
    assignment.write_text(fixtures["guide-audit-assignment-of-two-cases"], encoding="utf8")
    audit = {"wanted": {PASSED, FAILED}, "manifest": manifest, "report": report, "assignment": dd.file_digest(assignment)}
    return root, report, manifest, dd.tests_run(root, [], audit=audit)[1]


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-audit-assignment-of-two-cases", "guide-set-tests-one-failing", "test-runner-conftest",
                   "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_audit_preserves_both_completed_siblings_when_one_fails(fixtures, work):
    _, report, _, problems = audited_with_one_failing(work, fixtures)
    assert problems and FAILED in problems[0][1]
    cases = json.loads(report.with_suffix(".cases.json").read_text(encoding="utf8"))["cases"]
    assert {name: row["status"] for name, row in cases.items()} == {PASSED: "passed", FAILED: "failed"}


@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-audit-assignment-of-two-cases", "guide-audit-report-of-its-case-results",
                   "guide-set-tests-one-failing", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "index-listing-one-file")
def test_failed_case_of_an_audit_asks_for_a_finding(fixtures, work):
    root, report, manifest, _ = audited_with_one_failing(work, fixtures)
    evidence = fixtures["guide-audit-report-of-its-case-results"].replace("CASES", report.with_suffix(".cases.json").read_text(encoding="utf8"))
    gaps = dd.case_evidence_gaps(report, evidence, manifest, {PASSED, FAILED}, root=root)
    assert gaps == ["guide: failed cases require a finding: " + FAILED]


LATER = pytest.mark.reads("design-script-test-runs.md", "guide-audit-assignment-of-a-later-revision")


def audited_from_a_pass(work, fixtures):
    """-> (what the audit's run printed, its assignment's file, the audit's bundle of results, a call giving whether the
    pass it took still proves its case over the inputs given or those it ran on) of an audit taking a pass an earlier
    run made."""
    root = make_test_set(work, fixtures)
    run = root / TEST_RUN
    assert not dd.tests_run(root, ["docs/guide.md"])[1]
    state = dd.read_results(run)
    node = next(iter(state))
    case = dd.runner_identity(node)
    report = root / ".ai/tmp/audit-specs/guide.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    assignment = report.with_suffix(".assignment.json")
    given = fixtures["guide-audit-assignment-of-a-later-revision"]
    assignment.write_text(given, encoding="utf8")
    audit = {"wanted": {case}, "manifest": json.loads(given), "report": report, "assignment": dd.file_digest(assignment)}
    output, errors = dd.tests_run(root, [], audit=audit)
    assert not errors
    bundle = json.loads(report.with_suffix(".cases.json").read_text(encoding="utf8"))

    def proven(inputs=state[node]["inputs"]):
        return dd.audit_proof_matches(root, report, case, bundle["cases"][case], {node: (inputs, set())}, state, run, {})
    return output, assignment, bundle, proven


@turns
@LATER
def test_audit_takes_a_pass_already_made_into_its_own_revision(fixtures, work):
    output, _, bundle, proven = audited_from_a_pass(work, fixtures)
    assert "0 executed, 1 reused" in output and bundle["revision"] == "later" and proven()


@pytest.mark.action("--check-audits")
@turn_reads
@LATER
@pytest.mark.reports
def test_pass_an_audit_took_proves_nothing_once_its_inputs_change(fixtures, work):
    assert not audited_from_a_pass(work, fixtures)[3]("changed")


@pytest.mark.action("--check-audits")
@turn_reads
@LATER
@pytest.mark.reports
def test_pass_an_audit_took_proves_nothing_once_its_assignment_changes(fixtures, work):
    _, assignment, _, proven = audited_from_a_pass(work, fixtures)
    assignment.write_text("changed", encoding="utf8")
    assert not proven()


@turns
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line-naming-the-south-quay")
def test_changed_fixture_runs_its_reader_again(fixtures, work):
    root = make_test_set(work, fixtures)
    assert not dd.tests_run(root, ["docs/guide.md"])[1]
    project(work, fixtures, {"fixture-file-of-one-line-naming-the-south-quay": TEST_FIXTURES + "/guide.md"})
    output, errors = dd.tests_run(root, [TEST_FIXTURES + "/guide.md"])
    assert not errors and "1 executed, 0 reused" in output
    assert executed_cases(root / TEST_RUN) == ["scripts.guide.test_guide::test_the_quay_is_named"]


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@turns
def test_pass_whose_evidence_is_corrupt_is_run_again(fixtures, work):
    root = make_test_set(work, fixtures)
    assert not dd.tests_run(root, ["docs/guide.md"])[1]
    for result in dd.read_results(root / TEST_RUN).values():
        (root / TEST_RUN / "evidence" / (result["xml"] + ".xml")).write_bytes(b"broken")
    output, errors = dd.tests_run(root, ["docs/guide.md"])
    assert not errors and "2 executed, 0 reused" in output


@turns
@pytest.mark.reads("design-script-test-runs.md", "ferry-departures")
@pytest.mark.parametrize("broken, fixed, count", [
    pytest.param(broken, fixed, count, marks=[pytest.mark.reads("design-script-test-runs.md", broken), pytest.mark.reads(source, fixed)])
    for broken, source, fixed, count in [("guide-set-tests-one-failing", "design-script-test-sets.md", "guide-set-tests", 2),
                                         ("ferry-teardown", "design-script-test-runs.md", "ferry-return", 1)]
])
def test_fix_to_a_file_of_tests_runs_that_files_cases_alone(work, fixtures, broken, fixed, count):
    changed = GUIDE_SET + "/test_second.py"
    root = make_test_set(work, fixtures, {"ferry-departures": GUIDE_SET + "/test_departures.py", broken: changed})
    assert dd.tests_run(root, ["docs/guide.md"])[1]
    before = dd.read_results(root / TEST_RUN)
    (root / changed).write_text(fixtures[fixed], encoding="utf-8")
    output, problems = dd.tests_run(root, [changed])
    assert not problems and "%d executed, 0 reused" % count in output
    after = dd.read_results(root / TEST_RUN)
    rerun = [key for key in after if after[key] != before.get(key)]
    assert len(rerun) == count and all(changed.endswith(key.split("::")[0]) for key in rerun)


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@turn_inputs
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "ferry-teardown")
def test_teardown_error_cannot_establish_pass(work, fixtures):
    root = make_test_set(work, fixtures, {"ferry-teardown": GUIDE_SET + "/test_return.py"})
    run = root / TEST_RUN
    output, problems = dd.tests_run(root, ["docs/guide.md"])
    failed = "scripts.guide.test_return::test_return"
    assert (dd.TESTS_RULE, "%s/test_return.py holds a test that fails: %s" % (GUIDE_SET, failed)) in problems
    assert "late arrival" in output
    state = dd.read_results(run)
    assert state["scripts/guide/test_return.py::test_return"]["status"] != "passed"


@turns
def test_edited_lookup_cannot_establish_pass(work, fixtures):
    root = make_test_set(work, fixtures)
    run = root / TEST_RUN
    assert not dd.tests_run(root, [GUIDE_TESTS])[1]
    state = dd.read_results(run)
    state[next(iter(state))]["inputs"] = "changed"
    (run / "evidence/index.json").write_text(json.dumps(state), encoding="utf8")
    assert not dd.read_results(run)


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@turn_inputs
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
def test_input_changed_as_runner_finished_is_not_credited(work, fixtures, monkeypatch):
    root = make_test_set(work, fixtures)
    invoke = dd.run_pytest
    def amend(root, folder, args, *rest):
        result = invoke(root, folder, args, *rest)
        if "--junitxml" in args:
            project(work, fixtures, {"guide-set-tests-one-failing": GUIDE_TESTS})
        return result
    monkeypatch.setattr(design_evidence, "run_pytest", amend)
    _, problems = dd.tests_run(root, [GUIDE_TESTS])
    assert any("inputs changed" in reason for _, reason in problems)
    assert {r["status"] for r in dd.read_results(root / TEST_RUN).values()} == {"pending"}


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@turn_inputs
@pytest.mark.reports
@pytest.mark.parametrize("rename", [False, True])
def test_lost_suite_reports_each_missing_action_outcome(work, fixtures, rename):
    root = committed(make_test_set(work, fixtures))
    declaration = GUIDE_SET + "/conftest.py"
    if rename:
        git(root, "mv", declaration, GUIDE_SET + "/disabled.py")
    else:
        for path in (declaration, GUIDE_TESTS):
            (root / path).unlink()
    changed = dd.uncommitted_changes(root)
    _, problems = dd.tests_run(root, changed)
    assert {why for _, why in problems if "--show-guide" in why} == {
        "the action --show-guide of guide is held by no test where it passes",
        "the action --show-guide of guide is held by no test where it reports"}


@turns
@pytest.mark.parametrize("change", ["tracked paths", "skill scripts"])
def test_repository_reader_depends_on_its_inventory(work, fixtures, change, monkeypatch):
    root = make_test_set(work, fixtures)
    sets = dd.script_test_suites(root)
    rows = [{"file": GUIDE_TESTS, "test": GUIDE_TESTS + "::reader", "reads": [],
             "script_checks": [], "repository": [change]}]
    tracked = {GUIDE_TESTS}
    monkeypatch.setattr(spec_text, "tracked", lambda root: tracked)
    before = dd.case_inputs(root, sets, rows)
    if change == "tracked paths":
        tracked.add("tools/guide.py")
    else:
        project(work, fixtures, {"guide-script": ".ai/skills/lib/guide.py"})
        assert before == dd.case_inputs(root, sets, rows)
        project(work, fixtures, {"guide-script": ".ai/skills/lib/spec-of-record/guides/guide.py"})
    assert before != dd.case_inputs(root, sets, rows)


@turns
def test_repository_reader_without_version_control_depends_on_every_file_of_the_project(work, fixtures, monkeypatch):
    root = make_test_set(work, fixtures)
    sets = dd.script_test_suites(root)
    rows = [{"file": GUIDE_TESTS, "test": GUIDE_TESTS + "::reader", "reads": [],
             "script_checks": [], "repository": ["tracked paths"]}]
    monkeypatch.setattr(spec_text, "tracked", lambda root: None)
    before = dd.case_inputs(root, sets, rows)
    assert before == dd.case_inputs(root, sets, rows)
    # no scope names data/, so the files a Revision is taken over leave it out
    project(work, fixtures, {"guide-script": "data/guide.txt"})
    assert before != dd.case_inputs(root, sets, rows)


@turn_inputs
@pytest.mark.reads("design-script-test-sets.md", "guide-script-importing-the-tides", "tides-script")
@pytest.mark.parametrize("module", ["tools/tides.py", ".ai/skills/lib/spec-of-record/tides.py"])
def test_a_module_a_script_imports_is_among_its_cases_inputs_though_no_set_names_it_and_once_deleted(work, fixtures, module):
    root = make_test_set(work, fixtures, {"tides-script": module})
    project(work, fixtures, {"guide-script-importing-the-tides": "tools/guide.py"})
    sets = dd.script_test_suites(root)
    assert module not in sets[0]["files"]
    rows = [{"file": GUIDE_TESTS, "test": GUIDE_TESTS + "::reader", "reads": [], "script_checks": [], "repository": []}]
    before = dd.case_inputs(root, sets, rows)
    (root / module).unlink()
    after = dd.case_inputs(root, sets, rows)
    # a run selects a case by the changed files among its inputs, and the deleted module is a changed file
    assert before != after and all(module in inputs[GUIDE_TESTS + "::reader"][1] for inputs in (before, after))


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
@turn_inputs
@pytest.mark.reports
@pytest.mark.reads("design-script-test-sets.md", "tides-set-conftest")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_edited_declaration_cannot_drop_surviving_actions(work, fixtures, kept_by):
    root = make_test_set(work, fixtures)
    if kept_by == "commit":
        committed(root)
    else:
        design = root / ".ai/plans/design-specs/guide.md"
        design.parent.mkdir(parents=True)
        design.write_text("**Status:** applying\n", encoding="utf-8")
        dd.keep_earlier(root, dd.design_folder(design) / dd.APPLYING_COPY)
    declaration = GUIDE_SET + "/conftest.py"
    project(work, fixtures, {"tides-set-conftest": declaration})
    gaps = dd.lost_coverage(root, [declaration], dd.script_test_suites(root), None)
    assert len(gaps) == 2 and all("--show-guide" in message for _, message in gaps)


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                   "guide-set-tests", "index-listing-one-file")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
def test_no_commit_uses_the_changed_child_in_the_apply_copy(work, fixtures, monkeypatch):
    root = make_test_set(work, fixtures)
    design = root / ".ai/plans/design-specs/guide.md"
    monkeypatch.setattr(design_documents_earlier, "last_commit", lambda root: None)
    dd.keep_files(root, dd.design_folder(design) / dd.APPLYING_COPY, dd.evidence_revision(root))
    project(work, fixtures, {"guide-set-tests-one-failing": GUIDE_TESTS})
    files = dd.report_stamp_files(root, "", "self-review", [("apply", 1, {})], design)
    assert files == [GUIDE_TESTS]


@turns
@pytest.mark.reads("design-script-test-sets.md", "tides-script", "tides-set-conftest", "tides-set-tests")
@pytest.mark.parametrize("original, replacement", [("tides-set-conftest", "guide-set-conftest"),
                                                   ("tides-set-tests", "guide-set-tests")])
def test_scope_reader_tracks_other_suites_even_without_a_path_change(work, fixtures, original, replacement):
    root = make_test_set(work, fixtures, TIDES)
    rows = [{"file": GUIDE_TESTS, "test": GUIDE_TESTS + "::reader", "reads": [],
             "script_checks": [], "repository": ["test placement"]}]
    before = dd.case_inputs(root, dd.script_test_suites(root), rows)
    project(work, fixtures, {replacement: TIDES[original]})
    assert before != dd.case_inputs(root, dd.script_test_suites(root), rows)


@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
@pytest.mark.parametrize("selected, finished, status, publish", [
    ([], set(), 0, False),
    ([1], {1}, 2, False),
    ([1, 2], {1}, 1, False),
    ([1], {1}, 1, True),
    ([1, 2], {1, 2}, 0, True),
])
def test_manual_publication_preserves_prior_output_until_completion(fixtures, work, selected, finished, status, publish):
    staged, report = work / "pending.xml", work / "report.xml"
    staged.write_text(fixtures["test-report-of-two-tests"], encoding="utf8")
    report.write_bytes(b"previous")
    new = staged.read_bytes()
    assert spec_text.publish_manual_report(staged, report, selected, finished, status) is publish
    assert report.read_bytes() == (new if publish else b"previous")


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
def test_failure_evidence_preserves_literal_parameter_escapes():
    issue = r"test_crossing[quay-\xa7] failed"
    findings = [{"Evidence": [{"Description": issue}]}]
    assert issue in list(dd.finding_texts(findings))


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


def recorded(fixtures, folder, process, started):
    """Record a process as a serving folder within `folder` records the process serving it."""
    serving = folder / search.PROCESS
    serving.mkdir(parents=True, exist_ok=True)
    address = fixtures["address-of-a-serving-process"].replace('"PID"', str(process.pid)).replace('"STARTED"', json.dumps(started))
    (serving / search.ADDRESS).write_text(address, encoding="utf-8")


@turns
def test_runs_of_one_project_root_started_at_once_each_give_what_it_gives_alone(fixtures, work):
    root = make_test_set(work, fixtures)
    alone = dd.tests_run(root, ["docs/guide.md"])
    both = [Running(lambda: dd.tests_run(root, ["docs/guide.md"])) for _ in range(2)]
    for running in both:
        running.join(300)
    assert alone[1] == []
    assert all(not r.result[1] and "0 executed, 2 reused" in r.result[0] for r in both)
    assert ET.parse(root / TEST_RUN / "report.xml").getroot() is not None


@turns
def test_a_run_started_while_another_of_its_root_runs_says_so_and_waits_for_it(fixtures, work, capsys):
    root = make_test_set(work, fixtures)
    other = spec_text.take_run_turn(root / TEST_RUN)
    waiting = Running(lambda: dd.tests_run(root, ["docs/guide.md"]))
    said, until = "", time.monotonic() + 120
    # the turn is freed only once the run says it waits: a loaded machine may take the run long to reach its turn
    while "waiting for it to end" not in said and waiting.is_alive() and time.monotonic() < until:
        time.sleep(0.2)
        said += capsys.readouterr().out
    assert waiting.is_alive() and not (root / TEST_RUN / "report.xml").exists()
    other.free()
    waiting.join(300)
    assert waiting.result[1] == [] and (root / TEST_RUN / "report.xml").is_file()
    assert "another run of this project's tests is going on; waiting for it to end" in said + capsys.readouterr().out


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
    said, until = "", time.monotonic() + 120
    # the mark is freed only once the run says it waits, as a loaded machine may take the run long to reach it
    while "is still going on" not in said and waiting.is_alive() and time.monotonic() < until:
        time.sleep(0.2)
        said += capsys.readouterr().out
    assert waiting.is_alive() and (root / TEST_RUN / "run-0").is_dir()
    mark.free()
    waiting.join(300)
    assert waiting.result[1] == [] and (root / TEST_RUN / "report.xml").is_file()
    assert "a run an earlier run of this project's tests started is still going on" in said + capsys.readouterr().out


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
@pytest.mark.reads("design-script-test-runs.md", "address-of-a-serving-process")
def test_a_run_ends_each_serving_process_an_earlier_run_left_and_leaves_another_project_roots_as_they_stand(fixtures, work):
    root, elsewhere = make_test_set(work / "here", fixtures), make_test_set(work / "elsewhere", fixtures)
    left, left_started = standing()
    theirs, theirs_started = standing()
    # the other root's run going on, holding its turn, and a process serving it standing within its run folder
    their_turn = spec_text.take_run_turn(elsewhere / TEST_RUN)
    recorded(fixtures, root / TEST_RUN / "run-0" / "served", left, left_started)
    recorded(fixtures, elsewhere / TEST_RUN / "run-0" / "served", theirs, theirs_started)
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


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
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
    _, problems = dd.tests_run(make_test_set(work, fixtures, placed, left_out=left_out), ["docs/guide.md"])
    assert [msg for rule, msg in problems if rule == dd.TESTS_RULE and msg.startswith(said)]


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_set_is_read_from_its_files_never_run(fixtures, work):
    root = make_test_set(work, fixtures)
    assert dd.script_test_suites(root) == [{"script": "guide", "folder": GUIDE_SET, "files": ("tools/guide.py", "docs/guide.md"), "actions_in": "tools/guide.py",
                                      "why": None, "tests": [GUIDE_TESTS]}]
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
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_runner_takes_no_pytest_setting_of_its_caller(fixtures, work, monkeypatch):
    monkeypatch.setenv("PYTEST_ADDOPTS", "--ignore=" + GUIDE_TESTS)
    monkeypatch.setenv("PYTEST_PLUGINS", "unavailable_optional_plugin")
    root = make_test_set(work, fixtures)
    rows, why = dd.collect_test_links(root, root / TEST_RUN)
    assert why is None and [row["file"] for row in rows] == [GUIDE_TESTS, GUIDE_TESTS]


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script",
    "guide-set-conftest", "guide-set-tests", "index-listing-one-file")
def test_runner_gives_what_each_test_names_and_runs_none(fixtures, work):
    root = make_test_set(work, fixtures)
    rows, why = dd.collect_test_links(root, root / TEST_RUN)
    assert why is None and rows == [
        {"test": "scripts/guide/test_guide.py::test_the_quay_is_named", "file": GUIDE_TESTS, "actions": ["--show-guide"], "script_checks": [],
         "ways": {"passes": []}, "reads": [["guide.md", "quay-line"]]},
        {"test": "scripts/guide/test_guide.py::test_no_pier_is_named", "file": GUIDE_TESTS, "actions": ["--show-guide"], "script_checks": [],
         "ways": {"reports": []}, "reads": []}]
    assert not list((root / TEST_RUN).rglob("report.xml"))


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings", "tests-file-of-no-python")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
    "index-listing-one-file")
def test_runner_that_cannot_find_the_tests_says_why(fixtures, work):
    root = make_test_set(work, fixtures, {"tests-file-of-no-python": GUIDE_SET + "/test_broken.py"})
    rows, why = dd.collect_test_links(root, root / TEST_RUN)
    assert rows is None and why.startswith("the runner could not find the tests, exit 2: ")


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
def test_report_is_read_test_by_test(fixtures, work):
    cases, root = dd.read_test_report(project(work, fixtures, {"test-report-of-two-tests": "report.xml"}) / "report.xml")
    assert root.tag == "testsuites" and cases == [
        {"test": "scripts.guide.test_guide::test_the_quay_is_named", "said": "", "time": "0.010", "outcome": "passed"},
        {"test": FAILED, "said": "AssertionError: two and two make four", "time": "0.030", "outcome": "failed",
         "attempts": [{"kind": "failure", "attributes": {"message": "AssertionError: two and two make four"},
                       "diagnostic": "AssertionError: two and two make four"}]}]


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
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


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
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


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--show-test-times")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
def test_times_of_the_last_run_are_shown_the_slowest_first(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"test-report-of-two-tests": TEST_RUN + "/report.xml"})
    assert acted(monkeypatch, root, dd.show_test_times, None) == 0
    assert capsys.readouterr().out == ("== show-test-times, 2 tests\n    0.03 s  failed  %s\n"
                                       "    0.01 s  passed  scripts.guide.test_guide::test_the_quay_is_named\n\n" % FAILED)


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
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


def test_run_stands_below_the_priority_of_a_persons_own_work_and_so_does_each_process_it_starts():
    assert spec_text.yield_the_machine() is True
    started = subprocess.run([sys.executable, "-c", OWN_PRIORITY], capture_output=True, text=True, **spec_text.background_worker())
    assert started.stdout.strip() == "below", started.stdout + started.stderr


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest", "guide-set-tests",
                   "index-listing-one-file", "test-skipped-for-a-closed-quay")
def test_a_selected_case_skipped_by_pytest_leaves_its_named_result_open(fixtures, work):
    path = GUIDE_SET + "/test_boarding.py"
    root = make_test_set(work, fixtures, {"test-skipped-for-a-closed-quay": path})
    output, problems = dd.tests_run(root, ["docs/guide.md"])
    assert len(problems) == 1 and problems[0][0] == dd.TESTS_RULE
    assert path + " holds a selected test that was skipped:" in problems[0][1]
    assert "SKIPPED " in output and "test_the_ferry_boards" in problems[0][1]
    report = ET.parse(dd.test_run_folder(root) / "report.xml").getroot()
    assert dd.junit_problems(report) == []
    assert report.find(f"testsuite[@name='{path}']").get("skipped") == "1"


@pytest.mark.parametrize("key, importer, expected", [
    pytest.param("tides-absolute", "tools/guide.py", {"tides/__init__.py", "tides/data/__init__.py", "tides/data/table.py"},
                 marks=pytest.mark.reads("design-script-test-sets.md", "tides-absolute")),
    pytest.param("tides-parent", "tides/data/table.py", {"tides/clock.py"},
                 marks=pytest.mark.reads("design-script-test-sets.md", "tides-parent")),
    pytest.param("tides-beyond-parent", "tides/data/table.py", set(),
                 marks=pytest.mark.reads("design-script-test-sets.md", "tides-beyond-parent")),
])
def test_shared_package_imports_track_each_initializer_and_relative_child(work, fixtures, key, importer, expected):
    from library_inputs import dependencies

    shared = ".ai/skills/lib/spec-of-record/"
    for path in ("tides/__init__.py", "tides/data/__init__.py", "tides/data/table.py",
                 "tides/clock.py", "../tides/data/table.py"):
        file = work / shared / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.touch()
    path = importer if importer.startswith("tools/") else shared + importer
    reached = dependencies(work, path, fixtures[key], shared)
    assert ".ai/skills/lib/tides/data/table.py" not in reached
    if expected:
        assert {shared + target for target in expected} <= reached
    else:
        assert not reached


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.parametrize("key, tag", [
    pytest.param("test-report-rerun-failure", "rerunFailure", marks=pytest.mark.reads("design-script-test-runs.md", "test-report-rerun-failure")),
    pytest.param("test-report-rerun-error", "rerunError", marks=pytest.mark.reads("design-script-test-runs.md", "test-report-rerun-error")),
    pytest.param("test-report-flaky-failure", "flakyFailure", marks=pytest.mark.reads("design-script-test-runs.md", "test-report-flaky-failure")),
    pytest.param("test-report-flaky-error", "flakyError", marks=pytest.mark.reads("design-script-test-runs.md", "test-report-flaky-error")),
])
def test_successful_retry_keeps_each_failed_attempt(work, fixtures, key, tag):
    report = project(work, fixtures, {key: "retry.xml"}) / "retry.xml"
    cases, _ = dd.read_test_report(report)
    assert cases[0]["outcome"] == "passed"
    assert [(a["kind"], a["diagnostic"]) for a in cases[0]["attempts"]] == [(tag, "first"), (tag, "second")]


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-test-runs.md", "test-report-both")
def test_failure_and_teardown_error_keep_separate_diagnostics(work, fixtures):
    report = project(work, fixtures, {"test-report-both": "failure.xml"}) / "failure.xml"
    cases, _ = dd.read_test_report(report)
    assert cases[0]["outcome"] == "failed"
    assert [item["diagnostic"] for item in cases[0]["attempts"]] == ["first", "second"]


# @canon-spec: specs/methodology/rule-checks/run.md § A Run § Script Checks [Name: test-results-read-from-the-report]
@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("design-script-test-runs.md", key))
    for key in ("inconsistent-test-total", "inconsistent-wrapper-total")
])
def test_a_suite_with_a_missing_failure_gives_no_pass_credit(work, fixtures, key):
    report = project(work, fixtures, {key: "run.xml"}) / "run.xml"
    cases, why = dd.read_test_report(report)
    assert cases is None and "inconsistent failures" in why

# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reads("design-script-test-runs.md", "test-report-rerun-failure")
@pytest.mark.parametrize("answered", [pytest.param(True, marks=pytest.mark.passes),
                                      pytest.param(False, marks=pytest.mark.reports)])
def test_a_later_pass_still_owes_each_comparison(work, fixtures, answered):
    from design_documents._test_runs import attempt_problems, failed_attempts
    design = work / ".ai/plans/design-specs/ferry.md"
    run = design_evidence.design_folder(design) / "tests"
    xml = project(work, fixtures, {"test-report-rerun-failure": "retry.xml"}) / "retry.xml"
    cases, _ = dd.read_test_report(xml)
    case = cases[0]
    evidence = {"xml": design_evidence.result_digest(xml.read_bytes()), "attempts": case["attempts"]}
    state = {case["test"]: {"status": case["outcome"], "failures": evidence}}
    design_evidence.write_results(run, state)
    design_evidence.write_results(run, state)
    design_evidence.write_results(run, {case["test"]: {"status": "passed"}})
    first, second = list(failed_attempts(run))
    checks = [{"Check": event[0], "Kind": "failed attempt",
               "Result": "Comparison passed before application. Resolution corrected the timing."}
              for event in (first, second) if answered or event is first]
    gaps = attempt_problems(design, {"records": {"Builder Checks": checks}})
    assert len(gaps) == int(not answered)
    if gaps:
        assert second[0] in gaps[0][1]
