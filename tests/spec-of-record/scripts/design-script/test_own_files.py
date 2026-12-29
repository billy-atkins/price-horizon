"""The files whose canon the design script reads each form from: those its shared code stands in, whatever
folder it is run in and whatever root it is given, or, for the shared code as a commit held it, that commit's tree;
and a form read in place from it, so a project holding no file of the canon is checked by the forms beside the script's own code."""
import pytest

from design_script_set import DESIGN, PROJECT_FILES, acted, committed, design_documents as dd, project, spec_text
import source_text._sources as spec_text_sources

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide")]


def test_own_files_are_those_the_shared_code_stands_in_whatever_folder_it_is_run_in(fixtures, work, monkeypatch):
    monkeypatch.chdir(project(work, fixtures, {"island-guide": "docs/guide.md"}) / "docs")
    assert spec_text.own_files() == PROJECT_FILES


def test_shared_code_a_commit_holds_reads_the_canon_of_that_commits_tree(fixtures, work, monkeypatch):
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    monkeypatch.chdir(root)
    monkeypatch.setattr(spec_text_sources, "__file__", "HEAD:.ai/skills/lib/spec-of-record/source_text/_sources.py")
    monkeypatch.setattr(spec_text.own_files, "trees", {})
    tree = spec_text.own_files()
    assert isinstance(tree, spec_text.CommitTree) and tree.commit == "HEAD"
    assert (tree / "docs/guide.md").read_text() == fixtures["island-guide"]
    assert spec_text.own_files() is tree


def test_form_is_read_in_place_from_the_script_s_own_files_in_a_project_holding_no_canon(fixtures, work, monkeypatch):
    monkeypatch.chdir(project(work, fixtures, {"island-guide": "docs/guide.md"}))
    body, path = dd.declaration(dd.LOG_HOME)
    values, counts, kinds, problems = dd.log_type()
    assert path == dd.LOG_HOME[0] and body and "apply" in kinds and problems == []


@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("inside, given", [("", DESIGN), ("docs", "../" + DESIGN)])
def test_design_in_a_project_holding_no_canon_is_held_to_the_forms_beside_the_script_s_own_code(fixtures, work, monkeypatch, capsys, inside, given):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-drafted": DESIGN})
    assert acted(monkeypatch, root / inside, dd.check_design_form, given) == 0
    assert "0 problems" in capsys.readouterr().out


MODULES = "design-script-test-sets.md"
HISTORICAL_LAYOUT = pytest.mark.parametrize("layout", [
    pytest.param("legacy", marks=pytest.mark.reads(MODULES, "tides-flat-scope", "tides-flat-checks")),
    pytest.param("package", marks=pytest.mark.reads(
        MODULES, "tides-host", "tides-nested-checks", "tides-package-checks", "tides-rule")),
])
CHECK_MODULES = pytest.mark.reads(MODULES, "tides-tree", "tides-code-checks", "tides-later-checks")


@pytest.fixture
def historical_library(work, fixtures, layout):
    base = ".ai/skills/lib/"
    owned = base if layout == "legacy" else base + "spec-of-record/"
    files = {"island-guide": "docs/guide.md", "tides-tree": owned + "spec_text.py",
             "tides-code-checks": owned + "code_checks.py"}
    if layout == "legacy":
        entry = owned + "spec_checks.py"
        files.update({"tides-flat-scope": spec_text.SCOPE_TREE_HOME, "tides-flat-checks": entry})
    else:
        entry = owned + "spec_checks/__init__.py"
        files.update({"tides-host": base + "spec_checks.py", "tides-package-checks": entry,
                      "tides-nested-checks": owned + "rules/nested/__init__.py",
                      "tides-rule": owned + "rules/nested/checks.py"})
    root = project(work, fixtures, files)
    if layout == "package":
        (root / owned / "rules/__init__.py").touch()
    committed(root)
    (root / entry).write_text(fixtures["tides-later-checks"], encoding="utf-8")
    return root, entry


@HISTORICAL_LAYOUT
@CHECK_MODULES
def test_historical_checks_read_the_committed_modules_even_beside_a_host_namesake(historical_library):
    root, _ = historical_library
    assert dd.checks_over(root, "HEAD")["findings"] == [["HEAD", "committed"]]


@HISTORICAL_LAYOUT
@CHECK_MODULES
def test_search_lists_only_the_committed_library(historical_library, layout):
    import search

    root, entry = historical_library
    tree = spec_text.CommitTree(root)
    listed = search.listed(tree, tree)
    assert entry in listed
    if layout == "package":
        assert ".ai/skills/lib/spec_checks.py" not in listed


HOST_MODULES = pytest.mark.reads(MODULES, "tides-host", "tides-host-decisions")


@pytest.fixture
def before_adoption(work, fixtures):
    root = project(work, fixtures, {"island-guide": "docs/guide.md",
                                    "tides-host-decisions": ".ai/skills/lib/constructs.py"})
    host = root / ".ai/skills/lib"
    for name in ("code_checks", "spec_checks", "spec_text"):
        (host / (name + ".py")).write_text(fixtures["tides-host"], encoding="utf-8")
    return committed(root)


@HOST_MODULES
def test_host_modules_do_not_establish_library_ownership(before_adoption):
    assert spec_text.library_at(spec_text.CommitTree(before_adoption)) is None


@HOST_MODULES
def test_host_decisions_are_excluded_before_adoption(before_adoption):
    assert "host" not in dd.prior_decisions(spec_text.CommitTree(before_adoption))


@HOST_MODULES
def test_historical_checks_remain_available_before_adoption(before_adoption):
    assert "findings" in dd.checks_over(before_adoption, "HEAD")
