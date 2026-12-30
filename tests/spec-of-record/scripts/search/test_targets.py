"""The targets of a search: the operative files and the fixture files, each as they stand and as a commit held them,
and the working files a search is given the paths of.

Two small projects under git are written once in the file's folder, and no test changes a file of either. In the one
about herons, the spec gains the ibis with the second commit and the egret since then, and the stack has come to name
`src` as its code root in place of `code`. In the one of durable files, a commit holding no fixture file, whose
operative files hold a spec referring to a section and a test's code, is followed by one holding two fixture files: a
text that shares a sentence with an operative spec and refers to the same section, and code defining the name the
test's code defines. The fixture text has since gained the avocet.
"""
import pytest

from search_set import HERON, READS_HERON, ask, asked_places, git, paths_of, project, search
import code_checks
import languages
import spec_text
import subprocess

SECTION = "specs/target.md § Target"
CODE = code_checks.STACK
COMMITTED, WORKING = search.COMMITTED_OPERATIVE, search.WORKING
FIXTURE, FIXTURE_CODE = spec_text.FIXTURES + "/herons.md", spec_text.FIXTURES + "/herons.py"
TEST = "tests/spec-of-record/scripts/heron-tests.py"
SAID = "A heron waits among the reeds at the water's edge for a fish."
PASSAGE = "specs/reeds.md § Herons"
OF_A_COMMIT = pytest.mark.reads("search-commits.md", "heron-spec-with-the-ibis", "heron-spec-with-the-ibis-and-the-egret", "stack-naming-the-code-root-src")
REEDS = pytest.mark.reads("search-heron-project.md", "reeds-spec", "heron-test", "herons-text-holding-a-sentence-of-the-reeds")
AVOCET = pytest.mark.reads("search-commits.md", "herons-text-with-the-avocet", "marsh-spec-citing-the-target")
LISTING_ACTIONS = {"terms": "--show-term-uses", "pattern": "--show-pattern-matches", "citers": "--show-citers",
                   "cited-sections": "--show-cited-sections", "code-structure": "--show-code-structure"}
KINDS = {"terms": lambda s: s.terms("heron"), "pattern": lambda s: s.pattern("heron"), "citers": lambda s: s.citers(SECTION),
         "cited-sections": lambda s: s.cited_sections(), "code-structure": lambda s: s.code_structure("defines", "heron_test"),
         "meaning-of-words": lambda s: s.meaning(SAID), "meaning-of-a-passage": lambda s: s.meaning(PASSAGE)}
OPERATIVE_FINDS = {"terms": ["code/sample.py", "specs/reeds.md", "specs/target.md", TEST], "pattern": ["code/sample.py", "specs/reeds.md", "specs/target.md", TEST],
                   "citers": ["specs/marsh.md"], "cited-sections": ["specs/marsh.md"], "code-structure": [TEST]}
FIXTURE_FINDS = {"terms": [FIXTURE, FIXTURE_CODE], "pattern": [FIXTURE, FIXTURE_CODE], "citers": [FIXTURE], "cited-sections": [FIXTURE], "code-structure": [FIXTURE_CODE]}


def commit(root, message, *paths):
    git(root, "add", *paths)
    git(root, "commit", "-q", "-m", message)
    return git(root, "rev-parse", "HEAD")


@pytest.fixture
def herons(shared, fixtures):
    """-> {root, first, second}: the project about herons under git, and its two commits."""
    def build():
        root = project(shared.folder / "herons", fixtures, HERON)
        git(root, "init", "-q")
        first = commit(root, "first", "specs", "code")
        project(root, fixtures, {"heron-spec-with-the-ibis": "specs/target.md"})
        second = commit(root, "second", "specs")
        project(root, fixtures, {"heron-spec-with-the-ibis-and-the-egret": "specs/target.md", "stack-naming-the-code-root-src": CODE})
        return {"root": root, "first": first, "second": second}
    return shared.once("herons", build)


@pytest.fixture
def durable(shared, fixtures):
    """-> {root, before, last}: the project of durable files under git, its commit holding no fixture file and its last."""
    def build():
        root = project(shared.folder / "durable", fixtures, HERON)
        project(root, fixtures, {"reeds-spec": "specs/reeds.md", "heron-test": TEST, "marsh-spec-citing-the-target": "specs/marsh.md"})
        git(root, "init", "-q")
        before = commit(root, "before the fixtures", "specs", "code", "tests")
        project(root, fixtures, {"herons-text-holding-a-sentence-of-the-reeds": FIXTURE, "heron-test": FIXTURE_CODE})
        last = commit(root, "the fixtures", "tests")
        project(root, fixtures, {"herons-text-with-the-avocet": FIXTURE})
        return {"root": root, "before": before, "last": last}
    return shared.once("durable", build)


