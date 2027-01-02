"""The builder's self-review: the Builder Checks required of it, the output of --stamp-settled-report, the
Traces its phase gives it and its reading after a round's change, each action called over a project of fixtures."""
import hashlib

import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, applied_evidence, design_documents as dd, held, project, stamped_as_earlier
import design_evidence._earlier as design_documents_earlier
import design_documents._show_replacements as design_documents_show_replacements
import design_documents._stamp_problems as design_documents_stamp_problems
import design_documents._tests_run as design_documents_tests_run
import spec_text

SELF, SECOND = REPORTS + "/self-review/1.md", REPORTS + "/self-review/2.md"
ROUND = REPORTS + "/independent-review/1.md"
REGISTRY = "specs/methodology/skills/registered-skills.md"
ENTRY = [DESIGN, "self-review", "Model=a model", "Effort=medium"]
FERRY, LIGHTHOUSE = "`docs/guide.md § The Ferry`", "`docs/guide.md § The Lighthouse`"
MET = [
    pytest.param(dd.check_settled_report, "== check-settled-report " + SELF, marks=pytest.mark.action("--check-settled-report")),
    pytest.param(dd.stamp_settled_report, "== stamp-settled-report, not stamped " + SELF, marks=pytest.mark.action("--stamp-settled-report")),
]


def reviewed(work, fixtures, report, design="ferry-design-drafted", at=SELF, guide="island-guide", **more):
    """-> the root of a project holding the guide, the design given and a self-review's report at its place."""
    return project(work, fixtures, {guide: "docs/guide.md", design: DESIGN, report: at, "project-registry-of-one-skill": REGISTRY, **more})


def refused(root, monkeypatch, capsys, action, heading, at=SELF):
    """-> what an action printed of a self-review's report it reports, having held that it exits 1 and changes no
    file but the report, into which a stamp writes the script output and no stamp."""
    before = held(root)
    assert acted(monkeypatch, root, action, at) == 1
    out = capsys.readouterr().out
    after = held(root)
    assert heading.replace(SELF, at) in out and dd.report_stamp((root / at).read_text(encoding="utf-8")) is None
    assert {p: b for p, b in after.items() if p != at} == {p: b for p, b in before.items() if p != at}
    assert action is dd.stamp_settled_report or after == before
    return out


