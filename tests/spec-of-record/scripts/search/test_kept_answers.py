"""The answers the search keeps: given again while nothing changed, computed anew once anything did.

Each test writes its own small project: a spec whose section Target holds a sentence about a heron and is referred to from
the spec's own file, code under the stack's one code root defining a class Heron and a function constructing it, code
beside that root, and two plans referring to the section. A test committing it commits the specs and the code alone."""
import os

import pytest

from search_set import HERON, git, project, reader_blocked, search
import search._identity as search_identity
import search._parsers as search_parsers

SECTION = "specs/target.md § Target"
KEPT = dict({k: p for k, p in HERON.items() if k not in ("heron-spec", "heron-function")},
            **{"heron-spec-cited-in-its-own-file": HERON["heron-spec"], "heron-class": HERON["heron-function"]})
WORKING = {"target": search.WORKING, "paths": [".ai/plans/design-specs"]}

# each kind of search whose answer the search keeps, as one question of it
KINDS = [pytest.param(ask, marks=pytest.mark.action(flag), id=kind) for kind, flag, ask in (
    ("citers", "--show-citers", lambda s: s.citers(SECTION)),
    ("cited-sections", "--show-cited-sections", lambda s: s.cited_sections()),
    ("lines", "--show-lines", lambda s: s.lines(SECTION)),
    ("terms", "--show-term-uses", lambda s: s.terms("heron")),
    ("code-structure", "--show-code-structure", lambda s: s.code_structure("defines", "heron")),
    ("pattern", "--show-pattern-matches", lambda s: s.pattern("heron +stands")))]


def heron(work, fixtures, committed=False):
    root = project(work / "project", fixtures, KEPT)
    if committed:
        git(root, "init", "-q")
        git(root, "add", "specs", "code")
        git(root, "commit", "-q", "-m", "first")
    return root


def same_answer(one, other):
    """-> whether two results give the same answer: the same body, places, notes and names of nothing."""
    def places(r):
        return [(str(p),) + tuple(getattr(p, name, None) for name in ("path", "first", "last", "lineage", "key", "stands")) for p in r.places]
    return one.body() == other.body() and places(one) == places(other) and one.notes == other.notes and one.names_nothing == other.names_nothing


@pytest.mark.passes
@pytest.mark.parametrize("ask", KINDS)
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_asked_first_is_computed_and_not_kept(fixtures, opened, work, ask):
    s = opened(heron(work, fixtures), scratch=work / "index")
    assert not ask(s).kept and s.computed == 1


@pytest.mark.passes
@pytest.mark.parametrize("ask", KINDS)
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_asked_again_while_the_files_stand_is_the_one_kept_computing_nothing_anew(fixtures, opened, work, ask):
    s = opened(heron(work, fixtures), scratch=work / "index")
    first, again = ask(s), ask(s)
    assert again.kept and s.computed == 1
    assert same_answer(first, again) and again.name == first.name


@pytest.mark.passes
@pytest.mark.parametrize("ask", KINDS)
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_later_search_gives_the_kept_answer_computing_nothing_and_the_same_as_an_index_built_anew_computes(fixtures, opened, work, ask):
    root = heron(work, fixtures)
    ask(opened(root, scratch=work / "index"))
    later = opened(root, scratch=work / "index")
    kept, fresh = ask(later), ask(opened(root, scratch=work / "index-fresh"))
    assert kept.kept and later.computed == 0
    assert not fresh.kept and same_answer(kept, fresh)


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_caller_whose_file_is_gone_asks_again_and_is_given_the_kept_answer_to_write_again(fixtures, opened, work):
    s = opened(heron(work, fixtures), scratch=work / "index")
    written = s.terms("heron").write(work / "searches" / "heron.md")
    text = written.read_text(encoding="utf-8")
    written.unlink()
    again = s.terms("heron")
    assert again.kept and s.computed == 1 and again.write(written).read_text(encoding="utf-8") == text


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_the_results_an_earlier_version_left_in_the_scratch_space_are_cleared_as_the_index_is_brought_up_to_date(fixtures, opened, work):
    root = heron(work, fixtures)
    left = work / "index" / "results"
    left.mkdir(parents=True)
    (left / "terms-heron-0a1b2c-3d4e5f60.md").write_text("# an old result\n", encoding="utf-8")
    opened(root, scratch=work / "index").terms("heron")
    assert not left.exists() and (work / "index").is_dir()