def searched(shared, durable, target):
    """-> the search of a target over the project of durable files, opened once for the file's tests."""
    return shared.once("search-" + target, lambda: shared.opened(durable["root"], scratch=shared.folder / ("index-" + target), target=target))


def files_of(result):
    """-> the files a result's places stand in, in the order its places first name them: a listing of cited sections
    by its referring places."""
    found = [str(p).split("`")[1].split(" § ")[0] for p in result.places]
    return list(dict.fromkeys(found))


# The targets of the operative files and of the working files, over the project about herons

@pytest.mark.action("--show-term-uses")
@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("given, word, paths", [
    pytest.param({}, "heron", ["specs/target.md", "src/other.py"], marks=pytest.mark.passes),
    pytest.param({}, "egret", ["specs/target.md", "src/other.py"], marks=pytest.mark.passes),
    pytest.param({"target": COMMITTED}, "heron", ["code/sample.py", "specs/target.md"], marks=pytest.mark.passes),
    pytest.param({"target": COMMITTED}, "egret", [], marks=pytest.mark.reports),
    pytest.param({"target": COMMITTED}, "ibis", ["specs/target.md"], marks=pytest.mark.passes),
    pytest.param({"target": COMMITTED, "commit": "first"}, "heron", ["code/sample.py", "specs/target.md"], marks=pytest.mark.passes),
    pytest.param({"target": COMMITTED, "commit": "first"}, "ibis", [], marks=pytest.mark.reports),
], ids=["as-they-stand", "as-they-stand-a-line-not-committed", "committed", "committed-a-line-written-since", "committed-the-last-commit-s-line",
        "a-commit-named", "a-commit-named-a-line-it-does-not-hold"])
def test_a_search_answers_over_the_operative_files_of_its_target_the_code_by_the_stack_its_target_holds(herons, opened, work, given, word, paths):
    given = dict(given, **({"commit": herons[given["commit"]]} if "commit" in given else {}))
    assert paths_of(opened(herons["root"], scratch=work / "index", **given).terms(word)) == paths


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("given, target, named, last", [
    ({}, search.CURRENT_OPERATIVE, None, None),
    ({"target": COMMITTED}, COMMITTED, None, "second"),
    ({"target": COMMITTED, "commit": "second"}, COMMITTED, "second", None),
    ({"target": COMMITTED, "commit": "first"}, COMMITTED, "first", None),
], ids=["as-they-stand", "committed", "the-last-commit-named", "another-commit-named"])
def test_a_result_names_its_target_and_a_commit_its_asker_named_or_else_the_last_commit_it_read(herons, opened, work, given, target, named, last):
    given = dict(given, **({"commit": herons[given["commit"]]} if "commit" in given else {}))
    r = opened(herons["root"], scratch=work / "index", **given).terms("heron")
    assert (r.target, r.commit, r.last_commit) == (target, herons.get(named), herons.get(last))


@pytest.mark.action("--show-lines")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("given, lines", [({}, (3, 10)), ({"target": COMMITTED}, (3, 8)), ({"target": COMMITTED, "commit": "first"}, (3, 6))],
                         ids=["as-they-stand", "committed", "a-commit-named"])
def test_the_lines_a_citation_names_are_those_of_the_files_of_its_target(herons, opened, work, given, lines):
    given = dict(given, **({"commit": herons[given["commit"]]} if "commit" in given else {}))
    assert [(p.first, p.last) for p in opened(herons["root"], scratch=work / "index", **given).lines(SECTION).places] == [lines]


@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("given, said", [({}, "is given none"), ({"paths": ["specs"]}, "is no working file")], ids=["no-path", "a-path-that-is-no-working-file"])
def test_a_search_of_the_working_files_given_no_path_of_one_is_refused(herons, opened, work, given, said):
    with pytest.raises(ValueError, match=said):
        opened(herons["root"], scratch=work / "index", target=WORKING, **given)


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("paths, found", [
    ([".ai/plans/design-specs"], [".ai/plans/design-specs/a-design.md"]),
    ([".ai/plans", ".ai/follow-ups.md"], [".ai/follow-ups.md", ".ai/plans/design-specs/a-design.md", ".ai/plans/other-plan.md"]),
], ids=["a-folder", "a-folder-and-a-file"])
def test_a_search_of_the_working_files_answers_over_the_paths_it_is_given_alone(herons, opened, work, paths, found):
    r = opened(herons["root"], scratch=work / "index", target=WORKING, paths=paths).terms("heron")
    assert paths_of(r) == found and r.target == WORKING and r.narrowed == paths


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
def test_the_citers_among_the_working_files_are_read_against_the_operative_file_they_cite(herons, opened, work):
    r = opened(herons["root"], scratch=work / "index", target=WORKING, paths=[".ai/plans/design-specs"]).citers(SECTION)
    assert paths_of(r) == [".ai/plans/design-specs/a-design.md"] and not any("does not resolve" in n for n in r.notes)


