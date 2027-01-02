"""A serving process lost before it answers: an address left by a process gone or answering for another project, a
process killed while it holds the search, one never coming to serve, one standing down for code it was told it began
with, one held silent, and a search running past the bound one search may run. Each search is answered by the next
process with nothing counted against it, or stops and says why.

Each test writes its project in its own folder and names it as the one served, its bounds shortened."""
import json
import os
import subprocess
import sys
import threading
import time

import pytest

from search_set import (LIB, Asking, end_tree, live, project, run_record, search, slow, suspend,
                        until)
import search._clients as search_clients
import search._launch as search_launch
import search._records as search_records
import search._snapshot as search_snapshot
import search._transport as search_transport
import spec_text

pytestmark = pytest.mark.reads("search-heron-project.md", "heron-spec")
# a pattern taking a moment over each copy of the long run, so over three hundred it runs some seconds while the
# process answers between them; one holding the process silent some seconds; and one never ending
COPIES, LONG, NEVER = 300, slow(19), slow(60)


def written(work, fixtures, name="served", copies=0):
    root = project(work / name, fixtures, {"heron-spec": "specs/target.md"})
    for i in range(copies):
        project(root, fixtures, {"a-long-run-of-one-letter": "specs/letters/%03d.md" % i})
    return root


def gone(pid, started):
    return search.process_started(pid) != started


class Killing(threading.Thread):
    """Ends each process serving a project once the search by pattern its run record names has run a second, as a
    search bringing down each process that runs it would."""

    def __init__(self, root):
        super().__init__(daemon=True)
        self.root, self.ended, self.stopped = root, [], False
        self.start()

    def run(self):
        while not self.stopped:
            address, record = search.read_address(self.root / search.PROCESS), run_record(self.root)
            if (address and address["pid"] not in self.ended and record.get("state") == search.RUNNING
                    and record.get("asked", "").startswith("pattern") and time.time() - record.get("began", 0) > 1):
                search.end_outright(address["pid"], address["started"])
                self.ended.append(address["pid"])
            time.sleep(0.02)


def test_an_address_left_by_a_process_gone_is_passed_over_and_the_search_answered_by_the_next(fixtures, work, served):
    root = written(work, fixtures)
    first = served(root).terms("heron").served["process"]
    left = search.read_address(root / search.PROCESS)
    search.end_outright(left["pid"], left["started"])
    until(lambda: gone(left["pid"], left["started"]))
    assert search.read_address(root / search.PROCESS) == left
    answered = served(root).terms("heron")
    assert answered.served["process"] != first and search.read_address(root / search.PROCESS)["pid"] == answered.served["process"]


@pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
def test_a_process_killed_while_it_runs_a_search_has_that_search_and_one_queued_behind_it_answered_by_the_next(fixtures, work, served):
    root = written(work, fixtures, copies=COPIES)
    longer = Asking(lambda: served(root).pattern(LONG))
    until(lambda: run_record(root).get("state") == search.RUNNING)
    queued = Asking(lambda: served(root).terms("heron"))
    until(lambda: (live(root) or {}).get("held") == 2)
    first = search.read_address(root / search.PROCESS)
    search.end_outright(first["pid"], first["started"])
    answers = [longer.answer(), queued.answer()]
    assert not longer.error and not queued.error
    assert all(a.served["process"] != first["pid"] for a in answers)


@pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
def test_a_search_bringing_down_each_process_that_runs_it_stops_after_tries_saying_why_and_one_queued_behind_it_is_answered(fixtures, work, served):
    root = written(work, fixtures, copies=COPIES)
    killing = Killing(root)
    try:
        longer = Asking(lambda: served(root).pattern(LONG))
        until(lambda: run_record(root).get("state") == search.RUNNING)
        queued = Asking(lambda: served(root).terms("heron"))
        longer.answer(180)
        queued.answer(180)
    finally:
        killing.stopped = True
        killing.join()
    assert isinstance(longer.error, search.NotServed) and "was lost %d times while it ran it" % search_snapshot.TRIES in str(longer.error)
    assert not queued.error and queued.found.served and len(killing.ended) == search_snapshot.TRIES


@pytest.mark.reads("search-absent-requirement.md", "python-without-fastembed")
def test_a_search_whose_started_processes_never_come_to_serve_stops_after_starts_saying_what_the_last_wrote(fixtures, work, served, monkeypatch):
    # the fixture is loaded by each process started as its site customization, so its Python finds no fastembed
    project(work / "no-fastembed", fixtures, {"python-without-fastembed": "sitecustomize.py"})
    monkeypatch.setenv("PYTHONPATH", str(work / "no-fastembed"))
    monkeypatch.setattr(search_snapshot, "READY", 4)
    root = written(work, fixtures)
    with pytest.raises(search.NotServed) as stopped:
        served(root).terms("heron")
    said = str(stopped.value)
    assert "%d were started, and none was ready" % search_snapshot.STARTS in said and "The last to fail wrote:" in said and "fastembed" in said
    assert search.read_address(root / search.PROCESS) is None


