"""Each action of the search's entry script, asked of `main` over a small project of fixtures: once where it answers,
and once where it refuses what it is given or has nothing to give; and the entry script's wiring, run as a process.
The actions on what the search requires and on the snapshot code are held the same two ways by the tests of those
subjects.

The file's tests share one small project, written once in the file's folder; none changes a file of it."""
import pytest

from search_set import HERON, ask, asked_places, places_in, printed_places, project, result_file, run_entry, search

SECTION = "specs/target.md § Target"
WORKING = ("--target", search.WORKING, "--paths", ".ai/plans")


@pytest.fixture
def heron(shared, fixtures):
    """-> the root of the small project: a spec naming a heron, code under the stack's one code root and code beside
    it, and two plans referring to the spec's section."""
    return shared.once("heron", lambda: project(shared.folder / "heron", fixtures, HERON))


@pytest.mark.parametrize("argv", [[], ["--show-everything"], ["--show-citers"], ["--show-lines", SECTION, "and one value more"]])
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_run_naming_no_action_one_not_stated_or_the_wrong_values_prints_the_usage(heron, capsys, argv):
    assert ask(heron, *argv) == 2
    printed = capsys.readouterr().out
    assert printed.startswith("usage:") and all(flag in printed for flag, _, _, _ in search.FLAGS)


@pytest.mark.action("--show-citers")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_citers_lists_the_places_citing_a_section(heron, capsys):
    assert ask(heron, "--show-citers", SECTION, *WORKING) == 0
    printed = capsys.readouterr().out
    assert "2 places, complete: places to read, never findings" in printed
    assert asked_places() == ["`.ai/plans/design-specs/a-design.md § The Problem` line 5", "`.ai/plans/other-plan.md § Notes` line 5"]


@pytest.mark.action("--show-citers")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_citers_refuses_a_target_that_is_none(heron, capsys):
    assert ask(heron, "--show-citers", SECTION, "--target", "every-file") == 2
    printed = capsys.readouterr().out
    assert "no target `every-file`: a target is one of" in printed and not printed_places(printed)


@pytest.mark.action("--show-cited-sections")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_cited_sections_lists_each_citing_place_with_what_it_cites(heron, capsys):
    assert ask(heron, "--show-cited-sections", *WORKING) == 0
    assert asked_places() == [f"`.ai/plans/design-specs/a-design.md § The Problem` line 5 cites `{SECTION}`",
                                                       f"`.ai/plans/other-plan.md § Notes` line 5 cites `{SECTION}`"]


@pytest.mark.action("--show-cited-sections")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_cited_sections_refuses_the_working_files_given_no_path(heron, capsys):
    assert ask(heron, "--show-cited-sections", "--target", search.WORKING) == 2
    printed = capsys.readouterr().out
    assert "is given none: name them with --paths" in printed and not printed_places(printed)


@pytest.mark.action("--show-lines")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_lines_gives_the_lines_a_citation_names(heron, capsys):
    assert ask(heron, "--show-lines", SECTION) == 0
    assert asked_places() == [f"`{SECTION}` lines 3-6"]


@pytest.mark.action("--show-lines")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_lines_says_a_citation_names_no_place(heron, capsys):
    assert ask(heron, "--show-lines", "specs/target.md § Egrets") == 0
    printed = capsys.readouterr().out
    assert "0 places, complete" in printed and not printed_places(printed)
    assert "the question names nothing to ask of: " + search.NO_PLACE in printed and "holds no section `Egrets`" in printed


@pytest.fixture
def heron_entry(fixtures, work):
    root = project(work / "heron", fixtures, HERON)
    ran, printed = run_entry(root, "--show-term-uses", "heron", "--output", "searches/heron.md")
    return ran, printed, root / "searches" / "heron.md"


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_term_uses_lists_each_place_using_a_word_in_the_specs_and_the_code_under_its_root(heron, capsys):
    assert ask(heron, "--show-term-uses", "heron") == 0
    assert asked_places() == ["`code/sample.py` line 1", "`code/sample.py` line 2", f"`{SECTION}` line 5"]


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_term_uses_refuses_a_commit_named_for_the_files_as_they_stand(heron, capsys):
    assert ask(heron, "--show-term-uses", "heron", "--commit", "HEAD") == 2
    printed = capsys.readouterr().out
    assert "a commit is named for a search of `committed-operative-files` or of `committed-fixture-files` alone" in printed and not printed_places(printed)


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_code_structure_lists_the_unit_defining_a_name(heron, capsys):
    assert ask(heron, "--show-code-structure", "defines", "heron") == 0
    assert asked_places() == ["`code/sample.py` line 1"]


@pytest.mark.action("--show-code-structure")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_code_structure_refuses_a_structure_that_is_none(heron, capsys):
    assert ask(heron, "--show-code-structure", "owns", "heron") == 2
    printed = capsys.readouterr().out
    assert "no structure `owns`: a structure is one of " + ", ".join(search.STRUCTURES) in printed and not printed_places(printed)


