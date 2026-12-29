"""--check-tests given paths: each path decided before any test runs, a working file and a path naming neither a
file of the project nor a change against the last commit refused with no test run, and a file the change deleted
taken as a changed file, its script's tests run. Each project holds the guide's set of tests, committed."""
import pytest

from design_script_set import TEST_SET_READS, acted, committed, design_documents as dd, make_test_set
import design_documents._tests_run as design_documents_tests_run

pytestmark = list(TEST_SET_READS) + [pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")]


def ran_for(output):
    """-> {a script: the changed files its tests were run for} of what a run gave."""
    return dict(line[len("the tests of "):].split(", run for ", 1) for line in output.split("\n") if line.startswith("the tests of "))


@pytest.fixture
def forbid_test_run(monkeypatch):
    def unexpected_run(*args, **kwargs):
        pytest.fail("test execution started for a refused path")

    monkeypatch.setattr(design_documents_tests_run, "tests_run", unexpected_run)


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("given, why", [
    (".ai/plans/design-specs/ferry-times-in-the-guide.md", "it is a working file, which holds no script's file"),
    ("tools/guid.py", "it names neither a file of the project nor a change against the last commit"),
])
def test_path_it_cannot_test_is_refused_and_no_test_run(fixtures, work, monkeypatch, capsys, given, why, forbid_test_run):
    root = committed(make_test_set(work, fixtures))
    assert acted(monkeypatch, root, dd.check_tests, ["tools/guide.py", given]) == 1
    out = capsys.readouterr().out
    assert "== check-tests, not run\n%s\n  refused: %s, so no test is run" % (given, why) in out
    assert "$ python -B -m pytest" not in out and "\n1 problem\n" in out


@pytest.mark.action("--check-tests")
@pytest.mark.reports
@pytest.mark.parametrize("outside", [False, True])
def test_folder_or_file_outside_the_project_is_refused_and_no_test_run(fixtures, work, monkeypatch, capsys, outside, forbid_test_run):
    root = committed(make_test_set(work, fixtures))
    given = "tools"
    if outside:
        (work / "guide.py").write_bytes((root / "tools/guide.py").read_bytes())
        given = str(work / "guide.py")
    assert acted(monkeypatch, root, dd.check_tests, [given]) == 1
    out = capsys.readouterr().out
    assert "refused: it names neither a file of the project nor a change against the last commit, so no test is run" in out
    assert "$ python -B -m pytest" not in out and "\n1 problem\n" in out


@pytest.mark.action("--check-tests")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_file_the_change_deleted_is_taken_and_its_scripts_tests_run(fixtures, work, monkeypatch, capsys):
    root = committed(make_test_set(work, fixtures, {"island-guide": "docs/guide.md"}))
    (root / "docs/guide.md").unlink()
    assert acted(monkeypatch, root, dd.check_tests, ["docs/guide.md"]) == 0
    out = capsys.readouterr().out
    assert ran_for(out) == {"guide": "docs/guide.md"} and "\n0 problems\n" in out
