"""Audit requests and hand-backs through the design workflow, including refusals that must leave no trace."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd, held,
                               ended_run, project, request_audit, returned_audit)

NEXT = ".ai/tmp/audit-specs/next.md"
APPLYING = "ferry-design-applying"
RUN = "audit-run-noticing-nothing"
REPORT = "audit-report-finding-nothing"
SPECS = request_audit()
CODE = request_audit("code", CODE_RUN)
BYPASS = [DESIGN, "audit-bypass", "Audit=specs"]
TRIAGED = audit_response("audit-triaged")

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide")]


def applying(work, fixtures, design=APPLYING):
    return project(work, fixtures, {design: DESIGN, "island-guide": "docs/guide.md"})


def refused(root, monkeypatch, capsys, entry, reason):
    before = held(root)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.log_entry, entry) == 1
    out = capsys.readouterr().out
    assert "== log-entry, not logged" in out and reason in out
    assert held(root) == before


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_request_before_apply_is_refused(fixtures, work, monkeypatch, capsys):
    refused(applying(work, fixtures, "ferry-design-drafted"), monkeypatch, capsys, SPECS, "outside an apply")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("kind", tuple(dd.HISTORICAL_TRIAGES))
def test_earlier_triage_kinds_are_read_only(fixtures, work, monkeypatch, capsys, kind):
    refused(applying(work, fixtures), monkeypatch, capsys, [DESIGN, kind], "read-only historical triage")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("entry, reason", [
    (request_audit(path=CODE_RUN), "under .ai/tmp/audit-specs/"),
    (request_audit("code", SPECS_RUN), "under .ai/tmp/audit-spec-implementation/"),
    (request_audit(path=".ai/tmp/audit-specs/../elsewhere.md"), "repository-relative"),
    (request_audit(path=".ai/tmp/audit-specs/./next.md"), "repository-relative"),
    (request_audit(path="/tmp/run.md"), "repository-relative"),
    (request_audit(path=".ai/tmp/design-specs/ferry-times-in-the-guide/audit-specs/run.md"), "under .ai/tmp/audit-specs/"),
    (SPECS[:-1], "Settled Sub-scopes must name at least one sub-scope"),
    ([item for item in SPECS if not item.startswith("Audit Kind=")], "Audit Kind"),
    (CODE + ["Settled Sub-scopes=documentation"], "requires Settled Sub-scopes for specs only"),
    (audit_response("audit-failed", 8), "unknown audit Request: audit-requested-8"),
])
def test_invalid_audit_identity_starts_no_run(fixtures, work, monkeypatch, capsys, entry, reason):
    refused(applying(work, fixtures), monkeypatch, capsys, entry, reason)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("key, suffix", [
    pytest.param(RUN, ".md", marks=pytest.mark.reads("design-script-settled.md", RUN)),
    pytest.param("ferry-run-ended-over-documentation", ".assignment.json", marks=pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")),
])
def test_existing_report_or_assignment_reserves_the_destination(fixtures, work, monkeypatch, capsys, key, suffix):
    root = applying(work, fixtures)
    path = (root / SPECS_RUN).with_suffix(suffix)
    project(work, fixtures, {key: path})
    refused(root, monkeypatch, capsys, SPECS, "already exists: " + path.relative_to(root).as_posix())


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("path", [SPECS_RUN, SPECS_RUN.replace("ferry", "Ferry"), SPECS_RUN.removesuffix(".md") + ".txt"])
def test_retry_cannot_reuse_even_an_unwritten_report_or_assignment(fixtures, work, monkeypatch, capsys, path):
    root = applying(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, SPECS) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-interrupted")) == 0
    refused(root, monkeypatch, capsys, request_audit(path=path), "reuses an audit request, report or assignment")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("entry, reason", [
    (request_audit(path=NEXT), "cannot replace outstanding audit-requested-1"),
    (BYPASS, "cannot replace outstanding audit-requested-1"),
    ([DESIGN, "entered", "Reason=sent back"], "cannot leave the apply with audit-requested-1 outstanding"),
    (audit_response("audit-interrupted") + ["Audit=code"], "conflicts with the Audit"),
    (audit_response("audit-failed") + ["Audit Report=" + NEXT], "conflicts with the Audit"),
    (audit_response("audit-completed"), "the audit's run has not ended"),
    (TRIAGED, "requires a completed request awaiting triage"),
])
def test_unanswered_request_must_receive_its_own_outcome(fixtures, work, monkeypatch, capsys, entry, reason):
    root = applying(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, SPECS) == 0
    refused(root, monkeypatch, capsys, entry, reason)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT)
@pytest.mark.parametrize("entry, reason", [
    (request_audit(path=NEXT), "cannot replace outstanding"),
    (BYPASS, "cannot replace outstanding"),
    ([DESIGN, "entered", "Reason=sent back"], "cannot leave the apply"),
    (audit_response("audit-interrupted"), "already has an outcome: audit-completed"),
    (audit_response("audit-completed"), "already has an outcome: audit-completed"),
    (audit_response("audit-failed"), "already has an outcome: audit-completed"),
])
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_returned_report_still_needs_triage(fixtures, work, monkeypatch, capsys, entry, reason):
    root = returned_audit(work, fixtures, monkeypatch, REPORT)
    refused(root, monkeypatch, capsys, entry, reason)


CODE_REPORT = "heron-code-report-complete"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("report, lacking", [
    pytest.param("heron-code-report-its-inventory-alone",
                 "it holds no Review Observations, no Check Evidence Records, no Case Results",
                 marks=pytest.mark.reads("design-script-reports.md", "heron-code-report-its-inventory-alone")),
    pytest.param("heron-code-report-leaving-a-judgment-out", "it holds no Check Evidence Record of Terms defined",
                 marks=pytest.mark.reads("design-script-reports.md", "heron-code-report-leaving-a-judgment-out")),
])
def test_code_report_lacking_what_a_completed_one_holds_is_no_hand_back(fixtures, work, monkeypatch, capsys, report, lacking):
    root = applying(work, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, CODE) == 0
    project(work, fixtures, {report: CODE_RUN})
    refused(root, monkeypatch, capsys, audit_response("audit-completed"), lacking)


def both_returned(work, fixtures, monkeypatch):
    """-> the root of a project whose two requests are both returned, the first one's triage stamped."""
    root = returned_audit(work, fixtures, monkeypatch, REPORT)
    assert acted(monkeypatch, root, dd.log_entry, CODE) == 0
    project(work, fixtures, {CODE_REPORT: CODE_RUN})
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed", 2)) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    return root


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "audit-events-identify-one-run")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT, CODE_REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_stamped_triage_cannot_settle_the_other_completed_request(fixtures, work, monkeypatch, capsys):
    root = both_returned(work, fixtures, monkeypatch)
    refused(root, monkeypatch, capsys, audit_response("audit-triaged", 2), "exact Audit Report of audit-requested-2")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "audit-events-identify-one-run")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT, CODE_REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_request_already_triaged_takes_no_second_triage(fixtures, work, monkeypatch, capsys):
    root = both_returned(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.log_entry, TRIAGED) == 0
    refused(root, monkeypatch, capsys, TRIAGED, "requires a completed request awaiting triage")


