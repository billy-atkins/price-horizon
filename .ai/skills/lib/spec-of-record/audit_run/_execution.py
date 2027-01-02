"""Execution for audit run."""

import audit_requests
import audit_selection
import design_evidence
from . import _session as audit_session
from pathlib import Path
import spec_checks
import spec_text
import re
import reading
import format_directives
import time


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-accounts-for-every-judgment]
# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@audit_selection.measured
def start(root, report, scope, base=None, afresh=False, *, depth=None, include=(), all_options=False,
          verify=None, since=0):
    """--pack-shares: list the run's judgments and pack those owed an answer -> (the run, its shares)."""
    root = Path(root).resolve()
    began = time.time()
    relative = (root / report).relative_to(root).as_posix()
    report = design_evidence.audit_destination(root, design_evidence.AUDIT_SKILLS["specs"], relative, fresh=True)
    run = selection = None
    phase = "opening the request"
    try:
        spec_text.audit_read(report.parent.mkdir, parents=True, exist_ok=True)
        base, prior = audit_selection.report_reference(root, verify, base)
        selection = audit_selection.Selection(root, depth, include, all_options, base is not None)
        scope = scope or (prior["scope"] if prior else spec_text.run_sub_scopes())
        minimum = audit_requests.requested_boundary(root, report, bool(afresh))
        if since and since < minimum:
            raise ValueError("the retry predates the requested fresh start")
        phase = "reading the revision"
        revision_before = audit_selection.measured(design_evidence.evidence_revision)(root)
        phase = "discovering judgments"
        run = audit_selection.measured(audit_session.Run, "load_run")(root, report)
        repairs = prior["issues"].values() if prior and prior["preserved"] else ()
        audit_selection.listed_run(run, scope, base, afresh, selection, time.time_ns() if afresh else max(since, minimum), repairs)
        population, _ = audit_selection.measured(design_evidence.scoped_evidence_sources)(root, scope, set())
        if set(run.data["files"]) != population or revision_before != run.data["revision"]:
            raise ValueError("the requested file population changed during discovery")
        revision = run.data["revision"]
        phase = "preserving the revision"
        snapshot = design_evidence.kept_copy(root, revision)
        if snapshot is None:
            snapshot = root / spec_text.SCRATCH_SPACE / "audit-specs" / "snapshots" / revision
            audit_selection.measured(audit_requests.keep_files)(root, snapshot, revision)
        if audit_selection.measured(design_evidence.snapshot_revision)(snapshot) != revision:
            raise ValueError("the preserved audit inputs do not match the requested revision")
        run.data.update(cases=run.script_tests()[0], started=began, prior=prior,
                        destination=report.relative_to(root).as_posix(), **{"complete inventory": True})
        run.data["discovery"] = audit_selection.discovery_proof(run.data)
        if not audit_selection.inventory_stands(run.data):
            raise ValueError("the prepared obligations do not match their identities")
        phase = "packing shares"
        shares = run.pack(publish=False)
        phase = "verifying the packed revision"
        if audit_selection.measured(design_evidence.evidence_revision)(root) != revision:
            raise ValueError("the files changed during packing")
        run.data["prepared"] = time.time()
        phase = "writing the assignment"
        audit_selection.measured(audit_selection.save, "publish_assignment")(run.file, run.data)
        return run, shares
    except (OSError, ValueError, RuntimeError, SystemExit) as error:
        if run is None and not isinstance(error, OSError):
            raise  # an invalid request does not claim a report path
        data = run.data if run else {}
        texts = run.texts if run else None
        data.update(incomplete=str(error), phase=phase, destination=relative, scope=sorted(scope or ()),
                    files=sorted(getattr(texts, "subjects", ())), discovered=sorted(getattr(texts, "discovered", ())),
                    **{"complete inventory": False, "base revision": base})
        if selection:
            data["selection"] = selection.record()
        data.pop("prepared", None)
        message = f"preparation incomplete while {phase}: {error}"
        try:
            audit_selection.save(report.with_suffix(audit_selection.RUN), data)
        except OSError as failed:
            raise ValueError(f"{message}\nCould not save the incomplete assignment: {failed}") from error
        if isinstance(error, OSError):
            raise ValueError(f"{message}\nKeep the files in place. Restore access and retry with a fresh report path.") from error
        raise


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def owed_for_change(root, folder, scope, base, accepted=()):
    """-> each judgment a targeted audit lists for the change since `base`, over the sub-scopes, that is not
    accounted for as the files stand: one owed an answer that does not stand, its text unchanged, among the
    unanswered judgments of a report the user accepted, which is found by its fingerprint wherever a later change
    moved its lines.

    The list is kept in `folder` and built again only for another revision, scope or base: building it makes every
    search that pairs a unit with another place, minutes over a large project, at a gate checked many times in an
    apply. While the revision stands the list changes only where a kept answer comes to hold a further line, so
    answers arriving change what is owed."""
    root = Path(root).resolve()
    run = audit_session.Run(root, Path(folder) / "commit-list.md")
    stands = (audit_selection.measured(design_evidence.evidence_revision)(root), sorted(scope), base)
    if run.data.get("form") != audit_selection.FORM or (run.data.get("revision"), run.data.get("scope"), run.data.get("base revision")) != stands:
        audit_selection.listed_run(run, scope, base)
    else:
        run.data["judgments"] = {k: run.data["judgments"][k] for k in run.data["initial"]}
        run.data.pop("furthered", None)
        run.owe_further()
    left = set()
    for report in accepted:
        left.update(v.get("fingerprint") for v in audit_selection.load(Path(root / report).with_suffix(audit_selection.RUN)).get("unanswered", {}).values())
    out = []
    for key in run.owed():
        check, unit, _ = run.data["judgments"][key]
        if check not in run.held or run.texts.place(unit)[0] is None:
            out.append("unresolved judgment as the files stand: " + key)
        elif not run.fp(key) or run.fp(key) not in left:
            out.append("no good answer as the files stand: " + key)
    audit_selection.save(run.file, run.data)
    return out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def unended(report):
    """-> why a run cannot stand for its audit yet: its readers' answers are not all joined."""
    return [] if audit_selection.load(Path(report).with_suffix(audit_selection.RUN)).get("ended") else ["the audit's run has not ended: " + Path(report).as_posix()]