@pytest.mark.action("--show-term-uses", "--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_search_asked_through_its_code_writes_no_file(fixtures, opened, work):
    root = heron(work, fixtures)
    s = opened(root, scratch=work / "index")
    before = sorted(p for p in work.rglob("*") if p.is_file() and "index" not in p.relative_to(work).parts)
    s.terms("heron")
    s.citers(SECTION)
    assert sorted(p for p in work.rglob("*") if p.is_file() and "index" not in p.relative_to(work).parts) == before
    assert not list((work / "index").rglob("*.md"))


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.parametrize("ask", [lambda s: s.terms("egret"), lambda s: s.terms("reeds"), lambda s: s.terms("heron", ["specs"]),
                                pytest.param(lambda s: s.pattern("heron"), marks=pytest.mark.action("--show-pattern-matches"))],
                         ids=["other-words", "other-words-again", "narrowed-to-other-paths", "of-another-kind"])
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_question_differing_in_what_was_asked_its_paths_or_its_kind_is_computed_anew_and_kept_as_one_of_its_own(fixtures, opened, work, ask):
    s = opened(heron(work, fixtures), scratch=work / "index")
    s.terms("heron")
    assert not ask(s).kept and s.computed == 2
    assert ask(s).kept and s.terms("heron").kept and s.computed == 2


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_kept_for_the_files_as_they_stand_is_none_for_the_committed_files(fixtures, opened, work):
    root = heron(work, fixtures, committed=True)
    opened(root, scratch=work / "index").terms("heron")
    committed = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE)
    assert not committed.terms("heron").kept and committed.terms("heron").kept


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_kept_for_the_last_commit_is_none_for_a_search_naming_that_commit(fixtures, opened, work):
    root = heron(work, fixtures, committed=True)
    last = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE)
    last.terms("heron")
    named = opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE, commit=last.commit).terms("heron")
    assert not named.kept and named.commit == last.commit


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_file_whose_time_of_change_alone_moved_leaves_the_kept_answer_standing(fixtures, opened, work):
    root = heron(work, fixtures)
    opened(root, scratch=work / "index").terms("heron")
    held = (root / "specs" / "target.md").stat()
    os.utime(root / "specs" / "target.md", ns=(held.st_atime_ns + 5_000_000_000, held.st_mtime_ns + 5_000_000_000))
    s = opened(root, scratch=work / "index")
    assert s.read_count == 1 and s.terms("heron").kept


@pytest.mark.action("--show-term-uses", "--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-changed-files.md", "heron-spec-cited-in-its-own-file-with-a-second-heron")
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_once_a_file_of_the_target_holds_something_new_each_answer_is_computed_anew_and_then_kept(fixtures, opened, work):
    root = heron(work, fixtures)
    before = opened(root, scratch=work / "index")
    before.terms("heron"), before.citers(SECTION)
    project(root, fixtures, {"heron-spec-cited-in-its-own-file-with-a-second-heron": "specs/target.md"})
    s = opened(root, scratch=work / "index")
    terms = s.terms("heron")
    assert not terms.kept and len([p for p in terms.places if p.path == "specs/target.md"]) == 2 and not s.citers(SECTION).kept
    assert s.terms("heron").kept


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-changed-files.md", "heron-spec-cited-in-its-own-file-with-a-second-heron")
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_kept_for_the_committed_files_stands_while_no_commit_changed_them_whatever_the_files_as_they_stand_hold(fixtures, opened, work):
    root = heron(work, fixtures, committed=True)
    opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE).terms("heron")
    project(root, fixtures, {"heron-spec-cited-in-its-own-file-with-a-second-heron": "specs/target.md"})
    assert opened(root, scratch=work / "index", target=search.COMMITTED_OPERATIVE).terms("heron").kept


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_once_the_search_s_own_code_changed_a_kept_answer_is_not_given(fixtures, opened, work, monkeypatch):
    s = opened(heron(work, fixtures), scratch=work / "index")
    s.terms("heron")
    monkeypatch.setattr(search_identity, "_OWN_READING", "0" * 16)   # the search's own code as another copy of it holds it
    assert not s.terms("heron").kept


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_another_code_of_the_search_computed_is_not_given_by_this_code_which_computes_its_own_and_keeps_it(fixtures, opened, work, monkeypatch):
    s = opened(heron(work, fixtures), scratch=work / "index")
    with monkeypatch.context() as another_copy:
        another_copy.setattr(search_identity, "_OWN_READING", "0" * 16)
        s.terms("heron")
    assert not s.terms("heron").kept and s.terms("heron").kept