def second_request_triaged(fixtures, work, monkeypatch):
    """-> the log entries of a design whose first request failed and whose second supplied the stamped triage."""
    root = applying(work, fixtures)
    for request in [CODE, SPECS]:
        assert acted(monkeypatch, root, dd.log_entry, request) == 0
    project(work, fixtures, {RUN: SPECS_RUN, REPORT: TRIAGE})
    ended_run(root, fixtures)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed", 2)) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-failed")) == 0
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged", 2)) == 0
    return dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_second_request_can_supply_the_first_stamped_triage(fixtures, work, monkeypatch):
    attempts, latest = dd.audit_history(second_request_triaged(fixtures, work, monkeypatch))
    assert list(attempts) == ["audit-requested-1", "audit-requested-2"]
    assert latest["code"].outcome == "audit-failed" and latest["code"].path == CODE_RUN
    assert latest["specs"].entry == "audit-requested-2" and latest["specs"].triage == 1


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: entry-at-the-version-read]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_each_audit_entry_holds_the_fields_of_its_kind(fixtures, work, monkeypatch):
    for kind, number, fields in second_request_triaged(fixtures, work, monkeypatch)[-5:]:
        assert fields["Design Version"] == "1.0.1"
        assert ("Settled Sub-scopes" in fields) == (kind == "audit-requested" and number == 2)
        assert ("Design Flaws" in fields) == (kind == "audit-triaged")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_a_triage_entry_names_its_requests_report(fixtures, work, monkeypatch):
    fields = second_request_triaged(fixtures, work, monkeypatch)[-1][2]
    assert fields["Audit Report"] == SPECS_RUN


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", REPORT)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-ended-over-documentation")
def test_triage_with_no_design_flaws_counts_zero(fixtures, work, monkeypatch):
    fields = second_request_triaged(fixtures, work, monkeypatch)[-1][2]
    assert fields["Design Flaws"] == "0"


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry", "--free-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "ferry-design-applying-naming-an-unfinished-design", "quay-rebuilt-in-progress")
@pytest.mark.reads("design-script-reports.md", CODE_REPORT)
def test_freeing_preserves_a_return_and_an_unanswered_request_without_the_files(fixtures, work, monkeypatch):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying-naming-an-unfinished-design": DESIGN,
                                    "quay-rebuilt-in-progress": ".ai/plans/design-specs/quay-rebuilt.md"})
    for request in [SPECS, CODE]:
        assert acted(monkeypatch, root, dd.log_entry, request) == 0
    project(work, fixtures, {CODE_REPORT: CODE_RUN})
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed", 2)) == 0
    (root / CODE_RUN).unlink()
    (root / ".ai/plans/design-specs/quay-rebuilt.md").unlink()
    assert acted(monkeypatch, root, dd.free_design, DESIGN) == 0
    entries = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))
    assert [kind for kind, _, _ in entries[-2:]] == ["design-reassessment", "entered"]
    attempts, current = dd.audit_history(entries)
    assert not current and list(attempts) == ["audit-requested-1", "audit-requested-2"]
    assert attempts["audit-requested-1"].outcome is None
    assert attempts["audit-requested-2"].outcome == "audit-completed"
    assert attempts["audit-requested-2"].triage is None


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("kind", ["deep", "full"])
def test_a_new_specifications_request_requires_a_valid_selection(work, fixtures, monkeypatch, capsys, kind):
    root = applying(work, fixtures)
    refused(root, monkeypatch, capsys, request_audit(kind=kind),
            "Deep requires" if kind == "deep" else "Audit Kind for specifications")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", "ferry-run-selecting-repeated-rules")
