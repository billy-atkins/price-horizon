"""The audit's actions over a small project of fixtures on disk: checking the scope, listing the candidates for the
reading audits, and checking the layout of given files; and the entry script's wiring, taking an action's flag,
reaching its unit and exiting as it says."""
import argparse
import subprocess
import sys

import pytest

from audit_set import ENTRY, entry_script, layout, project, spec_text

# a project breaking no rule holds each table of its data the audit reads, each of the harbor's own
PROJECT = {"project-reading-checks": "specs/methodology/semantic-check-methods/main.md",
           "project-methods-index": "specs/methodology/semantic-check-methods/index.md",
           "project-audit-checks": "specs/methodology/audit-script-checks.md",
           "project-code-checks": "specs/methodology/code-reading-checks.md",
           "project-checks": "specs/methodology/checks.md",
           "project-specs-index": "specs/index.md", "project-methodology-index": "specs/methodology/index.md",
           "project-skills-index": "specs/methodology/skills/index.md", "project-glossary-index": "specs/methodology/glossary/index.md",
           "project-registry-of-three-skills": "specs/methodology/skills/registered-skills.md",
           "project-glossary-of-one-term": "specs/methodology/glossary/glossary.md", "project-skill-file": ".ai/skills/harbor-guide/SKILL.md",
           "project-ignore-file": ".gitignore", "project-scope-index": "specs/methodology/scope/index.md",
           "project-skipped-steps": "specs/methodology/scope/rules-and-skills.md",
           "project-working-files-index": "specs/methodology/working-files/index.md",
           "project-working-files": "specs/methodology/working-files/main.md",
           "project-spec-style-index": "specs/methodology/spec-style/index.md",
           "project-clear-prose": "specs/methodology/spec-style/clear-prose.md",
           "project-finished-style": "specs/methodology/spec-style/what-a-finished-spec-reads-like.md",
           "project-register": "specs/methodology/external-references.md",
           "project-audit-skill": ".ai/skills/audit-specs/SKILL.md", "project-verify-skill": ".ai/skills/audit-spec-implementation/SKILL.md"}


def harbor(work, fixtures, moorings="project-moorings"):
    """-> a project breaking no rule the audit checks, its moorings file the fixture given."""
    return project(work, fixtures, {**PROJECT, moorings: "specs/moorings.md"})


def every_path(path):
    return True


def run(action, root, *values, detail=False):
    return action(argparse.Namespace(detail=detail), root, every_path, list(values) or None)


@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_a_project_breaking_no_rule_finds_nothing(fixtures, work, capsys):
    assert run(entry_script().check_scope, harbor(work, fixtures)) == 0
    assert capsys.readouterr().out.strip().endswith("0 findings across 23 files")


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-numbered", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_a_project_reports_each_finding_under_its_rule(fixtures, work, capsys):
    assert run(entry_script().check_scope, harbor(work, fixtures, "project-moorings-numbered")) == 1
    out = capsys.readouterr().out
    assert "\nsourcing-and-citation/titling-a-heading.md § Titling a Heading\n  specs/moorings.md\n    heading carries an ordinal: 1. Swinging Moorings\n" in out
    assert out.strip().endswith("1 finding across 23 files")


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_in_a_project_holding_none_lists_no_place(fixtures, work, capsys):
    root = harbor(work, fixtures)
    project_skill = root / ".ai/skills/port-operations/SKILL.md"
    project_skill.parent.mkdir()
    project_skill.write_bytes((root / ".ai/skills/audit-specs/SKILL.md").read_bytes())
    assert run(entry_script().list_candidates, root, detail=True) == 0
    assert [line for line in capsys.readouterr().out.split("\n") if line.startswith("  ")] == []


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-glossary-index", "project-glossary-of-one-term",
    "project-ignore-file", "project-methodology-index", "project-moorings", "project-register", "project-registry-of-three-skills",
    "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps", "project-spec-style-index",
    "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_lists_each_table_of_words_the_project_holds_none_of(fixtures, work, capsys):
    placed = {k: p for k, p in PROJECT.items() if k not in ("project-clear-prose", "project-finished-style")}
    assert run(entry_script().list_candidates, project(work, fixtures, {**placed, "project-moorings": "specs/moorings.md"}), detail=True) == 0
    out = capsys.readouterr().out
    assert "  specs/methodology/spec-style/clear-prose.md:0  [missing table]\n    no Clear Prose tables of words to read the prose against\n" in out
    assert ("  specs/methodology/spec-style/what-a-finished-spec-reads-like.md:0  [missing table]\n"
            "    no table of a finished spec's phrases to read the specs against\n") in out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-counting-boats", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_lists_a_count_and_a_direction_where_they_stand(fixtures, work, capsys):
    assert run(entry_script().list_candidates, harbor(work, fixtures, "project-moorings-counting-boats")) == 0
    out = capsys.readouterr().out
    numbers = out.split("Candidates for the Ordinals and counts audit: numbers")[1].split("\nCandidates")[0]
    direction = out.split("text pointed at by direction")[1].split("\nCandidates")[0]
    assert "specs/moorings.md:3" in numbers and "specs/moorings.md:3" in direction


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
def test_candidate_command_reports_the_passage_supplied_by_search(work, monkeypatch, capsys):
    import search

    def found(root):
        assert root == work
        return [("Markup candidates", [("specs/harbor.md", 17, "markup", "Harbor schedule")], False)]

    monkeypatch.setattr(search, "candidate_groups", found)
    assert run(entry_script().list_candidates, work, detail=True) == 0
    assert "specs/harbor.md:17  [markup]\n    Harbor schedule" in capsys.readouterr().out