@pytest.mark.reads("search-heron-project.md", "egret-function", "heron-class", "heron-function", "script-importing-a-heron-module")
def test_the_code_of_the_search_s_own_reading_changes_with_a_module_its_script_imports_and_with_no_other(fixtures, work, monkeypatch):
    lib = work / ".ai/skills/lib/spec-of-record"
    placed = {"script-importing-a-heron-module": "search/__init__.py", "heron-function": "heron.py", "egret-function": "egret.py"}
    monkeypatch.setattr(search_identity, "__file__", str(project(lib, fixtures, placed) / "search/_identity.py"))
    held = search.code_reading()
    project(lib, fixtures, {"heron-class": "egret.py"})
    assert search.SNAPSHOT.fullmatch(held) and search.code_reading() == held
    project(lib, fixtures, {"heron-class": "heron.py"})
    assert search.code_reading() != held


@pytest.mark.passes
@pytest.mark.parametrize("ask", [
    pytest.param(lambda s: s.meaning("The heron stands in the reeds."), id="by-meaning", marks=pytest.mark.action("--show-similar-passages")),
    pytest.param(lambda s: s.code_structure("constructs", "Heron"), id="for-constructions", marks=pytest.mark.action("--show-code-structure")),
])
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_no_answer_is_kept_of_a_search_by_meaning_or_of_one_for_constructions(fixtures, opened, work, ask):
    s = opened(heron(work, fixtures), scratch=work / "index")
    first, again = ask(s), ask(s)
    assert first.places and not first.kept and not again.kept and s.computed == 2


@pytest.mark.action("--show-term-uses", "--show-similar-passages", "--show-code-structure")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "plan-on-a-heron-in-the-reeds", "stack-naming-one-code-root")
def test_after_another_target_s_files_changed_a_kept_kind_gives_what_it_kept_and_the_others_are_computed_anew(fixtures, opened, work):
    root = heron(work, fixtures)
    first = opened(root, scratch=work / "index")
    first.terms("heron"), first.meaning("The heron stands in the reeds."), first.code_structure("constructs", "Heron")
    project(root, fixtures, {"plan-on-a-heron-in-the-reeds": HERON["plan-citing-the-heron"]})
    opened(root, scratch=work / "index", target=search.WORKING, paths=[".ai/plans"]).terms("heron")
    s = opened(root, scratch=work / "index")
    meaning, constructs = s.meaning("The heron stands in the reeds."), s.code_structure("constructs", "Heron")
    assert not meaning.kept and not constructs.kept and s.terms("heron").kept and s.computed == 2


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_of_a_search_of_the_working_files_is_kept(fixtures, opened, work):
    s = opened(heron(work, fixtures), scratch=work / "index", **WORKING)
    first = s.citers(SECTION)
    assert not first.kept and len(first.places) == 1 and s.citers(SECTION).kept


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-changed-files.md", "heron-spec-retitled")
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_answer_of_the_working_files_is_computed_anew_once_an_operative_file_it_reads_citations_against_changed(fixtures, opened, work):
    root = heron(work, fixtures)
    opened(root, scratch=work / "index", **WORKING).citers(SECTION)
    project(root, fixtures, {"heron-spec-retitled": HERON["heron-spec"]})
    s = opened(root, scratch=work / "index", **WORKING)
    answer = s.citers(SECTION)
    assert s.read_count == 1 and not answer.kept and any("does not resolve" in n for n in answer.notes)


LEDGER = pytest.mark.reads("search-corpus-code.md", "ledger-tsx")


@pytest.fixture
def grammar(monkeypatch):
    """-> grammar(blocked): have the tsx grammar refused or given back. Where this machine has none to give back, the
    test is skipped, which leaves it without a pass."""
    parser = search.tree_sitter_parser

    def refused(language):
        raise PermissionError("blocked grammar")

    def change(blocked):
        if not blocked and reader_blocked("tsx"):
            pytest.skip("no tsx grammar on this machine")
        monkeypatch.setattr(search_parsers, "tree_sitter_parser", refused if blocked else parser)
    return change


