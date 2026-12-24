"""Current eligibility at each audit handoff, separate from the history of completed work."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd,
                               held, project, reader_run, request_audit)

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
LIMITS = {"tide-limits": "specs/methodology/design-workflow/audit-assignment.md"}
LIMITS_READ = pytest.mark.reads("audit-run.md", "tide-limits")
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
    """A gate reports precisely the outstanding types and leaves every input unchanged. The list it keeps of the
    judgments the change raises is its own, no input."""
    def inputs():
        return {path: data for path, data in held(root).items() if not path.endswith("/commit-list.assignment.json")}
    before = inputs()
    capsys.readouterr()
    status = acted(monkeypatch, root, dd.check_audits, DESIGN)
    out = capsys.readouterr().out
    assert status == int(bool(due)), out
    assert inputs() == before
    for audit in ("code", "specs"):
        assert (f"the {audit} audit," in out) == (audit in due), out
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.parametrize("stage", [
    "absent", "requested", "prepared",
    pytest.param("written", marks=pytest.mark.reads("design-script-settled.md", RUN)),
    pytest.param("returned", marks=pytest.mark.reads("design-script-settled.md", RUN)),
])
def test_preparation_and_a_report_alone_never_confirm_hand_back(fixtures, work, monkeypatch, capsys, stage):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    logged(root, monkeypatch, BYPASS_SPECS)
    if stage != "absent":
        logged(root, monkeypatch, CODE)
    if stage in ("prepared", "written", "returned"):
        if dd.prepare_audit_assignment(root, root / CODE_RUN):
            pytest.fail("cannot prepare the assignment for the hand-back case")
    if stage in ("written", "returned"):
        project(work, fixtures, {RUN: CODE_RUN})
    if stage == "returned":
        logged(root, monkeypatch, audit_response("audit-completed"))
    expected = {"absent": "neither run nor bypassed", "returned": CODE_RUN + ": audit-completed, awaiting triage"}
    assert expected.get(stage, "audit-requested-1 " + CODE_RUN + ": outcome unknown") in gate(root, monkeypatch, capsys, "code")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry")
@pytest.mark.passes("--log-entry", "unfinished-audit-has-the-users-choice")
@pytest.mark.reports("--log-entry", "unfinished-audit-has-the-users-choice")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_a_specs_audits_completion_is_logged_only_once_its_run_has_ended(fixtures, work, monkeypatch, capsys):
    import audit_run
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, **LIMITS})
    logged(root, monkeypatch, BYPASS_CODE, SPECS)
    audit_run.start(root, SPECS_RUN, ["documentation"])  # its shares packed, and no answer joined
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 1
    assert "the audit's run has not ended" in capsys.readouterr().out
    assert audit_run.Run(root, root / SPECS_RUN).join() == []  # nothing left to read, so the run ends
    logged(root, monkeypatch, audit_response("audit-completed"))
    assert "**Unanswered:** 0" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reports("--log-entry", "unfinished-audit-has-the-users-choice")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.passes("unfinished-audit-has-the-users-choice")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_an_audit_handed_back_with_judgments_unanswered_is_triaged_only_once_the_user_accepts_it(fixtures, work, monkeypatch, capsys):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {"ferry-targeted-catalog": dd.spec_text.READING_CHECKS, **LIMITS, "audit-report-finding-nothing": TRIAGE})
    logged(root, monkeypatch, BYPASS_CODE, SPECS)
    reader_run(root, SPECS_RUN, left=1)
    logged(root, monkeypatch, audit_response("audit-completed"))
    assert "**Unanswered:** 1" in (root / DESIGN).read_text(encoding="utf-8")
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 1
    assert "with no audit-unfinished-call entry holding the Audit Choice accept" in capsys.readouterr().out
    assert SPECS_RUN + ": audit-completed, awaiting triage" in gate(root, monkeypatch, capsys, "specs")
    logged(root, monkeypatch, [DESIGN, "audit-unfinished-call", "Request=audit-requested-1", "Audit Choice=accept"],
           audit_response("audit-triaged"))
    # what the user accepted accounts for the judgment left, and the full audit's answers for the rest of the change
    assert "0 problems" in gate(root, monkeypatch, capsys)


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
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_last_failure_does_not_hide_a_report_awaiting_triage(fixtures, work, monkeypatch, capsys):
    root = both_owed(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, SPECS)
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, **LIMITS, "audit-report-finding-nothing": TRIAGE})
    reader_run(root, SPECS_RUN)
    logged(root, monkeypatch, audit_response("audit-completed", 2), audit_response("audit-failed"))
    assert acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE) == 0
    pending = gate(root, monkeypatch, capsys, "specs", "code")
    assert "audit-completed, awaiting triage" in pending and "audit-failed, awaiting a retry decision" in pending
    logged(root, monkeypatch, audit_response("audit-triaged", 2))
    # the specs audit's answers account for the change, whichever kind of audit gave them, so the code audit alone is due
    settled = gate(root, monkeypatch, capsys, "code")
    assert "awaiting triage" not in settled


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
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
    assert dd.prepare_audit_assignment(root, run) == 0
    revision = dd.evidence_revision(root)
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
    project(work, fixtures, {READINGS: dd.spec_text.READING_CHECKS, **LIMITS, "ferry-coverage-triage": TRIAGE})
    reader_run(root, FERRY)
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", SETTLED)
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
@pytest.mark.parametrize("change, problem", [
    # a correction of code touches no text an answer was given on, so the full audit's answers still account for the change
    pytest.param("correction", "0 problems", marks=pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")),
    ("scope", FERRY + " audit-completed, audit-triaged-1: missing required sub-scope: core-canon"),
])
def test_failed_code_retry_preserves_specs_through_a_code_correction_and_until_the_scope_changes(fixtures, work, monkeypatch, capsys, change, problem):
    root = complete_specs(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, audit_response("audit-failed", 2))
    assert CODE_RUN + ": audit-failed" in gate(root, monkeypatch, capsys, "code")
    logged(root, monkeypatch, request_audit("code", NEXT_CODE), audit_response("audit-failed", 3))
    retry = gate(root, monkeypatch, capsys, "code")
    assert NEXT_CODE + ": audit-failed" in retry and CODE_RUN not in retry
    logged(root, monkeypatch, BYPASS_CODE)
    assert "0 problems" in gate(root, monkeypatch, capsys)
    if change == "correction":
        project(work, fixtures, {"bird-citing-product-target": "code/bird.py"})
    else:
        logged(root, monkeypatch, [DESIGN, "user-edit", "Places=specs/index.md"])
    after = gate(root, monkeypatch, capsys, *(["specs"] if change == "scope" else []))
    assert problem in after and "retry decision" not in after