def unanswered(report):
    """-> the count of judgments a run's report names as unanswered, or None where the run has not ended."""
    data = audit_selection.load(Path(report).with_suffix(audit_selection.RUN))
    return len(data.get("unanswered", {})) if data.get("ended") else None
SKILL = ".ai/skills/audit-specs/SKILL.md"

# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# @canon-spec: specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
VIEW = ("Check", "Reads", "Unit", "Read With", "Found By", "Method")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
VIEW_FORM = ("**Reference Key:** Check \\", "**Required:** Reads, Unit, Method")  # the view's key and the columns every row fills
VIEW_RULE = "rule-checks/materialized-views.md § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]"


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
def checks_view(root):
    """-> the rows of the audit skill's view of its checks, one to a reading check in the table's order: what it reads,
    its unit, what is read with it and how that is found, each from the checks' and the reading units' tables, and
    where its method stands."""
    text = spec_text.read(Path(root) / audit_selection.READING_CHECKS)
    checks = spec_checks.first_table(text, "Specification Reading Checks", "Audit")
    home = Path(root) / audit_selection.READING_UNITS
    units = spec_checks.first_table(spec_text.read(home), "Reading Units", "Audit") if home.is_file() else None
    by = {row[0]: [dict(zip(units[0], row)).get(c, "") for c in ("Unit", "Read With", "Found By")] for row in (units[1] if units else [])}
    rows = []
    for row in (checks[1] if checks else []):
        unit, read_with, found_by = by.get(row[0], ["", "", ""])[:3]
        slug = audit_selection.METHODS + re.sub(r"[^a-z0-9]+", "-", row[0].lower()).strip("-") + ".md"
        rows.append([row[0], row[checks[0].index("Reads")], unit, read_with, found_by, "`%s`" % slug])
    return rows


# @canon-spec: specs/methodology/rule-checks/materialized-views.md § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]
def view_findings(root):
    """-> a finding where the view the audit skill holds differs from the one its sources give, none where the
    project holds no audit skill."""
    if not (Path(root) / SKILL).is_file():
        return []
    text = spec_text.read(Path(root) / SKILL)
    held = spec_checks.first_table(text, "The audits", "Check", 2)
    section = reading.sections(text).get(("The audits",))
    local = text.split("\n")[section.line:section.subtree_ends - 1] if section else []
    if held and list(held[0]) == list(VIEW) and held[1] == checks_view(root) and "\n".join(VIEW_FORM) in "\n".join(local):
        return []
    return [(VIEW_RULE, SKILL, 0, "the skill's view of its checks differs from its sources: run --write-checks-view")]


# @canon-spec: specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views
def write_view(root):
    """Write the view into the audit skill, in place of the table its section on the audits holds, under the lines
    declaring the table's key and its required columns. It writes no other file. -> whether the skill holds that
    section, nothing written where it does not."""
    path = Path(root) / SKILL
    text = path.read_text(encoding="utf-8")
    section, read = reading.sections(text).get(("The audits",)), reading.lines(text)
    if section is None:
        return False
    first, last = section.line - 1, section.subtree_ends - 1
    body = [l.text for l in read[first + 1:last] if l.kind != reading.TABLE and l.text not in VIEW_FORM]
    lines = text.split("\n")
    while body and not body[-1].strip():
        body.pop()
    body += [""] + list(VIEW_FORM)
    table = ["| " + " | ".join(VIEW) + " |", "|" + "---|" * len(VIEW)] + ["| " + " | ".join(c.replace("|", r"\|") for c in r) + " |" for r in checks_view(root)]
    format_directives.write_revision(path, "\n".join(lines[:first + 1] + body + [""] + table + [""] + lines[last:]))
    return True
