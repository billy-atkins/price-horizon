"""A design's research, and the log's gates on a check's entry: each place read lying in an assessed area, an area
assessed again naming its cause, the goals agreed before any check, an entry standing at the version its report read,
an audit's sub-scopes, and the research binding a design read together, each action called over a project of
fixtures."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, NAME, REPORTS, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd,
                               held, kept, project, request_audit)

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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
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


def assessed_again(work, fixtures, report, design="ferry-design-agreed-researched"):
    """-> the root of a project whose design's log names its first research report, with a second handed back."""
    return researched(work, fixtures, design, **{"ferry-research-report": RESEARCH, report: SECOND})


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-researched.md", report))
    for report, said in [
        ("second-research-handed-back-assessing-the-ferry-again-for-steer-1", "names steer-1, a set's entry the design's log does not hold"),
        ("second-research-handed-back-assessing-the-ferry-again-for-a-second-look", "names a second look, neither a set's steer entry nor a finding named as a place"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_area_assessed_again_for_what_is_no_cause_is_reported(fixtures, work, monkeypatch, capsys, report, said):
    unchanged(assessed_again(work, fixtures, report), monkeypatch, dd.check_handed_back, SECOND)
    assert said in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
@pytest.mark.passes
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_handed_back, "== check-handed-back ", marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report ", marks=pytest.mark.action("--take-up-report")),
])
@pytest.mark.parametrize("design, report", [
    pytest.param(design, report, marks=pytest.mark.reads("design-script-researched.md", design, report))
    for design, report in [
        ("ferry-design-agreed-researched-and-steered", "second-research-handed-back-assessing-the-ferry-again-for-steer-1"),
        ("ferry-design-agreed-researched", "second-research-handed-back-assessing-the-lighthouse"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_area_assessed_again_for_its_cause_or_first_assessed_passes(fixtures, work, monkeypatch, capsys, action, heading, design, report):
    root = assessed_again(work, fixtures, report, design)
    ranked_as_recorded(monkeypatch, fixtures[report])
    assert acted(monkeypatch, root, action, SECOND) == 0
    assert heading + SECOND + "\n0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_design_form, "== check-design-form " + NAME, marks=[pytest.mark.action("--check-design-form"), pytest.mark.reports("--check-design-form")]),
    pytest.param(dd.check_design, "== check-design " + NAME, marks=[pytest.mark.action("--check-design"), pytest.mark.reports("--check-design")]),
])
@pytest.mark.parametrize("design, said, rule", [
    pytest.param(design, said, rule, marks=[pytest.mark.reports(rule), pytest.mark.reads("design-script-researched.md", design)])
    for design, said, rule in [
        ("ferry-design-researched-before-its-goals-agreed", "log entry handed-off-judgment-1 is a check's entry with no goals-agreed entry before it in its major version", "goals-agreed-before-checks"),
        ("ferry-design-logging-research-at-a-version-never-held", "log entry handed-off-judgment-1's Design Version is 1.4.0, a version its log never held before it", "entry-at-the-version-read"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_log_holding_a_checks_entry_out_of_its_gates_is_reported(fixtures, work, monkeypatch, capsys, action, heading, design, said, rule):
    unchanged(researched(work, fixtures, design), monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
@pytest.mark.action("--log-entry", "--check-design-form", "--stamp-settled-report")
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
    assert acted(monkeypatch, root, dd.check_design_form, DESIGN) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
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


# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-its-header-at-1-2-0")
def test_header_version_other_than_its_log_gives_is_reported(fixtures, work, monkeypatch, capsys):
    unchanged(researched(work, fixtures, "ferry-design-drafted-its-header-at-1-2-0"), monkeypatch, dd.check_design_form, DESIGN)
    assert "Version is 1.2.0, where its log gives 1.0.1" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_design_form, "== check-design-form " + NAME, marks=pytest.mark.action("--check-design-form")),
    pytest.param(dd.check_design, "== check-design " + NAME, marks=pytest.mark.action("--check-design")),
])
@pytest.mark.parametrize("design, code, said", [
    pytest.param(design, code, said, marks=[pytest.mark.passes if code == 0 else pytest.mark.reports, pytest.mark.reads("design-script-researched.md", design)])
    for design, code, said in [
        ("ferry-design-applying-audited-in-its-sub-scopes", 0, "0 problems"),
        ("ferry-design-applying-audited-in-the-attic", 1, "an audit-requested entry's Settled Sub-scopes names the-attic, not one of core-canon, skills, application-specs, documentation, other"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_audit_entry_in_a_log_naming_sub_scopes_alone(fixtures, work, monkeypatch, capsys, action, heading, design, code, said):
    assert acted(monkeypatch, researched(work, fixtures, design, **{"ferry-research-report": RESEARCH}), action, DESIGN) == code
    out = capsys.readouterr().out
    assert heading in out and said in out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--log-entry")
@pytest.mark.parametrize("settled, said", [
    pytest.param("the-attic", "Settled Sub-scopes names the-attic, not one of", marks=pytest.mark.reports("--log-entry", "sub-scopes-named")),
    pytest.param("core-canon", "the audit-requested entry's Settled Sub-scopes drop documentation, each one of the design's sub-scopes, which its audit requires", marks=pytest.mark.reports("--log-entry", "settled-sub-scopes-keep-what-changed")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_request_naming_no_sub_scope_or_dropping_a_changed_one_is_refused(fixtures, work, monkeypatch, capsys, settled, said):
    root = researched(work, fixtures, "ferry-design-applying")
    unchanged(root, monkeypatch, dd.log_entry, request_audit(scope=settled))
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and said in out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_audit_request_keeping_each_changed_sub_scope_is_appended(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, request_audit(scope="core-canon; documentation")) == 0
    assert "**Settled Sub-scopes:** core-canon; documentation" in capsys.readouterr().out


# an audit entry names its kind, and an audit of the specs names the sub-scopes settled for it, targeted or full
AUDITED = request_audit()[:-1]
TARGETED_ENTRY = request_audit(kind="targeted")[:-1]


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_targeted_audit_entry_names_its_kind_and_its_settled_sub_scopes(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-applying")
    assert acted(monkeypatch, root, dd.log_entry, TARGETED_ENTRY + ["Settled Sub-scopes=documentation"]) == 0
    out = capsys.readouterr().out
    assert "**Audit Kind:** targeted" in out and "**Settled Sub-scopes:** documentation" in out


@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("entry", [
    pytest.param(TARGETED_ENTRY, id="targeted-naming-none"),
    pytest.param(AUDITED, id="full-naming-none"),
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
    (root / path).with_suffix(".assignment.json").write_text(fixtures[recorded], encoding="utf-8", newline="\n")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_design, "== check-design " + NAME,
                 marks=[pytest.mark.action("--check-design"), pytest.mark.reports("--check-design")]),
    pytest.param(dd.stamp_validation, "== stamp-validation, not stamped",
                 marks=[pytest.mark.action("--stamp-validation"), pytest.mark.reports("--stamp-validation")]),
])
@pytest.mark.parametrize("said, rule", UNCOVERED)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, action, heading, said, rule):
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: goals-searched-over-the-sweeps-bound]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_settled_report, "== check-settled-report",
                 marks=[pytest.mark.action("--check-settled-report"), pytest.mark.reports("--check-settled-report")]),
    pytest.param(dd.stamp_settled_report, "== stamp-settled-report, not stamped",
                 marks=[pytest.mark.action("--stamp-settled-report"), pytest.mark.reports("--stamp-settled-report")]),
])
@pytest.mark.parametrize("said, rule", UNCOVERED)
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, action, heading, said, rule):
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out and "[Name: %s]" % rule in out and (root / DESIGN).read_bytes() == before


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-researched.md", "guide-verdicts-on-times-and-fares", "later-ferry-verdicts-on-times-and-fares")
def test_later_verdict_on_one_section_leaves_the_rest_of_the_earlier_area_its_own(fixtures):
    assert dd.at_place(folded(fixtures, "later-ferry-verdicts-on-times-and-fares"), dd.place_of(LIGHTHOUSE)) == {
        GOAL: ({"changes"}, RESEARCH), FARES: ({"applies"}, RESEARCH)}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-times-and-fares-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "ferry-and-fares-missing-verdict")
def test_missing_goal_at_hand_back(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-times-and-fares-drafted", **{"ferry-and-fares-missing-verdict": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert "lacks a verdict for passenger-fares" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: area-reassessments-name-their-cause]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.parametrize("key,message", [
    pytest.param(key, message, marks=[pytest.mark.reports("--check-handed-back", rule),
                 pytest.mark.reads("design-script-handed-back.md", key)])
    for key, message, rule in [
        ("ferry-assessment-broader-than-assignment", "unassigned verdict", "reads-assessed"),
        ("initial-ferry-claiming-focused", "first sweep", "reads-assessed"),
        ("first-ferry-verdict-with-cause", "first verdict cannot name", "area-reassessments-name-their-cause"),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_hand_back_refuses_invalid_scope_or_replacement(fixtures, work, monkeypatch, capsys, key, message):
    root = researched(work, fixtures, "ferry-design-drafted", **{key: RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert message in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched", "lighthouse-research-scope-absent")
def test_later_share_must_identify_its_scope(fixtures, work, monkeypatch, capsys):
    root = assessed_again(work, fixtures, "lighthouse-research-scope-absent")
    unchanged(root, monkeypatch, dd.check_handed_back, SECOND)
    assert "Research Scope" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_research_report_does_not_establish_drafting(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-researched": DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "drafting finished: unknown" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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
    monkeypatch.setattr(dd, "evidence_marks", lambda rep: {area: "same"})
    monkeypatch.setattr(dd, "evidence_fingerprint", lambda *args: "same")
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: ([dd.place_of(LIGHTHOUSE)], [], None, False))
    return dd.check_answer(rep, area, dd.assessment_verdicts(assessment)[0], {"root": None}, frozen=frozen)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-no-citer")
def test_new_citer_reopens_the_answer_resting_on_its_absence(fixtures, monkeypatch):
    assert answer_problem(monkeypatch, fixtures["ferry-answer-resting-on-no-citer"]) == "changed or unavailable search fact: callers empty"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-a-navigation-search")
def test_answer_resting_on_a_navigation_search_is_reported(fixtures, monkeypatch):
    assert answer_problem(monkeypatch, fixtures["ferry-answer-resting-on-a-navigation-search"]) == "no evidence search for callers"


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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

    monkeypatch.setattr(dd, "run_search", lookup)
    evidence = {(area, "goal"): ({"changes"}, "first")}
    assert list(dd.citer_gaps(evidence, {"design_rel": DESIGN}, lambda p: True)) == [
        f"citer {LIGHTHOUSE} of `{path}` needs coverage for goal"]


def citer_gaps_among(monkeypatch, citers, changed):
    """-> the gaps reported of the changed places, each place's citers given."""
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: ([dd.place_of(p) for p in citers["`%s`" % s["Query"]]], [], None, False))
    evidence = {(dd.place_of(place), "goal"): ({"changes"}, "first") for place in changed}
    return list(dd.citer_gaps(evidence, {"design_rel": DESIGN}, lambda path: True))


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("changed", [
    pytest.param([FERRY], id="citing-one-changed-place"),
    pytest.param([FERRY, "`docs/tides.md`"], id="citing-two-changed-places"),
])
def test_uncovered_citer_is_reported_once(monkeypatch, changed):
    assert citer_gaps_among(monkeypatch, dict.fromkeys(changed, [LIGHTHOUSE]), changed) == [
        "citer %s of %s needs coverage for goal" % (LIGHTHOUSE, FERRY)]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_changed_places_citing_each_other_need_no_more_coverage(monkeypatch):
    assert citer_gaps_among(monkeypatch, {FERRY: [LIGHTHOUSE], LIGHTHOUSE: [FERRY]}, [FERRY, LIGHTHOUSE]) == []


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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
    monkeypatch.setattr(dd, "check_answer", lambda *_: None)
    text = (root / DESIGN).read_text(encoding="utf-8")
    goal = dd.read_plan(text)["goals"][0]

    def lookup(search, ctx):
        places = [(citer, None, None)] if search["Kind"] == "citers" else [dd.place_of(FERRY)]
        return places, [], None, False

    monkeypatch.setattr(dd, "run_search", lookup)
    gaps = dd.union_coverage_problems(root, root / DESIGN, text, [(dd.JUDGMENT, 1, {})],
                                      ctx={"design_rel": DESIGN, "root": root}, among=[0])
    message = f"citer `{citer}` of {FERRY} needs coverage for {goal}"
    assert gaps == ([(dd.RESEARCH_COVERS_RULE, message)] if expected else [])


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_citer_search_uses_the_changed_files_scope(monkeypatch):
    searches = {}

    def search(request, ctx):
        searches[request["Query"]] = request["Target"]
        return [], [], None, False

    monkeypatch.setattr(dd, "run_search", search)
    index = "tests/spec-of-record/fixtures/index.md"
    data = {(dd.place_of(place), "goal"): ({"changes"}, "first") for place in (FERRY, f"`{index}`")}
    assert not list(dd.citer_gaps(data, {"design_rel": DESIGN}, lambda path: True))
    assert searches == {FERRY.strip("`"): dd.CURRENT_FILES, index: dd.CURRENT_FIXTURES}


def replayed(work, fixtures, monkeypatch, share, result):
    """-> the problems of a design bound by one share of research, its Search run again giving the result."""
    root = researched(work, fixtures, "ferry-design-drafted", **{share: RESEARCH})
    monkeypatch.setattr(dd, "run_search", lambda *_: result)
    problems = dd.union_coverage_problems(root, root / DESIGN, fixtures["ferry-design-drafted"], [(dd.JUDGMENT, 1, {})],
                                          ctx={"design_rel": DESIGN, "root": root}, among=[0])
    return [message for _, message in problems]


GIVING_NOTHING = ([], [], None, False)
GIVING_THE_FERRY = ([dd.place_of(FERRY)], [], None, False)
REFUSED = (None, None, "unavailable", True)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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
    assert replayed(work, fixtures, monkeypatch, share, result) == []


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("result, said", [
    pytest.param(GIVING_THE_FERRY, "Search crossing-by-terms of %s gives %s, which no binding research report's Read Assessment's Area covers for %s"
                 % (RESEARCH, FERRY, GOAL), id="giving-a-place"),
    pytest.param(REFUSED, "Search crossing-by-terms of %s cannot be run: unavailable" % RESEARCH, id="refused"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "search-of-the-working-files-giving-nothing")
def test_share_assigned_no_place_is_reported_once_its_search_gives_one_or_is_refused(fixtures, work, monkeypatch, result, said):
    assert replayed(work, fixtures, monkeypatch, "search-of-the-working-files-giving-nothing", result) == [said]


def reopened(work, fixtures, monkeypatch, ferry="ferry-answer-resting-on-a-rank", changed=None, ferry_search=(FERRY, LIGHTHOUSE),
             lighthouse_search=(FERRY, LIGHTHOUSE)):
    """-> the areas reopened of two binding reports, each answer resting on a common page, where a place's text changed
    or a report's Search now gives other places."""
    root = researched(work, fixtures, "ferry-design-drafted")
    gives = {"when the ferry runs": ferry_search, "when the light is lit": lighthouse_search}
    read = [dd.place_of(p) for p in (FERRY, LIGHTHOUSE, "`docs/common.md`")]
    monkeypatch.setattr(dd, "evidence_marks", lambda rep: dict.fromkeys(read, "as read"))
    monkeypatch.setattr(dd, "evidence_fingerprint", lambda root, place, kept: "changed" if dd.cite(place) == changed else "as read")
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: ([dd.place_of(p) for p in gives[s["Query"]]], [], None, False))
    reports = [(RESEARCH, dd.read_report(fixtures[ferry])), (SECOND, dd.read_report(fixtures["lighthouse-answer-resting-on-no-search"]))]
    details = []
    dd.current_support(dd.read_plan(fixtures["ferry-design-drafted"]), reports, {"root": root}, details=details)
    return {d["area"] for d in details if d["decision"] != "verified"}


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("moved", [
    pytest.param({}, id="nothing"),
    pytest.param({"lighthouse_search": (LIGHTHOUSE, FERRY)}, id="the-order-of-a-search-no-answer-rests-on"),
    pytest.param({"lighthouse_search": ()}, id="a-search-giving-nothing-where-another-still-finds-the-area"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "ferry-answer-resting-on-a-rank", "lighthouse-answer-resting-on-no-search")
def test_answers_whose_premises_stand_are_not_reopened(fixtures, work, monkeypatch, moved):
    assert reopened(work, fixtures, monkeypatch, **moved) == set()


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("moved, areas", [
    pytest.param(moved, areas, id=named, marks=pytest.mark.reads("design-script-researched.md", moved.get("ferry", "ferry-answer-resting-on-a-rank")))
    for named, moved, areas in [
        ("the-rank-an-answer-rests-on", {"ferry_search": (LIGHTHOUSE, FERRY)}, {FERRY}),
        ("one-areas-text", {"changed": LIGHTHOUSE}, {LIGHTHOUSE}),
        ("the-common-page", {"changed": "`docs/common.md`"}, {FERRY, LIGHTHOUSE}),
        ("every-search-finding-an-area", {"ferry_search": (FERRY,), "lighthouse_search": ()}, {LIGHTHOUSE}),
        ("a-page-with-no-evidence", {"ferry": "ferry-answer-resting-on-a-page-of-no-evidence"}, {FERRY}),
    ]
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "lighthouse-answer-resting-on-no-search")
def test_only_answers_whose_premises_moved_are_reopened(fixtures, work, monkeypatch, moved, areas):
    assert reopened(work, fixtures, monkeypatch, **moved) == areas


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
    text = (root / DESIGN).read_text(encoding="utf-8")
    assert ("### Assessed Areas\n\n**Records:**\n  - **Area:** %s \\\n    **Impact:**\n      - changes\n\n    **Assessments:**\n"
            "      - **Goal:** %s \\\n        **Reports:**\n          - `%s`\n\n### Approach\n" % (FERRY, GOAL, RESEARCH)) in text
    assert dd.check_form(root / DESIGN) == [] and dd.lineage_problems(root / DESIGN, text) == []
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


@pytest.mark.action("--write-assessed-areas")
@pytest.mark.reports("--write-assessed-areas")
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
    text = (root / DESIGN).read_text(encoding="utf-8")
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
        now = (root / DESIGN).read_text(encoding="utf-8")
        assert "### Assessed Areas\n\nThe lighthouse was read too.\n\n**Records:**\n  - **Area:** " in now
        assert "`%s`\n\nThe harbor was not.\n\n### Approach\n" % RESEARCH in now
        assert dd.lineage_problems(root / DESIGN, now) == []


def no_file_placed(root):
    """Leave the page the report judges out of the project."""


def file_unreadable_as_text(root):
    (root / "docs/tides.md").write_bytes(b"\xff\xfe\x00")


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.passes
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_handed_back, "== check-handed-back ", marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report ", marks=pytest.mark.action("--take-up-report")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-its-guide-judged")
def test_folder_pointed_at_is_answered_by_its_files(fixtures, work, monkeypatch, capsys, action, heading):
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-its-guide-judged": RESEARCH})
    assert acted(monkeypatch, root, action, RESEARCH) == 0
    out = capsys.readouterr().out
    assert heading + RESEARCH + "\n0 problems" in out and "has no verdict" not in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-handed-back.md", "folder-assigned-and-read-as-a-place")
def test_folder_in_the_reads_is_refused(fixtures, work, monkeypatch, capsys):
    root = researched(work, fixtures, "ferry-design-drafted", **{"folder-assigned-and-read-as-a-place": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH)
    assert "`docs`, a place its Reads hold, lies within no Read Assessment's Area" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages.md", "index-row-of-the-tides-page")
@pytest.mark.reads("design-script-handed-back.md", "index-assigned-and-judged")
def test_index_pointed_at_is_judged_as_a_file(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted", **{"index-assigned-and-judged": RESEARCH, "index-row-of-the-tides-page": "docs/index.md"})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
@pytest.mark.reads("design-script-handed-back.md", "keyed-part-assigned-its-section-judged")
def test_keyed_part_pointed_at_is_judged_by_its_section(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    "keyed-part-assigned-its-section-judged": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
@pytest.mark.action("--check-handed-back")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-winter-crossing")
@pytest.mark.reads("design-script-handed-back.md", "keyed-part-assigned-its-section-read")
def test_keyed_part_pointed_at_is_answered_by_reading_its_section(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "island-guide-with-winter-crossing": "docs/guide.md",
                                    "keyed-part-assigned-its-section-read": RESEARCH})
    unchanged(root, monkeypatch, dd.check_handed_back, RESEARCH, code=0)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-assessed]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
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
    monkeypatch.setattr(dd, "run_search", lambda *_: GIVING_THE_FERRY)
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
