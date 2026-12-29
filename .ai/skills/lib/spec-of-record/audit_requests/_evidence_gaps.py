"""Evidence gaps for design documents."""

import design_evidence
from . import _impact_gaps as design_impact_gaps
import re


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def evidence_gaps(root, text, scope, obligations=None, no_units=(), assignment=None, read_revision=None,
                  impact_scope=None):
    """Reconcile the inventory established before reading with each returned judgment; given `read_revision`, the
    Revision an earlier targeted run read, its evidence is read as complete for that revision, not the files as they
    stand."""
    import json
    body = design_evidence.section(text, "Check Inventory") or ""
    block = re.fullmatch(r"\s*(`{3,}|~{3,})json\s*\n(.*?)\n\1\s*", body, re.S)
    try:
        inventory = json.loads(block[2], object_pairs_hook=design_evidence.unique_evidence_fields) if block else None
    except ValueError:
        inventory = None
    if not isinstance(inventory, dict):
        return ["missing or malformed Check Inventory"]
    if inventory.get("revision") != (design_evidence.evidence_revision(root) if read_revision is None else read_revision):
        return ["Check Inventory describes another revision"]
    if inventory.get("scope") != sorted(scope):
        return ["Check Inventory scope differs from " + ", ".join(sorted(scope))]
    required = inventory.get("judgments")
    if not isinstance(required, dict) or not required:
        return ["no required judgments in Check Inventory"]
    gaps = [] if read_revision is not None else [
        "missing prescribed reading: " + key for key in sorted(design_evidence.prescribed_readings(root, scope).keys() - required.keys())]
    if assignment is not None:
        gaps.extend("unassigned judgment: " + key for key in sorted(required.keys() - assignment.keys()))
        for key, ids in assignment.items():
            places = required.get(key)
            if isinstance(places, list):
                extras = {p for p in places if isinstance(p, str)} - set(ids)
                gaps.extend(key + ": unassigned unit " + unit for unit in sorted(extras))
    if obligations is not None:
        for key, units in obligations.items():
            recorded = required.get(key)
            if not isinstance(recorded, list):
                gaps.append("missing required judgment: " + key)
                continue
            missing = units - {unit for unit in recorded if isinstance(unit, str)}
            gaps.extend(key + ": inventory missing " + unit for unit in sorted(missing))
    comparisons = {key for key in obligations or {} if key.startswith("Rule comparison: ")}
    gaps.extend(design_impact_gaps.impact_gaps(root, inventory, comparisons, impact_scope))
    returned = {}
    for row in design_evidence.records(design_evidence.section(text, "Check Evidence Records")) or []:
        try:
            fields = design_evidence.unique_evidence_fields(row)
        except ValueError:
            key = dict(row).get("Judgment", "")
            gaps.append(key + ": repeated evidence field")
            continue
        key = fields.get("Judgment", "")
        if key in returned:
            gaps.append("conflicting or repeated judgment: " + key)
        returned[key] = fields
    for key, places in required.items():
        if not isinstance(places, list) or (not places and key not in no_units) or not all(isinstance(p, str) and p.strip() for p in places):
            gaps.append("missing required evidence for " + key)
            continue
        if len(set(places)) != len(places):
            gaps.append("repeated inventory unit: " + key)
        row = returned.get(key)
        if row is None:
            gaps.append("missing judgment: " + key)
            continue
        for field in ("Required Evidence", "Examined"):
            try:
                reported = json.loads(row.get(field, ""))
                if not isinstance(reported, list) or not all(isinstance(p, str) for p in reported):
                    raise ValueError
            except ValueError:
                gaps.append(key + ": invalid " + field)
                continue
            if len(set(reported)) != len(reported):
                gaps.append(key + ": repeated " + field)
            gaps.extend(key + ": " + field + " missing " + place for place in sorted(set(places) - set(reported)))
            gaps.extend(key + ": unexpected " + field + " " + place for place in sorted(set(reported) - set(places)))
        if row.get("Result") not in ("satisfied", "finding") or not all(row.get(f, "").strip() for f in ("Basis", "Required By")):
            gaps.append("unresolved judgment: " + key)
    gaps.extend("unexpected judgment: " + key for key in sorted(returned.keys() - required.keys()))
    return gaps
