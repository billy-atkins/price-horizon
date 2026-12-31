"""A result: the check of its file, in the form the search writes it, whatever its caller named the file, its key holding
the hash of its content; the coverage it carries from the process serving it, and says in its summary; and a search
replayed for the design script, whose absence is taken only where its coverage is verified."""
import json

import pytest

from search_set import result_file, search
import search._clients as search_clients
import design_documents


@pytest.mark.parametrize("query", [" heron", "heron ", "  ", "heron  stands", r"heron \\"])
def test_reading_a_recorded_pattern_preserves_its_spaces(query):
    result = search.Result("pattern", query, [], "pattern", "complete", [])
    assert search.Result.recorded(result.text())["Query"] == query


@pytest.mark.action("--check-result")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("search-results.md", key))
    for key in [
        "result-as-the-search-wrote-it",
        "cited-sections-listing",
        "committed-result-naming-its-last-commit",
        "committed-result-naming-the-commit-asked-for",
        "working-files-result-naming-its-paths",
        "ranked-result-holding-its-part",
        "ranked-result-past-the-ranking",
        "terms-result-holding-a-place-words-apart",
        "terms-result-asked-for-exact",
    ]
])
def test_a_result_as_the_search_writes_it_is_in_its_form(fixtures, work, key):
    assert search.Result.check(result_file(work, fixtures[key])) == []


@pytest.mark.action("--check-result")
@pytest.mark.passes
@pytest.mark.reads("search-results.md", "result-as-the-search-wrote-it")
def test_a_result_is_in_its_form_whatever_its_caller_named_its_file(fixtures, work):
    path = result_file(work, fixtures["result-as-the-search-wrote-it"])
    named = path.rename(work / "my-own-name-for-the-reeds.md")
    assert search.Result.check(named) == []


@pytest.mark.action("--check-result")
@pytest.mark.reports
@pytest.mark.parametrize("key, said", [
    pytest.param(key, said, marks=pytest.mark.reads("search-results.md", key))
    for key, said in [
        ("missing-source-line", "specs/target.md"),
        ("blank-source-citation", "a place not in its form"),
        ("descending-source-lines", "lines 20-2"),
        ("result-whose-place-was-changed", "its content was changed since the search gave it"),
        ("cited-sections-listing-of-the-kind-citers", "a place saying what it refers to, in a result that is no listing of cited sections"),
        ("result-whose-snapshot-is-no-code", "its Snapshot is `the-files-as-i-found-them`, not a snapshot code"),
        ("result-holding-no-snapshot", "it holds no Snapshot"),
        ("committed-result-naming-no-commit", "holds neither the Commit its asker named, the Last Commit it read nor an Apply Copy"),
        ("committed-result-naming-both-commits", "holds more than one of Commit, Last Commit"),
        ("current-result-naming-a-commit", "it holds a Commit, and its Target is not the committed files"),
        ("working-files-result-naming-no-path", "it answered over the working files and holds no Narrowed To"),
        ("working-files-result-holding-no-operative-snapshot", "it answered over the working files and holds no Operative Snapshot"),
        ("current-result-holding-an-operative-snapshot", "it names an Operative Snapshot, and its Target is not the working files"),
        ("ranked-result-whose-part-holds-more-places", "its Ranking Part is `41 to 70`, and it holds 2 places"),
        ("terms-result-whose-exact-is-neither-true-nor-false", "its Exact is `maybe`, neither true nor false"),
        ("terms-result-stating-the-default", "leave out Exact when it has its default value `false`"),
        ("meaning-result-asked-for-exact", "it was asked for exact, and only a search by terms is"),
        ("result-of-neither-completeness", "its Completeness is `partial`, neither complete nor ranked"),
        ("result-stating-the-default-coverage", "leave out Coverage when it has its default value `unverified`"),
        ("result-holding-a-field-of-no-form", "it holds a field its form does not give: Reader"),
        ("result-whose-fields-are-out-of-order", "its fields stand out of their form's order"),
    ]
])
def test_a_result_out_of_its_form_is_reported_for_what_it_breaks_alone(fixtures, work, key, said):
    problems = search.Result.check(result_file(work, fixtures[key]))
    assert len(problems) == 1 and said in problems[0]

