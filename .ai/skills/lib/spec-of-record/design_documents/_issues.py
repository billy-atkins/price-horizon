"""Issues for design documents."""

import design_evidence
import constructs
from . import _review_basis as design_review_basis
import spec_text
import hashlib


# @canon-spec specs/methodology/working-files/checks-report/builder-check.md § Kinds of Builder Check
def issue_index(design_path, sources):
    # Read sources from logged settlements across versions through this reading.
    # Each holds the settling Entry and retained (report path, Finding) pairs in Finding order.
    index = {}
    for entry, pairs in sources:
        place = (design_path, "Design Log Entries", "Entry: " + entry)
        for number, pair in enumerate(pairs, 1):
            index[entry + "--" + str(number)] = (place, pair)
    return index


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_after_pass(outstanding, checks):
    """Keys are (source report path, Finding key). For each completed pass supply applied_answers over its Builder Checks."""
    remaining = set(outstanding)
    seen = set()
    for key, result in checks:
        state, _, account = result.partition(" ")
        if key not in remaining or key in seen or not account.strip() or state not in ("open", "verified"):
            raise ValueError("invalid applied issue", key)
        seen.add(key)
        if state == "verified":
            remaining.remove(key)
    if outstanding - seen:
        raise ValueError("missing applied issue", outstanding - seen)
    return remaining


# @canon-spec specs/methodology/working-files/checks-report/settlement.md § Settlement
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_at_apply(retained, values):
    # Use the existing findings and their settlement verdicts, never a later edit to their report.
    if values == "apply":
        return issues_after_pass(set(retained), [])
    if not isinstance(values, list) or len(values) < 5 or values[0] != "apply" or (len(values) - 1) % 4:
        raise ValueError("invalid Apply decision")
    for state, reason in zip(values[3::4], values[4::4]):
        if state not in ("verified", "open") or not isinstance(reason, str) or not reason.strip():
            raise ValueError("invalid Apply state or reason")
    checks = [((path, key), state + " " + reason)
              for path, key, state, reason in zip(values[1::4], values[2::4], values[3::4], values[4::4])]
    return issues_after_pass(set(retained), checks)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def step_back_answer(values, standing_plan, retained, logged):
    if values == "apply" or isinstance(values, list):
        if not standing_plan:
            raise ValueError("Apply requires a standing plan")
        return "apply", issues_at_apply(retained, values)
    if values in ("design reassessment", "steer") or (values == "approved" and standing_plan):
        return values, set()
    raise ValueError("invalid step-back answer in " + ("recorded history" if logged else "proposed entry"))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: counts-taken-from-the-report]
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def accepted_source(entry, path, contents, digest, proof):
    # Capture the report digest with the verified proof at append, before work can change.
    # For earlier records use their own acceptance checks before extracting pairs.
    kind, _, fields = entry
    if not proof or report_digests([contents]) != digest:
        raise ValueError("missing or changed issue evidence")
    stamp = design_evidence.report_stamp(contents)
    failed = kind == "self-review" and str(design_evidence.activity_data(fields).get("value", "")).startswith("failed:")
    if failed:
        if stamp or design_evidence.activity_data(fields)["value"] != "failed:" + proof:
            raise ValueError("failure receipt mismatch")
    elif not stamp or stamp != proof:
        raise ValueError("missing passing stamp")
    report = design_evidence.read_report(contents)
    verdicts = design_evidence.last_words(report)
    pairs = [(path, key) for key in verdicts if verdicts[key] in ("design flaw", "implementation flaw", "nit")]
    return (fields["Entry"], pairs), not failed


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
def report_digests(accepted_texts):
    """Return the digest of each accepted text in log order."""
    canonical = (body.replace("\r\n", "\n").replace("\r", "\n") for body in accepted_texts)
    return "; ".join(hashlib.sha256(body.encode("utf8")).hexdigest() for body in canonical)


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reload_failure(root, entry, path, body=None):
    digest = entry[2].get("Report Digests", "").split("; ")[0]
    # The retained digest is part of the accepted entry, never recomputed from live inputs.
    report = root / path
    receipt = report.with_suffix(".unsuccessful")
    if not receipt.is_file():
        raise ValueError("missing failure receipt")
    return accepted_source(entry, path, report.read_text(encoding="utf8") if body is None else body, digest, spec_text.read(receipt))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def retained_sources(root, design_path, entry, prefix):
    # Read the accepted report and each judgment, in acceptance order. The
    # original proof for legacy records must be reconciled before migration.
    kind, count, fields = entry
    kinds = (*design_review_basis.READINGS, *design_evidence.REVIEWS, design_evidence.JUDGMENT, *design_evidence.AUDITS)
    if kind not in kinds:
        return []
    retained = sum(int(fields.get(k, 0)) for k in ("Design Flaws", "Implementation Flaws", "Nits"))
    related = fields.get("Settled Judgments", "none")
    names = [fields["Entry"]] + ([] if related == "none" else related.split("; "))
    digests = fields.get("Report Digests", "").split("; ")
    legacy = "Report Digests" not in fields and not any("Report Digests" in f for _, _, f in prefix)
    if legacy:
        # Earlier plan reports with no linked inputs can still verify themselves.
        # For other historical inputs require reconciliation under the original form.
        if related != "none" or (kind == "self-review" and design_evidence.over_applied(prefix)):
            raise ValueError("reconcile prior settlement evidence")
        digests = [None]
    elif len(names) != len(digests) or not all(digests):
        raise ValueError("reconcile prior settlement evidence")
    out = []
    for name, digest in zip(names, digests):
        report_kind, number = name.rsplit("-", 1)
        path = design_evidence.report_file(root / design_path, report_kind, int(number))
        if not path.is_file():
            raise ValueError("missing settlement evidence")
        body = (path.read_bytes().decode("utf8") if name != fields["Entry"]
                else path.read_text(encoding="utf8"))
        report = design_evidence.read_report(body)
        if legacy:
            stamp = design_evidence.report_stamp(body)
            if not stamp or stamp.split()[1] != design_evidence.report_hash(root, body, [], None, path, design_review_basis.review_digest(kind, prefix)):
                raise ValueError("reconcile prior settlement evidence")
        if report["title"].get("Entry", ("",))[0] != name or (not legacy and report_digests([body]) != digest):
            raise ValueError("changed settlement evidence")
        rel = path.relative_to(root).as_posix()
        if name == fields["Entry"] and kind == "self-review" and str(design_evidence.activity_data(fields).get("value")).startswith("failed:"):
            source, _ = reload_failure(root, entry, rel, body)
        else:
            proof = design_evidence.report_stamp(body)
            if not proof:
                raise ValueError("missing passing stamp")
            verdicts = design_evidence.last_words(report)
            source = name, [(rel, k) for k, v in verdicts.items() if v in ("design flaw", "implementation flaw", "nit")]
        out.append(source)
    if len(out[0][1]) != retained:
        raise ValueError("settlement count mismatch")
    return out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def issues_due(accepted, outstanding):
    table = design_evidence.draft_decision_table("Issues Due at a Reading", "specs/methodology/working-files/checks-report/settlement.md", level=3)
    due = set()
    for pair in accepted:
        facts = {"Retained flaw or nit by the start?": True, "Source evidence accepted?": True,
                 "Already verified?": pair not in outstanding}
        if constructs.evaluate(*table, ["Answer due?"], facts)["Answer due?"] == "true":
            due.add(pair)
    return due


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records
def is_apply_choice(value):
    return value == "apply" or (isinstance(value, list) and value[:1] == ["apply"])
