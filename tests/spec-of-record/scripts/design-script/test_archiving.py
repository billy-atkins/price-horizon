"""A brief found and archived, and a finished design archived with its folder of working files deleted."""
import os
import stat
from pathlib import Path

import pytest

from design_script_set import acted, design_documents as dd, held, plans_linked, project, workstack
import design_evidence._vocabulary as design_documents_vocabulary
import shutil

PLANS, CODE_PLANS = ".ai/plans/design-specs", ".ai/plans/implement-specs"
BRIEF = ".ai/plans/briefs/notes.md"


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
def test_brief_with_a_designs_heading_is_not_archived_as_a_design(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"harbor-dredged-complete": BRIEF})
    assert acted(monkeypatch, root, dd.archive_design, BRIEF) == 1
    assert "no plans folder" in capsys.readouterr().out
    assert (root / BRIEF).is_file()


NAMES = pytest.mark.parametrize("name", ["notes.md", "-notes.md", "--help"])


def brief_at(work, monkeypatch, path):
    """-> a brief written at a path of the briefs' folder, the project's folder made the current one."""
    brief = work / ".ai/plans/briefs" / path
    brief.parent.mkdir(parents=True)
    brief.write_bytes(b"thoughts")
    monkeypatch.chdir(work)
    monkeypatch.setattr(design_documents_vocabulary, "PLANS", PLANS)
    return brief


@pytest.mark.action("--find-brief")
@pytest.mark.passes
@NAMES
def test_brief_is_found_by_its_name_and_given_its_selection(work, monkeypatch, capsys, name):
    brief_at(work, monkeypatch, name)
    assert dd.main(["design-specs.py", "--find-brief", "./" + name]) == 0
    path, selection = capsys.readouterr().out.splitlines()
    assert path == ".ai/plans/briefs/" + name and selection == "Selection: " + dd.locate_brief("./" + name)[1]


@pytest.mark.action("--archive-brief")
@pytest.mark.passes
@NAMES
def test_selected_brief_is_archived_under_its_own_name(work, monkeypatch, name):
    active = brief_at(work, monkeypatch, name)
    selection = dd.locate_brief("./" + name)[1]
    assert dd.main(["implement-specs.py", "--archive-brief", "./" + name, selection], CODE_PLANS) == 0
    assert (active.parent / "archive" / name).read_bytes() == b"thoughts" and not active.exists()


@pytest.mark.action("--find-brief")
@pytest.mark.passes
@NAMES
def test_archived_brief_is_found_by_its_own_name(work, monkeypatch, capsys, name):
    brief_at(work, monkeypatch, "archive/" + name)
    assert dd.main(["design-specs.py", "--find-brief", "./" + name]) == 0
    assert capsys.readouterr().out.strip() == ".ai/plans/briefs/archive/" + name


def selected_brief(work, monkeypatch):
    """-> (the brief notes.md written in its folder, its place in the archive, its Selection)."""
    active = work / ".ai/plans/briefs/notes.md"
    archived = active.parent / "archive" / active.name
    archived.parent.mkdir(parents=True)
    active.write_bytes(b"thoughts")
    monkeypatch.chdir(work)
    return active, archived, dd.locate_brief(active.name)[1]


@pytest.mark.action("--archive-brief")
@pytest.mark.reports
def test_brief_changed_since_its_selection_is_not_moved(work, monkeypatch, capsys):
    active, archived, selection = selected_brief(work, monkeypatch)
    active.write_bytes(b"new thoughts")
    assert dd.archive_brief([active.name, selection]) == 1
    assert "changed" in capsys.readouterr().err
    assert active.read_bytes() == b"new thoughts" and not archived.exists()


@pytest.mark.action("--archive-brief")
@pytest.mark.reports
def test_brief_whose_name_an_archived_one_holds_is_not_moved(work, monkeypatch, capsys):
    active, archived, selection = selected_brief(work, monkeypatch)
    archived.write_bytes(b"original")
    assert dd.archive_brief([active.name, selection]) == 1
    assert "ambiguous" in capsys.readouterr().err
    assert active.read_bytes() == b"thoughts" and archived.read_bytes() == b"original"


@pytest.mark.action("--find-brief")
@pytest.mark.reports
def test_lookup_refuses_a_name_two_briefs_hold(work, monkeypatch, capsys):
    active, archived, _ = selected_brief(work, monkeypatch)
    archived.write_bytes(b"original")
    assert dd.find_brief(active.name) == 1
    assert "ambiguous" in capsys.readouterr().err


@pytest.mark.action("--find-brief")
@pytest.mark.reports
@pytest.mark.parametrize("name, reason", [("absent.md", "missing"), ("../other.md", "filename")])
def test_lookup_refuses_missing_or_external_briefs(work, monkeypatch, capsys, name, reason):
    assert acted(monkeypatch, work, dd.find_brief, name) == 1
    assert reason in capsys.readouterr().err


