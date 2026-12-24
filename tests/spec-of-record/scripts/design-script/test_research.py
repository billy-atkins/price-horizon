"""A design's research, and the log's gates on a check's entry: each place read lying in an assessed area, an area
assessed again naming its cause, the goals agreed before any check, an entry standing at the version its report read,
an audit's sub-scopes, and the research binding a design read together, each action called over a project of
fixtures."""
import json
import re

import pytest

from design_script_set import (CODE_RUN, DESIGN, NAME, REPORTS, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd,
                               held, project, request_audit)

RESEARCH, SECOND = REPORTS + "/handed-off-judgment/1.md", REPORTS + "/handed-off-judgment/2.md"
SELF = REPORTS + "/self-review/1.md"
JUDGMENT = [DESIGN, "handed-off-judgment", "Model=a model", "Effort=medium"]
FERRY, LIGHTHOUSE = "`docs/guide.md § The Ferry`", "`docs/guide.md § The Lighthouse`"
HANDED = [
    pytest.param(dd.check_handed_back, "== check-handed-back ", marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.take_up_report, "== take-up-report, not taken up ", marks=pytest.mark.action("--take-up-report")),
]
# what a design's validation reads of research whose Search holds a place no Area covers and whose goal no Search by
# terms names
UNCOVERED = ("Search ferry-times-by-meaning of %s holds %s, which no binding research report's Read Assessment's Area covers" % (RESEARCH, LIGHTHOUSE),
             "the goal guide-says-when-the-ferry-runs is named by no Search by terms of the operative files naming no commit, among the research binding the design")


def fresh_report(root, name, monkeypatch):
    """Old signed fixtures stay intact. Give the new hand-back explicit local premises."""
    path = root / name
    import search
    text = path.read_text(encoding="utf-8")
    ranked = {dd.unquoted(s["Query"]): dd.place_list(s.get("Places")) for s in dd.read_report(text)["records"]["Searches"]
              if s.get("Kind") == "meaning"}

    def ranking(self, passage, narrowed, limit, start):
        return search.Result("meaning", passage, narrowed, "", "ranked", [dd.cite(p) for p in ranked[passage]])
    monkeypatch.setattr(search.Local, "meaning", ranking)
    answers = iter(ranked.values())

    def window(match):
        count = len(next(answers))
        return match[1] + "**Requested Window:** start 1 count 20 \\\n" + match[1] + "**Ranking Part:** " + (
            "1 to %d" % count if count else "none") + " \\"
    text = re.sub(r"^( +)\*\*Ranking Part:\*\* .*$", window, text, flags=re.M)

    def declarations(match):
        indent, reason = match.groups()
        suffix = " \\" if reason.endswith("\\") else ""
        return (indent + reason.removesuffix(" \\") + " \\\n" + indent +
                "**Context:** none \\\n" + indent + "**Search Evidence:** none" + suffix)
    path.write_text(re.sub(r"^( +)(\*\*Reason:\*\* .*)$", declarations, text, flags=re.M), encoding="utf-8")


def researched(work, fixtures, design, **placed):
    """-> the root of a project holding the guide, the design given and the reports given at their paths."""
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, **placed})


def unchanged(root, monkeypatch, action, value, code=1):
    """Hold that an action exits as given and writes nothing."""
    before = held(root)
    assert acted(monkeypatch, root, action, value) == code
    assert held(root) == before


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
    fresh_report(root, RESEARCH, monkeypatch)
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
        ("second-research-handed-back-assessing-the-ferry-again-for-a-second-look", "names a second look, neither a set's steer entry nor a finding cited as a place"),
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
    fresh_report(root, SECOND, monkeypatch)
    assert acted(monkeypatch, root, action, SECOND) == 0
    assert heading + SECOND + "\n0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: goals-agreed-before-checks]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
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
@pytest.mark.action("--log-entry")
@pytest.mark.passes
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
@pytest.mark.action("--log-entry")
@pytest.mark.passes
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
@pytest.mark.action("--log-entry")
@pytest.mark.reports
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
AUDITED = request_audit()[:-1] + ["Audit Kind=full"]
TARGETED_ENTRY = request_audit()[:-1] + ["Audit Kind=targeted"]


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
    pytest.param("code", "ferry-assignment-recording-skills-alone", 1, "audit assignment does not match the requested scope: code",
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "ferry-assignment-recording-skills-alone")]),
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
    pytest.param("code", CODE_RUN, "ferry-assignment-recording-skills-alone",
                 marks=pytest.mark.reads("audit-case-evidence.md", "ferry-assignment-recording-skills-alone")),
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
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_design, "== check-design " + NAME, marks=pytest.mark.action("--check-design")),
    pytest.param(dd.stamp_validation, "== stamp-validation, not stamped", marks=pytest.mark.action("--stamp-validation")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_binding_research_leaving_a_place_or_a_goal_out_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH})
    unchanged(root, monkeypatch, action, DESIGN)
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in UNCOVERED)
    assert "[Name: research-covers-its-matches]" in out and "[Name: goals-searched-over-the-sweeps-bound]" in out