@pytest.mark.action("--show-cited-sections")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
def test_the_cited_sections_of_the_working_files_hold_their_citing_places_alone(herons, opened, work):
    r = opened(herons["root"], scratch=work / "index", target=WORKING, paths=[".ai/plans/design-specs"]).cited_sections()
    assert [str(p) for p in r.places] == [f"`.ai/plans/design-specs/a-design.md § The Problem` line 5 cites `{SECTION}`"]


@READS_HERON[0]
@OF_A_COMMIT
def test_a_search_of_the_working_files_given_more_paths_reads_the_files_added_alone(herons, opened, work):
    opened(herons["root"], scratch=work / "index", target=WORKING, paths=[".ai/plans/design-specs"]).db.close()
    assert opened(herons["root"], scratch=work / "index", target=WORKING, paths=[".ai/plans", ".ai/follow-ups.md"]).read_count == 2


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
def test_a_search_of_the_working_files_given_fewer_paths_reads_no_file_and_gives_no_place_of_a_path_left_out(herons, opened, work):
    for paths in ([".ai/plans/design-specs"], [".ai/plans", ".ai/follow-ups.md"]):
        opened(herons["root"], scratch=work / "index", target=WORKING, paths=paths).db.close()
    s = opened(herons["root"], scratch=work / "index", target=WORKING, paths=[".ai/plans/design-specs"])
    assert s.read_count == 0 and paths_of(s.terms("heron")) == [".ai/plans/design-specs/a-design.md"]


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
def test_a_search_of_the_operative_files_after_the_other_targets_reads_none_and_gives_no_file_of_theirs(herons, opened, work):
    for given in ({}, {"target": COMMITTED}, {"target": COMMITTED, "commit": herons["first"]}, {"target": WORKING, "paths": [".ai/plans", ".ai/follow-ups.md"]}):
        opened(herons["root"], scratch=work / "index", **given).db.close()
    s = opened(herons["root"], scratch=work / "index")
    assert s.read_count == 0 and paths_of(s.terms("heron")) == ["specs/target.md", "src/other.py"]


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@OF_A_COMMIT
def test_a_search_of_a_commit_reads_again_only_the_file_it_holds_otherwise_than_the_commit_searched_before_it(herons, opened, work):
    opened(herons["root"], scratch=work / "index", target=COMMITTED, commit=herons["first"]).db.close()
    s = opened(herons["root"], scratch=work / "index", target=COMMITTED)
    assert s.read_count == 1 and paths_of(s.terms("ibis")) == ["specs/target.md"]


@pytest.mark.action("--show-term-uses")
@READS_HERON[0]
@OF_A_COMMIT
@pytest.mark.parametrize("named, places", [
    pytest.param(True, 0, id="the-first-commit-named", marks=pytest.mark.reports),
    pytest.param(False, 1, id="none-named", marks=pytest.mark.passes),
])
def test_the_entry_script_s_main_takes_the_target_and_the_commit(herons, capsys, named, places):
    argv = ["--show-term-uses", "ibis", "--target", COMMITTED] + (["--commit", herons["first"]] if named else [])
    assert ask(herons["root"], *argv) == 0
    assert len(asked_places()) == places


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "bittern-spec")
@pytest.mark.reads("search-commits.md", "bittern-spec-with-the-crane")
def test_a_project_in_a_folder_of_a_larger_repository_is_read_as_under_git_by_its_paths_from_its_own_root(fixtures, opened, work):
    root = project(work / "outer", fixtures, {"bittern-spec": "inner/specs/target.md"})
    git(root, "init", "-q")
    commit(root, "the inner project", "inner")
    project(root, fixtures, {"bittern-spec-with-the-crane": "inner/specs/target.md"})
    s = opened(root / "inner", scratch=work / "index", target=COMMITTED)
    assert search.version_control(root / "inner") == search.GIT
    assert paths_of(s.terms("bittern")) == ["specs/target.md"] and not s.terms("crane").places


# The operative files and the fixture files, each listed, read and ranked apart, over the project of durable files

@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("committed", [False, True], ids=["as-they-stand", "committed"])
def test_the_listing_of_the_operative_files_holds_no_fixture_file_and_the_tests_own_code(durable, committed):
    listed = search.operative_files(durable["root"], committed=committed)
    assert TEST in listed and not [f for f in listed if f.startswith(spec_text.FIXTURES + "/")]


@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("committed", [False, True], ids=["as-they-stand", "committed"])
def test_the_listing_of_the_fixture_files_holds_the_fixture_files_alone(durable, committed):
    assert search.fixture_files(durable["root"], committed=committed) == [FIXTURE, FIXTURE_CODE]


