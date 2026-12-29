"""What the search requires: checked before any search reads or writes, listed on request, and the package its model is
installed with.

No test here downloads anything. A package is taken away from the search by naming it as no module in the process the
test runs in, or, for the entry script, by a fixture the process loads."""
import sys
from pathlib import Path

import pytest

from search_set import HERON, READS_HERON, ask, project, run_entry, search
import search._install_model as search_install_model

pytestmark = READS_HERON


@pytest.mark.parametrize("flag, query", [
    pytest.param(flag, query, marks=pytest.mark.action(flag))
    for flag, query in [
        ("--show-citers", ["specs/AGENTS.md"]), ("--show-lines", ["specs/AGENTS.md"]),
        ("--show-term-uses", ["heron"]), ("--show-pattern-matches", ["heron"]),
        ("--show-similar-passages", ["a bird in flight"]), ("--show-code-structure", ["calls", "heron"]),
    ]
])
@pytest.mark.reports
def test_with_a_requirement_absent_a_search_stops_before_it_reads_or_writes(fixtures, work, monkeypatch, capsys, flag, query):
    root = project(work / "heron", fixtures, HERON)
    original_open = Path.open

    def refuse_source_read(path, *args, **kwargs):
        if path.is_relative_to(root):
            pytest.fail(f"opened project source before checking prerequisites: {path}")
        return original_open(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", refuse_source_read)
    monkeypatch.setattr(search_install_model, "REQUIREMENTS", search.REQUIREMENTS + [
        search.Requirement("a package that is absent", "a test takes it away", "python -m pip install it", lambda root: False)])
    output = work / "result.md"
    assert ask(root, flag, *query, "--output", output) == 1
    stdout, stderr = capsys.readouterr()
    assert "a package that is absent: a test takes it away" in stdout + stderr
    assert "to install it: python -m pip install it" in stdout + stderr
    assert not output.exists() and not (root / search.SCRATCH).exists()


@pytest.mark.action("--check-requirements")
@pytest.mark.passes
def test_check_requirements_names_each_thing_the_search_requires_as_present_and_why_it_needs_it(fixtures, work, capsys):
    root = project(work / "heron", fixtures, HERON)
    assert ask(root, "--check-requirements") == 0
    printed = capsys.readouterr().out
    assert "everything the search requires is present" in printed and printed.count("  present  ") == len(search.REQUIREMENTS) and "MISSING" not in printed
    assert all(r.name + ": " + r.why in printed for r in search.REQUIREMENTS) and not (root / search.SCRATCH).exists()


@pytest.mark.action("--check-requirements")
@pytest.mark.reports
def test_check_requirements_names_what_is_missing_with_the_command_installing_it(fixtures, work, capsys, monkeypatch):
    monkeypatch.setitem(sys.modules, "fastembed", None)
    assert ask(project(work / "heron", fixtures, HERON), "--check-requirements") == 1
    printed = capsys.readouterr().out
    assert "the search cannot run" in printed and "1 is missing" in printed and printed.count("  MISSING  ") == 1
    assert "  MISSING  fastembed: " in printed and "to install it: update the private runtime through setup-spec-of-record for fastembed" in printed


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@pytest.mark.reads("search-absent-requirement.md", "python-without-fastembed")
def test_the_entry_script_stops_a_search_lacking_a_requirement_with_its_report_and_no_traceback(fixtures, work):
    # the fixture is loaded by the process as its site customization, so its Python finds no fastembed
    project(work / "no-fastembed", fixtures, {"python-without-fastembed": "sitecustomize.py"})
    root = project(work / "heron", fixtures, HERON)
    ran, printed = run_entry(root, "--show-term-uses", "heron", "--output", "heron.md", env={"PYTHONPATH": str(work / "no-fastembed")})
    assert ran == 1 and "  MISSING  fastembed: " in printed and "Traceback" not in printed and not (root / search.SCRATCH).exists()


@pytest.mark.action("--install-model")
@pytest.mark.reports
def test_install_model_is_refused_where_the_package_that_downloads_it_is_missing(fixtures, work, capsys, monkeypatch):
    monkeypatch.setitem(sys.modules, "fastembed", None)
    assert ask(project(work / "heron", fixtures, HERON), "--install-model") == 1
    printed = capsys.readouterr().out
    assert "required fastembed release is missing" in printed and "update the private runtime through setup-spec-of-record for fastembed==" in printed
