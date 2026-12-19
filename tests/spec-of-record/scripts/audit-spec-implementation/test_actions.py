"""Exercise the auditor's public actions against a small application."""
import importlib.util
import json
from pathlib import Path

import pytest
from code_checks import check_annotations


@pytest.fixture
def auditor(work, monkeypatch):
    path = Path(__file__).resolve().parents[4] / ".ai/skills/audit-spec-implementation/scripts/audit-spec-implementation.py"
    spec = importlib.util.spec_from_file_location("implementation_auditor", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.chdir(work)
    return module


@pytest.fixture
def application(work, fixtures):
    tech = work / "specs/application/technical"
    tech.mkdir(parents=True)
    (tech / "stack.md").write_text(fixtures["stack-naming-one-code-root"], encoding="utf-8")
    (work / "code").mkdir()
    return work / "code"


# @canon-spec specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-spec")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_annotation_identifies_an_existing_product_section(application, work, fixtures):
    target = work / "specs/application/product/bird.md"
    target.parent.mkdir(parents=True)
    target.write_text(fixtures["heron-spec"], encoding="utf-8")
    (application / "bird.py").write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == []


# @canon-spec specs/methodology/code.md § Citing the Specs From Code
@pytest.mark.action("--check-annotations")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_a_missing_annotation_target_names_the_source_and_target(application, work, fixtures):
    (application / "bird.py").write_text(fixtures["bird-citing-product-target"], encoding="utf-8")
    assert check_annotations(work) == [
        ("code/bird.py", 1, "names no file that exists: specs/application/product/bird.md")
    ]


@pytest.mark.action("--check-annotations")
@pytest.mark.reports
def test_a_missing_stack_is_an_annotation_finding(auditor, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--check-annotations"]) == 1
    assert "no stack file naming a code root" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
def test_an_unannotated_file_is_a_reading_candidate(auditor, application, fixtures, capsys):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    assert "code/bird.py:0  a file citing no spec" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
def test_empty_code_root_has_no_candidate(auditor, application, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--list-candidates"]) == 0
    assert "0 found" in capsys.readouterr().out


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_standalone_assignment_includes_the_application_source(auditor, application, fixtures, work):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    catalog = work / "specs/methodology/code-reading-checks.md"
    catalog.parent.mkdir()
    catalog.write_text(fixtures["project-code-checks"], encoding="utf-8")
    report = Path(".ai/tmp/audit-spec-implementation/standalone.md")
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", report.as_posix()]) == 0
    assert not (work / report).exists()
    assignment = json.loads((work / report.with_suffix(".assignment.json")).read_text(encoding="utf-8"))
    assert assignment["scope"] == ["code"]
    assert assignment["judgments"]["Scope membership"] == ["code/bird.py"]
    assert assignment["judgments"]["Terms defined"] == ["code/bird.py"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_missing_code_reading_catalog_refuses_an_assignment(auditor, work, capsys):
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", ".ai/tmp/audit-spec-implementation/audit.md"]) == 1
    assert "no populated Code Reading Checks table" in capsys.readouterr().out
    assert not (work / ".ai/tmp/audit-spec-implementation/audit.assignment.json").exists()


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_existing_code_assignment_survives_a_second_request(auditor, work, capsys):
    path = work / ".ai/tmp/audit-spec-implementation/audit.assignment.json"
    path.parent.mkdir(parents=True)
    path.write_text("original assignment", encoding="utf-8")
    assert auditor.main(["audit-spec-implementation.py", "--prepare-assignment", ".ai/tmp/audit-spec-implementation/audit.md"]) == 1
    assert "assignment already exists" in capsys.readouterr().out
    assert path.read_text(encoding="utf-8") == "original assignment"


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
@pytest.mark.action("--check-report")
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", "ferry-reading-catalog")
@pytest.mark.parametrize("key, missing", [
    pytest.param("heron-code-report-complete", False, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-reports.md", "heron-code-report-complete")]),
    pytest.param("heron-code-report-without-examined-source", True, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-reports.md", "heron-code-report-without-examined-source")]),
])
def test_saved_code_report_requires_every_examined_unit(auditor, application, fixtures, work, capsys, key, missing):
    import design_documents as dd

    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    for catalog, filename in [("project-code-checks", "specs/methodology/code-reading-checks.md"),
                              ("ferry-reading-catalog", dd.READING_UNITS_HOME)]:
        path = work / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(fixtures[catalog], encoding="utf-8")
    run = Path(".ai/tmp/audit-spec-implementation/standalone.md")
    if dd.prepare_audit_assignment(work, ["code"], work / run):
        pytest.fail("could not prepare the code assignment")
    body = fixtures[key].replace("REVISION", dd.evidence_revision(work, ["code"]))
    run.write_text(body, encoding="utf-8")
    capsys.readouterr()
    status = auditor.main(["audit-spec-implementation.py", "--check-report", run.as_posix()])
    output = capsys.readouterr().out
    assert status == int(missing), output
    assert ("Examined missing code/bird.py" if missing else "0 found") in output
