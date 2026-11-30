"""A serving process lost before it answers: an address left by a process gone or answering for another project, a
process killed while it holds the search, one never coming to serve, one standing down for code it was told it began
with, one held silent, and a search running past the bound one search may run. Each search is answered by the next
process with nothing counted against it, or stops and says why.

Each test writes its project in its own folder and names it as the one served, its bounds shortened."""
import os
import threading
import time

import pytest

from search_set import (READS_SERVED, SERVED, Asking, end_tree, live, project, run_record, search, slow, suspend,
                        until)

pytestmark = READS_SERVED
# a pattern taking a moment over each copy of the long run, so over three hundred it runs some seconds while the
# process answers between them; one holding the process silent some seconds; and one never ending
COPIES, LONG, SILENT, NEVER = 300, slow(19), slow(28), slow(60)


def written(work, fixtures, name="served", copies=0):
    root = project(work / name, fixtures, SERVED)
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


def test_a_process_killed_while_it_runs_a_search_has_that_search_and_one_queued_behind_it_answered_by_the_next(fixtures, work, served):
    root = written(work, fixtures, copies=COPIES)
    longer = Asking(lambda: served(root).pattern(LONG))
    until(lambda: run_record(root).get("state") == search.RUNNING)
    queued = Asking(lambda: served(root).terms("heron"))
    until(lambda: (live(root) or {}).get("held") == 2)
    first = search.read_address(root / search.PROCESS)
    search.end_outright(first["pid"], first["started"])
    answers = [longer.answer(), queued.answer()]
    assert not longer.error and not queued.error and {a.served["process"] for a in answers} != {first["pid"]}
    assert all(a.served["process"] != first["pid"] for a in answers)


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
    assert isinstance(longer.error, search.NotServed) and "was lost %d times while it ran it" % search.TRIES in str(longer.error)
    assert not queued.error and queued.found.served and len(killing.ended) == search.TRIES


@pytest.mark.reads("search-absent-requirement.md", "python-without-fastembed")
def test_a_search_whose_started_processes_never_come_to_serve_stops_after_starts_saying_what_the_last_wrote(fixtures, work, served, monkeypatch):
    # the fixture is loaded by each process started as its site customization, so its Python finds no fastembed
    project(work / "no-fastembed", fixtures, {"python-without-fastembed": "sitecustomize.py"})
    monkeypatch.setenv("PYTHONPATH", str(work / "no-fastembed"))
    monkeypatch.setattr(search, "READY", 4)
    root = written(work, fixtures)
    with pytest.raises(search.NotServed) as stopped:
        served(root).terms("heron")
    said = str(stopped.value)
    assert "%d were started, and none was ready" % search.STARTS in said and "The last to fail wrote:" in said and "fastembed" in said
    assert search.read_address(root / search.PROCESS) is None


def test_an_address_answering_for_another_project_is_passed_over_and_the_search_answered_by_the_project_s_own(fixtures, work, served):
    other, root = written(work, fixtures, "other"), written(work, fixtures)
    served(other).terms("heron")
    served(root).terms("heron")
    left, answering = search.read_address(root / search.PROCESS), search.read_address(other / search.PROCESS)
    search.end_outright(left["pid"], left["started"])
    until(lambda: gone(left["pid"], left["started"]))
    search._write_json(root / search.PROCESS / search.ADDRESS, dict(left, host=answering["host"], port=answering["port"], key=answering["key"]))
    answered = served(root).terms("heron")
    assert answered.served["process"] not in (left["pid"], answering["pid"]) and live(other)["pid"] == answering["pid"]


def test_a_search_running_past_the_run_bound_stops_saying_why_its_process_ended_and_one_queued_behind_it_answered(fixtures, work, served, monkeypatch):
    monkeypatch.setattr(search, "RUN", 2)
    root = written(work, fixtures, copies=COPIES)
    longer = Asking(lambda: served(root).pattern(LONG))
    until(lambda: run_record(root).get("state") == search.RUNNING)
    first = search.read_address(root / search.PROCESS)
    queued = Asking(lambda: served(root).terms("heron"))
    until(lambda: (live(root) or {}).get("held") == 2)
    longer.answer()
    assert isinstance(longer.error, search.NotServed) and "ran past 2 seconds" in str(longer.error)
    assert gone(first["pid"], first["started"]) and queued.answer().served["process"] != first["pid"]


def test_a_search_running_past_the_run_bound_with_no_searcher_left_has_its_process_ended(fixtures, work, served, monkeypatch):
    monkeypatch.setattr(search, "RUN", 3)
    root = written(work, fixtures)
    searcher = served.searcher(root, "pattern", NEVER)
    until(lambda: run_record(root).get("state") == search.RUNNING, 120)
    first = search.read_address(root / search.PROCESS)
    end_tree(searcher.pid)
    until(lambda: gone(first["pid"], first["started"]), 30)
    assert search.read_run(root / search.PROCESS, first["pid"])["state"] == search.RUN_PAST


def test_a_process_kept_silent_by_a_search_within_the_run_bound_is_waited_on_and_it_and_one_sent_behind_it_answered(fixtures, work, served):
    root = written(work, fixtures)
    silent = Asking(lambda: served(root).pattern(SILENT))
    until(lambda: run_record(root).get("state") == search.RUNNING)
    first = search.read_address(root / search.PROCESS)
    behind = Asking(lambda: served(root).terms("heron"))
    answers = [silent.answer(), behind.answer()]
    assert not silent.error and not behind.error and {a.served["process"] for a in answers} == {first["pid"]}
    assert answers[1].served["began"] >= answers[0].served["ended"] > answers[0].served["began"] + search.LIVE + 1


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
    monkeypatch.setattr(search, "VERSION", "v0")
    with pytest.raises(search.NotServed) as stopped:
        served(root).terms("heron")
    assert "does not serve the version `v0`" in str(stopped.value)