def test_an_address_answering_for_another_project_is_passed_over_and_the_search_answered_by_the_project_s_own(fixtures, work, served):
    other, root = written(work, fixtures, "other"), written(work, fixtures)
    served(other).terms("heron")
    served(root).terms("heron")
    left, answering = search.read_address(root / search.PROCESS), search.read_address(other / search.PROCESS)
    search.end_outright(left["pid"], left["started"])
    until(lambda: gone(left["pid"], left["started"]))
    search_records._write_json(root / search.PROCESS / search.ADDRESS, dict(left, host=answering["host"], port=answering["port"], key=answering["key"]))
    answered = served(root).terms("heron")
    assert answered.served["process"] not in (left["pid"], answering["pid"]) and live(other)["pid"] == answering["pid"]


# Only the first worker waits for the test. Its real queue, watcher and run
# clock are unchanged. Closing the pipe releases it after both clients arrive.
WAIT_FOR_QUEUE = """
import sys
import search

work = search.Service.work

def when_released(service):
    sys.stdin.buffer.read(1)
    work(service)

search.Service.work = when_released
sys.exit(search.internal(["--serve", sys.argv[1]]))
"""


def queued_timeout(fixtures, work, served, monkeypatch):
    """Run the same real timeout with one waiting client for either observation."""
    monkeypatch.setattr(search_snapshot, "RUN", 2)
    root = written(work, fixtures, copies=1).resolve()
    owner = os.getpid()
    given = {"root": str(root), "owner": owner, "owner_started": search.process_started(owner),
             "bounds": {name: getattr(search_snapshot, name) for name in search_snapshot.BOUNDS}}
    worker = subprocess.Popen([sys.executable, "-B", "-c", WAIT_FOR_QUEUE, json.dumps(given)],
                              cwd=LIB, stdin=subprocess.PIPE, **spec_text.background_worker())
    try:
        until(lambda: (live(root) or {}).get("state") == "idle")
        first = search.read_address(root / search.PROCESS)
        longer = Asking(lambda: served(root).pattern(NEVER))
        until(lambda: (live(root) or {}).get("held") == 1)
        queued = Asking(lambda: served(root).terms("heron"))
        until(lambda: (live(root) or {}).get("held") == 2)
        worker.stdin.close()
        longer.answer()
        answer = queued.answer()
        return longer.error, queued.error, first, answer
    finally:
        worker.stdin.close()
        if worker.poll() is None:
            worker.terminate()
        worker.wait(30)


@pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
def test_run_bound_explains_why_the_worker_stopped(fixtures, work, served, monkeypatch):
    error, _, _, _ = queued_timeout(fixtures, work, served, monkeypatch)
    assert isinstance(error, search.NotServed) and "ran past 2 seconds" in str(error)


@pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
def test_queued_search_is_answered_by_a_new_worker_after_timeout(fixtures, work, served, monkeypatch):
    _, error, first, answer = queued_timeout(fixtures, work, served, monkeypatch)
    assert error is None, error
    assert gone(first["pid"], first["started"]) and answer.served["process"] != first["pid"]
    assert {place.path for place in answer.places} == {"specs/target.md"}


@pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")
def test_a_search_running_past_the_run_bound_with_no_searcher_left_has_its_process_ended(fixtures, work, served, monkeypatch):
    monkeypatch.setattr(search_snapshot, "RUN", 3)
    root = written(work, fixtures, copies=1)
    searcher = served.searcher(root, "pattern", NEVER)
    until(lambda: run_record(root).get("state") == search.RUNNING, 120)
    first = search.read_address(root / search.PROCESS)
    end_tree(searcher.pid)
    until(lambda: gone(first["pid"], first["started"]), 30)
    assert search.read_run(root / search.PROCESS, first["pid"])["state"] == search.RUN_PAST


