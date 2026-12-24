"""The builder's self-review: the Builder Checks required of it, the script output its stamp writes into it, the
Traces its phase gives it and its reading after a round's change, each action called over a project of fixtures."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, applied_evidence, design_documents as dd, held, project, stamped_as_earlier

SELF, SECOND = REPORTS + "/self-review/1.md", REPORTS + "/self-review/2.md"
ROUND = REPORTS + "/adversarial-review/1.md"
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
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
@pytest.mark.passes("--log-entry")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
def test_self_reviews_entry_is_appended_once_stamped(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval")
    assert "- **Entry:** self-review-1" in appended(root, monkeypatch, capsys)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-self-reviewed.md", report))
    for report, said in [
        ("self-review-holding-no-check-of-linked-work", "no Builder Check of linked work, which is required of it"),
        ("self-review-holding-no-check-of-steers", "no Builder Check of steers against the user's messages, which is required of it"),
        ("self-review-holding-no-re-evaluation", "no Builder Check of problem re-evaluation, which is required of it"),
    ]
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_required_builder_check_missing_is_reported(fixtures, work, monkeypatch, capsys, action, heading, report, said):
    assert said in refused(reviewed(work, fixtures, report), monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-its-problem-citing-the-lighthouse")
def test_re_evaluation_leaving_out_a_place_the_problem_cites_is_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval", "ferry-design-drafted-its-problem-citing-the-lighthouse")
    assert "its Builder Checks of problem re-evaluation leave out " + LIGHTHOUSE in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "builder-checks-required")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-its-problem-citing-the-lighthouse",
    "self-review-re-evaluating-the-ferry-and-the-lighthouse")
def test_re_evaluation_covering_each_place_the_problem_cites_passes(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "self-review-re-evaluating-the-ferry-and-the-lighthouse", "ferry-design-drafted-its-problem-citing-the-lighthouse")
    assert "- **Entry:** self-review-1" in appended(root, monkeypatch, capsys)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "builder-checks-required")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-before-approval")
@pytest.mark.reads("design-script-self-reviewed.md", "ferry-design-drafted-self-reviewed", "second-self-review-holding-no-re-evaluation")
def test_later_self_review_of_a_major_version_asks_no_re_evaluation(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-before-approval", "ferry-design-drafted-self-reviewed", **{"second-self-review-holding-no-re-evaluation": SECOND})
    assert "- **Entry:** self-review-2" in appended(root, monkeypatch, capsys, SECOND)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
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
    assert "no Builder Check of problem re-evaluation, which is required of it" in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: reads-cover-the-misses]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-working-the-rounds-case-reading-no-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", "review-taken-up-and-stamped")
def test_reads_leaving_out_a_place_a_miss_names_are_reported(fixtures, work, monkeypatch, capsys, action, heading):
    root = after_a_round(work, fixtures, "self-review-working-the-rounds-case-reading-no-guide")
    assert "its Reads leave out %s, a place a Miss of the phase names" % FERRY in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: builder-checks-required]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-design-with-means-for-objective", "ferry-self-review-structural-stop")
def test_structural_stop_explains_absent_goal_judgments(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "ferry-self-review-structural-stop", design="ferry-design-with-means-for-objective")
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0
    assert "0 problems" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-report")
def test_new_full_self_review_requires_goal_judgments(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-report")
    assert "a full pre-approval review holds no goal judgments" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-reports.md", "ferry-self-review-unexplained-stop")
def test_stopped_self_review_requires_a_structural_finding(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "ferry-self-review-unexplained-stop")
    assert "a structural stop needs a marked finding" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-self-reviewed.md", "self-review-missing-directional-reason")
def test_fresh_review_owes_a_directional_reason(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "self-review-missing-directional-reason")
    assert "missing directional reason for goal" in refused(root, monkeypatch, capsys, action, heading)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-owing-the-season-table")
def test_no_baseline_checks_the_current_review_evidence(fixtures, work, monkeypatch, capsys, action, heading):
    root = reviewed(work, fixtures, "applied-ferry-review-owing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    monkeypatch.setattr(dd, "last_commit", lambda root: None)
    monkeypatch.setattr(dd, "tests_run", lambda *args, **kwargs: ("", []))
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and "no Trace of the Decision Table at " + FERRY in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.reports
@pytest.mark.parametrize("action, heading", MET)
@pytest.mark.parametrize("now, said", [
    ("", "Builder Check hours-table holds no Construct, which its form requires where its Kind is construct choice"),
    ("    **Construct:** a table \\\n", "the Construct field holds a value its type does not allow: a table"),
])
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-owing-the-season-table")
def test_construct_choice_naming_no_construct_is_reported(fixtures, work, monkeypatch, capsys, action, heading, now, said):
    root = reviewed(work, fixtures, "applied-ferry-review-owing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    report = root / SELF
    report.write_text(report.read_text(encoding="utf-8").replace("    **Construct:** Decision Table \\\n", now), encoding="utf-8")
    monkeypatch.setattr(dd, "tests_run", lambda *args, **kwargs: ("", []))
    assert acted(monkeypatch, root, action, SELF) == 1
    out = capsys.readouterr().out
    assert heading in out and said in out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes("--check-settled-report", "report-in-its-form")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-owing-the-season-table")
def test_construct_choice_stamped_before_the_field_is_not_asked_for_it(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "applied-ferry-review-owing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    report = root / SELF
    report.write_text(report.read_text(encoding="utf-8").replace("    **Construct:** Decision Table \\\n", ""), encoding="utf-8")
    acted(monkeypatch, root, dd.check_settled_report, SELF)
    assert "holds no Construct" in capsys.readouterr().out
    monkeypatch.chdir(root)
    stamped_as_earlier(root, "self-review")
    acted(monkeypatch, root, dd.check_settled_report, SELF)
    assert "holds no Construct" not in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
@pytest.mark.action("--stamp-settled-report", "--log-entry", "--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill")
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-pages-changed.md", "guide-holding-the-hours-table")
@pytest.mark.reads("design-script-self-reviewed.md", "applied-ferry-review-tracing-the-season-table", "historical-field-in-command-output")
@pytest.mark.reads("audit-case-evidence.md", "ferry-season-assignment")
def test_partial_selection_and_verbatim_command_output_survive_append(fixtures, work, monkeypatch, capsys):
    root = reviewed(work, fixtures, "applied-ferry-review-tracing-the-season-table",
                    design="ferry-design-applying", guide="guide-holding-the-hours-table")
    monkeypatch.setattr(dd, "last_commit", lambda root: None)
    report = root / SELF
    applied_evidence(root, SELF, fixtures["ferry-season-assignment"])
    output = fixtures["historical-field-in-command-output"]
    # Isolate the trace and append contract from unrelated project checks.
    monkeypatch.setattr(dd, "self_review_output", lambda *args: "exit 0\n")
    monkeypatch.setattr(dd, "tests_run", lambda *args, **kwargs: (output, []))
    appended(root, monkeypatch, capsys)
    stamped = (root / SELF).read_text(encoding="utf-8")
    assert '"complete": false' in stamped and output in stamped
    assert acted(monkeypatch, root, dd.check_settled_report, SELF) == 0


APPLY, FIRST_REVIEW, EDIT = ("apply", 1, {}), ("self-review", 1, {}), ("user-edit", 1, {})


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: traces-name-their-paths]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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
