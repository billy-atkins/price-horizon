"""The design script's test comparison: which designs the script of the last commit and the script as it stands read
differently, each side reading the forms of its own copy of the project's files.

It makes those copies within the folder of the run making it and leaves nothing of them behind. Made by hand, it keeps
the last run's report. Where it cannot be made, it says so. Each test places a project of fixtures whose script at the
design script's place is a stand-in, under version control wherever the comparison is to be made."""
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

from design_script_set import committed, git, project, spec_text

pytestmark = [pytest.mark.reads("design-script-compared.md", "stand-in-design-script", "status-form"),
              pytest.mark.reads("design-script-designs.md", "ferry-design-approved", "ferry-design-drafted")]
COMPARISON = Path(__file__).parent / "comparison.py"
SCRIPT, FORM, PLANS = ".ai/skills/lib/design_documents.py", "specs/status-form.md", ".ai/plans/design-specs"
DRAFTED, APPROVED = PLANS + "/first-design.md", PLANS + "/second-design.md"


def compared(root, *args):
    done = subprocess.run([sys.executable, "-B", str(COMPARISON)] + list(args), cwd=root, capture_output=True, text=True, encoding="utf-8", **spec_text.background_worker())
    return done.returncode, done.stdout + done.stderr


def stand_in(work, fixtures, versioned=True):
    root = project(work, fixtures, {"stand-in-design-script": SCRIPT, "status-form": FORM, "ferry-design-drafted": DRAFTED,
                                    "ferry-design-approved": APPROVED})
    return committed(root) if versioned else root


@pytest.mark.parametrize("changed, listed", [
    ({}, []),
    pytest.param({"stand-in-design-script-marking-approval": SCRIPT}, [APPROVED], marks=pytest.mark.reads("design-script-compared.md",
        "stand-in-design-script-marking-approval")),
    pytest.param({"status-form-renamed": FORM}, [DRAFTED, APPROVED], marks=pytest.mark.reads("design-script-compared.md", "status-form-renamed")),
])
def test_comparison_lists_each_design_the_two_sides_read_differently(fixtures, work, changed, listed):
    root = stand_in(work, fixtures)
    project(work, fixtures, changed)
    code, out = compared(root, PLANS)
    assert code == 0, out
    assert sorted(line[len("design "):] for line in out.split("\n") if line.startswith("design ")) == sorted(listed)
    assert "%d design%s read differently, of 2" % (len(listed), "" if len(listed) == 1 else "s") in out


@pytest.mark.reads("design-script-compared.md", "stand-in-design-script-marking-approval")
def test_comparison_leaves_no_worktree_behind(fixtures, work):
    root = stand_in(work, fixtures)
    project(work, fixtures, {"stand-in-design-script-marking-approval": SCRIPT})
    code, out = compared(root, PLANS)
    assert code == 0, out
    # nothing left of its copies: under .ai/tmp, only the turn's file it keeps in the run folder
    assert [p.relative_to(root).as_posix() for p in (root / ".ai/tmp").rglob("*") if p.is_file()] == [spec_text.TEST_RUN + "/" + spec_text.TEST_RUN_TURN]
    assert git(root, "worktree", "list").count("\n") == 0 and git(root, "status", "--porcelain", "--untracked-files=no") == "M " + SCRIPT


def loaded(monkeypatch, root, named=None):
    """The comparison as a run naming it the folder `named` makes it in `root`, or, given none, as one made there by
    hand, loaded in the test's own process."""
    monkeypatch.chdir(root)
    if named:
        monkeypatch.setenv(spec_text.TEST_RUN_NAMED, str(named))
    else:
        monkeypatch.delenv(spec_text.TEST_RUN_NAMED, raising=False)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(sys, "dont_write_bytecode", sys.dont_write_bytecode)
    spec = importlib.util.spec_from_file_location("design_script_comparison", COMPARISON)
    comparison = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(comparison)
    return comparison


def test_a_comparison_by_hand_keeps_the_last_runs_report(fixtures, work, monkeypatch, capsys):
    root = stand_in(work, fixtures)
    report = root / spec_text.TEST_RUN / spec_text.TEST_REPORT
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("<testsuites/>", encoding="utf-8")
    assert loaded(monkeypatch, root).main(["comparison.py", PLANS]) == 0, capsys.readouterr()
    assert report.read_text(encoding="utf-8") == "<testsuites/>"


@pytest.mark.parametrize("named", [False, True])
def test_the_comparisons_copies_stand_within_the_folder_of_the_run_making_it(fixtures, work, monkeypatch, named):
    # made by a run, within the folder that run names it; made by hand, within the project's run folder
    root = stand_in(work, fixtures, versioned=False)
    folder = (work / "a-runs-folder") if named else root / spec_text.TEST_RUN
    comparison = loaded(monkeypatch, root, folder if named else None)
    sides = (comparison.THEN, comparison.NOW)
    assert all(folder.resolve() in side.parents for side in sides) and sides[0] != sides[1]


@pytest.mark.parametrize("versioned, given, said", [
    (True, "docs", "design-script-comparison takes plans folders"),
    (False, PLANS, "cannot be made"),
])
def test_comparison_that_cannot_be_made_says_so(fixtures, work, versioned, given, said):
    code, out = compared(stand_in(work, fixtures, versioned), given)
    assert code == 2 and said in out
