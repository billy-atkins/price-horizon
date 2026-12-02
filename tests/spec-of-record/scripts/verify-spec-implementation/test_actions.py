"""Exercise the verifier's public actions against a small application."""
import importlib.util
import json
from pathlib import Path

import pytest
from code_checks import check_annotations


@pytest.fixture
def verifier(work, monkeypatch):
    path = Path(__file__).resolve().parents[4] / ".ai/skills/verify-spec-implementation/scripts/verify-spec-implementation.py"
    spec = importlib.util.spec_from_file_location("implementation_verifier", path)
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
def test_a_missing_stack_is_an_annotation_finding(verifier, capsys):
    assert verifier.main(["verify", "--check-annotations"]) == 1
    assert "no stack file naming a code root" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
def test_an_unannotated_file_is_a_reading_candidate(verifier, application, fixtures, capsys):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    assert verifier.main(["verify", "--list-candidates"]) == 0
    assert "code/bird.py:0  a file citing no spec" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
def test_empty_code_root_has_no_candidate(verifier, application, capsys):
    assert verifier.main(["verify", "--list-candidates"]) == 0
    assert "0 found" in capsys.readouterr().out


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_assignment_includes_the_application_source(verifier, application, fixtures, work):
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8")
    catalog = work / "specs/methodology/code-reading-checks.md"
    catalog.parent.mkdir()
    catalog.write_text(fixtures["project-code-checks"], encoding="utf-8")
    assert verifier.main(["verify", "--prepare-assignment", "audit.md"]) == 0
    assignment = json.loads((work / "audit.assignment.json").read_text(encoding="utf-8"))
    assert assignment["scope"] == ["code"]
    assert assignment["judgments"]["Scope membership"] == ["code/bird.py"]
    assert assignment["judgments"]["Terms defined"] == ["code/bird.py"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_missing_code_reading_catalog_refuses_an_assignment(verifier, work, capsys):
    assert verifier.main(["verify", "--prepare-assignment", "audit.md"]) == 1
    assert "no populated Code Reading Checks table" in capsys.readouterr().out
    assert not (work / "audit.assignment.json").exists()


@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
def test_existing_code_assignment_survives_a_second_request(verifier, work):
    path = work / "audit.assignment.json"
    path.write_text("original assignment", encoding="utf-8")
    assert verifier.main(["verify", "--prepare-assignment", "audit.md"]) == 1
    assert path.read_text(encoding="utf-8") == "original assignment"