@pytest.fixture
def defined(variant_project, opened, work, grammar):
    """-> defined(): the answer for the definitions of Ledger, the index brought up to date, first made with the
    grammar refused."""
    grammar(blocked=True)
    index = opened(variant_project, cover=["code/sample.tsx"], scratch=work / "index")

    def ask():
        index.update()
        return index.code_structure("defines", "Ledger")
    return ask


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@LEDGER
def test_an_answer_given_without_its_grammar_names_the_gap_and_is_kept(defined):
    missing, again = defined(), defined()
    assert not missing.places and missing.coverage[0][:3] == ["code/sample.tsx", "tsx", "defines"]
    assert not missing.kept and again.kept


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@LEDGER
def test_a_grammar_recovered_has_its_answer_computed_anew(defined, grammar):
    missing = defined()
    grammar(blocked=False)
    recovered = defined()
    assert recovered.snapshot == missing.snapshot and not recovered.kept
    assert recovered.places and recovered.coverage == "verified"


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@LEDGER
def test_a_grammar_lost_again_withdraws_the_answer_it_gave(variant_project, opened, work, defined, grammar):
    grammar(blocked=False)
    assert defined().places
    grammar(blocked=True)
    revoked = defined()
    clean = opened(variant_project, cover=["code/sample.tsx"], scratch=work / "clean").code_structure("defines", "Ledger")
    assert not revoked.kept and not revoked.places and revoked.coverage == clean.coverage != "verified"


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@LEDGER
def test_a_grammar_recovered_twice_gives_one_answer_under_one_key(defined, grammar):
    keys = []
    for _ in range(2):
        grammar(blocked=False)
        keys.append(defined().key())
        grammar(blocked=True)
        defined()
    assert keys[0] == keys[1]


@pytest.mark.reads("search-heron-project.md", "birds-import", "birds-package", "birds-cover", "birds-cover-changed")
@pytest.mark.parametrize("path, changed", [
    ("birds/__init__.py", True),
    ("birds/wing.py", True),
    ("birds.py", False),
    ("../search.py", False),
    ("search/__main__.py", True),
])
def test_search_identity_tracks_only_the_selected_package_and_its_entries(work, fixtures, monkeypatch, path, changed):
    library = work / ".ai/skills/lib/spec-of-record"
    project(library, fixtures, {"birds-import": "search/__init__.py", "birds-package": "birds/__init__.py",
                                "birds-cover": "birds/wing.py", "birds-cover-changed": "birds.py"})
    monkeypatch.setattr(search_identity, "__file__", str(library / "search/_identity.py"))
    before = search.code_reading()
    if path == "birds/__init__.py":
        (library / path).unlink()
    else:
        project(library, fixtures, {"birds-cover" if path == "birds.py" else "birds-cover-changed": path})
    assert (search.code_reading() != before) == changed


@pytest.mark.reads("search-heron-project.md", "birds-import")
def test_an_import_follows_the_namespace_in_an_earlier_inventory(work, fixtures):
    from library_inputs import SHARED_CODE, dependencies

    child = SHARED_CODE + "birds/cover.py"
    reached = dependencies(work, ".ai/skills/tide/scripts/tide.py", fixtures["birds-import"], files={child})
    assert child in reached


@pytest.mark.reads("search-heron-project.md", "script-importing-a-heron-module")
def test_a_skill_tracks_the_shared_module_ahead_of_a_namesake_beside_the_entry(work, fixtures):
    from library_inputs import SHARED_CODE, dependencies

    shared = SHARED_CODE + "heron.py"
    local = ".ai/skills/tide/scripts/heron.py"
    files = {shared, local}
    reached = dependencies(work, ".ai/skills/tide/scripts/tide.py", fixtures["script-importing-a-heron-module"], files=files)
    assert reached & files == {shared}


@pytest.mark.reads("search-heron-project.md", "script-importing-a-heron-module")
def test_a_local_namespace_does_not_hide_a_shared_module(work, fixtures):
    from library_inputs import SHARED_CODE, dependencies

    path = "tests/tide/test_tide.py"
    (work / "tests/tide/heron").mkdir(parents=True)
    shared = SHARED_CODE + "heron.py"
    (work / shared).parent.mkdir(parents=True)
    (work / shared).touch()
    assert shared in dependencies(work, path, fixtures["script-importing-a-heron-module"])


@pytest.mark.action("--show-pattern-matches")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-class",
    "heron-spec-cited-in-its-own-file", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_patterns_retain_their_spacing_in_the_result_key_and_the_kept_answer(fixtures, opened, work):
    engine = opened(heron(work, fixtures), scratch=work / "index")
    first = engine.pattern("heron stands")
    second = engine.pattern("heron  stands")
    again = engine.pattern("heron  stands")
    assert first.places and not second.places
    assert not second.kept and again.kept and same_answer(second, again)
    assert again.query == "heron  stands"


def test_patterns_with_different_spacing_have_distinct_keys_even_without_matches():
    first = search.Result("pattern", "absent name", [], "pattern", "complete", [])
    second = search.Result("pattern", "absent  name", [], "pattern", "complete", [])
    assert first.key() != second.key()