@pytest.mark.action("--check-result")
@pytest.mark.reports
@pytest.mark.reads("search-results.md", "unterminated-missing-source-line")
def test_last_hit_without_a_newline_is_verified(fixtures, work):
    text = json.loads(fixtures["unterminated-missing-source-line"])
    assert not text.endswith("\n")
    path = result_file(work, text)
    problems = search.Result.check(path)
    assert len(problems) == 1 and "a place not in its form" in problems[0]


GAP = ["code/sample.tsx", "tsx", "defines", "missing", "prepare languages"]


def structure(coverage, places=()):
    """-> a result of a search by code structure, with its coverage and the places it found."""
    result = search.Result("code structure", "defines Ledger", [], "as asked", "complete", list(places))
    result.coverage = coverage
    return result


def test_a_result_carried_from_the_serving_process_keeps_its_coverage_and_its_key():
    answer = structure([GAP])
    restored = search_clients._value_of(search_clients._value_data(answer))
    assert restored.coverage == [GAP] and restored.key() == answer.key()


def test_a_result_whose_coverage_changes_takes_another_key():
    assert structure("verified").key() != structure([GAP]).key()


@pytest.mark.parametrize("coverage", ["verified", [["elsewhere.py", "python", "defines", "blocked", "repair"]]], ids=["verified", "another-gap"])
def test_a_result_carried_with_coverage_its_key_does_not_hold_is_refused(coverage):
    data = search_clients._value_data(structure([GAP]))
    data["result"]["coverage"] = coverage
    with pytest.raises(ValueError, match="coverage"):
        search_clients._value_of(data)


def test_a_result_carried_without_coverage_is_unverified():
    data = search_clients._value_data(structure("unverified"))
    del data["result"]["coverage"]
    assert search_clients._value_of(data).coverage == "unverified"


@pytest.mark.parametrize("coverage, said", [
    ("verified", "0 places, coverage verified:"),
    ("unverified", "0 places, coverage unverified:"),
    ([GAP], "0 places, coverage incomplete — 1 file requires inspection:"),
    ([GAP, GAP, ["other.py", *GAP[1:]]], "0 places, coverage incomplete — 2 files require inspection:"),
], ids=["verified", "unverified", "one-file", "two-files"])
def test_a_summary_says_how_far_the_structure_searched_was_covered(work, coverage, said):
    assert structure(coverage).summary(work).splitlines()[1].startswith(said)


PLACE = "`steps.py` line 1"
OWED = "incomplete structural coverage"


def replayed(work, monkeypatch, result, complete):
    """-> what the design script's replay of a search gives, the search answering with the result."""
    class Reader:
        def code_structure(self, *args):
            return result

    monkeypatch.setattr(search, "search_of", lambda *args, **kwargs: Reader())
    return design_documents.run_search({"Kind": result.kind, "Query": result.query}, {"root": work, "complete": complete})


@pytest.mark.parametrize("coverage, places, complete", [
    ("unverified", [], False), ([GAP], [], False), ([GAP], [PLACE], True),
], ids=["nothing-found-unverified", "nothing-found-with-a-gap", "a-place-found-where-every-place-is-owed"])
def test_a_replay_its_coverage_cannot_answer_for_is_refused(work, monkeypatch, coverage, places, complete):
    assert OWED in replayed(work, monkeypatch, structure(coverage, places), complete)[2]


@pytest.mark.parametrize("coverage, places, complete, found", [
    ([GAP], [PLACE], False, [("steps.py", None, None)]), ("verified", [], True, []),
], ids=["a-place-found-with-a-gap", "nothing-found-verified"])
def test_a_replay_its_coverage_answers_for_gives_its_places(work, monkeypatch, coverage, places, complete, found):
    assert replayed(work, monkeypatch, structure(coverage, places), complete)[:3] == (found, [], None)
