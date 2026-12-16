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


def committed(root):
    """Put a project under version control, every file it holds committed -> the commit's hash."""
    import subprocess
    import spec_text

    def git(*args):
        done = subprocess.run(["git", "-c", "user.name=verify-tests", "-c", "user.email=verify-tests@example.invalid",
                               "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main"]
                              + list(args), cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.NO_WINDOW)
        assert done.returncode == 0, "git %s: %s" % (" ".join(args), done.stderr)
        return done.stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "a commit made for a test")
    return git("rev-parse", "HEAD")


def code_project(application, fixtures, work):
    """The application's code, one function, and the table of its code reading checks, committed -> the commit."""
    (application / "bird.py").write_text(fixtures["heron-function"], encoding="utf-8", newline="\n")
    catalog = work / "specs/methodology/code-reading-checks.md"
    catalog.parent.mkdir()
    catalog.write_text(fixtures["project-code-checks"], encoding="utf-8", newline="\n")
    return committed(work)


def assigned(verifier, work, report, base=None):
    """-> the code assignment the script wrote beside a report, a targeted run's where a base is given."""
    assert verifier.main(["verify", "--prepare-assignment", report] + (["--base", base] if base else [])) == 0
    return json.loads((work / report).with_suffix(".assignment.json").read_text(encoding="utf-8"))


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_assignment_follows_reach(verifier, application, fixtures, work):
    # a function added beside the committed one: the local check reads the added unit alone, told it is the unit
    # the change rewrote
    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    assignment = assigned(verifier, work, ".ai/tmp/verify-spec-implementation/run.md", base)
    assert assignment["scope"] == ["code/egret.py"] and assignment["base revision"] == base
    assert assignment["judgments"]["Scope membership"] == ["code/egret.py"]
    assert [unit.split(" -> ")[0] for unit in assignment["judgments"]["Terms defined"]] == ["code/egret.py:1-2"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")
@pytest.mark.reads("search-corpus-code.md", "ledger-typescript", "ledger-typescript-returning-a-copy")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_assignment_reads_code_not_in_python_whole(verifier, application, fixtures, work):
    # one line of a committed TypeScript file changed: the local check reads the file whole, since only code in
    # Python is read for the unit holding the change
    (application / "ledger.ts").write_text(fixtures["ledger-typescript"], encoding="utf-8", newline="\n")
    base = code_project(application, fixtures, work)
    changed = fixtures["ledger-typescript-returning-a-copy"]
    (application / "ledger.ts").write_text(changed, encoding="utf-8", newline="\n")
    assignment = assigned(verifier, work, ".ai/tmp/verify-spec-implementation/run.md", base)
    assert assignment["scope"] == ["code/ledger.ts"]
    assert [unit.split(" -> ")[0] for unit in assignment["judgments"]["Terms defined"]] == [
        "code/ledger.ts:1-%d" % len(changed.split("\n"))]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_full_code_assignment_unchanged(verifier, application, fixtures, work):
    code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    assignment = assigned(verifier, work, "audit.md")
    assert "base revision" not in assignment and assignment["scope"] == ["code"]
    assert assignment["judgments"]["Terms defined"] == ["code/bird.py", "code/egret.py"]


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function", "egret-function", "heron-class")
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
def test_targeted_code_run_reads_only_the_change_since_its_base(verifier, application, fixtures, work):
    # a fix to the committed function after the first run: the later run, given the first's Revision, reads the
    # fixed file alone, from the copy the first run kept
    base = code_project(application, fixtures, work)
    (application / "egret.py").write_text(fixtures["egret-function"], encoding="utf-8", newline="\n")
    first = assigned(verifier, work, ".ai/tmp/verify-spec-implementation/first.md", base)
    (application / "bird.py").write_text(fixtures["heron-class"], encoding="utf-8", newline="\n")
    later = assigned(verifier, work, ".ai/tmp/verify-spec-implementation/later.md", first["revision"])
    assert later["scope"] == ["code/bird.py"] and later["base revision"] == first["revision"]
