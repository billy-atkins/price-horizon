"""A design's research, and the log's gates on a check's entry: each place read lying in an assessed area, an area
assessed again naming its cause, the goals agreed before any check, an entry standing at the version its report read,
an audit's sub-scopes, and the research binding a design read together, each action called over a project of
fixtures."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, NAME, REPORTS, SPECS_RUN, TRIAGE, acted, audit_response, committed, design_documents as dd,
                               ended_run, held, kept, project, request_audit)
from dataclasses import replace
import design_evidence
import design_documents._questions as design_questions
import design_documents._validation as design_validation
import design_evidence._citation_file as design_documents_citation_file
import design_documents._comparisons as design_documents_comparisons
import design_documents._coverage as design_documents_coverage
import design_documents._current_support as design_documents_current_support
import design_evidence._handback as design_documents_handback
import design_documents._history as design_documents_history
import design_documents._research_inputs as design_documents_research_inputs
import design_evidence._search_evidence as design_documents_search_evidence
import spec_text

RESEARCH, SECOND = REPORTS + "/handed-off-judgment/1.md", REPORTS + "/handed-off-judgment/2.md"
SELF = REPORTS + "/self-review/1.md"
JUDGMENT = [DESIGN, "handed-off-judgment", "Model=a model", "Effort=medium"]
FERRY, LIGHTHOUSE = "`docs/guide.md § The Ferry`", "`docs/guide.md § The Lighthouse`"
HANDED = [
    pytest.param(dd.check_handed_back, "== check-handed-back ", marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report, not taken up ", marks=pytest.mark.action("--take-up-report")),
]
GOAL, FARES = "guide-says-when-the-ferry-runs", "passenger-fares"
# what a design's validation reads of research whose Search holds a place no Area covers and whose goal no Search by
# terms names, each with the check reporting it
UNCOVERED = [
    pytest.param(said, rule, marks=pytest.mark.reports(rule), id=rule) for said, rule in [
        ("Search ferry-times-by-meaning of %s holds %s, which no binding research report's Read Assessment's Area covers" % (RESEARCH, LIGHTHOUSE),
         "research-covers-its-matches"),
        ("the goal %s is named by no Search by terms of the operative files naming no commit, among the research binding the design" % GOAL,
         "goals-searched-over-the-sweeps-bound"),
    ]
]


def ranked_as_recorded(monkeypatch, report):
    """Have a search by meaning give each passage the places the report's own Search of it holds, no model ranking
    them."""
    import search
    ranked = {dd.unquoted(s["Query"]): dd.place_list(s.get("Places")) for s in dd.read_report(report)["records"]["Searches"]
              if s.get("Kind") == "meaning"}

    def ranking(self, passage, narrowed, limit, start):
        return search.Result("meaning", passage, narrowed, "", "ranked", [dd.cite(p) for p in ranked[passage]])
    monkeypatch.setattr(search.Local, "meaning", ranking)


def researched(work, fixtures, design, **placed):
    """-> the root of a project holding the guide, the design given and the reports given at their paths."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, **placed})


def unchanged(root, monkeypatch, action, value, code=1):
    """Hold that an action exits as given and writes nothing."""
    before = kept(root)
    assert acted(monkeypatch, root, action, value) == code
    assert kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", HANDED)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "research-handed-back-reading-the-lighthouse")
