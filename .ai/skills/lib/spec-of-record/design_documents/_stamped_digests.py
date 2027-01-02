"""Stamped digests for design documents."""

import audit_requests
import design_evidence
from . import _cold_parts_problems as design_cold_parts_problems
import spec_text
import json
import subprocess


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
def earlier_run_gaps(root, run, manifest):
    """-> the gaps in an earlier targeted run's evidence, read as complete for the Revision it read."""
    try:
        evidence = spec_text.read(run)
    except (OSError, UnicodeError) as error:
        return [f"cannot read audit report {run}: {error}"]
    judgments = manifest.get("judgments")
    if not isinstance(judgments, dict) or not judgments:
        return ["independent assignment has no required judgments"]
    obligations = {k: set(v) for k, v in judgments.items() if isinstance(v, list)}
    return audit_requests.evidence_gaps(root, evidence, manifest.get("scope") or [], obligations,
                         {k for k, v in obligations.items() if not v}, read_revision=manifest.get("revision"))
TEST_RUN_RULE = "specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run"
ORDER_RULE = ("specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks "
              "[Name: post-apply-review-started-after-the-self-review]")

# the rule of the same check made as the commit is offered or approved
COMMIT_RULE = ("specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks "
               "[Name: commit-offered-after-the-last-reading]")


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § What a Reading's Work Is
# @canon-spec specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
def touched_units(root, design_text=None):
    """-> {path: units} the apply touched against the last commit, for the first self-review over the applied work and
    for the post-apply review, each unit as text_units decides it: those whose lines the diff touched, a file removed
    standing for itself; with no version control, each unit of each declared file or file changed since the saved copy."""
    commit = design_evidence.last_commit(root)
    if commit is None:
        out = {}
        for path in sorted(design_evidence.design_changes(root, design_text or "")):
            out[path] = set(design_evidence.units_of(root, path)) or {path}
        return out
    out = {}
    for path, changed in design_evidence.work_changes(root, commit)[0].items():
        units = design_evidence.units_of(root, path)
        hit = {u for u, (_, span) in units.items() if span & changed}
        removed_units = design_evidence.units_of(root, path, commit).keys() - units.keys()
        out[path] = hit | removed_units or {path}
    removed = subprocess.run(["git", "diff", "--name-only", "-z", "--no-renames", "--diff-filter=D", commit], capture_output=True, text=True,
                             cwd=root, **spec_text.NO_WINDOW).stdout.split("\0")
    for path in removed:
        if path and not design_evidence.is_working_file(path):
            out[path] = {path, *design_evidence.units_of(root, path, commit)}
    return out

# the line opening the stamped units' digests in a self-review's Script Output
STAMPED_UNITS = "$ --stamped-units"


def stamped_units_of(report_text):
    """-> {unit: digest} a self-review's Script Output keeps for the units its stamp takes in, or None where it keeps
    none, a report stamped before the digests were kept."""
    body = design_evidence.section(report_text.replace("\r\n", "\n"), "Script Output") or ""
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == STAMPED_UNITS and i + 1 < len(lines):
            try:
                found = json.loads(lines[i + 1])
            except ValueError:
                return None
            return found if isinstance(found, dict) else None
    return None


def applied_self_reviews(design, entries):
    """-> [(index, report path)] of each self-review entry after the design's last apply entry, in log order."""
    applies = [i for i, e in enumerate(entries) if e[0] == "apply"]
    if not applies:
        return []
    return [(i, design_evidence.report_file(design, "self-review", e[1])) for i, e in enumerate(entries)
            if e[0] == "self-review" and i > applies[-1]]


# @canon-spec specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp
def stamped_digests(root, design, design_text, entries, report_path):
    """-> {unit: digest} for each unit of each file a self-review's stamp takes in, written into the report's Script
    Output by --stamp-settled-report, each the digest the unit had as this reading read it: for a unit its assignment
    owed, the digest its Revision holds; for any other, its digest as it stands where it did not change while the
    reading ran, and otherwise the digest the last stamp kept, or the last commit held for the first self-review over
    the applied work, none for a unit new since. So a fix the reading's own settling made, and a change made while it
    ran, are named at the next check as unread; no copy of the files is kept and nothing is written to the version
    control."""
    files = design_cold_parts_problems.report_stamp_files(root, design_text, "self-review", entries, design)
    reviews = applied_self_reviews(design, entries)
    prior = stamped_units_of(reviews[-1][1].read_text(encoding="utf-8")) if reviews and reviews[-1][1].is_file() else None
    try:
        manifest = json.loads(report_path.with_suffix(".assignment.json").read_text(encoding="utf-8"))
        revision = manifest.get("revision") if isinstance(manifest, dict) else None
    except FileNotFoundError:
        revision = None
    else:
        if not isinstance(revision, (str, dict)):
            raise ValueError("missing self-review assignment revision")
        if isinstance(revision, dict) and sorted({design_evidence.unit_file(u) for u in revision}) != manifest.get("scope"):
            raise ValueError("self-review assignment scope differs from its units")
    current = {}
    for path in files:
        current.update({u: d for u, (d, _) in design_evidence.units_of(root, path).items()})
    if not isinstance(revision, dict):
        # an assignment of the whole changed files, written before units were owed, read them all as they stand
        return current
    commit = design_evidence.last_commit(root) if prior is None else None
    base = prior
    if prior is None and commit is not None:
        base = {}
        for path in files:
            base.update({u: d for u, (d, _) in design_evidence.units_of(root, path, commit).items()})
    out = {}
    for unit in set(current) | set(revision):
        if unit in revision:
            if revision[unit] is not None:
                out[unit] = revision[unit]
        elif base is None or base.get(unit) == current[unit]:
            out[unit] = current[unit]
        elif unit in base and base[unit] is not None:
            out[unit] = base[unit]
    # A deletion after assignment still needs review, including on the first reading.
    for unit, digest in (base or {}).items():
        if digest is not None and unit not in current and unit not in revision:
            out[unit] = digest
    # Keep a reviewed deletion identifiable when the next edit restores the exact committed file.
    # A removed section in a surviving file never marks the file absent.
    present = {design_evidence.unit_file(u) for u in out}
    absent = {path for path, digest in (prior or {}).items() if digest is None}
    absent.update(design_evidence.unit_file(u) for u, digest in revision.items() if digest is None)
    for path in absent - present:
        out[path] = None
    return out


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
def is_pass(before):
    """-> whether a self-review over the applied work is a pass, given the entries of its apply standing before it: one
    standing after an earlier self-review of the same apply, whatever sent the work to proving the fixes, a check's
    settling, a check of the stamp or the user's word, so the traces and the builder checks its report owes are those
    of its own Reads."""
    return any(kind == "self-review" for kind, _, _ in before)
