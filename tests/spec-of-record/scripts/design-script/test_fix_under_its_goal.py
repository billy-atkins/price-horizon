"""A tertiary fix the user approves under a goal the design holds: a finding landing on it reads as primary, its line
starting again as one under widened goals does, and a Settlement approving a fix so is refused where its Required By
names no goal. Each project is the ferry design after its first round, the round's report given."""
import pytest

from design_script_set import DESIGN, REPORTS, acted, design_documents as dd, held, project

FIRST, SECOND = REPORTS + "/adversarial-review/1.md", REPORTS + "/adversarial-review/2.md"
UNDER = "review-taken-up-and-stamped-approving-its-fix-under-its-goal"


def rounds(work, fixtures, first, second=None):
    """-> the root of a project holding the guide, the design after its first round, that round's report given and,
    where given, the second round's."""
    placed = {"island-guide": "docs/guide.md", "ferry-design-drafted-after-its-first-round": DESIGN, first: FIRST}
    if second:
        placed[second] = SECOND
    return project(work, fixtures, placed)


# @canon-spec specs/methodology/working-files/main.md § A Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", UNDER,
                   "second-review-taken-up-stating-primary")
def test_finding_landing_on_a_fix_approved_under_its_goal_is_primary(fixtures, work, monkeypatch, capsys):
    root = rounds(work, fixtures, UNDER, "second-review-taken-up-stating-primary")
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 0
    assert "== check-settled-report %s\n0 problems" % SECOND in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/main.md § A Check's Report § Script Checks [Name: orders-follow-their-lineage]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round", UNDER,
                   "second-review-taken-up-landing-on-the-first")
def test_finding_landing_on_a_fix_approved_under_its_goal_stating_secondary_is_reported(fixtures, work, monkeypatch, capsys):
    root = rounds(work, fixtures, UNDER, "second-review-taken-up-landing-on-the-first")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, SECOND) == 1
    out = capsys.readouterr().out
    assert "where its lineage gives primary" in out and "a fix the user approved under its goal" in out and held(root) == before


# @canon-spec specs/methodology/working-files/main.md § A Check's Report § Script Checks [Name: settlements-justified]
@pytest.mark.action("--check-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round",
                   "review-taken-up-approving-its-fix-under-its-goal-required-by-nothing")
def test_fix_approved_under_its_goal_naming_no_goal_is_refused(fixtures, work, monkeypatch, capsys):
    root = rounds(work, fixtures, "review-taken-up-approving-its-fix-under-its-goal-required-by-nothing")
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, FIRST) == 1
    out = capsys.readouterr().out
    assert "holds User Decision approved under its goal, where its Required By names no goal to make the fix under" in out
    assert held(root) == before
