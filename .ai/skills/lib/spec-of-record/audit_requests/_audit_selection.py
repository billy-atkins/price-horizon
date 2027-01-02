"""Audit selection for design documents."""

import audit_selection
import design_evidence
import constructs
from . import _audit_owner as design_audit_owner
from . import _audit_receipts as design_audit_receipts
import spec_text
import collections
import hashlib
import json


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: sub-scopes-named]
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request
def spec_selection(root, design, text, previous, fields):
    """Bind all positions to the approved inputs at admission, before any reader starts."""
    kind = fields.get(design_evidence.AUDIT_KIND)
    if kind not in ("targeted", "standard", "deep"):
        raise ValueError("Audit Kind for specifications must be targeted, standard or deep")
    requested = fields.get("Settled Sub-scopes", "")
    scope = sorted(set(design_evidence.settled_list(requested)))
    if not scope:
        raise ValueError("Settled Sub-scopes must name at least one sub-scope")
    invalid = design_evidence.sub_scope_problems("an", design_evidence.REQUEST, "Settled Sub-scopes", requested)
    if invalid:
        raise ValueError(", ".join(invalid))
    revision = design_evidence.evidence_revision(root)
    raw = fields.get("Selected Runs")
    include = fields.get("Requested Readings", "").split()
    prior = fields.get("Audit Inputs")
    previous = previous if isinstance(previous, design_evidence.Attempt) else None
    pending = previous and previous.selection and (not previous.triage or previous.remaining)
    reference = None
    position = 0
    if pending and not raw:
        position = previous.position + int(bool(previous.triage))
        reference = previous.first
        chosen = previous.selection
        item = chosen[position]
        repeated = audit_selection.Selection(root, kind, [], True, False).record()["include"] if include == ["all"] else sorted(include or [])
        if (kind != item["reading"]["kind"] or item["scope"] != scope or item["revision"] != revision
                or include and repeated != item["reading"]["include"] or prior and prior != item["verify"]):
            raise ValueError("saved audit selection or inputs differ, settle a replacement with the user")
        if item["reading"]["catalog"] != audit_selection.Selection(root).catalog:
            raise ValueError("the saved reading catalog has changed")
        record = {"first": reference, "position": position}
    else:
        if raw and (include or prior):
            raise ValueError("give the selection once, with its inputs")
        proposed = json.loads(raw) if raw else [{"kind": kind, "include": include, "verify": prior}]
        if pending:
            if not isinstance(proposed, dict) or proposed.get("replaces") != previous.first:
                raise ValueError("unfinished selection requires an explicit replacement")
            proposed = proposed.get("runs")
        if (not isinstance(proposed, list) or len(proposed) not in (1, 2) or
                not all(isinstance(r, dict) for r in proposed) or proposed[0].get("kind") != kind or
                len(proposed) == 2 and (kind != "targeted" or proposed[1].get("kind") not in ("standard", "deep"))):
            raise ValueError("invalid ordered specifications selection")
        chosen = []
        for spec in proposed:
            depth, choices = spec.get("kind"), spec.get("include", [])
            if set(spec) - {"kind", "include", "verify"} or not isinstance(choices, list):
                raise ValueError("unknown or invalid request inputs")
            targeted = depth == "targeted"
            base = targeted_base(root, design, text, design_evidence.AUDIT_KINDS["specs"])[0] if targeted else None
            if targeted and not base or spec.get("verify") and not targeted:
                raise ValueError("repair verification requires the apply base")
            reading = audit_selection.Selection(root, None if targeted else depth, [] if choices == ["all"] else choices,
                                      choices == ["all"], targeted)
            _, earlier = audit_selection.report_reference(root, spec.get("verify"), base)
            chosen.append({"reading": reading.record(), "base": base, "scope": scope, "revision": revision,
                           "verify": spec.get("verify"), "report": earlier["identity"] if earlier else None})
        item = chosen[0]
        record = {"runs": chosen}
        if pending:
            record["replaces"] = previous.first
    fields["Selected Runs"] = json.dumps(record, separators=(",", ":"))
    fields["Requested Readings"] = json.dumps(item["reading"], separators=(",", ":"))
    fields["Audit Inputs"] = json.dumps({k: v for k, v in item.items() if k != "reading"}, separators=(",", ":"))


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
def recover_selection(run, current, fields):
    """Reconstruct the choice and retry semantics from the event history alone."""
    record = json.loads(fields["Selected Runs"])
    if "runs" in record:
        run.first, run.selection = run.entry, record["runs"]
        if isinstance(current, design_evidence.Attempt) and current.selection and (not current.triage or current.remaining):
            if record.get("replaces") != current.first:
                raise ValueError("a pending choice has no replacement decision")
    else:
        if not isinstance(current, design_evidence.Attempt) or record.get("first") != current.first:
            raise ValueError("unknown audit choice")
        run.first, run.selection = current.first, current.selection
        run.position = current.position + int(bool(current.triage))
        if record.get("position") != run.position or run.position >= len(run.selection):
            raise ValueError("audit position skipped or repeated")
        if not current.triage:
            choice = current.choice or ("start again" if current.fresh else "answer the rest")
            run.fresh = choice == "start again"
            run.predecessor = current.entry
            run.fresh_reference = current.path if current.fresh and current.outcome == "audit-completed" else current.fresh_reference
    item = run.selection[run.position]
    if (item["reading"]["kind"] != fields[design_evidence.AUDIT_KIND] or sorted(run.scope) != item["scope"]
            or json.loads(fields["Requested Readings"]) != item["reading"]
            or json.loads(fields["Audit Inputs"]) != {k: v for k, v in item.items() if k != "reading"}):
        raise ValueError("request does not match the recorded audit selection")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def fresh_boundary(root, attempt):
    """Recover a position's exclusion from its completed fresh request, even if the shared cache is gone."""
    if not attempt.fresh_reference:
        return 0
    prior = root / attempt.fresh_reference
    evidence = audit_selection.load(prior.with_suffix(audit_selection.RUN))
    if (not evidence.get("afresh") or not evidence.get("since") or not audit_selection.reconciled(prior, evidence)
            or evidence.get("destination") != attempt.fresh_reference or
            evidence.get("selection") != attempt.selection[attempt.position]["reading"]):
        raise ValueError("missing or contradictory evidence of the fresh attempt")
    return evidence["since"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def requested_boundary(root, path, fresh):
    owner = design_audit_owner.audit_owner(root, path)
    if owner is None:
        return 0
    attempts = audit_history(design_evidence.log_entries(design_evidence.read_design(owner)[3]))[0]
    attempt = next(a for a in attempts.values() if isinstance(a, design_evidence.Attempt) and a.path == design_evidence.rel_to(path, root))
    if attempt.fresh != fresh:
        raise ValueError("requested retry does not match the fresh start choice")
    return fresh_boundary(root, attempt)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
def matching_run(root, path, attempt):
    """Compare the returned evidence with the exact request, separately from whole-change credit."""
    if not attempt.selection:
        return []
    manifest = audit_selection.load(path.with_suffix(".assignment.json"))
    item = attempt.selection[attempt.position]
    if (not manifest.get("ended") or manifest.get("selection") != item["reading"]
            or manifest.get("revision") != item["revision"] or manifest.get("scope") != item["scope"]
            or manifest.get("base revision") != item["base"]
            or (manifest.get("prior") or {}).get("identity") != item["report"]
            or (manifest.get("prior") or {}).get("path") != item["verify"]
            or manifest.get("destination") != attempt.path):
        return ["audit run does not match its selection, inputs or destination"]
    try:
        boundary = fresh_boundary(root, attempt)
    except ValueError as error:
        return [str(error)]
    if (manifest.get("afresh") != attempt.fresh or attempt.fresh and not manifest.get("since")
            or manifest.get("since", 0) < boundary):
        return ["audit retry does not match the user's fresh start choice"]
    if manifest.get("incomplete") or not manifest.get("complete inventory"):
        return ["audit discovery incomplete"]
    if (manifest.get("accounted") != len(manifest.get("judgments", {}))
            or not audit_selection.reconciled(path, manifest)):
        return ["audit inventory does not reconcile"]
    if item["verify"]:
        original = root / item["verify"]
        if not original.is_file() or hashlib.sha256(original.read_bytes()).hexdigest() != item["report"]:
            return ["the earlier report changed"]
    return []


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: settled-sub-scopes-keep-what-changed]
# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § Admission of an Audit Request
def admit_request(entry, fields, current, applying, closed, occupied, dispatch):
    """Reconstruct one request. Only a new dispatch has a live design and destination to check."""
    audit, path = fields["Audit"], fields.get("Audit Report", "")
    scope = tuple(design_evidence.settled_list(fields.get("Settled Sub-scopes", "")))
    targeted = fields.get(design_evidence.AUDIT_KIND) == "targeted"
    run = design_evidence.Attempt(entry, audit, path, scope if audit == "specs" else (spec_text.CODE,), targeted=targeted)
    pending = isinstance(current, design_evidence.Attempt) and current.pending
    keys = set()
    reasons = {}
    if pending:
        reasons["refuse overlapping attempts"] = f"cannot replace outstanding {current.entry} for {audit}"
    try:
        keys = {str(p).casefold() for p in design_evidence.report_destinations(design_evidence.AUDIT_SKILLS[audit], path)}
        if occupied.intersection(keys):
            reasons["refuse the unavailable destination"] = "reuses an audit request, report or assignment: " + path
        elif dispatch:
            design_evidence.audit_destination(design_evidence.repo_root(), design_evidence.AUDIT_SKILLS[audit], path, fresh=True)
    except (OSError, RuntimeError, ValueError) as error:
        reasons["refuse the path" if not keys else "refuse the unavailable destination"] = str(error)
    if dispatch:
        design, text = dispatch
        applying = applying and design_evidence.is_applying(text)
    try:
        if audit == "specs":
            if dispatch:
                spec_selection(design_evidence.repo_root(), design, text, current, fields)
                dropped = design_evidence.left_out(design_evidence.required_sub_scopes(design_evidence.repo_root(), text), scope)
                if dropped:
                    reasons["refuse the incomplete scope"] = (
                        "the audit-requested entry's Settled Sub-scopes drop %s, each one of the design's sub-scopes, "
                        "which its audit requires" % ", ".join(dropped))
            if "Selected Runs" in fields:
                recover_selection(run, current, fields)
            elif not scope and not targeted:
                raise ValueError("requires Settled Sub-scopes for specs only")
        elif "Settled Sub-scopes" in fields:
            raise ValueError("requires Settled Sub-scopes for specs only")
        elif dispatch and fields.get(design_evidence.AUDIT_KIND) not in ("full", "targeted"):
            raise ValueError("Audit Kind for code must be full or targeted")
    except (ValueError, OSError, KeyError, IndexError, TypeError, AttributeError) as error:
        reasons["refuse the selection or inputs"] = str(error)
    facts = {"Applying?": applying, "Pending?": pending, "Open?": not closed,
             "Valid path?": "refuse the path" not in reasons,
             "Available?": "refuse the unavailable destination" not in reasons,
             "Selection matches?": "refuse the selection or inputs" not in reasons,
             "Scope covered?": "refuse the incomplete scope" not in reasons}
    result = log_decision("Admission of an Audit Request", 3, "Disposition", facts)
    if result != "append the request":
        reasons["refuse after a set of steers closes"] = "cannot start another audit after a set of steers closed"
        raise ValueError(f"{entry} {reasons.get(result, result)}")
    occupied.update(keys)
    return run