@pytest.mark.action("--show-similar-passages")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "seven-wading-birds")
def test_show_similar_passages_ranks_the_passages_saying_the_same(fixtures, work, capsys):
    root = project(work / "birds", fixtures, {"seven-wading-birds": "specs/birds.md"})
    query = "The stork stands in the reeds at dusk and waits for the tide to turn."
    assert ask(root, "--show-similar-passages", query, "--limit", "7") == 0
    assert "7 places, ranked: places to read, never findings" in capsys.readouterr().out
    places = asked_places()
    assert places[0] == "`specs/birds.md § The Stork` line 17"
    assert len(places) == 7 and all(p.startswith("`specs/birds.md § The ") for p in places)


@pytest.mark.action("--show-similar-passages")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_similar_passages_says_a_citation_names_no_place(heron, capsys):
    assert ask(heron, "--show-similar-passages", "specs/target.md § Egrets") == 0
    printed = capsys.readouterr().out
    assert "0 places, ranked" in printed and not printed_places(printed) and "the question names nothing to ask of: " + search.NO_PLACE in printed


@pytest.mark.action("--show-pattern-matches")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_pattern_matches_lists_the_place_an_expression_matches(heron, capsys):
    assert ask(heron, "--show-pattern-matches", "heron +stands") == 0
    assert asked_places() == [f"`{SECTION}` line 5"]


@pytest.mark.action("--show-pattern-matches")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_show_pattern_matches_refuses_an_expression_that_is_none(heron, capsys):
    assert ask(heron, "--show-pattern-matches", "heron (stands") == 2
    printed = capsys.readouterr().out
    assert printed.startswith("search-spec-of-record-scope: ") and "position" in printed and not printed_places(printed)


@pytest.mark.action("--check-result")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_check_result_passes_a_result_as_the_search_wrote_it(heron, opened, work, capsys):
    path = opened(heron, scratch=work / "index").terms("reeds").write(work / "reeds.md")
    assert ask(heron, "--check-result", path) == 0
    assert capsys.readouterr().out.strip() == "reeds.md: a search's result in its form, its content as the search gave it"


@pytest.mark.action("--check-result")
@pytest.mark.reports
@pytest.mark.reads("search-results.md", "result-whose-place-was-changed")
def test_check_result_reports_a_result_whose_content_was_changed(fixtures, work, capsys):
    # the fixture is a result the search wrote of the word reeds, its one place since changed to name another line
    assert ask(work, "--check-result", result_file(work, fixtures["result-whose-place-was-changed"])) == 1
    assert "its content was changed" in capsys.readouterr().out


@pytest.mark.action("--check-result")
@pytest.mark.reports
def test_check_result_refuses_a_path_that_is_no_file(work, capsys):
    assert ask(work, "--check-result", work / "no-such-result.md") == 2
    printed = capsys.readouterr().out
    assert "no file " in printed and "no-such-result.md" in printed


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_the_entry_script_exits_successfully_for_a_saved_search(heron_entry):
    ran, _, _ = heron_entry
    assert ran == 0


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_the_entry_script_writes_the_whole_result_to_the_named_file(heron_entry, heron):
    _, _, saved = heron_entry
    assert ask(heron, "--show-term-uses", "heron") == 0
    assert places_in(saved) == asked_places()


@pytest.mark.action("--show-term-uses")
@pytest.mark.passes
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_the_entry_script_prints_the_destination_and_summary_without_the_hits(heron_entry):
    _, printed, _ = heron_entry
    assert printed.splitlines()[:2] == ["searches/heron.md", "3 places, complete: places to read, never findings"] and not printed_places(printed)


@pytest.mark.action("--show-term-uses")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_a_search_of_places_naming_no_file_to_write_refuses_and_writes_nothing(heron, capsys):
    before = {p: p.read_bytes() for p in heron.parent.rglob("*") if p.is_file()}
    assert search.main(["search", "--show-term-uses", "heron"], root=heron) == 2
    assert "writes its whole result to the file --output names, and none was named" in capsys.readouterr().out
    assert {p: p.read_bytes() for p in heron.parent.rglob("*") if p.is_file()} == before


@pytest.mark.action("--show-snapshot-code")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_an_action_writing_no_result_refuses_a_file_to_write(heron, work, capsys):
    assert ask(heron, "--show-snapshot-code", "--output", work / "code.md") == 2
    assert "writes no result, so it takes no --output" in capsys.readouterr().out and not (work / "code.md").exists()


@pytest.mark.action("--show-pattern-matches")
@pytest.mark.reports
@pytest.mark.reads("search-heron-project.md", "design-citing-the-heron", "egret-function", "follow-ups-naming-a-heron", "heron-function",
    "heron-spec", "plan-citing-the-heron", "stack-naming-one-code-root")
def test_the_entry_script_exits_as_its_action_says_and_with_no_traceback(fixtures, work):
    root = project(work / "heron", fixtures, HERON)
    ran, printed = run_entry(root, "--show-pattern-matches", "heron (stands", "--output", ".ai/tmp/result.md")
    assert ran == 2 and "unterminated subpattern" in printed and "Traceback" not in printed
    assert not (root / ".ai/tmp/result.md").exists()
