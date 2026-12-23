"""The project a design is worked in: its last commit, the files it holds changed, the audits its design owes, what
a Refactor and Refine cycle changed in it, its citations' links and its constructs, each action called in a project
of fixtures, under version control where the action reads its last commit."""
from pathlib import Path
import re
import runpy

import pytest

from design_script_set import DESIGN, NAME, TRIAGE, acted, audit_response, committed, design_documents as dd, git, held, project

GUIDE = {"island-guide": "docs/guide.md"}


@pytest.mark.action("--check-cited-headings")
@pytest.mark.passes
@pytest.mark.parametrize("now", [pytest.param("guide-ferry-retitled-beside-a-harbor",
    marks=pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")), None])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_applying_designs_citations_are_read_at_the_last_commit(fixtures, work, monkeypatch, capsys, now):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying": DESIGN}))
    if now:
        project(work, fixtures, {now: "docs/guide.md"})
    else:
        (root / "docs/guide.md").unlink()
    assert acted(monkeypatch, root, dd.check_cited_headings, DESIGN) == 0
    assert "1 citation, 0 broken" in capsys.readouterr().out


@pytest.mark.action("--check-cited-headings")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "harbor-cited-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-ferry-retitled-beside-a-harbor")
def test_applying_design_citing_a_heading_its_apply_wrote_is_reported(fixtures, work, monkeypatch, capsys):
    at = ".ai/plans/design-specs/harbor-cited.md"
    root = committed(project(work, fixtures, {**GUIDE, "harbor-cited-applying": at}))
    project(work, fixtures, {"guide-ferry-retitled-beside-a-harbor": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_cited_headings, at) == 1
    out = capsys.readouterr().out
    assert "BROKEN" in out and "§ The Harbor" in out and "1 broken" in out


@pytest.mark.action("--check-changed-files")
@pytest.mark.passes
@pytest.mark.parametrize("design, beside, marked", [
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides", {}, None, marks=pytest.mark.reads("design-script-designs.md",
        "ferry-design-applying-to-the-guide-and-the-tides")),
    pytest.param("ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit", {"notes-citing-nothing": "docs/notes.md"},
     "docs/notes.md\n  changed outside the steps' bound, the user's edit", marks=[pytest.mark.reads("design-script-designs.md",
         "ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit"), pytest.mark.reads("design-script-pages.md",
         "notes-citing-nothing")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
def test_files_changed_within_the_steps_bound_or_named_by_the_log_pass(fixtures, work, monkeypatch, capsys, design, beside, marked):
    root = committed(project(work, fixtures, {**GUIDE, design: DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "spring-tides-page": "docs/tides/spring.md", **beside})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== check-changed-files %s\n0 problems" % NAME in out and (marked is None or marked in out)


@pytest.mark.action("--check-changed-files")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_file_changed_outside_the_steps_bound_that_no_entry_names_is_reported(fixtures, work, monkeypatch, capsys):
    root = committed(project(work, fixtures, {**GUIDE, "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    assert "docs/notes.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changed-files")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-to-the-guide-and-the-tides")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page", "notes-citing-nothing")
def test_standing_file_under_a_directory_created_under_that_no_step_names_is_reported(fixtures, work, monkeypatch, capsys):
    # the tides folder a step's What names as created under already holds the spring page, which no step names
    root = committed(project(work, fixtures, {**GUIDE, "spring-tides-page": "docs/tides/spring.md",
                                              "ferry-design-applying-to-the-guide-and-the-tides": DESIGN}))
    project(work, fixtures, {"notes-citing-nothing": "docs/tides/spring.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    assert "docs/tides/spring.md\n  changed outside the steps' bound, and no entry of the log names it" in capsys.readouterr().out


@pytest.mark.action("--check-changed-files")
@pytest.mark.passes
@pytest.mark.reports
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-fares.md", "fares-fares", "fares-crossing")
def test_steps_changing_standing_files_in_one_folder_read_each_within_and_another_outside(fixtures, work, monkeypatch, capsys):
    # the shape a design stating its files twice left: its steps change the guide and the notes in one folder and
    # state them nowhere else, and the fares beside them in that folder no step names
    root = committed(project(work, fixtures, {**GUIDE, "walkers-notes": "docs/notes.md", "fares-fares": "docs/fares.md",
                                              "ferry-design-applying-to-the-guide-and-the-notes": DESIGN}))
    project(work, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md", "notes-citing-nothing": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 0
    assert "== check-changed-files %s\n0 problems" % NAME in capsys.readouterr().out
    project(work, fixtures, {"fares-crossing": "docs/fares.md"})
    assert acted(monkeypatch, root, dd.check_changed_files, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/fares.md\n  changed outside the steps' bound, and no entry of the log names it" in out
    assert "docs/guide.md" not in out and "docs/notes.md" not in out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.parametrize("design", [
    pytest.param(design, marks=pytest.mark.reads("design-script-designs.md", design))
    for design in [
        "ferry-design-applying-its-audit-bypassed",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_run_or_bypassed_since_the_apply_passes(fixtures, work, monkeypatch, capsys, design):
    assert acted(monkeypatch, project(work, fixtures, {**GUIDE, design: DESIGN}), dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


def audit_inventory(work, fixtures, report="ferry-report-complete", assignment="ferry-assignment-complete",
                    trial="ferry-trial-complete", *, catalog=True):
    files = {**GUIDE, "ferry-design-applying-its-audit-run": DESIGN,
             "ferry-coverage-triage": TRIAGE, "ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json"}
    if catalog:
        files["ferry-reading-catalog"] = dd.spec_text.READING_CHECKS
    root = project(work, fixtures, files)
    folder = root / ".ai/tmp/audit-specs"
    folder.mkdir(parents=True)
    revision = dd.evidence_revision(root)
    for key, name in [(report, "ferry.md"), (assignment, "ferry.assignment.json"), (trial, "ferry.trial.json")]:
        if key:
            (folder / name).write_text(fixtures[key].replace("REVISION", revision), encoding="utf-8")
    return root


def check_acceptance(root, monkeypatch, capsys, diagnostic):
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    output = capsys.readouterr().out
    problems = [line.strip() for line in output.splitlines() if line.startswith("  ")]
    assert problems and all("the specs audit" in line for line in problems), output
    if diagnostic is None:
        # The full report reconciles. Only the independent targeted audit is outstanding.
        assert len(problems) == 1 and "targeted audit" in problems[0], output
        assert re.search(r"\b(neither|not|missing|outstanding|required)\b", problems[0]), output
        return

    assert all("audit-requested-1" in line and ".ai/tmp/audit-specs/ferry.md" in line for line in problems), output
    # Each tuple identifies one problem by its unit or case and the reason for refusal.
    assert len(problems) == len(diagnostic), output
    for parts in diagnostic:
        matches = [line for line in problems if all(part in line for part in parts)]
        assert len(matches) == 1, (parts, output)
        problems.remove(matches[0])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-complete")
@pytest.mark.parametrize("ending", [pytest.param(b"\r", id="cr"), pytest.param(b"\r\n", id="crlf")])
def test_inventory_ignores_changes_of_line_endings(fixtures, work, monkeypatch, capsys, ending):
    root = audit_inventory(work, fixtures)
    guide = root / "docs/guide.md"
    guide.write_bytes(guide.read_bytes().replace(b"\n", ending))
    check_acceptance(root, monkeypatch, capsys, None)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-complete")
@pytest.mark.reads("search-heron-project.md", "heron-spec")
def test_inventory_rejects_a_changed_source(fixtures, work, monkeypatch, capsys):
    root = audit_inventory(work, fixtures)
    (root / "docs/guide.md").write_text(fixtures["heron-spec"], encoding="utf-8")
    check_acceptance(root, monkeypatch, capsys, [("assignment", "scope", "revision")])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-complete")
def test_inventory_requires_the_reading_catalog(fixtures, work, monkeypatch, capsys):
    root = audit_inventory(work, fixtures, catalog=False)
    check_acceptance(root, monkeypatch, capsys, [("Specification Reading Checks", "required evidence", "semantic-check-methods/specification-reading-checks.md")])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.parametrize("expected, report, assignment, trial", [
    pytest.param(expected, report, assignment, trial, id=case,
                 marks=[outcome, pytest.mark.reads("audit-case-evidence.md", *[key for key in (report, assignment, trial) if key])])
    for case, expected, outcome, report, assignment, trial in [
        ("partial", [("schedule", "Examined", "missing", "guide"), ("schedule", "Examined", "missing", "compare schedules")], pytest.mark.reports,
         "ferry-report-partial", "ferry-assignment-complete", "ferry-trial-complete"),
        ("omit-both", [("schedule", "inventory", "missing", "compare schedules")], pytest.mark.reports,
         "ferry-report-omit-both", "ferry-assignment-complete", "ferry-trial-complete"),
        ("added-unit", [("schedule", "unassigned", "pier")], pytest.mark.reports,
         "ferry-report-added-unit", "ferry-assignment-complete", "ferry-trial-complete"),
        ("repeated-unit", [("repeated", "inventory", "schedule"),
                           ("schedule", "repeated", "Required Evidence"), ("schedule", "repeated", "Examined")], pytest.mark.reports,
         "ferry-report-repeated-unit", "ferry-assignment-complete", "ferry-trial-complete"),
        ("foreign-eval", [("Scope membership", "unrelated", "ferry-time")], pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-foreign-eval", "ferry-trial-complete"),
        ("undeclared-case", [("undeclared", "another-ferry"), ("missing", "completed", "another-ferry")], pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-undeclared-case", "ferry-trial-complete"),
        ("failed-unreported", [("schedule", "failed", "finding", "ferry-time")], pytest.mark.reports,
         "ferry-report-failed-unreported", "ferry-assignment-complete", "ferry-trial-failed-unreported"),
        ("failed-reported", None, pytest.mark.reports,
         "ferry-report-failed-reported", "ferry-assignment-complete", "ferry-trial-failed-unreported"),
        ("blank-grade", [("execution evidence", "missing", "ferry-time")], pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-blank-grade"),
        ("duplicate-case-key", [("stale", "Case Results")], pytest.mark.reports,
         "ferry-report-duplicate-case-key", "ferry-assignment-complete", "ferry-trial-complete"),
        ("omit-eval", [("schedule", "missing", "declared", "ferry-time")], pytest.mark.reports,
         "ferry-report-omit-eval", "ferry-assignment-omit-eval", "ferry-trial-complete"),
        ("skipped", [("missing", "completed", "ferry-time")], pytest.mark.reports,
         "ferry-report-skipped", "ferry-assignment-complete", "ferry-trial-complete"),
        ("missing-receipt", [("execution evidence", "missing", "ferry-time")], pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-complete", None),
        ("missing-results", [("stale", "Case Results")], pytest.mark.reports,
         "ferry-report-missing-results", "ferry-assignment-complete", "ferry-trial-complete"),
        ("comparison", [("schedule", "Examined", "missing", "compare schedules")], pytest.mark.reports,
         "ferry-report-comparison", "ferry-assignment-complete", "ferry-trial-complete"),
        ("missing", [("missing", "audit run")], pytest.mark.reports,
         None, "ferry-assignment-complete", "ferry-trial-complete"),
    ]
])
def test_audit_reconciles_the_report_against_its_inventory(fixtures, work, monkeypatch, capsys, expected, report, assignment, trial):
    root = audit_inventory(work, fixtures, report, assignment, trial)
    check_acceptance(root, monkeypatch, capsys, expected)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-run")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog", "ferry-assignment-complete", "ferry-trial-complete")
@pytest.mark.parametrize("report, diagnostic", [
    pytest.param("ferry-report-complete", None, marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete")]),
    pytest.param("ferry-report-reworded", None, marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-reworded")]),
    pytest.param("ferry-report-prose-only", [("schedule", "invalid", "Examined")],
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-prose-only")]),
    pytest.param("ferry-report-conflicting-examined", [("schedule", "repeated", "evidence field"), ("missing", "judgment", "schedule")],
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-conflicting-examined")]),
])
def test_audit_acceptance_rereads_the_writers_saved_evidence(fixtures, work, monkeypatch, capsys, report, diagnostic):
    root = project(work, fixtures, {**GUIDE, "ferry-design-applying-its-audit-run": DESIGN,
                   "ferry-reading-catalog": dd.spec_text.READING_CHECKS,
                   "ferry-coverage-triage": TRIAGE,
                   "ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json"})
    run = root / ".ai/tmp/audit-specs/ferry.md"
    run.parent.mkdir(parents=True)
    assignment = run.with_suffix(".assignment.json")
    revision = dd.evidence_revision(root, ["documentation"])
    for key, file in [(report, run), ("ferry-assignment-complete", assignment),
                      ("ferry-trial-complete", run.with_suffix(".trial.json"))]:
        file.write_text(fixtures[key].replace("REVISION", revision), encoding="utf-8")
    before = run.read_bytes(), assignment.read_bytes()
    entry = Path(dd.__file__).resolve().parents[1] / "audit-specs/scripts/audit-specs.py"
    writer = runpy.run_path(str(entry))["main"]
    status = writer(["audit-specs.py", "--root", str(root), "--sub-scope", "documentation", "--check-report", str(run)])
    assert status == int(diagnostic is not None), capsys.readouterr().out
    capsys.readouterr()
    check_acceptance(root, monkeypatch, capsys, diagnostic)
    assert (run.read_bytes(), assignment.read_bytes()) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
@pytest.mark.parametrize("revision, expected", [
    pytest.param("pytest", ["execution evidence disagrees or is missing"], marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "quay-assignment-pytest", "quay-results-pytest-xml")]),
    pytest.param("next", ["execution evidence disagrees or is missing"], marks=[pytest.mark.reports, pytest.mark.reads(
        "audit-case-evidence.md", "quay-assignment-next", "quay-results-next-xml")]),
])
def test_audit_requires_execution_proof_even_for_xml_naming_the_audited_revision(fixtures, work, revision, expected):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.xml").write_text(fixtures["test-report-of-two-tests"], encoding="utf-8")
    manifest = json.loads(fixtures["quay-assignment-" + revision])
    report = fixtures["quay-results-" + revision + "-xml"]
    gaps = dd.case_evidence_gaps(work / "audit.md", report, manifest)
    assert gaps == [reason + ": " + case for reason in expected]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.parametrize("assigned, expected", [
    pytest.param({"arrival": ["ferry"], "departure": ["ferry"]}, [], marks=pytest.mark.passes),
    pytest.param({"arrival": ["ferry"], "fares": ["ferry"]},
     ["departure: missing script case: ferry", "fares: unrelated script case: ferry"], marks=pytest.mark.reports),
])
def test_each_check_receives_the_script_case_that_exercises_it(assigned, expected):
    assert dd.script_assignment_gaps({"ferry": {"arrival", "departure"}}, assigned) == expected


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "quay-passing-grade", "quay-assignment-pytest", "quay-results-pytest-json")
def test_a_collected_script_case_requires_the_pytest_result(work, fixtures):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.json").write_text(fixtures["quay-passing-grade"], encoding="utf-8")
    assigned = json.loads(fixtures["quay-assignment-pytest"])
    assert dd.case_evidence_gaps(work / "audit.md", fixtures["quay-results-pytest-json"], assigned, {case}) == [
        "missing JUnit result for collected script case: " + case]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("design-script-test-runs.md", "test-report-of-two-tests")
@pytest.mark.reads("audit-case-evidence.md", "quay-assignment-pytest", "quay-results-pytest-xml")
def test_declared_eval_requires_its_grade_even_when_a_runner_case_has_the_same_name(work, fixtures):
    import json
    case = "scripts.guide.test_guide::test_the_quay_is_named"
    (work / "run.xml").write_text(fixtures["test-report-of-two-tests"], encoding="utf-8")
    assigned = json.loads(fixtures["quay-assignment-pytest"])
    assert dd.case_evidence_gaps(work / "audit.md", fixtures["quay-results-pytest-xml"], assigned, eval_cases={case}) == [
        "missing graded trial for declared eval case: " + case]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-case-evidence.md", "ferry-empty-schedule-reading")
def test_empty_reading_needs_independent_evidence_that_the_method_has_no_units(work, fixtures):
    report = fixtures["ferry-empty-schedule-reading"].replace("REVISION", dd.evidence_revision(work))
    assert dd.evidence_gaps(work, report, {"documentation"}, {"schedule": set()}, {"schedule"}) == []
    assert "schedule: inventory missing guide" in dd.evidence_gaps(work, report, {"documentation"}, {"schedule": {"guide"}})


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees", "harbor-moorings", "harbor-nightly-fees")
def test_a_changed_source_owes_its_index_comparison(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "harbor-moorings": "specs/moorings.md", "harbor-nightly-fees": "specs/fees/nightly.md"})
    assert search.summary_reading_units(root, {"specs/moorings.md"}) == {"specs/index.md -> specs/moorings.md"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-route-diagram")
def test_diagram_currency_follows_a_changed_source_back_to_the_diagram(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "ferry-route-diagram": "specs/moorings.md", "island-guide": "specs/fees/nightly.md"})
    assert search.diagram_reading_units(root, {"specs/fees/nightly.md"}) == {
        "specs/moorings.md § Crossing", "specs/moorings.md § Crossing -> specs/fees/nightly.md § The Ferry"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide")
@pytest.mark.reads("audit-canon-spec-annotations.md", "loaves-spec-of-a-script-check")
def test_skill_form_reads_the_section_that_owns_a_check(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "loaves-spec-of-a-script-check": "specs/moorings.md"})
    assert search.skill_form_units(root, set(), set(), True) == {"specs/moorings.md § Proving"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-indexes.md", "index-including-the-bread-workflow")
@pytest.mark.reads("audit-canon-spec-annotations.md", "bread-workflow-check-roles")
@pytest.mark.parametrize("full_run", [False, True])
def test_skill_form_includes_each_role_at_the_workflow_home(work, fixtures, full_run):
    import search
    home = "specs/methodology/design-workflow/design-refactor-refine.md"
    root = project(work, fixtures, {"index-including-the-bread-workflow": "specs/index.md", "bread-workflow-check-roles": home})
    section = home + " § Bread Workflow § Check Roles"
    assert search.skill_form_units(root, set(), {home}, full_run) == {
        home, section, section + " [Check: shaping]", section + " [Check: proving]"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.parametrize("design", [
    pytest.param(design, marks=pytest.mark.reads("design-script-designs.md", design))
    for design in [
        "ferry-design-applying",
        "ferry-design-applying-again-after-its-audit-bypassed",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_owed_since_the_last_apply_is_reported(fixtures, work, monkeypatch, capsys, design):
    assert acted(monkeypatch, project(work, fixtures, {**GUIDE, design: DESIGN}), dd.check_audits, DESIGN) == 1
    assert "neither run nor bypassed since the last apply entry: the specs audit" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-audit-bypassed")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("search-commits.md", "stack-naming-the-code-root-src")
@pytest.mark.reads("search-heron-project.md", "heron-function")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_specs_bypass_leaves_the_code_audit_due(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-applying-its-audit-bypassed": DESIGN,
                   "island-guide": "docs/guide.md", "stack-naming-the-code-root-src": "specs/application/technical/stack.md"})
    committed(root)
    project(work, fixtures, {"heron-function": "src/ferry.py", "guide-giving-the-first-ferry": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    output = capsys.readouterr().out
    assert "neither run nor bypassed since the last apply entry: the code audit" in output
    assert "the specs audit" not in output


@pytest.mark.action("--show-refactor-and-refine-of-existing-specs")
@pytest.mark.passes
@pytest.mark.parametrize("then, now, counted, lines", [
    pytest.param("birds-spec", "birds-spec-repeating-the-heron", "1 repeated, 1 lost, 1 new",
     ["repeated   The heron stands in the reeds at dusk and waits.\n           in specs/birds.md",
      "lost       The egret wades the shallows at first light alone.\n", "new        A crane flies over.\n"],
          marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-repeating-the-heron"),
          pytest.mark.reads("design-script-pages.md", "birds-spec")]),
    pytest.param("birds-spec-carrying-links", None, "0 repeated, 0 lost, 0 new", [], marks=pytest.mark.reads("design-script-pages.md",
        "birds-spec-carrying-links")),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-and-a-crane", "0 repeated, 0 lost, 1 new",
     ["new        A crane flies over.\n           in specs/birds.md"], marks=[pytest.mark.reads("design-script-pages-changed.md",
         "birds-spec-carrying-links-and-a-crane"), pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
    pytest.param("birds-spec-carrying-links", "birds-spec-carrying-links-its-egret-at-dusk", "0 repeated, 1 lost, 2 new",
     ["lost       The egret wades the shallows at first light, far from the reeds of `specs/birds.md § The Heron`."],
         marks=[pytest.mark.reads("design-script-pages-changed.md", "birds-spec-carrying-links-its-egret-at-dusk"),
         pytest.mark.reads("design-script-pages.md", "birds-spec-carrying-links")]),
])
def test_refactor_and_refine_shows_each_line_repeated_lost_and_new(fixtures, work, monkeypatch, capsys, then, now, counted, lines):
    root = committed(project(work, fixtures, {then: "specs/birds.md"}))
    if now:
        project(work, fixtures, {now: "specs/birds.md"})
    assert acted(monkeypatch, root, dd.show_refactor_and_refine_of_existing_specs, "HEAD") == 0
    out = capsys.readouterr().out
    assert "== show-refactor-and-refine-of-existing-specs since HEAD" in out and counted in out
    assert all(line in out for line in lines) and "](/specs/birds.md" not in out


@pytest.mark.action("--show-refactor-and-refine-of-existing-specs")
@pytest.mark.reports
@pytest.mark.parametrize("versioned, baseline, said", [
    (True, "no-such-commit", "no such commit: no-such-commit"),
    (False, "HEAD", "run it from the repository's root"),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_refactor_and_refine_refuses_what_it_cannot_read(fixtures, work, monkeypatch, capsys, versioned, baseline, said):
    root = project(work, fixtures, GUIDE)
    if versioned:
        committed(root)
    assert acted(monkeypatch, root, dd.show_refactor_and_refine_of_existing_specs, baseline) == 2
    assert said in capsys.readouterr().err


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_link_a_citation_lacks_is_written(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "1 files changed" in capsys.readouterr().out
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in (root / "docs/notes.md").read_text(encoding="utf-8")


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.parametrize("track_host", [False, True])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_link_requires_a_tracked_target(fixtures, work, monkeypatch, track_host):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry": "docs/notes.md"})
    git(root, "init", "-q")
    if track_host:
        git(root, "add", "docs/notes.md")
    notes = root / "docs/notes.md"
    original = notes.read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert notes.read_bytes() == original

    git(root, "add", "docs/guide.md")
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "[`docs/guide.md § The Ferry`](/docs/guide.md#the-ferry)" in notes.read_text(encoding="utf-8")


@pytest.mark.action("--refresh-links")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-pilot-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_directory_link_requires_a_tracked_descendant(fixtures, work, monkeypatch):
    root = committed(project(work, fixtures, {"notes-citing-the-pilot-skill": "docs/notes.md"}))
    guide = ".ai/skills/pilot/references/guide.md"
    project(work, fixtures, {"island-guide": guide})
    document = "specs/methodology/pilotage/signals.md"
    project(work, fixtures, {"island-guide": document})
    notes = root / "docs/notes.md"
    original = notes.read_bytes()
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert notes.read_bytes() == original

    git(root, "add", guide, document)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    linked = notes.read_text(encoding="utf-8")
    assert "[`.ai/skills/pilot/`](/.ai/skills/pilot)" in linked
    assert "[`specs/methodology/`](/specs/methodology)" in linked
    assert "include `specs/methodology/pilotage/`." in linked


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "notes-citing-the-ferry-by-its-link")
def test_current_links_are_left(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "notes-citing-the-ferry-by-its-link": "docs/notes.md"})
    before = held(root)
    assert acted(monkeypatch, root, dd.refresh_links, str(root)) == 0
    assert "0 files changed" in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_construct_in_its_form_passes(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-the-hours-table": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0
    assert "== check-constructs docs/guide.md" in capsys.readouterr().out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-a-table-of-no-hit-policy-given")
def test_construct_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-a-table-of-no-hit-policy-given": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Hit Policy that is none of DMN's: Whenever" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-with-a-why")
def test_a_table_of_another_hit_policy_stating_its_why_passes_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-with-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 0


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-crossings-collected-without-a-why")
def test_a_table_of_another_hit_policy_with_no_why_is_reported_on_its_own(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"guide-holding-crossings-collected-without-a-why": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_constructs, "docs/guide.md") == 1
    out = capsys.readouterr().out
    assert "a Collect table with no Why field" in out and "1 finding" in out


@pytest.mark.action("--check-constructs")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_design_document_is_refused_by_the_construct_checks(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {**GUIDE, "ferry-design-drafted": DESIGN})
    assert acted(monkeypatch, root, dd.check_constructs, DESIGN) == 2
    assert "no file in scope; a design's Drafts are checked by --check-design" in capsys.readouterr().err


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-indexes.md", "index-of-a-harbor-guide", "index-of-the-harbor-fees", "harbor-nightly-fees")
def test_placement_reads_the_index_beside_the_affected_file(work, fixtures):
    import search
    root = project(work, fixtures, {"index-of-a-harbor-guide": "specs/index.md",
                                    "index-of-the-harbor-fees": "specs/fees/index.md",
                                    "harbor-nightly-fees": "specs/fees/nightly.md"})
    assert search.placement_reading_units(root, {"specs/fees/nightly.md"}) == {
        "specs/fees/ -> specs/fees/index.md", "specs/fees/ -> specs/fees/nightly.md"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("search-corpus-code.md", "ledger-python")
def test_code_assignment_preserves_each_annotation_target(work, fixtures):
    import search
    path = "src/ledger.py"
    root = project(work, fixtures, {"ledger-python": path})
    units = search.code_reading_units(root, {path}, full_run=False)
    targets = {unit.split(" -> ")[1] for unit in units["Annotations"] if " -> " in unit}
    assert targets == {"specs/target.md § Target", "specs/target.md § Target § Child"}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-technical-specs.md", "moorings-naming-two-technical-files", "berth-ledger", "chain-survey")
def test_counterpart_assignment_includes_an_unpaired_technical_file(work, fixtures):
    import search
    product = "specs/application/product/moorings.md"
    tech = "specs/application/technical/"
    root = project(work, fixtures, {"moorings-naming-two-technical-files": product,
                                    "berth-ledger": tech + "berth-ledger.md", "chain-survey": tech + "unpaired.md"})
    pairs = search.counterpart_reading_units(root, {product, tech + "unpaired.md"})
    assert tech + "unpaired.md" in pairs
    assert product + " -> " + tech + "berth-ledger.md" in pairs


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("audit-case-evidence.md", "crossing-classes-with-the-same-method-name")
def test_collected_methods_with_the_same_name_keep_their_own_checks(work, fixtures, request):
    import importlib.util
    from types import SimpleNamespace

    source = work / "crossings.py"
    source.write_text(fixtures["crossing-classes-with-the-same-method-name"], encoding="utf-8")
    spec = importlib.util.spec_from_file_location("crossings", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    hooks = request.config.pluginmanager.get_plugin(str(Path(__file__).resolve().parents[2] / "conftest.py"))
    session = SimpleNamespace(stash={})
    for owner, expected in [(module.TestArrival, "arrival-time"), (module.TestDeparture, "departure-time")]:
        item = SimpleNamespace(obj=owner.test_time, path=source, name="test_time", originalname="test_time", session=session)
        assert hooks.script_checks(item) == [expected]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("search-heron-project.md", "follow-ups-naming-a-heron")
def test_revision_includes_the_follow_up_file_when_that_reading_is_due(work, fixtures):
    before = dd.evidence_revision(work, ["working-files"])
    path = work / ".ai/follow-ups.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(fixtures["follow-ups-naming-a-heron"], encoding="utf-8")
    assert dd.evidence_revision(work, ["working-files"]) != before
    assert dd.evidence_revision(work, ["skills"]) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def test_unsupported_pytest_cannot_assign_runner_identities(work, monkeypatch):
    import importlib.metadata
    monkeypatch.setattr(importlib.metadata, "version", lambda name: "8.4.0")
    cases, comparisons, issue = dd.collected_script_cases(work, work / "audit.md")
    assert not cases and not comparisons
    assert "cannot establish runner identities: found pytest 8.4.0" in issue


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-case-reporting-one-of-two-cited-checks")
def test_assignment_credits_the_check_and_action_demonstrated_by_the_individual_parameter(fixtures, work, monkeypatch):
    import json
    rows = json.loads(fixtures["ferry-case-reporting-one-of-two-cited-checks"])
    monkeypatch.setattr(dd, "collect_test_links", lambda root, run: (rows, None))
    cases, _, issue = dd.collected_script_cases(work, work / "audit.md")
    assert issue is None
    assert cases == {"scripts.ferry.test_times::test_time[arrival]": {
        "arrival-time", "tests/spec-of-record/scripts/ferry/test_times.py --check-time"}}


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.reads("search-restated-sentence.md", "stocktake-rule-and-counts", "warehouse-notes")
def test_rule_comparisons_remain_due_across_separately_assigned_files(work, fixtures):
    import search
    files = {"stocktake-rule-and-counts": "stocktake.md", "warehouse-notes": "notes.md"}
    for key, path in files.items():
        (work / path).write_text(fixtures[key], encoding="utf-8")
    required = search.rule_comparison_units(work, set(files.values()))
    omitted = required - set(files.values())
    for key, path in files.items():
        phrase = "A count once entered" if key == "stocktake-rule-and-counts" else "Whatever figure has gone"
        line = next(n for n, text in enumerate(fixtures[key].splitlines(), 1) if phrase in text)
        assert any(unit.startswith(f"{path}:{line}-{line} -> rule statements across the scope") for unit in omitted)


# a project whose design applies to its guide: the reading table of three audits, one declaring each reach, the
# guide and a second documentation file, the design given by the fixture holding its audit entries
TARGETED = {"ferry-targeted-catalog": dd.spec_text.READING_CHECKS, "ferry-guide-two-crossings": "docs/guide.md",
            "ferry-notes": "docs/notes.md"}
TARGETED_READS = ("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings",
                  "ferry-guide-morning-changed", "ferry-guide-both-changed", "ferry-notes", "targeted-run-report",
                  "targeted-run-triage")


def targeted_project(work, fixtures, design):
    """-> the root of the targeted project, its design the fixture `design` names, committed."""
    return committed(project(work, fixtures, dict(TARGETED, **{design: DESIGN})))


def targeted_run(root, fixtures, n, base, complete=True):
    """Prepare a targeted run of the specs audit reading the change since `base`, write its report from its fixture,
    holding the evidence its assignment requires, whole or but one judgment, and the triage of the design's
    audit-specs-n entry naming it -> the run's assignment."""
    run = root / (".ai/tmp/audit-specs/run-%d.md" % n)
    manifest = write_targeted_report(root, fixtures, run, base, complete)
    place_historical_triage(root, fixtures, n)
    return manifest


def write_targeted_report(root, fixtures, run, base, complete=True):
    import json
    assert dd.prepare_audit_assignment(root, [], run, base=base) == 0
    manifest = json.loads(run.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    judged = sorted(manifest["judgments"].items())[:None if complete else -1]
    records = "\n\n".join(
        "  - **Judgment:** %s \\\n    **Required By:** the reading \\\n    **Required Evidence:** %s \\\n"
        "    **Examined:** %s \\\n    **Result:** satisfied \\\n    **Basis:** Read as the assignment names it."
        % (key, json.dumps(units), json.dumps(units)) for key, units in judged)
    inventory = json.dumps({k: manifest[k] for k in ("scope", "revision", "judgments")})
    results = json.dumps({"revision": manifest["revision"], "cases": {}})
    run.write_text(fixtures["targeted-run-report"].replace("INVENTORY", inventory).replace("RECORDS", records)
                   .replace("RESULTS", results), encoding="utf-8")
    return manifest


def place_historical_triage(root, fixtures, n):
    triage = root / (".ai/tmp/design-specs/%s/reports/audit-specs/%d.md" % (NAME, n))
    triage.parent.mkdir(parents=True, exist_ok=True)
    triage.write_text(fixtures["targeted-run-triage"].replace("-N", "-%d" % n), encoding="utf-8")


def changed_guide(root, fixtures, key):
    (root / "docs/guide.md").write_text(fixtures[key], encoding="utf-8", newline="\n")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-targeted-and-full-audit-runs")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes", "targeted-run-report", "targeted-run-triage")
def test_commit_rests_on_the_targeted_audit(fixtures, work, monkeypatch, capsys):
    # the targeted run current, and a full audit beside it whose run no report holds: the full audit is never read
    root = targeted_project(work, fixtures, "ferry-design-applying-its-targeted-and-full-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    targeted_run(root, fixtures, 1, dd.last_commit(root))
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-two-targeted-audit-runs")
@pytest.mark.reads(*TARGETED_READS)
def test_two_joined_runs_accepted(fixtures, work, monkeypatch, capsys):
    # a fix after the first run: the second reads the change since the first's Revision, the first's evidence
    # complete for the revision it read, though the files have since changed
    root = targeted_project(work, fixtures, "ferry-design-applying-its-two-targeted-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    first = targeted_run(root, fixtures, 1, dd.last_commit(root))
    changed_guide(root, fixtures, "ferry-guide-both-changed")
    targeted_run(root, fixtures, 2, first["revision"])
    before = held(root)
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert "== check-audits %s\n0 problems" % NAME in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-two-targeted-audit-runs")
@pytest.mark.reads(*TARGETED_READS)
@pytest.mark.parametrize("case, said", [
    ("overlap", "audit-specs-2: its change starts from"),
    ("incomplete", "audit-specs-1: missing judgment"),
    pytest.param("stale", "audit-specs-2: independent assignment belongs to another scope or revision",
                 marks=pytest.mark.reads("audit-targeted-assignment.md", "ferry-notes-revised")),
])
def test_gap_between_targeted_runs_refused(fixtures, work, monkeypatch, capsys, case, said):
    # the second run reading again from the last commit, the first run's evidence short of a judgment, or the files
    # changed after the last run
    root = targeted_project(work, fixtures, "ferry-design-applying-its-two-targeted-audit-runs")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    first = targeted_run(root, fixtures, 1, dd.last_commit(root), complete=case != "incomplete")
    changed_guide(root, fixtures, "ferry-guide-both-changed")
    targeted_run(root, fixtures, 2, dd.last_commit(root) if case == "overlap" else first["revision"])
    if case == "stale":
        (root / "docs/notes.md").write_text(fixtures["ferry-notes-revised"], encoding="utf-8", newline="\n")
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    assert said in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-its-full-audit-run")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes")
def test_full_audit_alone_does_not_account_for_the_commit(fixtures, work, monkeypatch, capsys):
    root = targeted_project(work, fixtures, "ferry-design-applying-its-full-audit-run")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    assert "targeted audit neither run nor bypassed since the last apply entry: the specs audit" in capsys.readouterr().out

@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads(*TARGETED_READS[:4], "ferry-notes", "targeted-run-report")
def test_targeted_request_credits_the_exact_design_report(fixtures, work, monkeypatch):
    root = targeted_project(work, fixtures, "ferry-design-applying")
    changed_guide(root, fixtures, "ferry-guide-morning-changed")
    path = ".ai/tmp/audit-specs/first.md"
    request = [DESIGN, "audit-requested", "Audit=specs", "Audit Kind=targeted", "Audit Report=" + path]
    assert acted(monkeypatch, root, dd.log_entry, request) == 0
    run = root / path
    assert dd.audit_owner(root, run) == root / DESIGN
    manifest = write_targeted_report(root, fixtures, run, dd.last_commit(root))
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 0
    triage = root / TRIAGE
    triage.parent.mkdir(parents=True, exist_ok=True)
    triage.write_text(fixtures["audit-report-finding-nothing"].replace(
        ".ai/tmp/audit-specs/ferry-guide-2026-01-01.md", path), encoding="utf8")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 0
    assert dd.targeted_base(root, root / DESIGN, dd.read(root / DESIGN), "audit-specs")[0] == manifest["revision"]
