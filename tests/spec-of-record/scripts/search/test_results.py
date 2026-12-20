"""The check of a result's file: in the form the search writes it, whatever its caller named the file, its key holding
the hash of its content."""
import json

import pytest

from search_set import result_file, search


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
        ("cited-sections-listing-of-the-kind-citers", "a place saying what it cites, in a result that is no listing of cited sections"),
        ("result-whose-snapshot-is-no-code", "its Snapshot is `the-files-as-i-found-them`, not a snapshot code"),
        ("result-holding-no-snapshot", "it holds no Snapshot"),
        ("committed-result-naming-no-commit", "holds neither the Commit its asker named nor the Last Commit it read"),
        ("committed-result-naming-both-commits", "holds both a Commit and a Last Commit"),
        ("current-result-naming-a-commit", "it names a Commit, and its Target is not the committed files"),
        ("working-files-result-naming-no-path", "it answered over the working files and holds no Narrowed To"),
        ("working-files-result-holding-no-operative-snapshot", "it answered over the working files and holds no Operative Snapshot"),
        ("current-result-holding-an-operative-snapshot", "it names an Operative Snapshot, and its Target is not the working files"),
        ("ranked-result-whose-part-holds-more-places", "its Ranking Part is `41 to 70`, and it holds 2 places"),
        ("terms-result-whose-exact-is-neither-true-nor-false", "its Exact is `maybe`, neither true nor false"),
        ("terms-result-stating-the-default", "leave out Exact when it has its default value `false`"),
        ("meaning-result-asked-for-exact", "it was asked for exact, and only a search by terms is"),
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
