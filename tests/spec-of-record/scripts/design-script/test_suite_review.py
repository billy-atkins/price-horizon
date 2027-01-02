"""The tests run as a self-review over applied work is validated: --stamp-settled-report runs the design script's
checks over the work and --check-tests over the design's changes, read from version control, writes what both
gave into the report's Script Output, and stamps the report only where no test fails, no check made with the run
reports and the report holds a Delivery Record for each of the
design's outcomes. Execution cases use a ferry design applied to the
guide, with the guide's set of tests and its own runner, all written as fixtures and committed, then the guide
changed."""
import re

import pytest

from design_script_set import (DESIGN, GUIDE_SET, TEST_FIXTURES, TEST_RUN, NAME, REPORTS, acted, applied_evidence, committed, design_documents as dd, held,
                               make_test_set, project)
import design_documents._settlement as design_documents_settlement
import design_documents._stamp_problems as design_documents_stamp_problems
import design_documents._tests_run as design_documents_tests_run
import spec_text


def runner_inputs(test):
    """Only a review that can reach execution needs the guide runner and its inputs."""
    marks = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings"),
              pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                  "index-listing-one-file")]
    for mark in marks:
        test = mark(test)
    return test


def with_runner(test):
    return pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")(runner_inputs(test))


SELF = REPORTS + "/self-review/1.md"
SEARCH_INDEX = ".ai/tmp/search-spec-of-record-scope/"
RAN = "$ --check-tests\nthe tests of guide, run for docs/guide.md\n$ python -B -m pytest " + GUIDE_SET + "/test_guide.py\n  2 tests, %d failed\n"
FAILS = "%s/test_guide.py holds a test that fails: scripts.guide.test_guide::test_no_pier_is_named" % GUIDE_SET


def paths(skill):
    """-> (where the design stands in a skill's plans folder, where its first self-review's report stands)."""
    return ".ai/plans/%s/%s.md" % (skill, NAME), ".ai/tmp/%s/%s/reports/self-review/1.md" % (skill, NAME)


def applied(work, fixtures, tests="guide-set-tests", design="ferry-design-applying", after=None, report="ferry-guide-review",
            skill="design-specs"):
    """-> the root of a project holding the guide's set of tests, its file of tests the fixture `tests` names, the
    guide and the design given in the skill's plans folder, committed; then the guide giving
    the first ferry, the self-review's report given, and what after maps."""
    at, report_at = paths(skill)
    root = committed(make_test_set(work, fixtures, {"island-guide": "docs/guide.md", design: at}, tests=tests))
    changes = {report: report_at, **(after or {})}
    if "docs/guide.md" not in changes.values():
        changes["guide-giving-the-first-ferry"] = "docs/guide.md"
    project(work, fixtures, changes)
    if report.endswith("-review"):
        name = report.removesuffix("-review")
        applied_evidence(root, report_at, fixtures[name + "-assignment"])
    return root


