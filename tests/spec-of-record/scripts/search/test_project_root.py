"""The project root and the files worked over: which files a search naming no project works over, where the model is
found, and where a command-line search writes its result: the file its caller names, at whatever depth it stands."""
from pathlib import Path

import pytest

from search_set import HERON, PROJECT_FILES, READS_HERON, SKILL_FOLDER, places_in, project, run_entry, search
import search._commands as search_commands
import search._requirements as search_requirements


@pytest.fixture(params=["the-project-root", pytest.param("a-copy-version-control-made", marks=pytest.mark.reads(
    "search-heron-project.md", "common-folder-of-a-worktree", "git-file-of-a-worktree")), "under-no-version-control"])
def folders(work, fixtures, request):
    """The folder under test and the project it belongs to, using Git's on-disk layout."""
    root = work / "main"
    root.mkdir(parents=True)
    if request.param == "under-no-version-control":
        return root, root
    (root / ".git").mkdir()
    if request.param == "the-project-root":
        return root, root
    second = root / ".ai" / "tmp" / "worktrees" / "second"
    second.mkdir(parents=True)
    metadata = root / ".git" / "worktrees" / "second"
    metadata.mkdir(parents=True)
    (second / ".git").write_text(fixtures["git-file-of-a-worktree"].replace("{metadata}", metadata.as_posix()), encoding="utf-8")
    (metadata / "commondir").write_text(fixtures["common-folder-of-a-worktree"], encoding="utf-8")
    return second, root


def test_the_project_root_of_a_folder_is_the_one_holding_its_repository_or_the_folder_itself(folders):
    folder, expected = folders
    assert search.project_root_of(folder) == expected.resolve()


def test_the_search_s_home_is_the_project_root_of_the_files_its_code_stands_in():
    assert search.home() == search.project_root_of(PROJECT_FILES)


def test_with_no_generation_selected_the_model_stands_in_the_project_s_scratch(work, monkeypatch):
    monkeypatch.setattr(search_requirements, "home", lambda: work)
    assert search.model_folder() == work / search.SCRATCH / "model"


def test_a_generation_selected_is_where_the_model_stands(work, monkeypatch):
    monkeypatch.setattr(search_requirements, "home", lambda: work)
    generation = work / search.SCRATCH / "model-herons"
    generation.mkdir(parents=True)
    (generation.parent / "active-model").write_text(generation.name, encoding="ascii")
    assert search.model_folder() == generation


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
    monkeypatch.setattr(search_commands, "__file__", str(fallback / ".ai/skills/lib/spec-of-record/search/_commands.py"))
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