def log_decision(title, level, output, facts):
    try:
        table = design_evidence.draft_decision_table(title, design_evidence.LOG_HOME[0], level)
        return constructs.evaluate(*table, [output], facts)[output]
    except (constructs.Undecided, constructs.Overlapping, KeyError) as error:
        raise ValueError(f"{design_evidence.LOG_HOME[0]} § {title}: missing or ambiguous decision for {facts}") from error


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audit-events-identify-one-run]
# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def audit_history(entries, *, finished=False, dispatch=None):
    """Replay the log alone. Keep every decision by entry and the current apply's latest one per type."""
    attempts, latest, occupied = {}, {}, set()
    applying = closed = False
    counts = collections.Counter()
    for kind, number, fields in entries:
        entry = f"{kind}-{number}"
        if kind in ("apply", "entered") or design_evidence.starts_major((kind, number, fields)):
            forced = kind == design_evidence.DESIGN_REASSESSMENT and (design_evidence.read_cause(fields.get(design_evidence.CAUSE, "")) or ("",))[0] == design_evidence.CHANGED_FOUNDATION
            if not forced:
                for run in latest.values():
                    if isinstance(run, design_evidence.Attempt) and run.pending:
                        raise ValueError(f"{entry} cannot leave the apply with {run.entry} outstanding")
            latest, applying, closed = {}, kind == "apply", False
            continue
        if kind == "steer" and applying:
            closed = True
        if kind not in design_evidence.AUDIT_OUTCOMES + design_evidence.AUDITS + (design_evidence.REQUEST, design_evidence.BYPASS, design_evidence.UNFINISHED_CALL):
            continue
        if kind != design_evidence.REQUEST and not applying:
            raise ValueError(f"{entry} stands outside an apply")
        counts[kind] += 1
        if number != counts[kind]:
            raise ValueError(f"{entry} is out of sequence, expected {kind}-{counts[kind]}")
        audit = design_evidence.HISTORICAL_TRIAGES.get(kind, fields.get("Audit"))
        if audit not in design_evidence.AUDIT_SKILLS:
            raise ValueError(f"{entry} must name a specs or code Audit")
        current = latest.get(audit)
        path = fields.get("Audit Report", "")
        if kind in design_evidence.AUDIT_OUTCOMES + (design_evidence.TRIAGE, design_evidence.UNFINISHED_CALL):
            request = fields.get("Request", "")
            run = attempts.get(request)
            if not isinstance(run, design_evidence.Attempt) or not run.path or latest.get(run.audit) is not run:
                raise ValueError(f"{entry} names no current Request in this apply: {request}")
            count = fields.get("Unanswered")
            if count is not None and not (count.isascii() and count.isdigit()):
                raise ValueError(f"{entry} gives an invalid Unanswered count")
            run.answer(kind, number, audit, path, fields.get("Audit Choice"),
                       None if count is None else int(count))
            continue
        if kind == design_evidence.REQUEST:
            run = admit_request(entry, fields, current, applying, closed, occupied, dispatch if dispatch and fields is entries[-1][2] else None)
        else:
            if isinstance(current, design_evidence.Attempt) and (current.bars_bypass if kind == design_evidence.BYPASS else current.pending):
                raise ValueError(f"{entry} cannot replace outstanding {current.entry} for {audit}")
            if kind == design_evidence.BYPASS:
                run = design_evidence.Bypass(entry, audit)
            else:
                scope = tuple(design_evidence.settled_list(fields.get("Settled Sub-scopes", "")))
                targeted = fields.get(design_evidence.AUDIT_KIND) == "targeted"
                if (audit == "specs" and not scope and not targeted) or (audit == "code" and "Settled Sub-scopes" in fields):
                    raise ValueError(f"{entry} requires Settled Sub-scopes for specs only")
                run = design_evidence.Attempt(entry, audit, None, scope if audit == "specs" else (spec_text.CODE,), triage=number, targeted=targeted)
        attempts[entry] = latest[audit] = run
    if finished:
        for run in latest.values():
            if isinstance(run, design_evidence.Attempt) and run.pending:
                raise ValueError(f"cannot finish the apply with {run.entry} outstanding")
        latest = {}
    return attempts, latest