def stamped(monkeypatch, root, skill="design-specs"):
    """-> (the exit status of --stamp-settled-report of the self-review, the report's text after it)."""
    report_at = paths(skill)[1]
    code = acted(monkeypatch, root, dd.stamp_settled_report, report_at, plans=".ai/plans/" + skill)
    return code, (root / report_at).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("skill", ["design-specs", "implement-specs"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_report_is_stamped_where_the_tests_pass_their_output_and_the_works_in_it(fixtures, work, monkeypatch, skill):
    root = applied(work, fixtures, skill=skill)
    code, text = stamped(monkeypatch, root, skill)
    assert code == 0 and dd.report_stamp(text) is not None


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("skill", ["design-specs", "implement-specs"])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_passing_checks_preserve_work_and_test_output_order(fixtures, work, monkeypatch, skill):
    root = applied(work, fixtures, skill=skill)
    code, text = stamped(monkeypatch, root, skill)
    assert "$ --check-work %s\n== check-work %s\n\n0 findings new against the last commit, over 1 changed file\n" % (paths(skill)[0], NAME) in text
    assert RAN % 0 in text and "the checks of tests/spec-of-record as a whole were made\n" in text
    assert text.index("$ --check-changes-outside-steps") < text.index("$ --check-tests") < text.index("## Settlement")


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_report_stamped_again_reuses_each_pass_of_the_run_before(fixtures, work, monkeypatch):
    root = applied(work, fixtures)
    assert stamped(monkeypatch, root)[0] == 0
    status, repeat = stamped(monkeypatch, root)
    assert status == 0 and dd.report_stamp(repeat) is not None
    assert re.findall(r"\b(\d+)\s+(executed|reused)\b", repeat) == [("0", "executed"), ("2", "reused")]
    assert not (root / TEST_RUN / "report.xml").exists()


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_report_is_not_stamped_where_a_test_fails_the_tests_result_in_it(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, tests="guide-set-tests-one-failing")
    code, text = stamped(monkeypatch, root)
    out = capsys.readouterr().out
    assert code == 1 and "== stamp-settled-report, not stamped " + SELF in out and "%s: %s" % (SELF, FAILS) in out and dd.TESTS_RULE in out
    assert dd.report_stamp(text) is None and RAN % 1 + "  FAILED scripts.guide.test_guide::test_no_pier_is_named\n" in text


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_failed_stamp_preserves_design_bytes(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, tests="guide-set-tests-one-failing")
    before = (root / DESIGN).read_bytes()
    code, text = stamped(monkeypatch, root)
    assert (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-holding-no-test-where-it-reports")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_report_is_not_stamped_where_a_check_made_with_the_run_reports(fixtures, work, monkeypatch, capsys):
    code, text = stamped(monkeypatch, applied(work, fixtures, tests="guide-set-tests-holding-no-test-where-it-reports"))
    assert code == 1 and dd.report_stamp(text) is None
    assert SELF + ": the action --show-guide of guide is held by no test where it reports" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: tests-pass-at-the-self-review]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-and-notes-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-and-notes-assignment")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@with_runner
def test_no_test_starts_where_a_check_needing_none_reports(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, after={"notes-citing-nothing": TEST_FIXTURES + "/notes/agents.md"}, report="ferry-guide-and-notes-review")
    forbid_execution(monkeypatch)
    code, text = stamped(monkeypatch, root)
    assert code == 1 and dd.report_stamp(text) is None
    assert "test-independent checks failed, no tests started" in capsys.readouterr().out
    assert "$ --check-tests" not in text and "agents.md" in text and "exit 1" in text


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-spring-tides-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-spring-tides-assignment")
@runner_inputs
def test_no_test_is_run_where_the_designs_changes_hold_no_file_of_a_script(fixtures, work, monkeypatch):
    root = applied(work, fixtures, tests="guide-set-tests-one-failing", design="ferry-design-applying-to-the-guide-and-the-tides",
                   report="ferry-spring-tides-review", after={"island-guide": "docs/guide.md", "spring-tides-page": "docs/tides/spring.md"})
    code, text = stamped(monkeypatch, root)
    assert code == 0 and "$ --check-tests\nno changed file is a file of a script holding tests\n" in text and "test_guide" not in text


def forbid_execution(monkeypatch):
    def unexpected_run(*args, **kwargs):
        pytest.fail("a review that cannot run tests reached execution")

    monkeypatch.setattr(design_documents_tests_run, "tests_run", unexpected_run)


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
def test_self_review_before_the_apply_runs_no_test(fixtures, work, monkeypatch):
    forbid_execution(monkeypatch)
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "ferry-self-review-before-approval": SELF,
                                    "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md",
                                    "guide-giving-the-first-ferry": "docs/guide.md"})
    code, text = stamped(monkeypatch, root)
    assert code == 0 and dd.report_stamp(text) is not None and "check-tests" not in text


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_failed_scope_check_before_the_apply_prevents_a_stamp(fixtures, work, monkeypatch, capsys):
    forbid_execution(monkeypatch)
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "ferry-self-review-before-approval": SELF,
                                    "guide-giving-the-first-ferry": "docs/guide.md"})
    code, text = stamped(monkeypatch, root)
    assert code == 1 and dd.report_stamp(text) is None
    assert "proposal checks failed" in capsys.readouterr().out
    assert "exit 1" in text.split("$ --check-scope", 1)[1] and "check-tests" not in text


@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
def test_report_checked_apart_runs_no_test_and_writes_nothing(fixtures, work, monkeypatch, capsys):
    forbid_execution(monkeypatch)
    root = project(work, fixtures, {"ferry-design-applying": DESIGN, "guide-giving-the-first-ferry": "docs/guide.md",
                                    "ferry-guide-review": SELF})
    applied_evidence(root, SELF, fixtures["ferry-guide-assignment"])
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "test_guide" not in capsys.readouterr().out and not (root / TEST_RUN).exists()
    # the search the checks read through keeps its index among the working files, and nothing else is written
    assert {p: b for p, b in held(root).items() if not p.startswith(SEARCH_INDEX)} == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-self-review-report-missing-a-delivery-record")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
def test_applied_self_review_is_not_stamped_where_an_outcome_has_no_delivery_record(fixtures, work, monkeypatch, capsys):
    forbid_execution(monkeypatch)
    root = project(work, fixtures, {"ferry-design-applying": DESIGN,
                                    "guide-giving-the-first-ferry": "docs/guide.md",
                                    "ferry-self-review-report-missing-a-delivery-record": SELF})
    applied_evidence(root, SELF, fixtures["ferry-guide-assignment"])
    code, text = stamped(monkeypatch, root)
    out = capsys.readouterr().out
    assert code == 1 and dd.report_stamp(text) is None
    assert "Frame Outcome crossing-planned-from-the-guide has no Delivery Record naming a place" in out


