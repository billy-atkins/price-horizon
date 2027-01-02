"""Check audits for design documents."""

import audit_requests
import design_evidence
from . import _stamped_digests as design_stamped_digests
import spec_text
import json


def kept_answers():
    """Return the audit module for callers of the original design API."""
    import audit_run
    return audit_run


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def audit_report_gaps(root, run, scope, code=False):
    """Read the saved run and compare it with the assignment for the selected audit scope."""
    try:
        evidence = spec_text.read(run)
    except (OSError, UnicodeError) as error:
        return [f"cannot read audit report {run}: {error}"]
    return audit_requests.assigned_evidence(root, run, evidence, sorted(set(scope)), code=code or spec_text.CODE in scope, audit=True)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
def audit_run_gaps(root, design, run, required):
    """Return the unresolved status or discrepancies between this attempt, its request and its evidence."""
    import audit_run
    if run.outcome in ("audit-failed", "audit-interrupted"):
        return [run.outcome + ", awaiting a retry decision"]
    if run.triage is None:
        if not run.outcome:
            return ["outcome unknown, awaiting hand-back"]
        if run.unanswered and run.choice is None:
            return ["returned unfinished with %d judgments unanswered, awaiting the user's choice" % run.unanswered]
        if run.choice not in (None, "accept"):
            return ["returned unfinished, awaiting another run, the user's choice being: " + run.choice]
        return ["audit-completed, awaiting triage"]
    path, gaps = audit_requests.audit_run(root, design, run)
    if run.audit == "code":
        return gaps or audit_report_gaps(root, path, run.scope)
    missing = design_evidence.left_out(required, run.scope) if run.scope else []
    if missing:
        gaps.append("missing required sub-scope: " + ", ".join(missing))
    if path:
        gaps.extend(audit_requests.assignment_scope_problems(path, run.scope, run.targeted))
        gaps.extend(audit_requests.matching_run(root, path, run))
        gaps.extend(audit_run.unended(path))
        actual = audit_run.unanswered(path)
        if actual is not None and run.unanswered is not None and actual != run.unanswered:
            gaps.append("unanswered count differs from the completed audit")
    return gaps


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit
def audit_credit(run, covered, current):
    if run is None:
        decision = "missing"
    elif isinstance(run, design_evidence.Bypass):
        decision = "bypass"
    elif run.triage:
        decision = "settled"
    elif run.choice in ("start again", "answer the rest"):
        decision = "set aside"
    elif run.outcome == "audit-completed":
        decision = "returned unfinished" if run.unanswered and not run.choice else "returned"
    else:
        decision = (run.outcome or "audit-requested").removeprefix("audit-")
    try:
        return audit_requests.log_decision("Audit Credit", 3, "Result", {
            "Decision": decision, "Another position due?": decision == "settled" and bool(run.remaining),
            "Scope covered?": covered, "Current evidence?": current})
    except ValueError as error:
        raise design_evidence.CanonTableError(str(error)) from error


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: unfinished-audit-has-the-users-choice]
def check_audits(value):
    """Report outstanding decisions, selections and evidence for the design's current apply."""
    import audit_run
    design = design_evidence.design_file(value)
    if design is None:
        return 2
    heading = "check-audits " + design.stem
    _, fields, _, text = design_evidence.read_design(design)
    if dict(fields).get("Status") in design_evidence.FINISHED:
        return design_evidence.report(heading, [(design.stem, "a finished design has no current apply")])
    try:
        attempts, latest = audit_requests.audit_history(design_evidence.log_entries(text))
    except ValueError as error:
        return design_evidence.report(heading, [(design.stem, str(error))])
    root = design_evidence.repo_root()
    owed = audit_requests.audit_types(root, text)
    pending = {audit for audit, run in latest.items()
               if isinstance(run, design_evidence.Attempt) and (run.pending or run.remaining)}
    problems = []
    required = design_evidence.required_sub_scopes(root, text)
    for audit in sorted(owed | pending):
        run = latest.get(audit)
        start = len(problems)
        if isinstance(run, design_evidence.Bypass):
            verdict = audit_credit(run, False, False)
            if verdict != "credit for this type":
                problems.append((design.stem, f"{audit}: {verdict}"))
            continue
        name = f"the {audit} audit, .ai/skills/{design_evidence.AUDIT_SKILLS[audit]}/"
        kind = design_evidence.AUDIT_KINDS[audit]
        runs = audit_requests.settled_runs(root, design, text, kind)
        full_runs = audit_requests.settled_runs(root, design, text, kind, False)
        if run is None:
            problems.append((design.stem, "neither run nor bypassed since the last apply entry: " + name))
        else:
            if run.selection:
                required_runs = [r for r in attempts.values() if isinstance(r, design_evidence.Attempt) and r.first == run.first
                                 and (r.triage or r is run)]
                outstanding = run.remaining if run.triage else run.selection[run.position:]
                for item in outstanding:
                    status = "selected run due after triage" if run.triage else "outstanding selection"
                    problems.append((design.stem, f"{name}: {status}: " + json.dumps(item)))
            elif not run.triage or (run.path and not runs):
                required_runs = [run]
            else:
                required_runs = []
                if audit == "specs" and run.scope:
                    missing = design_evidence.left_out(required, run.scope)
                    if missing:
                        problems.append((design.stem, f"{name} {run.entry}: missing required sub-scope: " + ", ".join(missing)))
            for attempt in required_runs:
                label = f"{name} {attempt.entry} {attempt.path}"
                if attempt.triage:
                    label += f" audit-completed, {design_evidence.TRIAGE}-{attempt.triage}"
                problems.extend((design.stem, label + ": " + gap)
                                for gap in audit_run_gaps(root, design, attempt, required))
        first, source = audit_requests.targeted_base(root, design, "", kind)
        if audit == "specs":
            try:
                if not first:
                    raise ValueError(source)
                gaps = audit_run.owed_for_change(
                    root, design_evidence.design_folder(design) / design_evidence.AUDIT_SKILLS[audit], required, first,
                    [path for _, path, _, accepted in runs + full_runs if path and accepted])
            except (OSError, ValueError, RuntimeError) as error:
                gaps = ["cannot establish the judgments owed: " + str(error)]
            problems.extend((design.stem, name + ": " + gap) for gap in gaps)
        elif run and run.triage:
            if not runs:
                problems.append((design.stem, "targeted audit neither run nor bypassed since the last apply entry: " + name))
            expected = first
            for i, (number, path, manifest, accepted) in enumerate(runs):
                label = "%s-%d" % (kind, number)
                if path is None or manifest is None:
                    problems.append((design.stem, label + ": its run or its assignment cannot be read"))
                    break
                if manifest.get("base revision") != expected:
                    problems.append((design.stem, "%s: its change starts from %s, where the runs before it end at %s: a gap "
                                     "or an overlap between the targeted runs" % (label, manifest.get("base revision"), expected)))
                gaps = audit_report_gaps(root, path, [], True) if i == len(runs) - 1 else design_stamped_digests.earlier_run_gaps(root, path, manifest)
                # a full run this run leaves judgments to stands settled in this apply, its evidence complete
                left_to = manifest.get("accounted by")
                if left_to:
                    stands = next(((p, m) for _, p, m, _ in full_runs if p and m and design_evidence.rel_to(p, root) == left_to), None)
                    gaps += (["it leaves judgments to %s, no settled full run of this apply" % left_to] if stands is None
                             else design_stamped_digests.earlier_run_gaps(root, *stands))
                problems.extend((design.stem, label + ": " + gap) for gap in gaps)
                expected = manifest.get("revision")
        covered = not (audit == "specs" and run and run.scope and design_evidence.left_out(required, run.scope))
        verdict = audit_credit(run, covered, len(problems) == start)
        if verdict != "credit for this type" and len(problems) == start:
            problems.append((design.stem, f"{name}: {verdict}"))
    return design_evidence.report(heading, problems)
