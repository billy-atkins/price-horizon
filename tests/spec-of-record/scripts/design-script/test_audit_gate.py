"""Current eligibility at each audit handoff, separate from the history of completed work."""
import pytest

from design_script_set import (CODE_RUN, DESIGN, SPECS_RUN, TRIAGE, acted, audit_response, design_documents as dd,
                               held, project, reader_run, request_audit)
import spec_text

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


def both_owed(work, fixtures, monkeypatch, design=APPLYING, baseline=None):
    root = project(work, fixtures, {design: DESIGN,
                                    "stack-naming-one-code-root": "specs/application/technical/stack.md", **(baseline or {})})
    dd.keep_files(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY, dd.evidence_revision(root))
    project(work, fixtures, {"island-guide": "docs/guide.md", "heron-function": "code/bird.py"})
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
    pytest.param("returned", marks=pytest.mark.reads("design-script-reports.md", "heron-code-report-complete")),
])
def test_preparation_and_a_report_alone_never_confirm_hand_back(fixtures, work, monkeypatch, capsys, stage):
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={READINGS: spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    logged(root, monkeypatch, BYPASS_SPECS)
    if stage != "absent":
        logged(root, monkeypatch, CODE)
    if stage in ("prepared", "written", "returned"):
        if dd.prepare_audit_assignment(root, root / CODE_RUN):
            pytest.fail("cannot prepare the assignment for the hand-back case")
    if stage in ("written", "returned"):
        project(work, fixtures, {RUN if stage == "written" else "heron-code-report-complete": CODE_RUN})
    if stage == "returned":
        logged(root, monkeypatch, audit_response("audit-completed"))
    expected = {"absent": "neither run nor bypassed", "returned": CODE_RUN + ": audit-completed, awaiting triage"}
    assert expected.get(stage, "audit-requested-1 " + CODE_RUN + ": outcome unknown") in gate(root, monkeypatch, capsys, "code")


@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
def test_a_code_audits_assignment_starts_its_reports_inventory(fixtures, work, monkeypatch):
    import json
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={READINGS: spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    assert dd.prepare_audit_assignment(root, root / CODE_RUN) == 0
    assigned = json.loads((root / CODE_RUN).with_suffix(".assignment.json").read_text(encoding="utf-8"))
    inventory = dd.section((root / CODE_RUN).read_text(encoding="utf-8"), "Check Inventory").strip()
    assert json.loads(inventory.removeprefix("~~~json\n").removesuffix("\n~~~")) == {
        key: assigned[key] for key in ("revision", "scope", "judgments")}


def specs_run_started(work, fixtures, monkeypatch):
    """-> (the project's root, the specs audit's run), its shares packed and no answer joined."""
    import audit_run
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={READINGS: spec_text.READING_CHECKS, **LIMITS})
    logged(root, monkeypatch, BYPASS_CODE, SPECS)
    audit_run.start(root, SPECS_RUN, ["documentation"])
    return root, audit_run.Run(root, root / SPECS_RUN)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_a_specs_audits_completion_is_refused_while_its_run_goes_on(fixtures, work, monkeypatch, capsys):
    root, _ = specs_run_started(work, fixtures, monkeypatch)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 1
    assert "the audit's run has not ended" in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_a_specs_audits_completion_is_logged_once_its_run_has_ended(fixtures, work, monkeypatch):
    root, run = specs_run_started(work, fixtures, monkeypatch)
    assert run.join() == []  # nothing left to read, so the run ends
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-completed")) == 0
    assert "**Unanswered:** 0" in (root / DESIGN).read_text(encoding="utf-8")


ACCEPTED = [DESIGN, "audit-unfinished-call", "Request=audit-requested-1", "Audit Choice=accept"]


def handed_back_unfinished(work, fixtures, monkeypatch, *entries):
    """-> the root of a project whose specs audit is handed back with one judgment unanswered, each entry given then
    logged."""
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={"ferry-targeted-catalog": spec_text.READING_CHECKS, **LIMITS})
    logged(root, monkeypatch, BYPASS_CODE, SPECS)
    reader_run(root, SPECS_RUN, left=1)
    logged(root, monkeypatch, audit_response("audit-completed"), *entries)
    return root


def triage_stamped(work, fixtures, monkeypatch, root):
    project(work, fixtures, {"audit-report-finding-nothing": TRIAGE})
    if acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE):
        pytest.fail("cannot stamp the triage's report")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@LIMITS_READ
def test_completed_audits_entry_counts_the_judgments_left_unanswered(fixtures, work, monkeypatch):
    root = handed_back_unfinished(work, fixtures, monkeypatch)
    assert "**Unanswered:** 1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--log-entry", "unfinished-audit-has-the-users-choice")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_triage_of_an_unfinished_audit_the_user_has_not_accepted_is_refused(fixtures, work, monkeypatch, capsys):
    root = handed_back_unfinished(work, fixtures, monkeypatch)
    triage_stamped(work, fixtures, monkeypatch, root)
    before = held(root)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 1
    assert "with no audit-unfinished-call entry holding the Audit Choice accept" in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
