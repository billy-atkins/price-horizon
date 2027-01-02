"""Git absent or failing: a search of a commit's files stops and says which case it is in, and a search of any other
target answers the same whatever version control holds.

Four copies of one small project are written once in the file's folder: one committed under git, one whose
repository holds a HEAD git cannot read, one under no repository below the run's folder, where the run keeps git from
looking, and one committed under git whose spec's object has since been spoiled. A test that keeps git from the search
sets the path to an empty folder for the test alone.

A project with no last commit may hold the copy a design keeps in its place. A search of the committed files then reads
that copy, and gives what it gives over the same files committed.
"""
import shutil

import pytest

from search_set import HERON, ask, git, project, search
import subprocess

pytestmark = pytest.mark.reads("search-heron-project.md", *HERON)
SECTION = "specs/target.md § Target"
TARGETS = {"current": {}, "working": {"target": search.WORKING, "paths": [".ai/plans"]}, "committed": {"target": search.COMMITTED_OPERATIVE}}


def committed(root):
    git(root, "init", "-q")
    git(root, "add", "specs", "code")
    git(root, "commit", "-q", "-m", "first")
    return root


@pytest.fixture
def projects(shared, fixtures):
    """Build each project on selection so a case consumes only its selected variants."""
    def build(name):
        folder = shared.folder / name
        if name == "no-git-on-path":
            folder.mkdir()
            return folder
        placed = dict(HERON)
        if name == "unreadable":
            placed["head-git-cannot-read"] = ".git/HEAD"
        root = project(folder, fixtures, placed)
        if name in ("under-git", "spoiled"):
            committed(root)
        if name == "spoiled":
            oid = git(root, "rev-parse", "HEAD:specs/target.md")
            obj = root / ".git" / "objects" / oid[:2] / oid[2:]
            obj.chmod(0o666)
            obj.write_bytes(fixtures["spoiled-git-object"].encode("utf-8"))
        return root

    return lambda name: shared.once(("project", name), lambda: build(name))


def answered(opened, root, scratch, **given):
    """-> the places a search of a target gives for a word and for the citers of a section."""
    s = opened(root, scratch=scratch, **given)
    return ([str(p) for p in s.terms("heron").places], [str(p) for p in s.citers(SECTION).places])


@pytest.fixture
def under_git(shared, projects):
    """-> {target: places} each target gives over the project under git, with git at hand."""
    return shared.once("under-git", lambda: {name: answered(shared.opened, projects("under-git"), shared.folder / ("index-" + name), **given)
                                             for name, given in TARGETS.items()})


@pytest.mark.parametrize("name, case", [("under-git", search.GIT), pytest.param("unreadable", search.GIT,
    marks=pytest.mark.reads("search-heron-project.md", "head-git-cannot-read")), ("under-none", search.NONE_READ), pytest.param("spoiled",
    search.GIT, marks=pytest.mark.reads("search-commits.md", "spoiled-git-object"))])
def test_the_case_a_project_is_in_is_told_from_its_files(projects, name, case):
    assert search.version_control(projects(name)) == case


@pytest.mark.action("--show-term-uses", "--show-citers")
@pytest.mark.passes("--show-term-uses")
@pytest.mark.parametrize("target, counts", [
    pytest.param("current", (3, 0), marks=pytest.mark.reports("--show-citers")),
    pytest.param("working", (2, 2), marks=pytest.mark.passes("--show-citers")),
    pytest.param("committed", (3, 0), marks=pytest.mark.reports("--show-citers")),
])
def test_with_git_at_hand_each_target_answers_over_the_project_under_git(under_git, target, counts):
    terms, citers = under_git[target]
    assert (len(terms), len(citers)) == counts


@pytest.mark.parametrize("name, hidden, said, unsaid", [
    pytest.param("unreadable", False, ["git answered with a failure", "`git rev-parse --verify HEAD^{commit}`", "git answered: fatal:"], None,
        marks=pytest.mark.reads("search-heron-project.md", "head-git-cannot-read")),
    ("under-none", False, ["under no version control the search reads"], None),
    ("under-git", True, ["the project is under git and git is not installed"], "no version control"),
    ("under-none", True, ["under no version control the search reads"], None),
    pytest.param("spoiled", False, ["git gave no content for a file the commit lists", "`git cat-file --batch`", "missing"], None,
        marks=pytest.mark.reads("search-commits.md", "spoiled-git-object")),
], ids=["git-cannot-read-the-repository", "under-no-version-control", "git-not-installed", "under-no-version-control-and-git-not-installed",
        "git-gives-no-content-for-a-file"])
def test_a_search_of_the_committed_files_stops_saying_which_case_it_is_in_and_writes_nothing(projects, opened, work, monkeypatch, name, hidden, said, unsaid):
    if hidden:
        monkeypatch.setenv("PATH", str(projects("no-git-on-path")))
    with pytest.raises(search.CannotSearch) as stopped:
        opened(projects(name), scratch=work / "index", target=search.COMMITTED_OPERATIVE)
    assert all(words in str(stopped.value) for words in said) and not (unsaid and unsaid in str(stopped.value))
    assert not (work / "index").exists()


@pytest.mark.reads("search-commits.md", "spoiled-git-object")
def test_a_search_of_the_committed_files_git_gives_no_content_for_names_the_object(projects, opened, work):
    root = projects("spoiled")
    with pytest.raises(search.CannotSearch) as stopped:
        opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE)
    assert git(root, "rev-parse", "HEAD:specs/target.md") in str(stopped.value)


