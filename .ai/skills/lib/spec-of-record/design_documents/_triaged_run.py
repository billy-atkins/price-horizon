"""Triaged run for design documents."""

import audit_requests
import design_evidence
import spec_text


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def audit_carried_problems(rep, ctx):
    """-> [(rule, message)]: a triage of an audit leaving out its run's report, a review observation or a finding it
    holds, checked as it is appended, a triage the log holds having been checked so then."""
    if ctx["kind"] not in design_evidence.AUDITS or ctx.get("logged"):
        return []
    try:
        audit, run, text = triaged_run(rep, ctx)
    except (OSError, ValueError, RuntimeError) as error:
        return [(ctx["rule"]("Findings"), str(error))]
    problems = run_coverage_problems(rep, audit, run, text, ctx["written_before"])
    return [(ctx["rule"]("Findings"), p) for p in problems]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-findings-carried]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def run_coverage_problems(rep, audit, run, text, written_before):
    """Compare the triage with the current run at validation and again at append."""
    earlier = "Audit Finding" in written_before
    findings = rep["records"]["Findings"]
    observations = [f for f in findings if f.get("Verdict") == "review observation"]
    checked = rep if earlier else dict(rep, records=dict(rep["records"], Findings=observations))
    problems = design_evidence.audit_observation_problems(checked, run, text)
    if design_evidence.AUDIT_FINDINGS not in written_before:
        problems += design_evidence.audit_finding_problems(rep, audit, run, text, earlier=earlier)
    return problems


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def triaged_run(rep, ctx):
    """Match the next shared triage by its Reads before the builder supplies the request at append.
    -> (the audit, the path of the report it settles, that report's text); raises ValueError where it settles none."""
    if ctx["kind"] in design_evidence.HISTORICAL_TRIAGES:
        raise ValueError("a historical audit triage is read only")
    entries = ctx["entries"]
    run = design_evidence.triage_read(rep)
    _, latest = audit_requests.audit_history(entries)
    if ctx["entry"] != f"{design_evidence.TRIAGE}-{1 + sum(k == design_evidence.TRIAGE for k, _, _ in entries)}":
        raise ValueError("the report must name the next audit-triaged entry")
    attempt = next((r for r in latest.values() if isinstance(r, design_evidence.Attempt) and r.path == run), None)
    if not attempt or not attempt.pending or attempt.outcome != "audit-completed":
        raise ValueError("the triage must read the exact Audit Report of a completed request awaiting triage: " + run)
    path = design_evidence.audit_destination(ctx["root"], design_evidence.AUDIT_SKILLS[attempt.audit], run)
    return attempt.audit, run, spec_text.read(path).replace("\r\n", "\n")