@pytest.mark.reports
@pytest.mark.parametrize("action, heading", [
    pytest.param(dd.check_settled_report, "== check-settled-report", marks=pytest.mark.action("--check-settled-report")),
    pytest.param(dd.stamp_settled_report, "== stamp-settled-report, not stamped", marks=pytest.mark.action("--stamp-settled-report")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-research-report-reading-the-lighthouse")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
@pytest.mark.reads("design-script-researched.md", "ferry-design-drafted-researched")
def test_first_builder_check_after_research_reads_the_research(fixtures, work, monkeypatch, capsys, action, heading):
    root = researched(work, fixtures, "ferry-design-drafted-researched", **{"ferry-research-report-reading-the-lighthouse": RESEARCH,
                                                                            "ferry-self-review-report": SELF})
    before = (root / DESIGN).read_bytes()
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and all(s in out for s in UNCOVERED) and (root / DESIGN).read_bytes() == before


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


@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "research-handed-back")
def test_later_research_keeps_other_goals_and_narrow_none(fixtures):
    plan = dd.read_plan(fixtures["ferry-design-drafted"])
    original, second = plan["goals"][0], "passenger-fares"
    plan["goals"].append(second)
    first = dd.read_report(fixtures["research-handed-back"])
    area = first["records"]["Read Assessments"][0]
    area["Area"] = "`docs/guide.md`"
    area["Verdicts"].append({"Goal": second, "Impact": "applies", "Reason": "The guide sets the fare."})
    evidence = {}
    dd.fold_verdicts(plan, [(RESEARCH, first)], evidence)
    later = dd.read_report(fixtures["research-handed-back"])
    verdict = later["records"]["Read Assessments"][0]["Verdicts"][0]
    verdict["Impact"] = "none"
    dd.fold_verdicts(plan, [(SECOND, later)], evidence)
    ferry = dd.place_of(FERRY)
    assert dd.at_place(evidence, ferry) == {original: ({"none"}, SECOND), second: ({"applies"}, RESEARCH)}
    assert dd.at_place(evidence, dd.place_of(LIGHTHOUSE))[original] == ({"changes"}, RESEARCH)
    verdict["Goal"] = second
    dd.fold_verdicts(plan, [(SECOND, later)], evidence)
    assert all(impact == {"none"} for impact, _ in dd.at_place(evidence, ferry).values())
    assert dd.at_place(evidence, dd.place_of(LIGHTHOUSE))[second] == ({"applies"}, RESEARCH)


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
    fresh_report(root, RESEARCH, monkeypatch)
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
    fresh_report(root, RESEARCH, monkeypatch)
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
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@pytest.mark.reads("design-script-researched.md", "ferry-design-agreed-researched")
def test_research_report_does_not_establish_drafting(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-researched": DESIGN})
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, dd.HISTORY]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
    assert "drafting finished: unknown" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("operation,expected", [
    ("empty", False), ("members", frozenset([FERRY, LIGHTHOUSE])), ("rank 8", LIGHTHOUSE),
    ("rank 1", None), ("count", 2), ("unknown", None)])
def test_replay_measures_only_the_declared_fact(operation, expected):
    assert dd.search_fact(operation, [FERRY, LIGHTHOUSE], 7) == expected
    assert dd.search_fact(operation, None, 7) is None


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
def test_first_already_covered_caller_invalidates_only_the_answer_using_absence(monkeypatch):
    area = dd.place_of(FERRY)
    search = {"Search": "callers", "Kind": "citers", "Goals": "goal", "Places": "none"}
    rep = {"records": {"Searches": [search]}}
    local = {"Goal": "goal", "Context": "none", "Search Evidence": "none"}
    dependent = dict(local, **{"Search Evidence": "callers empty"})
    monkeypatch.setattr(dd, "evidence_marks", lambda rep: {area: "same"})
    monkeypatch.setattr(dd, "evidence_fingerprint", lambda *args: "same")
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: ([dd.place_of(LIGHTHOUSE)], [], None, False))
    assert dd.check_answer(rep, area, local, {"root": None}) is None
    assert "callers empty" in dd.check_answer(rep, area, dependent, {"root": None})
    assert dd.check_answer(rep, area, dependent, {"root": None}, frozen=True) is None
    search["Navigation"] = "true"
    assert "no evidence search" in dd.check_answer(rep, area, dependent, {"root": None})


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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
def test_citer_gap_and_cycle_are_checked_once(monkeypatch):
    a, b = dd.place_of(FERRY), dd.place_of(LIGHTHOUSE)
    edges = {FERRY.strip("`"): b, LIGHTHOUSE.strip("`"): a}
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: ([edges[s["Query"]]], [], None, False))
    data = {(a, "goal"): ({"changes"}, "first")}
    assert len(list(dd.citer_gaps(data, {"design_rel": DESIGN}, lambda path: True))) == 1
    data[b, "goal"] = ({"changes"}, "second")
    assert not list(dd.citer_gaps(data, {"design_rel": DESIGN}, lambda path: True))


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound
CITER_SWEEP_CASES = [
    pytest.param("ferry-canon-design-choosing-no-research", "specs/application/ferry.md", False,
                 marks=[pytest.mark.passes, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-choosing-no-research")]),
    pytest.param("ferry-canon-design-choosing-no-research", "specs/methodology/ferry.md", True,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-choosing-no-research")]),
    pytest.param("ferry-canon-design-researching-the-application", "specs/application/ferry.md", True,
                 marks=[pytest.mark.reports, pytest.mark.reads("design-script-researched.md", "ferry-canon-design-researching-the-application")]),
]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-researched.md", "direct-original-ferry-verdict")
@pytest.mark.parametrize("design, citer, expected", CITER_SWEEP_CASES)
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_empty_share_replays_working_files_and_reports_refusal(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted")
    design = root / DESIGN
    text = design.read_text(encoding="utf-8")
    goal = dd.read_plan(text)["goals"][0]
    search = {"Kind": "terms", "Query": "crossing", "Search": "new", "Goals": goal,
              "Target": dd.WORKING_FILES_TARGET, "Narrowed To": DESIGN, "Places": "none"}
    rep = {"records": {"Read Assessments": [], "Searches": [search]},
           "blocks": {"Reading": [{"key": "Assignments", "value": "none", "items": None}]}}
    monkeypatch.setattr(dd, "load_report", lambda *_: rep)
    result = [[], [], None, False]
    monkeypatch.setattr(dd, "run_search", lambda *_: result)
    def gaps():
        return [msg for _, msg in dd.union_coverage_problems(root, design, text, [(dd.JUDGMENT, 1, {})],
                ctx={"design_rel": DESIGN, "root": root}, among=[0])]
    assert gaps() == []
    result[0] = [dd.place_of(FERRY)]
    assert len(gaps()) == 1 and goal in gaps()[0]
    result[:] = [None, None, "unavailable", True]
    assert len(gaps()) == 1 and "unavailable" in gaps()[0]
    search.update(Navigation="true", Goals="none")
    assert gaps() == []


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: research-covers-its-matches]
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_only_answers_whose_premises_move_are_reopened(fixtures, work, monkeypatch):
    root = researched(work, fixtures, "ferry-design-drafted")
    plan = dd.read_plan((root / DESIGN).read_text(encoding="utf-8"))
    goal = plan["goals"][0]
    first, second = dd.place_of(FERRY), dd.place_of(LIGHTHOUSE)
    shared = dd.place_of("`docs/common.md`")
    state = {first: "a", second: "b", shared: "both"}
    monkeypatch.setattr(dd, "evidence_fingerprint", lambda root, place, kept: state.get(place))
    monkeypatch.setattr(dd, "directly_assigned", lambda *_: False)
    answers = {"first": [first, second], "second": [first, second]}
    monkeypatch.setattr(dd, "run_search", lambda s, ctx: (answers[s["Query"]], [], None, False))

    def share(name, area, fact):
        search = {"Kind": "meaning", "Search": "same-key", "Query": name, "Goals": goal,
                  "Requested Window": "start 7 count 2", "Places": FERRY + "\n" + LIGHTHOUSE}
        verdict = {"Goal": goal, "Impact": "changes", "Search Evidence": fact, "Context": dd.cite(shared)}
        assessment = {"Area": dd.cite(area), "Verdicts": [verdict]}
        rep = {"records": {"Searches": [search], "Read Assessments": [assessment]},
               "blocks": {}, "marks": dict(state)}
        return name, rep
    reports = [share("first", first, "same-key rank 7"), share("second", second, "none")]
    monkeypatch.setattr(dd, "evidence_marks", lambda rep: rep["marks"])

    def gaps():
        details = []
        dd.current_support(plan, reports, {"root": root}, details=details)
        return {d["area"] for d in details if d["decision"] != "verified"}
    assert gaps() == set()
    answers["second"].reverse()
    assert gaps() == set()
    answers["first"].reverse()
    assert gaps() == {FERRY}
    answers["first"].reverse()
    state[second] = "changed"
    assert gaps() == {LIGHTHOUSE}
    state[second] = "b"
    state[shared] = "new common premise"
    assert gaps() == {FERRY, LIGHTHOUSE}
    state[shared] = "both"
    answers["second"] = []
    assert gaps() == set()
    answers["first"] = [first]
    assert gaps() == {LIGHTHOUSE}
    reports[0][1]["records"]["Read Assessments"][0]["Verdicts"][0]["Context"] = "`docs/new.md`"
    assert gaps() == {FERRY, LIGHTHOUSE}
