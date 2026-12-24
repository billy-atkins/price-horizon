"""Each fix the user approves says whether a goal of the design requires it, at whatever order it stands: approved
under its goal where its Required By names the goals, and a fix approved where it names none. No decision changes the
order of a finding landing on a fix, so a line runs on past a fix approved under its goal to its tertiary stop. Each
project is the ferry design after its first round, the round's report given."""
import pytest

from design_script_set import DESIGN, REPORTS, acted, design_documents as dd, held, project

FIRST, SECOND = REPORTS + "/adversarial-review/1.md", REPORTS + "/adversarial-review/2.md"
UNDER = "review-taken-up-and-stamped-approving-its-fix-under-its-goal"
TERTIARY = "review-taken-up-approving-its-tertiary-fix-under-its-goal"
LANDS = "it lands on `%s § Causes [Cause: times-by-season]`" % FIRST


def rounds(work, fixtures, first, second=None):
    """-> the root of a project holding the guide, the design after its first round, that round's report given and,
    where given, the second round's."""
    placed = {"island-guide": "docs/guide.md", "ferry-design-drafted-after-its-first-round": DESIGN, first: FIRST}
    if second:
        placed[second] = SECOND
    return project(work, fixtures, placed)


def reported(monkeypatch, capsys, root, report):
    """-> what --check-settled-report printed of a report it reports, having held that it exits 1 and writes nothing."""
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, report) == 1
    out = capsys.readouterr().out
    assert "== check-settled-report " + report in out and held(root) == before
    return out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("report", [
    pytest.param(UNDER, marks=pytest.mark.reads("design-script-settled.md", UNDER)),
    pytest.param("review-taken-up-holding-fix-approved-required-by-nothing",
                 marks=pytest.mark.reads("design-script-settled.md", "review-taken-up-holding-fix-approved-required-by-nothing")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")
def test_fix_approved_as_its_required_by_gives_passes(fixtures, work, monkeypatch, capsys, report):
    root = rounds(work, fixtures, report)
    assert acted(monkeypatch, root, dd.check_settled_report, FIRST) == 0
    assert "== check-settled-report %s\n0 problems" % FIRST in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-settled.md", report))
    for report, said in [
        ("review-taken-up-approving-its-fix-under-its-goal-required-by-nothing",
         "holds User Decision approved under its goal, where its Required By names no goal to make the fix under"),
        ("review-taken-up-holding-fix-approved-where-a-goal-requires-it",
         "holds User Decision fix approved, where its Required By names the goals: a goal requires its fix, so it is "
         "approved under its goal"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")
def test_fix_approved_against_its_required_by_is_refused(fixtures, work, monkeypatch, capsys, report, said):
    assert said in reported(monkeypatch, capsys, rounds(work, fixtures, report), FIRST)


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", UNDER,
                   "second-review-taken-up-landing-on-the-first")
def test_finding_landing_on_a_fix_approved_under_its_goal_runs_its_line_on(fixtures, work, monkeypatch, capsys):
    root = rounds(work, fixtures, UNDER, "second-review-taken-up-landing-on-the-first")
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 0
    assert "== check-settled-report %s\n0 problems" % SECOND in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.parametrize("first, second, said", [
    pytest.param(UNDER, "second-review-taken-up-stating-primary",
                 "states Order primary, where its lineage gives secondary: %s, whose order is primary" % LANDS,
                 marks=pytest.mark.reads("design-script-settled.md", UNDER, "second-review-taken-up-stating-primary")),
    pytest.param(TERTIARY, "second-review-taken-up-landing-on-the-first",
                 "states Order secondary, where its lineage gives tertiary: %s, whose order is tertiary" % LANDS,
                 marks=pytest.mark.reads("design-script-settled.md", TERTIARY, "second-review-taken-up-landing-on-the-first")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")
def test_finding_landing_on_a_fix_approved_under_its_goal_stating_another_order_is_reported(fixtures, work, monkeypatch, capsys,
                                                                                             first, second, said):
    assert said in reported(monkeypatch, capsys, rounds(work, fixtures, first, second), SECOND)
