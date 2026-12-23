"""The process serving a project's searches: searches made at once all answered, in the order they arrive, one at a
time, the model loaded once, and one process coming of several searchers starting it at once.

Each test writes its project in its own folder and names it as the one served, so its searches are requested of a
serving process the test owns, disposed of as it ends."""
import re
import sqlite3
from contextlib import contextmanager

import pytest

from search_set import READS_SERVED, SERVED, Asking, answer_of, end_tree, live, project, run_record, search, until

pytestmark = READS_SERVED
CITED = "specs/target.md § Target"
PASSAGE = "A grey heron stands still in the shallow water, waiting for a fish."


def written(work, fixtures, name="served"):
    return project(work / name, fixtures, SERVED)


@contextmanager
def hold_first_index_write(root):
    """Hold the first request while the other requests enter the queue."""
    scratch = root / search.SCRATCH
    scratch.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(scratch / search.INDEX[search.spec_text.OPERATIVE])
    try:
        connection.execute("pragma journal_mode=wal")
        connection.execute("begin immediate")
        yield
    finally:
        connection.close()


def asked_alone(work, fixtures):
    """-> {a name: the places a search gives alone}, each search made in this process over a copy of the project."""
    s = search.search_of(written(work, fixtures, "alone"))
    fixture = search.search_of(work / "alone", target=search.CURRENT_FIXTURE)
    return {"heron": [str(p) for p in s.terms("heron").places], "reeds": [str(p) for p in fixture.terms("reeds").places],
            "citers": [str(p) for p in s.citers(CITED).places], "meaning": [str(p) for p in s.meaning(PASSAGE).places],
            "fixture meaning": [str(p) for p in fixture.meaning(PASSAGE).places]}


def asked_at_once(served, root):
    """-> {a name: a searcher process} asking each search of `asked_alone` at once."""
    return {"heron": served.searcher(root, "terms", "heron"), "reeds": served.searcher(root, "terms", "reeds", target=search.CURRENT_FIXTURE),
            "citers": served.searcher(root, "citers", CITED), "meaning": served.searcher(root, "meaning", PASSAGE),
            "fixture meaning": served.searcher(root, "meaning", PASSAGE, target=search.CURRENT_FIXTURE)}


@pytest.mark.action("--show-term-uses", "--show-citers", "--show-similar-passages")
def test_searches_made_at_once_over_both_indexes_and_more_than_one_target_each_answer_as_alone(fixtures, work, served):
    alone = asked_alone(work, fixtures)
    root = written(work, fixtures)
    answers = {name: answer_of(started) for name, started in asked_at_once(served, root).items()}
    assert {name: said.get("places") for name, said in answers.items()} == alone
    assert len({said["served"]["process"] for said in answers.values()}) == 1


@pytest.mark.action("--show-pattern-matches")
def test_a_search_served_raising_an_error_raises_it_in_its_asker_as_alone(fixtures, work, served):
    root = written(work, fixtures)
    with pytest.raises(re.error) as alone:
        search.search_of(written(work, fixtures, "alone")).pattern("(unclosed")
    with pytest.raises(re.error) as asked:
        served(root).pattern("(unclosed")
    assert str(asked.value) == str(alone.value)


def test_searches_sent_one_after_another_while_a_longer_one_runs_are_run_in_the_order_sent(fixtures, work, served):
    root = written(work, fixtures)
    with hold_first_index_write(root):
        longer = Asking(lambda: served(root).pattern("heron"))
        until(lambda: run_record(root).get("state") == search.RUNNING)
        sent = []
        for term in ("heron", "reeds", "egret", "ibis"):
            sent.append(Asking(lambda term=term: served(root).terms(term)))
            until(lambda: (live(root) or {}).get("held") == len(sent) + 1)
        assert run_record(root).get("asked", "").startswith("pattern")
    began = [asking.answer().served["began"] for asking in [longer] + sent]
    assert began == sorted(began) and len(set(began)) == len(began)


def test_searches_of_both_indexes_made_at_once_never_run_together_and_each_on_the_one_limit_of_threads(fixtures, work, served):
    root = written(work, fixtures)
    answers = [answer_of(started)["served"] for started in asked_at_once(served, root).values()]
    spans = sorted((said["began"], said["ended"]) for said in answers)
    assert all(earlier[1] <= later[0] for earlier, later in zip(spans, spans[1:]))
    assert {said["threads"] for said in answers} == {search.model_threads()}


