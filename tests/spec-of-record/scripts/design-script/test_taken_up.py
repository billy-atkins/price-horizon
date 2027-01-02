"""A report once taken up, and what the builder does after: no check then reads a cold part against the design or
the files, a fault in the builder's parts stays with the builder, and a check cut short by a freeing is logged."""
import pytest

from design_script_set import DESIGN, REPORTS, acted, design_documents as dd, held, project
import spec_text

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide")]
REVIEW = REPORTS + "/independent-review/1.md"
ENTRY = [DESIGN, "independent-review", "Model=a model", "Effort=medium", "Led To=validating"]


def round_settled(work, fixtures, design, report, **more):
    return project(work, fixtures, {"island-guide": "docs/guide.md", design: DESIGN, report: REVIEW, **more})


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-anchored-in-the-design]
@pytest.mark.action("--check-settled-report")
@pytest.mark.passes
@pytest.mark.parametrize("design, report", [
    pytest.param(design, report, marks=pytest.mark.reads("design-script-taken-up.md", design, report))
    for design, report in [
        ("ferry-design-drafted-its-goal-renamed", "review-taken-up-its-goal-renamed-by-the-builder"),
        ("ferry-design-drafted-its-objective-revised", "review-taken-up-its-finding-naming-an-objective"),
    ]
])
def test_finding_stands_though_the_part_it_names_is_gone_from_the_design(fixtures, work, monkeypatch, capsys, design, report):
    root = round_settled(work, fixtures, design, report)
    before = held(root)
    assert acted(monkeypatch, root, dd.check_settled_report, REVIEW) == 0
    assert "== check-settled-report %s\n0 problems" % REVIEW in capsys.readouterr().out and held(root) == before


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-drafted-its-goal-renamed", "review-taken-up-its-goal-renamed-by-the-builder")
def test_a_report_whose_goal_was_renamed_is_stamped(fixtures, work, monkeypatch):
    root = round_settled(work, fixtures, "ferry-design-drafted-its-goal-renamed", "review-taken-up-its-goal-renamed-by-the-builder")
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert dd.report_stamp(spec_text.read(root / REVIEW)) is not None


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-drafted-its-goal-renamed", "review-taken-up-its-goal-renamed-by-the-builder")
def test_entry_of_a_report_whose_finding_names_a_renamed_goal_is_appended_once_stamped(fixtures, work, monkeypatch, capsys):
    root = round_settled(work, fixtures, "ferry-design-drafted-its-goal-renamed", "review-taken-up-its-goal-renamed-by-the-builder")
    if acted(monkeypatch, root, dd.stamp_settled_report, REVIEW):
        pytest.fail("could not stamp the report")
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    assert "- **Entry:** independent-review-1" in capsys.readouterr().out
    assert "- **Entry:** independent-review-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
@pytest.mark.reports
@pytest.mark.action("--check-settled-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-taken-up.md", "review-taken-up-settling-another-finding")
def test_check_settled_report_builders_fault_stays_with_the_builder(fixtures, work, monkeypatch, capsys):
    action, heading = dd.check_settled_report, "== check-settled-report"
    root = round_settled(work, fixtures, "ferry-design-drafted", "review-taken-up-settling-another-finding")
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and "Finding reviewer-1-last-crossing-in-winter is settled by 0 Settlements, not exactly one" in out
    assert "goes back to its cold agent" not in out and held(root) == before


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: findings-settled-once]
@pytest.mark.reports
@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-taken-up.md", "review-taken-up-settling-another-finding")
def test_stamp_settled_report_builders_fault_stays_with_the_builder(fixtures, work, monkeypatch, capsys):
    action, heading = dd.stamp_settled_report, "== stamp-settled-report, not stamped"
    root = round_settled(work, fixtures, "ferry-design-drafted", "review-taken-up-settling-another-finding")
    before = held(root)
    assert acted(monkeypatch, root, action, REVIEW) == 1
    out = capsys.readouterr().out
    assert heading in out and "Finding reviewer-1-last-crossing-in-winter is settled by 0 Settlements, not exactly one" in out
    assert "goes back to its cold agent" not in out and held(root) == before


def cut_short_and_logged(work, fixtures, monkeypatch):
    """-> the root of a project whose freed design has the check the freeing cut short stamped and logged."""
    root = round_settled(work, fixtures, "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing",
                         **{"harbor-dredged-complete": ".ai/plans/design-specs/harbor-dredged.md"})
    assert acted(monkeypatch, root, dd.stamp_settled_report, REVIEW) == 0
    assert acted(monkeypatch, root, dd.log_entry, ENTRY) == 0
    return root


@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_check_cut_short_by_a_freeing_is_logged_at_the_version_its_report_read(fixtures, work, monkeypatch, capsys):
    root = cut_short_and_logged(work, fixtures, monkeypatch)
    assert "**Design Version:** 1.0.1 \\\n    **Model:**" in capsys.readouterr().out
    assert "**Version:** 2.0.0 \\" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-taken-up.md", "ferry-design-freed-of-a-complete-design", "review-taken-up-cut-short-by-a-freeing")
def test_design_logging_a_check_a_freeing_cut_short_is_in_its_form(fixtures, work, monkeypatch):
    assert acted(monkeypatch, cut_short_and_logged(work, fixtures, monkeypatch), dd.check_design_form, DESIGN) == 0
