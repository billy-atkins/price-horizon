"""The index: built whole on a first search, read again only for the files that changed; and the results written before
a change: each deleted by a search of its own target alone, once the files it answered from have changed."""
import pytest

from search_set import CORPUS, HERON, READS_CORPUS, every_file, git, project, search

pytestmark = READS_CORPUS
CITED = "specs/target.md § Target"
CHANGED = pytest.mark.reads("search-changed-files.md", "target-spec-citing-its-own-section")
FIXTURE = search.spec_text.FIXTURES + "/herons.md"
READS_HERONS = [pytest.mark.reads("search-heron-project.md", *HERON, "herons-text-holding-a-sentence-of-the-reeds")]
WORKING = {"target": search.WORKING, "paths": [".ai/plans"]}


def corpus(work, fixtures):
    return project(work / "project", fixtures, CORPUS)


def changed(root, fixtures):
    """The corpus's target spec changed: it gains a line citing its own section."""
    project(root, fixtures, {"target-spec-citing-its-own-section": CORPUS["target-spec"]})


def herons(work, fixtures):
    """-> the root of the heron project with a fixture file of its own kept tests, every file committed."""
    root = project(work / "herons", fixtures, dict(HERON, **{"herons-text-holding-a-sentence-of-the-reeds": FIXTURE}))
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "the herons")
    return root


def each_target(root):
    """-> {a name: what a search of each target is given}: the operative files as they stand, as the last commit held
    them and as a commit named by its asker held them, the fixture files as they stand, and the working files."""
    return {"current": {}, "last commit": {"target": search.COMMITTED_OPERATIVE},
            "named commit": {"target": search.COMMITTED_OPERATIVE, "commit": git(root, "rev-parse", "HEAD")},
            "fixtures": {"target": search.CURRENT_FIXTURE}, "working": WORKING}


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
def test_a_file_of_its_target_changed_has_the_next_search_of_that_target_delete_a_result_of_a_question_not_asked_again(fixtures, opened, work):
    root = corpus(work, fixtures)
    first = opened(root, cover=every_file(root), scratch=work / "index")
    asked = first.terms("posting").path
    first.db.close()
    changed(root, fixtures)
    opened(root, cover=every_file(root), scratch=work / "index")
    assert asked.parent.is_dir() and not asked.exists() and not list(asked.parent.glob("*.md"))


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@CHANGED
def test_a_question_asked_again_after_its_files_changed_is_answered_anew_and_its_earlier_result_deleted(fixtures, opened, work):
    root = corpus(work, fixtures)
    first = opened(root, cover=every_file(root), scratch=work / "index").terms("posting")
    changed(root, fixtures)
    next_result = opened(root, cover=every_file(root), scratch=work / "index").terms("posting")
    assert not next_result.kept and next_result.snapshot != first.snapshot
    assert next_result.path != first.path and not first.path.exists() and search.Result.check(next_result.path) == []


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


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
def test_a_search_of_a_target_whose_files_stand_deletes_no_result_of_it(fixtures, opened, work):
    root = corpus(work, fixtures)
    asked = opened(root, cover=every_file(root), scratch=work / "index").terms("posting").path
    opened(root, cover=every_file(root), scratch=work / "index").terms("ledger")
    assert asked.exists()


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


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERONS[0]
@pytest.mark.reads("search-commits.md", "herons-text-with-the-avocet")
def test_a_fixture_file_changed_leaves_every_result_of_another_target_in_place_whichever_target_is_searched(fixtures, opened, work):
    root = herons(work, fixtures)
    targets = each_target(root)
    asked = {name: opened(root, **given).terms("reeds").path for name, given in targets.items()}
    project(root, fixtures, {"herons-text-with-the-avocet": FIXTURE})
    for name, given in targets.items():
        if name != "fixtures":
            opened(root, **given)
    assert all(path.exists() for path in asked.values())
    opened(root, **targets["fixtures"])
    assert not asked["fixtures"].exists() and all(path.exists() for name, path in asked.items() if name != "fixtures")


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERONS[0]
@pytest.mark.reads("search-changed-files.md", "heron-spec-changed-in-the-reeds")
def test_a_result_of_the_last_commit_goes_once_another_commit_is_the_last_and_one_of_a_commit_named_never(fixtures, opened, work):
    root = herons(work, fixtures)
    targets = each_target(root)
    asked = {name: opened(root, **targets[name]).terms("reeds").path for name in ("last commit", "named commit")}
    project(root, fixtures, {"heron-spec-changed-in-the-reeds": HERON["heron-spec"]})
    git(root, "commit", "-q", "-am", "the heron changed")
    opened(root, **targets["named commit"])
    assert asked["last commit"].exists()
    opened(root, **targets["last commit"])
    assert not asked["last commit"].exists() and asked["named commit"].exists()


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@READS_HERONS[0]
@pytest.mark.reads("search-changed-files.md", "heron-spec-changed-in-the-reeds")
def test_a_result_of_the_working_files_goes_by_a_search_of_the_working_files_once_an_operative_file_it_read_against_changed(fixtures, opened, work):
    root = herons(work, fixtures)
    asked = opened(root, **WORKING).citers(CITED).path
    project(root, fixtures, {"heron-spec-changed-in-the-reeds": HERON["heron-spec"]})
    opened(root)
    assert asked.exists()
    opened(root, **WORKING)
    assert not asked.exists()


@pytest.mark.action("--show-citers")
@pytest.mark.reports
@READS_HERONS[0]
def test_a_result_of_the_working_files_stays_while_its_own_paths_and_the_operative_files_stand_whatever_paths_another_search_is_given(fixtures, opened, work):
    root = herons(work, fixtures)
    asked = opened(root, **WORKING).citers(CITED).path
    opened(root, target=search.WORKING, paths=[".ai/follow-ups.md"]).citers(CITED)
    assert asked.exists()
