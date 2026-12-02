"""The process serving a project's searches: searches made at once all answered, in the order they arrive, one at a
time, the model loaded once, and one process coming of several searchers starting it at once.

Each test writes its project in its own folder and names it as the one served, so its searches are requested of a
serving process the test owns, disposed of as it ends."""
import re

import pytest

from search_set import READS_SERVED, SERVED, Asking, answer_of, end_tree, live, project, run_record, search, slow, until

pytestmark = READS_SERVED
CITED = "specs/target.md § Target"
# a pattern taking a moment over each copy of the long run, so over three hundred it runs some seconds, while the
# process answers between them
COPIES, LONG = 300, slow(19)
PASSAGE = "A grey heron stands still in the shallow water, waiting for a fish."


def written(work, fixtures, name="served", copies=0):
    """-> the root of a project holding the heron project, the seven wading birds, a fixture file of its own tests
    and the long run of one letter, with `copies` more copies of that run, so a pattern taking long to match each runs
    long while leaving the process free to answer between them."""
    root = project(work / name, fixtures, SERVED)
    for i in range(copies):
        project(root, fixtures, {"a-long-run-of-one-letter": "specs/letters/%03d.md" % i})
    return root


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
    root = written(work, fixtures, copies=COPIES)
    longer = Asking(lambda: served(root).pattern(LONG))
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
    root = written(work, fixtures, copies=COPIES)
    starter = served.searcher(root, "pattern", LONG)
    until(lambda: run_record(root).get("state") == search.RUNNING, 120)
    pid = live(root)["pid"]
    waiting = served.searcher(root, "terms", "heron")
    until(lambda: (live(root) or {}).get("held") == 2)
    end_tree(starter.pid)
    said = answer_of(waiting)
    assert said["served"]["process"] == pid and live(root)["pid"] == pid