def with_folder(root, name):
    """-> the folder of working files of the design of this name, holding a report and a file a reader marked
    read-only, which Windows refuses to delete unless its mark is cleared."""
    folder = root / ".ai/tmp/design-specs" / name
    (folder / "reports/self-review").mkdir(parents=True)
    (folder / "reports/self-review/1.md").write_text("# a report\n", encoding="utf-8")
    kept = folder / "backups/guide.md"
    kept.parent.mkdir()
    kept.write_text("a backup\n", encoding="utf-8")
    os.chmod(kept, stat.S_IREAD)
    return folder


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.parametrize("name, status", [("harbor-dredged", "complete"), ("pier-closed", "abandoned")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_finished_design_is_archived_and_its_folder_deleted(fixtures, work, monkeypatch, capsys, name, status):
    root = workstack(work, fixtures)
    folder = with_folder(root, name)
    for parent in (folder / "tests", root / ".ai/tmp/tests", folder.parent / "other/tests"):
        parent.mkdir(parents=True, exist_ok=True)
        (parent / "report.xml").write_bytes(b"original")
    before = held(root, PLANS)
    assert acted(monkeypatch, root, dd.archive_design, "%s/%s.md" % (PLANS, name)) == 0
    assert (root / ".ai/tmp/tests/report.xml").read_bytes() == b"original"
    assert (root / ".ai/tmp/tests/turn.lock").exists()
    assert (folder.parent / "other/tests/report.xml").read_bytes() == b"original"
    after = held(root, PLANS)
    assert after.pop("%s/archive/%s.md" % (PLANS, name)) == before.pop("%s/%s.md" % (PLANS, name))
    assert after == before and not folder.exists() and (root / ".ai/tmp/design-specs").is_dir()
    out = capsys.readouterr().out
    assert "== archive-design %s [%s]" % (name, status) in out and "its folder .ai/tmp/design-specs/%s deleted" % name in out


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_read_through_a_linked_plans_folder_has_its_own_projects_folder_deleted(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    other = plans_linked(root)
    folder, elsewhere = with_folder(root, "pier-closed"), other / ".ai/tmp/design-specs/pier-closed"
    elsewhere.mkdir(parents=True)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/pier-closed.md") == 0
    assert not folder.exists() and elsewhere.is_dir() and (other / PLANS / "archive/pier-closed.md").is_file()
    assert "its folder .ai/tmp/design-specs/pier-closed deleted" in capsys.readouterr().out


def archived_cut_short(work, fixtures, monkeypatch):
    """-> (the project's root, the design's folder, the exit status) of an archiving whose deletion of the design's folder
    failed after its first file."""
    root = workstack(work, fixtures)
    folder = with_folder(root, "harbor-dredged")

    def cut_short(path, **kwargs):
        (Path(path) / "reports/self-review/1.md").unlink()
        raise PermissionError("a file is held open")

    with monkeypatch.context() as failing:
        failing.setattr(shutil, "rmtree", cut_short)
        return root, folder, acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md")


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_deletion_cut_short_leaves_the_design_in_its_plans_folder(fixtures, work, monkeypatch, capsys):
    root, folder, status = archived_cut_short(work, fixtures, monkeypatch)
    assert status == 1 and folder.is_dir()
    assert (root / PLANS / "harbor-dredged.md").is_file() and not (root / PLANS / "archive/harbor-dredged.md").exists()
    assert (root / ".ai/tmp/tests/turn.lock").exists()
    assert "its design document stays in its plans folder" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_second_run_finishes_an_archiving_cut_short(fixtures, work, monkeypatch):
    root, folder, _ = archived_cut_short(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md") == 0
    assert (root / PLANS / "archive/harbor-dredged.md").is_file() and not folder.exists()


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_finished_design_holding_no_folder_is_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md") == 0
    assert (root / PLANS / "archive/harbor-dredged.md").is_file() and not (root / PLANS / "harbor-dredged.md").exists()
    assert "it had no folder under .ai/tmp/, so none was deleted" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_unfinished_design_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    folder = with_folder(root, "quay-rebuilt")
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/quay-rebuilt.md") == 1
    assert held(root) == before and folder.is_dir()
    assert "its Status is in-progress, and only a finished design, complete or abandoned, is archived" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_whose_name_an_archived_design_holds_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    (root / PLANS / "tide-tables-printed.md").write_bytes((root / PLANS / "archive/tide-tables-printed.md").read_bytes())
    folder = with_folder(root, "tide-tables-printed")
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/tide-tables-printed.md") == 1
    assert held(root) == before and folder.is_dir()
    assert "an archived design already holds its name, at %s/archive/tide-tables-printed.md" % PLANS in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_in_no_plans_folder_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/archive/tide-tables-printed.md") == 1
    assert held(root) == before
    assert "it stands in no plans folder, so it is read as no design of the workstack and written by no action" in capsys.readouterr().out
