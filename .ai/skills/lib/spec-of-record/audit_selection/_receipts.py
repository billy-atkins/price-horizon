"""Receipts for audit run."""

import design_evidence
from . import _comparison as audit_comparison
from . import _evidence_digest as audit_evidence_digest
from . import _inputs as audit_inputs
from . import _reuse as audit_reuse
from . import _selection as audit_selection
from . import _texts as audit_texts
from pathlib import Path
import spec_checks
import spec_text
import hashlib
import library_inputs


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
@audit_inputs.measured
def listed_run(run, scope, base, afresh=False, selection=None, since=0, repairs=()):
    """Give a run its list: the judgments the files give over the sub-scopes, and the further judgments the good
    kept answers of that list call for."""
    run.data = {"scope": sorted(scope)}
    support = [a for fp in run.store for a in run.all_answers(fp) if a.get("support")] if base else []
    run.texts.resume_comparisons = True
    listed, revision, scope, comparisons = audit_selection.judgments(run.root, run.texts, scope, base, run.script_tests()[1],
                                                   selection=selection, support=support, repairs=repairs)
    audit_inputs.count_work("initial_judgments", len(listed))
    if run.texts.expected != set(listed):
        raise ValueError("the initial inventory lost discovered obligations")
    run.data = {"revision": revision, "scope": scope, "judgments": {k: list(v) for k, v in listed.items()},
                "comparisons": comparisons, "afresh": bool(afresh), "form": audit_inputs.FORM, "shares": [], "unanswered": {},
                "fixture readers": run.texts.readers, "since": since,
                "script callers": run.texts.callers,
                "predecessors": run.texts.predecessors,
                "files": sorted(run.texts.subjects), "initial": sorted(listed)}
    if run.texts.stack:
        run.data["stack context"] = run.texts.stack
    if selection:
        run.data["selection"] = selection.record()
    if base is not None:
        run.data["base revision"] = base
    run.prepare_packages()
    run.owe_further()


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
def check_evidence(tree, reads=None):
    """Keep inventory changes visible. A host library's bytes matter only if a check read them."""
    files = tree.store["blobs"]
    reads = set(tree.store.get("reads", ()) if reads is None else reads)

    def consumed(path):
        return (not path.startswith(library_inputs.LEGACY_CODE) or path.startswith(library_inputs.SHARED_CODE)
                or path in reads)

    return audit_evidence_digest.evidence_digest([
        audit_comparison.checker_reading(), sorted(tree.tracked()),
        [(p, hashlib.sha256(files[p]).hexdigest() if consumed(p) else None) for p in sorted(files)],
    ])


def prepass_path(root):
    return Path(root) / spec_text.SCRATCH_SPACE / "audit-specs" / "prepass.json"


def prepass(root, warned):
    """Run the pre-pass afresh and keep its file checks before filtering for display."""
    tree = spec_text.FileTree.of_folder(root)
    warnings = []
    findings = spec_checks.check(tree, warnings, check_ignore=False)
    current = spec_checks.ignore_rules(tree)
    warned.extend(warnings)
    try:
        host_reads = sorted(p for p in tree.store.get("reads", ()) if p.startswith(library_inputs.LEGACY_CODE)
                            and not p.startswith(library_inputs.SHARED_CODE))
        record = {"source": check_evidence(tree), "host reads": host_reads, "findings": findings, "warnings": warnings}
        record["receipt"] = audit_evidence_digest.evidence_digest(record)
        design_evidence.save_attempt(prepass_path(root), record)
    except OSError:
        audit_inputs.count_work("prepass_write_failures", 1)
    return findings + current


def checked_prepass(root, tree):
    """An unavailable, damaged or outdated record establishes nothing."""
    record = audit_reuse.load(prepass_path(root))
    if not isinstance(record, dict) or not record:
        return None
    receipt = record.pop("receipt", None)
    try:
        reads = record.get("host reads")
        if not isinstance(reads, list) or not all(isinstance(p, str) for p in reads):
            return None
        if receipt != audit_evidence_digest.evidence_digest(record) or record.get("source") != audit_inputs.measured(check_evidence)(tree, reads):
            return None
    except (OSError, UnicodeError):
        return None
    for field in ("findings", "warnings"):
        rows = record.get(field)
        if not isinstance(rows, list) or any(not isinstance(row, list) or len(row) != 4 for row in rows):
            return None
    return record


