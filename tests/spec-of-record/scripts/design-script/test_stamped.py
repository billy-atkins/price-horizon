"""A check's settled report validated apart and stamped, and its entry appended only where the report holds a stamp
current with it."""
import pytest

from design_script_set import DESIGN, TRIAGE, acted, audit_response, design_documents as dd, held, project, returned_audit

pytestmark = [pytest.mark.reads("design-script-designs.md", "ferry-design-applying")]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_report_whose_checks_pass_is_stamped(fixtures, work, monkeypatch, capsys):
    root = returned_audit(work, fixtures, monkeypatch, "audit-report-finding-nothing")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    text = (root / TRIAGE).read_text(encoding="utf-8")
    assert "== stamp-settled-report %s\n**Validated:** " % TRIAGE in capsys.readouterr().out
    assert dd.report_stamp(text) is not None
    design = (root / DESIGN).read_text(encoding="utf-8")
    assert dd.stamp_problems(root, design, "audit-triaged", dd.log_entries(design), root / TRIAGE) == []


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-stamped-only-where-its-checks-pass]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--stamp-settled-report", "report-stamped-only-where-its-checks-pass")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.reads("design-script-reports.md", "audit-report-stamped-ending-otherwise")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_report_a_check_reports_is_not_stamped_and_its_stamp_cleared(fixtures, work, monkeypatch, capsys):
    root = returned_audit(work, fixtures, monkeypatch, "audit-report-stamped-ending-otherwise")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 1
    out = capsys.readouterr().out
    assert "== stamp-settled-report, not stamped " + TRIAGE in out and "its Settlement's Ending is neither `its own settling`" in out
    assert dd.report_stamp((root / TRIAGE).read_text(encoding="utf-8")) is None


@pytest.mark.action("--stamp-settled-report")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "walkers-notes")
def test_file_that_is_no_report_in_a_designs_folder_is_refused(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-applying": DESIGN, "walkers-notes": "docs/notes.md"})
    before = held(root)
    assert acted(monkeypatch, root, dd.stamp_settled_report, "docs/notes.md") == 2
    assert "--stamp-settled-report takes a check's report at its path in a design's folder" in capsys.readouterr().err
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "entry-names-a-stamped-report")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_entry_naming_a_report_stamped_and_unchanged_is_appended(fixtures, work, monkeypatch, capsys):
    root = returned_audit(work, fixtures, monkeypatch, "audit-report-finding-nothing")
    if acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE):
        pytest.fail("could not prepare the stamped triage")
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    assert "**Entry:** audit-triaged-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec: specs/methodology/rule-checks/when-an-entry-is-appended.md § When an Entry Is Appended § Script Checks [Name: entry-names-a-stamped-report]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("report, said", [
    pytest.param(report, said, marks=pytest.mark.reads("design-script-reports.md", report))
    for report, said in [
        ("audit-report-finding-nothing", "holds no stamp"),
        ("audit-report-holding-a-stale-stamp", "holds a stamp no longer current with it and the files it takes in"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-settled.md", "audit-run-noticing-nothing")
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_entry_naming_a_report_unstamped_or_stale_is_refused(fixtures, work, monkeypatch, capsys, report, said):
    root = returned_audit(work, fixtures, monkeypatch, report)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 1
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and said in out and held(root) == before