@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill", "project-skill-file")
@pytest.mark.parametrize("skill, listed", [("harbor-guide", True), ("lighthouse-guide", False)], ids=["registered", "unregistered"])
def test_the_listing_of_the_operative_files_reads_the_project_s_own_registry_of_skills(fixtures, work, skill, listed):
    # the project's registry registers the harbor guide alone; the skill's file stands at the folder named
    placed = ".ai/skills/%s/SKILL.md" % skill
    root = project(work / "project", fixtures, {"project-registry-of-one-skill": spec_text.REGISTRY, "project-skill-file": placed})
    assert (placed in search.operative_files(root)) == listed


@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target", [search.CURRENT_OPERATIVE, COMMITTED])
@pytest.mark.parametrize("kind", [pytest.param(kind, marks=pytest.mark.action(LISTING_ACTIONS[kind])) for kind in OPERATIVE_FINDS])
def test_a_search_of_the_operative_files_finds_its_places_in_the_operative_files_alone_whatever_its_kind(shared, durable, target, kind):
    # a fixture file holds a place each of these searches would find: the word, the reference and the name defined
    assert files_of(KINDS[kind](searched(shared, durable, target))) == OPERATIVE_FINDS[kind]


@pytest.mark.action("--show-similar-passages")
@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target, kind, first", [
    (search.CURRENT_OPERATIVE, "meaning-of-words", "specs/reeds.md"), (COMMITTED, "meaning-of-words", "specs/reeds.md"),
    (search.CURRENT_OPERATIVE, "meaning-of-a-passage", "specs/reeds.md"), (COMMITTED, "meaning-of-a-passage", "specs/reeds.md"),
    (search.CURRENT_FIXTURE, "meaning-of-words", FIXTURE), (search.COMMITTED_FIXTURE, "meaning-of-words", FIXTURE),
])
def test_a_ranking_by_meaning_ranks_the_passages_of_its_target_s_kind_of_file_alone(shared, durable, target, kind, first):
    found = files_of(KINDS[kind](searched(shared, durable, target)))
    assert found[0] == first and {spec_text.durable_kind(f) for f in found} == {spec_text.durable_kind(first)}


@pytest.mark.action("--show-similar-passages")
@pytest.mark.reports
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target", [search.CURRENT_FIXTURE, search.COMMITTED_FIXTURE])
def test_a_ranking_of_the_fixture_files_by_a_passage_of_an_operative_file_names_no_place(shared, durable, target):
    r = KINDS["meaning-of-a-passage"](searched(shared, durable, target))
    assert not r.places and r.names_nothing == [search.NO_PLACE]


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@READS_HERON[0]
@REEDS
@AVOCET
def test_the_index_of_the_operative_files_holds_no_word_and_no_place_of_a_fixture_file(shared, durable):
    s = searched(shared, durable, search.CURRENT_OPERATIVE)
    assert not s.terms("spoonbill").places and not s.db.execute("select count(*) from terms where terms match 'spoonbill'").fetchone()[0]
    assert not s.db.execute("select count(*) from placed where path like ?", (spec_text.FIXTURES + "/%",)).fetchone()[0]


@pytest.mark.action("--show-lines")
@pytest.mark.reports
@READS_HERON[0]
@REEDS
@AVOCET
def test_a_citation_of_a_fixture_file_s_section_names_no_place_among_the_operative_files(shared, durable):
    r = searched(shared, durable, search.CURRENT_OPERATIVE).lines(FIXTURE + " § Herons")
    assert not r.places and r.names_nothing == [search.NO_PLACE]


@pytest.mark.action("--show-lines")
@READS_HERON[0]
@pytest.mark.parametrize("key, selector, expected", [
    pytest.param(key, selector, expected, marks=[pytest.mark.reads("design-script-fixture-sections.md", key),
                                                pytest.mark.passes if expected else pytest.mark.reports])
    for key, selector, expected in [
        ("quay-example", "quay-page", [(4, 19)]),
        ("quay-example", "quay-line", []),
        ("headed-quay-and-prose", "quay-line", []),
        ("repeated-fixture-heading", "quay-line", []),
    ]
])
def test_only_complete_fixture_files_resolve_their_outer_keys(fixtures, opened, work, key, selector, expected):
    root = project(work / "project", fixtures, {**HERON, key: FIXTURE})
    engine = opened(root, scratch=work / "index", target=search.CURRENT_FIXTURE)
    result = engine.lines(FIXTURE + " § Test Fixtures [Fixture: " + selector + "]")
    assert [(place.first, place.last) for place in result.places] == expected
    assert result.names_nothing == ([] if expected else [search.NO_PLACE])