def test_read_lying_in_no_assessed_area_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = researched(work, fixtures, "ferry-design-drafted", **{"research-handed-back-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, RESEARCH)
    out = capsys.readouterr().out
    assert heading + RESEARCH in out and "%s, a place its Reads hold, lies within no Read Assessment's Area" % LIGHTHOUSE in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "research-handed-back-reading-the-design")
def test_reads_each_in_an_assessed_area_the_design_aside_pass(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"research-handed-back-reading-the-design": RESEARCH})
    ranked_as_recorded(monkeypatch, fixtures["research-handed-back-reading-the-design"])
    assert acted(monkeypatch, root, dd.check_handed_back, RESEARCH) == 0
    assert "== check-handed-back %s\n0 problems" % RESEARCH in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-researched.md", report))
    for report, said in [
        ("research-handed-back-its-impact-none-beside-changes", "Impact is not a list holding none alone"),
        ("research-handed-back-naming-a-goal-not-held", "Goals name guide-says-what-the-ferry-costs, which is no design goal's Name"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_read_assessment_out_of_its_form_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    root = researched(work, fixtures, "ferry-design-drafted", **{report: RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert said in capsys.readouterr().out


def chosen(text):
    """-> a report assessing an area again, its cause the builder's choice where the fixture names a steer."""
    return text.replace("**Assessed Again For:** steer-1", "**Assessed Again For:** builder's choice")


def assessed_again(work, fixtures, report, design="ferry-design-agreed-researched"):
    """-> the root of a project whose design's log names its first research report, with a second handed back."""
    return researched(work, fixtures, design, **{"ferry-research-report": RESEARCH, report: SECOND})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", HANDED)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "second-research-handed-back-assessing-the-ferry-again")
def test_area_assessed_again_naming_no_cause_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = assessed_again(work, fixtures, "second-research-handed-back-assessing-the-ferry-again")
    unchanged(root, monkeypatch, action, SECOND)
    out = capsys.readouterr().out
    assert heading + SECOND in out and "[Name: area-reassessments-name-their-cause]" in out
    assert "Read Assessment %s assesses again an Area %s already assesses, and names no cause in its Assessed Again For" % (FERRY, RESEARCH) in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-researched.md", report))
    for report, said in [
        ("second-research-handed-back-assessing-the-ferry-again-for-steer-1", "names steer-1, neither `builder's choice` nor a finding named as a place"),
        ("second-research-handed-back-assessing-the-ferry-again-for-a-second-look", "names a second look, neither `builder's choice` nor a finding named as a place"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_area_assessed_again_for_what_is_no_cause_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    unchanged(assessed_again(work, fixtures, report), monkeypatch, dd.check_handed_back, SECOND)
    assert said in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.passes
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("design, report", [
    pytest.param(design, report, marks=pytest.mark.reads("design-script-researched.md", design, report))
    for design, report in [
        ("ferry-design-agreed-researched", "second-research-handed-back-assessing-the-ferry-again-for-steer-1"),
        ("ferry-design-agreed-researched", "second-research-handed-back-assessing-the-lighthouse"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_check_handed_back_area_assessed_again_for_its_cause_or_first_assessed_passes(fixtures, work, monkeypatch, capsys, design, report):
    action, heading = dd.check_handed_back, "== check-handed-back "
    root = assessed_again(work, fixtures, report, design)
    (root / SECOND).write_text(chosen(fixtures[report]), encoding="utf-8")
    ranked_as_recorded(monkeypatch, fixtures[report])
    assert acted(monkeypatch, root, action, SECOND) == 0
    assert heading + SECOND + "\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.passes
@pytest.mark.action("--take-up-report")
@pytest.mark.parametrize("design, report", [
    pytest.param(design, report, marks=pytest.mark.reads("design-script-researched.md", design, report))
    for design, report in [
        ("ferry-design-agreed-researched", "second-research-handed-back-assessing-the-ferry-again-for-steer-1"),
        ("ferry-design-agreed-researched", "second-research-handed-back-assessing-the-lighthouse"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_take_up_report_area_assessed_again_for_its_cause_or_first_assessed_passes(fixtures, work, monkeypatch, capsys, design, report):
    action, heading = dd.take_up_report, "== take-up-report "
    root = assessed_again(work, fixtures, report, design)
    (root / SECOND).write_text(chosen(fixtures[report]), encoding="utf-8")
    ranked_as_recorded(monkeypatch, fixtures[report])
    assert acted(monkeypatch, root, action, SECOND) == 0
    assert heading + SECOND + "\n0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "goals-agreed-before-checks")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-entered", "research-taken-up")
def test_checks_entry_before_the_goals_agreement_is_refused(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-entered", **{"research-taken-up": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, RESEARCH) == 0
    unchanged(root, monkeypatch, dd.log_entry, JUDGMENT)
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and "[Name: goals-agreed-before-checks]" in out
    assert "a check's entry with no goals-agreed entry before it in its major version" in out


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "goals-agreed-before-checks")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-entered", "research-taken-up")
def test_checks_entry_once_the_goals_are_agreed_is_appended(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-entered", **{"research-taken-up": RESEARCH})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "goals-agreed"]) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, RESEARCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, JUDGMENT) == 0
    assert "- **Entry:** handed-off-judgment-1" in capsys.readouterr().out
    assert "- **Entry:** handed-off-judgment-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--check-design-form")
@pytest.mark.reports("--check-design-form")
@pytest.mark.parametrize("design, said, rule", [
    pytest.param(design, said, rule, marks=[pytest.mark.reports(rule), pytest.mark.reads("design-script-researched.md", design)])
    for design, said, rule in [
        ("ferry-design-researched-before-its-goals-agreed", "log entry handed-off-judgment-1 is a check's entry with no goals-agreed entry before it in its major version", "goals-agreed-before-checks"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_agreement_check_design_form_log_holding_a_checks_entry_out_of_its_gates_is_reported(fixtures, work, monkeypatch, capsys, design, said, rule):
    action, heading = dd.check_design_form, "== check-design-form " + NAME
    unchanged(researched(work, fixtures, design), monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--check-design-form")
@pytest.mark.reports("--check-design-form")
@pytest.mark.parametrize("design, said, rule", [
    pytest.param(design, said, rule, marks=[pytest.mark.reports(rule), pytest.mark.reads("design-script-researched.md", design)])
    for design, said, rule in [
        ("ferry-design-logging-research-at-a-version-never-held", "log entry handed-off-judgment-1's Design Version is 1.4.0, a version its log never held before it", "entry-at-the-version-read"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_version_check_design_form_log_holding_a_checks_entry_out_of_its_gates_is_reported(fixtures, work, monkeypatch, capsys, design, said, rule):
    action, heading = dd.check_design_form, "== check-design-form " + NAME
    unchanged(researched(work, fixtures, design), monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.parametrize("design, said, rule", [
    pytest.param(design, said, rule, marks=[pytest.mark.reports(rule), pytest.mark.reads("design-script-researched.md", design)])
    for design, said, rule in [
        ("ferry-design-researched-before-its-goals-agreed", "log entry handed-off-judgment-1 is a check's entry with no goals-agreed entry before it in its major version", "goals-agreed-before-checks"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_agreement_check_design_log_holding_a_checks_entry_out_of_its_gates_is_reported(fixtures, work, monkeypatch, capsys, design, said, rule):
    action, heading = dd.check_design, "== check-design " + NAME
    unchanged(researched(work, fixtures, design), monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.parametrize("design, said, rule", [
    pytest.param(design, said, rule, marks=[pytest.mark.reports(rule), pytest.mark.reads("design-script-researched.md", design)])
    for design, said, rule in [
        ("ferry-design-logging-research-at-a-version-never-held", "log entry handed-off-judgment-1's Design Version is 1.4.0, a version its log never held before it", "entry-at-the-version-read"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_version_check_design_log_holding_a_checks_entry_out_of_its_gates_is_reported(fixtures, work, monkeypatch, capsys, design, said, rule):
    action, heading = dd.check_design, "== check-design " + NAME
    unchanged(researched(work, fixtures, design), monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "entry-at-the-version-read")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "research-taken-up")
def test_checks_entry_stands_at_the_version_its_report_read(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"research-taken-up": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, RESEARCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, JUDGMENT) == 0
    # an earlier version the log held, the header left at the log's
    assert "**Design Version:** 1.0.0 \\\n    **Model:**" in capsys.readouterr().out
    assert "**Version:** 1.0.1 \\" in (root / DESIGN).read_text(encoding="utf-8")
    assert dd.log_entries(spec_text.read(root / DESIGN))[-1][2]["Design Version"] == "1.0.0"
    assert "- **Entry:** handed-off-judgment-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
@pytest.mark.action("--log-entry", "--check-design-form", "--stamp-settled-report")
@pytest.mark.passes("--check-design-form", "entry-at-the-version-read")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "research-taken-up")
def test_design_form_accepts_a_check_at_its_earlier_version(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted", **{"research-taken-up": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, RESEARCH) == 0
    assert acted(monkeypatch, root, dd.log_entry, JUDGMENT) == 0
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "entry-at-the-version-read")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "research-taken-up-reading-version-1-4-0")
def test_checks_entry_whose_report_read_a_version_never_held_is_refused(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"research-taken-up-reading-version-1-4-0": RESEARCH})
    assert acted(monkeypatch, root, dd.stamp_settled_report, RESEARCH) == 0
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, dd.log_entry, JUDGMENT) == 1
    out = capsys.readouterr().out
    assert "Reading holds Design Version 1.4.0, a version the design's log never held" in out and "[Name: entry-at-the-version-read]" in out
    assert (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-its-header-at-1-2-0")
def test_header_version_other_than_its_log_gives_is_reported(fixtures, work, monkeypatch, capsys):
    unchanged(researched(work, fixtures, "ferry-design-drafted-its-header-at-1-2-0"), monkeypatch, dd.check_design_form, DESIGN)
    assert "Version is 1.2.0, where its log gives 1.0.1" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--check-design-form")
@pytest.mark.parametrize("design, code, said", [
    pytest.param(design, code, said, marks=[pytest.mark.passes if code == 0 else pytest.mark.reports, pytest.mark.reads("design-script-researched.md", design)])
    for design, code, said in [
        ("ferry-design-applying-audited-in-its-sub-scopes", 0, "0 problems"),
        ("ferry-design-applying-audited-in-the-attic", 1, "an audit-requested entry's Settled Sub-scopes names the-attic, not one of core-canon, skills, application-specs, documentation, other"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_check_design_form_audit_entry_in_a_log_naming_sub_scopes_alone(fixtures, work, monkeypatch, capsys, design, code, said):
    action, heading = dd.check_design_form, "== check-design-form " + NAME
    assert acted(monkeypatch, researched(work, fixtures, design, **{"ferry-research-report": RESEARCH}), action, DESIGN) == code
    out = capsys.readouterr().out
    assert heading in out and said in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("design, code, said", [
    pytest.param(design, code, said, marks=[pytest.mark.passes if code == 0 else pytest.mark.reports, pytest.mark.reads("design-script-researched.md", design)])
    for design, code, said in [
        ("ferry-design-applying-audited-in-its-sub-scopes", 0, "0 problems"),
        ("ferry-design-applying-audited-in-the-attic", 1, "an audit-requested entry's Settled Sub-scopes names the-attic, not one of core-canon, skills, application-specs, documentation, other"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_check_design_audit_entry_in_a_log_naming_sub_scopes_alone(fixtures, work, monkeypatch, capsys, design, code, said):
    action, heading = dd.check_design, "== check-design " + NAME
    assert acted(monkeypatch, researched(work, fixtures, design, **{"ferry-research-report": RESEARCH}), action, DESIGN) == code
    out = capsys.readouterr().out
    assert heading in out and said in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("settled, said", [
    pytest.param("the-attic", "Settled Sub-scopes names the-attic, not one of", marks=pytest.mark.reports("--log-entry", "sub-scopes-named")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_unknown_audit_request_naming_no_sub_scope_or_dropping_a_changed_one_is_refused(fixtures, work, monkeypatch, capsys, settled, said):
    root = researched(work, fixtures, "ferry-design-applying")
    unchanged(root, monkeypatch, dd.log_entry, request_audit(scope=settled))
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and said in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("settled, said", [
    pytest.param("core-canon", "the audit-requested entry's Settled Sub-scopes drop documentation, each one of the design's sub-scopes, which its audit requires", marks=pytest.mark.reports("--log-entry", "settled-sub-scopes-keep-what-changed")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_dropped_audit_request_naming_no_sub_scope_or_dropping_a_changed_one_is_refused(fixtures, work, monkeypatch, capsys, settled, said):
    root = researched(work, fixtures, "ferry-design-applying")
    unchanged(root, monkeypatch, dd.log_entry, request_audit(scope=settled))
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and said in out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_request_keeping_each_changed_sub_scope_is_appended(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, request_audit(scope="core-canon; documentation")) == 0
    assert "**Settled Sub-scopes:** core-canon; documentation" in capsys.readouterr().out
    assert "**Settled Sub-scopes:** core-canon; documentation" in (root / DESIGN).read_text(encoding="utf-8")
    assert "- **Entry:** audit-requested-1" in (root / DESIGN).read_text(encoding="utf-8")


# an audit entry names its kind, and an audit of the specs names the sub-scopes settled for it at every depth
AUDITED = request_audit()[:-1]
TARGETED_ENTRY = request_audit(kind="targeted")[:-1]


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_targeted_audit_entry_names_its_kind_and_its_settled_sub_scopes(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-applying")
    dd.keep_files(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY, dd.evidence_revision(root))
    assert acted(monkeypatch, root, dd.log_entry, TARGETED_ENTRY + ["Settled Sub-scopes=documentation"]) == 0
    out = capsys.readouterr().out
    assert "**Audit Kind:** targeted" in out and "**Settled Sub-scopes:** documentation" in out
    kind, number, fields = dd.log_entries(spec_text.read(root / DESIGN))[-1]
    assert (kind, number) == ("audit-requested", 1)
    assert fields["Audit Kind"] == "targeted" and fields["Settled Sub-scopes"] == "documentation"


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("entry", [
    pytest.param(TARGETED_ENTRY, id="targeted-naming-none"),
    pytest.param(AUDITED, id="standard-naming-none"),
    pytest.param(request_audit(kind="deep")[:-1] + ["Requested Readings=citation-support"], id="deep-naming-none"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_an_audit_of_the_specs_requested_with_no_settled_sub_scopes_is_refused_whichever_its_kind(fixtures, work, monkeypatch, capsys, entry):
    root = researched(work, fixtures, "ferry-design-applying")
    unchanged(root, monkeypatch, dd.log_entry, entry)
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and "Settled Sub-scopes" in out


def recorded_run(root, fixtures, path, recorded):
    """Place beside the report at `path` the record of a run a fixture holds."""
    ended_run(root, fixtures, path, recorded)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("audit, recorded, code, said", [
    pytest.param("specs", "ferry-run-ended-over-skills-alone", 1, "audit assignment does not match the requested scope: core-canon, documentation",
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-skills-alone")]),
    pytest.param("code", "ferry-run-ended-over-skills-alone", 1, "audit assignment does not match the requested scope: code",
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-skills-alone")]),
    pytest.param("specs", "ferry-run-ended-over-core-canon-and-documentation", 0, "**Entry:** audit-completed-1",
                 marks=[pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-core-canon-and-documentation")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
def test_hand_back_checks_the_run_against_the_requested_scope(fixtures, work, monkeypatch, capsys, audit, recorded, code, said):
    root = researched(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "user-edit", "Places=specs/index.md"]) == 0
    path = CODE_RUN if audit == "code" else SPECS_RUN
    scope = "core-canon; documentation"
    assert acted(monkeypatch, root, dd.log_entry, request_audit(audit, path, scope)) == 0
    project(work, fixtures, {"audit-run-noticing-nothing": path})
    recorded_run(root, fixtures, path, recorded)
    capsys.readouterr()
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == code
    assert said in capsys.readouterr().out
    if code:
        assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.parametrize("audit, path, recorded", [
    pytest.param("code", CODE_RUN, "ferry-run-ended-over-skills-alone",
                 marks=pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-skills-alone")),
    pytest.param("specs", SPECS_RUN, "ferry-run-ended-over-skills-alone",
                 marks=pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-skills-alone")),
])
def test_rejected_hand_back_leaves_the_request_recoverable(fixtures, work, monkeypatch, audit, path, recorded):
    root = researched(work, fixtures, "ferry-design-applying")
    scope = "core-canon; documentation"
    for entry in ([DESIGN, "user-edit", "Places=specs/index.md"], request_audit(audit, path, scope)):
        if acted(monkeypatch, root, dd.log_entry, entry):
            pytest.fail("cannot prepare the original request")
    project(work, fixtures, {"audit-run-noticing-nothing": path})
    recorded_run(root, fixtures, path, recorded)
    if not acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")):
        pytest.fail("the mismatched report was accepted")
    if acted(monkeypatch, root, dd.log_entry, audit_response("audit-failed")):
        pytest.fail("could not close the rejected hand-back")
    assert acted(monkeypatch, root, dd.log_entry, request_audit(audit, path[:-3] + "-retry.md", scope)) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-skills-alone",
                   "ferry-run-ended-over-core-canon-and-documentation")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
def test_gate_detects_scope_replaced_after_hand_back(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "user-edit", "Places=specs/index.md"]) == 0
    assert acted(monkeypatch, root, dd.log_entry, request_audit("specs", SPECS_RUN, "core-canon; documentation")) == 0
    project(work, fixtures, {"audit-run-noticing-nothing": SPECS_RUN, "audit-report-finding-nothing": TRIAGE})
    recorded_run(root, fixtures, SPECS_RUN, "ferry-run-ended-over-core-canon-and-documentation")
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    recorded_run(root, fixtures, SPECS_RUN, "ferry-run-ended-over-skills-alone")
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == 1
    assert "audit assignment does not match the requested scope: core-canon, documentation" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.parametrize("said, rule", [UNCOVERED[0]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_place_check_design_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.check_design, "== check-design " + NAME
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.parametrize("said, rule", [UNCOVERED[1]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_goal_check_design_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.check_design, "== check-design " + NAME
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--stamp-design")
@pytest.mark.reports("--stamp-design")
@pytest.mark.parametrize("said, rule", [UNCOVERED[0]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_place_stamp_design_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.stamp_design, "== stamp-design, not stamped"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--stamp-design")
@pytest.mark.reports("--stamp-design")
@pytest.mark.parametrize("said, rule", [UNCOVERED[1]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_goal_stamp_design_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.stamp_design, "== stamp-design, not stamped"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports("--check-settled-report")
@pytest.mark.parametrize("said, rule", [UNCOVERED[0]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_place_check_settled_report_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.check_settled_report, "== check-settled-report"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports("--check-settled-report")
@pytest.mark.parametrize("said, rule", [UNCOVERED[1]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_goal_check_settled_report_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.check_settled_report, "== check-settled-report"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report")
@pytest.mark.parametrize("said, rule", [UNCOVERED[0]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_place_stamp_settled_report_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report")
@pytest.mark.parametrize("said, rule", [UNCOVERED[1]])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_goal_stamp_settled_report_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, said, rule):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped"
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out and (root / DESIGN).read_bytes() == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("design", [pytest.param("ferry-design-approved-researched", marks=pytest.mark.reads("design-script-designs.md",
    "ferry-design-approved-researched")), pytest.param("ferry-design-applying-researched",
    marks=pytest.mark.reads("design-script-researched.md", "ferry-design-applying-researched")),
    pytest.param("ferry-design-complete-researched", marks=pytest.mark.reads("design-script-researched.md", "ferry-design-complete-researched"))])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
def test_research_of_a_design_past_its_approval_is_not_read_again(fixtures, work, monkeypatch, capsys, design):
    root = researched(work, fixtures, design, **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    assert acted(monkeypatch, root, dd.check_design, DESIGN) == 0
    assert "== check-design %s\n0 problems" % NAME in capsys.readouterr().out


def folded(fixtures, later):
    """-> the evidence of the guide's verdicts on its times and its fares, the later report folded over them."""
    evidence = {}
    reports = [(RESEARCH, dd.read_report(fixtures["guide-verdicts-on-times-and-fares"])), (SECOND, dd.read_report(fixtures[later]))]
    dd.fold_verdicts(dd.read_plan(fixtures["ferry-times-and-fares-drafted"]), reports, evidence)
    return evidence


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("later, verdicts", [
    pytest.param(later, verdicts, id=later, marks=pytest.mark.reads("design-script-researched.md", later))
    for later, verdicts in [
        ("later-ferry-verdict-on-times", {GOAL: ({"none"}, SECOND), FARES: ({"applies"}, RESEARCH)}),
        ("later-ferry-verdicts-on-times-and-fares", {GOAL: ({"none"}, SECOND), FARES: ({"none"}, SECOND)}),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-researched.md", "guide-verdicts-on-times-and-fares")
def test_later_verdict_replaces_the_earlier_one_on_its_own_goal_alone(fixtures, later, verdicts):
    assert dd.at_place(folded(fixtures, later), dd.place_of(FERRY)) == verdicts


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-researched.md", "guide-verdicts-on-times-and-fares", "later-ferry-verdicts-on-times-and-fares")
def test_later_verdict_on_one_section_leaves_the_rest_of_the_earlier_area_its_own(fixtures):
    assert dd.at_place(folded(fixtures, "later-ferry-verdicts-on-times-and-fares"), dd.place_of(LIGHTHOUSE)) == {
        GOAL: ({"changes"}, RESEARCH), FARES: ({"applies"}, RESEARCH)}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "ferry-and-fares-missing-verdict")
def test_missing_goal_at_hand_back(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-times-and-fares-drafted", **{"ferry-and-fares-missing-verdict": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert "lacks a verdict for passenger-fares" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "ferry-and-fares-both-verdicts")
def test_take_up_both_verdicts_can_be_retried(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-times-and-fares-drafted", **{"ferry-and-fares-both-verdicts": RESEARCH})
    ranked_as_recorded(monkeypatch, fixtures["ferry-and-fares-both-verdicts"])
    assert acted(monkeypatch, root, dd.take_up_report, RESEARCH) == 0
    unchanged(root, monkeypatch, dd.take_up_report, RESEARCH, code=0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("key,message", [
    pytest.param(key, message, marks=[pytest.mark.reports("--check-handed-back", rule),
                 pytest.mark.reads("design-script-handed-back.md", key)])
    for key, message, rule in [
        ("ferry-assessment-broader-than-assignment", "unassigned verdict", "reads-assessed"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_scope_hand_back_refuses_invalid_scope_or_replacement(fixtures, work, monkeypatch, capsys, key, message):
    root = researched(work, fixtures, "ferry-design-drafted", **{key: RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert message in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("key,message", [
    pytest.param(key, message, marks=[pytest.mark.reports("--check-handed-back", rule),
                 pytest.mark.reads("design-script-handed-back.md", key)])
    for key, message, rule in [
        ("initial-ferry-claiming-focused", "first sweep", "reads-assessed"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_sweep_hand_back_refuses_invalid_scope_or_replacement(fixtures, work, monkeypatch, capsys, key, message):
    root = researched(work, fixtures, "ferry-design-drafted", **{key: RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert message in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("key,message", [
    pytest.param(key, message, marks=[pytest.mark.reports("--check-handed-back", rule),
                 pytest.mark.reads("design-script-handed-back.md", key)])
    for key, message, rule in [
        ("first-ferry-verdict-with-cause", "first verdict cannot name", "area-reassessments-name-their-cause"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_cause_hand_back_refuses_invalid_scope_or_replacement(fixtures, work, monkeypatch, capsys, key, message):
    root = researched(work, fixtures, "ferry-design-drafted", **{key: RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert message in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "lighthouse-research-scope-absent")
def test_later_share_must_identify_its_scope(fixtures, work, monkeypatch, capsys):
    root = assessed_again(work, fixtures, "lighthouse-research-scope-absent")
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    assert "Research Scope" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("design-script-handed-back.md", key))
    for key in [
        "no-ferry-matches",
        "ferry-verdict-for-keyed-search-hit",
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
def test_search_only_hand_back(fixtures, work, monkeypatch, key):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    key: RESEARCH})
    ranked_as_recorded(monkeypatch, fixtures[key])
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("guide, status", [
    pytest.param("island-guide-with-linked-crossings", 0, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-ferry.md", "island-guide-with-linked-crossings")]),
    pytest.param("island-guide-with-backticked-crossing", 1, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-ferry.md", "island-guide-with-backticked-crossing")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "ferry-search-at-linked-crossing")
def test_check_handed_back_search_place_requires_the_linked_crossing_it_names(fixtures, work, monkeypatch, capsys, guide, status):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, guide: "docs/guide.md",
                                    "ferry-search-at-linked-crossing": RESEARCH})
    assert acted(monkeypatch, root, dd.check_handed_back, RESEARCH) == status
    out = capsys.readouterr().out
    if status:
        assert "names a part that stands in no version its check could read: Name: `docs/winter.md`" in out
    else:
        assert "0 problems" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
@pytest.mark.action("--take-up-report")
@pytest.mark.parametrize("guide, status", [
    pytest.param("island-guide-with-linked-crossings", 0, marks=[
        pytest.mark.passes, pytest.mark.reads("design-script-ferry.md", "island-guide-with-linked-crossings")]),
    pytest.param("island-guide-with-backticked-crossing", 1, marks=[
        pytest.mark.reports, pytest.mark.reads("design-script-ferry.md", "island-guide-with-backticked-crossing")]),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "ferry-search-at-linked-crossing")
def test_take_up_report_search_place_requires_the_linked_crossing_it_names(fixtures, work, monkeypatch, capsys, guide, status):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, guide: "docs/guide.md",
                                    "ferry-search-at-linked-crossing": RESEARCH})
    assert acted(monkeypatch, root, dd.take_up_report, RESEARCH) == status
    out = capsys.readouterr().out
    if status:
        assert "names a part that stands in no version its check could read: Name: `docs/winter.md`" in out
    else:
        assert "0 problems" in out


@pytest.mark.reads("design-script-ferry.md", "island-guide-with-linked-crossings")
def test_words_at_a_linked_crossing_keep_the_link_and_only_that_row(fixtures):
    guide = fixtures["island-guide-with-linked-crossings"]
    assert dd.words_at(guide, "The Ferry", "Name: `docs/winter.md`") == guide.splitlines()[7]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
@pytest.mark.reads("design-script-handed-back.md", "keyed-part-as-verdict-area")
def test_keyed_part_is_not_an_assessment_area(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    "keyed-part-as-verdict-area": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert "must be a file or section" in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Effective Impact
# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--draft-admissions")
@pytest.mark.passes
@pytest.mark.parametrize("first, second", [(["none"], ["changes"]), (["applies"], ["changes"]), (["none"], ["applies"])])
def test_admission_keeps_both_supported_contributions(first, second):
    evidence = {}
    for path, impacts in [("first", first), ("second", second)]:
        dd.combine_answer(evidence, (FERRY, "combined"), impacts, path)
    impacts, sources = evidence[FERRY, "combined"]
    assert impacts == (set(first + second) - {"none"})
    assert sources == {"first", "second"}


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_research_report_does_not_establish_drafting(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-researched": DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "drafting finished: unknown" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("operation, places, expected", [
    ("empty", [FERRY, LIGHTHOUSE], False),
    ("members", [FERRY, LIGHTHOUSE], frozenset([FERRY, LIGHTHOUSE])),
    ("rank 8", [FERRY, LIGHTHOUSE], LIGHTHOUSE),
    ("rank 1", [FERRY, LIGHTHOUSE], None),
    ("count", [FERRY, LIGHTHOUSE], 2),
    ("unknown", [FERRY, LIGHTHOUSE], None),
    ("empty", None, None),
    ("members", None, None),
    ("rank 8", None, None),
    ("count", None, None),
])
def test_replay_measures_only_the_declared_fact(operation, places, expected):
    assert dd.search_fact(operation, places, 7) == expected


def answer_problem(monkeypatch, report, frozen=False):
    """-> what checking the report's one answer gives, its area's text as the cold agent read it and the lighthouse's
    section now referring to it."""
    rep = dd.read_report(report)
    assessment = rep["records"]["Read Assessments"][0]
    area = dd.place_of(assessment["Area"])
    monkeypatch.setattr(design_documents_handback, "evidence_marks", lambda rep: {area: "same"})
    monkeypatch.setattr(design_documents_citation_file, "evidence_fingerprint", lambda *args: "same")
    monkeypatch.setattr(design_documents_search_evidence, "run_search", lambda s, ctx: ([dd.place_of(LIGHTHOUSE)], [], None, False))
    return dd.check_answer(rep, area, dd.assessment_verdicts(assessment)[0], {"root": None}, frozen=frozen)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("report, frozen", [
    pytest.param("ferry-answer-resting-on-its-text", False, id="resting-on-its-text",
                 marks=pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-its-text")),
    pytest.param("ferry-answer-resting-on-no-citer", True, id="resting-on-no-citer-its-searches-frozen",
                 marks=pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-no-citer")),
])
def test_new_citer_leaves_an_answer_not_resting_on_its_absence_or_frozen(fixtures, monkeypatch, report, frozen):
    assert answer_problem(monkeypatch, fixtures[report], frozen) is None


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-no-citer")
def test_new_citer_is_told_of_the_answer_resting_on_its_absence(fixtures, monkeypatch):
    assert answer_problem(monkeypatch, fixtures["ferry-answer-resting-on-no-citer"]) == "changed or unavailable search fact: callers empty"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-a-navigation-search")
def test_answer_resting_on_a_navigation_search_is_reported(fixtures, monkeypatch):
    assert answer_problem(monkeypatch, fixtures["ferry-answer-resting-on-a-navigation-search"]) == "no evidence search for callers"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("path, target", [
    ("docs/notes.md", dd.CURRENT_FILES),
    ("tests/spec-of-record/fixtures/guide.md", dd.CURRENT_FIXTURES),
    ("tests/spec-of-record/fixtures/index.md", dd.CURRENT_FIXTURES),
])
@pytest.mark.reports
def test_citer_lookup_uses_the_target_holding_the_changed_file(monkeypatch, path, target):
    area = dd.place_of(f"`{path}`")
    citer = dd.place_of(LIGHTHOUSE)

    def lookup(search, ctx):
        assert search == {"Kind": "citers", "Query": path, "Target": target}
        return [citer], [], None, False

    monkeypatch.setattr(design_evidence, "run_search", lookup)
    evidence = {(area, "goal"): ({"changes"}, "first")}
    assert list(dd.citer_gaps(evidence, {"design_rel": DESIGN}, lambda p: True)) == [
        f"citer {LIGHTHOUSE} of `{path}` needs coverage for goal"]


def citer_gaps_among(monkeypatch, citers, changed):
    """-> the gaps reported of the changed places, each place's citers given."""
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of(p) for p in citers["`%s`" % s["Query"]]], [], None, False))
    evidence = {(dd.place_of(place), "goal"): ({"changes"}, "first") for place in changed}
    return list(dd.citer_gaps(evidence, {"design_rel": DESIGN}, lambda path: True))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("changed", [
    pytest.param([FERRY], id="citing-one-changed-place"),
    pytest.param([FERRY, "`docs/tides.md`"], id="citing-two-changed-places"),
])
def test_uncovered_citer_is_reported_once(monkeypatch, changed):
    assert citer_gaps_among(monkeypatch, dict.fromkeys(changed, [LIGHTHOUSE]), changed) == [
        "citer %s of %s needs coverage for goal" % (LIGHTHOUSE, FERRY)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_changed_places_citing_each_other_need_no_more_coverage(monkeypatch):
    assert citer_gaps_among(monkeypatch, {FERRY: [LIGHTHOUSE], LIGHTHOUSE: [FERRY]}, [FERRY, LIGHTHOUSE]) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict")
@pytest.mark.parametrize("design, citer, expected", [
    pytest.param("ferry-canon-design-choosing-no-research", "specs/application/ferry.md", False,
                 marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-choosing-no-research")]),
    pytest.param("ferry-canon-design-choosing-no-research", "specs/methodology/ferry.md", True,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-choosing-no-research")]),
    pytest.param("ferry-canon-design-researching-the-application", "specs/application/ferry.md", True,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-researching-the-application")]),
])
def test_citer_coverage_follows_the_sweep_bound(fixtures, work, monkeypatch, design, citer, expected):
    root = researched(work, fixtures, design, **{"direct-original-ferry-verdict": RESEARCH})
    # Hold the verdict current so only the scope of its citers varies.
    monkeypatch.setattr(design_evidence, "check_answer", lambda *_: None)
    text = (root / DESIGN).read_text(encoding="utf-8")
    goal = dd.read_plan(text)["goals"][0]

    def lookup(search, ctx):
        places = [(citer, None, None)] if search["Kind"] == "citers" else [dd.place_of(FERRY)]
        return places, [], None, False

    monkeypatch.setattr(design_evidence, "run_search", lookup)
    gaps = dd.union_coverage_problems(root, root / DESIGN, text, [(dd.JUDGMENT, 1, {})],
                                      ctx={"design_rel": DESIGN, "root": root}, among=[0])
    message = f"citer `{citer}` of {FERRY} needs coverage for {goal}"
    assert gaps == ([(dd.RESEARCH_COVERS_RULE, message)] if expected else [])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_citer_search_uses_the_changed_files_scope(monkeypatch):
    searches = {}

    def search(request, ctx):
        searches[request["Query"]] = request["Target"]
        return [], [], None, False

    monkeypatch.setattr(design_evidence, "run_search", search)
    index = "tests/spec-of-record/fixtures/index.md"
    data = {(dd.place_of(place), "goal"): ({"changes"}, "first") for place in (FERRY, f"`{index}`")}
    assert not list(dd.citer_gaps(data, {"design_rel": DESIGN}, lambda path: True))
    assert searches == {FERRY.strip("`"): dd.CURRENT_FILES, index: dd.CURRENT_FIXTURES}


def replayed(work, fixtures, monkeypatch, share, result):
    """-> the problems of a design bound by one share of research, its Search run again giving the result, and what the
    builder is told."""
    root = researched(work, fixtures, "ferry-design-drafted", **{share: RESEARCH})
    monkeypatch.setattr(design_evidence, "run_search", lambda *_: result)
    shown = []
    problems = dd.union_coverage_problems(root, root / DESIGN, fixtures["ferry-design-drafted"], [(dd.JUDGMENT, 1, {})],
                                          ctx={"design_rel": DESIGN, "root": root}, among=[0], shown=shown)
    return [message for _, message in problems], shown


GIVING_NOTHING = ([], [], None, False)
GIVING_THE_FERRY = ([dd.place_of(FERRY)], [], None, False)
REFUSED = (None, None, "unavailable", True)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("share, result", [
    pytest.param("search-of-the-working-files-giving-nothing", GIVING_NOTHING, id="giving-nothing-still",
                 marks=pytest.mark.reads("design-script-researched.md", "search-of-the-working-files-giving-nothing")),
    pytest.param("navigation-of-the-working-files", GIVING_THE_FERRY, id="navigation-giving-a-place",
                 marks=pytest.mark.reads("design-script-researched.md", "navigation-of-the-working-files")),
    pytest.param("navigation-of-the-working-files", REFUSED, id="navigation-refused",
                 marks=pytest.mark.reads("design-script-researched.md", "navigation-of-the-working-files")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_share_assigned_no_place_passes_while_its_search_gives_nothing_or_navigates(fixtures, work, monkeypatch, share, result):
    assert replayed(work, fixtures, monkeypatch, share, result) == ([], [])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("result, said", [
    pytest.param(GIVING_THE_FERRY, "%s now matches Search crossing-by-terms of %s, made before it did" % (FERRY, RESEARCH), id="giving-a-place"),
    pytest.param(REFUSED, "Search crossing-by-terms of %s no longer runs as it was asked: unavailable" % RESEARCH, id="refused"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "search-of-the-working-files-giving-nothing")
def test_share_assigned_no_place_owes_nothing_once_its_search_gives_one_or_is_refused(fixtures, work, monkeypatch, result, said):
    assert replayed(work, fixtures, monkeypatch, "search-of-the-working-files-giving-nothing", result) == ([], [said])


def told_changed(work, fixtures, monkeypatch, ferry="ferry-answer-resting-on-a-rank", changed=None, ferry_search=(FERRY, LIGHTHOUSE),
             lighthouse_search=(FERRY, LIGHTHOUSE)):
    """-> the areas told as changed since two binding reports, whose answers all stand, each answer resting on a common page, where a place's text changed
    or a report's Search now gives other places."""
    root = researched(work, fixtures, "ferry-design-drafted")
    gives = {"when the ferry runs": ferry_search, "when the light is lit": lighthouse_search}
    read = [dd.place_of(p) for p in (FERRY, LIGHTHOUSE, "`docs/common.md`")]
    monkeypatch.setattr(design_documents_handback, "evidence_marks", lambda rep: dict.fromkeys(read, "as read"))
    monkeypatch.setattr(design_documents_citation_file, "evidence_fingerprint", lambda root, place, kept: "changed" if dd.cite(place) == changed else "as read")
    def lookup(s, ctx):
        return [dd.place_of(p) for p in gives[s["Query"]]], [], None, False

    monkeypatch.setattr(design_evidence, "run_search", lookup)
    monkeypatch.setattr(design_documents_search_evidence, "run_search", lookup)
    reports = [(RESEARCH, dd.read_report(fixtures[ferry])), (SECOND, dd.read_report(fixtures["lighthouse-answer-resting-on-no-search"]))]
    details = []
    dd.current_support(dd.read_plan(fixtures["ferry-design-drafted"]), reports, {"root": root}, details)
    assert [d["decision"] for d in details] == ["verified"] * 2
    return {d["area"] for d in details if d.get("since")}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("moved", [
    pytest.param({}, id="nothing"),
    pytest.param({"lighthouse_search": (LIGHTHOUSE, FERRY)}, id="the-order-of-a-search-no-answer-rests-on"),
    pytest.param({"lighthouse_search": ()}, id="a-search-giving-nothing-where-another-still-finds-the-area"),
    pytest.param({"ferry_search": (FERRY,), "lighthouse_search": ()}, id="no-search-finding-an-area-any-more"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-a-rank", "lighthouse-answer-resting-on-no-search")
def test_answers_whose_premises_stand_are_told_as_unchanged(fixtures, work, monkeypatch, moved):
    assert told_changed(work, fixtures, monkeypatch, **moved) == set()


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("moved, areas", [
    pytest.param(moved, areas, id=named, marks=pytest.mark.reads("design-script-researched.md", moved.get("ferry", "ferry-answer-resting-on-a-rank")))
    for named, moved, areas in [
        ("the-rank-an-answer-rests-on", {"ferry_search": (LIGHTHOUSE, FERRY)}, {FERRY}),
        ("one-areas-text", {"changed": LIGHTHOUSE}, {LIGHTHOUSE}),
        ("the-common-page", {"changed": "`docs/common.md`"}, {FERRY, LIGHTHOUSE}),
        ("a-page-with-no-evidence", {"ferry": "ferry-answer-resting-on-a-page-of-no-evidence"}, {FERRY}),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "lighthouse-answer-resting-on-no-search")
def test_answers_whose_premises_moved_stand_and_are_told_as_changed(fixtures, work, monkeypatch, moved, areas):
    assert told_changed(work, fixtures, monkeypatch, **moved) == areas


def framed(work, fixtures, design="ferry-design-agreed-researched", report="direct-original-ferry-verdict"):
    """-> the root of a project whose design's one research report gives the ferry a verdict for its goal, one of
    changes where no other report is given."""
    return researched(work, fixtures, design, **{report: RESEARCH})


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.passes("--write-assessed-areas")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
def test_areas_written_from_the_research_are_those_its_lineage_wants(work, fixtures, monkeypatch, capsys):
    root = framed(work, fixtures)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0
    assert "1 assessed area written" in capsys.readouterr().out
    text = design_evidence.expanded((root / DESIGN).read_text(encoding="utf-8"))
    assert ("### Assessed Areas\n\n**Records:**\n  - **Area:** %s \\\n    **Impact:**\n      - changes\n\n    **Assessments:**\n"
            "      - **Goal:** %s \\\n        **Reports:**\n          - `%s`\n\n### Approach\n" % (FERRY, GOAL, RESEARCH)) in text
    assert dd.check_form(root / DESIGN) == [] and dd.lineage_problems(root / DESIGN, text) == []


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.passes("--write-assessed-areas")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
def test_repeating_an_area_write_preserves_the_files(work, fixtures, monkeypatch, capsys):
    root = framed(work, fixtures)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0
    before = kept(root)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0 and kept(root) == before


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.reports("--write-assessed-areas")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict")
@pytest.mark.parametrize("design, code, said", [
    pytest.param(design, code, said, marks=pytest.mark.reads("design-script-researched.md", design)) for design, code, said in [
        ("ferry-design-agreed-researched-logging-no-research", 1,
         "the design's research gives no verdict, and its frame stands as it was"),
        ("ferry-design-agreed-researched-and-approved", 2, "Cannot change a frozen design"),
        ("ferry-design-agreed-researched-holding-no-assessed-areas", 2, "holds no Assessed Areas to write"),
    ]
])
def test_areas_a_design_does_not_take_are_not_written(work, fixtures, monkeypatch, capsys, design, code, said):
    root = framed(work, fixtures, design)
    unchanged(root, monkeypatch, dd.write_assessed_areas, DESIGN, code)
    assert said in capsys.readouterr().out


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Effective Impact
@pytest.mark.action("--write-assessed-areas")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.parametrize("design, report, said", [
    pytest.param(design, report, said, marks=pytest.mark.reads("design-script-researched.md", design, report))
    for design, report, said in [
        ("ferry-design-agreed-researched-declining-the-ferrys-section", "direct-original-ferry-verdict",
         "each area that would change is declined"),
        ("ferry-design-agreed-researched", "direct-original-ferry-verdict-of-no-impact",
         "no verdict of the design's research contributes"),
    ]
])
def test_area_no_verdict_keeps_is_cleared(work, fixtures, monkeypatch, capsys, design, report, said):
    root = framed(work, fixtures, design, report)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 1
    assert "0 assessed areas written: " + said in capsys.readouterr().out
    text = design_evidence.expanded((root / DESIGN).read_text(encoding="utf-8"))
    assert "### Assessed Areas\n\n%s\n\n### Approach\n" % dd.NOT_YET_STATED in text
    assert dd.lineage_problems(root / DESIGN, text) == []


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.passes("--write-assessed-areas")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched-with-prose-beside-its-areas",
    "direct-original-ferry-verdict")
def test_prose_beside_the_areas_is_kept(work, fixtures, monkeypatch):
    root = framed(work, fixtures, "ferry-design-agreed-researched-with-prose-beside-its-areas")
    for _ in range(2):
        assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0
        now = design_evidence.expanded((root / DESIGN).read_text(encoding="utf-8"))
        assert "### Assessed Areas\n\nThe lighthouse was read too.\n\n**Records:**\n  - **Area:** " in now
        assert "`%s`\n\nThe harbor was not.\n\n### Approach\n" % RESEARCH in now
        assert dd.lineage_problems(root / DESIGN, now) == []


def no_file_placed(root):
    """Leave the page the report judges out of the project."""


def file_unreadable_as_text(root):
    (root / "docs/tides.md").write_bytes(b"\xff\xfe\x00")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", HANDED)
@pytest.mark.parametrize("key, place, prepare", [
    pytest.param("folder-as-verdict-area", "`docs`", no_file_placed, id="a-folder",
                 marks=pytest.mark.reads("design-script-handed-back.md", "folder-as-verdict-area")),
    pytest.param("page-not-there-as-verdict-area", "`docs/tides.md`", no_file_placed, id="a-page-not-there",
                 marks=pytest.mark.reads("design-script-handed-back.md", "page-not-there-as-verdict-area")),
    pytest.param("page-not-there-as-verdict-area", "`docs/tides.md`", file_unreadable_as_text, id="a-file-unreadable-as-text",
                 marks=pytest.mark.reads("design-script-handed-back.md", "page-not-there-as-verdict-area")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_area_whose_text_cannot_be_held_is_refused(fixtures, work, monkeypatch, capsys, action, heading, key, place, prepare):
    root = researched(work, fixtures, "ferry-design-drafted", **{key: RESEARCH})
    prepare(root)
    unchanged(root, monkeypatch, action, RESEARCH)
    out = capsys.readouterr().out
    assert heading + RESEARCH in out
    assert "a Read Assessment Area must hold text the take-up can keep as evidence" in out and place in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.passes
@pytest.mark.action("--check-handed-back")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-its-guide-judged")
def test_check_handed_back_folder_pointed_at_is_answered_by_its_files(fixtures, work, monkeypatch, capsys):
    action, heading = dd.check_handed_back, "== check-handed-back "
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-its-guide-judged": RESEARCH})
    assert acted(monkeypatch, root, action, RESEARCH) == 0
    out = capsys.readouterr().out
    assert heading + RESEARCH + "\n0 problems" in out and "has no verdict" not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.passes
@pytest.mark.action("--take-up-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-its-guide-judged")
def test_take_up_report_folder_pointed_at_is_answered_by_its_files(fixtures, work, monkeypatch, capsys):
    action, heading = dd.take_up_report, "== take-up-report "
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-its-guide-judged": RESEARCH})
    assert acted(monkeypatch, root, action, RESEARCH) == 0
    out = capsys.readouterr().out
    assert heading + RESEARCH + "\n0 problems" in out and "has no verdict" not in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "spring-tides-page")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-its-guide-judged")
def test_file_of_a_folder_with_no_verdict_is_named(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-its-guide-judged": RESEARCH, "spring-tides-page": "docs/tides.md"})
    (root / "docs/chart.bin").write_bytes(b"\xff\xfe\x00")
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)
    out = capsys.readouterr().out
    assert "`docs/tides.md`, a file of the folder `docs` its Assignments hold, has no verdict for %s" % GOAL in out
    assert "`docs/chart.bin`, a file of the folder `docs` its Assignments hold, cannot be read as text, and is owed no verdict" in out
    assert "== check-handed-back %s\n0 problems" % RESEARCH in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-and-read-as-a-place")
def test_folder_in_the_reads_is_refused(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-and-read-as-a-place": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert "`docs`, a place its Reads hold, lies within no Read Assessment's Area" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "index-row-of-the-tides-page")
@pytest.mark.reads("design-script-handed-back.md", "index-assigned-and-judged")
def test_index_pointed_at_is_judged_as_a_file(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted", **{"index-assigned-and-judged": RESEARCH, "index-row-of-the-tides-page": "docs/index.md"})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
@pytest.mark.reads("design-script-handed-back.md", "keyed-part-assigned-its-section-judged")
def test_keyed_part_pointed_at_is_judged_by_its_section(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    "keyed-part-assigned-its-section-judged": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
@pytest.mark.reads("design-script-handed-back.md", "keyed-part-assigned-its-section-read")
def test_keyed_part_pointed_at_is_answered_by_reading_its_section(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    "keyed-part-assigned-its-section-read": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "page-not-there-assigned-and-left-unread")
def test_place_pointed_at_and_left_unread_is_told(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"page-not-there-assigned-and-left-unread": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)
    out = capsys.readouterr().out
    assert "`docs/harbor.md`, a place its Assignments hold, was not read: no text can be read there" in out and "0 problems" in out


def taken_up(root, text):
    """-> a report's text as its take-up and its stamping leave it, its Hand-back holding its cold parts' fingerprints."""
    cold, settlement = text.split("## Hand-back", 1)[0].rstrip(), text.split("## Settlement", 1)[1]
    text = cold + "\n\n" + "\n".join(dd.hand_back_part(cold, dd.JUDGMENT, root)) + "\n\n## Settlement" + settlement
    return dd.with_report_stamp(text, "2026-01-01T00:00:00Z " + dd.report_hash(root, text, []))


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-and-folder-verdicts-settled")
def test_verdict_whose_area_kept_no_evidence_is_passed_over(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted")
    monkeypatch.chdir(root)
    (root / RESEARCH).parent.mkdir(parents=True, exist_ok=True)
    (root / RESEARCH).write_text(taken_up(root, fixtures["ferry-and-folder-verdicts-settled"]), encoding="utf-8")
    kept_ = dd.kept_verdicts(dd.load_report(root / DESIGN, dd.JUDGMENT, 1))
    assert [area for area, _ in kept_] == [dd.place_of(FERRY)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports("research-covers-its-matches")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict")
def test_place_whose_only_verdict_kept_no_evidence_still_needs_one(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN})
    monkeypatch.chdir(root)
    (root / RESEARCH).parent.mkdir(parents=True, exist_ok=True)
    (root / RESEARCH).write_text(taken_up(root, fixtures["direct-original-ferry-verdict"]), encoding="utf-8")
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs/guide.md").write_text(fixtures["island-guide"], encoding="utf-8")
    monkeypatch.setattr(design_evidence, "run_search", lambda *_: GIVING_THE_FERRY)
    problems = dd.union_coverage_problems(root, root / DESIGN, fixtures["ferry-design-drafted"], [(dd.JUDGMENT, 1, {})],
                                          ctx={"design_rel": DESIGN, "root": root}, among=[0])
    assert [message for _, message in problems] == [
        "Search ferry-times-by-meaning of %s gives %s, which no binding research report's Read Assessment's Area covers for %s" % (RESEARCH, FERRY, GOAL)]


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-and-folder-verdicts-settled")
def test_researched_areas_leave_out_a_verdict_passed_over(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted")
    monkeypatch.chdir(root)
    (root / RESEARCH).parent.mkdir(parents=True, exist_ok=True)
    (root / RESEARCH).write_text(taken_up(root, fixtures["ferry-and-folder-verdicts-settled"]), encoding="utf-8")
    assert dd.researched_areas(root / DESIGN, [(dd.JUDGMENT, 1, {})], [0]) == [dd.place_of(FERRY)]


@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-a-rank")
def test_report_not_yet_taken_up_is_read_whole(fixtures):
    kept_ = dd.kept_verdicts(dd.read_report(fixtures["ferry-answer-resting-on-a-rank"]))
    assert [area for area, _ in kept_] == [dd.place_of(FERRY)]


def design_input(root, target):
    """Read the active design through a working-file search or an answer's supporting context."""
    design = root / DESIGN
    searches = [{"Target": target, "Narrowed To": DESIGN}] if target == dd.WORKING_FILES_TARGET else []
    verdict = {"Context": dd.cite((DESIGN, "Design Goals", None))}
    report = {"records": {"Searches": searches, "Read Assessments": [{"Area": FERRY, "Verdicts": [verdict]}]}}
    basis, bodies = dd.research_inputs(design, design.read_text(encoding="utf-8"), [(RESEARCH, report)], {"root": root})
    return bodies[basis["files"][target][DESIGN]]


@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_a_listed_file_that_is_no_text_is_no_input_while_changes_are_kept(fixtures, work, monkeypatch, kept_by):
    root = researched(work, fixtures, "ferry-design-agreed-researched")
    (root / "docs/pier.png").write_bytes(b"\x89PNG\xff\xfe")
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "docs/guide.md").write_text(fixtures["island-guide"] + "\nA later line.\n", encoding="utf-8", newline="\n")
    monkeypatch.chdir(root)
    text = (root / DESIGN).read_text(encoding="utf-8")
    kept_ = dd.kept_changes(root, text)
    assert kept_ == ["docs/guide.md"]
    report = {"records": {"Searches": [{"Search": "ferry", "Kind": "terms", "Query": "ferry", "Places": "none"}], "Read Assessments": []}}
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([], None, None, False))
    basis, _ = dd.research_inputs(root / DESIGN, text, [(RESEARCH, report)], {"root": root, "kept": True, "kept_paths": kept_})
    assert "docs/guide.md" in basis["files"][dd.CURRENT_FILES] and "docs/pier.png" not in basis["files"][dd.CURRENT_FILES]


@pytest.mark.action("--show-research")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
@pytest.mark.parametrize("kept_by", ["commit", "copy", "none"])
def test_a_search_of_the_committed_files_takes_its_inputs_from_a_commit_or_the_copy(fixtures, work, monkeypatch, kept_by):
    root = researched(work, fixtures, "ferry-design-agreed-researched")
    if kept_by == "commit":
        committed(root)
    elif kept_by == "copy":
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    (root / "docs/guide.md").write_text(fixtures["island-guide"] + "\nA later line.\n", encoding="utf-8", newline="\n")
    monkeypatch.chdir(root)
    text = (root / DESIGN).read_text(encoding="utf-8")
    search = {"Search": "ferry", "Kind": "terms", "Query": "ferry", "Target": dd.COMMITTED_FILES, "Places": "none"}
    report = {"records": {"Searches": [search], "Read Assessments": []}}
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([], None, None, False))
    if kept_by == "none":
        with pytest.raises(ValueError, match="no last commit and no kept copy"):
            dd.research_inputs(root / DESIGN, text, [(RESEARCH, report)], {"root": root})
        return
    basis, bodies = dd.research_inputs(root / DESIGN, text, [(RESEARCH, report)], {"root": root})
    assert bodies[basis["files"][dd.COMMITTED_FILES + "@HEAD"]["docs/guide.md"]] == fixtures["island-guide"]
    assert "A later line." in bodies[basis["files"][dd.CURRENT_FILES]["docs/guide.md"]]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research", "--write-assessed-areas")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
@pytest.mark.parametrize("target", ["support", dd.WORKING_FILES_TARGET])
@pytest.mark.parametrize("variant, changed", [
    pytest.param(key, changed, marks=pytest.mark.reads("design-script-researched.md", key))
    for key, changed in [
        ("ferry-design-agreed-researched-logging-no-research", False),
        ("ferry-design-agreed-researched-and-approved", False),
        ("ferry-design-agreed-researched-with-prose-beside-its-areas", True),
        ("ferry-design-agreed-researched-declining-the-ferrys-section", True),
        ("ferry-design-agreed-researched-and-steered", True),
    ]
])
def test_research_distinguishes_design_decisions_from_its_own_output(work, fixtures, monkeypatch, target, variant, changed):
    root = framed(work, fixtures)
    other = fixtures[variant]
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([], [], None, False))
    original = design_input(root, target)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0
    assert design_input(root, target) == original
    (root / DESIGN).write_text(other, encoding="utf-8")
    assert (design_input(root, target) != original) == changed


# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
class FerryResearch:
    """Write each cold return separately and rebuild from the protected reports between actions."""

    def __init__(self, fixtures, work, monkeypatch):
        self.fixtures = fixtures
        self.root = researched(work, fixtures, "ferry-design-drafted")
        self.design = self.root / DESIGN
        self.text = fixtures["ferry-design-drafted"]
        self.plan = dd.read_plan(self.text)
        self.reports, self.keys = [], {}
        # whether an assignment is given as the script once gave it, a change interrupting unfinished work
        self.interrupting = False
        self.folder = dd.input_folder(self.design)
        self.guide = self.root / "docs/guide.md"
        monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of(FERRY)], [], None, False))
        self.give(fixtures["ferry-original-before-take-up"])

    def view(self, approval=None, frozen=None):
        ctx = {"root": self.root, "kept": False, "approved": frozen}
        state = dd.checked_work(self.design, self.text, self.plan, self.reports, ctx,
                                frozen=frozen is not None, approval=approval)
        if self.interrupting:
            for task in state.history.open.values():
                before = state.recover(task.basis)
                if dd.prior_scope(state.basis, before) == before:
                    continue
                missing = state.missing(task.proof, state.history.answers.get(task.key()))
                state.tasks["compare-interrupted"] = {
                    "Comparison": "compare-interrupted", "Change": "change-interrupting", "Area": dd.cite(task.area), "Goal": task.goal,
                    "Source": task.source, "interrupted": task.interrupted(), "prior": task.basis, "missing": missing,
                    **({"lost": True} if missing else {})}
        return state

    def edit(self, key):
        self.guide.write_text(self.fixtures[key], encoding="utf-8")
        return self.view()

    def bind(self, key, discovery=False):
        source = self.fixtures[key]
        task = next(t for t in self.view().tasks.values() if (t["Source"] == "none") == discovery)
        row = dd.read_report(source)["records"][dd.COMPARISONS][0]
        self.keys[row["Comparison"]] = task["Comparison"]
        return source.replace(row["Source"], task["Source"]).replace(row["Change"], task["Change"])

    def give(self, source):
        for name, key in self.keys.items():
            source = source.replace(name, key)
        rep = dd.read_report(source.strip() + "\n")
        assert not rep["problems"]
        path = REPORTS + "/handed-off-judgment/%d.md" % (len(self.reports) + 1)
        state = self.view()
        seal = state.assign(path, rep)
        for body in state.blobs.values():
            dd.keep_input(self.folder, body)
        dd.keep_input(self.folder, state.basis)
        mark = dd.keep_input(self.folder, seal)
        lines = dd.hand_back_part(source, dd.JUDGMENT, self.root)
        written = source.strip() + "\n\n" + "\n".join(lines) + "\n- Research inputs = " + mark + "\n"
        saved = dd.read_report(written)
        assert not dd.cold_parts_problems(saved, dd.JUDGMENT)
        self.reports.append((path, saved))

    def interrupt(self, key):
        self.interrupting = True
        return self.edit(key)

    def start_noon(self):
        self.edit("island-guide-with-noon-crossing")
        self.give(self.bind("ferry-comparison-after-noon"))

    def partial(self):
        self.start_noon()
        self.give(self.fixtures["ferry-verdict-hour-alone"])


@pytest.fixture
def ferry_research(fixtures, work, monkeypatch):
    return FerryResearch(fixtures, work, monkeypatch)


FERRY_BASE = [pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"),
              pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")]
NOON_INPUTS = FERRY_BASE + [pytest.mark.reads("design-script-ferry.md", "island-guide-with-noon-crossing"),
                            pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-noon")]
INTERRUPTED_INPUTS = NOON_INPUTS + [
    pytest.mark.reads("design-script-ferry.md", "island-guide-with-weekday-crossing"),
    pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone"),
    pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-interruption")]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("key", [pytest.param(k, marks=FERRY_BASE + [pytest.mark.reads("design-script-ferry.md", k)])
                                 for k in ("island-guide-with-bench", "island-guide-its-ferry-line-wrapped",
                                           "island-guide-with-lighthouse-crossing")])
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-bench")
def test_comparison_keeps_original_source_and_advances_its_basis(ferry_research, key):
    state = ferry_research.edit(key)
    # the answer stands before any comparison, which is offered and never due
    assert not state.gaps and [a.path for a in state.history.effective()] == [RESEARCH]
    assert len(state.tasks) == 2 and any(x["edits"] for x in state.changes.values())
    ferry_research.give(ferry_research.bind("ferry-comparison-after-bench"))
    for _ in range(2):
        state = ferry_research.view()
        assert [a.path for a in state.history.effective()] == [RESEARCH]
        assert not state.gaps and [t["Source"] for t in state.tasks.values()] == ["none"]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(k, marks=FERRY_BASE + [pytest.mark.reads("design-script-handed-back.md", k)])
    for k in ("ferry-comparison-wrong-change", "ferry-comparison-wrong-goal",
              "ferry-comparison-wrong-source", "ferry-comparison-wrong-comparison")])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_comparison_must_match_its_inputs(ferry_research, key):
    state = ferry_research.edit("island-guide-with-bench")
    task, = [t for t in state.tasks.values() if t["Source"] != "none"]
    source = ferry_research.fixtures[key]
    row = dd.read_report(source)["records"][dd.COMPARISONS][0]
    for field in ("Comparison", "Source", "Change"):
        if not row[field].startswith("wrong-"):
            source = source.replace(row[field], task[field])
    with pytest.raises(ValueError, match="comparison|change"):
        ferry_research.give(source)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("key, missing", [
    pytest.param(k, n, marks=NOON_INPUTS + [pytest.mark.reads("design-script-researched.md", k),
                                           pytest.mark.reports if n else pytest.mark.passes])
    for k, n in [("ferry-verdict-hour-alone", ["sailing-days"]), ("ferry-verdict-after-noon", [])]])
def test_one_replacement_requires_each_question(ferry_research, key, missing):
    ferry_research.start_noon()
    ferry_research.give(ferry_research.fixtures[key])
    state = ferry_research.view()
    assert [ref.split(", ")[-1] for ref in state.readings] == missing
    assert len(list(state.history.effective())) == (0 if missing else 2)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(k, marks=NOON_INPUTS + [pytest.mark.reads("design-script-researched.md", k)])
    for k in ("ferry-verdict-hour-alone", "ferry-verdict-after-noon")])
def test_a_question_cannot_be_answered_twice(ferry_research, key):
    ferry_research.start_noon()
    ferry_research.give(ferry_research.fixtures[key])
    with pytest.raises(ValueError, match="duplicate"):
        ferry_research.give(ferry_research.fixtures[key])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("slot", [pytest.param(0, marks=INTERRUPTED_INPUTS)])
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-weekdays")
def test_interruption_logged_earlier_requires_only_the_unanswered_current_question(ferry_research, slot):
    ferry_research.partial()
    state = ferry_research.interrupt("island-guide-with-weekday-crossing")
    assert sorted(len(t["interrupted"]) for t in state.tasks.values()) == [0, 2]
    ferry_research.give(ferry_research.bind("ferry-comparison-after-interruption"))
    ferry_research.interrupting = False
    assert [ref.split(", ")[-1] for ref in ferry_research.view().readings] == ["sailing-days"]
    ferry_research.give(ferry_research.fixtures["ferry-verdict-weekdays"])
    for _ in range(2):
        state = ferry_research.view()
        answers = sorted(a.path for a in state.history.effective())
        assert not state.readings and not state.history.errors
        assert answers == [ferry_research.reports[i][slot] for i in (2, 4)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("edit", [pytest.param("island-guide-with-weekday-crossing", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-weekday-crossing")
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone", "ferry-verdict-days-alone")
def test_edit_undoes_no_research_in_hand(ferry_research, edit):
    ferry_research.partial()
    due = set(ferry_research.view().readings)
    state = ferry_research.edit(edit)
    assert set(state.readings) == due and len(due) == 1
    ferry_research.give(ferry_research.fixtures["ferry-verdict-days-alone"])
    state = ferry_research.view()
    assert not state.gaps and [a.path for a in state.history.effective()] == [p for p, _ in ferry_research.reports[-2:]]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(k, marks=INTERRUPTED_INPUTS[:-1] + [pytest.mark.reads("design-script-handed-back.md", k)])
    for k in ("ferry-interruption-wrong-earlier", "ferry-interruption-wrong-current", "ferry-interruption-wrong-retained")])
def test_interrupted_reference_needs_its_own_proof(ferry_research, key):
    ferry_research.partial()
    ferry_research.interrupt("island-guide-with-weekday-crossing")
    report = ferry_research.bind(key)
    with pytest.raises(ValueError, match="interruption|retain|current reading"):
        ferry_research.give(report)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("reverse", [pytest.param(order, marks=NOON_INPUTS) for order in (True, False)])
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone", "ferry-verdict-days-alone")
def test_split_returns_preserve_both_sources_in_either_order(ferry_research, reverse):
    ferry_research.start_noon()
    hour = ferry_research.fixtures["ferry-verdict-hour-alone"]
    days = ferry_research.fixtures["ferry-verdict-days-alone"]
    first, last = (days, hour) if reverse else (hour, days)
    ferry_research.give(first)
    assert not list(ferry_research.view().history.effective())
    ferry_research.give(last)
    evidence = {}
    ferry_research.view().combine(evidence)
    assert evidence[dd.place_of(FERRY), GOAL] == ({"changes"}, frozenset(p for p, _ in ferry_research.reports[-2:]))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("restore", [pytest.param(flag, marks=NOON_INPUTS[:-1]) for flag in (False, True)])
def test_lost_evidence_ends_no_answer_and_is_told(ferry_research, restore):
    old = dd.input_key(ferry_research.fixtures["island-guide"])
    (ferry_research.folder / (old + ".json")).unlink()
    if restore:
        dd.keep_input(ferry_research.folder, ferry_research.fixtures["island-guide"])
    state = ferry_research.edit("island-guide-with-noon-crossing")
    assert not state.gaps and [a.path for a in state.history.effective()] == [RESEARCH]
    assert [("cannot be recovered" in note, RESEARCH.split("/")[-2] in note) for note in state.notes] == ([] if restore else [(True, True)])
    # an answer whose evidence is lost is judged by the builder, and offers nothing to compare
    assert [t["Source"] != "none" for t in state.tasks.values()].count(True) == int(restore)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("result", [
    pytest.param("ferry-discovery-no-reading", marks=NOON_INPUTS[:-1] + [
        pytest.mark.reads("design-script-handed-back.md", "ferry-discovery-no-reading")]),
    pytest.param("ferry-discovery-first-hour", marks=NOON_INPUTS[:-1] + [
        pytest.mark.reads("design-script-handed-back.md", "ferry-discovery-first-hour"),
        pytest.mark.reads("design-script-researched.md", "ferry-first-hour")])])
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-bench")
def test_discovery_at_a_covered_place_does_not_displace_the_earlier_answer(ferry_research, result):
    ferry_research.edit("island-guide-with-noon-crossing")
    ferry_research.give(ferry_research.bind("ferry-comparison-after-bench"))
    ferry_research.give(ferry_research.bind(result, discovery=True))
    if result == "ferry-discovery-first-hour":
        ref, = ferry_research.view().readings
        assert ref.endswith("departure-hour")
        ferry_research.give(ferry_research.fixtures["ferry-first-hour"])
    state = ferry_research.view()
    evidence = {}
    state.combine(evidence)
    assert not state.gaps and evidence[dd.place_of(FERRY), GOAL][0] == {"changes"}
    assert len(list(state.history.effective())) == (2 if result == "ferry-discovery-first-hour" else 1)
    assert any(a.path == RESEARCH and a.area == dd.place_of(FERRY) and a.goal == GOAL
               for a in state.history.effective())


def place_original_research(ferry_research):
    root = ferry_research.root
    original = ferry_research.reports[0][1]["text"]
    original += "\n" + ferry_research.fixtures["ferry-original-settlement"]
    (root / RESEARCH).parent.mkdir(parents=True, exist_ok=True)
    (root / RESEARCH).write_text(dd.with_report_stamp(original, "2026-01-01T00:00:00Z " + dd.report_hash(root, original, [])), encoding="utf-8")
    ferry_research.design.write_text(ferry_research.fixtures["ferry-design-agreed-researched"], encoding="utf-8")
    return root


def inspect_comparison(ferry_research, monkeypatch, capsys, comparison):
    import json
    root = place_original_research(ferry_research)
    if comparison == "ferry-comparison-after-removal":
        ferry_research.guide.unlink()
        monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([], [], None, False))
    else:
        ferry_research.edit("island-guide-with-bench")
    capsys.readouterr()
    status = acted(monkeypatch, root, dd.show_research, [DESIGN, GOAL, FERRY])
    view = json.loads(capsys.readouterr().out)
    return root, status, view


def place_comparison(ferry_research, monkeypatch, capsys, comparison):
    root, status, view = inspect_comparison(ferry_research, monkeypatch, capsys, comparison)
    assert status == 0
    task, = [t for t in view["assignments"].values() if t["Source"] != "none"]
    source = ferry_research.fixtures[comparison]
    row = dd.read_report(source)["records"][dd.COMPARISONS][0]
    for field in ("Comparison", "Source", "Change"):
        source = source.replace(row[field], task[field])
    (root / SECOND).write_text(source, encoding="utf-8")
    return root


@pytest.mark.action("--show-research")
@pytest.mark.passes("--show-research")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("comparison", [
    pytest.param("ferry-comparison-after-bench", marks=pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")),
    pytest.param("ferry-comparison-after-removal")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_inspection_assigns_a_full_reading_and_offers_the_comparison(ferry_research, monkeypatch, capsys, comparison):
    _, status, view = inspect_comparison(ferry_research, monkeypatch, capsys, comparison)
    assert status == 0 and not view["gaps"]
    packet = view["handoff"]
    assert packet["Assignments"] == [{"Place": FERRY, "Goals": [GOAL]}] and not packet[dd.COMPARISONS]
    assert view["assignments"] and [a["decision"] for a in view["answers"]] == ["verified"]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--show-research", "--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("comparison", [
    pytest.param("ferry-comparison-after-bench", marks=[pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench"),
                                                       pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-bench")]),
    pytest.param("ferry-comparison-after-removal", marks=pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-removal"))])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_comparison_only_hand_back_uses_the_inspected_change(ferry_research, monkeypatch, capsys, comparison):
    root = place_comparison(ferry_research, monkeypatch, capsys, comparison)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND, 0)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--show-research", "--take-up-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.parametrize("comparison", [
    pytest.param("ferry-comparison-after-bench", marks=[pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench"),
                                                       pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-bench")]),
    pytest.param("ferry-comparison-after-removal", marks=pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-removal"))])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_comparison_take_up_protects_the_inspected_inputs(ferry_research, monkeypatch, capsys, comparison):
    root = place_comparison(ferry_research, monkeypatch, capsys, comparison)
    assert acted(monkeypatch, root, dd.take_up_report, SECOND) == 0
    report = dd.read_report((root / SECOND).read_text(encoding="utf-8"))
    folder = dd.input_folder(root / DESIGN)
    seal = dd.recovered(folder, dd.input_mark(report))
    assert seal and seal["report"] == dd.input_key(dd.cleared_report(report["text"], dd.JUDGMENT))
    basis = dd.recovered(folder, seal["basis"])
    assert basis and basis["files"]
    row, = report["records"][dd.COMPARISONS]
    issued = seal["assignments"][row["Comparison"]]
    assert (issued["Goal"], issued["Area"], issued["Source"], issued["Change"]) == (
        GOAL, FERRY, row["Source"], row["Change"])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("new_target", [pytest.param(p, marks=FERRY_BASE) for p in (LIGHTHOUSE, FERRY)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_discovery_covers_only_the_request_and_place_read(ferry_research, new_target, monkeypatch):
    state = ferry_research.edit("island-guide-with-bench")
    history = state.history
    previous = ferry_research.reports[0][1]["records"]["Searches"][0]
    basis = dd.keep_input(ferry_research.folder, state.basis)
    history.checked[GOAL, ""] = basis, dd.place_of(FERRY)
    assert state.covers_match(GOAL, dd.place_of(FERRY), previous)
    assert not state.covers_match(GOAL, dd.place_of(LIGHTHOUSE), previous)
    later = dict(previous, Query="another route")
    assert not state.covers_match(GOAL, dd.place_of(new_target), later)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("new_target", [pytest.param(p, marks=FERRY_BASE) for p in (LIGHTHOUSE, FERRY)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_discovery_does_not_cover_an_unread_citer(ferry_research, new_target, monkeypatch):
    state = ferry_research.edit("island-guide-with-bench")
    history = state.history
    previous = ferry_research.reports[0][1]["records"]["Searches"][0]
    basis = dd.keep_input(ferry_research.folder, state.basis)
    history.checked[GOAL, ""] = basis, dd.place_of(FERRY)
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of(new_target)], [], None, False))
    ctx = {"design_rel": DESIGN, "discovery_covers": state.covers_match}
    evidence = {(dd.place_of(LIGHTHOUSE if new_target == FERRY else FERRY), GOAL): ({"changes"}, RESEARCH)}
    gap, = dd.citer_gaps(evidence, ctx, lambda _: True)
    assert new_target in gap


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("renamed", [pytest.param(v, marks=FERRY_BASE) for v in ("new-goal", None)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-bench")
def test_comparison_resolves_the_goal_at_its_own_version(ferry_research, renamed):
    ferry_research.edit("island-guide-with-bench")
    ferry_research.give(ferry_research.bind("ferry-comparison-after-bench"))
    plan = dict(ferry_research.plan, goals=[GOAL] + ([renamed] if renamed else []), name_history={
        (1, "goal", "earlier"): [((1, 0, 0), GOAL), ((1, 1, 0), renamed)],
        (1, "goal", "new"): [((1, 2, 0), GOAL)]})
    history = dd.replay_research(plan, ferry_research.reports, ferry_research.folder)
    assert not history.errors
    assert [a.goal for a in history.effective()] == ([renamed] if renamed else [])
    assert all(a.comparison and a.verdict["Goal"] == GOAL for a in history.effective())


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("current", [pytest.param("combined", marks=FERRY_BASE)])
def test_two_links_carry_both_unfinished_discoveries(ferry_research, current, monkeypatch):
    plan = dict(ferry_research.plan, goals=[current])
    earlier = dd.ResearchHistory(ferry_research.plan)
    area = dd.place_of(FERRY)
    links = []
    for old in (GOAL, FARES):
        links.append({"Original Goal": old, "Goal": current, "Earlier Major": "1"})
        earlier.begin_discovery(old, old, area)
        questions = {ref: {"Place": FERRY, "Claim": ref} for ref in ("returned-" + old, "due-" + old)}
        answer = dd.ResearchAnswer(area, old, RESEARCH, ferry_research.reports[0][1], {"Goal": old}, old)
        earlier.finish(dd.ReadingDue("none", old, area, old, old, questions, {"returned-" + old: answer}, (old,)))
    monkeypatch.setattr(design_documents_comparisons, "linked_reports", lambda d, t: (links, {"1": {}}))
    monkeypatch.setattr(design_documents_history, "replay_research", lambda p, r, f, history=None: history or earlier)
    linked = dd.research_history(ferry_research.design, ferry_research.text, plan, [])
    assert len(linked.discovery) == len(linked.open) == 2
    assert {ref for t in linked.open.values() for ref in t.interrupted()} == {"due-" + GOAL, "due-" + FARES}
    assert {a.goal for a in linked.effective()} == {current}
    assert {t.goal for t in linked.open.values()} == {current}
    assert {t.goal for t in earlier.open.values()} == {GOAL, FARES}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("other", [pytest.param("docs/another.md", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-noon-crossing")
def test_only_the_answer_whose_evidence_is_lost_is_told(ferry_research, other):
    state = ferry_research.view()
    answer, = state.history.effective()
    guide = state.basis["files"][dd.CURRENT_FILES]["docs/guide.md"]
    state.basis["files"][dd.CURRENT_FILES][other] = dd.input_key(ferry_research.fixtures["island-guide-with-noon-crossing"])
    before = dd.keep_input(ferry_research.folder, state.basis)
    answer.basis, answer.proof = before, (before,)
    second = replace(answer, area=(other, None, None))
    state.history.answers[second.identity()] = second
    state.history.discovery[GOAL, ""] = before, answer.area, (before,)
    state.basis["files"][dd.CURRENT_FILES][other] = guide
    now = dd.ResearchWork(ferry_research.design, state.history, state.basis, state.blobs, {})
    note, = now.notes
    assert second.source() in note and not now.gaps
    assert answer.source() in {t["Source"] for t in now.tasks.values()}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("edit", [pytest.param("island-guide-with-hour-alone", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-hour-alone")
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone")
@pytest.mark.reads("design-script-handed-back.md", "ferry-interruption-after-loss")
def test_loss_retires_one_interrupted_claim_and_requires_the_other_afresh(ferry_research, edit):
    ferry_research.partial()
    original = dd.input_key(ferry_research.fixtures["island-guide"])
    (ferry_research.folder / (original + ".json")).unlink()
    ferry_research.interrupt(edit)
    ferry_research.give(ferry_research.bind("ferry-interruption-after-loss"))
    ferry_research.interrupting = False
    (loss, due), = ferry_research.view().readings.items()
    assert loss.startswith("loss-") and due["Cause"] == loss and due["Question"] == "departure-hour"


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("edit", [pytest.param("island-guide-with-hour-alone", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-hour-alone")
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone", "ferry-verdict-after-loss")
@pytest.mark.reads("design-script-handed-back.md", "ferry-interruption-after-loss")
def test_replacement_after_loss_becomes_effective(ferry_research, edit):
    ferry_research.partial()
    original = dd.input_key(ferry_research.fixtures["island-guide"])
    (ferry_research.folder / (original + ".json")).unlink()
    ferry_research.interrupt(edit)
    ferry_research.give(ferry_research.bind("ferry-interruption-after-loss"))
    ferry_research.interrupting = False
    (loss, due), = ferry_research.view().readings.items()
    ferry_research.give(ferry_research.fixtures["ferry-verdict-after-loss"].replace("loss-hour-key", loss))
    current = ferry_research.view()
    assert not current.readings and not current.history.errors
    assert [a.path for a in current.history.effective()] == [ferry_research.reports[-1][0]]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.reports
@pytest.mark.parametrize("edit", [pytest.param("island-guide-with-hour-alone", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-hour-alone")
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone")
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-interruption")
def test_verified_loss_forbids_retaining_an_unsupported_return(ferry_research, edit):
    ferry_research.partial()
    original = dd.input_key(ferry_research.fixtures["island-guide"])
    (ferry_research.folder / (original + ".json")).unlink()
    ferry_research.interrupt(edit)
    with pytest.raises(ValueError, match="retain"):
        ferry_research.give(ferry_research.bind("ferry-comparison-after-interruption"))


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("edit", [pytest.param("island-guide-with-bench", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
@pytest.mark.reads("design-script-researched.md", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_applying_inspection_keeps_approval_and_exposes_the_live_assignment(ferry_research, edit, monkeypatch, capsys):
    import json
    root = place_original_research(ferry_research)
    saved = {}
    assert not ferry_research.view(approval=saved).gaps
    ferry_research.text = ferry_research.design.read_text(encoding="utf-8")
    design, fields, rest, text = dd.read_design(ferry_research.design)
    applying = list(dict(fields, Status="applying").items())
    monkeypatch.setattr(design_evidence, "read_design", lambda p: (design, applying, rest, text))
    monkeypatch.setattr(design_evidence, "validation", lambda *args: ("validated", None))
    monkeypatch.setattr(design_documents_current_support, "approval_routes", lambda d, t: saved)
    now = ferry_research.edit(edit)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.show_research, [DESIGN, GOAL, FERRY]) == 0
    view = json.loads(capsys.readouterr().out)
    assert view["frozen"] and not view["assignments"] and not view["gaps"]
    assert not view["live"]["frozen"] and view["live"]["assignments"] == now.tasks
    assert now.tasks and not view["live"]["gaps"]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("other", [pytest.param(FARES, marks=FERRY_BASE)])
def test_a_direct_key_for_a_shared_source_cannot_replace_the_other_goal(ferry_research, other):
    state = ferry_research.view()
    first, = state.history.effective()
    second = replace(first, goal=other)
    state.history.answers[second.identity()] = second
    task = {"Source": first.source(), "Goal": first.goal, "interrupted": {},
            "direct": {"loss-one": {"Place": FERRY}}}
    returned = replace(second, verdict=dict(second.verdict, Goal=other), path=SECOND)
    with pytest.raises(ValueError, match="wrong goal"):
        state.history.direct(returned, "loss-one", task)
    assert not state.history.open and list(state.history.effective()) == [first, second]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.reports
@pytest.mark.parametrize("context", [pytest.param("docs/other.md", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone")
def test_a_partial_answer_losing_its_own_context_still_counts(ferry_research, context):
    ferry_research.partial()
    state = ferry_research.view()
    task, = state.history.open.values()
    part, = task.answers.values()
    saved = dict(state.basis, files={"support": {context: dd.input_key("missing")}})
    part.proof = (*part.proof, dd.keep_input(ferry_research.folder, saved))
    part.verdict = dict(part.verdict, Context=dd.cite((context, None, None)))
    work = dd.ResearchWork(ferry_research.design, state.history, state.basis, state.blobs, {})
    assert set(work.readings) == task.missing() and len(work.readings) == 1


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("second", [pytest.param("second-key", marks=FERRY_BASE)])
def test_two_names_for_one_request_preserve_its_count(ferry_research, second):
    state = ferry_research.view()
    answer, = state.history.effective()
    search, = answer.rep["records"]["Searches"]
    answer.rep["records"]["Searches"].append(dict(search, Search=second))
    answer.verdict = dict(answer.verdict, **{"Search Evidence": search["Search"] + " count"})
    key = dd.input_key(dd.research_request(search))
    before = {"searches": {key: {"places": [FERRY]}}}
    after = {"searches": {key: {"places": [LIGHTHOUSE]}}}
    assert dd.only_route_changed(answer, before, after)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--show-research", "--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("comparison", [pytest.param("ferry-comparison-full-assignment", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-full-assignment")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
@pytest.mark.reads("design-script-researched.md", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_a_comparison_cannot_discharge_a_full_reading(ferry_research, monkeypatch, capsys, comparison):
    root = place_comparison(ferry_research, monkeypatch, capsys, comparison)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    assert "lacks a verdict for " + GOAL in capsys.readouterr().out


@pytest.mark.action("--show-research", "--check-handed-back")
@pytest.mark.passes
@pytest.mark.parametrize("comparison", [pytest.param("ferry-comparison-after-removal", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-handed-back.md", "ferry-comparison-after-removal")
@pytest.mark.reads("design-script-researched.md", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_retiring_the_last_answer_reports_its_lost_impact(ferry_research, monkeypatch, capsys, comparison):
    root = place_comparison(ferry_research, monkeypatch, capsys, comparison)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND, 0)
    out = capsys.readouterr().out
    assert RESEARCH in out and "no contribution" in out and FERRY + " loses changes" in out


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.reports("--write-assessed-areas")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_retirement_without_a_gap_clears_the_last_area(work, monkeypatch, fixtures):
    design = work / DESIGN
    design.parent.mkdir(parents=True, exist_ok=True)
    design.write_text(fixtures["ferry-design-agreed-researched"], encoding="utf-8")
    monkeypatch.setattr(design_evidence, "research_reports", lambda *args: [(RESEARCH, {})])
    monkeypatch.setattr(design_documents_coverage, "admitted_research", lambda *args: ({}, [], []))
    monkeypatch.setattr(design_documents_comparisons, "fold_supported", lambda *args: [])
    assert acted(monkeypatch, work, dd.write_assessed_areas, DESIGN) == 1
    assert dd.frame_parts(design.read_text(encoding="utf-8"))[dd.AREAS].strip() == dd.NOT_YET_STATED


@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("comparison", [pytest.param("ferry-comparison-after-bench", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-researched.md", "ferry-original-settlement", "ferry-design-agreed-researched")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_research_brief_binds_the_selected_report_and_comparison(ferry_research, monkeypatch, capsys, comparison):
    import json
    root, status, view = inspect_comparison(ferry_research, monkeypatch, capsys, comparison)
    assert status == 0
    selection = {"Research Scope": "focused research", "Cause": "the guide changed",
                 "Assignments": [{"Place": FERRY, "Goals": [GOAL], "Comparison Only": [GOAL]}]}
    path = root / "selection.json"
    path.write_text(json.dumps(selection), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, [DESIGN, "@brief", str(path)]) == 0
    brief = capsys.readouterr().out
    assert "Report: " + SECOND in brief and "Entry: handed-off-judgment-2" in brief
    assert "Research Scope: focused research" in brief and "Cause: the guide changed" in brief
    packet = json.loads(brief.split("Assigned places and goals: ")[1].splitlines()[0])
    assert packet["Assignments"] == selection["Assignments"]
    assert {row["Comparison"] for row in packet[dd.COMPARISONS]} == set(view["assignments"])
    saved = root / brief.split("Change evidence: ")[1].splitlines()[0]
    item, = json.loads(saved.read_text(encoding="utf-8"))
    assert item["evidence"]["changes"] == view["changes"] and view["changes"]


@pytest.mark.action("--show-research")
@pytest.mark.passes
@pytest.mark.parametrize("comparison", [pytest.param("ferry-comparison-after-bench", marks=FERRY_BASE)])
@pytest.mark.reads("design-script-researched.md", "ferry-original-settlement", "ferry-design-agreed-researched")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-bench")
def test_research_brief_reads_the_research_once_for_all_its_questions(ferry_research, monkeypatch, capsys, comparison):
    import json
    root, _, view = inspect_comparison(ferry_research, monkeypatch, capsys, comparison)
    readings, research_inputs = [], dd.research_inputs
    monkeypatch.setattr(design_documents_research_inputs, "research_inputs", lambda *a: readings.append(a) or research_inputs(*a))
    selection = {"Research Scope": "focused research", "Cause": "the guide changed",
                 "Assignments": [{"Place": FERRY, "Goals": [GOAL]}, {"Place": dd.cite((dd.place_of(FERRY)[0], None, None)), "Goals": [GOAL]}]}
    path = root / "selection.json"
    path.write_text(json.dumps(selection), encoding="utf-8")
    assert acted(monkeypatch, root, dd.show_research, [DESIGN, "@brief", str(path)]) == 0
    packet = json.loads(capsys.readouterr().out.split("Assigned places and goals: ")[1].splitlines()[0])
    assert len(readings) == 1
    assert packet["Assignments"][0] == view["handoff"]["Assignments"][0] and len(packet["Assignments"]) == 2
    assert not packet[dd.COMPARISONS]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--show-research")
@pytest.mark.passes("research-covers-its-matches")
@pytest.mark.parametrize("fact", [pytest.param("unverified", marks=FERRY_BASE)])
def test_answer_resting_on_an_unverified_fact_stands_and_is_told(ferry_research, fact):
    state = ferry_research.view()
    answer, = state.history.effective()
    answer.verdict = dict(answer.verdict, **{"Search Evidence": fact})
    replay = dd.ResearchWork(ferry_research.design, state.history, state.basis, state.blobs, {})
    evidence = {}
    replay.combine(evidence)
    note, = replay.notes
    assert (answer.area, answer.goal) in evidence and answer.source() in note and not replay.gaps


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "search-of-the-working-files-giving-nothing")
@pytest.mark.parametrize("request_fields, message", [
    pytest.param({"Pattern": "["}, "Invalid historical search", id="malformed-pattern"),
    pytest.param({"Kind": "meaning"}, "Missing Requested Window", id="missing-window"),
])
def test_historical_search_without_replay_proof_leaves_a_gap(work, fixtures, monkeypatch, request_fields, message):
    root = researched(work, fixtures, "ferry-design-drafted", **{"search-of-the-working-files-giving-nothing": RESEARCH})
    report = dd.load_report(root / DESIGN, dd.JUDGMENT, 1)
    search, = report["records"]["Searches"]
    search.pop("Kind")
    search.update(request_fields)
    monkeypatch.setattr(design_evidence, "load_report", lambda *_: report)
    problems = dd.union_coverage_problems(root, root / DESIGN, fixtures["ferry-design-drafted"], [(dd.JUDGMENT, 1, {})],
                                          ctx={"design_rel": DESIGN, "root": root}, among=[0])
    assert any(rule == dd.RESEARCH_COVERS_RULE and message in issue and RESEARCH in issue for rule, issue in problems)


@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched-declining-the-ferrys-section")
def test_declining_a_change_requires_removing_its_frame_entry(work, fixtures, monkeypatch):
    root = framed(work, fixtures)
    assert acted(monkeypatch, root, dd.write_assessed_areas, DESIGN) == 0
    text = (root / DESIGN).read_text(encoding="utf-8")
    assert dd.lineage_problems(root / DESIGN, text) == []
    exclusion = fixtures["ferry-design-agreed-researched-declining-the-ferrys-section"].split("## Out of Scope")[1]
    declined = text.split("## Out of Scope")[0] + "## Out of Scope" + exclusion
    assert dd.lineage_problems(root / DESIGN, declined) == ["declined or handed-on change still in Assessed Areas: " + FERRY]


def goal_reworded(text):
    return text.replace("## Design Goals", "## Design Goals\n\nThe goals were reworded after the research.", 1)


def frame_changed(text):
    return text.replace("### Approach", "### Approach\n\nThe approach was changed after the research.", 1)


def decision_recorded(text):
    return text.replace("## Design Log", "## Steering Decisions\n\nA decision was recorded after the research.\n\n## Design Log", 1)


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § Research § How Long an Assessment Stands
def assert_original_answer_stands(state):
    assert not state.gaps
    assert [answer.path for answer in state.history.effective()] == [RESEARCH]


# @canon-spec: specs/methodology/design-workflow/builders-steps.md § The Builder's Steps § Recording the Work
def research_changes(root, monkeypatch, capsys):
    """The work the builder sees on resuming the design."""
    capsys.readouterr()
    acted(monkeypatch, root, dd.check_activities, DESIGN)
    return capsys.readouterr().out


@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("design", ["ferry-design-drafted", pytest.param(
    "ferry-design-agreed-researched", marks=pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched"))])
@pytest.mark.parametrize("change", [goal_reworded, frame_changed, decision_recorded])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_answer_stands_through_a_change_to_the_design(ferry_research, design, change):
    before = ferry_research.fixtures[design]
    ferry_research.text = change(before)
    assert ferry_research.text != before
    assert_original_answer_stands(ferry_research.view())


def guide_changed(root):
    (root / "docs/guide.md").write_text("# The Island Guide\n\n## The Ferry\n\nThe ferry has moved.\n", encoding="utf-8")


def page_added(root):
    (root / "docs/harbor.md").write_text("# The Harbor\n\nThe harbor holds the ferry.\n", encoding="utf-8")


def guide_removed(root):
    (root / "docs/guide.md").unlink()


FILE_CHANGES = [pytest.param(change, became, path, id=became) for change, became, path in [
    (guide_changed, "changed", "docs/guide.md"), (page_added, "added", "docs/harbor.md"), (guide_removed, "removed", "docs/guide.md")]]


@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("change, became, path", FILE_CHANGES)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_answer_stands_through_a_change_to_the_files(ferry_research, change, became, path):
    approved = {}
    assert not ferry_research.view(approval=approved).gaps
    change(ferry_research.root)
    for frozen in (None, approved):
        state = ferry_research.view(frozen=frozen)
        assert_original_answer_stands(state)
        assert not state.notes


@pytest.mark.action("--check-activities")
@pytest.mark.passes("--check-activities")
@pytest.mark.parametrize("change, became, path", FILE_CHANGES)
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_resuming_names_each_file_changed_since_the_research(ferry_research, monkeypatch, capsys, change, became, path):
    root = place_original_research(ferry_research)
    assert "since the research" not in research_changes(root, monkeypatch, capsys)
    change(root)
    before = kept(root)
    told = [line for line in research_changes(root, monkeypatch, capsys).splitlines() if "since the research" in line]
    assert told == ["%s since the research: `%s`" % (became, path)] and kept(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide", "island-guide-with-noon-crossing")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-direct-after-loss")
def test_a_changed_timetable_cannot_claim_a_loss_that_was_never_assigned(ferry_research):
    state = ferry_research.edit("island-guide-with-noon-crossing")
    assert_original_answer_stands(state)
    with pytest.raises(ValueError, match="unverified loss or obsolete key loss-at-noon"):
        ferry_research.give(ferry_research.fixtures["ferry-direct-after-loss"])
    assert_original_answer_stands(ferry_research.view())


def answered_again(ferry_research, cause):
    """-> the paths of the answers in effect, by their area, once a second full reading of the ferry names a cause, the
    lighthouse having an answer of its own."""
    ferry_research.give(ferry_research.fixtures["second-research-handed-back-assessing-the-lighthouse"])
    source = chosen(ferry_research.fixtures["second-research-handed-back-assessing-the-ferry-again-for-steer-1"])
    ferry_research.give(source.replace("handed-off-judgment-2", "handed-off-judgment-3").replace("builder's choice", cause))
    state = ferry_research.view()
    assert not state.gaps
    return {dd.cite(a.area): a.path for a in state.history.effective()}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("cause", [pytest.param("builder's choice", id="the-builders-choice"),
                                   pytest.param("%s § Findings [Finding: 1-ferry-moved]" % (REPORTS + "/independent-review/1.md"), id="a-finding")])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "second-research-handed-back-assessing-the-lighthouse",
                   "second-research-handed-back-assessing-the-ferry-again-for-steer-1")
def test_new_reading_replaces_the_answer_at_its_place_alone(ferry_research, cause):
    assert answered_again(ferry_research, cause) == {LIGHTHOUSE: SECOND, FERRY: REPORTS + "/handed-off-judgment/3.md"}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.parametrize("key", [pytest.param("fourth-ferry-verdict-by-choice", marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-hour-alone", "fourth-ferry-verdict-by-choice")
def test_builders_choice_replaces_every_answer_and_open_question_at_its_place(ferry_research, key):
    ferry_research.partial()
    ferry_research.give(ferry_research.fixtures[key])
    state = ferry_research.view()
    assert not state.gaps and [a.path for a in state.history.effective()] == [ferry_research.reports[-1][0]]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched",
                   "unassigned-replacement-by-choice")
def test_builders_choice_needs_its_assignment(fixtures, work, monkeypatch, capsys):
    report = "unassigned-replacement-by-choice"
    root = assessed_again(work, fixtures, report)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    assert "names the builder's choice, and its assignments give %s no full reading there" % GOAL in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("then, gaps", [
    pytest.param("As the ferry's section says, %s, the light guides it." % FERRY, 1, id="standing-when-read", marks=pytest.mark.reports),
    pytest.param("The light guides the ferry.", 0, id="written-since", marks=pytest.mark.passes),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_place_referring_to_a_changing_one_owes_a_reading_only_from_when_it_was_read(ferry_research, monkeypatch, then, gaps):
    state = ferry_research.view()
    answer, = state.history.effective()
    body = "# The Island Guide\n\n## The Ferry\n\nIt sails.\n\n## The Lighthouse\n\n" + then + "\n"
    dd.keep_input(ferry_research.folder, body)
    files = {dd.CURRENT_FILES: {"docs/guide.md": dd.input_key(body)}}
    answer.basis = dd.keep_input(ferry_research.folder, dict(state.basis, files=files))
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of(LIGHTHOUSE)], [], None, False))
    shown = []
    ctx = {"design_rel": DESIGN, "referred_then": state.referred_then}
    found = list(dd.citer_gaps({(answer.area, GOAL): ({"changes"}, RESEARCH)}, ctx, lambda _: True, shown))
    assert len(found) == gaps and len(shown) == 1 - gaps
    assert LIGHTHOUSE in (found + shown)[0]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("stands", [True, False])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_place_no_address_names_passes_and_one_removed_is_told_as_removed(fixtures, work, monkeypatch, stands):
    root = researched(work, fixtures, "ferry-design-drafted")
    if not stands:
        (root / "docs/guide.md").unlink()
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: (None, "no address resolves", None, False))
    shown = []
    evidence = {(("docs/guide.md", None, None), GOAL): ({"changes"}, RESEARCH)}
    assert list(dd.citer_gaps(evidence, {"root": root, "design_rel": DESIGN}, lambda _: True, shown)) == []
    assert shown == ([] if stands else ["`docs/guide.md`, a place to change, was removed since it was researched"])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.parametrize("slot", [pytest.param(0, marks=NOON_INPUTS)])
@pytest.mark.reads("design-script-researched.md", "ferry-verdict-after-noon")
def test_writer_answers_in_one_report_the_questions_it_raises(ferry_research, slot):
    ferry_research.edit("island-guide-with-noon-crossing")
    raised = ferry_research.bind("ferry-comparison-after-noon").rstrip("\n")
    answers = ferry_research.fixtures["ferry-verdict-after-noon"]
    ferry_research.give(raised + "\n\n" + answers[answers.index("## Read Assessments"):])
    state = ferry_research.view()
    assert not state.gaps and {a.path for a in state.history.effective()} == {SECOND}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "mismatched-assignment-and-reads")
def test_writer_is_told_everything_a_report_lacks_at_once(fixtures, work, monkeypatch, capsys):
    report = "mismatched-assignment-and-reads"
    root = assessed_again(work, fixtures, report)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    out = capsys.readouterr().out
    assert "%s lacks a verdict for %s: this report was assigned it, so its writer gives it" % (FERRY, GOAL) in out
    assert "so take it out: the place is another researcher's" in out
    assert "name it in the Context of the verdict it supports" in out


@pytest.mark.action("--check-design")
@pytest.mark.reports("--check-design")
@pytest.mark.reads("design-script-researched.md", "drafted-ferry-without-frame")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_frame_with_no_case_is_told_beside_the_other_problems(work, fixtures, monkeypatch, capsys):
    root = researched(work, fixtures, "drafted-ferry-without-frame")
    monkeypatch.setattr(design_evidence, "review_stage", lambda text, **_: "proposal")
    monkeypatch.setattr(design_questions, "design_problems", lambda design, **_: [(design.stem, "another problem")])
    monkeypatch.setattr(design_validation, "reconcile_attempt", lambda *_: None)
    assert acted(monkeypatch, root, lambda value: dd.run_validation((root / value).resolve(), "review"), DESIGN) == 1
    out = capsys.readouterr().out
    assert "another problem" in out and "its design frame cannot be read whole: missing scope cases" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("result", [pytest.param((None, None, "unavailable", True), id="refused"),
                                    pytest.param((None, None, "cannot be served", False), id="not-run"),
                                    pytest.param(([], ["the address"], None, False), id="naming-nothing")])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_search_taken_up_that_cannot_run_now_blocks_nothing(ferry_research, monkeypatch, result):
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: result)
    state = ferry_research.view()
    assert not state.gaps and [a.path for a in state.history.effective()] == [RESEARCH]
    assert [row["places"] for row in state.basis["searches"].values()] == [[FERRY]]
    ctx = {"root": ferry_research.root, "kept": False}
    returning = ("a-report-handed-back", dd.read_report(ferry_research.fixtures["ferry-original-before-take-up"]))
    with pytest.raises(ValueError, match="ask it so that it runs"):
        dd.research_work(ferry_research.design, ferry_research.text, state.history, ctx, candidate=returning)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.parametrize("stands", [pytest.param(True, id="standing", marks=pytest.mark.reports),
                                    pytest.param(False, id="removed", marks=pytest.mark.passes)])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_recorded_match_its_search_gives_no_more_owes_a_reading_while_it_stands(fixtures, work, monkeypatch, stands):
    root = researched(work, fixtures, "ferry-design-drafted")
    source = fixtures["ferry-original-before-take-up"]
    head, tail = source.split("**Snapshot:**")
    recorded = tail.replace("- " + FERRY, "- " + FERRY + "\n      - " + LIGHTHOUSE, 1)
    assert recorded != tail
    rep = dd.read_report(head + "**Snapshot:**" + recorded)
    if not stands:
        text = fixtures["island-guide"]
        (root / "docs/guide.md").write_text(text[:text.index("## The Lighthouse")], encoding="utf-8")
    monkeypatch.setattr(design_evidence, "load_report", lambda *_: rep)
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([dd.place_of(FERRY)], [], None, False))
    shown = []
    found = dd.union_coverage_problems(root, root / DESIGN, fixtures["ferry-design-drafted"], [(dd.JUDGMENT, 1, {})],
                                       ctx={"design_rel": DESIGN, "root": root}, among=[0], shown=shown)
    owed = [message for _, message in found if "gives " + LIGHTHOUSE in message]
    assert len(owed) == int(stands)
    assert any(LIGHTHOUSE in line and "removed before anyone read it" in line for line in shown) == (not stands)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("heading", [pytest.param("## The Ferry", id="reference-dropped"), pytest.param("## The Boat", id="area-retitled")])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up")
def test_unread_place_owes_its_reading_after_its_reference_or_the_area_is_gone(ferry_research, monkeypatch, heading):
    state = ferry_research.view()
    answer, = state.history.effective()

    def guide(title, words):
        return "# The Island Guide\n\n" + title + "\n\nIt sails.\n\n## The Lighthouse\n\n" + words + "\n"

    def kept(body):
        dd.keep_input(ferry_research.folder, body)
        return {dd.CURRENT_FILES: {"docs/guide.md": dd.input_key(body)}}

    now = guide(heading, "The light guides it.")
    answer.basis = dd.keep_input(ferry_research.folder, dict(state.basis, files=kept(guide("## The Ferry", "It lights %s." % FERRY))))
    state.basis["files"] = kept(now)
    ferry_research.guide.write_text(now, encoding="utf-8")
    monkeypatch.setattr(design_evidence, "run_search", lambda s, ctx: ([], [] if heading == "## The Ferry" else ["the address"], None, False))
    ctx = {"design_rel": DESIGN, "root": ferry_research.root, "referred_then": state.referred_then, "referring_then": state.referring_then}
    evidence = {(answer.area, GOAL): ({"changes"}, RESEARCH)}
    assert list(dd.citer_gaps(evidence, ctx, lambda _: True, [])) == [
        "%s referred to %s when it was researched, and needs coverage for %s" % (LIGHTHOUSE, FERRY, GOAL)]
    evidence[dd.place_of(LIGHTHOUSE), GOAL] = {"none"}, RESEARCH
    assert list(dd.citer_gaps(evidence, ctx, lambda _: True, [])) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_code_file_refers_to_what_its_annotation_names():
    text = "# @%s: docs/guide.md § The Ferry\ndef sail():\n    pass\n" % "canon-spec"
    assert dd.refers(text, ("sail.py", "sail", None), dd.place_of(FERRY))
    assert not dd.refers(text, ("sail.py", "sail", None), dd.place_of(LIGHTHOUSE))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key in ("canon-comment", "app-comment")
])
def test_research_reads_comment_delimiters_and_ignores_quoted_annotations(fixtures, key):
    source = ("sail.js", (), None)
    assert dd.refers(fixtures[key], source, dd.place_of(FERRY))
    assert not dd.refers(fixtures[key], source, dd.place_of(LIGHTHOUSE))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "python-citation-example")
def test_multiline_python_strings_never_supply_research_citations(fixtures):
    assert dd.annotated_places(fixtures["python-citation-example"], "bread.py") == [
        ("specs/methodology/loaves.md", "Proving", None)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("key,path,expected", [
    pytest.param(key, path, expected, marks=pytest.mark.reads("ensure-spec-format.md", key))
    for key, path, expected in [
        ("quoted-javascript", "guide.js", [("specs/application/product/real.md", None, None)]),
        ("unclosed-css-annotation", "guide.css", []),
        ("unclosed-html-annotation", "guide.html", []),
    ]
])
def test_research_requires_a_real_complete_comment(fixtures, key, path, expected):
    assert dd.annotated_places(fixtures[key], path) == expected


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("key,path,endings", [
    pytest.param("line-comment-suffixes", "guide.py", ("-->", "*/"),
                 marks=pytest.mark.reads("ensure-spec-format.md", "line-comment-suffixes")),
    pytest.param("paired-comment-endings", "guide.js", ("*/", "-->"),
                 marks=pytest.mark.reads("ensure-spec-format.md", "paired-comment-endings"))
])
def test_only_the_matching_block_closer_ends_a_citation(fixtures, key, path, endings):
    assert dd.annotated_places(fixtures[key], path) == [
        ("docs/guide.md", "Examples " + ending, None) for ending in endings]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.parametrize("own", [True, False])
@pytest.mark.reads("design-script-handed-back.md", "ferry-discovery-first-hour")
def test_open_question_is_told_with_whose_it_is(fixtures, own):
    text = fixtures["ferry-discovery-first-hour"]
    if not own:
        text = text.replace("- **Place:** " + FERRY, "- **Place:** " + LIGHTHOUSE, 1)
    line, = dd.open_questions_raised(dd.read_report(text))
    assert line.startswith("still due for %s at %s: handed-off-judgment-3, ferry-times-after-noon, departure-hour: " % (GOAL, FERRY))
    assert line.endswith("yours to answer in this report" if own else "left to the researcher of that place")


@pytest.mark.action("--check-activities")
@pytest.mark.passes("--check-activities")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-original-before-take-up", "ferry-original-settlement", "ferry-design-agreed-researched")
def test_resuming_says_where_it_cannot_tell_what_changed(ferry_research, monkeypatch, capsys):
    root = place_original_research(ferry_research)
    for saved in ferry_research.folder.glob("*.json"):
        saved.unlink()
    assert "cannot tell which files changed after handed-off-judgment-1" in research_changes(root, monkeypatch, capsys)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "unassigned-fare-verdict")
def test_verdict_for_a_goal_not_assigned_at_the_writers_own_place_goes_to_the_builder(fixtures, work, monkeypatch, capsys):
    report = "unassigned-fare-verdict"
    root = assessed_again(work, fixtures, report)
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    assert "the goal was not assigned there, so tell the builder, who assigns it" in capsys.readouterr().out


@pytest.mark.action("--move-research")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
def test_moving_the_frame_preserves_its_reading(work, fixtures, monkeypatch):
    root = framed(work, fixtures)
    path = root / DESIGN
    before = path.read_text(encoding="utf-8")
    assert acted(monkeypatch, root, dd.move_research, DESIGN) == 0
    whole, source, body = design_evidence.record_of(path.read_text(encoding="utf-8"))
    assert whole == before and source.read_text(encoding="utf-8") == body


@pytest.mark.action("--move-research")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
def test_repeating_a_research_move_preserves_the_files(work, fixtures, monkeypatch):
    root = framed(work, fixtures)
    assert acted(monkeypatch, root, dd.move_research, DESIGN) == 0
    first = kept(root)
    assert acted(monkeypatch, root, dd.move_research, DESIGN) == 0 and kept(root) == first


@pytest.mark.action("--move-research")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "direct-original-ferry-verdict")
def test_reading_the_frame_requires_its_separate_source(work, fixtures, monkeypatch):
    root = framed(work, fixtures)
    path = root / DESIGN
    assert acted(monkeypatch, root, dd.move_research, DESIGN) == 0
    whole, source, body = design_evidence.record_of(path.read_text(encoding="utf-8"))
    source.unlink()
    with pytest.raises(design_evidence.ResearchError, match="cannot read research"):
        design_evidence.frame_parts(path.read_text(encoding="utf-8"))


@pytest.mark.action("--move-research")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched-holding-no-assessed-areas",
                   "direct-original-ferry-verdict")
def test_no_assessments_section_to_move(work, fixtures, monkeypatch):
    root = framed(work, fixtures, "ferry-design-agreed-researched-holding-no-assessed-areas")
    before = kept(root)
    assert acted(monkeypatch, root, dd.move_research, DESIGN) == 1
    assert kept(root) == before