@pytest.mark.reads("design-script-settled.md", RUN)
def test_a_substituted_reading_cannot_complete_the_request(work, fixtures, monkeypatch, capsys):
    root = applying(work, fixtures)
    entry = request_audit(kind="deep") + ["Requested Readings=citation-support"]
    assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    project(work, fixtures, {RUN: SPECS_RUN})
    ended_run(root, fixtures, record="ferry-run-selecting-repeated-rules")
    refused(root, monkeypatch, capsys, audit_response("audit-completed"), "does not match its selection")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
def test_both_positions_survive_a_failure_and_retry(work, fixtures, monkeypatch):
    import json
    root = applying(work, fixtures)
    dd.keep_files(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY, dd.evidence_revision(root))
    requested = [{"kind": "targeted"}, {"kind": "deep", "include": ["all"]}]
    for entry in (request_audit(kind="targeted") + ["Selected Runs=" + json.dumps(requested)],
                  audit_response("audit-failed"), request_audit(path=NEXT, kind="targeted")):
        assert acted(monkeypatch, root, dd.log_entry, entry) == 0
    history = dd.log_entries((root / DESIGN).read_text(encoding="utf-8"))
    attempts, latest = dd.audit_history(history)
    run = latest["specs"]
    assert run.first == attempts["audit-requested-1"].entry
    assert run.position == 0 and run.remaining[0]["reading"]["all"]
    assert run.remaining[0]["scope"] == run.selection[0]["scope"]
