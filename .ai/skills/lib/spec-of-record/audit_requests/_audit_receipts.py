"""Audit receipts for design documents."""

import design_evidence
from . import _audit_owner as design_audit_owner
from . import _read_results as design_read_results
from . import _test_inputs as design_test_inputs
from pathlib import Path
import spec_text
import json
import re
import tempfile


# @canon-spec specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
def receipt_outcomes(receipt, revision):
    """-> {case: its outcome} as a runner's XML result or an eval's graded trial gives it, or {} where the file cannot be
    read in its form or names another revision than the one given."""
    if receipt.suffix == ".xml":
        results, document = design_evidence.read_test_report(receipt)
        outcomes = {r["test"]: r["outcome"] for r in results or []}
        whole = results and len(results) == len(outcomes)
        return outcomes if whole and all(s.get("name") == revision for s in document.iter("testsuite")) else {}
    if receipt.suffix != ".json":
        return {}
    try:
        trial = json.loads(receipt.read_text(encoding="utf-8"), object_pairs_hook=design_evidence.unique_evidence_fields)
    except (OSError, ValueError):
        return {}
    grades = trial.get("cases") if isinstance(trial, dict) and trial.get("revision") == revision else None
    return {key: grade["status"] for key, grade in (grades.items() if isinstance(grades, dict) else ())
            if isinstance(grade, dict) and isinstance(grade.get("basis"), str) and grade["basis"].strip()
            and grade.get("status") in ("passed", "failed")}


# @canon-spec specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def case_evidence_gaps(report_path, text, manifest, script_cases=(), eval_cases=(), root=None):
    """-> the gaps in an audit report's Case Results: each assigned case needs a completed result borne out by its
    evidence. An outcome of the audited revision is borne out by a result naming that revision. A pass reused from an
    earlier execution is borne out by its verification alone, and a verification given for any other script outcome is
    checked beside its result."""
    expected = manifest.get("cases")
    if not isinstance(expected, dict) or set(expected) != set(manifest["judgments"]):
        return ["assignment lacks a case inventory for its required checks"]
    owed = set()
    for key, ids in expected.items():
        if not isinstance(ids, list) or not all(isinstance(item, str) and item.strip() for item in ids):
            return ["invalid case inventory for " + key]
        if len(ids) != len(set(ids)):
            return ["repeated case in " + key]
        owed.update(ids)
    returned = case_results(text)
    if not isinstance(returned, dict) or returned.get("revision") != manifest["revision"]:
        return ["missing or stale Case Results"]
    cases = returned.get("cases")
    if not isinstance(cases, dict):
        return ["no completed case results"]
    gaps = []
    receipts = {}
    verification = None
    for case in sorted(owed):
        row = cases.get(case)
        if not isinstance(row, dict) or row.get("status") not in ("passed", "failed"):
            gaps.append("missing completed case: " + case)
            continue
        name = row.get("evidence")
        if not isinstance(name, str) or not name or Path(name).name != name:
            gaps.append("missing execution evidence: " + case)
            continue
        receipt = report_path.parent / name
        if case in script_cases and receipt.suffix != ".xml":
            gaps.append("missing JUnit result for collected script case: " + case)
            continue
        if case in eval_cases and receipt.suffix != ".json":
            gaps.append("missing graded trial for declared eval case: " + case)
            continue
        verified = receipt.suffix == ".xml" and "verification" in row
        if verified and verification is None and root is not None:
            try:
                owner = design_audit_owner.audit_owner(root, report_path)
                run = design_evidence.design_folder(owner) / "tests" if owner else design_evidence.test_run_folder(root)
                with tempfile.TemporaryDirectory(dir=report_path.parent) as tmp:
                    collected, issue = design_evidence.collect_test_links(root, Path(tmp))
                if not issue:
                    verification = (design_test_inputs.case_inputs(root, design_evidence.script_test_suites(root), collected), design_read_results.read_results(run), run, {})
            except (OSError, ValueError):
                pass
        borne_out = not verified or bool(verification) and design_audit_owner.audit_proof_matches(root, report_path, case, row, *verification)
        if borne_out and not (verified and row["status"] == "passed"):
            if name not in receipts:
                receipts[name] = receipt_outcomes(receipt, manifest["revision"])
            borne_out = receipts[name].get(case) == row["status"]
        if not borne_out:
            gaps.append("execution evidence disagrees or is missing: " + case)
    evidence = map(dict, design_evidence.records(design_evidence.section(text, "Check Evidence Records")) or [])
    results = {row.get("Judgment"): row.get("Result") for row in evidence}
    for check, identities in expected.items():
        failed = [case for case in identities if isinstance(cases.get(case), dict) and cases[case].get("status") == "failed"]
        if failed and results.get(check) != "finding":
            gaps.append(check + ": failed cases require a finding: " + ", ".join(failed))
    gaps.extend("unassigned case result: " + case for case in sorted(cases.keys() - owed))
    return gaps


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_run(root, design, run):
    """Resolve the settled report from the entry's own sequence and directory."""
    triage = design_evidence.report_file(design, run.kind, run.triage)
    if not triage.is_file():
        return None, ["missing audit triage " + design_evidence.rel_to(triage, root)]
    try:
        rep = design_evidence.read_report(spec_text.read(triage))
        if rep["title"].get("Entry", ("",))[0] != f"{run.kind}-{run.triage}":
            return None, ["wrong audit triage Entry in " + design_evidence.rel_to(triage, root)]
        return design_evidence.triaged_report(root, rep, run), []
    except (OSError, ValueError, RuntimeError) as error:
        return None, [str(error)]


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def assignment_scope_problems(path, requested, targeted=False):
    """At hand-back compare the recorded scope, leaving evidence completeness and currency to the gate."""
    assignment = path.with_suffix(".assignment.json")
    if not assignment.is_file():
        return []
    try:
        manifest = json.loads(assignment.read_text(encoding="utf-8"), object_pairs_hook=design_evidence.unique_evidence_fields)
        actual = manifest.get("scope")
        if targeted != bool(manifest.get("base revision")):
            return ["audit assignment does not match requested Audit Kind"]
        if targeted and list(requested) == [spec_text.CODE]:
            return []  # a targeted code run's assignment names the files of its change
    except (OSError, ValueError, AttributeError) as error:
        return ["cannot read audit assignment scope: " + str(error)]
    if actual != sorted(set(requested)):
        return ["audit assignment does not match the requested scope: " + ", ".join(requested)]
    return []