@pytest.mark.action("--show-similar-passages")
def test_a_second_search_by_meaning_served_by_one_process_loads_no_model(fixtures, work, served):
    root = written(work, fixtures)
    first, second = served(root).meaning(PASSAGE), served(root).meaning("A stork walks slowly through the reeds.")
    assert first.served["process"] == second.served["process"] and first.served["loads"] == second.served["loads"] == 1


@pytest.mark.action("--show-term-uses")
def test_a_search_needing_no_vector_loads_no_model(fixtures, work, served):
    root = written(work, fixtures)
    assert served(root).terms("heron").served["loads"] == 0 and live(root)["loads"] == 0


def test_searchers_at_once_over_a_project_no_process_serves_start_one_process(fixtures, work, served):
    root = written(work, fixtures)
    assert search.read_address(root / search.PROCESS) is None
    answers = {name: answer_of(started) for name, started in asked_at_once(served, root).items()}
    assert len({said["served"]["process"] for said in answers.values()}) == 1


def test_a_searcher_whose_tree_is_ended_while_another_s_search_waits_leaves_the_process_serving_that_search(fixtures, work, served):
    root = written(work, fixtures)
    with hold_first_index_write(root):
        starter = served.searcher(root, "pattern", "heron")
        until(lambda: run_record(root).get("state") == search.RUNNING, 120)
        pid = live(root)["pid"]
        waiting = served.searcher(root, "terms", "heron")
        until(lambda: (live(root) or {}).get("held") == 2)
        end_tree(starter.pid)
    said = answer_of(waiting)
    assert said["served"]["process"] == pid and live(root)["pid"] == pid


def test_worker_transmits_structural_gaps_even_without_hits(fixtures, work, served):
    root = written(work, fixtures)
    reply = served(root).code_structure("defines", "Ledger")
    direct = search.search_of(root).code_structure("defines", "Ledger")
    assert reply.coverage == direct.coverage
    answer = search.Result("code structure", "defines Ledger", [], "as asked", "complete", [])
    answer.coverage = [["code/sample.tsx", "tsx", "defines", "missing", "prepare languages"]]
    restored = search._value_of(search._value_data(answer))
    assert restored.coverage == answer.coverage
    assert restored.key() == answer.key()
    restored.coverage = "verified"
    assert restored.key() != answer.key()
    for wrong in ("verified", [["elsewhere.py", "python", "defines", "blocked", "repair"]]):
        data = search._value_data(answer)
        data["result"]["coverage"] = wrong
        with pytest.raises(ValueError, match="coverage"):
            search._value_of(data)
    legacy = search._value_data(search.Result("code structure", "defines Old", [], "as asked", "complete", []))
    del legacy["result"]["coverage"]
    assert search._value_of(legacy).coverage == "unverified"
    assert search._value_of(legacy).summary(root).splitlines()[1].startswith("0 places, coverage unverified:")
    answer.coverage.extend([answer.coverage[0], ["other.py", "python", "defines", "blocked", "repair"]])
    assert answer.summary(root).splitlines()[1].startswith("0 places, coverage incomplete — 2 files require inspection:")


def test_replay_requires_verified_absence_and_exhaustive_coverage(fixtures, work, monkeypatch):
    import design_documents

    root = written(work, fixtures)
    result = search.Result("code structure", "defines Ledger", [], "as asked", "complete", [])
    class Reader:
        def code_structure(self, *args):
            return result

    monkeypatch.setattr(search, "search_of", lambda *args, **kwargs: Reader())
    def replay(complete):
        return design_documents.run_search({"Kind": result.kind, "Query": result.query},
                                           {"root": root, "complete": complete})

    assert "incomplete structural coverage" in replay(False)[2]
    result.coverage = [["file.cs", "csharp", "defines", "blocked", "repair"]]
    assert "incomplete structural coverage" in replay(False)[2]
    result.places = ["`steps.py` line 1"]
    assert replay(False)[0] == [("steps.py", None, None)]
    assert "incomplete structural coverage" in replay(True)[2]
    result.coverage = "verified"
    result.places = []
    assert replay(True)[:3] == ([], [], None)
