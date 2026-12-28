"""The one reading the search reads a file by: where a line stands, a fenced block as a unit, a heading's path and a
Spec of Record address's form. The tests call the reading's units with a fixture's text."""
import json
import subprocess
import sys

import pytest

from search_set import reading, search

TICK = "`" * 3
# the text holds, by its lines: a tilde fence at 5-9 with a heading and a backtick fence line inside it, a fence
# indented in a list item at 13-15, a three-backtick fence nested in a six-backtick one at 17-21, a block quoted in a
# note at 23-26, an indented code line at 28, a table at 30-31, the headings Twice at 33 and 37, and lines 39 and 40
# each holding a Spec of Record address, line 40 a code span of three backticks too


@pytest.mark.parametrize("lines, stands", [
    (range(5, 10), reading.FENCED),
    ([10], reading.TEXT),
    ([13], reading.FENCED),
    ([28], reading.INDENTED),
    ([30, 31], reading.TABLE),
    ([40], reading.TEXT),
], ids=["tilde-fence", "after-the-fence", "fence-in-a-list-item", "indented-code", "table", "code-span-of-three-backticks"])
@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_line_is_told_for_what_it_stands_in(fixtures, lines, stands):
    read = reading.lines(fixtures["fences-headings-and-citations"])
    assert [read[n - 1].stands_in for n in lines] == [stands] * len(lines)


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_the_fenced_blocks_of_a_text_are_each_fence_with_the_lines_of_its_fences(fixtures):
    assert [(b.opens, b.closes) for b in reading.blocks(fixtures["fences-headings-and-citations"])] == [(5, 9), (13, 15), (17, 21), (23, 26)]


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_fence_indented_in_a_list_item_gives_a_block_dedented_by_the_fence_s_indentation(fixtures):
    block = reading.blocks(fixtures["fences-headings-and-citations"])[1]
    assert (block.word, block.content, block.before) == ("markdown", "## Drafted", "  ")


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_fence_nested_in_a_longer_one_is_content_of_the_longer(fixtures):
    block = reading.blocks(fixtures["fences-headings-and-citations"])[2]
    assert (block.info, block.content) == ("outer", TICK + "inner\nheld\n" + TICK)


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_block_quoted_in_a_note_has_its_quote_prefix_taken_off_its_lines(fixtures):
    block = reading.blocks(fixtures["fences-headings-and-citations"])[3]
    assert (block.word, block.before, block.content, block.closed) == ("mermaid", "> ", "flowchart LR\n  a --> b", True)


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_the_live_text_blanks_each_fenced_line_to_its_own_length(fixtures):
    text = fixtures["fences-headings-and-citations"]
    live = reading.live(text)
    assert len(live) == len(text) and live.split("\n")[5] == " " * len("## Not A Heading") and live.split("\n")[2] == "## First"


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_heading_in_a_fenced_block_is_no_heading(fixtures):
    assert [h.title for h in reading.headings(fixtures["fences-headings-and-citations"])] == ["Title", "First", "Twice", "Twice"]


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_of_two_headings_sharing_a_path_the_path_names_the_first_and_the_second_is_marked(fixtures):
    text = fixtures["fences-headings-and-citations"]
    assert [h.repeated for h in reading.headings(text)] == [False, False, False, True] and reading.sections(text)[("Twice",)].line == 33


@pytest.mark.parametrize("line, lineage", [(1, ()), (3, ("First",)), (8, ("First",)), (39, ("Twice",))])
@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_each_line_stands_under_the_heading_path_above_it(fixtures, line, lineage):
    assert reading.lines(fixtures["fences-headings-and-citations"])[line - 1].lineage == lineage


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_citation_gives_its_file_its_heading_path_and_its_line(fixtures):
    cites = reading.citations(fixtures["fences-headings-and-citations"])
    assert [(c.file, c.lineage, c.line) for c in cites] == [("specs/a.md", ("A", "B"), 39), ("", ("Table",), 40)]


@pytest.mark.reads("search-reading-forms.md", "fences-headings-and-citations")
def test_a_keyed_part_gives_a_pair_to_each_key_and_a_key_written_as_a_path_gives_its_names(fixtures):
    cites = reading.citations(fixtures["fences-headings-and-citations"])
    assert [c.part for c in cites] == [((("Country",), "Canada"), (("Tax Year",), "2025")), ((("States", "State"), "open"),)]


@pytest.mark.parametrize("written, lineage", [("specs/a.md", ()), ("a word", None), ("README.md", None)])
def test_a_whole_file_s_citation_gives_no_heading_path_and_text_that_is_no_citation_gives_none(written, lineage):
    cited = reading.parse_citation(written)
    assert (cited.lineage if cited else None) == lineage


@pytest.mark.parametrize("key, contents", [
    pytest.param(key, contents, marks=pytest.mark.reads("search-reading-forms.md", key))
    for key, contents in [
        ("one-diagram-block", ["flowchart TD"]),
        ("diagram-lines-unfenced", []),
    ]
])
def test_the_reading_answers_for_any_text_one_that_is_no_file_among_them(fixtures, key, contents):
    assert [b.content for b in reading.blocks(fixtures[key])] == contents