@audit_inputs.measured
def report_checks(root, warned):
    """Read current inputs even on reuse. The Git ignore check always runs on those inputs."""
    tree = audit_inputs.measured(spec_text.FileTree.of_folder, "check_inventory")(root)
    record = checked_prepass(root, tree)
    if record is None:
        audit_inputs.count_work("prepass_misses", 1)
        return audit_inputs.measured(spec_checks.check)(tree, warned)
    audit_inputs.count_work("prepass_hits", 1)
    warned.extend(tuple(row) for row in record["warnings"])
    return [tuple(row) for row in record["findings"]] + audit_inputs.measured(spec_checks.ignore_rules)(tree)


def discovery_proof(data):
    """Freeze the requested subjects, every original relationship and its companions before packing."""
    keys = sorted(data["initial"])
    fields = ["scope", "files", "revision", "selection", "base revision", "destination", "since",
              "afresh", "fixture readers", "comparisons", "cases"]
    if "stack context" in data:
        fields.append("stack context")
    if "script callers" in data:  # preserved inventories before caller tracking retain their own proof
        fields.append("script callers")
    if "predecessors" in data:
        fields.append("predecessors")
    if "routes" in data:
        fields.append("base obligations")
        routed = [[key, data["routes"][key], data["parent questions"][key]] for key in keys]
        return audit_evidence_digest.evidence_digest([data.get(name) for name in fields] + [routed, [[k, data["judgments"][k]] for k in keys]])
    return audit_evidence_digest.evidence_digest([data.get(name) for name in fields] + [[key, data["judgments"][key]] for key in keys])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
def inventory_stands(data):
    try:
        return (bool(data.get("discovery")) and data.get("complete inventory") and not data.get("incomplete")
                and len(set(data["initial"])) == len(data["initial"])
                and all(audit_texts.key_of(*data["judgments"][k]) == k for k in data["initial"])
                and data["discovery"] == discovery_proof(data))
    except (KeyError, TypeError, ValueError):
        return False


def seal_report(report, data):
    """Bind the prepared inventory, completed judgments and their origins to this specific report."""
    data["report digest"] = hashlib.sha256(report.read_bytes()).hexdigest()
    data.pop("receipt", None)
    data["receipt"] = audit_evidence_digest.evidence_digest(data)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
def reconciled(report, data):
    """Check disjoint coverage by location and the answer boundary of every credited question."""
    if not report.is_file() or data.get("report digest") != hashlib.sha256(report.read_bytes()).hexdigest():
        return False
    if audit_evidence_digest.evidence_digest({k: v for k, v in data.items() if k != "receipt"}) != data.get("receipt"):
        return False
    if not inventory_stands(data):
        return False
    answered, covered, left = data["answered"], data["covered"], data["unanswered"]
    all_keys = list(answered) + covered + list(left)
    if sorted(all_keys) != sorted(data["judgments"]) or not set(data["initial"]).issubset(all_keys):
        return False
    for fp in set(answered.values()):
        origins = data["origins"].get(fp)
        since = max(data.get("since", 0), data["boundaries"].get(fp, 0))
        if not origins or any(not share or not at or at < since for share, at in origins):
            return False
    return True


@audit_inputs.measured
def report_reference(root, verify, base):
    if not verify:
        return base, None
    path = (root / verify).resolve()
    relative = path.relative_to(root).as_posix()
    old = audit_reuse.load(path.with_suffix(audit_inputs.RUN))
    if not path.is_file() or not old.get("revision") or not old.get("ended"):
        raise ValueError("verification requires a completed audit report and its saved run")
    ancestor = old.get("prior") or {}
    original = ancestor.get("revision", old["revision"])
    if old.get("destination", relative) != relative or old.get("receipt") and not reconciled(path, old):
        raise ValueError("the earlier report or its saved run changed")
    snapshot = design_evidence.kept_copy(root, original)
    available = snapshot is not None and design_evidence.snapshot_revision(snapshot) == original
    if not base and not available:
        raise ValueError("no preserved snapshot for this report, supply a known --base or request a current reading")
    issues = dict(ancestor.get("issues", {}))
    findings = old.get("findings") if old.get("receipt") else None
    for key, item in (findings or {}).items():
        identity = audit_evidence_digest.evidence_digest([key, item["basis"], item["fingerprint"]])
        issues.setdefault(identity, dict(item, key=key, revision=old["revision"]))
    return base or original, {"path": relative, "revision": original, "preserved": available,
                              "identity": hashlib.sha256(path.read_bytes()).hexdigest(),
                              "findings": findings, "issues": issues,
                              "missing": findings is None or ancestor.get("missing", False),
                              "scope": old["scope"], "unanswered": old.get("unanswered", {})}
