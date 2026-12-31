"""Audit assignments for design documents."""

import audit_requests
import design_evidence
from pathlib import Path
import spec_text
import json
import os


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def prepare_audit_assignment(root, report_path, base=None, full_run=None):
    """Prepare the code audit's independent assignment and starting inventory at a new report path.
    A targeted comparison takes its revision from base and any earlier full report from full_run."""
    import search
    import tempfile
    root = Path(root).resolve()
    scope = [spec_text.CODE]
    try:
        relative = (root / report_path).relative_to(root).as_posix()
        report_path = design_evidence.audit_destination(root, design_evidence.AUDIT_SKILLS["code"], relative, fresh=True)
        assignment = report_path.with_suffix(".assignment.json")
        if base is not None:
            # the Base Revision and the change's places are written to the inventory, and the files the run's
            # Revision is taken over are copied beside its evidence for the next run
            judged, accounted = set(), None
            if full_run:
                accounted = (root / full_run).relative_to(root).as_posix()
                earlier = json.loads((root / accounted).with_suffix(".assignment.json").read_text(encoding="utf-8"))
                if earlier.get("base revision") or not design_evidence.kept_copy(root, earlier.get("revision") or ""):
                    raise ValueError("no full code audit's run and kept copy stand at " + accounted)
                judged = set(design_evidence.revision_paths(root)) - set(design_evidence.files_at(root, earlier["revision"]))
            scope, cases_scope, judgments = design_evidence.targeted_code_readings(root, base, judged)
            if not scope:
                print("no change since " + base)
                return 1
            revision = design_evidence.evidence_revision(root)
        else:
            cases_scope = scope
            revision = design_evidence.evidence_revision(root)
            needed = design_evidence.prescribed_readings(root, scope, require_catalog=True)
            judgments = design_evidence.independent_readings(root, scope)
            unsupported = set(needed) - set(judgments)
            if unsupported:
                print("no reading-unit selector for: " + ", ".join(sorted(unsupported)))
                return 1
        cases, gaps = audit_requests.eval_case_checks(root, cases_scope)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        if design_evidence.covers_the_tests(root, cases_scope):
            scripts, comparisons, issue = design_evidence.scoped_script_cases(root, report_path, cases_scope)
            if issue:
                gaps.append(issue)
            if set(scripts).intersection(cases):
                gaps.append("a script and offline eval share a case identity")
            cases.update(scripts)
            if "Skill form" in judgments:
                judgments["Skill form"].update(comparisons)
        if gaps:
            print("\n".join(gaps))
            return 1
        assigned = {check: [] for check in judgments}
        for case, checks in sorted(cases.items()):
            for check in checks:
                judgments.setdefault(check, {check})
                assigned.setdefault(check, []).append(case)
        if design_evidence.evidence_revision(root) != revision:
            print("source files changed while preparing the assignment")
            return 1
        data = dict(revision=revision, scope=scope,
                    judgments={key: sorted(units) for key, units in judgments.items()}, cases=assigned)
        if base is not None:
            data["base revision"] = base
            if accounted:
                data["accounted by"] = accounted
        # each run keeps the files its Revision is taken over: a targeted run's for the next run's change, and a
        # full run's to tell which files still stand as it read them
        audit_requests.keep_files(root, report_path.with_suffix(design_evidence.KEPT), revision)
        with tempfile.NamedTemporaryFile(dir=assignment.parent, delete=False) as file:
            temporary = Path(file.name)
        try:
            temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
            # Publish a complete assignment once, including when two coordinators choose the same report.
            if os.name == "nt":
                temporary.rename(assignment)
            else:
                os.link(temporary, assignment)
        finally:
            temporary.unlink(missing_ok=True)
        design_evidence.start_inventory(report_path, data)
    except (OSError, ValueError, RuntimeError, search.CannotSearch, search.MissingRequirements) as error:
        print("could not prepare assignment: " + str(error))
        return 1
    print(str(assignment))
    return 0


def publish_audit_results(run, audit, selected, state):
    """Keep immutable originals and per-case applicability beside the current audit report."""
    path = audit["report"]
    manifest = audit["manifest"]
    cases = {}
    for group in selected.values():
        for row in group:
            node = row["test"]
            record = state[node]
            identity = design_evidence.runner_identity(node)
            if record.get("status") not in ("passed", "failed"):
                continue
            filename = record["xml"] + ".xml"
            source = run / "evidence" / filename
            design_evidence.atomic_result(path.parent / filename, source.read_bytes())
            proof = {"node": node, "record": record, "assignment": audit["assignment"]}
            raw = json.dumps(proof, sort_keys=True).encode()
            proof_name = design_evidence.result_digest(raw) + ".proof.json"
            design_evidence.atomic_result(path.parent / proof_name, raw)
            cases[identity] = {"status": record["status"], "evidence": filename, "verification": proof_name}
    bundle = {"revision": manifest["revision"], "cases": cases}
    incomplete = sorted(audit["wanted"] - cases.keys())
    if incomplete:
        bundle["incomplete"] = incomplete
    design_evidence.atomic_result(path.with_suffix(".cases.json"), json.dumps(bundle, indent=2).encode())
