"""The project root and the files worked over: which files a search naming no project works over, where the model is
found, and where a command-line search writes its result: the file its caller names, at whatever depth it stands."""
from pathlib import Path

import pytest

from search_set import HERON, PROJECT_FILES, READS_HERON, SKILL_FOLDER, git, places_in, project, run_entry, search


@pytest.fixture
def folders(fixtures, work):
    """-> (a project's root under git, a copy of its files version control made among its working files, and the
    root of a project under no version control)."""
    root = project(work / "main", fixtures, HERON)
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "a project made for a test")
    second = root / ".ai" / "tmp" / "worktrees" / "second"
    git(root, "worktree", "add", "-q", "--detach", str(second), "HEAD")
    return root, second, project(work / "loose", fixtures, HERON)


@READS_HERON[0]
@pytest.mark.parametrize("which, main", [(0, 0), (1, 0), (2, 2)], ids=["the-project-root", "a-copy-version-control-made", "under-no-version-control"])
def test_the_project_root_of_a_folder_is_the_one_holding_its_repository_or_the_folder_itself(folders, which, main):
    assert search.project_root_of(folders[which]) == folders[main].resolve()


def test_the_default_model_location_is_project_scratch_until_a_generation_is_selected(work, monkeypatch):
    assert search.home() == search.project_root_of(PROJECT_FILES)
    monkeypatch.setattr(search, "home", lambda: work)
    assert search.model_folder() == work / search.SCRATCH / "model"


@READS_HERON[0]
@pytest.mark.parametrize("under", ["", "specs"], ids=["at-its-root", "in-a-folder-of-it"])
def test_a_search_naming_no_project_works_over_the_files_holding_the_working_directory(fixtures, work, monkeypatch, under):
    root = project(work / "heron", fixtures, HERON)
    (root / SKILL_FOLDER).mkdir(parents=True)
    monkeypatch.chdir(root / under)
    assert search.files_worked_over() == root.resolve()


def test_a_search_run_outside_every_project_works_over_the_files_its_own_code_stands_in(work, monkeypatch):
    monkeypatch.chdir(work)
    markers = {folder / SKILL_FOLDER for folder in (work, *work.parents)}
    is_dir = Path.is_dir
    monkeypatch.setattr(Path, "is_dir", lambda path: path not in markers and is_dir(path))
    fallback = work / "separate-installation"
    monkeypatch.setattr(search, "__file__", str(fallback / ".ai/skills/lib/search.py"))
    assert search.files_worked_over() == fallback.resolve()


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
def test_the_entry_script_run_in_a_project_writes_its_result_to_the_file_named_and_none_in_the_search_s_own_scratch(fixtures, work):
    root = project(work / "heron", fixtures, HERON)
    ran, printed = run_entry(root, "--show-term-uses", "heron", "--output", ".ai/tmp/design-specs/a-design/searches/builder/heron.md")
    assert ran == 0 and places_in(root / ".ai/tmp/design-specs/a-design/searches/builder/heron.md")
    assert not list((root / search.SCRATCH).rglob("*.md"))


def deep(work, length):
    """-> a folder whose path is `length` characters long."""
    folder = work
    if len(str(work)) >= length:
        return work
    if len(str(work)) == length - 1:
        return work / "d"
    while len(str(folder / "a-folder-standing-deep")) <= length - 2:
        folder = folder / "a-folder-standing-deep"
    return folder / ("d" * (length - len(str(folder)) - 1))


def test_a_result_written_to_a_long_path_its_caller_names_is_written_whole_and_reopened(work):
    # a path past the 260 characters Windows held a path to before long paths were enabled, as the setup has them
    path = deep(work, length=262) / "the-reeds.md"
    result = search.Result("terms", "reeds", [], "as asked", "complete", [])
    result.snapshot = "0" * 16
    assert result.write(path) == path and len(str(path.resolve())) > 260
    assert search.Result.check(path) == []
