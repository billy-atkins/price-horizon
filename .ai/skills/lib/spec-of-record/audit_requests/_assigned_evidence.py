"""Assigned evidence for design documents."""

import design_evidence
from . import _audit_owner as design_audit_owner
from . import _audit_receipts as design_audit_receipts
from . import _evidence_gaps as design_evidence_gaps
from . import _impact_gaps as design_impact_gaps
from pathlib import Path
import spec_text
import shutil


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def assigned_evidence(root, report_path, text, scope, code=False, audit=False):
    """Check an audit or applied self-review against the assignment saved before reading."""
    import json
    assignment = report_path.with_suffix(".assignment.json")
    try:
        manifest = json.loads(assignment.read_text(encoding="utf-8"), object_pairs_hook=design_evidence.unique_evidence_fields)
    except (OSError, ValueError):
        return ["missing or unreadable independent assignment " + design_evidence.rel_to(assignment, root)]
    import search
    base = manifest.get("base revision") if isinstance(manifest, dict) else None
    targeted, cases_scope = None, scope
    revision = manifest.get("revision") if isinstance(manifest, dict) else None
    units = None
    if isinstance(revision, dict) and not audit:
        units = set(revision)
        scope = sorted({design_evidence.unit_file(u) for u in units})
        if manifest.get("scope") != scope:
            return ["self-review assignment scope differs from its units"]
    if base and audit:
        if not code:
            return ["targeted specifications audits require the saved reader judgments"]
        # a targeted run's assignment: its scope is the change since its Base Revision, read again here, the files
        # a full code audit it names read as they stand left to that audit, as the assignment left them
        try:
            judged, left_to = None, manifest.get("accounted by")
            if left_to:
                earlier = json.loads((root / left_to).with_suffix(".assignment.json").read_text(encoding="utf-8"))
                judged = set(design_evidence.revision_paths(root)) - set(design_evidence.files_at(root, earlier.get("revision") or ""))
            changed, cases_scope, targeted = design_evidence.targeted_code_readings(root, base, judged)
        except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
            return ["cannot establish required evidence: " + str(error)]
        scope = changed
    if units is None and (not isinstance(manifest, dict) or revision != design_evidence.evidence_revision(root) or manifest.get("scope") != sorted(scope)):
        return ["independent assignment belongs to another scope or revision"]
    authoritative = manifest.get("judgments")
    if not isinstance(authoritative, dict) or not authoritative:
        return ["independent assignment has no required judgments"]
    try:
        if units is not None:
            # Settling can change the files. Use the assigned units, validated below.
            obligations = {key: set() for key, ids in authoritative.items() if isinstance(ids, list)}
        elif targeted is not None:
            obligations = targeted
        else:
            if audit:
                design_evidence.prescribed_readings(root, scope, require_catalog=True)
            obligations = design_evidence.independent_readings(root, scope)
    except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
        return ["cannot establish required evidence: " + str(error)]
    if targeted is not None:
        def comparisons_of(judgments):
            return {k: sorted(v) for k, v in judgments.items() if k.startswith("Rule comparison: ")
                    and isinstance(v, (set, list)) and all(isinstance(x, str) for x in v)}
        if comparisons_of(authoritative) != comparisons_of(targeted):
            return ["independent assignment differs from the changed rule sources"]
    no_units = {key for key, units in obligations.items() if not units}
    for key, ids in authoritative.items():
        if not isinstance(ids, list) or (not ids and key not in no_units) or not all(isinstance(item, str) and item.strip() for item in ids):
            return ["invalid assignment of " + key]
        if len(ids) != len(set(ids)):
            return ["repeated assignment unit: " + key]
        obligations.setdefault(key, set()).update(ids)
    gaps = []
    if not audit:
        if units is None and "Skill form" in obligations:
            _, comparisons, issue = design_evidence.scoped_script_cases(root, report_path, scope)
            if issue:
                return [issue]
            obligations["Skill form"].update(comparisons)
        return design_evidence_gaps.evidence_gaps(root, text, scope, obligations, no_units, authoritative, revision if units is not None else None)
    eval_cases, eval_gaps = declared_eval_cases(root, cases_scope, manifest)
    gaps.extend(eval_gaps)
    script_cases = {}
    if design_evidence.covers_the_tests(root, cases_scope):
        script_cases, comparisons, issue = design_evidence.scoped_script_cases(root, report_path, cases_scope)
        if issue:
            gaps.append(issue)
        else:
            if comparisons and "Skill form" in obligations:
                obligations["Skill form"].update(comparisons)
            gaps.extend(design_audit_owner.script_assignment_gaps(script_cases, manifest.get("cases")))
    assigned_cases = manifest.get("cases")
    if isinstance(assigned_cases, dict):
        named = {case for cases in assigned_cases.values() if isinstance(cases, list)
                 for case in cases if isinstance(case, str)}
        gaps.extend("undeclared audit case: " + case for case in sorted(named - script_cases.keys() - eval_cases))
    gaps.extend(design_audit_receipts.case_evidence_gaps(report_path, text, manifest, script_cases, eval_cases, root=root))
    return gaps + design_evidence_gaps.evidence_gaps(root, text, scope, obligations, no_units, authoritative,
                                impact_scope=cases_scope if targeted is not None else None)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def declared_eval_cases(root, scope, manifest):
    """Preserve the association between each versioned eval task and all checks that require it."""
    assigned = manifest.get("cases")
    if not isinstance(assigned, dict):
        return set(), ["missing eval case inventory"]
    cases, gaps = design_impact_gaps.eval_case_checks(root, scope)
    for case, checks in cases.items():
        for check in checks:
            if not isinstance(assigned.get(check), list) or case not in assigned[check]:
                gaps.append(check + ": missing declared eval case: " + case)
    for check, ids in assigned.items():
        if isinstance(ids, list):
            for case in ids:
                if isinstance(case, str) and case in cases and check not in cases[case]:
                    gaps.append(check + ": unrelated eval case: " + case)
    return set(cases), gaps


def keep_files(root, folder, revision):
    """Copy the files a Revision is taken over into `folder`, with the file naming the revision, so a later run
    can tell which files still stand as they were read."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for path in design_evidence.revision_paths(root):
        target = folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        spec_text.audit_read(shutil.copyfile, root / path, target)
    (folder / design_evidence.KEPT_REVISION).write_text(revision + "\n", encoding="utf-8")
