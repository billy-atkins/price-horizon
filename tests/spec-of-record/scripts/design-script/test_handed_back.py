"""A cold agent's report as it is handed back and taken up: --check-handed-back, which holds its part to its form,
and --take-up-report, which writes a fingerprint of each part it wrote, each called over a project of fixtures."""
import re

import pytest

from design_script_set import DESIGN, REPORTS, acted, design_documents as dd, held, project

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide")]
REVIEW, RESEARCH = REPORTS + "/independent-review/1.md", REPORTS + "/handed-off-judgment/1.md"
FINDING = "reviewer-1-last-crossing-in-winter"
# each way a report out of its form is met: checked as it is handed back, or refused its take-up, writing nothing
MET = [
    pytest.param(dd.check_handed_back, "== check-handed-back " + REVIEW, marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report, not taken up " + REVIEW, marks=pytest.mark.action("--take-up-report")),
]


def handed_back(work, fixtures, report, at=REVIEW, design="ferry-design-drafted"):
    """-> the root of a project holding the guide, the design drafted and the report given where its cold agent hands
    it back."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, report: at})


def refused(work, fixtures, monkeypatch, capsys, action, heading, report, design="ferry-design-drafted", at=REVIEW):
    """-> what an action printed of a report it reports, having held that it exits 1 and writes nothing."""
    root = handed_back(work, fixtures, report, at=at, design=design)
    before = held(root)
    assert acted(monkeypatch, root, action, at) == 1
    out = capsys.readouterr().out
    assert heading in out and held(root) == before
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes("--check-handed-back", "places-in-their-form", "report-in-its-form", "report-keys-name-records",
                    "report-laid-out", "searches-cover-their-matches")
@pytest.mark.parametrize("report, at", [
    pytest.param("review-handed-back", REVIEW, marks=[pytest.mark.passes("findings-anchored-in-the-design"),
                 pytest.mark.reads("design-script-handed-back.md", "review-handed-back")]),
    pytest.param("research-handed-back", RESEARCH, marks=pytest.mark.reads("design-script-handed-back.md", "research-handed-back")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_cold_part_in_its_form_passes(fixtures, work, monkeypatch, capsys, report, at):
    root = handed_back(work, fixtures, report, at)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_handed_back, at) == 0
    assert "== check-handed-back %s\n0 problems" % at in capsys.readouterr().out
    # A fresh research search can populate its private index. All other files must be unchanged.
    after = held(root)
    if at == RESEARCH:
        after = {p: b for p, b in after.items() if not p.startswith(".ai/tmp/search-spec-of-record-scope/")}
    assert after == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
@pytest.mark.passes
@pytest.mark.parametrize("action", [pytest.param(p.values[0], marks=p.marks) for p in MET])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-its-ferry-line-wrapped")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-quoting-the-guide")
def test_words_quoted_as_their_places_hold_them_pass(fixtures, work, monkeypatch, capsys, action):
    handed_back(work, fixtures, "review-handed-back-quoting-the-guide")
    root = project(work, fixtures, {"island-guide-its-ferry-line-wrapped": "docs/guide.md"})
    assert acted(monkeypatch, root, action, REVIEW) == 0
    assert "%s\n0 problems" % REVIEW in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-quoting-words-its-place-lacks")
def test_words_quoted_that_no_place_of_theirs_holds_are_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-handed-back-quoting-words-its-place-lacks")
    said = "Finding %s quotes words that stand at none of its Places: " % FINDING
    assert said + '"The ferry leaves from the south quay."' in out and said + '"The lighthouse stands at the western point"' in out
    assert "Finding %s holds a Quoted Words item outside double quotation marks: The ferry leaves" % FINDING in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-quoting-the-guide")
@pytest.mark.parametrize("design, asked", [
    pytest.param("ferry-design-drafted-its-problem-reworded", True, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-design-drafted-its-problem-reworded")]),
    pytest.param("ferry-design-drafted-its-problem-reworded-at-a-later-version", False, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-design-drafted-its-problem-reworded-at-a-later-version")]),
])
def test_words_quoted_from_a_design_are_asked_at_the_version_the_report_read(fixtures, work, design, asked):
    root = handed_back(work, fixtures, "review-handed-back-quoting-the-guide", design=design)
    problems = dd.quoted_problems(root, fixtures[design], dd.read_report(fixtures["review-handed-back-quoting-the-guide"]))
    assert bool(problems) == asked


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-reading-a-first-version")
@pytest.mark.parametrize("design, wrong", [
    pytest.param("ferry-design-drafted-leaving-out-its-version-its-problem-reworded", True, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-designs.md", "ferry-design-drafted-leaving-out-its-version-its-problem-reworded")]),
    pytest.param("ferry-design-drafted-leaving-out-its-version", False, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-designs.md", "ferry-design-drafted-leaving-out-its-version")]),
])
def test_words_quoted_from_a_design_whose_header_leaves_out_its_first_version_are_asked(fixtures, work, design, wrong):
    root = handed_back(work, fixtures, "review-handed-back-reading-a-first-version", design=design)
    report = dd.read_report(fixtures["review-handed-back-reading-a-first-version"])
    assert bool(dd.quoted_problems(root, fixtures[design], report)) == wrong


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: quoted-words-stand-at-their-places]
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("review, said", [
    pytest.param("review-handed-back-quoting-beside-a-directory", True, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-handed-back.md", "review-handed-back-quoting-beside-a-directory")]),
    pytest.param("review-handed-back-quoting-beside-a-directory-and-its-file", False, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-handed-back.md", "review-handed-back-quoting-beside-a-directory-and-its-file")]),
])
def test_words_quoted_beside_a_directory_are_sent_to_their_file(fixtures, work, review, said):
    root = handed_back(work, fixtures, review)
    problems = [message for _, message in dd.quoted_problems(root, fixtures["ferry-design-drafted"], dd.read_report(fixtures[review]))]
    assert bool(problems) == said and all("`docs` is a directory, which holds no words, so its Places must name the file" in p for p in problems)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("review-handed-back-titled-for-another-entry", "its title's Entry is independent-review-7, not independent-review-1"),
        ("review-handed-back-titled-for-another-design", "its title's Design is another-design, not ferry-times-in-the-guide"),
        ("review-handed-back-holding-no-reading", "it holds no Reading part, which its form requires of it"),
        ("review-handed-back-its-parts-out-of-order", "the report gives its parts out of order: its form gives them as Reading, Goal Judgments, Frame Judgments, Findings, Searches"),
        ("review-handed-back-holding-a-part-of-no-form", "a part the form does not give: Afterthoughts"),
        ("review-handed-back-its-marked-finding-holding-no-decision", "Finding %s holds no Decision, which its form requires where its Verdict is a mark" % FINDING),
        ("review-handed-back-leaving-out-its-design-version", "Design Version"),
        ("review-handed-back-its-verdict-out-of-its-values", "the Verdict field holds a value its closed set does not: a worry"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_cold_part_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-holding-the-builders-part")
def test_cold_part_holding_a_part_the_builder_writes_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-handed-back-holding-the-builders-part")
    assert "[Name: cold-parts-kept]" in out and "a part its cold agent does not write, the builder's or the design script's: Settlement" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("review-handed-back-its-finding-naming-a-goal-not-held", "Finding %s's Affected Goals names guide-says-what-the-ferry-costs, which the design ferry-times-in-the-guide does not hold" % FINDING),
        ("review-handed-back-its-marked-finding-naming-nothing", "Finding %s, marked an implementation flaw, names no goal, Frame Outcome or step Objective it bears on and cites no rule it breaks" % FINDING),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_finding_anchored_in_nothing_the_design_holds_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report)
    assert "checks-report/finding.md § Finding" in out and said in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-its-reads-holding-no-citation")
def test_read_that_is_no_citation_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-handed-back-its-reads-holding-no-citation")
    assert "Collecting Reads holds an item that is no Spec of Record address of a place with its path: the guide" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back-weighing-a-section-the-guide-lacks")
def test_place_naming_a_section_no_version_holds_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "review-handed-back-weighing-a-section-the-guide-lacks")
    assert ("`docs/guide.md § The Winter Timetable` names a section that stands in no version its check could read: "
            "The Winter Timetable") in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-keys-name-records]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("review-handed-back-landing-on-a-change-not-cited", "Finding %s lands on an earlier change not named with its report: times-by-season" % FINDING),
        ("review-handed-back-citing-a-report-no-entry-names", "in a report no entry of the design's current major version names"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_key_naming_no_record_of_a_cited_report_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("review-handed-back-its-ranking-part-none", "Search reviewer-1-winter-hours's Ranking Part is none, and its Places hold 1"),
        ("review-handed-back-its-snapshot-no-code", "Search reviewer-1-winter-hours's Snapshot is yesterday, not a snapshot code"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_search_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-laid-out]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("review-handed-back-a-field-line-unbroken", "specs/methodology/modeling-constructs.md § Fields\n"),
        ("review-handed-back-no-blank-line-after-a-list", "specs/methodology/spec-style/markdown.md § Blank Lines\n"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_report_laid_out_otherwise_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


@pytest.mark.reports
@pytest.mark.action("--check-handed-back")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_check_handed_back_report_of_no_cold_agent_is_refused(fixtures, work, monkeypatch, capsys):
    at = REPORTS + "/self-review/1.md"
    root = handed_back(work, fixtures, "ferry-self-review-report", at)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_handed_back, at) == 2
    assert "takes a review's or a handed-off judgment's report at its path" in capsys.readouterr().err and held(root) == before


@pytest.mark.reports
@pytest.mark.action("--take-up-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_take_up_report_report_of_no_cold_agent_is_refused(fixtures, work, monkeypatch, capsys):
    at = REPORTS + "/self-review/1.md"
    root = handed_back(work, fixtures, "ferry-self-review-report", at)
    before = held(root)
    assert acted(monkeypatch, root, dd.take_up_report, at) == 2
    assert "takes a review's or a handed-off judgment's report at its path" in capsys.readouterr().err and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: cold-parts-kept]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("report, at, parts", [
    pytest.param(report, at, parts, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, at, parts in [
        ("review-handed-back", REVIEW, ("Title", "Reading", "Goal Judgments", "Frame Judgments", "Findings", "Searches")),
        ("research-handed-back", RESEARCH, ("Title", "Reading", "Searches", "Read Assessments")),
        ("review-handed-back-making-no-search", REVIEW, ("Title", "Reading", "Goal Judgments", "Frame Judgments", "Findings")),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_take_up_writes_each_cold_parts_fingerprint(fixtures, work, monkeypatch, capsys, report, at, parts):
    root = handed_back(work, fixtures, report, at)
    assert acted(monkeypatch, root, dd.take_up_report, at) == 0
    assert "== take-up-report %s\n0 problems" % at in capsys.readouterr().out
    now = (root / at).read_text(encoding="utf-8")
    assert now.startswith(fixtures[report].rstrip("\n") + "\n\n## Hand-back\n\n")
    marks = re.findall(r"^- ([A-Za-z -]+): [0-9a-f]{64}(, \d+ lines)?$", now.split("## Hand-back")[-1], re.M)
    # a part's fingerprint gives its count of lines where the builder may add to the part, a review's Searches
    assert tuple(m[0] for m in marks) == parts and [bool(m[1]) for m in marks] == [at == REVIEW and m[0] == "Searches" for m in marks]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.parametrize("report, design", [
    pytest.param("goals-all-met", "ferry-design-drafted", marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
        pytest.mark.reads("design-script-handed-back.md", "goals-all-met")]),
    pytest.param("goals-upheld-failure", "ferry-design-drafted", marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
        pytest.mark.reads("design-script-handed-back.md", "goals-upheld-failure")]),
    pytest.param("goals-historical-account", "ferry-design-with-replaced-goal", marks=[pytest.mark.reads("design-script-handed-back.md",
        "goals-historical-account"), pytest.mark.reads("design-script-reports.md", "ferry-design-with-replaced-goal")]),
    pytest.param("frame-upheld-failure", "ferry-design-with-exclusive-placement", marks=[
        pytest.mark.reads("design-script-handed-back.md", "frame-upheld-failure"),
        pytest.mark.reads("design-script-reports.md", "ferry-design-with-exclusive-placement")]),
    pytest.param("frame-former-outcome", "ferry-design-after-outcome-steer", marks=[
        pytest.mark.reads("design-script-handed-back.md", "frame-former-outcome"),
        pytest.mark.reads("design-script-reports.md", "ferry-design-after-outcome-steer")]),
    pytest.param("frame-only-historical", "ferry-design-after-frame-steer", marks=[
        pytest.mark.reads("design-script-handed-back.md", "frame-only-historical"),
        pytest.mark.reads("design-script-reports.md", "ferry-design-after-frame-steer")]),
    pytest.param("goals-structure", "ferry-design-with-means-for-objective", marks=[pytest.mark.reads("design-script-handed-back.md",
        "goals-structure"), pytest.mark.reads("design-script-reports.md", "ferry-design-with-means-for-objective")]),
])
def test_accounts_for_the_goals_read(fixtures, work, monkeypatch, capsys, report, design):
    root = handed_back(work, fixtures, report, design=design)
    assert acted(monkeypatch, root, dd.check_handed_back, REVIEW) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-handed-back.md", report))
    for report, said in [
        ("goals-missing", "holds no goal judgments"),
        ("goals-repeated", "repeated goal judgment"),
        ("goals-stale", "unrecognized goal or wording"),
        ("goals-misattributed", "missing goal judgment"),
        ("goals-unsubstantiated", "needs an upheld design flaw"),
        ("goals-dropped", "needs an upheld design flaw"),
        ("goals-different-goal", "needs an upheld design flaw"),
        ("goals-structure-with-answers", "belong only to a full pre-approval review"),
        ("goals-future", "future design version"),
        ("goals-unexplained-stop", "a structural stop needs a marked finding"),
        ("goals-before-agreement", "a version the log held with agreed goals"),
        ("frame-part-missing", "missing frame judgment"),
        ("frame-part-repeated", "repeated frame judgment"),
        ("frame-part-stale", "unrecognized frame part or wording"),
        ("frame-part-unsubstantiated", "needs an upheld design flaw naming this frame part"),
        ("frame-wrong-finding", "needs an upheld design flaw naming this frame part"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_incomplete_goal_evidence_is_refused(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(work, fixtures, monkeypatch, capsys, action, heading, report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-handed-back.md", "goals-all-met")
@pytest.mark.reads("design-script-reports.md", "ferry-design-with-replaced-goal")
def test_historical_review_cannot_claim_independent_comparison(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "goals-all-met", "ferry-design-with-replaced-goal")
    assert "Goal Comparison must read reviewer's account only" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, outcome", [
    pytest.param(name, outcome, marks=pytest.mark.reads("design-script-handed-back.md", name))
    for name, outcome in [
        ("frame-former-outcome-unrelated", "an-unrelated-outcome"),
        ("frame-former-outcome-current-only", "crossing-planned-from-the-guide"),
    ]
])
@pytest.mark.reads("design-script-reports.md", "ferry-design-after-outcome-steer")
def test_historical_finding_identifies_only_its_reviewed_outcome(fixtures, work, monkeypatch, capsys, action, heading, report, outcome):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, report, "ferry-design-after-outcome-steer")
    assert "Affected Frame Outcomes names " + outcome in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-reading")
def test_reading_of_a_proposal_judging_its_whole_frame_and_no_step_passes(fixtures, work, monkeypatch, capsys):
    root = handed_back(work, fixtures, "ferry-proposal-reading", design="ferry-proposal")
    assert acted(monkeypatch, root, dd.check_handed_back, REVIEW) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
@pytest.mark.reads("design-script-handed-back.md", "ferry-proposal-missing-outcome")
def test_reading_of_a_proposal_leaving_out_a_frame_part_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    out = refused(work, fixtures, monkeypatch, capsys, action, heading, "ferry-proposal-missing-outcome", "ferry-proposal")
    assert "missing frame judgment" in out