def test_silent_busy_search_keeps_its_queue(work, fixtures, monkeypatch):
    """Hold a real queue item while the second client gets a liveness timeout, then allow the retry."""
    root = written(work, fixtures).resolve()
    worker = search.Service(root, None, None, None)
    worker.folder.mkdir(parents=True, exist_ok=True)
    worker.state = "idle"
    address = {"pid": worker.me, "started": worker.started}
    identity = {search.ROOT_HEADER: search_transport._quoted(root),
                search.PROCESS_HEADER: str(worker.me)}
    entered, release, queued = (threading.Event() for _ in range(3))
    run, order, probes, replacements = search_clients._searched, [], [], []

    def controlled(root, given, call, args, kwargs):
        order.append(args[0])
        if len(order) == 1:
            entered.set()
            if not release.wait(30):
                raise AssertionError("queue did not form")
        return run(root, given, call, args, kwargs)

    probe, verdicts = search.Served._probe, []

    def observe(client, where):
        verdict = probe(client, where)
        verdicts.append(verdict[0])
        return verdict

    def forbidden(*args, **kwargs):
        replacements.append(args)
        raise AssertionError("attempt to replace a busy worker")

    def transport(where, method, path, body=None, timeout=None, headers=None):
        assert where == address
        if path.startswith("/health/"):
            if entered.is_set() and path == "/health/live":
                probes.append(path)
                if len(probes) == 1:
                    raise TimeoutError
            return 200, identity, {}
        if method == "POST":
            status, data, extra = worker._accept(body, headers["Idempotency-Key"])
            if body["args"][0] == "bird":
                assert len(probes) >= 2 and data["state"] == "queued"
                queued.set()
            return status, identity | dict(extra), data
        if method == "DELETE":
            return 204, identity, {}
        status, data, extra = worker._status(path.rsplit("/", 1)[-1], "wait=1")
        return status, identity | dict(extra), data

    monkeypatch.setattr(search.Served, "_probe", observe)
    monkeypatch.setattr(search_clients, "_searched", controlled)
    monkeypatch.setattr(search_records, "_end_recorded", forbidden)
    monkeypatch.setattr(search_launch, "launch", forbidden)
    monkeypatch.setattr(search_records, "read_address", lambda folder: address)
    monkeypatch.setattr(search_transport, "_request", transport)
    thread = threading.Thread(target=worker.work, daemon=True)
    thread.start()
    clients = []

    def check_clients():
        if replacements:
            raise AssertionError("attempt to replace a busy worker")
        for client in clients:
            if client.error is not None:
                raise client.error

    def await_state(ready, message, seconds=10):
        deadline = time.monotonic() + seconds
        while not ready():
            check_clients()
            if time.monotonic() >= deadline:
                check_clients()
                raise AssertionError(message)
            time.sleep(0.01)
        check_clients()

    try:
        clients.append(Asking(lambda: search.Served(root).terms("heron")))
        await_state(entered.is_set, "first request never began")
        clients.append(Asking(lambda: search.Served(root).terms("bird")))
        await_state(queued.is_set, "second request never queued")
        assert verdicts == [search.READY_NOW, search.BUSY, search.READY_NOW]
        assert worker.running and len(worker.queue) == 1
        release.set()
        await_state(lambda: all(not c.is_alive() for c in clients),
                    "worker stalled after release", 30)
        answers = [client.answer() for client in clients]
        assert order == ["heron", "bird"]
        assert all(answer.served["process"] == worker.me for answer in answers)
        assert answers[0].served["ended"] <= answers[1].served["began"]
    finally:
        release.set()
        for client in clients:
            client.join(30)
        with worker.cond:
            worker.state = "ended"
            worker.cond.notify_all()
        thread.join(10)
        assert not thread.is_alive() and not any(c.is_alive() for c in clients)


def test_a_process_holding_the_serving_lock_silent_with_no_search_running_is_ended_and_the_searches_sent_answered_by_the_next(fixtures, work, served):
    root = written(work, fixtures)
    served(root).terms("heron")
    held = search.read_address(root / search.PROCESS)
    suspend(held["pid"])
    sent = [Asking(lambda: served(root).terms("heron")), Asking(lambda: served(root).citers("specs/target.md § Target"))]
    answers = [asking.answer() for asking in sent]
    assert all(a.served["process"] != held["pid"] for a in answers) and gone(held["pid"], held["started"])


def test_a_process_told_it_began_with_other_code_stands_down_and_the_search_is_answered_by_the_next(fixtures, work, served):
    root = written(work, fixtures)
    search.launch(root, owner=os.getpid(), began_with="0" * 16)
    until(lambda: (live(root) or {}).get("state") == "idle")
    first = search.read_address(root / search.PROCESS)
    answered = served(root).terms("heron")
    assert answered.served["process"] != first["pid"] and gone(first["pid"], first["started"])


def test_a_search_of_a_version_the_process_does_not_serve_stops_saying_so(fixtures, work, served, monkeypatch):
    root = written(work, fixtures)
    served(root).terms("heron")
    monkeypatch.setattr(search_snapshot, "VERSION", "v0")
    with pytest.raises(search.NotServed) as stopped:
        served(root).terms("heron")
    assert "does not serve the version `v0`" in str(stopped.value)


@pytest.mark.reads("search-heron-project.md", "worker-reading-a-bird", "worker-naming-a-heron", "worker-naming-an-egret")
def test_editing_a_worker_child_replaces_the_worker_and_reindexes_unchanged_markdown(work, fixtures, served):
    from search_set import LIB

    def prepare(name, variant):
        root = written(work, fixtures, name)
        package = root / ".ai/skills/lib/spec-of-record/search"
        project(package, fixtures, {variant: "_variant.py"})
        (package / "__init__.py").touch()
        entry = fixtures["worker-reading-a-bird"].replace("{library}", repr(str(LIB)))
        (package / "__main__.py").write_text(entry, encoding="utf-8")
        return root, package

    root, package = prepare("served", "worker-naming-a-heron")
    first = served(root).terms("heron")
    assert any(p.path == "specs/target.md" for p in first.places)
    project(package, fixtures, {"worker-naming-an-egret": "_variant.py"})
    changed = served(root).terms("egret")
    assert changed.served["process"] != first.served["process"]
    assert any(p.path == "specs/target.md" for p in changed.places)
    fresh, _ = prepare("fresh", "worker-naming-an-egret")
    assert changed.places == served(fresh).terms("egret").places