def appended(root, monkeypatch, capsys, at=SELF):
    """-> what appending a self-review's entry printed, its report stamped first."""
    assert acted(monkeypatch, root, dd.stamp_settled_report, at) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    return capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_self_review_holding_each_required_check_passes(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "== check-settled-report %s\n0 problems" % SELF in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_stamp_writes_the_script_output_where_the_form_orders_it(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    now = (root / SELF).read_text(encoding="utf-8")
    assert "## Script Output\n\n```text\n" + dd.TRACE_HEADER in now
    assert "$ --check-cited-headings %s\n" % DESIGN in now
    assert "$ --check-scope %s\n== check-scope %s\n0 problems\n\nexit 0\n" % (DESIGN, NAME) in now
    # a self-review before the apply runs no tests
    assert now.index("## Builder Checks") < now.index("## Script Output") < now.index("## Settlement") and "check-tests" not in now


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_self_review_entry_refuses_a_concurrent_change(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    check = dd.stamp_problems
    verified = []

    def replace_after_check(*args, **kwargs):
        result = check(*args, **kwargs)
        path = root / SELF
        verified.append(path.read_text(encoding="utf8"))
        path.write_text(verified[-1] + "replaced", encoding="utf8")
        return result

    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    prior = (root / DESIGN).read_bytes()
    with monkeypatch.context() as racing:
        racing.setattr(design_documents_stamp_problems, "stamp_problems", replace_after_check)
        assert acted(racing, root, dd.main, ["design-specs.py", "--log-entry", *ENTRY]) == 1
    assert "changed since reading" in capsys.readouterr().err
    assert (root / DESIGN).read_bytes() == prior
    assert (root / SELF).read_text(encoding="utf8") == verified[-1] + "replaced"


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_self_review_entry_keeps_the_stamped_digest(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    assert acted(monkeypatch, root, dd.stamp_settled_report, SELF) == 0
    verified = [(root / SELF).read_text(encoding="utf8")]
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert "- **Entry:** self-review-1" in capsys.readouterr().out
    fields = dd.log_entries(spec_text.read(root / DESIGN))[-1][2]
    assert dd.activity_data(fields)["subject"] == "self-review-1"
    assert "Review Basis: " + fields[dd.BASIS] in verified[-1].splitlines()
    assert fields["Report Digests"] == dd.report_digests(verified)
    assert fields["Report Digests"] != dd.report_digests([verified[-1] + "replaced"])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-self-reviewed.md", report))
    for report, said in [
        ("self-review-holding-no-check-of-linked-work", "no Builder Check of linked work, which is required of it"),
        ("self-review-holding-no-check-of-steers", "no Builder Check of steers against the user's messages, which is required of it"),
        ("self-review-holding-no-re-evaluation", "no Builder Check of purpose re-evaluation, which is required of it"),
    ]
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_required_builder_check_missing_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(reviewed(work, fixtures, report), monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-its-purpose-citing-the-lighthouse")
def test_re_evaluation_leaving_out_a_place_the_purpose_cites_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval", "ferry-design-drafted-its-purpose-citing-the-lighthouse")
    assert "its Builder Checks of purpose re-evaluation leave out " + LIGHTHOUSE in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "builder-checks-required")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-its-purpose-citing-the-lighthouse",
    "self-review-re-evaluating-the-ferry-and-the-lighthouse")
def test_re_evaluation_covering_each_place_the_purpose_cites_passes(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "self-review-re-evaluating-the-ferry-and-the-lighthouse", "ferry-design-drafted-its-purpose-citing-the-lighthouse")
    assert "- **Entry:** self-review-1" in appended(root, monkeypatch, capsys)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "builder-checks-required")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-self-reviewed", "second-self-review-holding-no-re-evaluation")
def test_later_self_review_of_a_major_version_asks_no_re_evaluation(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval", "ferry-design-drafted-self-reviewed", **{"second-self-review-holding-no-re-evaluation": SECOND})
    assert "- **Entry:** self-review-2" in appended(root, monkeypatch, capsys, SECOND)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-reassessed-after-a-self-review",
    "second-self-review-at-the-next-major-version-holding-no-re-evaluation")
def test_first_self_review_of_a_new_major_version_asks_the_re_evaluation_again(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval", "ferry-design-reassessed-after-a-self-review",
                    **{"second-self-review-at-the-next-major-version-holding-no-re-evaluation": SECOND})
    out = refused(root, monkeypatch, capsys, action, heading, SECOND)
    assert "no Builder Check of purpose re-evaluation, which is required of it" in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-tracing-the-hours")
def test_self_review_tracing_the_mechanism_a_step_names_passes(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "self-review-tracing-the-hours", guide="guide-holding-the-hours-table")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "== check-settled-report %s\n0 problems" % SELF in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param("ferry-self-review-before-approval", "no Trace of the Decision Table at " + FERRY,
        marks=pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")),
    pytest.param("self-review-tracing-the-hours-with-no-outcome",
        "Trace hours-by-season holds no Outcome, which its form requires where the report is a self-review's before the apply",
        marks=pytest.mark.reads("design-script-self-reviewed.md", "self-review-tracing-the-hours-with-no-outcome")),
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_mechanism_untraced_or_traced_out_of_form_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    root = reviewed(work, fixtures, report, guide="guide-holding-the-hours-table")
    assert said in refused(root, monkeypatch, capsys, action, heading)


def after_a_round(work, fixtures, report):
    """-> the root of a project holding the design once its first round's entry stands, that round's report, and the
    self-review given."""
    return reviewed(work, fixtures, report, "ferry-design-drafted-after-its-first-round", **{"review-taken-up-and-stamped": ROUND})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-working-the-rounds-case")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_self_review_after_a_round_working_its_case_and_reading_each_miss_passes(fixtures, work, monkeypatch, capsys):
    root = after_a_round(work, fixtures, "self-review-working-the-rounds-case")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "== check-settled-report %s\n0 problems" % SELF in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-working-the-rounds-case-reading-no-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_reads_leaving_out_a_place_a_miss_names_are_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = after_a_round(work, fixtures, "self-review-working-the-rounds-case-reading-no-guide")
    assert "its Reads leave out %s, a place a Miss of the phase names" % FERRY in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param("ferry-self-review-before-approval", "no Builder Check of worked case, which is required of it",
        marks=pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")),
    pytest.param("self-review-working-the-rounds-cause-alone",
        "its Builder Checks of worked case leave out `%s § Findings [Finding: reviewer-1-last-crossing-in-winter]`" % ROUND,
        marks=pytest.mark.reads("design-script-self-reviewed.md", "self-review-working-the-rounds-cause-alone")),
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_self_review_after_a_round_working_no_case_of_its_change_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(after_a_round(work, fixtures, report), monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-design-with-means-for-objective", "ferry-self-review-structural-stop")
def test_structural_stop_explains_absent_goal_judgments(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-structural-stop", design="ferry-design-with-means-for-objective")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_new_full_self_review_requires_goal_judgments(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-report")
    assert "a full pre-approval review holds no goal judgments" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-unexplained-stop")
def test_stopped_self_review_requires_a_structural_finding(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-unexplained-stop")
    assert "a structural stop needs a marked finding" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_entered_self_review_does_not_acquire_a_later_table(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    appended(root, monkeypatch, capsys)
    (root / "docs/guide.md").write_text(fixtures["guide-holding-the-hours-table"], encoding="utf-8")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "0 problems" in capsys.readouterr().out


TRACE_FIXTURES = "design-script-self-reviewed.md"


def entered_before_the_table_went(work, fixtures, monkeypatch, capsys):
    """-> the root of a project whose self-review tracing the hours table is entered, the guide's table then taken
    out."""
    root = reviewed(work, fixtures, "self-review-tracing-the-hours", guide="guide-holding-the-hours-table")
    appended(root, monkeypatch, capsys)
    return project(work, fixtures, {"island-guide": "docs/guide.md"})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-tracing-the-hours")
def test_entered_self_review_passes_once_the_table_it_traces_is_gone(fixtures, work, monkeypatch, capsys):
    root = entered_before_the_table_went(work, fixtures, monkeypatch, capsys)
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.reports("--check-settled-report", "traces-name-their-paths")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "entered-ferry-review-missing-the-recorded-table", "self-review-tracing-the-hours")
def test_recorded_mechanism_still_required_after_source_changes(fixtures, work, monkeypatch, capsys):
    root = entered_before_the_table_went(work, fixtures, monkeypatch, capsys)
    project(work, fixtures, {"entered-ferry-review-missing-the-recorded-table": SELF})
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 1
    assert "no Trace of the Decision Table at " + FERRY in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-missing-directional-reason")
def test_fresh_review_owes_a_directional_reason(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "self-review-missing-directional-reason")
    assert "missing directional reason for goal" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--check-settled-report", "report-in-its-form")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "entered-ferry-goal-only-review", "self-review-tracing-the-hours")
def test_entered_goal_only_review_keeps_its_form(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "self-review-tracing-the-hours", guide="guide-holding-the-hours-table")
    appended(root, monkeypatch, capsys)
    (root / SELF).write_text(fixtures["entered-ferry-goal-only-review"], encoding="utf-8")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "0 problems" in capsys.readouterr().out


def trace_context(*, proving=False):
    return {"entry": "self-review-3", "logged": True, "applied": True, "proving": proving, "rule": str}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-owing-the-season-table")
def test_no_baseline_checks_the_current_review_evidence(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "applied-ferry-review-owing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    monkeypatch.setattr(design_documents_earlier, "last_commit", lambda root: None)
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: ("", []))
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and "no Trace of the Decision Table at " + FERRY in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("review, said", [
    pytest.param(review, said, marks=pytest.mark.reads("design-script-self-reviewed.md", review)) for review, said in [
        ("applied-ferry-review-its-construct-choice-naming-none",
         "Builder Check hours-table holds no Construct, which its form requires where its Kind is construct choice"),
        ("applied-ferry-review-its-construct-choice-naming-a-table",
         "the Construct field holds a value its type does not allow: a table"),
    ]
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
def test_construct_choice_naming_no_construct_is_reported(fixtures, work, monkeypatch, capsys, action, heading, review, said):
    root = reviewed(work, fixtures, review, design="ferry-design-applying", guide="guide-holding-the-hours-table")
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: ("", []))
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports("--check-settled-report", "report-in-its-form")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-its-construct-choice-naming-none")
def test_construct_choice_stamped_before_the_field_is_not_asked_for_it(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "applied-ferry-review-its-construct-choice-naming-none",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 1
    assert "holds no Construct" in capsys.readouterr().out
    monkeypatch.chdir(root)
    stamped_as_earlier(root, "self-review")
    # it still reports what else the review owes
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 1
    assert "holds no Construct" not in capsys.readouterr().out


def appended_with_no_baseline(work, fixtures, monkeypatch, capsys, output):
    """-> (the project's root, the report's text) of an applied review stamped and logged with no commit to read its
    change against, its run of the tests giving the output."""
    root = reviewed(work, fixtures, "applied-ferry-review-tracing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    monkeypatch.setattr(design_documents_earlier, "last_commit", lambda root: None)
    applied_evidence(root, SELF, fixtures["ferry-season-assignment"])
    # Isolate the trace and append contract from unrelated project checks.
    monkeypatch.setattr(design_documents_show_replacements, "self_review_output", lambda *args: "exit 0\n")
    monkeypatch.setattr(design_documents_tests_run, "tests_run", lambda *args, **kwargs: (output, []))
    appended(root, monkeypatch, capsys)
    return root, (root / SELF).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-tracing-the-season-table")
@pytest.mark.reads("audit-case-evidence.md", "ferry-season-assignment")
def test_trace_selection_made_with_no_baseline_is_recorded_as_partial(fixtures, work, monkeypatch, capsys):
    root, stamped = appended_with_no_baseline(work, fixtures, monkeypatch, capsys, "exit 0\n")
    assert '"complete": false' in stamped


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-tracing-the-season-table")
@pytest.mark.reads("audit-case-evidence.md", "ferry-season-assignment")
def test_rechecking_a_partial_trace_selection(fixtures, work, monkeypatch, capsys):
    root, stamped = appended_with_no_baseline(work, fixtures, monkeypatch, capsys, "exit 0\n")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0


@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-tracing-the-season-table", "historical-field-in-command-output")
@pytest.mark.reads("audit-case-evidence.md", "ferry-season-assignment")
def test_command_output_holding_a_line_like_a_field_is_kept_verbatim(fixtures, work, monkeypatch, capsys):
    output = fixtures["historical-field-in-command-output"]
    root, stamped = appended_with_no_baseline(work, fixtures, monkeypatch, capsys, output)
    assert output in stamped


@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-tracing-the-season-table", "historical-field-in-command-output")
@pytest.mark.reads("audit-case-evidence.md", "ferry-season-assignment")
def test_rechecking_output_with_a_field_line(fixtures, work, monkeypatch, capsys):
    output = fixtures["historical-field-in-command-output"]
    root, stamped = appended_with_no_baseline(work, fixtures, monkeypatch, capsys, output)
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0


APPLY, FIRST_REVIEW, EDIT = ("apply", 1, {}), ("self-review", 1, {}), ("user-edit", 1, {})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("before, missing", [
    pytest.param([APPLY], True, id="the-applys-first", marks=pytest.mark.reports),
    pytest.param([APPLY, FIRST_REVIEW], False, id="after-the-first", marks=pytest.mark.passes),
    pytest.param([APPLY, FIRST_REVIEW, EDIT], False, id="after-the-first-and-an-edit", marks=pytest.mark.passes),
])
@pytest.mark.reads("design-script-self-reviewed.md", "old-guide-review-reading-the-ferry-alone")
def test_self_review_after_the_first_of_an_apply_owes_the_traces_of_its_reads_alone(fixtures, before, missing):
    report = dd.read_report(dd.REPORT_TITLE + "\n\n" + fixtures["old-guide-review-reading-the-ferry-alone"])
    problems = dd.trace_problems(report, trace_context(proving=dd.is_pass(before)))
    assert problems == ([("Traces", "no Trace of the Decision Table at " + LIGHTHOUSE)] if missing else [])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("case, missing", [
    pytest.param("old-guide-review-tracing-both-tables", False, marks=[pytest.mark.passes,
                 pytest.mark.reads(TRACE_FIXTURES, "old-guide-review-tracing-both-tables")]),
    pytest.param("old-guide-review-missing-one-table", True, marks=[pytest.mark.reports,
                 pytest.mark.reads(TRACE_FIXTURES, "old-guide-review-missing-one-table")]),
    pytest.param("old-guide-review-naming-no-construct", False, marks=[pytest.mark.passes,
                 pytest.mark.reads(TRACE_FIXTURES, "old-guide-review-naming-no-construct")]),
])
def test_older_construct_choice_establishes_individual_mechanisms(fixtures, case, missing):
    report = dd.read_report(dd.REPORT_TITLE + "\n\n" + fixtures[case])
    problems = dd.trace_problems(report, trace_context(proving=True))
    assert problems == ([("Traces", "no Trace of the Decision Table at " + LIGHTHOUSE)] if missing else [])


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("evidence, supplied, missing", [
    pytest.param("guide-review-with-an-owed-ferry-path", "guide-review-tracing-both-ferry-paths", False,
                 marks=[pytest.mark.passes, pytest.mark.reads(TRACE_FIXTURES, "guide-review-with-an-owed-ferry-path",
                                                             "guide-review-tracing-both-ferry-paths")]),
    pytest.param("guide-review-with-an-owed-ferry-path", "guide-review-missing-the-weekend-path", True,
                 marks=[pytest.mark.reports, pytest.mark.reads(TRACE_FIXTURES, "guide-review-with-an-owed-ferry-path",
                                                              "guide-review-missing-the-weekend-path")]),
    pytest.param("guide-review-with-an-empty-selection", "guide-review-missing-the-weekend-path", False,
                 marks=[pytest.mark.passes, pytest.mark.reads(TRACE_FIXTURES, "guide-review-with-an-empty-selection",
                                                             "guide-review-missing-the-weekend-path")]),
    pytest.param("guide-review-quoting-another-selection", "guide-review-missing-the-weekend-path", False,
                 marks=[pytest.mark.passes, pytest.mark.reads(TRACE_FIXTURES, "guide-review-quoting-another-selection",
                                                             "guide-review-missing-the-weekend-path")]),
])
def test_entered_applied_path_evidence(fixtures, evidence, supplied, missing):
    text = dd.with_script_output(dd.REPORT_TITLE + "\n\n" + fixtures[supplied], fixtures[evidence])
    problems = dd.trace_problems(dd.read_report(text), trace_context())
    assert problems == ([("Traces", "the Trace of the Decision Table at " + FERRY + " leaves out a path: false")]
                        if missing else [])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--stamp-settled-report", "--log-entry")
@pytest.mark.passes("--stamp-settled-report", "activity-evidence-complete")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-proposal-self-review")
def test_self_review_binds_the_proposal_before_drafting(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-proposal-self-review", design="ferry-proposal")
    assert "Review Basis:** proposal:" in appended(root, monkeypatch, capsys)
    assert "Review Basis: proposal:" in (root / SELF).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-log.md", "ferry-proposal")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-structural-stop")
def test_absent_steps_cannot_stop_a_proposal_at_structure(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-structural-stop", design="ferry-proposal")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 1
    assert "proposal has no steps" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.parametrize("case", ["post", "stale", "proposal", "incomplete", "complete", "later reading"])
def test_local_diagnosis_still_needs_an_answer(case):
    local = (dd.DESIGN_REASSESSMENT, 1, {"Reach": "within agreement", "Diagnosis": "first.md"})
    def round_entries(n, stage):
        name = "independent-review-" + str(n)
        launch = dict(dd.activity_fields(name, ["self-review-" + str(n), "digest"]))
        launch.update({"Entry": "review-started-" + str(n), dd.BASIS: stage + ":digest"})
        return [("review-started", n, launch), (dd.REVIEWS[0], n, {"Entry": name, "Led To": "changing"})]

    post = dict(dd.activity_fields("post-apply-review-1", ["self-review-1", "digest"]),
                Entry="review-started-3")
    history = [("review-started", 3, post), (dd.REVIEWS[1], 1, {"Entry": "post-apply-review-1"}),
               ("entered", 2, {"Entry": "entered-2", "Reason": "sent back"})]
    proposal = history + [local] + round_entries(1, "proposal")
    stale = proposal + round_entries(2, "steps")
    reading = ("self-review", 2, dict(dd.activity_fields("self-review-2", "digest"),
                                     Entry="self-review-2", **{dd.BASIS: "steps:digest"}))
    steps = proposal + [reading] + round_entries(2, "steps")
    entries = {"post": [local] + history, "stale": stale, "proposal": proposal,
               "incomplete": steps, "complete": steps,
               "later reading": steps[:-1] + [("self-review", 3, {"Entry": "self-review-3"})] + steps[-1:]}[case]
    expected = [] if case in ("complete", "later reading") else ["first.md"]
    assert dd.diagnoses_due(entries, len(entries), lambda e: case != "incomplete") == expected


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def test_diagnosis_withdraws_the_prior_reading():
    local = (dd.DESIGN_REASSESSMENT, 1, {"Reach": "within agreement", "Diagnosis": "first.md"})
    reading = ("self-review", 2, dict(dd.activity_fields("self-review-2", "digest"), Entry="self-review-2"))
    assert dd.reading_before([reading, local], "self-review") == (None, None)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("mislinked", [True, False])
def test_answer_identifies_its_source(mislinked):
    first, second = ("first.md", "warning"), ("second.md", "warning")
    design = ".ai/plans/design-specs/ferry-times-in-the-guide.md"
    sources = [("independent-review-1", [first]), ("independent-review-2", [second])]
    def check(entry, result):
        return {"Kind": "applied issue", "Check": entry + "--1", "Result": result,
                "Places Checked": dd.cite((design, "Design Log Entries", "Entry: " + entry))}
    earlier = check(sources[0][0], "verified first case now emits its warning")
    current = check(sources[1][0], "open second case uncertain")
    if mislinked:
        with pytest.raises(ValueError, match="unknown applied issue"):
            list(dd.applied_answers(design, sources, [dict(current, Check=earlier["Check"])]))
    else:
        verified, pending = dd.applied_answers(design, sources, [earlier, current])
        assert verified[0] == first and pending[0] == second


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("case", ["partial", "open", "missing", "resolved"])
def test_open_issue_survives_a_verified_sibling(case):
    first, second = ("first.md", "warning"), ("second.md", "warning")
    verified = (first, "verified first case now emits its warning")
    pending = (second, "open second case uncertain")
    if case in ("partial", "missing"):
        with pytest.raises(ValueError, match="missing applied issue"):
            dd.issues_after_pass({first, second}, [verified]) if case == "partial" else dd.issues_after_pass({second}, [])
    elif case == "open":
        assert dd.issues_after_pass({first, second}, [verified, pending]) == {second}
    else:
        assert not dd.issues_after_pass({second}, [(second, "verified second case emits its warning")])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("complete", [True, False])
def test_apply_after_settlement(complete):
    retained = {("review.md", "first"), ("review.md", "second")}
    answer = ["apply", "review.md", "first", "verified", "warning seen",
              "review.md", "second", "open", "needs the actual file"]
    if complete:
        assert dd.issues_at_apply(retained, answer) == {("review.md", "second")}
    else:
        with pytest.raises(ValueError, match="missing applied issue"):
            dd.issues_at_apply(retained, answer[:5])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("logged", [False, True])
@pytest.mark.parametrize("standing, retained, error", [
    (True, set(), None), (False, set(), "standing plan"),
    (True, {("earlier.md", "warning")}, "missing applied issue"),
])
def test_return_after_apply_choice(logged, standing, retained, error):
    choice = dd.activity_data(dict(dd.activity_fields("step-back-1", "apply")))["value"]
    if error:
        with pytest.raises(ValueError, match=error):
            dd.step_back_answer(choice, standing, retained, logged)
    else:
        assert dd.step_back_answer(choice, standing, retained, logged) == ("apply", set())


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("logged, standing", [(True, True), (False, True), (False, False), (True, False)])
def test_approval_with_no_application(logged, standing):
    if standing:
        assert dd.step_back_answer("approved", standing, set(), logged) == ("approved", set())
    else:
        with pytest.raises(ValueError):
            dd.step_back_answer("approved", standing, set(), logged)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("logged", [False, True])
@pytest.mark.parametrize("state, reason", [("verified partly", "needs proof"), ("verified", " "), ("open now", "missing")])
def test_apply_state_is_a_whole_value(logged, state, reason):
    with pytest.raises(ValueError, match="invalid Apply state"):
        dd.step_back_answer(["apply", "earlier.md", "warning", state, reason], True,
                            {("earlier.md", "warning")}, logged)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("sequence, error", [
    ("sae", None), ("sea", None), ("ase", "missing applied issue"),
    ("ae", "unmatched reading"), ("sare", "unmatched reading"),
])
def test_pass_boundary_is_its_logged_start(sequence, error):
    events = {"s": ("applied-reading", "applied-reading-1", "self-review-4", []),
              "a": ("settlement", ("independent-review-2", [("r.md", "warning")]), None, []),
              "r": ("applied-reading", "applied-reading-2", "self-review-4", []),
              "e": ("self-review", ("self-review-4", []), "applied-reading-1", [])}
    history = [events[k] for k in sequence]
    if error:
        with pytest.raises(ValueError, match=error):
            dd.replay_apply(set(), "apply", history, DESIGN, [])
    else:
        assert dd.replay_apply(set(), "apply", history, DESIGN, []) == {("r.md", "warning")}


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def test_approval_requires_earlier_issues_to_be_resolved():
    issue = ("settlement", ("independent-review-2", [("r.md", "warning")]), None, [])
    approval = ("approval", "result-reviewed-1", None, [])
    with pytest.raises(ValueError, match="unresolved applied issues"):
        dd.replay_apply(set(), "apply", [issue, approval], DESIGN, [])
    assert dd.replay_apply(set(), "apply", [approval, issue], DESIGN, []) == {("r.md", "warning")}


# The expected bytes use LF regardless of the line endings supplied.
@pytest.mark.parametrize("break_at", ["\n", "\r\n", "\r"])
def test_accepted_reports_use_lf(break_at):
    assert dd.report_digests(["first" + break_at + "second"]) == hashlib.sha256(b"first\nsecond").hexdigest()


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def test_empty_apply_is_a_scalar():
    with pytest.raises(ValueError, match="invalid Apply decision"):
        dd.issues_at_apply(set(), ["apply"])


from .test_suite_review import unsuccessful, with_runner


def restart_inputs(test):
    return with_runner(pytest.mark.reads("design-script-test-sets.md", "guide-set-tests")(
        pytest.mark.reads("design-script-log.md", "ferry-before-return", "ferry-source-post-apply-review",
                          "ferry-completed-pass-1")(test)))


def completed(fixtures, root, text, number):
    key = "self-review-" + str(number)
    body = fixtures["ferry-completed-pass-" + str(number)].replace("<answers>", "")
    stamp = dd.report_stamp(body)
    path = dd.report_file(root / DESIGN, "self-review", number)
    path.write_text(body, encoding="utf8")
    fields = [("Model", "a model"), ("Effort", "medium"), ("Design Flaws", "0"),
              ("Implementation Flaws", "0"), ("Nits", "0"), ("Dropped", "0"),
              *dd.activity_fields(key, stamp), ("Report Digests", dd.report_digests([body]))]
    return dd.with_entry(text, "self-review", fields)[0]


def before_return(fixtures, work, failed):
    from .test_suite_review import applied
    root = applied(work, fixtures, design="ferry-before-return", report=failed)
    text = spec_text.read(root / DESIGN)
    first = fixtures["ferry-completed-pass-1"]
    first_path = dd.report_file(root / DESIGN, "self-review", 1)
    first_path.parent.mkdir(exist_ok=True, parents=True)
    first_path.write_text(first, encoding="utf8")
    text = text.replace("<first>", dd.report_digests([first]))
    prior = REPORTS + "/post-apply-review/1.md"
    old = fixtures["ferry-source-post-apply-review"]
    old = dd.with_report_stamp(old, "2026-01-01T00:00:06Z sha256:0011223344556677")
    (root / prior).parent.mkdir(exist_ok=True, parents=True)
    (root / prior).write_text(old, encoding="utf8")
    text = text.replace("<digest>", dd.report_digests([old]))
    issue, = dd.last_words(dd.read_report(old))
    choice = ["apply", prior, issue, "verified", "the corrected guide records the sailing"]
    for kind, data in [("frame-agreed", []), ("drafting-finished", []),
                       ("entered", [("Reason", "sent back to the step back")]),
                       ("step-back", []),
                       ("step-back-choice", dd.activity_fields("step-back-1", choice)),
                       ("plan-approval", [("Approval", "approved and apply")]),
                       ("apply-authorized", []), ("apply", []),
                       ("applied-reading", dd.activity_fields("self-review-2", "step-back-choice-1"))]:
        text, _ = dd.with_entry(text, kind, data)
    return root, text


@restart_inputs
@pytest.mark.reads("design-script-log.md", "ferry-failed-at-reading-2")
@pytest.mark.parametrize("finished", [False, pytest.param(True, marks=pytest.mark.reads("design-script-log.md", "ferry-completed-pass-2"))])
def test_fixes_are_proved_only_after_the_return_pass_finishes(fixtures, work, finished):
    root, text = before_return(fixtures, work, "ferry-failed-at-reading-2")
    if finished:
        text = completed(fixtures, root, text, 2)
    assert bool(dd.proving_fixes(dd.log_entries(text))) == finished


def failed_pass(fixtures, work, monkeypatch, capsys, failed):
    root, text = before_return(fixtures, work, failed)
    text = completed(fixtures, root, text, 2)
    (root / DESIGN).write_text(text, encoding="utf8")
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "history-started"]) == 0
    text, _ = dd.with_entry(spec_text.read(root / DESIGN), "applied-reading",
                            dd.activity_fields("self-review-3", "step-back-choice-1"))
    (root / DESIGN).write_text(text, encoding="utf8")
    return unsuccessful(fixtures, work, monkeypatch, capsys, root, failed)


@restart_inputs
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-log.md", "ferry-completed-pass-2", "ferry-failed-at-reading-1")
def test_a_failed_pass_cannot_answer_an_unmatched_reading(fixtures, work, monkeypatch, capsys):
    root, _, _ = failed_pass(fixtures, work, monkeypatch, capsys, "ferry-failed-at-reading-1")
    before = (root / DESIGN).read_bytes()
    status = acted(monkeypatch, root, dd.log_entry, [DESIGN, "self-review", "Model=a model", "Effort=medium"])
    assert status == 1 and "unmatched reading" in capsys.readouterr().out
    assert (root / DESIGN).read_bytes() == before


def logged_failure(test):
    test = pytest.mark.reads("design-script-log.md", "ferry-completed-pass-2", "ferry-failed-at-reading-2")(test)
    test = pytest.mark.action("--log-entry", "--stamp-settled-report")(test)
    return restart_inputs(test)


def restarted(fixtures, work, monkeypatch, capsys):
    root, path, receipt = failed_pass(fixtures, work, monkeypatch, capsys, "ferry-failed-at-reading-2")
    status = acted(monkeypatch, root, dd.log_entry, [DESIGN, "self-review", "Model=a model", "Effort=medium"])
    if status:
        pytest.fail("could not record the completed unsuccessful pass")
    return root, path, receipt


def recover(root):
    return dd.applied_history(root, DESIGN, "step-back-choice-1", spec_text.read(root / DESIGN))


@logged_failure
@pytest.mark.parametrize("case, error", [
    ("absent", "missing settlement evidence"),
    pytest.param("changed", "changed settlement evidence",
                 marks=pytest.mark.reads("design-script-searched.md", "post-apply-review-taken-up-searching-the-operative-files-alone")),
    pytest.param("issue", "changed issue evidence", marks=pytest.mark.reads("design-script-log.md", "ferry-failed-at-reading-1")),
    ("receipt", "missing failure receipt"),
    ("tampered", "failure receipt mismatch"),
])
def test_restarted_history_requires_the_original_evidence(fixtures, work, monkeypatch, capsys, case, error):
    root, path, receipt = restarted(fixtures, work, monkeypatch, capsys)
    prior = root / REPORTS / "post-apply-review/1.md"
    if case == "absent":
        prior.unlink()
    elif case == "changed":
        other = fixtures["post-apply-review-taken-up-searching-the-operative-files-alone"]
        prior.write_text(dd.with_report_stamp(other, dd.report_stamp(spec_text.read(prior))), encoding="utf8")
    elif case == "issue":
        project(work, fixtures, {"ferry-failed-at-reading-1": path})
    elif case == "receipt":
        receipt.unlink()
    else:
        receipt.write_bytes(receipt.read_bytes()[1:])
    with pytest.raises(ValueError, match=error):
        recover(root)


@logged_failure
@pytest.mark.passes("--log-entry")
@pytest.mark.reports("--stamp-settled-report")
def test_a_failed_pass_records_its_issue(fixtures, work, monkeypatch, capsys):
    root, path, receipt = restarted(fixtures, work, monkeypatch, capsys)
    kind, number, fields = dd.log_entries(spec_text.read(root / DESIGN))[-1]
    assert (kind, number) == ("self-review", 3)
    assert fields["Implementation Flaws"] == "1"
    assert fields["Report Digests"] == dd.report_digests([spec_text.read(root / path)])
    assert dd.activity_data(fields) == {"subject": "self-review-3", "value": "failed:" + spec_text.read(receipt)}


@logged_failure
def test_a_restart_retains_the_failed_pass_issue(fixtures, work, monkeypatch, capsys):
    root, _, _ = restarted(fixtures, work, monkeypatch, capsys)
    due, passed, history = recover(root)
    source = history[-1][1]
    assert source[1] and not passed and due == set(source[1])


@logged_failure
@pytest.mark.reads("design-script-log.md", "ferry-completed-pass-4")
def test_a_later_completed_pass_clears_the_issue(fixtures, work, monkeypatch, capsys):
    root, _, _ = restarted(fixtures, work, monkeypatch, capsys)
    text, _ = dd.with_entry(spec_text.read(root / DESIGN), "applied-reading",
                            dd.activity_fields("self-review-4", "step-back-choice-1"))
    text = completed(fixtures, root, text, 4)
    (root / DESIGN).write_text(text, encoding="utf8")
    due, passed, _ = recover(root)
    assert not due and passed


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("kind", [
    pytest.param(kind, marks=pytest.mark.reads("design-script-log.md", "ferry-source-" + kind))
    for kind in sorted(dd.HISTORICAL_TRIAGES)
])
@pytest.mark.parametrize("case", ["missing", "open", "lost"])
@pytest.mark.reads("design-script-log.md", "ferry-triage-log")
def test_apply_replays_earlier_triage_as_only_source(fixtures, work, kind, case):
    name = kind + "-1"
    path = dd.report_file(work / DESIGN, kind, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    report = fixtures["ferry-source-" + kind]
    stamp = "2026-01-01T00:00:00Z " + dd.report_hash(work, report, [])
    body = dd.with_report_stamp(report, stamp)
    path.write_text(body, encoding="utf8")
    key, = dd.last_words(dd.read_report(body))
    pair = (path.relative_to(work).as_posix(), key)
    text = fixtures["ferry-triage-log"]
    text, _ = dd.with_entry(text, kind, [("Implementation Flaws", "1")])
    text, _ = dd.with_entry(text, "step-back", [])
    def candidate(value):
        return dd.with_entry(text, "step-back-choice", dd.activity_fields("step-back-1", value))[0]

    def due(saved):
        return dd.applied_history(work, DESIGN, "step-back-choice-1", saved)[0]

    if case == "missing":
        with pytest.raises(ValueError, match="missing applied issue"):
            due(candidate("apply"))
        return
    pending = candidate(["apply", *pair, "open", "check the crossing"])
    assert due(pending) == {pair}
    saved = work / DESIGN
    saved.parent.mkdir(parents=True, exist_ok=True)
    saved.write_text(pending, encoding="utf8")
    if case == "open":
        assert due(spec_text.read(saved)) == {pair}
        return
    path.unlink()
    with pytest.raises(ValueError, match="missing settlement evidence"):
        due(spec_text.read(saved))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("required", [["true"], ["true, notify", "true, notify, then log"]], ids=["unique", "collect"])
def test_a_longer_row_cannot_stand_for_a_required_path(required):
    trace = {"Mechanism": FERRY, "Paths": [{"Path": "true, notify, then log", "Result": "The operator logs the notice."}]}
    report = {"records": {"Traces": [trace]}}
    selected = [([dd.place_of(FERRY)], "Decision Table", required)]
    problems = dd.trace_problems(report, {"trace_selection": selected, "rule": str})
    assert problems == [("Traces", "the Trace of the Decision Table at " + FERRY + " leaves out a path: " + required[0])]