@pytest.mark.action("--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--log-entry", "unfinished-audit-has-the-users-choice")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_triage_of_an_unfinished_audit_the_user_accepted_is_logged(fixtures, work, monkeypatch):
    root = handed_back_unfinished(work, fixtures, monkeypatch, ACCEPTED)
    triage_stamped(work, fixtures, monkeypatch, root)
    assert acted(monkeypatch, root, dd.log_entry, audit_response("audit-triaged")) == 0
    assert "**Entry:** audit-triaged-1" in (root / DESIGN).read_text(encoding="utf-8")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@LIMITS_READ
@pytest.mark.parametrize("entries, awaited", [
    ([], "returned unfinished with 1 judgments unanswered, awaiting the user's choice"),
    ([ACCEPTED], "audit-completed, awaiting triage"),
], ids=["not-accepted", "accepted"])
def test_unfinished_audit_awaits_the_users_choice_and_then_its_triage(fixtures, work, monkeypatch, capsys, entries, awaited):
    root = handed_back_unfinished(work, fixtures, monkeypatch, *entries)
    assert SPECS_RUN + ": " + awaited in gate(root, monkeypatch, capsys, "specs")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-targeted-assignment.md", "ferry-targeted-catalog")
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_accepted_unfinished_audit_earns_its_credit_once_triaged(fixtures, work, monkeypatch, capsys):
    root = handed_back_unfinished(work, fixtures, monkeypatch, ACCEPTED)
    triage_stamped(work, fixtures, monkeypatch, root)
    logged(root, monkeypatch, audit_response("audit-triaged"))
    # what the user accepted accounts for the judgment left, and the standard reading's answers for the rest of the change
    assert "0 problems" in gate(root, monkeypatch, capsys)


ENDINGS = pytest.mark.parametrize("outcome", ["audit-interrupted", "audit-failed"])


def both_ended(work, fixtures, monkeypatch, outcome):
    """-> the root of a project whose code audit ended with the outcome given and whose specs audit failed."""
    root = both_owed(work, fixtures, monkeypatch)
    logged(root, monkeypatch, CODE, SPECS, audit_response(outcome), audit_response("audit-failed", 2))
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@ENDINGS
def test_audit_ended_without_a_report_awaits_a_retry_decision(fixtures, work, monkeypatch, capsys, outcome):
    pending = gate(both_ended(work, fixtures, monkeypatch, outcome), monkeypatch, capsys, "code", "specs")
    assert CODE_RUN + ": " + outcome + ", awaiting a retry decision" in pending


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@ENDINGS
def test_bypass_of_one_audit_leaves_its_peers_retry_decision_due(fixtures, work, monkeypatch, capsys, outcome):
    root = both_ended(work, fixtures, monkeypatch, outcome)
    logged(root, monkeypatch, BYPASS_CODE)
    assert SPECS_RUN + ": audit-failed, awaiting a retry decision" in gate(root, monkeypatch, capsys, "specs")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@ENDINGS
def test_bypass_of_each_audit_answers_its_retry_decision(fixtures, work, monkeypatch, capsys, outcome):
    root = both_ended(work, fixtures, monkeypatch, outcome)
    logged(root, monkeypatch, BYPASS_CODE, BYPASS_SPECS)
    assert "0 problems" in gate(root, monkeypatch, capsys)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("design-script-settled.md", RUN)
@pytest.mark.parametrize("entries, said", [
    ([], "neither run nor bypassed"),
    ([BYPASS_SPECS, SPECS], SPECS_RUN + ": outcome unknown"),
], ids=["no-request", "request-after-a-bypass"])
def test_standalone_report_supplies_no_credit_and_answers_no_request(fixtures, work, monkeypatch, capsys, entries, said):
    root = both_owed(work, fixtures, monkeypatch)
    project(work, fixtures, {RUN: FERRY})
    logged(root, monkeypatch, BYPASS_CODE, *entries)
    assert said in gate(root, monkeypatch, capsys, "specs")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
def test_audits_never_requested_are_answered_by_their_bypass(fixtures, work, monkeypatch, capsys):
    root = both_owed(work, fixtures, monkeypatch)
    logged(root, monkeypatch, BYPASS_CODE, BYPASS_SPECS)
    assert "0 problems" in gate(root, monkeypatch, capsys)


def code_failed_after_specs(work, fixtures, monkeypatch):
    """-> the root of a project whose specs audit is handed back and whose code audit then failed."""
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={READINGS: spec_text.READING_CHECKS, **LIMITS})
    logged(root, monkeypatch, CODE, SPECS)
    reader_run(root, SPECS_RUN)
    logged(root, monkeypatch, audit_response("audit-completed", 2), audit_response("audit-failed"))
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_last_failure_does_not_hide_a_report_awaiting_triage(fixtures, work, monkeypatch, capsys):
    pending = gate(code_failed_after_specs(work, fixtures, monkeypatch), monkeypatch, capsys, "specs", "code")
    assert "audit-completed, awaiting triage" in pending and "audit-failed, awaiting a retry decision" in pending


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.reads("design-script-reports.md", "audit-report-finding-nothing")
@LIMITS_READ
def test_triage_of_one_audit_leaves_its_peers_failure_alone_due(fixtures, work, monkeypatch, capsys):
    root = code_failed_after_specs(work, fixtures, monkeypatch)
    triage_stamped(work, fixtures, monkeypatch, root)
    logged(root, monkeypatch, audit_response("audit-triaged", 2))
    pending = gate(root, monkeypatch, capsys, "code")
    assert f"audit-requested-1 {CODE_RUN}: audit-failed, awaiting a retry decision" in pending
    assert "awaiting triage" not in pending


