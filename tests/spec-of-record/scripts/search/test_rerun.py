"""The index: built whole on a first search, read again only for the files that changed, and published evidence remains
readable while cache reuse follows the source snapshot."""
import pytest

from search_set import CORPUS, READS_CORPUS, every_file, project, search

pytestmark = READS_CORPUS
CITED = "specs/target.md § Target"
CHANGED = pytest.mark.reads("search-changed-files.md", "target-spec-citing-its-own-section")


def corpus(work, fixtures):
    return project(work / "project", fixtures, CORPUS)


def changed(root, fixtures):
    """The corpus's target spec changed: it gains a line citing its own section."""
    project(root, fixtures, {"target-spec-citing-its-own-section": CORPUS["target-spec"]})


def test_a_first_search_builds_the_index_whole_reading_every_file(fixtures, opened, work):
    root = corpus(work, fixtures)
    s = opened(root, cover=every_file(root), scratch=work / "index")
    assert s.built and s.read_count == len(CORPUS)


def test_a_search_over_files_unchanged_since_the_last_reads_no_file_again(fixtures, opened, work):
    root = corpus(work, fixtures)
    opened(root, cover=every_file(root), scratch=work / "index").db.close()
    s = opened(root, cover=every_file(root), scratch=work / "index")
    assert not s.built and s.read_count == 0


@CHANGED
def test_a_search_after_one_file_changed_reads_that_file_alone(fixtures, opened, work):
    root = corpus(work, fixtures)
    opened(root, cover=every_file(root), scratch=work / "index").db.close()
    changed(root, fixtures)
    assert opened(root, cover=every_file(root), scratch=work / "index").read_count == 1


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@CHANGED
def test_a_changed_snapshot_retires_the_cached_answer_and_keeps_the_saved_evidence(fixtures, opened, work):
    root = corpus(work, fixtures)
    first = opened(root, cover=every_file(root), scratch=work / "index").terms("posting")
    changed(root, fixtures)
    next_result = opened(root, cover=every_file(root), scratch=work / "index").terms("posting")
    assert not next_result.kept and next_result.snapshot != first.snapshot
    assert next_result.path != first.path and search.Result.check(first.path) == []


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
def test_failed_fixture_publication_preserves_current_operative_results(fixtures, opened, work, monkeypatch):
    root = corpus(work, fixtures)
    scratch = work / "index"
    previous = opened(root, cover=every_file(root), scratch=scratch).terms("posting")
    fixture_path = search.spec_text.FIXTURES + "/target.md"
    project(root, fixtures, {"target-spec": fixture_path})
    fixture_search = opened(root, cover=[fixture_path], target=search.CURRENT_FIXTURE, scratch=scratch)
    def fail(source, dest):
        raise PermissionError("publication denied")
    with monkeypatch.context() as patch:
        patch.setattr(search.os, "replace", fail)
        with pytest.raises(search.CannotSearch, match="publication denied"):
            fixture_search.terms("posting")
    assert search.Result.check(previous.path) == []
    assert search.Result.check(fixture_search.terms("posting").path) == []
    assert search.Result.check(previous.path) == []


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@CHANGED
def test_a_result_keeps_its_name_while_its_content_stands_and_takes_another_once_it_changes(fixtures, opened, work):
    root = corpus(work, fixtures)
    first = opened(root, cover=every_file(root), scratch=work / "index")
    name = first.citers(CITED).name
    first.db.close()
    again = opened(root, cover=every_file(root), scratch=work / "index")
    assert again.citers(CITED).name == name
    again.db.close()
    changed(root, fixtures)
    assert opened(root, cover=every_file(root), scratch=work / "index").citers(CITED).name != name
