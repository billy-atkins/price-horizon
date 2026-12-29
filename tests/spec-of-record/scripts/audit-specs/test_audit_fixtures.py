"""Connect fixture changes to the tests that read them."""
import subprocess
import pytest
import design_evidence
from audit_set import audit_run, project, spec_text
import audit_run._assignments as audit_run_assignments
import audit_selection
from audit_set import (
    BOATS, CHECKS, CITED, CLOCK, CLOCK_READS, FIXTURE_FILE, GUIDE, HIGH, LOW, METHOD, NEAP, NOTES, OF_HIGH,
    OF_LOW, PAIRS, PASSAGE, READS, REPORT, STYLE, TESTS, WITH_TESTS, changed_since_a_commit, committed,
    compared, fixture_judgments, keep_satisfied, keys, named, ran, replaced_read, started, tides,
)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_full_run_judges_each_fixture_once_with_every_test_reading_it(work, fixtures):
    root = project(work, fixtures, CLOCK)
    assert fixture_judgments(root) == [(HIGH, WITH_TESTS), (LOW, WITH_TESTS)]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_fixture_no_test_reads_is_still_one_judgment(work, fixtures):
    assert fixture_judgments(project(work, fixtures, CLOCK), comparisons=OF_HIGH) == [(HIGH, WITH_TESTS), (LOW, "")]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.parametrize("changed, path, listed", [
    pytest.param("tide-fixture-file-low-tide-changed", FIXTURE_FILE, [LOW],
                 marks=pytest.mark.reads("audit-run.md", "tide-fixture-file-low-tide-changed")),
    pytest.param("tide-fixture-tests-order-changed", TESTS, [HIGH, LOW],
                 marks=pytest.mark.reads("audit-run.md", "tide-fixture-tests-order-changed")),
], ids=["a-fixture", "a-test-reading-two"])
@pytest.mark.reads(*CLOCK_READS)
def test_a_targeted_run_judges_the_fixtures_a_change_to_them_or_to_their_tests_touched(work, fixtures, changed, path, listed):
    root, base = changed_since_a_commit(work, fixtures, CLOCK, changed, path)
    assert fixture_judgments(root, base) == [(unit, WITH_TESTS) for unit in listed]


def clock_run(root, monkeypatch):
    """-> (the run, its shares) of an exhaustive reading of the harbor's tests, the tests collected taken as given."""
    monkeypatch.setattr(audit_run_assignments, "script_tests", lambda *_: ({}, OF_HIGH | OF_LOW))
    return audit_run.start(root, REPORT, ["skills"], depth="deep", all_options=True)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads(*CLOCK_READS)