@pytest.mark.action("--check-layout")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_the_layout_of_a_file_in_form_finds_nothing(fixtures, work, capsys):
    root = harbor(work, fixtures)
    assert run(entry_script().check_layout, root, str(root / "specs/moorings.md")) == 0
    assert capsys.readouterr().out.strip() == "0 findings over 1 file"


@pytest.mark.action("--check-layout")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-with-no-blank-line",
    "project-register", "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index",
    "project-skipped-steps", "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files",
    "project-working-files-index")
def test_checking_the_layout_reports_a_blank_line_missing(fixtures, work, capsys):
    root = harbor(work, fixtures, "project-moorings-with-no-blank-line")
    assert run(entry_script().check_layout, root, str(root / "specs/moorings.md")) == 1
    out = capsys.readouterr().out
    assert "specs/moorings.md:2  spec-style/markdown.md § Blank Lines\n  a blank line missing between a heading and a paragraph" in out


@pytest.mark.action("--check-layout")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-with-no-blank-line",
    "project-register", "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index",
    "project-skipped-steps", "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files",
    "project-working-files-index")
def test_checking_the_layout_leaves_the_rules_it_read_as_they_were(fixtures, work, capsys):
    root = harbor(work, fixtures, "project-moorings-with-no-blank-line")
    before = list(layout.rules()[1])
    assert run(entry_script().check_layout, root, str(root / "specs/moorings.md")) == 1
    assert layout.rules()[1] == before


@pytest.mark.action("--check-layout")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_the_layout_refuses_a_file_that_is_not_there(fixtures, work):
    root = harbor(work, fixtures)
    with pytest.raises(SystemExit, match="--check-layout names no file"):
        run(entry_script().check_layout, root, str(root / "specs/tides.md"))


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-numbered", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_the_entry_script_takes_a_flag_reaches_its_action_and_exits_as_it_says(fixtures, work):
    root = harbor(work, fixtures, "project-moorings-numbered")
    done = subprocess.run([sys.executable, "-B", str(ENTRY), "--check-scope", "--root", str(root)],
                          capture_output=True, text=True, encoding="utf-8", **spec_text.background_worker())
    assert done.returncode == 1 and "heading carries an ordinal: 1. Swinging Moorings" in done.stdout