@READS_HERON[0]
@REEDS
def test_a_search_of_the_operative_files_reads_no_fixture_file_added(fixtures, opened, work):
    root = project(work / "project", fixtures, dict(HERON, **{"reeds-spec": "specs/reeds.md", "heron-test": TEST}))
    opened(root, scratch=work / "index").db.close()
    project(root, fixtures, {"herons-text-holding-a-sentence-of-the-reeds": FIXTURE})
    assert opened(root, scratch=work / "index").read_count == 0


@pytest.mark.action("--show-similar-passages")
@pytest.mark.passes
@READS_HERON[0]
@REEDS
def test_a_ranking_by_meaning_of_the_operative_files_is_unchanged_by_a_fixture_file_holding_a_passage_of_it_word_for_word(fixtures, opened, work):
    root = project(work / "project", fixtures, dict(HERON, **{"reeds-spec": "specs/reeds.md", "heron-test": TEST}))
    first = opened(root, scratch=work / "index")
    ranked = [str(p) for p in first.meaning(SAID).places]
    first.db.close()
    project(root, fixtures, {"herons-text-holding-a-sentence-of-the-reeds": FIXTURE})
    assert len(ranked) > 1 and [str(p) for p in opened(root, scratch=work / "index").meaning(SAID).places] == ranked


@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target", [search.CURRENT_FIXTURE, search.COMMITTED_FIXTURE])
@pytest.mark.parametrize("kind", [pytest.param(kind, marks=pytest.mark.action(LISTING_ACTIONS[kind])) for kind in FIXTURE_FINDS])
def test_a_search_of_the_fixture_files_finds_its_places_in_the_fixture_files_alone_whatever_its_kind(shared, durable, target, kind):
    # an operative file holds a place each of these searches would find: the word, the reference and the name defined
    assert files_of(KINDS[kind](searched(shared, durable, target))) == FIXTURE_FINDS[kind]


@pytest.mark.action("--show-term-uses")
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target, word, paths", [
    pytest.param(search.CURRENT_FIXTURE, "avocet", [FIXTURE], marks=pytest.mark.passes),
    pytest.param(search.COMMITTED_FIXTURE, "avocet", [], marks=pytest.mark.reports),
    pytest.param(search.COMMITTED_FIXTURE, "spoonbill", [FIXTURE], marks=pytest.mark.passes),
    pytest.param(search.COMMITTED_FIXTURE, "heron", [FIXTURE, FIXTURE_CODE], marks=pytest.mark.passes),
], ids=["as-they-stand-a-line-not-committed", "committed-a-line-written-since", "committed-a-line-of-the-commit", "committed-a-word-operative-files-hold-too"])
def test_a_search_of_the_fixture_files_answers_over_the_fixture_files_of_its_target(shared, durable, target, word, paths):
    assert paths_of(searched(shared, durable, target).terms(word)) == paths


@READS_HERON[0]
@REEDS
@AVOCET
def test_the_index_of_the_fixture_files_holds_no_word_standing_in_an_operative_file_alone(shared, durable):
    assert not searched(shared, durable, search.CURRENT_FIXTURE).db.execute("select count(*) from terms where terms match 'egret'").fetchone()[0]


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target, named, last", [(search.CURRENT_FIXTURE, None, None), (search.COMMITTED_FIXTURE, None, "last")], ids=["as-they-stand", "committed"])
def test_a_result_of_the_fixture_files_names_its_target_and_the_last_commit_it_read(shared, durable, target, named, last):
    r = searched(shared, durable, target).terms("heron")
    assert (r.target, r.commit, r.last_commit) == (target, durable.get(named), durable.get(last))


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@READS_HERON[0]
@REEDS
@AVOCET
def test_a_search_of_the_fixture_files_naming_a_commit_that_held_none_gives_no_place_and_holds_the_commit_named(durable, opened, work):
    r = opened(durable["root"], scratch=work / "index", target=search.COMMITTED_FIXTURE, commit=durable["before"]).terms("heron")
    assert not r.places and r.commit == durable["before"]


@READS_HERON[0]
@REEDS
@AVOCET
def test_a_search_of_the_fixture_files_as_they_stand_naming_a_commit_is_refused(durable, opened, work):
    with pytest.raises(ValueError, match="a commit is named"):
        opened(durable["root"], scratch=work / "index", target=search.CURRENT_FIXTURE, commit=durable["last"])


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("target", [search.CURRENT_FIXTURE, search.COMMITTED_FIXTURE])
def test_the_entry_script_s_main_takes_each_target_of_the_fixture_files(durable, capsys, target):
    assert ask(durable["root"], "--show-term-uses", "heron", "--target", target) == 0
    printed = asked_places()
    assert printed and all(p.startswith("`" + spec_text.FIXTURES + "/") for p in printed)


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@READS_HERON[0]
@REEDS
@AVOCET
def test_the_entry_script_s_main_naming_no_target_gives_no_fixture_file(durable, capsys):
    assert ask(durable["root"], "--show-term-uses", "heron") == 0
    printed = asked_places()
    assert printed and not [p for p in printed if spec_text.FIXTURES in p]