def settled_runs(root, design, text, kind, targeted=True):
    """-> [(entry number, run report, its assignment, whether the user accepted what it left unanswered)] of each
    settled run of an audit's kind logged since the design's last apply entry, the Targeted runs or, with `targeted`
    False, current specification readings or Full code audits, in the log's order; a run whose report or assignment cannot be read held with None."""
    entries = design_evidence.log_entries(text)
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    out = []
    if not applies:
        return out
    attempts, _ = audit_history(entries)
    for k, n, f in entries[applies[-1] + 1:]:
        attempt = attempts.get(f"{k}-{n}")
        if (not isinstance(attempt, design_evidence.Attempt) or attempt.targeted != targeted or not attempt.triage
                or design_evidence.AUDIT_KINDS[attempt.audit] != kind):
            continue
        n = attempt.triage
        run, _ = design_audit_receipts.audit_run(root, design, attempt)
        try:
            manifest = json.loads(run.with_suffix(".assignment.json").read_text(encoding="utf-8")) if run else None
        except (OSError, ValueError):
            manifest = None
        out.append((n, run, manifest if isinstance(manifest, dict) else None, attempt.choice == "accept"))
    return out


def targeted_base(root, design, text, kind):
    """Return the comparison revision and its source, or (None, reason) when unavailable."""
    runs = [r for r in settled_runs(root, design, text, kind) if r[2]] if kind == design_evidence.AUDIT_KINDS["code"] else []
    if runs:
        return runs[-1][2].get("revision"), "the Revision %s-%d read" % (kind, runs[-1][0])
    commit = design_evidence.last_commit(root)
    if commit:
        return commit, "the last commit"
    marker = design_evidence.design_folder(design) / design_evidence.APPLYING_COPY / design_evidence.KEPT_REVISION
    if marker.is_file():
        return marker.read_text(encoding="utf-8").strip(), "the copy kept as the design entered applying"
    return None, "no last commit, and no copy kept as the design entered applying"