@pytest.mark.reads("search-reading-forms.md", "one-diagram-block")
def test_the_reading_needs_nothing_a_search_requires(fixtures):
    program = """
import json
import runpy
import sys
for dependency in ("search", "sqlite3", "spec_text"):
    sys.modules[dependency] = None
reader = runpy.run_path(sys.argv[1])
print(json.dumps([block.content for block in reader["blocks"](sys.stdin.read())]))
"""
    done = subprocess.run([sys.executable, "-I", "-B", "-c", program, reading.__file__],
                          input=fixtures["one-diagram-block"], text=True, capture_output=True)
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout) == ["flowchart TD"]


@pytest.mark.reads("search-reading-forms.md", "prose-beside-what-holds-none")
def test_front_matter_a_heading_a_plain_fence_and_indented_code_hold_no_prose(fixtures):
    runs = search.markdown_prose(fixtures["prose-beside-what-holds-none"])
    assert [[line for line, _ in run] for run in runs] == [[5], [13]]


@pytest.mark.reads("search-reading-forms.md", "commented-typescript")
def test_comments_a_grammar_reads_are_prose_and_nothing_is_said_unread(fixtures):
    unread = []
    runs = search.tree_sitter_prose(fixtures["commented-typescript"], "typescript", unread)
    assert ([said.strip() for run in runs for _, said in run], unread) == (["the tide in meters"], [])


@pytest.mark.reads("search-reading-forms.md", "commented-typescript")
def test_comments_whose_grammar_cannot_be_loaded_are_said_unread_with_why(fixtures, monkeypatch):
    def missing(language):
        raise ImportError("no grammar for " + language)
    monkeypatch.setattr(search, "tree_sitter_parser", missing)
    unread = []
    assert search.tree_sitter_prose(fixtures["commented-typescript"], "typescript", unread) == []
    assert unread == ["typescript parser unavailable: no grammar for typescript"]


@pytest.mark.reads("search-reading-forms.md", "prose-beside-underlined-headings-and-html")
def test_an_underlined_heading_and_a_fence_within_html_hold_no_prose(fixtures):
    runs = search.markdown_prose(fixtures["prose-beside-underlined-headings-and-html"])
    assert [[line for line, _ in run] for run in runs] == [[4], [9]]


@pytest.mark.reads("search-reading-forms.md", "fence-marks-continuing-a-paragraph")
def test_a_line_indented_as_code_beneath_a_paragraph_continues_it_whatever_it_holds(fixtures):
    read = reading.lines(fixtures["fence-marks-continuing-a-paragraph"])
    assert [ln.stands_in for ln in read[:3]] == [reading.TEXT] * 3 and [ln.continues for ln in read[:3]] == [False, True, True]
    assert [h.title for h in reading.headings(fixtures["fence-marks-continuing-a-paragraph"])] == ["The Harbor Wall"]


@pytest.mark.reads("search-reading-forms.md", "stray-backtick-above-spans")
def test_a_stray_backtick_changes_no_code_span_outside_its_paragraph(fixtures):
    text = fixtures["stray-backtick-above-spans"]
    assert [held for _, held in reading.spans(text)] == ["reeds", "nest", "heron"]
    assert all(text[at:].startswith("`" + held) for at, held in reading.spans(text))


@pytest.mark.reads("search-reading-forms.md", "typescript-commented-throughout")
def test_comments_left_unread_in_a_language_not_selected_are_said(fixtures):
    unread = []
    runs = search.markdown_prose(fixtures["typescript-commented-throughout"], selected=set(), unread=unread)
    assert [said for run in runs for _, said in run] == ["the tide in meters"]
    assert unread == ["The project does not select typescript, so only the comments opening a block of it were read. "
                      "Run setup-spec-of-record.py --add-language typescript"]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
@pytest.mark.reads("search-reading-forms.md", "annotations-of-each-reach")
def test_an_annotation_names_the_unit_it_covers(fixtures):
    text = fixtures["annotations-of-each-reach"]
    units, _, _, comments = search.read_units(text, "tides", "python")
    covered = {line: search.unit_covered(units, comments, text.split("\n"), line)
               for line, *_ in search.comment_annotations(text.split("\n"))}
    assert covered == {1: "tides", 5: "tide", 7: "tide", 12: "DEPTHS", 16: "WALL", 19: ""}


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
@pytest.mark.reads("search-reading-forms.md", "two-classes-with-a-method-post")
def test_the_reach_of_a_change_to_two_units_of_one_name_holds_both(fixtures):
    text = fixtures["two-classes-with-a-method-post"]
    assert search.code_reach({"ledger.py": {3, 8}}, {"ledger.py": text}) == {"ledger.py": {2, 3, 7, 8, 11, 12, 15, 16}}


def test_a_sentence_too_short_to_rank_joins_the_long_one_after_it():
    long = " ".join(["the reeds stand"] * (search.PASSAGE // 16)) + "."
    text = "A hold costs nothing. " + long
    pieces = search.split_passage(text)
    assert len(text) > search.PASSAGE and all(len(piece) >= search.SENTENCE for piece in pieces)
    assert pieces[0].startswith("A hold costs nothing. the reeds")
