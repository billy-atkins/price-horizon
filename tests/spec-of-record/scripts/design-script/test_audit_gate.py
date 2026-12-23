"""Current eligibility at each audit handoff, separate from the history of completed work."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd,
                               held, project, request_audit)

NEXT_CODE = ".ai/tmp/audit-spec-implementation/next.md"
FERRY = ".ai/tmp/audit-specs/ferry.md"
SPECS = request_audit()
CODE = request_audit("code", CODE_RUN)
BYPASS_CODE = [DESIGN, "audit-bypass", "Audit=code"]
BYPASS_SPECS = [DESIGN, "audit-bypass", "Audit=specs"]
APPLYING = "ferry-design-applying"
SETTLED = "ferry-design-applying-its-audit-run"
RUN = "audit-run-noticing-nothing"
READINGS = "ferry-reading-catalog"
pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("search-heron-project.md", "stack-naming-one-code-root", "heron-function")]


def logged(root, monkeypatch, *entries):
    for entry in entries:
        if acted(monkeypatch, root, dd.log_entry, entry):
            pytest.fail(f"cannot prepare gate input {entry}")


def both_owed(work, fixtures, monkeypatch, design=APPLYING):
    root = project(work, fixtures, {design: DESIGN, "island-guide": "docs/guide.md",
                                    "stack-naming-one-code-root": "specs/application/technical/stack.md",
                                    "heron-function": "code/bird.py"})
    logged(root, monkeypatch, [DESIGN, "user-edit", "Places=code/bird.py"])
    return root


def gate(root, monkeypatch, capsys, *due):
    """A gate reports precisely the outstanding types and leaves every input unchanged."""
    before = held(root)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_audits, DESIGN) == int(bool(due))
    out = capsys.readouterr().out
    assert held(root) == before
    for audit in ("code", "specs"):
        assert (f"the {audit} audit," in out) == (audit in due), out
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.parametrize("audit, request_entry, path, scope", [
    ("code", CODE, CODE_RUN, "code"), ("specs", SPECS, SPECS_RUN, "documentation")
])
@pytest.mark.parametrize("stage", [
    "absent", "requested", "prepared",
    pytest.param("written", marks=pytest.mark.reads("design-script-settled.md", RUN)),
    pytest.param("returned", marks=pytest.mark.reads("design-script-settled.md", RUN)),
])
def test_preparation_and_a_report_alone_never_confirm_hand_back(
        fixtures, work, monkeypatch, capsys, audit, request_entry, path, scope, stage):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    logged(root, monkeypatch, BYPASS_SPECS if audit == "code" else BYPASS_CODE)
    if stage != "absent":
        logged(root, monkeypatch, request_entry)
    if stage in ("prepared", "written", "returned"):
        if dd.prepare_audit_assignment(root, [scope], root / path):
            pytest.fail("cannot prepare the assignment for the hand-back case")
    if stage in ("written", "returned"):
        project(work, fixtures, {RUN: path})
    if stage == "returned":
        logged(root, monkeypatch, audit_response("audit-completed"))
    expected = {"absent": "neither run nor bypassed", "returned": path + ": audit-completed, awaiting triage"}
    assert expected.get(stage, "audit-requested-1 " + path + ": outcome unknown") in gate(root, monkeypatch, capsys, audit)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.parametrize("peer_fails", [False, True])
@pytest.mark.parametrize("outcome", ["audit-interrupted", "audit-failed"])
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
def test_bypass_while_waiting_for_retry_rechecks_each_peer(fixtures, work, monkeypatch, capsys, outcome, peer_fails):
    root = both_owed(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, SPECS, audit_response(outcome))
    logged(root, monkeypatch, audit_response("audit-failed" if peer_fails else "audit-interrupted", 2))
    if not peer_fails:
        logged(root, monkeypatch, BYPASS_SPECS)
    before = gate(root, monkeypatch, capsys, "code", "specs") if peer_fails else gate(root, monkeypatch, capsys, "code")
    assert CODE_RUN + ": " + outcome + ", awaiting a retry decision" in before
    logged(root, monkeypatch, BYPASS_CODE)
    if peer_fails:
        assert SPECS_RUN + ": audit-failed, awaiting a retry decision" in gate(root, monkeypatch, capsys, "specs")
        logged(root, monkeypatch, BYPASS_SPECS)
    assert "0 problems" in gate(root, monkeypatch, capsys)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
def test_standalone_report_cannot_supply_credit_or_answer_a_request_after_bypass(fixtures, work, monkeypatch, capsys):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {RUN: FERRY})
    logged(root, monkeypatch, BYPASS_CODE)
    assert "neither run nor bypassed" in gate(root, monkeypatch, capsys, "specs")
    logged(root, monkeypatch, BYPASS_SPECS)
    assert "0 problems" in gate(root, monkeypatch, capsys)
    logged(root, monkeypatch, SPECS)
    assert SPECS_RUN + ": outcome unknown" in gate(root, monkeypatch, capsys, "specs")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
def test_last_failure_does_not_hide_a_report_awaiting_triage(fixtures, work, monkeypatch, capsys):
    root = both_owed(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, SPECS)
    project(work, fixtures, {RUN: SPECS_RUN, "audit-report-finding-nothing": TRIAGE})
    logged(root, monkeypatch, audit_response("audit-completed", 2), audit_response("audit-failed"))
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    pending = gate(root, monkeypatch, capsys, "specs", "code")
    assert "audit-completed, awaiting triage" in pending and "audit-failed, awaiting a retry decision" in pending
    logged(root, monkeypatch, audit_response("audit-triaged", 2))
    settled = gate(root, monkeypatch, capsys, "specs", "code")
    assert "audit-completed, audit-triaged-1: missing or unreadable independent assignment" in settled
    assert "awaiting triage" not in settled


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.reads("design-script-reports.md", "heron-code-triage", "heron-code-report-complete")
@pytest.mark.parametrize("replacement, path, problems", [
    pytest.param(RUN, CODE_RUN, ("missing or malformed Check Inventory", "missing or stale Case Results"),
                 marks=pytest.mark.reads("design-script-settled.md", RUN), id="missing-evidence"),
    pytest.param("bird-citing-product-target", "code/bird.py", ("independent assignment belongs to another scope or revision",),
                 marks=pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target"), id="stale-revision"),
])
def test_full_code_triage_checks_currency_without_targeted_credit(fixtures, work, monkeypatch, capsys, replacement, path, problems):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    logged(root, monkeypatch, CODE)
    run = root / CODE_RUN
    assert dd.prepare_audit_assignment(root, ["code"], run) == 0
    revision = dd.evidence_revision(root, ["code"])
    run.write_text(fixtures["heron-code-report-complete"].replace("REVISION", revision), encoding="utf-8")
    logged(root, monkeypatch, audit_response("audit-completed"))
    project(work, fixtures, {"heron-code-triage": TRIAGE})
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    assert CODE_RUN + ": audit-completed, awaiting triage" in gate(root, monkeypatch, capsys, "code", "specs")
    logged(root, monkeypatch, audit_response("audit-triaged"))
    assert "neither run nor bypassed" in gate(root, monkeypatch, capsys, "specs", "code")
    logged(root, monkeypatch, BYPASS_SPECS)
    assert "targeted audit neither run nor bypassed" in gate(root, monkeypatch, capsys, "code")

    project(work, fixtures, {replacement: path})
    stale = gate(root, monkeypatch, capsys, "code")
    for problem in problems:
        assert CODE_RUN + " audit-completed, audit-triaged-1: " + problem in stale
    assert "retry decision" not in stale


def complete_specs(work, fixtures, monkeypatch):
    root = both_owed(work, fixtures, monkeypatch, SETTLED)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, "ferry-coverage-triage": TRIAGE,
                             "ferry-eval-case": "tests/spec-of-record/evals/ferry-time.json"})
    revision = dd.evidence_revision(root, ["documentation"])
    path = root / FERRY
    path.parent.mkdir(parents=True)
    for key, suffix in [("ferry-report-complete", ".md"), ("ferry-assignment-complete", ".assignment.json"),
                        ("ferry-trial-complete", ".trial.json")]:
        path.with_suffix(suffix).write_text(fixtures[key].replace("REVISION", revision), encoding="utf-8")
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", SETTLED)
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage", "ferry-eval-case")
@pytest.mark.reads("audit-case-evidence.md", READINGS, "ferry-report-complete", "ferry-assignment-complete", "ferry-trial-complete")
@pytest.mark.parametrize("change, problem", [
    pytest.param("correction", "another scope or revision", marks=pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")),
    ("scope", "missing required sub-scope: core-canon"),
])
def test_failed_code_retry_preserves_specs_until_scope_or_evidence_changes(fixtures, work, monkeypatch, capsys, change, problem):
    root = complete_specs(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, audit_response("audit-failed", 2))
    assert CODE_RUN + ": audit-failed" in gate(root, monkeypatch, capsys, "code", "specs")
    logged(root, monkeypatch, request_audit("code", NEXT_CODE), audit_response("audit-failed", 3))
    retry = gate(root, monkeypatch, capsys, "code", "specs")
    assert NEXT_CODE + ": audit-failed" in retry and CODE_RUN not in retry
    logged(root, monkeypatch, BYPASS_CODE)
    assert "targeted audit neither run nor bypassed" in gate(root, monkeypatch, capsys, "specs")
    if change == "correction":
        project(work, fixtures, {"bird-citing-product-target": "code/bird.py"})
    else:
        logged(root, monkeypatch, [DESIGN, "user-edit", "Places=specs/index.md"])
    stale = gate(root, monkeypatch, capsys, "specs")
    assert FERRY + " audit-completed, audit-triaged-1" in stale and problem in stale and "retry decision" not in stale
