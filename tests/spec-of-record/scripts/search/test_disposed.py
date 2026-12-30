"""A serving process ends by a dispose asked of it, with the process owning it, outright, or as one of the processes
recorded within a folder, and none is started where its owner has ended. A dispose answers each search the process held
but one running past the run bound, which stops. A disposed process frees every file it held. A process ended outright
leaves standing in the project no process it started. A process whose owner still runs outlives its searcher, and each
process the serving machinery starts stands outside the project's serving folder. The scratch space deleted while the
process serves and no search runs is built again by its next search.

Each test writes its project in its own folder. A test searching it names it as the one served, its bounds
shortened."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from search_set import Asking, ask, end_tree, live, project, run_record, search, slow, until
import search._launch as search_launch
import process_info
import search._processes as search_processes
import search._snapshot as search_snapshot
import spec_text

reads_spec = pytest.mark.reads("search-heron-project.md", "heron-spec")
reads_pattern = pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
# a pattern taking a moment over each copy of the long run, so over three hundred it runs some seconds while the
# process answers between them, and one never ending, holding the process silent
COPIES, LONG, NEVER = 300, slow(19), slow(60)


def written(work, fixtures, copies=0):
    root = project(work / "served", fixtures, {"heron-spec": "specs/target.md"})
    for i in range(copies):
        project(root, fixtures, {"a-long-run-of-one-letter": "specs/letters/%03d.md" % i})
    return root


def empty_project(work):
    root = work / "served"
    root.mkdir(parents=True)
    return root


def gone(address):
    return search.process_started(address["pid"]) != address["started"]


def holding(root, searches):
    """-> (the process's address, the searches asked): a long search running, and each search after it queued."""
    longer = Asking(searches[0])
    until(lambda: run_record(root).get("state") == search.RUNNING)
    queued = []
    for asked in searches[1:]:
        queued.append(Asking(asked))
        until(lambda: (live(root) or {}).get("held") == len(queued) + 1)
    return search.read_address(root / search.PROCESS), [longer] + queued


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.passes
@reads_spec
@reads_pattern
def test_a_dispose_has_the_process_finish_its_running_search_and_end_and_each_search_it_held_is_answered(fixtures, work, served, monkeypatch):
    # a stand bound the long search finishes within however loaded the run, so the dispose waits for it; the expiry
    # case uses a shorter bound
    monkeypatch.setattr(search_snapshot, "STAND", 120)
    root = written(work, fixtures, copies=COPIES)
    first, asked = holding(root, [lambda: served(root).pattern(LONG), lambda: served(root).terms("heron")])
    assert search.dispose(root) and gone(first)
    longer, queued = [asking.answer() for asking in asked]
    assert longer.served["process"] == first["pid"] and queued.served["process"] != first["pid"]


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.passes
@reads_spec
def test_a_disposed_process_frees_every_file_it_held(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    assert search.dispose(root)
    shutil.rmtree(root / ".ai")
    assert not (root / ".ai").exists()


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.passes
@reads_spec
@reads_pattern
def test_a_running_search_not_finished_within_the_stand_bound_of_a_dispose_is_answered_by_the_next_with_nothing_counted(fixtures, work, served, monkeypatch):
    monkeypatch.setattr(search_snapshot, "STAND", 1)
    monkeypatch.setattr(search_snapshot, "TRIES", 1)
    root = written(work, fixtures, copies=COPIES)
    first, asked = holding(root, [lambda: served(root).pattern(LONG), lambda: served(root).terms("heron")])
    assert search.dispose(root) and gone(first)
    assert search.read_run(root / search.PROCESS, first["pid"])["state"] == search.DISPOSED
    answers = [asking.answer() for asking in asked]
    assert not asked[0].error and all(a.served["process"] != first["pid"] for a in answers)


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.passes
@reads_spec
@reads_pattern
def test_a_dispose_of_a_process_silent_through_a_search_never_ending_ends_it_and_the_search_stops_once_past_the_run_bound(fixtures, work, served, monkeypatch):
    monkeypatch.setattr(search_snapshot, "RUN", 8)
    root = written(work, fixtures, copies=1)
    never = Asking(lambda: served(root).pattern(NEVER))
    until(lambda: run_record(root).get("state") == search.RUNNING)
    first = search.read_address(root / search.PROCESS)
    behind = Asking(lambda: served(root).terms("heron"))
    assert search.dispose(root) and gone(first)
    assert search.read_run(root / search.PROCESS, first["pid"])["state"] == search.DISPOSED
    never.answer(120)
    assert isinstance(never.error, search.NotServed) and "ran past 8 seconds" in str(never.error)
    assert behind.answer(120).served["process"] != first["pid"]


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.passes
@reads_spec
def test_the_dispose_action_disposes_of_the_process_serving_the_project(fixtures, work, served, capsys):
    root = written(work, fixtures)
    served(root).terms("heron")
    first = search.read_address(root / search.PROCESS)
    assert ask(root, "--dispose-serving-process") == 0 and gone(first)
    assert "was disposed of; the next search starts another" in capsys.readouterr().out


@pytest.mark.action("--dispose-serving-process")
@pytest.mark.reports
def test_the_dispose_action_over_a_project_no_process_serves_says_none_was_disposed_of(work, capsys):
    root = empty_project(work)
    assert ask(root, "--dispose-serving-process") == 0
    assert "no process serves the searches of" in capsys.readouterr().out and not (root / search.PROCESS).exists()


@reads_spec
@reads_pattern
def test_a_serving_process_ends_once_the_process_owning_it_ends_whatever_it_runs(fixtures, work, served):
    # a search never ending holds the serving process silent, so its own check of its owner never runs: the watcher,
    # standing apart from it, hears the owner's ending
    root = written(work, fixtures, copies=1)
    owning = served.searcher(root, "pattern", NEVER, owner="self")
    until(lambda: run_record(root).get("state") == search.RUNNING, 120)
    first = search.read_address(root / search.PROCESS)
    end_tree(owning.pid)
    # the watcher ends the process, then removes the address the process wrote
    until(lambda: gone(first) and search.read_address(root / search.PROCESS) is None, 30)
    assert search.read_run(root / search.PROCESS, first["pid"])["state"] == search.DISPOSED


def test_a_search_asked_for_once_its_owner_has_ended_starts_no_serving_process(work):
    root = empty_project(work)
    ended = subprocess.Popen([sys.executable, "-c", "pass"], **spec_text.background_worker())
    ended.wait()
    with pytest.raises(search.CannotSearch, match="has ended"):
        search.launch(root, owner=ended.pid)
    assert not (root / search.PROCESS).exists()


@reads_spec
def test_the_serving_processes_recorded_within_a_folder_are_ended_and_none_outside_it(fixtures, work, served):
    inside, outside = written(work / "run", fixtures), written(work / "elsewhere", fixtures)
    served(inside).terms("heron")
    served(outside).terms("heron")
    within, beyond = (search.read_address(r / search.PROCESS) for r in (inside, outside))
    assert search.end_serving_within(work / "run") == 1
    assert gone(within) and search.read_address(inside / search.PROCESS) is None
    assert search.process_started(within["watcher"]) != within["watcher_started"]
    assert not gone(beyond) and live(outside)["pid"] == beyond["pid"]


def test_a_process_ended_outright_leaves_no_process_it_started_standing_in_the_project(work):
    # a process standing in the project, as a git process a search runs does, started by the one ended outright
    root = empty_project(work)
    program = ("import subprocess, sys, time; from pathlib import Path; "
               "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(120)'], cwd=sys.argv[1]); "
               "Path(sys.argv[2]).write_text(str(child.pid)); time.sleep(120)")
    pid_file = work / "child.pid"
    parent = subprocess.Popen([sys.executable, "-c", program, str(root), str(pid_file)], **spec_text.background_worker())
    started = search.process_started(parent.pid)
    try:
        until(lambda: pid_file.is_file() and pid_file.stat().st_size)
        child = int(pid_file.read_text())
        children = dict(search.started_by(parent.pid, started))
        assert child in children
        assert search.end_outright(parent.pid, started)
        until(lambda: search.process_started(child) != children[child], 10)
    finally:
        if parent.poll() is None:
            end_tree(parent.pid)
        parent.wait(timeout=10)
    shutil.rmtree(root)
    assert not root.exists()


def test_a_process_started_as_the_ending_begins_is_ended_too(work, monkeypatch):
    # the interpreter itself starts the child, no redirector between them, and the table of processes shows no process
    # until the one ended is gone, as where it starts one just after its children were read
    root = empty_project(work)
    program = ("import subprocess, sys, time; "
               "subprocess.Popen([sys.argv[1], '-c', 'import time; time.sleep(120)'], cwd=sys.argv[2]); time.sleep(120)")
    parent = subprocess.Popen([getattr(sys, "_base_executable", sys.executable), "-c", program, sys.executable, str(root)],
                              **spec_text.background_worker())
    started, table = search.process_started(parent.pid), search_processes._process_table
    try:
        until(lambda: search.started_by(parent.pid, started))
        monkeypatch.setattr(search_processes, "_process_table", lambda: {} if search.process_started(parent.pid) == started else table())
        assert search.end_outright(parent.pid, started)
        shutil.rmtree(root)
    finally:
        monkeypatch.undo()
        if parent.poll() is None:
            end_tree(parent.pid)
        parent.wait(timeout=10)
    assert not root.exists()


class System:
    """A system of processes, each by its id: (its parent's id, when it started). An ended process's id is given again,
    to a process no test started that starts another, once no handle is open on it, as only Windows has a handle hold
    one. An ended process's children keep its id as their parent on Windows, and are given another parent elsewhere."""

    def __init__(self, processes):
        self.alive, self.ended, self.handles, self.terminated = dict(processes), {}, [], []

    def OpenProcess(self, access, inherit, pid):
        if pid not in self.alive and pid not in self.ended:
            return None
        self.handles.append(pid)
        return len(self.handles)

    def CloseHandle(self, handle):
        self.handles[handle - 1] = None

    def TerminateProcess(self, handle, code):
        pid = self.handles[handle - 1]
        self.ended[pid] = self.alive.pop(pid)
        self.terminated.append(pid)

    def WaitForSingleObject(self, handle, milliseconds):
        return 0

    def created(self, handle):
        pid = self.handles[handle - 1]
        return (self.alive.get(pid) or self.ended[pid])[1]

    def started(self, pid):
        return self.alive[pid][1] if pid in self.alive else None

    def kill(self, pid, signal):
        self.ended[pid] = self.alive.pop(pid)
        self.terminated.append(pid)
        self.alive.update({child: (1, when) for child, (parent, when) in self.alive.items() if parent == pid})

    def running(self, handle):
        return self.created(handle) if self.handles[handle - 1] in self.alive else None

    def table(self):
        for pid in [pid for pid in self.ended if pid not in self.handles]:
            del self.ended[pid]
            self.alive.update({pid: (1, "30"), pid + 5000: (pid, "31")})
        return {pid: (parent, when, False) for pid, (parent, when) in self.alive.items()}


def test_a_process_ended_outright_ends_no_process_started_by_another_given_its_id(monkeypatch):
    # 900 started 901, and 890 was started by an earlier process of the id 900, which only Windows still names its parent
    system = System({1: (0, "1"), 890: (900 if os.name == "nt" else 1, "5"), 900: (1, "10"), 901: (900, "20")})
    monkeypatch.setattr(process_info, "kernel", lambda: system)
    monkeypatch.setattr(process_info, "creation_of", system.created)
    monkeypatch.setattr(process_info, "started_of", system.running)
    monkeypatch.setattr(process_info, "process_started", system.started)
    monkeypatch.setattr(os, "kill", system.kill)
    monkeypatch.setattr(search_processes, "_process_table", system.table)
    assert search.end_outright(900, "10")
    assert system.terminated == [900, 901] and not any(system.handles)


@pytest.fixture
def process_start(work, monkeypatch):
    root = empty_project(work)
    calls = []
    monkeypatch.setattr(search_launch, "_start", lambda argv, cwd, detached=True: calls.append((argv, cwd)) or Done())
    return root, calls


def assert_installed_package_started(root, calls):
    [(argv, cwd)] = calls
    assert argv[:4] == [sys.executable, "-B", "-m", "search"]
    assert cwd == search.STANDS_IN and root.resolve() not in cwd.parents


def test_launcher_runs_the_installed_package_outside_the_project(process_start):
    root, calls = process_start
    search.launch(root)
    assert_installed_package_started(root, calls)


def test_serving_process_runs_the_installed_package_outside_the_project(process_start):
    root, calls = process_start
    search.internal(["--launch", json.dumps({"root": str(root)})])
    assert_installed_package_started(root, calls)


def test_watcher_runs_the_installed_package_outside_the_project(process_start):
    root, calls = process_start
    search.start_watcher(root, os.getpid(), search.process_started(os.getpid()))
    assert_installed_package_started(root, calls)


def package_beside_host(root):
    library = root / ".ai/skills/lib/spec-of-record"
    (library / "search").mkdir(parents=True)
    (library.parent / "search.py").touch()
    return library


def test_an_incomplete_package_uses_the_installed_entry(work):
    root = empty_project(work)
    package_beside_host(root)
    assert search.served_code(root) == search.STANDS_IN / "search/__main__.py"


def test_launcher_selects_the_owned_package_even_beside_a_host_namesake(process_start):
    root, calls = process_start
    library = package_beside_host(root)
    (library / "search/__init__.py").touch()
    (library / "search/__main__.py").touch()
    search.launch(root)
    [(argv, cwd)] = calls
    assert argv[:5] == [sys.executable, "-B", "-m", "search", "--launch"]
    assert cwd == library.resolve()


class Done:
    def wait(self):
        return 0


@reads_spec
def test_a_serving_process_owned_by_a_process_still_running_lives_on_after_its_searcher_ends(fixtures, work, served):
    root = written(work, fixtures)
    searcher = served.searcher(root, "terms", "heron")
    searcher.communicate(timeout=120)
    first = search.read_address(root / search.PROCESS)
    assert not gone(first) and live(root)["pid"] == first["pid"]


@reads_spec
def test_the_scratch_space_deleted_while_no_search_runs_is_built_again_by_the_next_search(fixtures, work, served):
    root = written(work, fixtures)
    before = [str(p) for p in served(root).terms("heron").places]
    first = search.read_address(root / search.PROCESS)
    shutil.rmtree(root / search.SCRATCH)
    again = served(root).terms("heron")
    assert before and [str(p) for p in again.places] == before and again.served["process"] == first["pid"] and (root / search.SCRATCH).is_dir()