def negative_review(test):
    test = pytest.mark.reads("design-script-designs.md", "ferry-design-applying-after-a-post-apply-round-and-a-pass")(test)
    test = pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")(test)
    return pytest.mark.reads("design-script-settled.md", "review-taken-up-and-settled")(test)


def unsuccessful(fixtures, work, monkeypatch, capsys, root=None, review="review-taken-up-and-settled"):
    # Isolate the stamp and log protocol from review layout. Use the settled
    # fixture's implementation flaw, parsed again from the file at append.
    path = REPORTS + "/self-review/3.md"
    if root is None:
        root = applied(work, fixtures, design="ferry-design-applying-after-a-post-apply-round-and-a-pass", report=review)
    project(work, fixtures, {review: path})

    def settled(root, design, text, kind, n, **kwargs):
        report = dd.load_report(design, kind, n)
        report["checked_text"] = spec_text.read(root / path)
        return [], report

    monkeypatch.setattr(design_documents_settlement, "entry_report_problems", settled)
    assert acted(monkeypatch, root, dd.stamp_settled_report, path) == 1
    assert "semantic findings remain" in capsys.readouterr().out
    receipt = (root / path).with_suffix(".unsuccessful")
    return root, path, receipt


@negative_review
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@with_runner
def test_unsuccessful_pass_cannot_be_replaced_before_append(fixtures, work, monkeypatch, capsys):
    root, path, receipt = unsuccessful(fixtures, work, monkeypatch, capsys)
    original = receipt.read_bytes()
    project(work, fixtures, {"island-guide": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.stamp_settled_report, path) == 1
    assert "completed unsuccessful pass changed" in capsys.readouterr().out
    assert receipt.read_bytes() == original


@negative_review
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports
@with_runner
def test_log_refuses_a_pass_with_changed_inputs(fixtures, work, monkeypatch, capsys):
    root, path, _ = unsuccessful(fixtures, work, monkeypatch, capsys)
    project(work, fixtures, {"island-guide": "docs/guide.md"})
    entry = [DESIGN, "self-review", "Model=a model", "Effort=medium"]
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, entry) == 1
    assert path + " holds no stamp" in capsys.readouterr().out
    assert (root / DESIGN).read_bytes() == before


@negative_review
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry")
@pytest.mark.reports("--log-entry", "--stamp-settled-report")
@with_runner
def test_log_counts_an_unsuccessful_pass_once(fixtures, work, monkeypatch, capsys):
    root, _, _ = unsuccessful(fixtures, work, monkeypatch, capsys)
    entry = [DESIGN, "self-review", "Model=a model", "Effort=medium"]
    assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    assert acted(monkeypatch, root, dd.log_entry, entry) != 0
    assert dd.unsuccessful_passes(dd.log_entries(spec_text.read(root / DESIGN))) == 1


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@with_runner
def test_retry_keeps_the_failed_execution_while_awaiting_the_finding(fixtures, work, monkeypatch):
    root = applied(work, fixtures, tests="guide-set-tests-one-failing")
    monkeypatch.setattr(design_documents_stamp_problems, "proving_fixes", lambda entries: True)
    code, before = stamped(monkeypatch, root)
    assert code == 1 and RAN % 1 in before
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: pytest.fail("repeated failed attempt"))
    code, after = stamped(monkeypatch, root)
    assert code == 1 and dd.report_stamp(after) is None
    assert after.split("$ --check-tests", 1)[1] == before.split("$ --check-tests", 1)[1]


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-test-runs.md", "guide-set-tests-one-failing")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-guide-review")
@pytest.mark.reads("audit-case-evidence.md", "ferry-guide-assignment")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@with_runner
def test_failed_attempt_keeps_inputs_from_before_execution(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, tests="guide-set-tests-one-failing")
    monkeypatch.setattr(design_documents_stamp_problems, "proving_fixes", lambda entries: True)
    run = dd.tests_run

    def change_during_run(*args, **kwargs):
        result = run(*args, **kwargs)
        project(work, fixtures, {"walkers-notes": "docs/guide.md"})
        return result

    monkeypatch.setattr(design_documents_tests_run, "tests_run", change_during_run)
    assert stamped(monkeypatch, root)[0] == 1
    assert "reviewed inputs changed while testing" in capsys.readouterr().out
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: pytest.fail("repeated failed attempt"))
    assert stamped(monkeypatch, root)[0] == 1
    assert "restore the original failure record and inputs" in capsys.readouterr().out
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md"})
    assert stamped(monkeypatch, root)[0] == 1
    assert "unsuccessful attempt must be accounted for" in capsys.readouterr().out
