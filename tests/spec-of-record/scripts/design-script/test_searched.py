"""The checks of the design script a real search answers: the reach of retired wording, a Search run as its report is
handed back, checked and logged, and the research binding a design read against the files, each action called over a
project of fixtures the search reads as the action runs. Ranked cases supply a deterministic answer at the search interface."""
import json
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, kept, project
import design_evidence

pytestmark = [pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")]
REVIEW, RESEARCH, SELF = REPORTS + "/independent-review/1.md", REPORTS + "/handed-off-judgment/1.md", REPORTS + "/self-review/1.md"
POST_APPLY = REPORTS + "/post-apply-review/1.md"
REVIEWED = [DESIGN, "independent-review", "Model=a model", "Effort=medium", "Led To=validating"]
SELF_REVIEWED = [DESIGN, "self-review", "Model=a model", "Effort=medium"]
FERRY, LIGHTHOUSE, GOAL = "`docs/guide.md § The Ferry`", "`docs/guide.md § The Lighthouse`", "guide-says-when-the-ferry-runs"
FIXTURE_FILE, OTHER_FIXTURE_FILE = "tests/spec-of-record/fixtures/guide.md", "tests/spec-of-record/fixtures/harbor.md"
QUAY = "[north quay]  The ferry leaves from the north quay."
SEARCH_GIVES = "Search reviewer-1-winter-hours gives %s, which its Places do not cover"
HANDED = [
    pytest.param(dd.check_handed_back, "== check-handed-back ", marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report ", marks=pytest.mark.action("--take-up-report")),
]


def searched(work, fixtures, design, guide="island-guide", notes="walkers-notes", **placed):
    """-> the root of a project holding a guide, a walker's notes, its registry of skills, the design given and the
    further fixtures given at their paths."""
    return project(work, fixtures, {guide: "docs/guide.md", notes: "docs/notes.md", design: DESIGN,
                                    "project-registry-of-one-skill": "specs/methodology/skills/registered-skills.md", **placed})


@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-drafted-retiring-the-north-quay")
def test_reach_lists_each_line_holding_a_retired_phrase(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, searched(work, fixtures, "ferry-design-drafted-retiring-the-north-quay"), dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== show-retired-wording " + NAME in out and "2 lines" in out and "docs/guide.md:5  " + QUAY in out
    assert "docs/notes.md:3  (outside the steps' bound)  [north quay]  A walker's notes: the north quay is slippery after rain." in out


@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-searched.md", "ferry-design-drafted-retiring-the-north-quay", "walkers-notes-naming-the-north-wall-of-the-quay")
def test_reach_asks_for_exact_and_lists_no_line_holding_a_retired_phrase_s_words_apart(fixtures, work, monkeypatch, capsys):
    # the notes say the north wall of the quay: north and quay in one sentence with other words between them, which a
    # search by terms asked by default gives, and which the reach, asking for exact, does not
    root = searched(work, fixtures, "ferry-design-drafted-retiring-the-north-quay", notes="walkers-notes-naming-the-north-wall-of-the-quay")
    assert acted(monkeypatch, root, dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== show-retired-wording " + NAME in out and "1 line" in out and "docs/guide.md:5  " + QUAY in out and "docs/notes.md" not in out


@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-searched.md", "ferry-design-drafted-retiring-the-north-quay")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_reach_reads_the_files_before_kept_changes_alike_from_a_commit_and_from_the_copy(fixtures, work, monkeypatch, capsys, kept_by):
    root = searched(work, fixtures, "ferry-design-drafted-retiring-the-north-quay")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    # the kept change took the phrase out of the notes, and the reach still lists it, with the line as it stood
    (root / "docs/notes.md").write_text(fixtures["notes-citing-nothing"], encoding="utf-8", newline="\n")
    assert acted(monkeypatch, root, dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "2 lines" in out and "A walker's notes: the north quay is slippery after rain." in out


@pytest.mark.action("--show-retired-wording")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-drafted-retiring-the-south-quay")
def test_reach_lists_no_line_for_a_phrase_no_operative_file_holds(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, searched(work, fixtures, "ferry-design-drafted-retiring-the-south-quay"), dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "== show-retired-wording " + NAME in out and "\n0 lines" in out and "[south quay]" not in out


@pytest.mark.action("--show-retired-wording")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_reach_of_a_file_that_is_not_there_is_refused(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, searched(work, fixtures, "ferry-design-drafted"), dd.show_retired_wording, ".ai/plans/design-specs/no-such-design.md") == 2
    assert "no design document" in capsys.readouterr().err


@pytest.mark.action("--check-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay", "island-guide-naming-the-north-pier")
def test_steps_bound_holding_no_retired_phrase_passes(fixtures, work, monkeypatch, capsys):
    # a file outside the steps' bound, the walker's notes, still holds the phrase
    root = searched(work, fixtures, "ferry-design-applying-retiring-the-north-quay", "island-guide-naming-the-north-pier")
    assert acted(monkeypatch, root, dd.check_retired_wording, DESIGN) == 0
    assert "== check-retired-wording %s\n0 problems" % NAME in capsys.readouterr().out


@pytest.mark.action("--check-retired-wording")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay")
def test_steps_bound_holding_a_retired_phrase_is_reported(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, searched(work, fixtures, "ferry-design-applying-retiring-the-north-quay"), dd.check_retired_wording, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/guide.md\n  line 5 holds north quay, retired for north pier: The ferry leaves from the north quay." in out and "1 problem" in out


TIDES = "ferry-design-applying-retiring-the-north-quay-and-creating-under-the-tides"


TIDES_READS = (pytest.mark.reads("design-script-ferry.md", "island-guide"),
               pytest.mark.reads("design-script-pages.md", "walkers-notes"),
               pytest.mark.reads("design-script-searched.md", TIDES))


def creating_under_the_tides(work, fixtures):
    """-> the root of a committed project holding the design whose one step names the guide, a standing file, and the
    tides folder as created under, and a spring page the apply then creates there; the walker's notes stand outside
    both, and each of the three names the north quay."""
    root = committed(searched(work, fixtures, TIDES))
    project(work, fixtures, {"walkers-notes": "docs/tides/spring.md"})
    return root


def tides_reads(test):
    for mark in TIDES_READS:
        test = mark(test)
    return test


@tides_reads
def test_steps_places_keep_a_directory_created_under(fixtures, work):
    root = creating_under_the_tides(work, fixtures)
    assert dd.step_places((root / DESIGN).read_text(encoding="utf-8")) == {"docs/guide.md", "docs/tides/"}


@tides_reads
def test_steps_files_take_a_file_created_under_a_directory_a_step_names(fixtures, work, monkeypatch):
    monkeypatch.chdir(creating_under_the_tides(work, fixtures))
    assert dd.step_files({"docs/guide.md", "docs/tides/"}, dd.created_paths()) == ["docs/guide.md", "docs/tides/spring.md"]


@tides_reads
@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
def test_reach_marks_only_the_lines_outside_the_steps_bound(fixtures, work, monkeypatch, capsys):
    root = creating_under_the_tides(work, fixtures)
    assert acted(monkeypatch, root, dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "docs/guide.md:5  " + QUAY in out and "docs/notes.md:3  (outside the steps' bound)" in out
    assert "docs/tides/spring.md:3  " in out and "docs/tides/spring.md:3  (outside" not in out


@tides_reads
@pytest.mark.action("--check-retired-wording")
@pytest.mark.reports
def test_retired_wording_reads_the_standing_file_and_the_file_created_under_a_directory_alone(fixtures, work, monkeypatch, capsys):
    root = creating_under_the_tides(work, fixtures)
    assert acted(monkeypatch, root, dd.check_retired_wording, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/guide.md\n  line 5 holds north quay" in out and "docs/tides/spring.md\n  line 3 holds" in out
    assert "docs/notes.md" not in out and "2 problems" in out


@tides_reads
@pytest.mark.action("--check-retired-wording")
@pytest.mark.reports
def test_retired_wording_with_no_earlier_files_kept_reads_each_file_under_a_directory_a_step_names(fixtures, work, monkeypatch, capsys):
    root = searched(work, fixtures, TIDES)
    project(work, fixtures, {"walkers-notes": "docs/tides/spring.md"})
    assert dd.before(root, root / DESIGN) is None
    assert acted(monkeypatch, root, dd.check_retired_wording, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/guide.md\n  line 5 holds" in out and "docs/tides/spring.md\n  line 3 holds" in out and "docs/notes.md" not in out


@tides_reads
@pytest.mark.action("--check-changes-outside-steps")
@pytest.mark.passes
def test_changed_files_take_a_file_created_under_a_directory_a_step_names_as_the_designs(fixtures, work, monkeypatch, capsys):
    root = creating_under_the_tides(work, fixtures)
    assert acted(monkeypatch, root, dd.check_changes_outside_steps, DESIGN) == 0
    assert "== check-changes-outside-steps %s\n0 problems" % NAME in capsys.readouterr().out


@tides_reads
@pytest.mark.action("--check-scope")
@pytest.mark.passes
def test_scope_reads_a_directory_created_under_by_the_scope_naming_it(fixtures, work, monkeypatch, capsys):
    root = creating_under_the_tides(work, fixtures)
    assert acted(monkeypatch, root, dd.check_scope_of_steps, DESIGN) == 0
    assert "0 problems" in capsys.readouterr().out


def holding_fixture_files(work, fixtures, design):
    """-> the root of a project holding two fixture files, each one line naming the north quay, and the index listing
    them, beside the guide and the notes."""
    root = searched(work, fixtures, design, **{"fixture-file-of-one-line": FIXTURE_FILE, "index-listing-two-files": "tests/spec-of-record/fixtures/index.md"})
    return project(work, fixtures, {"fixture-file-of-one-line": OTHER_FIXTURE_FILE})


@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay-in-a-fixture-file", "index-listing-two-files")
def test_reach_lists_a_fixture_file_within_the_steps_bound_alone(fixtures, work, monkeypatch, capsys):
    root = holding_fixture_files(work, fixtures, "ferry-design-applying-retiring-the-north-quay-in-a-fixture-file")
    assert acted(monkeypatch, root, dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "3 lines" in out and "docs/guide.md:5  " + QUAY in out and "%s:9  %s" % (FIXTURE_FILE, QUAY) in out
    assert "docs/notes.md:3  (outside the steps' bound)" in out and OTHER_FIXTURE_FILE not in out


@pytest.mark.action("--check-retired-wording")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay-in-a-fixture-file", "index-listing-two-files")
def test_retired_wording_is_found_in_a_fixture_file_within_the_steps_bound(fixtures, work, monkeypatch, capsys):
    root = holding_fixture_files(work, fixtures, "ferry-design-applying-retiring-the-north-quay-in-a-fixture-file")
    assert acted(monkeypatch, root, dd.check_retired_wording, DESIGN) == 1
    out = capsys.readouterr().out
    assert "%s\n  line 9 holds north quay, retired for north pier: The ferry leaves from the north quay." % FIXTURE_FILE in out
    assert "docs/guide.md\n  line 5 holds north quay" in out and "2 problems" in out and OTHER_FIXTURE_FILE not in out


@pytest.mark.action("--show-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay", "index-listing-two-files")
def test_reach_lists_no_fixture_file_outside_the_steps_bound(fixtures, work, monkeypatch, capsys):
    root = holding_fixture_files(work, fixtures, "ferry-design-applying-retiring-the-north-quay")
    assert acted(monkeypatch, root, dd.show_retired_wording, DESIGN) == 0
    out = capsys.readouterr().out
    assert "2 lines" in out and "tests/spec-of-record" not in out


@pytest.mark.action("--check-retired-wording")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-retiring-the-north-quay", "index-listing-two-files")
def test_retired_wording_is_found_in_no_fixture_file_outside_the_steps_bound(fixtures, work, monkeypatch, capsys):
    root = holding_fixture_files(work, fixtures, "ferry-design-applying-retiring-the-north-quay")
    assert acted(monkeypatch, root, dd.check_retired_wording, DESIGN) == 1
    out = capsys.readouterr().out
    assert "docs/guide.md\n  line 5 holds north quay" in out and "1 problem" in out and "tests/spec-of-record" not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.passes
@pytest.mark.parametrize("action, heading", HANDED)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "review-handed-back-searching-by-terms")
def test_reviewers_search_holding_each_place_it_gives_passes(fixtures, work, monkeypatch, capsys, action, heading):
    root = searched(work, fixtures, "ferry-design-drafted", **{"review-handed-back-searching-by-terms": REVIEW})
    assert acted(monkeypatch, root, action, REVIEW) == 0
    assert heading + REVIEW + "\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.reports
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("report, guide, gives", [
    pytest.param("review-handed-back-searching-by-terms-its-places-none", "island-guide", FERRY,
        marks=[pytest.mark.reads("design-script-ferry.md", "island-guide"), pytest.mark.reads("design-script-searched.md",
        "review-handed-back-searching-by-terms-its-places-none")]),
    # the same Search as the files stand after a fix wrote the searched words in another section
    pytest.param("review-handed-back-searching-by-terms", "island-guide-its-lighthouse-beam-reaching-the-north-quay", LIGHTHOUSE,
        marks=pytest.mark.reads("design-script-searched.md", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
        "review-handed-back-searching-by-terms")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_check_handed_back_reviewers_search_giving_a_place_its_places_leave_out_is_reported(fixtures, work, monkeypatch, capsys, report, guide, gives):
    action, heading = dd.check_handed_back, "== check-handed-back "
    root = searched(work, fixtures, "ferry-design-drafted", guide, **{report: REVIEW})
    before = kept(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading + REVIEW in out and SEARCH_GIVES % gives in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.reports
@pytest.mark.action("--take-up-report")
@pytest.mark.parametrize("report, guide, gives", [
    pytest.param("review-handed-back-searching-by-terms-its-places-none", "island-guide", FERRY,
        marks=[pytest.mark.reads("design-script-ferry.md", "island-guide"), pytest.mark.reads("design-script-searched.md",
        "review-handed-back-searching-by-terms-its-places-none")]),
    # the same Search as the files stand after a fix wrote the searched words in another section
    pytest.param("review-handed-back-searching-by-terms", "island-guide-its-lighthouse-beam-reaching-the-north-quay", LIGHTHOUSE,
        marks=pytest.mark.reads("design-script-searched.md", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
        "review-handed-back-searching-by-terms")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_take_up_report_reviewers_search_giving_a_place_its_places_leave_out_is_reported(fixtures, work, monkeypatch, capsys, report, guide, gives):
    action, heading = dd.take_up_report, "== take-up-report, not taken up "
    root = searched(work, fixtures, "ferry-design-drafted", guide, **{report: REVIEW})
    before = kept(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading + REVIEW in out and SEARCH_GIVES % gives in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes("searches-cover-their-matches")
@pytest.mark.reports("--check-settled-report", "findings-settled-once")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
    "review-taken-up-searching-by-terms-its-finding-unsettled")
def test_taken_up_report_is_refused_for_the_builders_fault_alone_through_a_later_fix(fixtures, work, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
                    **{"review-taken-up-searching-by-terms-its-finding-unsettled": REVIEW})
    before = kept(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    out = capsys.readouterr().out
    # no Search of the reviewer's is run again, and the report stays with the builder
    assert "Finding reviewer-1-last-crossing-in-winter is settled by 0 Settlements, not exactly one" in out
    assert "its Places do not cover" not in out and "goes back to its cold agent" not in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "island-guide-its-lighthouse-beam-reaching-the-north-quay", "review-taken-up-searching-by-terms")
def test_taken_up_report_passes_whatever_the_files_hold_since_the_take_up(fixtures, work, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
                    **{"review-taken-up-searching-by-terms": REVIEW})
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "island-guide-its-lighthouse-beam-reaching-the-north-quay", "review-taken-up-searching-by-terms")
def test_round_entry_is_appended_whatever_the_files_hold_since_the_take_up(fixtures, work, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", "island-guide-its-lighthouse-beam-reaching-the-north-quay",
                    **{"review-taken-up-searching-by-terms": REVIEW})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, REVIEWED) == 0
    assert "- **Entry:** independent-review-1" in capsys.readouterr().out
    assert "- **Entry:** independent-review-1" in (root / DESIGN).read_text(encoding="utf-8")


@pytest.mark.action("--write-revision")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_report_separates_nested_records(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", notes="notes-citing-nothing")
    request = root / "report.json"
    parts = {"Reading": {"Reviewer Readings": [{"Name": "first"}, {"Name": "second"}]},
             "Searches": [{"Search": "first-crossing", "For": "Locate the ferry.",
                           "Goals": [GOAL], "Kind": "terms", "Query": "ferry", "Exact": "false"}]}
    assert acted(monkeypatch, root, dd.show_report_inputs, REVIEW) == 0
    revision = json.loads(capsys.readouterr().out)["revision"]
    request.write_text(json.dumps({"file": REVIEW, "revision": revision, "parts": parts}),
                       encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    report = (root / REVIEW).read_text(encoding="utf-8")
    assert "**Name:** first\n\n  - **Name:** second" in report


@pytest.mark.action("--write-revision")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_report_keeps_search_facts(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", notes="notes-citing-nothing")
    request = root / "report.json"
    parts = {"Reading": {"Reviewer Readings": [{"Name": "first"}, {"Name": "second"}]},
             "Searches": [{"Search": "first-crossing", "For": "Locate the ferry.",
                           "Goals": [GOAL], "Kind": "terms", "Query": "ferry", "Exact": "false"}]}
    assert acted(monkeypatch, root, dd.show_report_inputs, REVIEW) == 0
    revision = json.loads(capsys.readouterr().out)["revision"]
    request.write_text(json.dumps({"file": REVIEW, "revision": revision, "parts": parts}),
                       encoding="utf-8")
    assert acted(monkeypatch, root, dd.write_revision, [DESIGN, request]) == 0
    report = (root / REVIEW).read_text(encoding="utf-8")
    assert "**Exact:**" not in report and "**Snapshot:**" in report and FERRY in report


@pytest.mark.action("--show-fix-candidates")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_candidates_show_each_occurrence(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted")
    args = [DESIGN, "north quay"]
    assert acted(monkeypatch, root, dd.show_fix_candidates, args) == 0
    out = capsys.readouterr().out
    assert "docs/guide.md:5" in out and "docs/notes.md:3" in out


@pytest.mark.action("--show-fix-candidates")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_candidates_refuse_incomplete_readings(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted")
    args = [DESIGN, "north quay"]
    (root / "docs/guide.md").write_bytes(b"\xff")
    assert acted(monkeypatch, root, dd.show_fix_candidates, args) == 2
    assert "incomplete search" in capsys.readouterr().err


@pytest.mark.action("--show-proposed-reach")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_reach_reports_an_unasked_search(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted")
    request = root / "proposal.json"
    data = {"places": [FERRY], "wording": ["north quay"]}
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_proposed_reach, [DESIGN, request]) == 1
    assert ["wording or meaning unasked"] in json.loads(capsys.readouterr().out)["limits"]


@pytest.mark.action("--show-proposed-reach")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_reach_shows_assignments_and_directions(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted")
    request = root / "proposal.json"
    data = {"places": [FERRY], "wording": ["north quay"]}
    data["meaning"] = ["The ferry leaves from the north quay."]
    request.write_text(json.dumps(data), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_proposed_reach, [DESIGN, request]) == 0
    result = json.loads(capsys.readouterr().out)
    assert not result["limits"] and FERRY in result["directions"]
    assert any(r["Place"] == FERRY and GOAL in r["Goals"] for r in result["Assignments"])


@pytest.mark.action("--show-proposed-reach")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes", "notes-citing-nothing")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_proposed_reach_reads_the_files_before_kept_changes(work, fixtures, monkeypatch, capsys, kept_by):
    root = searched(work, fixtures, "ferry-design-drafted")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    # the kept change took the phrase out of the notes, and the reach still leads to them
    (root / "docs/notes.md").write_text(fixtures["notes-citing-nothing"], encoding="utf-8", newline="\n")
    request = work / "proposal.json"
    request.write_text(json.dumps({"places": [FERRY], "wording": ["north quay"], "meaning": ["The ferry leaves from the north quay."]}), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_proposed_reach, [DESIGN, request]) == 0
    result = json.loads(capsys.readouterr().out)
    assert any("docs/notes.md" in place and "wording" in why for place, why in result["directions"].items())
    assert (result["baseline"] == "the copy kept as the design first applied") == (kept_by == "copy")


@pytest.mark.action("--check-retired-wording")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_a_file_a_step_removed_is_passed_over_alike_by_a_commit_and_by_the_copy(work, fixtures, monkeypatch, kept_by):
    root = searched(work, fixtures, "ferry-design-drafted")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    monkeypatch.chdir(root)
    (root / "docs/notes.md").unlink()
    assert list(design_evidence.additional_files(root, ["docs/notes.md"])) == []


@pytest.mark.action("--show-proposed-reach")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_reach_reports_a_retired_heading(work, fixtures, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted")
    request = root / "proposal.json"
    data = {"places": [FERRY], "wording": ["north quay"]}
    data["meaning"] = ["The ferry leaves from the north quay."]
    request.write_text(json.dumps(data), encoding="utf-8")
    path = root / DESIGN
    path.write_text(path.read_text(encoding="utf-8").replace("docs/guide.md § The Ferry",
                                                           "docs/guide.md § Retired", 1), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_proposed_reach, [DESIGN, request]) == 1
    unresolved = json.loads(capsys.readouterr().out)["unresolved"]
    assert any(row[0] == DESIGN and row[2:] == ["docs/guide.md", "Retired", "missing heading"] for row in unresolved)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-searched.md", "research-handed-back-searching-both-ways")
def test_research_searching_each_goal_both_ways_is_handed_back(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = searched(work, fixtures, "ferry-design-drafted", notes="notes-citing-nothing", **{"research-handed-back-searching-both-ways": RESEARCH})
    assert acted(monkeypatch, root, dd.check_handed_back, RESEARCH) == 0
    assert "== check-handed-back %s\n0 problems" % RESEARCH in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.reports
@pytest.mark.action("--check-handed-back")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "research-handed-back-searching-both-ways")
def test_check_handed_back_research_whose_search_gives_a_place_its_places_leave_out_is_refused(fixtures, work, monkeypatch, capsys):
    action, heading = dd.check_handed_back, "== check-handed-back "
    # the walker's notes name the north quay, and the research's Search by terms records the guide alone
    root = searched(work, fixtures, "ferry-design-drafted", **{"research-handed-back-searching-both-ways": RESEARCH})
    before = kept(root)
    assert acted(monkeypatch, root, action, RESEARCH) == 1
    out = capsys.readouterr().out
    assert heading + RESEARCH in out and "Search ferry-times-by-terms gives `docs/notes.md`, which its Places do not cover" in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.reports
@pytest.mark.action("--take-up-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "research-handed-back-searching-both-ways")
def test_take_up_report_research_whose_search_gives_a_place_its_places_leave_out_is_refused(fixtures, work, monkeypatch, capsys):
    action, heading = dd.take_up_report, "== take-up-report, not taken up "
    # the walker's notes name the north quay, and the research's Search by terms records the guide alone
    root = searched(work, fixtures, "ferry-design-drafted", **{"research-handed-back-searching-both-ways": RESEARCH})
    before = kept(root)
    assert acted(monkeypatch, root, action, RESEARCH) == 1
    out = capsys.readouterr().out
    assert heading + RESEARCH in out and "Search ferry-times-by-terms gives `docs/notes.md`, which its Places do not cover" in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-searched.md", "research-handed-back-with-an-exact-term-search")
def test_research_searching_by_terms_asked_for_exact_is_refused(fixtures, work, monkeypatch, capsys):
    root = searched(work, fixtures, "ferry-design-drafted", notes="notes-citing-nothing", **{"research-handed-back-with-an-exact-term-search": RESEARCH})
    assert acted(monkeypatch, root, dd.check_handed_back, RESEARCH) == 1
    assert ("Search ferry-times-by-terms, research's, is a search by terms the canon has ask by default, and it was asked for exact"
            in capsys.readouterr().out)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "tactical-fix-with-a-default-term-search")
def test_tactical_fix_whose_search_by_terms_was_asked_by_default_is_refused(fixtures, work, monkeypatch, capsys):
    root = tactical(work, fixtures, "tactical-fix-with-a-default-term-search")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert ("Search first-crossing-named, a round's tactical fix's, is a search by terms the canon has ask for exact, and it was asked by default"
            in capsys.readouterr().out)


def researched(work, fixtures, report="research-taken-up-searching-both-ways", notes="notes-citing-nothing", **more):
    """-> the root of a project whose design's log names its research, with that research's report."""
    return searched(work, fixtures, "ferry-design-drafted-researched", notes=notes, **{report: RESEARCH, **more})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_research_naming_each_goal_both_ways_over_every_operative_file_passes(fixtures, work, monkeypatch, capsys, ferry_ranking):
    # the Search by meaning shows the guide alone, the notes nowhere in its Places, and the goal still passes: a Search
    # by meaning counts as searching only the files its places show, and the goal's Search by terms searched every file
    assert acted(monkeypatch, researched(work, fixtures), dd.check_design, DESIGN) == 0
    assert "== check-design %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "goals-searched-over-the-sweeps-bound", "research-covers-its-matches")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_first_builder_check_after_research_searching_both_ways_is_appended(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = researched(work, fixtures, **{"ferry-self-review-before-approval": SELF})
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    assert acted(monkeypatch, root, dd.log_entry, SELF_REVIEWED) == 0
    assert "- **Entry:** self-review-1" in capsys.readouterr().out
    assert "- **Entry:** self-review-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--stamp-design")
@pytest.mark.passes("--stamp-design", "goals-searched-over-the-sweeps-bound", "research-covers-its-matches")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying-edited-since-its-stamp")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_design_whose_research_searches_both_ways_is_stamped_validated(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = searched(work, fixtures, "ferry-design-applying-edited-since-its-stamp", notes="notes-citing-nothing",
                    **{"research-taken-up-searching-both-ways": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_design, DESIGN) == 0, capsys.readouterr().out
    assert "== stamp-design\n**Validated:** " in capsys.readouterr().out
    name, header, _, text = dd.read_design(root / DESIGN)
    assert dd.validation(text, header)[0] == "validated"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("report, notes, said, rule", [
    pytest.param("research-searching-both-ways-narrowed-to-the-guide", "notes-citing-nothing",
     "the Searches by terms naming the goal %s were narrowed to paths that together leave out" % GOAL,
         "goals-searched-over-the-sweeps-bound", marks=[pytest.mark.reports("--check-design", "goals-searched-over-the-sweeps-bound"),
         pytest.mark.reads("design-script-pages.md", "notes-citing-nothing"),
         pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-narrowed-to-the-guide")]),
    # the goal's Search by meaning was not asked over every operative file, so the notes were never ranked
    pytest.param("research-searching-both-ways-its-meaning-narrowed-to-the-guide", "notes-citing-nothing",
     "the Searches by meaning naming the goal %s were narrowed to paths that together leave out" % GOAL,
         "goals-searched-over-the-sweeps-bound", marks=[pytest.mark.reports("--check-design", "goals-searched-over-the-sweeps-bound"),
         pytest.mark.reads("design-script-pages.md", "notes-citing-nothing"),
         pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-its-meaning-narrowed-to-the-guide")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_research_leaving_a_place_or_a_file_out_is_reported(fixtures, work, monkeypatch, capsys, ferry_ranking, report, notes, said, rule):
    root = researched(work, fixtures, report, notes)
    before = kept(root)
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert "== check-design " + NAME in out and said in out and "[Name: %s]" % rule in out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes("--check-design", "research-covers-its-matches")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-taken-up-searching-both-ways")
def test_match_first_appearing_after_its_search_is_told_and_owes_no_reading(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = researched(work, fixtures, "research-taken-up-searching-both-ways", "walkers-notes")
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    out = capsys.readouterr().out
    assert "for the builder to judge: `docs/notes.md` now matches Search ferry-times-by-terms of %s" % RESEARCH in out


APPLICATION_FILE = "specs/application/ferry.md"
MAINLAND = "its Impact on the Application Specs names the steer research-the-mainland, which its Steering Decisions do not hold"
UNCITED = ("its Steering Decisions hold the steer research-the-island, whose Changes holds `application research`, which its "
           "Impact on the Application Specs does not name")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("design, said", [
    # a canon design whose user chose no research of the application: its bound leaves the application's file out
    pytest.param("ferry-canon-design-choosing-no-research", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-choosing-no-research")]),
    # the user's choice, named from the Impact: the bound takes the application's file in, which the research left out
    pytest.param("ferry-canon-design-researching-the-application",
                 ["the Searches by terms naming the goal %s were narrowed to paths that together leave out `%s`" % (GOAL, APPLICATION_FILE)],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-researching-the-application")]),
    # a steer named that the design does not hold chooses nothing, so the bound leaves the application's file out
    pytest.param("ferry-canon-design-citing-a-steer-not-held", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-citing-a-steer-not-held")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-narrowed-to-the-guide")
def test_canon_design_sweep_is_bounded_by_the_users_choice_to_research_the_application(fixtures, work, design, said):
    root = searched(work, fixtures, design, notes="notes-citing-nothing", **{"research-searching-both-ways-narrowed-to-the-guide": RESEARCH})
    text = (root / DESIGN).read_text(encoding="utf-8")
    found = [m for _, m in dd.goals_searched_problems(root, root / DESIGN, text, dd.log_entries(text), files=["docs/guide.md", APPLICATION_FILE])]
    assert found == said


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("design, said", [
    # the choice named from the Impact, held beside the part its research changes
    pytest.param("ferry-canon-design-researching-the-application", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-researching-the-application")]),
    # a steer named that the design does not hold is refused, as is the held steer it leaves unnamed
    pytest.param("ferry-canon-design-citing-a-steer-not-held", [UNCITED, MAINLAND], marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-citing-a-steer-not-held")]),
    # a steer recording another call named as the choice is refused
    pytest.param("ferry-canon-design-citing-a-steer-of-the-steps",
                 ["its Impact on the Application Specs names the steer research-the-island, whose Changes holds no `application research`"],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-citing-a-steer-of-the-steps")]),
    # a steer recording the choice that the Impact does not name is refused
    pytest.param("ferry-canon-design-holding-research-uncited", [UNCITED], marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-holding-research-uncited")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_application_research_is_cited_only_as_its_steer_holds_it(fixtures, work, design, said):
    text = (searched(work, fixtures, design, notes="notes-citing-nothing") / DESIGN).read_text(encoding="utf-8")
    assert dd.application_research_chosen(text)[1] == said


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("design, said", [
    # the value held beside the part its research changes
    pytest.param("ferry-canon-design-researching-the-application", [], marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-researching-the-application")]),
    # the value alone, which would rank its set below the frame
    pytest.param("ferry-canon-design-holding-research-alone",
                 ["steering decision research-the-island has a Changes holding `application research` without `the Assessed Areas`"],
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-holding-research-alone")]),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_application_research_is_held_only_beside_the_assessed_areas(fixtures, work, design, said):
    text = (searched(work, fixtures, design, notes="notes-citing-nothing") / DESIGN).read_text(encoding="utf-8")
    assert dd.check_steers(dd.section(text, "Steering Decisions"), logged={"research-the-island"}) == said


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-narrowed-to-the-guide")
def test_design_of_another_scope_is_held_to_every_operative_file(fixtures, work):
    root = researched(work, fixtures, "research-searching-both-ways-narrowed-to-the-guide", "notes-citing-nothing")
    text = (root / DESIGN).read_text(encoding="utf-8")
    found = [m for _, m in dd.goals_searched_problems(root, root / DESIGN, text, dd.log_entries(text), files=["docs/guide.md", APPLICATION_FILE])]
    assert found == ["the Searches by terms naming the goal %s were narrowed to paths that together leave out `%s`" % (GOAL, APPLICATION_FILE)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "research-handed-back-searching-by-terms-for-no-word")
def test_research_searching_by_terms_for_no_word_is_reported(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = searched(work, fixtures, "ferry-design-drafted", **{"research-handed-back-searching-by-terms-for-no-word": RESEARCH})
    assert acted(monkeypatch, root, dd.check_handed_back, RESEARCH) == 1
    assert "Search ferry-times-by-terms asks nothing: its term or passage reduces to no word" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-under-an-earlier-target-name")
def test_research_logged_under_an_earlier_target_name_is_read_as_the_canon_gives_it(fixtures, work, monkeypatch, capsys, ferry_ranking):
    # each Search names the target by its earlier name, and was narrowed to two folders that between them held every
    # operative file
    root = researched(work, fixtures, "research-searching-both-ways-under-an-earlier-target-name")
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    assert "== check-design %s\n0 problems" % NAME in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
@pytest.mark.reads("design-script-searched.md", "research-searching-both-ways-under-an-earlier-target-name")
def test_research_under_an_earlier_target_name_leaving_an_operative_file_out_is_reported(fixtures, work, monkeypatch, capsys, ferry_ranking):
    root = researched(work, fixtures, "research-searching-both-ways-under-an-earlier-target-name")
    # an operative file outside the two folders the Searches were narrowed to
    project(work, fixtures, {"notes-citing-nothing": "README.md"})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all("the Searches by %s naming the goal %s were narrowed to paths that together leave out `README.md`" % (kind, GOAL) in out for kind in ("meaning", "terms"))
    assert "2 problems" in out


def tactical(work, fixtures, report):
    """-> the root of a project holding the design drafted and a round's report settled by a tactical fix."""
    return searched(work, fixtures, "ferry-design-drafted", **{report: REVIEW})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
def test_tactical_fix_changing_each_place_its_search_of_the_design_found_passes(fixtures, work, monkeypatch, capsys):
    root = tactical(work, fixtures, "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
def test_round_entry_is_appended_where_its_tactical_fix_covers_its_search(fixtures, work, monkeypatch, capsys):
    root = tactical(work, fixtures, "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, REVIEWED) == 0
    assert "- **Entry:** independent-review-1" in capsys.readouterr().out
    assert "- **Entry:** independent-review-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", rule), pytest.mark.reads("design-script-searched.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-changing-the-step-alone", "Cause times-by-season's tactical fix leaves out `%s § Design Plan Steps [Name: section-gives-the-first-and-last-crossing]`, a place its Search found" % DESIGN, "tactical-fixes-cover-their-searches"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_fix_tactical_fix_or_its_search_leaving_out_a_place_found_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = tactical(work, fixtures, report)
    before = kept(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert said in capsys.readouterr().out and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=[pytest.mark.reports("--check-settled-report", rule), pytest.mark.reads("design-script-searched.md", report)])
    for report, said, rule in [
        ("review-taken-up-its-tactical-fix-naming-a-search-of-the-design-placing-none", "Search first-crossing-named gives `%s § Design Plan Steps [Name: section-gives-the-first-and-last-crossing]`, which its Places do not cover" % DESIGN, "searches-cover-their-matches"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_search_tactical_fix_or_its_search_leaving_out_a_place_found_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = tactical(work, fixtures, report)
    before = kept(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 1
    assert said in capsys.readouterr().out and kept(root) == before


def applied(work, fixtures, design, report):
    """-> the root of a project holding two fixture files and an applying design, its post-apply review settled by a
    tactical fix."""
    holding_fixture_files(work, fixtures, design)
    return project(work, fixtures, {report: POST_APPLY})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("design, report", [
    pytest.param(design, report, marks=pytest.mark.reads("design-script-searched.md", design, report))
    for design, report in [
        ("ferry-design-applying-to-the-guide-the-notes-and-the-fixtures", "post-apply-review-taken-up-searching-the-fixture-files-beside-changing-every-place"),
        ("ferry-design-applying-to-the-guide-and-the-notes", "post-apply-review-taken-up-searching-the-operative-files-alone"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "index-listing-two-files")
def test_tactical_fix_over_applied_work_covering_each_search_it_owes_passes(fixtures, work, monkeypatch, capsys, design, report):
    root = applied(work, fixtures, design, report)
    assert acted(monkeypatch, root, dd.check_settled_report, POST_APPLY) == 0
    assert "== check-settled-report %s\n0 problems" % POST_APPLY in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-and-the-notes", "index-listing-two-files",
                   "post-apply-review-taken-up-its-nit-handed-on-beside-a-proposed-change")
def test_post_apply_cause_of_a_nit_handed_on_holding_a_proposed_change_is_reported(fixtures, work, monkeypatch, capsys):
    root = applied(work, fixtures, "ferry-design-applying-to-the-guide-and-the-notes",
                   "post-apply-review-taken-up-its-nit-handed-on-beside-a-proposed-change")
    assert acted(monkeypatch, root, dd.check_settled_report, POST_APPLY) == 1
    out = capsys.readouterr().out
    assert "Cause times-by-season holds a Proposed Change" in out and "1 problem" in out, out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("report, said, unsaid", [
    pytest.param(report, said, unsaid, marks=pytest.mark.reads("design-script-searched.md", report))
    for report, said, unsaid in [
        ("post-apply-review-taken-up-searching-the-operative-files-alone", ["Cause times-by-season's tactical fix names Search ferry-times-by-terms of the operative files with no Search of current-fixture-files asking the same beside it, "
      "though the applied work reaches a fixture file or a directory holding one"], "\0"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-the-notes-and-the-fixtures", "index-listing-two-files")
def test_search_tactical_fix_over_applied_work_leaving_the_fixture_files_out_is_reported(fixtures, work, monkeypatch, capsys, report, said, unsaid):
    root = applied(work, fixtures, "ferry-design-applying-to-the-guide-the-notes-and-the-fixtures", report)
    assert acted(monkeypatch, root, dd.check_settled_report, POST_APPLY) == 1
    out = capsys.readouterr().out
    assert all(s in out for s in said) and unsaid not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: tactical-fixes-cover-their-searches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("report, said, unsaid", [
    pytest.param(report, said, unsaid, marks=pytest.mark.reads("design-script-searched.md", report))
    for report, said, unsaid in [
        ("post-apply-review-taken-up-searching-the-fixture-files-beside-changing-the-operative-places", ["Cause times-by-season's tactical fix leaves out `%s`, a place its Search found" % f for f in (FIXTURE_FILE, OTHER_FIXTURE_FILE)], "with no Search of current-fixture-files"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "ferry-design-applying-to-the-guide-the-notes-and-the-fixtures", "index-listing-two-files")
def test_fix_tactical_fix_over_applied_work_leaving_the_fixture_files_out_is_reported(fixtures, work, monkeypatch, capsys, report, said, unsaid):
    root = applied(work, fixtures, "ferry-design-applying-to-the-guide-the-notes-and-the-fixtures", report)
    assert acted(monkeypatch, root, dd.check_settled_report, POST_APPLY) == 1
    out = capsys.readouterr().out
    assert all(s in out for s in said) and unsaid not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
def test_builder_adds_the_searches_part_to_a_review_whose_reviewer_made_none(fixtures, work, monkeypatch, capsys):
    root = tactical(work, fixtures, "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    out = capsys.readouterr().out
    assert "== check-settled-report %s\n0 problems" % REVIEW in out and "cold agent" not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "cold-parts-kept")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
@pytest.mark.reads("design-script-searched.md", "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
def test_round_entry_accepts_the_builders_search_added_after_handback(fixtures, work, monkeypatch, capsys):
    root = tactical(work, fixtures, "review-taken-up-its-tactical-fix-changing-what-its-search-of-the-design-found")
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, REVIEWED) == 0
    assert "- **Entry:** independent-review-1" in capsys.readouterr().out