@READS_HERON[0]
@REEDS
@AVOCET
@pytest.mark.parametrize("reader", [search.operative_files, search.fixture_files])
def test_direct_commit_read_without_git_stderr_reports_command_and_status(durable, monkeypatch, reader):
    def fail(command, **kwargs):
        return subprocess.CompletedProcess(command, 17, b"", b"")
    monkeypatch.setattr(subprocess, "run", fail)
    with pytest.raises(search.CannotSearch, match="git rev-parse.*exit code 17"):
        reader(durable["root"], committed=True)


STEPS, FEATURE = "code/heron.py", "code/bird.feature"
NEST = [pytest.mark.reads("search-heron-project.md", "heron-function"), pytest.mark.reads("search-corpus-code.md", "heron-feature")]
STACKED = pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root")
GO = pytest.mark.reads("search-corpus-code.md", "ledger-go")


@pytest.fixture
def nest(work, fixtures, monkeypatch):
    """-> a project committed before it has a stack file: a function and a feature file naming its steps."""
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    root = project(work / "project", fixtures, {"heron-function": STEPS, "heron-feature": FEATURE})
    git(root, "init", "-q")
    commit(root, "before the stack", "code")
    return root


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@NEST[0]
@NEST[1]
def test_a_project_with_no_stack_is_searched_over_its_sources_none_of_them_operative(nest, opened, work):
    index = opened(nest, scratch=work / "index")
    assert STEPS not in search.operative_files(nest)
    assert paths_of(index.code_structure("defines", "heron")) == [STEPS] and index.selected_languages == {"python"}


WITH_AND_WITHOUT_A_STACK = pytest.mark.parametrize(
    "placed", [{}, pytest.param({"stack-naming-one-code-root": CODE}, marks=STACKED)], ids=["no-stack", "a-stack"])


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@NEST[0]
@NEST[1]
@WITH_AND_WITHOUT_A_STACK
def test_a_feature_file_is_searched_as_text(nest, fixtures, opened, work, placed):
    index = opened(project(nest, fixtures, placed), scratch=work / "index")
    assert paths_of(index.terms("Estuary")) == [FEATURE]


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@NEST[0]
@NEST[1]
@WITH_AND_WITHOUT_A_STACK
def test_a_feature_file_owes_no_structure(nest, fixtures, opened, work, placed):
    calls = opened(project(nest, fixtures, placed), scratch=work / "index").code_structure("calls", "heron")
    assert calls.coverage == "verified" and FEATURE not in paths_of(calls)


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@NEST[0]
@NEST[1]
@GO
def test_a_source_added_brings_its_language(nest, fixtures, opened, work):
    index = opened(nest, scratch=work / "index")
    project(nest, fixtures, {"ledger-go": "other/ledger.go"})
    index.update()
    assert index.selected_languages == {"go", "python"}


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@NEST[0]
@NEST[1]
def test_a_search_for_a_structure_narrowed_to_a_folder_leaves_out_a_source_outside_it(nest, fixtures, opened, work):
    index = opened(project(nest, fixtures, {"heron-function": "other/heron.py"}), scratch=work / "index")
    assert paths_of(index.code_structure("defines", "heron")) == [STEPS, "other/heron.py"]
    assert paths_of(index.code_structure("defines", "heron", narrowed=["code"])) == [STEPS]


@NEST[0]
@NEST[1]
@STACKED
def test_a_language_chosen_by_hand_joins_those_of_the_stack_s_code(nest, fixtures, opened, work):
    index = opened(nest, scratch=work / "index")
    languages.change(nest, ["tsx"], [])
    project(nest, fixtures, {"stack-naming-one-code-root": CODE})
    index.update()
    assert STEPS in search.operative_files(nest) and index.selected_languages == {"python", "tsx"}


UNWRITTEN = pytest.mark.parametrize(
    "source", ["code/vendor/ledger.go", "code/ledger.generated.go", "code/nested/ledger.go"], ids=["vendored", "generated", "in-a-nested-repository"])


def holding_a_source_it_did_not_write(nest, fixtures, source):
    """-> the project with a stack and a source of another language that it did not write, one named as nested standing in
    a repository of its own."""
    project(nest, fixtures, {"stack-naming-one-code-root": CODE, "ledger-go": source})
    if "nested" in source:
        git((nest / source).parent, "init", "-q")
    return nest