@pytest.mark.reads("audit-run.md", "tide-fixture-tests-order-changed")
def test_an_answer_on_a_fixture_falls_with_a_change_to_any_test_reading_it(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    key = "Skill form | %s -> %s" % (HIGH, WITH_TESTS)
    run = clock_run(root, monkeypatch)[0]
    before = run.fp(key)
    keep_satisfied(run, key)
    assert audit_run.Run(root, root / REPORT).fp(key) == before  # a run taken up again reads the same tests
    (root / TESTS).write_text(fixtures["tide-fixture-tests-order-changed"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(key) != before
    assert not audit_run.Run(root, root / REPORT).good(key)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_share_names_each_test_reading_a_fixture_once(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    _, shares = clock_run(root, monkeypatch)
    lines = "\n".join((root / share["share"]).read_text(encoding="utf-8") for share in shares).splitlines()
    high = [line.partition(" | read with: ")[2] for line in lines if "`%s`" % HIGH in line]
    assert high == ["%s, `%s`: `test_a_high_tide_is_read`, `test_a_low_tide_follows_a_high_tide`" % (WITH_TESTS, TESTS)]


@pytest.mark.parametrize("asked", [GUIDE + ":3-5", PASSAGE], ids=["by-the-record", "by-the-place-saying-it"])
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-notes-citing-the-boats")
def test_a_passage_under_the_label_of_a_sections_records_is_the_first_records(work, fixtures, asked):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    pairs = {frozenset(pair) for pair in audit_run.same_saying(root, audit_run.Texts(root), {asked})}
    # the record's own words are compared, whichever side is asked, and never the section's heading and label
    assert {BOATS + " [Name: ferry]", "docs/notes.md § Notes"} in pairs
    assert not [pair for pair in pairs if BOATS in pair]


@pytest.mark.reads("audit-run.md", "tide-guide-asking")
def test_a_passage_closing_on_a_question_is_asked_as_a_statement(work, fixtures):
    texts = audit_run.Texts(project(work, fixtures, {"tide-guide-asking": GUIDE}))
    assert audit_run.asked_of(texts, GUIDE + ":3-3") == (
        "The rule determines the answer to “The slipway floods at high water. When does it dry?”.")


@pytest.mark.reads(*READS)
def test_a_project_within_a_repository_keeps_its_answers_to_itself(work, fixtures):
    root = tides(work, fixtures)
    committed(work)
    kept = ".ai/tmp/audit-specs/kept-answers.json"
    assert audit_run.store_path(root) == root / kept
    assert audit_run.store_path(work).resolve() == (work / kept).resolve()


@pytest.mark.reads(*READS)
def test_a_worktree_keeps_its_answers_in_the_main_project(work, fixtures):
    root = tides(work, fixtures)
    committed(root)
    made = subprocess.run(["git", "worktree", "add", "-q", "--detach", str(work / "beside")], cwd=root, capture_output=True,
                          **spec_text.NO_WINDOW)
    assert made.returncode == 0
    assert audit_run.store_path(work / "beside").resolve() == (root / ".ai/tmp/audit-specs/kept-answers.json").resolve()


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_show_share_prints_the_piece_header(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    shown = ran(root, "--show-share", share["share"])
    assert shown.returncode == 0 and shown.stdout.startswith("Piece 1 of 1 of " + share["share"])


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*READS)
def test_a_share_is_shown_with_its_methods_its_rules_and_each_unit_whole(work, fixtures):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    _, body = audit_run.read_piece(root, share["share"], 1)
    printed = body.splitlines()
    for path in (METHOD, STYLE, GUIDE):
        lines = (root / path).read_text(encoding="utf-8").rstrip("\n").split("\n")
        assert [line for n, line in enumerate(lines, 1) if "%d: %s" % (n, line) not in printed] == []


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-limits", "tide-style",
                   "tide-guide-of-one-long-line")
def test_a_line_longer_than_a_piece_is_shown_whole_over_pieces(work, fixtures, monkeypatch):
    root = tides(work, fixtures, tide_guide_of_one_long_line=GUIDE)
    _, (share,) = started(root)
    monkeypatch.setattr(audit_selection, "PIECE", 100)
    pieces = audit_run.share_pieces(root, share["share"])
    continued = [line for piece in pieces for line in piece.split("\n") if not line.endswith(", continued")]
    line = (root / GUIDE).read_text(encoding="utf-8").split("\n")[2]
    assert "3: " + line in "".join(continued)
    assert max(len(piece) for piece in pieces) <= 100 + len("== %s, continued\n" % CHECKS)


def shown(root, share):
    """-> (the lines a share's pieces open with, saying where each thing it gives stands, the lines of its units and the
    places read with them)."""
    lines = "\n".join(audit_run.share_pieces(root, share["share"])).split("\n")
    return (lines[:lines.index("=== The methods and the rules they enforce")],
            lines[lines.index("=== The methods and the rules they enforce") + 1:])


def numbered(root, path, first, last):
    """-> the lines of a file as a piece prints them, each after its number."""
    lines = (root / path).read_text(encoding="utf-8").split("\n")
    return ["%d: %s" % (n, lines[n - 1]) for n in range(first, last + 1)]


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_pair_is_shown_with_both_its_sides(work, fixtures):
    root = project(work, fixtures, NOTES)
    _, (share,) = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    said, printed = shown(root, share)
    pair, = [line for line in said if "unit `%s`" % CITED in line]
    assert pair.endswith("; read with `%s`: `docs/notes.md` lines 3-3" % PASSAGE)
    at = printed.index("== docs/notes.md, lines 3-3")
    assert printed[at + 1] == numbered(root, "docs/notes.md", 3, 3)[0]
    at = next(n for n, line in enumerate(printed) if line.startswith("== %s, lines 1-" % STYLE))
    assert printed[at + 1:at + 4] == numbered(root, STYLE, 1, 3)


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_a_fixture_is_shown_with_each_test_reading_it(work, fixtures, monkeypatch):
    root = project(work, fixtures, CLOCK)
    _, shares = clock_run(root, monkeypatch)
    share = next(share for share in shares if "Skill form | %s -> %s" % (HIGH, WITH_TESTS) in keys([share]))
    said, printed = shown(root, share)
    high, = [line for line in said if "unit `%s`" % HIGH in line]
    assert "`%s::test_a_high_tide_is_read`: `%s` lines 1-2" % (TESTS, TESTS) in high
    assert "`%s::test_a_low_tide_follows_a_high_tide`: `%s` lines 5-6" % (TESTS, TESTS) in high
    lines = (root / FIXTURE_FILE).read_text(encoding="utf-8").split("\n")
    snippet = next(n for n, line in enumerate(lines, 1) if line.strip() == "06:10")
    for line in numbered(root, TESTS, 1, 2) + numbered(root, TESTS, 5, 6) + numbered(root, FIXTURE_FILE, snippet, snippet):
        assert line in printed


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_unit_read_against_the_text_replaced_is_shown_with_that_text(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    (share,), place = run.data["shares"], run.data["judgments"][replaced][2]
    _, printed = shown(run.root, share)
    neaps = fixtures["tide-guide"].split("\n")
    neaps = "\n".join(neaps[neaps.index("## Neap Tides"):]).rstrip("\n")
    # the unit stands as the change left it, and after it, last of the share, as the revision held it
    now, _, before = "\n".join(printed).partition("== %s, %s\n" % (named(share, NEAP + " -> " + place), place))
    assert "The ferry runs at every tide." in now and before.rstrip("\n") == neaps


@pytest.mark.action("--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_shown_with_its_earlier_text(work, fixtures):
    run, comparison, _ = compared(work, fixtures)
    (share,), place = run.data["shares"], run.data["judgments"][comparison][2]
    index, printed = shown(run.root, share)
    question = named(share, CITED + " -> " + place)
    reference = next(line for line in index if line.startswith(question + ", "))
    assert place in reference
    owner = reference.partition("reuse earlier lines from ")[2].partition(";")[0] or question
    now, marker, before = "\n".join(printed).partition("== " + owner + ", ")
    assert marker and "It gives each height in meters." in now
    assert before.partition("\n")[2].rstrip("\n") == fixtures["tide-style"].rstrip("\n")


@pytest.mark.action("--pack-shares", "--show-share")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_shown_with_the_passages_depending_on_it(work, fixtures):
    run, comparison, _ = compared(work, fixtures)
    (share,) = run.data["shares"]
    said, printed = shown(run.root, share)
    line, = [line for line in said if "unit `%s`" % CITED in line and "for the passages depending on it" in line]
    assert line.endswith("; the passages depending on it `%s`: `docs/notes.md` lines 3-3" % PASSAGE)
    assert printed[printed.index("== docs/notes.md, lines 3-3") + 1] == numbered(run.root, "docs/notes.md", 3, 3)[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_the_passages_depending_on_a_changed_section_count_in_its_shares_size(work, fixtures, monkeypatch):
    run, comparison, _ = compared(work, fixtures)
    asked, place = [], run.texts.place
    monkeypatch.setattr(run.texts, "place", lambda name, role="pair": asked.append(name) or place(name, role))
    monkeypatch.setattr(run, "owed", lambda: [comparison])
    run.pack()
    assert PASSAGE in asked  # the size of a share is the size of the places packing looks up


@pytest.mark.action("--show-share")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("asked, told", [(("share-9-9.md",), "no run packed the share"), (("share-1-1.md", "--piece", "2"), "no piece 2")])
def test_a_share_or_a_piece_the_run_does_not_hold_is_refused(work, fixtures, asked, told):
    root = tides(work, fixtures)
    _, (share,) = started(root)
    refused = ran(root, "--show-share", share["share"].replace("share-1-1.md", asked[0]), *asked[1:])
    assert refused.returncode == 1 and told in refused.stdout


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("design-script-searched.md", "index-listing-two-files")
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-fixture-file", "tide-fixture-tests", "tide-fixture-tests-set")
@pytest.mark.parametrize("chosen", ["tests-and-fixtures", "index-descriptions"])
def test_fixture_index_descriptions_are_selected_separately_from_tests(work, fixtures, chosen):
    index = "tests/spec-of-record/fixtures/index.md"
    placed = {key: path for key, path in CLOCK.items() if path != CHECKS}
    root = project(work, fixtures, {**placed, **PAIRS, "index-listing-two-files": index})
    selection = audit_run.Selection(root, "deep", [chosen])
    listed = audit_run.judgments(root, audit_run.Texts(root), ["skills"], selection=selection)[0]
    pair = ("Index descriptions", FIXTURE_FILE, index + " row `harbor.md`")
    assert (pair in listed.values()) == (chosen == "index-descriptions")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
@pytest.mark.reads("design-script-test-sets.md", "index-listing-one-file")
def test_a_fixture_index_has_no_skill_form_judgment(work, fixtures):
    index = "tests/spec-of-record/fixtures/index.md"
    root = project(work, fixtures, dict(CLOCK, **{"index-listing-one-file": index}))
    readings = design_evidence.independent_readings(root, ["skills"])
    assert index in readings["Scope membership"]
    assert index not in readings["Skill form"]
    assert FIXTURE_FILE in readings["Skill form"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS)
def test_each_fixture_has_its_own_list_of_readers(work, fixtures):
    root = project(work, fixtures, CLOCK)
    assert audit_run.fixture_readers(audit_run.Texts(root), OF_HIGH | OF_LOW) == {
        HIGH: [TESTS + "::test_a_high_tide_is_read", TESTS + "::test_a_low_tide_follows_a_high_tide"],
        LOW: [TESTS + "::test_a_low_tide_follows_a_high_tide"]}
