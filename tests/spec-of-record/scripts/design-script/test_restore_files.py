"""--restore-files: files put back as the copy holds them, in a project with no last commit."""
import pytest

from design_script_set import DESIGN, acted, committed, design_documents as dd, git, project

NOTING = "ferry-design-applying-to-the-guide-and-the-tides-noting-a-user-edit"
pytestmark = [
    pytest.mark.reads("design-script-ferry.md", "island-guide"),
    pytest.mark.reads("design-script-pages.md", "notes-citing-nothing"),
    pytest.mark.action("--restore-files"),
]
GUIDE, NOTES, TIDES = "docs/guide.md", "docs/notes.md", "data/tides.txt"


def applied(work, fixtures, design="ferry-design-applying"):
    """-> the root of a project whose copy was kept, and whose guide, notes and a file outside the scope then changed:
    one edited, one added in a folder of its own and one removed."""
    root = project(work, fixtures, {"island-guide": GUIDE, design: DESIGN})
    project(work, fixtures, {"notes-citing-nothing": TIDES})
    dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / GUIDE).write_text(fixtures["island-guide"] + "\nA later line.\n", encoding="utf-8", newline="\n")
    project(work, fixtures, {"notes-citing-nothing": "docs/new/notes.md"})
    (root / TIDES).unlink()
    return root


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.passes
@pytest.mark.parametrize("repository", [False, True], ids=["under-no-version-control", "no-commit-yet"])
def test_each_file_named_is_put_back_and_no_other(fixtures, work, monkeypatch, capsys, repository):
    root = applied(work, fixtures)
    if repository:
        git(root, "init", "-q")
    assert acted(monkeypatch, root, dd.restore_files, [DESIGN, GUIDE, "docs/new/notes.md"]) == 0
    said = capsys.readouterr().out
    assert GUIDE + ": restored from the copy" in said and "docs/new/notes.md: removed" in said and "2 files" in said
    assert (root / GUIDE).read_text(encoding="utf-8") == fixtures["island-guide"]
    assert not (root / "docs/new").exists() and not (root / TIDES).exists()
    assert acted(monkeypatch, root, dd.restore_files, [DESIGN, TIDES]) == 0
    assert (root / TIDES).read_text(encoding="utf-8") == fixtures["notes-citing-nothing"]
    assert dd.before(root, root / DESIGN).changes() == []


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reports
def test_a_file_that_has_not_changed_stops_every_restore(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures)
    for path in (DESIGN, "../outside.md", "docs/none.md"):
        assert acted(monkeypatch, root, dd.restore_files, [DESIGN, GUIDE, path]) == 1
        assert "it is no file of the project changed since the copy was kept" in capsys.readouterr().out
    assert (root / GUIDE).read_text(encoding="utf-8").endswith("A later line.\n")


@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", NOTING)
def test_a_file_holding_the_users_edit_is_refused(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, NOTING)
    users = sorted(dd.logged_places(fixtures[NOTING], "user-edit"))
    for path in users:
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("The user's own line.\n", encoding="utf-8")
    assert users and acted(monkeypatch, root, dd.restore_files, [DESIGN, *users]) == 1
    assert "a user-edit entry names it" in capsys.readouterr().out
    assert all((root / path).read_text(encoding="utf-8") == "The user's own line.\n" for path in users)


@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reports
@pytest.mark.parametrize("commit, said", [(True, "version control reverts the files"), (False, "keeps no copy to restore from")],
                         ids=["a-last-commit", "no-copy"])
def test_without_a_copy_to_stand_in_for_a_commit_nothing_is_restored(fixtures, work, monkeypatch, capsys, commit, said):
    root = applied(work, fixtures)
    if commit:
        committed(root)
    else:
        dd.drop(dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    kept = (root / GUIDE).read_text(encoding="utf-8")
    assert acted(monkeypatch, root, dd.restore_files, [DESIGN, GUIDE]) == 1
    assert said in capsys.readouterr().out and (root / GUIDE).read_text(encoding="utf-8") == kept
