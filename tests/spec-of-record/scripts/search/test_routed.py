"""Which way a search goes: to the process serving the project where its files stand in the project's own folder, in
its asker's own process wherever else they stand, a worktree copy of the project among them; and what a serving
process refuses."""
import pytest

from search_set import READS_SERVED, SERVED, answer_of, git, project, run_entry, search

pytestmark = READS_SERVED


def written(work, fixtures, name="served"):
    return project(work / name, fixtures, SERVED)


def held(folder):
    return sorted((p.relative_to(folder).as_posix(), p.stat().st_mtime_ns) for p in folder.rglob("*") if p.is_file()) if folder.is_dir() else []


@pytest.mark.parametrize("where, routed", [("the project's own folder", search.Served), ("a folder of its own", search.Local),
                                           ("a worktree copy of the project", search.Local)])
def test_a_search_goes_to_the_serving_process_only_where_its_files_stand_in_the_project_s_own_folder(fixtures, work, where, routed):
    root = written(work, fixtures)
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "the herons")
    git(root, "worktree", "add", "-q", str(work / "worktree"))
    folder = {"the project's own folder": root, "a folder of its own": written(work, fixtures, "elsewhere"),
              "a worktree copy of the project": work / "worktree"}[where]
    assert search.is_served(folder, project=root) == (routed is search.Served)
    assert type(search.search_of(folder, project=root)) is routed


def test_searches_of_a_folder_not_served_made_at_once_each_answer_in_their_asker_s_process(fixtures, work, served):
    alone = [str(p) for p in search.search_of(written(work, fixtures, "alone")).terms("heron").places]
    root = written(work, fixtures)
    started = [served.searcher(root, "terms", "heron", served=False) for _ in range(4)]
    answers = [answer_of(s) for s in started]
    assert all(said.get("places") == alone and said.get("served") is None for said in answers)
    assert not (root / search.PROCESS).exists()


def test_a_request_without_the_process_s_key_is_refused_as_unauthorized(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    address = search.read_address(root / search.PROCESS)
    status, headers, _ = search._request(dict(address, key="not-the-key"), "GET", "/health/live")
    assert status == 401 and headers.get("WWW-Authenticate") == "Bearer"


def test_a_request_bearing_the_key_is_answered_naming_the_project_root_and_the_process(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    address = search.read_address(root / search.PROCESS)
    status, headers, body = search._request(address, "GET", "/health/live")
    assert status == 200 and search._names(headers, root.resolve(), address["pid"]) and body["pid"] == address["pid"]


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
def test_the_entry_script_over_a_project_a_test_wrote_writes_nothing_in_the_project_holding_it(fixtures, work):
    root = written(work, fixtures)
    holding = search.home() / search.PROCESS
    before = held(holding)
    ran, printed = run_entry(root, "--show-term-uses", "heron", "--output", "searches/heron.md")
    assert ran == 0 and "specs/target.md" in (root / "searches" / "heron.md").read_text(encoding="utf-8")
    assert held(holding) == before and not (root / search.PROCESS).exists()