@NEST[0]
@NEST[1]
@STACKED
@GO
@UNWRITTEN
def test_a_source_the_project_did_not_write_is_operative(nest, fixtures, source):
    assert source in search.operative_files(holding_a_source_it_did_not_write(nest, fixtures, source))


@NEST[0]
@NEST[1]
@STACKED
@GO
def test_no_file_of_a_repository_s_own_folder_is_operative(nest, fixtures):
    listed = search.operative_files(holding_a_source_it_did_not_write(nest, fixtures, "code/nested/ledger.go"))
    assert STEPS in listed and not [rel for rel in listed if ".git" in rel.split("/")]


@NEST[0]
@NEST[1]
@STACKED
@GO
@UNWRITTEN
def test_a_source_the_project_did_not_write_selects_no_language(nest, fixtures, opened, work, source):
    index = opened(holding_a_source_it_did_not_write(nest, fixtures, source), scratch=work / "index")
    assert languages.selected(nest) == index.selected_languages == {"python"}


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@NEST[0]
@NEST[1]
@STACKED
@GO
@UNWRITTEN
def test_a_source_the_project_did_not_write_is_a_gap(nest, fixtures, opened, work, source):
    index = opened(holding_a_source_it_did_not_write(nest, fixtures, source), scratch=work / "index")
    assert [gap[0] for gap in index.code_structure("calls", "heron").coverage] == [source]


@NEST[0]
@NEST[1]
@STACKED
def test_a_feature_file_under_the_stack_s_code_root_is_no_code_file(nest, fixtures):
    project(nest, fixtures, {"stack-naming-one-code-root": CODE})
    code = {rel for _, rel in code_checks.code_files(nest, *code_checks.code_roots(nest))}
    assert STEPS in code and FEATURE not in code


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@NEST[0]
@NEST[1]
@STACKED
def test_a_commit_made_before_the_stack_is_searched_with_neither_the_stack_nor_a_language_chosen_since(nest, fixtures, opened, work):
    languages.change(nest, ["tsx"], [])
    project(nest, fixtures, {"stack-naming-one-code-root": CODE})
    previous = opened(nest, scratch=work / "previous", target=COMMITTED)
    assert previous.selected_languages == {"python"} and STEPS not in search.operative_files(nest, committed=True)
    assert paths_of(previous.code_structure("defines", "heron")) == [STEPS]


UNPACKED = [pytest.mark.reads("survey-project-for-specs.md", "ignore"), pytest.mark.reads("search-heron-project.md", "heron-function"),
            pytest.mark.reads("search-corpus-code.md", "ambiguous-header", "ledger-csharp", "heron-feature")]


@pytest.fixture
def unpacked(work, fixtures, opened, monkeypatch):
    """-> a search over a project under no version control: its ignore file, a source in the folder that names, a
    header of no language told, a feature file and a function."""
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(work.resolve()))
    root = project(work / "unpacked", fixtures, {"ignore": ".gitignore", "ledger-csharp": "ignored/test.cs",
                   "ambiguous-header": "contract.h", "heron-feature": "test.feature", "heron-function": "steps.py"})
    return opened(root, scratch=work / "index")


@UNPACKED[0]
@UNPACKED[1]
@UNPACKED[2]
def test_an_unpacked_project_selects_no_language_of_a_source_it_ignores_and_gains_no_repository(unpacked, work):
    root = work / "unpacked"
    assert languages.selected(root) == unpacked.selected_languages == {"python"}
    assert not (root / ".git").exists()


@pytest.mark.action("--show-term-uses")
@UNPACKED[0]
@UNPACKED[1]
@UNPACKED[2]
@pytest.mark.parametrize("word, paths", [
    pytest.param("Ledger", [], id="in-an-ignored-source", marks=pytest.mark.reports),
    pytest.param("settle", ["contract.h"], id="in-a-header", marks=pytest.mark.passes),
    pytest.param("Estuary", ["test.feature"], id="in-a-feature-file", marks=pytest.mark.passes),
])
def test_an_unpacked_project_is_searched_as_text_over_every_source_it_does_not_ignore(unpacked, word, paths):
    assert paths_of(unpacked.terms(word)) == paths


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@UNPACKED[0]
@UNPACKED[1]
@UNPACKED[2]
def test_a_header_of_no_language_told_is_a_gap_its_summary_names(unpacked, work):
    answer = unpacked.code_structure("defines", "settle")
    assert not answer.places and [row[:3] for row in answer.coverage] == [["contract.h", "unknown", "defines"]]
    assert "coverage gap: contract.h" in answer.summary(work / "unpacked")


