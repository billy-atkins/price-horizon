"""Follow citations and comparisons across revisions."""
import pytest
from audit_set import SUMMARY
from audit_set import audit_run, project, spec_text
from audit_set import (
    BOATS, CITED, GUIDE, HOME, KEY, NEAP, NOTES, PAIRS, PASSAGE, READS, REPORT, RULE, SPRING, STYLE, answer,
    changed_since_a_commit, compared, ended, keep_satisfied, keys, named, replaced_read, tides,
)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_cited_section_is_listed_as_a_pair_with_the_passage_citing_it(work, fixtures):
    run, _ = audit_run.start(project(work, fixtures, NOTES), REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert [HOME, CITED, PASSAGE] in run.data["judgments"].values()


@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-notes-citing-the-boats")
def test_a_cited_section_holding_only_its_records_is_read_with_them(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    (key, (check, unit, place)), = run.data["judgments"].items()
    assert (check, unit, place) == (HOME, BOATS, PASSAGE)
    assert run.texts.text(unit, audit_run.role_of(place)).strip() == fixtures["tide-guide-of-boats"].strip()


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-of-boats",
                   "tide-guide-of-boats-ferry-moved", "tide-notes-citing-the-boats")
def test_moving_a_boat_invalidates_its_citing_passage(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-guide-of-boats": GUIDE, "tide-notes-citing-the-boats": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    (key, (check, unit, place)), = run.data["judgments"].items()
    keep_satisfied(run, key)
    (root / GUIDE).write_text(fixtures["tide-guide-of-boats-ferry-moved"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(key) != run.fp(key)
    assert not audit_run.Run(root, root / REPORT).good(key)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_citation_in_a_tables_enforces_cell_gives_no_pair(work, fixtures):
    root = project(work, fixtures, NOTES)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    # the notes cite the rule of style twice, once in a sentence and once in their table's Enforces column
    assert (root / "docs/notes.md").read_text(encoding="utf-8").count(CITED) == 2
    assert {place for check, _, place in run.data["judgments"].values() if check == HOME} == {PASSAGE}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-notes-showing-a-citation")
def test_a_citation_an_example_only_shows_and_one_of_no_file_give_no_pair(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-notes-showing-a-citation": "docs/notes.md"}))
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert [key for key, (check, _, _) in run.data["judgments"].items() if check == HOME] == []


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_working_file_a_passage_names_gives_no_pair(work, fixtures):
    root = project(work, fixtures, NOTES)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert "`.ai/follow-ups.md`" in (root / "docs/notes.md").read_text(encoding="utf-8")
    assert {unit.split(" § ")[0].split(":")[0] for check, unit, _ in run.data["judgments"].values() if check == HOME} == {STYLE, GUIDE}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups")
def test_a_share_writes_a_pairs_unit_with_the_place_it_is_read_with(work, fixtures):
    root = project(work, fixtures, NOTES)
    _, (share,) = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    assert "- %s | %s | unit: `%s` | read with: `%s`" % (named(share, CITED + " -> " + PASSAGE), HOME, CITED, PASSAGE) in (
        root / share["share"]).read_text(encoding="utf-8")


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_changed_section_is_compared_once_for_the_passages_citing_it(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    comparison = "%s | %s -> its text at the revision %s, for the passages depending on it" % (HOME, CITED, base)
    # the passage did not change, so its pair is not listed: the section's one comparison decides it
    assert run.data["comparisons"] == {comparison: [[HOME, CITED, PASSAGE]]}
    assert "%s | %s -> %s" % (HOME, CITED, PASSAGE) not in run.data["judgments"]
    share = next(s for s in shares if comparison in keys([s]))
    assert "the passages depending on it: `%s`" % PASSAGE in (root / share["share"]).read_text(encoding="utf-8")
    assert "Changed source (" in (root / share["share"]).read_text(encoding="utf-8")


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-home-satisfied-with-further-reading")
def test_a_comparisons_reader_names_the_pairs_to_judge(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    for each in shares:
        answer(root, each, fixtures["tide-answers-home-satisfied-with-further-reading"])
    assert any(check == SUMMARY and unit.startswith(STYLE) for check, unit, _ in run.data["judgments"].values())
    # the reader calls for every pair of the section, which is listed and owed
    (second,) = run.join()
    assert keys([second]) == ["%s | %s -> %s" % (HOME, CITED, PASSAGE)]
    assert "Changed source (" not in (root / second["share"]).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparisons_fingerprint_stands_whatever_its_revision_is_named(work, fixtures):
    run, comparison, renamed = compared(work, fixtures)
    assert audit_run.fingerprint(run.texts, run.held, HOME, CITED, renamed) == run.fp(comparison)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparisons_fingerprint_changes_with_the_earlier_text(work, fixtures):
    run, comparison, renamed = compared(work, fixtures)

    class OtherEarlierText:
        def __getattr__(self, name):
            return getattr(run.texts, name)

        def earlier(self, base, unit, role):
            return "another text"
    assert audit_run.fingerprint(OtherEarlierText(), run.held, HOME, CITED, renamed) != run.fp(comparison)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
def test_a_comparison_takes_the_earlier_text_as_the_revision_held_it(work, fixtures):
    run, _, renamed = compared(work, fixtures)
    assert run.texts.earlier("HEAD", CITED, audit_run.role_of(renamed)) == fixtures["tide-style"].rstrip("\n") + "\n"


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised", "tide-notes-citing-lower")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-home-satisfied-with-further-reading")
def test_an_unanswered_judgment_the_user_accepted_is_still_found_after_its_passage_moves(work, fixtures):
    root, base = changed_since_a_commit(work, fixtures, NOTES, "tide-style-revised", STYLE)
    run, shares = audit_run.start(root, REPORT, ["documentation"], base)
    for each in shares:
        answer(root, each, fixtures["tide-answers-home-satisfied-with-further-reading"])
    # the reader of the pair the comparison called for writes nothing, and the run ends with it unanswered
    (second,) = run.join()
    answer(root, second)
    assert run.join() == []
    # the notes then hold the passage two lines lower: the pair is listed where the passage now stands, by the further
    # line kept with the comparison's answer, and what the user accepted is found by its text
    (root / "docs/notes.md").write_text(fixtures["tide-notes-citing-lower"], encoding="utf-8", newline="\n")
    moved = "no good answer as the files stand: %s | %s -> docs/notes.md:5" % (HOME, CITED)

    def owed(*accepted):
        return audit_run.owed_for_change(root, root / ".ai/tmp/audit-specs", ["documentation"], base, accepted=accepted)
    assert owed() == [moved] and owed(REPORT) == []


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide-opening",
                   "tide-guide-opening-longer", "tide-notes-citing", "tide-follow-ups")
def test_a_comparison_of_a_files_opening_takes_the_earlier_opening_and_no_line_beside_it(work, fixtures):
    placed = dict(NOTES, **{"tide-guide-opening": GUIDE})
    del placed["tide-guide"]
    root, base = changed_since_a_commit(work, fixtures, placed, "tide-guide-opening-longer", GUIDE)
    run, _ = audit_run.start(root, REPORT, ["documentation"], base)
    # the notes refer to the guide whole, so its changed opening is compared for them, named by the lines it now holds
    (unit, place), = [(unit, place) for check, unit, place in run.data["judgments"].values() if check == HOME]
    assert unit == GUIDE + ":1-4" and place.startswith(audit_run.EARLIER)
    assert run.texts.earlier(base, unit, audit_run.role_of(place)) == "The guide gives the tides.\n"


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_check_reading_a_change_against_what_it_replaced_lists_that_reading_apart(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    assert sorted(run.data["judgments"]) == sorted([KEY + NEAP, replaced])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_reading_against_the_text_replaced_reads_the_unit_alone(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    role = audit_run.role_of(run.data["judgments"][replaced][2])
    assert run.texts.place(NEAP, role) == run.texts.place(NEAP, "alone") != (None, None)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-style-alone", "tide-style-method", "tide-reading-units-reading-a-change", "tide-limits", "tide-style",
                   "tide-guide", "tide-guide-neaps-changed")
def test_a_reading_against_the_text_replaced_holds_a_fingerprint_of_its_own(work, fixtures):
    run, replaced = replaced_read(work, fixtures)
    assert run.fp(KEY + NEAP) != run.fp(replaced)


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes("--join-answers", "audit-report-accounts-for-every-judgment")
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-satisfied")
def test_the_report_counts_all_three_satisfied_judgments_and_leaves_none_unanswered(work, fixtures):
    root = tides(work, fixtures)
    run = ended(root, fixtures)
    assert sorted(run.data["judgments"]) == sorted(KEY + unit for unit in (RULE, NEAP, SPRING))
    assert run.data["unanswered"] == {}
    report = (root / REPORT).read_text(encoding="utf-8")
    assert "- Judgments on the list: 3" in report.splitlines()
    assert audit_run.unanswered(root / REPORT) == 0


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-harbor-folder-index-showing-a-row")
def test_a_row_shown_in_a_fenced_block_of_an_index_is_no_row_of_it(work, fixtures):
    index = "specs/harbor/index.md"
    texts = audit_run.Texts(project(work, fixtures, dict(PAIRS, **{"tide-harbor-folder-index-showing-a-row": index})))
    assert texts.text(index + " row `posting.md`") == "| `posting.md` | Where the harbor posts its tides |"


@pytest.mark.action("--join-answers")
@pytest.mark.reports("--join-answers")
@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-pairs", "tide-limits", "tide-style", "tide-guide", "tide-notes-citing",
                   "tide-follow-ups", "tide-style-revised")
@pytest.mark.reads("audit-reader-answers.md", "tide-finding-without-further-reading")
def test_a_citation_finding_cannot_silently_close_the_source_comparison(work, fixtures):
    run, comparison, _ = compared(work, fixtures)
    share = next(s for s in run.data["shares"] if comparison in keys([s]))
    j = next(j for j, (key, _) in share["judgments"].items() if key == comparison)
    answer(run.root, share, fixtures["tide-finding-without-further-reading"].replace("JUDGMENT", j))
    run.take(share)
    assert comparison in run.owed() and not run.good(comparison)
    assert any("Use further" in reason for reason in share["refused"])


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("rule-checks.md", "coast-principles", "coast-single", "shoal-old")
@pytest.mark.parametrize("remove", [True, pytest.param(False, marks=pytest.mark.reads("rule-checks.md", "shoal-new"))])
def test_enforced_ancestor_compares_only_the_changed_check(work, fixtures, remove):
    import design_evidence
    from audit_set import CHECKS
    catalog = work / CHECKS
    catalog.parent.mkdir(parents=True, exist_ok=True)
    catalog.write_text(fixtures["coast-principles"], encoding="utf-8")
    (work / "specs/AGENTS.md").write_text(fixtures["coast-single"], encoding="utf-8")
    group = "specs/methodology/rule-checks/shoal.md"
    after = ("", set()) if remove else (fixtures["shoal-new"], {7})
    edits = {group: ((fixtures["shoal-old"], {7}), after)}
    assert design_evidence.rule_comparisons(work, edits, {"Principles held"}, False) == {
        "Rule comparison: Principles held / " + group + " § Shoal": {"before 7-7 -> after " + ("absent" if remove else "7-7")}}