@pytest.mark.parametrize("given, said", [
    ([], "usage: audit-specs.py"),
    pytest.param(["--check-scope", "--root", "elsewhere"], "holds no specs/ directory",
                 marks=[pytest.mark.action("--check-scope"), pytest.mark.reports]),
])
def test_the_entry_script_refuses_a_run_it_cannot_make(work, given, said):
    done = subprocess.run([sys.executable, "-B", str(ENTRY)] + given, capture_output=True, text=True, encoding="utf-8", cwd=work, **spec_text.background_worker())
    assert done.returncode == 2 and said in done.stderr


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
def test_preparing_the_assignment_collects_declared_cases(work, fixtures):
    import json

    root = project(work, fixtures, {"ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json",
                                    "ferry-reading-catalog": "specs/methodology/semantic-check-methods/main.md"})
    report = root / ".ai/tmp/audit-specs/report.md"
    assert entry_script().prepare_assignment(argparse.Namespace(sub_scope=["documentation"], base=None), root, every_path, report) == 0
    assignment = json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert assignment["cases"]["schedule"] == ["ferry-time"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
def test_preparing_an_assignment_records_each_selected_sub_scope_once(work, fixtures):
    import json

    root = project(work, fixtures, {"ferry-reading-catalog": "specs/methodology/semantic-check-methods/main.md"})
    report = root / ".ai/tmp/audit-specs/report.md"
    entry_script().prepare_assignment(argparse.Namespace(sub_scope=["documentation", "documentation"], base=None), root, every_path, report)
    assignment = json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert assignment["scope"] == ["documentation"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
def test_each_run_prepares_only_its_own_assignment(work, fixtures):
    root = project(work, fixtures, {"ferry-reading-catalog": "specs/methodology/semantic-check-methods/main.md"})
    directory = root / ".ai/tmp/audit-specs"
    args = argparse.Namespace(sub_scope=["documentation"], base=None)
    for name in ("first.md", "second.md"):
        report = directory / name
        assert entry_script().prepare_assignment(args, root, every_path, report) == 0
        assert not report.exists()
    assert sorted(file.name for file in directory.glob("*.assignment.json")) == [
        "first.assignment.json", "second.assignment.json"
    ]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_preparing_an_assignment_preserves_the_original(work, capsys):
    report = work / ".ai/tmp/audit-specs/audit.md"
    report.parent.mkdir(parents=True)
    assignment = report.with_suffix(".assignment.json")
    assignment.write_text("original assignment", encoding="utf-8")
    assert entry_script().prepare_assignment(argparse.Namespace(sub_scope=["skills"], base=None), work, every_path, report) == 1
    assert "assignment already exists" in capsys.readouterr().out
    assert assignment.read_text(encoding="utf-8") == "original assignment"

@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.reads("design-script-test-sets.md", "guide-set-conftest", "guide-set-tests")
def test_script_cases_cannot_disappear_with_the_pytest_settings(work, fixtures, capsys):
    # the set's conftest names the guide, so the set lies in documentation and a run given it covers the tests
    root = project(work, fixtures, {
        "ferry-reading-catalog": "specs/methodology/semantic-check-methods/main.md",
        "guide-set-conftest": "tests/spec-of-record/scripts/guide/conftest.py",
        "guide-set-tests": "tests/spec-of-record/scripts/guide/test_guide.py",
    })
    report = root / ".ai/tmp/audit-specs/audit.md"
    assert entry_script().prepare_assignment(argparse.Namespace(sub_scope=["documentation"], base=None), root, every_path, report) == 1
    assert "cannot collect script tests without tests/spec-of-record/pytest.ini" in capsys.readouterr().out
    assert not report.with_suffix(".assignment.json").exists()

# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog", "ferry-trial-complete", "ferry-assignment-complete")
@pytest.mark.parametrize("report, selection, diagnostic", [
    pytest.param("ferry-report-complete", ["documentation"], None, marks=[pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete")]),
    pytest.param("ferry-report-prose-only", ["documentation"], "schedule: invalid Examined", marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-prose-only")]),
    pytest.param("ferry-report-reworded", ["documentation"], None, marks=[pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "ferry-report-reworded")]),
    pytest.param("ferry-report-conflicting-examined", ["documentation"], "schedule: repeated evidence field", marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-report-conflicting-examined")]),
    pytest.param("ferry-report-complete", ["documentation", "documentation"], None, id="repeated-scope",
                 marks=[pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete")]),
])
def test_writer_checks_saved_audit_evidence(work, fixtures, capsys, report, selection, diagnostic):
    entry = entry_script()
    scope = ["documentation"]
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json",
                   "ferry-reading-catalog": entry.design_documents.READING_UNITS_HOME})
    run = root / ".ai/tmp/audit-specs/ferry.md"
    run.parent.mkdir(parents=True)
    revision = entry.design_documents.evidence_revision(root, scope)
    for key, file in [(report, run), ("ferry-assignment-complete", run.with_suffix(".assignment.json")),
                      ("ferry-trial-complete", run.with_suffix(".trial.json"))]:
        file.write_text(fixtures[key].replace("REVISION", revision), encoding="utf-8")
    result = entry.check_report(argparse.Namespace(sub_scope=selection), root, every_path, run)
    output = capsys.readouterr().out
    assert result == int(diagnostic is not None), output
    if diagnostic:
        assert diagnostic in output


# the reconciliation a full run's evidence takes, each case a way the saved report, its assignment or its trial falls
# short of what the assignment requires
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.parametrize("case, expected, report, assignment, trial", [
    pytest.param(case, expected, report, assignment, trial, id=case,
                 marks=[outcome, pytest.mark.reads("audit-case-evidence.md", *[key for key in (report, assignment, trial) if key])])
    for case, expected, outcome, report, assignment, trial in [
        ("partial", "Examined missing guide", pytest.mark.reports,
         "ferry-report-partial", "ferry-assignment-complete", "ferry-trial-complete"),
        ("omit-both", "inventory missing compare schedules", pytest.mark.reports,
         "ferry-report-omit-both", "ferry-assignment-complete", "ferry-trial-complete"),
        ("added-unit", "schedule: unassigned unit pier", pytest.mark.reports,
         "ferry-report-added-unit", "ferry-assignment-complete", "ferry-trial-complete"),
        ("repeated-unit", "repeated inventory unit: schedule", pytest.mark.reports,
         "ferry-report-repeated-unit", "ferry-assignment-complete", "ferry-trial-complete"),
        ("foreign-eval", "Scope membership: unrelated eval case: ferry-time", pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-foreign-eval", "ferry-trial-complete"),
        ("undeclared-case", "undeclared audit case: another-ferry", pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-undeclared-case", "ferry-trial-complete"),
        ("failed-unreported", "schedule: failed cases require a finding: ferry-time", pytest.mark.reports,
         "ferry-report-failed-unreported", "ferry-assignment-complete", "ferry-trial-failed-unreported"),
        ("failed-reported", "", pytest.mark.passes,
         "ferry-report-failed-reported", "ferry-assignment-complete", "ferry-trial-failed-unreported"),
        ("blank-grade", "execution evidence disagrees or is missing", pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-blank-grade"),
        ("duplicate-case-key", "missing or stale Case Results", pytest.mark.reports,
         "ferry-report-duplicate-case-key", "ferry-assignment-complete", "ferry-trial-complete"),
        ("omit-eval", "schedule: missing declared eval case: ferry-time", pytest.mark.reports,
         "ferry-report-omit-eval", "ferry-assignment-omit-eval", "ferry-trial-complete"),
        ("skipped", "missing completed case: ferry-time", pytest.mark.reports,
         "ferry-report-skipped", "ferry-assignment-complete", "ferry-trial-complete"),
        ("missing-receipt", "execution evidence disagrees or is missing: ferry-time", pytest.mark.reports,
         "ferry-report-complete", "ferry-assignment-complete", None),
        ("missing-results", "missing or stale Case Results", pytest.mark.reports,
         "ferry-report-missing-results", "ferry-assignment-complete", "ferry-trial-complete"),
        ("comparison", "Examined missing compare schedules", pytest.mark.reports,
         "ferry-report-comparison", "ferry-assignment-complete", "ferry-trial-complete"),
        ("missing", "cannot read audit report", pytest.mark.reports,
         None, "ferry-assignment-complete", "ferry-trial-complete"),
    ]
])
def test_writer_reconciles_the_report_against_its_inventory(fixtures, work, capsys, case, expected, report, assignment, trial):
    root, folder = saved_run(fixtures, work, report, assignment, trial)
    result, out = reconciled(root, folder, capsys)
    assert result == (1 if expected else 0), out
    assert expected in out and (expected or not out)


def saved_run(fixtures, work, report="ferry-report-complete", assignment="ferry-assignment-complete",
              trial="ferry-trial-complete", catalog=True):
    """-> (the root of a project of the guide, the eval case and, where `catalog`, the reading catalog, the folder of
    its run): the run's report, assignment and trial written there for the files' revision, each a fixture or none."""
    dd = entry_script().design_documents
    placed = {"island-guide": "docs/guide.md", "ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json"}
    root = project(work, fixtures, dict(placed, **({"ferry-reading-catalog": dd.READING_UNITS_HOME} if catalog else {})))
    folder = root / ".ai/tmp/audit-specs"
    folder.mkdir(parents=True)
    revision = dd.evidence_revision(root)
    for key, name in [(report, "ferry.md"), (assignment, "ferry.assignment.json"), (trial, "ferry.trial.json")]:
        if key:
            (folder / name).write_text(fixtures[key].replace("REVISION", revision), encoding="utf-8")
    return root, folder


def reconciled(root, folder, capsys):
    """-> (the exit status of --check-report of the run's report, what it printed)."""
    result = entry_script().check_report(argparse.Namespace(sub_scope=["documentation"], base=None), root, every_path,
                                         folder / "ferry.md")
    return result, capsys.readouterr().out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.passes
@pytest.mark.parametrize("ending", [pytest.param(b"\r\n", id="crlf"), pytest.param(b"\r", id="cr")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog", "ferry-report-complete", "ferry-assignment-complete",
                   "ferry-trial-complete")
def test_report_reconciled_whatever_the_line_endings_of_the_files_it_read(fixtures, work, capsys, ending):
    # a fixture's snippet holds no line endings of its own, so the guide's are turned as it stands on disk
    root, folder = saved_run(fixtures, work)
    guide = root / "docs/guide.md"
    guide.write_bytes(guide.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", ending))
    result, out = reconciled(root, folder, capsys)
    assert result == 0 and not out, out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-complete")
def test_report_refused_where_the_project_holds_no_reading_catalog(fixtures, work, capsys):
    root, folder = saved_run(fixtures, work, catalog=False)
    result, out = reconciled(root, folder, capsys)
    assert result == 1 and "no populated Specification Reading Checks table" in out


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-eval-case")
@pytest.mark.reads("search-heron-project.md", "heron-spec")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog", "ferry-report-complete", "ferry-assignment-complete",
                   "ferry-trial-complete")
def test_report_refused_where_a_file_changed_after_the_revision_it_read(fixtures, work, capsys):
    root, folder = saved_run(fixtures, work)
    (root / "docs/guide.md").write_text(fixtures["heron-spec"], encoding="utf-8")
    result, out = reconciled(root, folder, capsys)
    assert result == 1 and "another scope or revision" in out


def committed(root):
    """Put a project under version control, every file it holds committed -> the commit's hash."""
    def git(*args):
        done = subprocess.run(["git", "-c", "user.name=audit-tests", "-c", "user.email=audit-tests@example.invalid",
                               "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"]
                              + list(args), cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
        assert done.returncode == 0, "git %s: %s" % (" ".join(args), done.stderr)
        return done.stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "a commit made for a test")
    return git("rev-parse", "HEAD")


def targeted(root, base, name="run"):
    """-> the assignment of a targeted run reading the change since `base`, prepared beside a report under the
    working files' folder, or None where the script refused it."""
    import json
    report = root / ".ai/tmp/audit-specs" / (name + ".md")
    if entry_script().prepare_assignment(argparse.Namespace(sub_scope=None, base=base), root, every_path, report):
        return None
    return json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))


def units_of(assignment, check):
    """-> the places of a check's judgments, each without what it is told."""
    return {unit.split(" -> ")[0] for unit in assignment["judgments"][check]}


FERRY = {"ferry-targeted-catalog": "specs/methodology/semantic-check-methods/main.md",
         "ferry-guide-two-crossings": "docs/guide.md", "ferry-notes": "docs/notes.md"}


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings",
                   "ferry-guide-morning-changed", "ferry-notes")
def test_targeted_assignment_follows_reach(work, fixtures):
    # a Sunday line added to the guide's Morning: the local check reads Crossings, the Morning's parent, whole; the
    # compared check the Morning, the unit rewritten; the canon-wide check every file, each told the unit rewritten
    root = project(work, fixtures, FERRY)
    base = committed(root)
    (root / "docs/guide.md").write_text(fixtures["ferry-guide-morning-changed"], encoding="utf-8", newline="\n")
    assignment = targeted(root, base)
    assert assignment["scope"] == ["docs/guide.md"] and assignment["base revision"] == base
    assert units_of(assignment, "Placement") == {"docs/guide.md:1-14"}
    assert units_of(assignment, "Glossary terms") == {"docs/guide.md:5-10"}
    assert units_of(assignment, "Finished style") == {"docs/guide.md", "docs/notes.md"}
    assert assignment["judgments"]["Scope membership"] == ["docs/guide.md"]
    assert all("docs/guide.md:5-10" in unit for check, units in assignment["judgments"].items() for unit in units
               if check != "Scope membership")


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-audit-conditions-before",
                   "ferry-audit-conditions-after", "ferry-notes")
def test_replaced_question_condition_is_ranked_as_a_statement(work, fixtures, monkeypatch):
    root = project(work, fixtures, {"ferry-targeted-catalog": FERRY["ferry-targeted-catalog"],
                                   "ferry-audit-conditions-before": "docs/rule.md", "ferry-notes": "docs/notes.md"})
    base = committed(root)
    (root / "docs/rule.md").write_text(fixtures["ferry-audit-conditions-after"], encoding="utf-8")
    import search
    engine = search.search_of(root)
    engine_type = type(engine)
    engine.close()
    rank = engine_type.meaning
    passages = []

    def record(self, passage, *args, **kwargs):
        passages.append(passage)
        return rank(self, passage, *args, **kwargs)

    monkeypatch.setattr(engine_type, "meaning", record)
    assignment = targeted(root, base)
    assert assignment and assignment["scope"] == ["docs/rule.md"]
    assert any("Method rewritten by the change" in text and not search.is_question(text) for text in passages)


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-targeted-catalog-placement-revised",
                   "ferry-targeted-catalog-placement-reworded", "ferry-guide-two-crossings", "ferry-guide-morning-changed",
                   "ferry-notes", "targeted-run-report")
def test_rule_comparisons_leave_ordinary_reach_intact(work, fixtures):
    root = project(work, fixtures, FERRY)
    base = committed(root)
    catalog = root / FERRY["ferry-targeted-catalog"]
    catalog.write_text(fixtures["ferry-targeted-catalog-placement-reworded"], encoding="utf-8", newline="\n")
    (root / "docs/guide.md").write_text(fixtures["ferry-guide-morning-changed"], encoding="utf-8", newline="\n")
    assignment = targeted(root, base)
    key, = [k for k in assignment["judgments"] if k.startswith("Rule comparison: ")]
    assert key.startswith("Rule comparison: Placement / ")
    # Preserve local reach even where a search for the replaced text also finds other passages.
    script = entry_script().design_documents
    import search
    changes, replaced = script.change_since(root, base)
    ordinary = search.zoom_out_reach(root, changes, replaced=replaced)
    expected = {"%s:%d-%d" % (path, a, b) for path, lines in ordinary.items()
                if path.startswith("docs/") for a, b in script.ranges(lines)}
    assert units_of(assignment, "Placement") == expected
    assert units_of(assignment, "Glossary terms") == {"docs/guide.md:5-10"}
    scope = ["documentation"]
    assert not return_gaps(root, root / ".ai/tmp/audit-specs/run.md", fixtures, assignment,
                           {key: []}, "Only the wording changed. Placement still governs the same crossings.")

    # The later obligation reaches the unchanged Evening section, without reopening the car park.
    catalog.write_text(fixtures["ferry-targeted-catalog-placement-revised"], encoding="utf-8", newline="\n")
    later = targeted(root, assignment["revision"], "later")
    assert later["judgments"][key] == assignment["judgments"][key]
    query = dict(kind="terms", query="evening", target="current-operative-files")
    reading = dict(requirement="where a timetable goes", searches=[query],
                   examined=["docs/guide.md § Crossings § Evening"])
    assert not script.impact_gaps(root, {"impacts": {key: [reading]}}, {key}, scope)
    full = script.independent_readings(root, scope)["Finished style"]
    assert "docs/notes.md" in full
    style = "Rule comparison: Finished style / source"
    fallback = dict(requirement="ferry style", searches="all", examined=sorted(full))
    assert not script.impact_gaps(root, {"impacts": {style: [fallback]}}, {style}, scope)


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-placement-exception",
                   "ferry-guide-two-crossings", "ferry-notes", "ferry-guide-morning-changed", "targeted-run-report")
def test_nested_placement_exception_is_assigned_when_removed(work, fixtures):
    root = project(work, fixtures, FERRY)
    catalog = root / FERRY["ferry-targeted-catalog"]
    catalog.write_text(fixtures["ferry-placement-exception"], encoding="utf-8")
    base = committed(root)
    catalog.write_text(fixtures["ferry-targeted-catalog"], encoding="utf-8")
    (root / "docs/guide.md").write_text(fixtures["ferry-guide-morning-changed"], encoding="utf-8")
    assigned = targeted(root, base)
    key, = [k for k in assigned["judgments"] if k.startswith("Rule comparison: ")]
    assert key.startswith("Rule comparison: Placement / ") and key.endswith("[instructions]")
    assert assigned["judgments"][key][0].endswith("after absent")
    report = root / ".ai/tmp/audit-specs/run.md"
    effect = dict(requirement="landing", searches=[dict(kind="terms", query="evening",
                  target="current-operative-files")], examined=["docs/guide.md § Crossings § Evening"])
    assert not return_gaps(root, report, fixtures, assigned, {key: [effect]}, "The evening timetable must name a landing.")


def return_gaps(root, report, fixtures, assignment, impacts, reason, code=False):
    """Fill a saved report from the assignment, then read it through the audit's acceptance check."""
    import json
    inventory = {field: assignment[field] for field in ("revision", "scope", "judgments")}
    inventory["impacts"] = impacts
    records = []
    for key, units in assignment["judgments"].items():
        basis = reason if key.startswith("Rule comparison: ") else "Checked the assigned units."
        fields = [("Judgment", key), ("Required By", "the assigned reading"),
                  ("Required Evidence", json.dumps(units)), ("Examined", json.dumps(units)),
                  ("Result", "satisfied"), ("Basis", basis)]
        records.append("  - " + " \\\n    ".join("**%s:** %s" % f for f in fields))
    report.write_text(fixtures["targeted-run-report"].replace("INVENTORY", json.dumps(inventory))
                      .replace("RECORDS", "\n\n".join(records))
                      .replace("RESULTS", json.dumps({"revision": assignment["revision"], "cases": {}})), encoding="utf-8")
    return entry_script().design_documents.audit_report_gaps(root, report, [], code=code)


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target", "ledger-python")
@pytest.mark.reads("audit-targeted-assignment.md", "bird-glossary-exception", "bird-glossary-no-exception", "targeted-run-report")
def test_code_return_requires_the_unchanged_case_and_its_reason(work, fixtures):
    import json
    script = entry_script().design_documents
    root = project(work, fixtures, {"project-code-checks": PROJECT["project-code-checks"],
                                   "stack-naming-one-code-root": "specs/application/technical/stack.md",
                                   "bird-glossary-exception": PROJECT["project-glossary-of-one-term"],
                                   "bird-citing-product-target": "code/bird.py"})
    base = committed(root)
    (root / PROJECT["project-glossary-of-one-term"]).write_text(fixtures["bird-glossary-no-exception"], encoding="utf-8")
    # The glossary edit alone does not request a code audit. Adding another file brings the audit due.
    assert not script.targeted_readings(root, base, code=True)[0]
    (root / "code/ledger.py").write_text(fixtures["ledger-python"], encoding="utf-8")
    report = root / ".ai/tmp/audit-spec-implementation/run.md"
    assert script.prepare_audit_assignment(root, ["code"], report, base=base, code=True) == 0
    assigned = json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    key, = [k for k in assigned["judgments"] if k.startswith("Rule comparison: ")]
    assert key.startswith("Rule comparison: Terms defined / ")
    assert assigned["scope"] == ["code/ledger.py"]
    query = dict(kind="terms", query="heron", target="current-operative-files")
    item = dict(requirement="bird names", searches=[query], examined=["code/bird.py"])
    reason = "Only the heron literal lost its exception."
    def gaps(impacts, why=reason, data=assigned):
        return return_gaps(root, report, fixtures, data, impacts, why, code=True)

    assert not gaps({key: [item]})
    assert gaps({})
    assert gaps({key: [dict(item, examined=[])]})
    assert gaps({key: [item]}, data=dict(assigned, revision=base))
    empty = dict(item, searches=[dict(query, query="egret")], examined=[])
    assert not gaps({key: [empty]}, "Only egret is affected and there are no matches.")
    assert gaps({key: [empty]}, "")
    assert gaps({key: []}, "")
    full = report.with_name("full.md")
    assert script.prepare_audit_assignment(root, ["code"], full, code=True) == 0
    complete = json.loads(full.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert set(complete["judgments"]["Terms defined"]) == {"code/bird.py", "code/ledger.py"}
    assert key not in complete["judgments"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings", "ferry-notes")
def test_rule_coverage_rejects_omissions_and_incomplete_searches(work, fixtures):
    root = project(work, fixtures, FERRY)
    script = entry_script().design_documents
    key = "Rule comparison: Finished style / source"
    scope = ["documentation"]
    assert script.impact_gaps(root, {}, {key}, scope)
    query = dict(kind="terms", query="evening", target="current-operative-files")
    for searches in ("all", [], [query], [dict(query, kind="meaning")], [dict(query, paths=["docs"])],
                     [dict(query, target="committed-operative-files")]):
        item = dict(requirement="where a timetable goes", searches=searches, examined=[])
        assert script.impact_gaps(root, {"impacts": {key: [item]}}, {key}, scope)


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings",
                   "ferry-guide-morning-changed", "ferry-guide-both-changed", "ferry-notes")
def test_later_run_reads_only_the_change_since_its_base(work, fixtures):
    # the second run, given the first's Revision, reads the Evening's change alone, from the copy the first run kept,
    # and tells its readers the units the whole apply rewrote since the commit, the Morning's among them
    root = project(work, fixtures, FERRY)
    base = committed(root)
    (root / "docs/guide.md").write_text(fixtures["ferry-guide-morning-changed"], encoding="utf-8", newline="\n")
    first = targeted(root, base, "first")
    (root / "docs/guide.md").write_text(fixtures["ferry-guide-both-changed"], encoding="utf-8", newline="\n")
    later = targeted(root, first["revision"], "later")
    assert later["base revision"] == first["revision"]
    assert units_of(later, "Glossary terms") == {"docs/guide.md:11-16"}
    told = {unit.rsplit(": ", 1)[1] for unit in later["judgments"]["Glossary terms"]}
    assert told == {"docs/guide.md:5-10, docs/guide.md:11-16"}


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings", "ferry-notes")
def test_a_base_no_copy_holds_is_refused(work, fixtures, capsys):
    root = project(work, fixtures, FERRY)
    committed(root)
    assert targeted(root, "0" * 64) is None
    assert "no copy is kept of the files at " + "0" * 64 in capsys.readouterr().out


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog", "ferry-guide-two-crossings", "ferry-notes")
def test_full_assignment_unchanged_by_reach(work, fixtures):
    import json
    root = project(work, fixtures, FERRY)
    report = root / ".ai/tmp/audit-specs/report.md"
    assert entry_script().prepare_assignment(argparse.Namespace(sub_scope=["documentation"], base=None), root,
                                             every_path, report) == 0
    assignment = json.loads(report.with_suffix(".assignment.json").read_text(encoding="utf-8"))
    assert "base revision" not in assignment
    assert not any(" -> findings" in unit for units in assignment["judgments"].values() for unit in units)