@pytest.mark.action("--show-code-structure")
@UNPACKED[0]
@UNPACKED[1]
@UNPACKED[2]
@pytest.mark.parametrize("name, narrowed, said", [
    pytest.param("settle", None, "0 places, coverage incomplete — 1 file requires inspection:", id="none-found-with-a-gap", marks=pytest.mark.reports),
    pytest.param("heron", None, "1 place, coverage incomplete — 1 file requires inspection:", id="one-found-with-a-gap", marks=pytest.mark.reports),
    pytest.param("settle", ["steps.py"], "0 places, coverage verified:", id="none-found-past-no-gap", marks=pytest.mark.reports),
    pytest.param("heron", ["steps.py"], "1 place, coverage verified:", id="one-found-past-no-gap", marks=pytest.mark.passes),
])
def test_a_summary_opens_on_the_places_found_and_the_coverage_of_the_paths_searched(unpacked, work, name, narrowed, said):
    answer = unpacked.code_structure("defines", name, narrowed=narrowed)
    assert answer.summary(work / "unpacked").splitlines()[1].startswith(said)


ROOT_FILE = pytest.mark.reads("search-heron-project.md", "stack-naming-a-file-at-the-root", "spec-naming-the-file-at-the-root", "heron-spec")
CITING = pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")


@pytest.fixture
def root_file(work, fixtures, opened):
    """-> the search of a project whose stack names the file `Dockerfile` at the project root, beside a file of the same
    text in its code folder, both citing the bird's section, and a spec naming the root file."""
    root = project(work, fixtures, {"stack-naming-a-file-at-the-root": CODE, "heron-spec": "specs/application/product/bird.md",
                                    "spec-naming-the-file-at-the-root": "specs/image.md", "bird-citing-product-target": "Dockerfile"})
    project(root, fixtures, {"bird-citing-product-target": "code/Dockerfile"})
    return opened(root)


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@ROOT_FILE
@CITING
def test_a_file_the_stack_names_is_read_for_what_it_cites_as_one_in_a_code_folder_is(root_file):
    assert paths_of(root_file.citers("specs/application/product/bird.md § Target")) == ["Dockerfile", "code/Dockerfile"]


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@ROOT_FILE
@CITING
def test_who_refers_to_a_code_file_at_the_project_root_is_answered(root_file):
    asked = root_file.citers("Dockerfile")
    assert "specs/image.md" in paths_of(asked) and asked.names_nothing == []


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@ROOT_FILE
@CITING
def test_places_naming_a_root_file_by_its_bare_name_are_noted_to_be_read(root_file):
    assert root_file.BY_BARE_NAME in root_file.citers("Dockerfile").notes
    assert root_file.BY_BARE_NAME not in root_file.citers("code/Dockerfile").notes


@pytest.mark.action("--show-cited-sections")
@pytest.mark.passes
@ROOT_FILE
@CITING
def test_the_listing_notes_that_a_bare_name_is_to_be_read(root_file):
    assert root_file.BY_BARE_NAME in root_file.cited_sections().notes


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "stack-naming-two-files-at-the-root", "spec-naming-the-file-at-the-root")
@CITING
def test_a_root_file_no_place_names_is_answered_without_the_note(work, fixtures, opened):
    root = project(work, fixtures, {"stack-naming-two-files-at-the-root": CODE, "spec-naming-the-file-at-the-root": "specs/image.md",
                                    "bird-citing-product-target": "Dockerfile"})
    project(root, fixtures, {"bird-citing-product-target": "Procfile"})
    asked = opened(root).citers("Procfile", ["specs/image.md"])
    assert asked.places == [] and asked.notes == []


@pytest.mark.action("--show-citers")
@pytest.mark.reports
@ROOT_FILE
@CITING
def test_a_bare_name_of_no_code_file_at_the_project_root_is_refused(root_file):
    asked = root_file.citers("Makefile")
    assert asked.names_nothing == [search.NO_PLACE] and asked.places == []


@pytest.mark.action("--show-cited-sections", "--show-citers")
@pytest.mark.passes
@ROOT_FILE
@CITING
def test_the_listing_of_what_is_referred_to_agrees_on_a_code_file_at_the_project_root(root_file):
    listed = [str(p) for p in root_file.cited_sections().places]
    asked = {str(p) for p in root_file.citers("Dockerfile").places}
    assert asked and {p.partition(" cites ")[0] for p in listed if p.endswith(" cites `Dockerfile`")} == asked
    assert not any(p.endswith(" cites `Makefile`") for p in listed)


@pytest.mark.action("--show-similar-passages")
@pytest.mark.reports
@ROOT_FILE
@CITING
@pytest.mark.parametrize("name", ["Dockerfile", "code/Dockerfile"])
def test_a_code_file_named_for_similar_passages_is_read_as_the_file_wherever_it_stands(root_file, name):
    asked = root_file.meaning(name)
    assert asked.places == [] and asked.notes == ["the place it names holds no passage of prose to compare"]
