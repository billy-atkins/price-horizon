"""Audit owner for design documents."""

import design_evidence
from . import _test_inputs as design_test_inputs
import spec_text
import json
import re


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def script_assignment_gaps(collected, assigned):
    """Preserve every link to a governing check, including several checks sharing one test."""
    if not isinstance(assigned, dict):
        return ["missing collected script cases"]
    by_case = {}
    for check, identities in assigned.items():
        if isinstance(identities, list):
            for case in identities:
                if isinstance(case, str):
                    by_case.setdefault(case, set()).add(check)
    gaps = []
    for case, checks in collected.items():
        if case not in by_case:
            gaps.append("missing collected script case: " + case)
        elif checks:
            gaps.extend(check + ": missing script case: " + case for check in sorted(checks - by_case[case]))
            gaps.extend(check + ": unrelated script case: " + case for check in sorted(by_case[case] - checks))
    return gaps


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
def audit_owner(root, report):
    """-> the applying design whose log requests the audit whose report stands at this path, or None for a standalone
    audit. An audit's report stands in its own skill's folder, never in a design's. Raises ValueError for a path anywhere
    else, and where more than one applying design claims the report."""
    parts = report.resolve().relative_to(root.resolve() / ".ai" / "tmp").parts
    if len(parts) < 2 or parts[0] not in design_evidence.AUDIT_SKILLS.values():
        raise ValueError("expected a report inside the audit working directory")
    # The caller gives the auditor a neutral path. Resolve the owner privately from
    # the current apply's request, without passing the design name to the auditor.
    relative = report.resolve().relative_to(root.resolve()).as_posix()
    owners = []
    for skill in ("design-specs", "implement-specs"):
        for design in (root / ".ai" / "plans" / skill).glob("*.md"):
            text = spec_text.read(design)
            if relative not in text or not design_evidence.is_applying(text):
                continue
            for kind, number, fields in reversed(design_evidence.log_entries(text)):
                if kind in ("apply", "entered"):
                    break
                if kind == design_evidence.REQUEST and fields.get("Audit Report") == relative:
                    owners.append(design)
                    break
    if len(owners) > 1:
        raise ValueError("audit report claimed by multiple applying designs")
    return owners[0] if owners else None


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def audit_proof_matches(root, path, identity, row, inputs, state, run, parsed):
    name = row.get("verification")
    if not isinstance(name, str) or not re.fullmatch("[a-f0-9]{64}\\.proof\\.json", name):
        return False
    try:
        raw = (path.parent / name).read_bytes()
        proof = json.loads(raw, object_pairs_hook=design_evidence.unique_evidence_fields)
        node = proof["node"]
        record = state[node]
        return (design_evidence.result_digest(raw) == name.split(".")[0] and design_evidence.runner_identity(node) == identity
                and proof["record"] == record and row.get("status") in ("passed", "failed")
                and record["status"] == row["status"]
                and proof["assignment"] == design_evidence.file_digest(path.with_suffix(".assignment.json"))
                and row["evidence"] == record["xml"] + ".xml"
                and design_evidence.file_digest(path.parent / row["evidence"]) == record["xml"]
                and design_test_inputs.result_matches(run, record, inputs[node][0], identity, parsed, row["status"]))
    except (ValueError, OSError, TypeError, KeyError):
        return False