def case_results(text):
    """Read the JSON object in Case Results, returning None for an incomplete section."""
    body = design_evidence.section(text, "Case Results") or ""
    block = re.fullmatch(r"\s*(`{3,}|~{3,})json\s*\n(.*?)\n\1\s*", body, re.S)
    try:
        return json.loads(block[2], object_pairs_hook=design_evidence.unique_evidence_fields) if block else None
    except ValueError:
        return None


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def incomplete_code_report(path):
    """-> what a code audit's report lacks of a completed audit's: one of its parts, or a Check Evidence Record of a
    judgment its inventory owes. The report prepared with the assignment holds its starting inventory alone. Whether
    the evidence is right and current is left to the gate."""
    text = spec_text.read(path)
    lacking = [part for part in ("Review Observations", "Check Inventory", "Check Evidence Records", "Case Results")
               if not (design_evidence.section(text, part) or "").strip()]
    if lacking:
        return ["the code audit's report is not complete: it holds no " + ", no ".join(lacking)]
    if not isinstance(case_results(text), dict):
        return ["the code audit's report is not complete: invalid Case Results"]
    block = re.search(r"(`{3,}|~{3,})json\s*\n(.*?)\n\1", design_evidence.section(text, "Check Inventory"), re.S)
    try:
        owed = set(json.loads(block[2])["judgments"])
    except (TypeError, ValueError, KeyError):
        return ["the code audit's report is not complete: its Check Inventory cannot be read"]
    unanswered = sorted(owed - {dict(row).get("Judgment") for row in design_evidence.records(design_evidence.section(text, "Check Evidence Records")) or []})
    return ["the code audit's report is not complete: it holds no Check Evidence Record of " + ", ".join(unanswered)] if unanswered else []


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_types(root, text, paths=None):
    if paths is None:
        paths = design_evidence.design_changes(root, text)
    tree = spec_text.scope_tree(root)
    changed = {s for p in paths if not design_evidence.is_working_file(p)
               for s in tree.sub_scopes_of(p, design_evidence.design_scope_of(text) or spec_text.OTHER)}
    return ({"specs"} if changed & set(spec_text.run_sub_scopes()) else set()) | ({"code"} if spec_text.CODE in changed else set())
