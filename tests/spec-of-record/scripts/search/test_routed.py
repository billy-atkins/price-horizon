"""Which way a search goes: to the process serving the project where its files stand in the project's own folder, in
its asker's own process wherever else they stand, a worktree copy of the project among them; and what a serving
process refuses."""
import pytest

from search_set import answer_of, project, search, SKILL_FOLDER
import search._requirements as search_requirements
import search._transport as search_transport

reads_heron = pytest.mark.reads("search-heron-project.md", "heron-spec")


def written(work, fixtures, name="served"):
    return project(work / name, fixtures, {"heron-spec": "specs/target.md"})


@pytest.fixture(params=["project", "independent", pytest.param("linked", marks=pytest.mark.reads(
    "search-heron-project.md", "common-folder-of-a-worktree", "git-file-of-a-worktree"))])
def route(work, fixtures, request):
    """Only the project folder is served, even when a copy shares its repository."""
    root = work / "main"
    root.mkdir(parents=True)
    if request.param == "project":
        return root, root, search.Served
    folder = work / "copy"
    folder.mkdir()
    if request.param == "linked":
        metadata = root / ".git" / "worktrees" / "copy"
        metadata.mkdir(parents=True)
        (folder / ".git").write_text(fixtures["git-file-of-a-worktree"].replace("{metadata}", "../main/.git/worktrees/copy"), encoding="utf-8")
        (metadata / "commondir").write_text(fixtures["common-folder-of-a-worktree"], encoding="utf-8")
        assert search.project_root_of(folder) == root.resolve()
    return root, folder, search.Local


def test_a_search_goes_to_the_serving_process_only_where_its_files_stand_in_the_project_s_own_folder(route):
    root, folder, routed = route
    assert search.is_served(folder, project=root) == (routed is search.Served)
    assert type(search.search_of(folder, project=root)) is routed


@reads_heron
def test_searches_of_a_folder_not_served_made_at_once_each_answer_in_their_asker_s_process(fixtures, work, served):
    alone = [str(p) for p in search.search_of(written(work, fixtures, "alone")).terms("heron").places]
    root = written(work, fixtures)
    started = [served.searcher(root, "terms", "heron", served=False) for _ in range(4)]
    answers = [answer_of(s) for s in started]
    assert all(said.get("places") == alone and said.get("served") is None for said in answers)
    assert not (root / search.PROCESS).exists()


@reads_heron
def test_a_request_without_the_process_s_key_is_refused_as_unauthorized(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    address = search.read_address(root / search.PROCESS)
    status, headers, _ = search_transport._request(dict(address, key="not-the-key"), "GET", "/health/live")
    assert status == 401 and headers.get("WWW-Authenticate") == "Bearer"


@reads_heron
def test_a_request_bearing_the_key_is_answered_naming_the_project_root_and_the_process(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    address = search.read_address(root / search.PROCESS)
    status, headers, body = search_transport._request(address, "GET", "/health/live")
    assert status == 200 and search_transport._names(headers, root.resolve(), address["pid"]) and body["pid"] == address["pid"]


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@reads_heron
def test_the_command_over_another_project_leaves_both_serving_folders_absent(fixtures, work, monkeypatch, capsys):
    root = written(work, fixtures)
    home = work / "installation"
    home.mkdir()
    # Keep the installed model available to the real requirements check.
    model = search.model_folder()
    monkeypatch.setattr(search_requirements, "model_folder", lambda: model)
    monkeypatch.setattr(search_requirements, "home", lambda: home)
    (root / SKILL_FOLDER).mkdir(parents=True)
    monkeypatch.chdir(root)
    ran = search.main(["search", "--show-term-uses", "heron", "--output", "searches/heron.md"])
    assert ran == 0, capsys.readouterr().out
    assert "specs/target.md" in (root / "searches" / "heron.md").read_text(encoding="utf-8")
    assert not (home / search.PROCESS).exists() and not (root / search.PROCESS).exists()