def full_code_audit_triaged(work, fixtures, monkeypatch):
    """-> the root of a project whose full code audit is triaged and whose specs audit is bypassed."""
    root = both_owed(work, fixtures, monkeypatch,
                     baseline={READINGS: spec_text.READING_CHECKS, "project-code-checks": "specs/methodology/code-reading-checks.md"})
    logged(root, monkeypatch, CODE)
    run = root / CODE_RUN
    if dd.prepare_audit_assignment(root, run):
        pytest.fail("cannot prepare the code audit's assignment")
    run.write_text(fixtures["heron-code-report-complete"].replace("REVISION", dd.evidence_revision(root)), encoding="utf-8")
    logged(root, monkeypatch, audit_response("audit-completed"))
    project(work, fixtures, {"heron-code-triage": TRIAGE})
    if acted(monkeypatch, root, dd.stamp_settled_report, TRIAGE):
        pytest.fail("cannot stamp the triage's report")
    logged(root, monkeypatch, audit_response("audit-triaged"), BYPASS_SPECS)
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry", "--stamp-settled-report")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", APPLYING)
@pytest.mark.reads("audit-whole-project.md", "project-code-checks")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@pytest.mark.reads("design-script-reports.md", "heron-code-triage", "heron-code-report-complete")
def test_full_code_audit_triaged_gives_no_credit_for_the_targeted_audit(fixtures, work, monkeypatch, capsys):
    root = full_code_audit_triaged(work, fixtures, monkeypatch)
    assert "targeted audit neither run nor bypassed" in gate(root, monkeypatch, capsys, "code")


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
def test_triaged_code_audit_no_longer_current_is_reported(fixtures, work, monkeypatch, capsys, replacement, path, problems):
    root = full_code_audit_triaged(work, fixtures, monkeypatch)
    project(work, fixtures, {replacement: path})
    stale = gate(root, monkeypatch, capsys, "code")
    for problem in problems:
        assert CODE_RUN + " audit-completed, audit-triaged-1: " + problem in stale
    assert "retry decision" not in stale


def code_retry_failed(work, fixtures, monkeypatch, *entries):
    """-> the root of a project whose specs audit is triaged, whose code audit failed and whose retry of it failed too,
    each entry given then logged."""
    root = both_owed(work, fixtures, monkeypatch, SETTLED,
                     baseline={READINGS: spec_text.READING_CHECKS, **LIMITS, "ferry-coverage-triage": TRIAGE})
    reader_run(root, FERRY)
    logged(root, monkeypatch, CODE, audit_response("audit-failed", 2), request_audit("code", NEXT_CODE),
           audit_response("audit-failed", 3), *entries)
    return root


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", SETTLED)
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_failed_retry_stands_in_place_of_the_failure_it_answers(fixtures, work, monkeypatch, capsys):
    retry = gate(code_retry_failed(work, fixtures, monkeypatch), monkeypatch, capsys, "code")
    assert NEXT_CODE + ": audit-failed" in retry and CODE_RUN not in retry


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.passes("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", SETTLED)
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
@pytest.mark.reads("search-corpus-code.md", "bird-citing-product-target")
def test_specs_audit_keeps_its_credit_through_a_correction_of_code(fixtures, work, monkeypatch, capsys):
    root = code_retry_failed(work, fixtures, monkeypatch, BYPASS_CODE)
    # a correction of code touches no text an answer was given on, so the standard reading's answers still account for the change
    project(work, fixtures, {"bird-citing-product-target": "code/bird.py"})
    assert "0 problems" in gate(root, monkeypatch, capsys)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.action("--check-audits", "--log-entry")
@pytest.mark.reports("--check-audits", "audits-run-or-bypassed")
@pytest.mark.reads("design-script-designs.md", SETTLED)
@pytest.mark.reads("design-script-reports.md", "ferry-coverage-triage")
@pytest.mark.reads("audit-case-evidence.md", READINGS)
@LIMITS_READ
def test_specs_audit_loses_its_credit_where_the_scope_grows(fixtures, work, monkeypatch, capsys):
    root = code_retry_failed(work, fixtures, monkeypatch, BYPASS_CODE, [DESIGN, "user-edit", "Places=specs/index.md"])
    project(work, fixtures, {"island-guide": "specs/index.md"})
    after = gate(root, monkeypatch, capsys, "specs")
    assert FERRY + " audit-completed, audit-triaged-1: missing required sub-scope: core-canon" in after and "retry decision" not in after