@pytest.mark.action("--show-term-uses", "--show-citers")
@pytest.mark.passes("--show-term-uses")
@pytest.mark.parametrize("target", [pytest.param("current", marks=pytest.mark.reports("--show-citers")),
                                  pytest.param("working", marks=pytest.mark.passes("--show-citers"))])
@pytest.mark.parametrize("name, hidden", [pytest.param("unreadable", False, marks=pytest.mark.reads("search-heron-project.md",
    "head-git-cannot-read")), ("under-none", False), ("under-git", True), pytest.param("spoiled", False,
    marks=pytest.mark.reads("search-commits.md", "spoiled-git-object"))],
                         ids=["git-cannot-read-the-repository", "under-no-version-control", "git-not-installed", "git-gives-no-content-for-a-file"])
def test_a_search_of_every_other_target_answers_as_it_does_over_the_project_under_git(projects, under_git, opened, work, monkeypatch, name, hidden, target):
    if hidden:
        monkeypatch.setenv("PATH", str(projects("no-git-on-path")))
    assert answered(opened, projects(name), work / "index", **TARGETS[target]) == under_git[target]


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@pytest.mark.parametrize("name, said", [("under-none", "under no version control the search reads"), pytest.param("spoiled",
    "`git cat-file --batch`", marks=pytest.mark.reads("search-commits.md", "spoiled-git-object"))],
                         ids=["under-no-version-control", "git-gives-no-content-for-a-file"])
def test_the_entry_script_s_main_stops_with_the_words_of_a_search_it_cannot_answer_and_no_usage(projects, capsys, name, said):
    assert ask(projects(name), "--show-term-uses", "heron", "--target", search.COMMITTED_OPERATIVE) == 1
    printed = capsys.readouterr().out
    assert said in printed and "usage:" not in printed


@pytest.mark.parametrize("read", [
    lambda opened, root, scratch: opened(root, target=search.COMMITTED_OPERATIVE, scratch=scratch),
    lambda opened, root, scratch: search.operative_files(root, committed=True),
    lambda opened, root, scratch: search.fixture_files(root, committed=True),
], ids=["a-search-opened", "the-operative-files", "the-fixture-files"])
@pytest.mark.parametrize("operation", ["rev-parse", "ls-tree", "cat-file"])
def test_a_reading_of_the_committed_files_git_is_denied_names_the_command(projects, opened, work, monkeypatch, operation, read):
    root = projects("under-git")
    run = subprocess.run

    def deny(command, **kwargs):
        if command[:2] == ["git", operation]:
            raise PermissionError("launch denied")
        return run(command, **kwargs)

    monkeypatch.setattr(subprocess, "run", deny)
    with pytest.raises(search.CannotSearch) as stopped:
        read(opened, root, work / "index")
    assert "git " + operation in str(stopped.value) and "launch denied" in str(stopped.value)


COPY = ".ai/tmp/design-specs/a-design/applying.files"


def copied(root):
    """-> the folder of a copy of the project's files, kept whole in a design's folder as its first apply keeps one."""
    for name in ("specs", "code", "src"):
        shutil.copytree(root / name, root / COPY / name)
    (root / COPY / ".revision").write_text("0" * 64 + "\n", encoding="utf-8")
    return root / COPY


def written(folder):
    """-> {path: content} of every file beneath a folder."""
    return {f.relative_to(folder).as_posix(): f.read_bytes() for f in folder.rglob("*") if f.is_file()}


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.parametrize("repository", [False, True], ids=["under-no-version-control", "no-commit-yet"])
def test_without_a_last_commit_the_committed_files_are_the_copys(fixtures, opened, work, under_git, repository):
    root = project(work / "project", fixtures, HERON)
    if repository:
        git(root, "init", "-q")
    held = written(copied(root))
    (root / "specs/target.md").write_text("# Target\n", encoding="utf-8")
    s = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE)
    found = s.terms("heron")
    assert ([str(p) for p in found.places], [str(p) for p in s.citers(SECTION).places]) == under_git["committed"]
    assert "**Apply Copy:** true" in found.body() and "Commit:**" not in found.body()
    assert search.Result.check(found.write(work / "result.md")) == []
    assert written(root / COPY) == held


def test_a_file_changed_in_the_copy_is_read_again(fixtures, opened, work):
    root = project(work / "project", fixtures, HERON)
    copy = copied(root)
    before = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE).terms("heron").places
    (copy / "specs/target.md").write_text("# Target\n", encoding="utf-8")
    after = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE).terms("heron").places
    assert before and len(after) < len(before)


def test_a_last_commit_is_read_before_a_copy(fixtures, opened, work):
    root = committed(project(work / "project", fixtures, HERON))
    (copied(root) / "specs/target.md").write_text("# Target\n", encoding="utf-8")
    found = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE).terms("heron")
    assert found.last_commit == git(root, "rev-parse", "HEAD") and not found.apply_copy
    assert any("specs/target.md" in str(place) for place in found.places)


def test_a_commit_named_is_never_answered_from_the_copy(fixtures, opened, work):
    root = project(work / "project", fixtures, HERON)
    copied(root)
    with pytest.raises(search.CannotSearch) as stopped:
        opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE, commit="0" * 40)
    assert "no copy stands in for a commit named" in str(stopped.value)
