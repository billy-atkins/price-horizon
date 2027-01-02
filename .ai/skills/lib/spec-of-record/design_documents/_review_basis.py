"""Review basis for design documents."""

import audit_requests
import design_evidence
import constructs
from . import _report_research as design_report_research
from . import _with_entry as design_with_entry
import follow_ups
import json
from pathlib import Path
import record_types
import spec_text
import re
import reading


def linked_activities(design):
    """Stable identities for existing linked records, including archived children."""
    links = set()
    parent = design.parent
    for folder in parent.parent.iterdir():
        if not folder.is_dir():
            continue
        for catalog in (folder, folder / "archive"):
            for path in catalog.glob("*.md"):
                if path == design:
                    continue
                source_text = spec_text.read(path)
                end = next((h.line - 1 for h in reading.headings(source_text) if h.level == 2), None)
                header = "\n".join(source_text.splitlines()[:end])
                source = re.search(r"^\*\*Spawned By:\*\*\s*([^\s\\]+)", header, re.M)
                if source and design_evidence.rename(source[1], folder.name, parent.name) == design.stem:
                    links.add("design-spawned:" + design_evidence.rename(path.stem, folder.name, parent.name))
    follow = parent.parent.parent / "follow-ups.md"
    if follow.is_file():
        for item in follow_ups.read_items(follow):
            if follow_ups.mentions(item, design.stem):
                links.add("follow-up-logged:" + item.name)
    for kind in design_evidence.REVIEWS:
        for path in (design_evidence.design_folder(design) / "reports" / kind).glob("*.md"):
            if path.stem.isdigit():
                links.add("review-started:" + kind + "-" + path.stem)
    return links


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def earlier_entry(entry, changes):
    """-> what a log entry records, in the words the canon's table of what an earlier log establishes gives it."""
    kind, _, fields = entry
    if design_evidence.starts_major(entry):
        return "a design reassessment"
    if design_evidence.material(entry, changes):
        return "a set of steers changing the goals or the frame"
    if kind == "entered" and fields.get("Reason") in design_evidence.SENT_BACK:
        return "a send-back"
    return {design_with_entry.AUTOPILOT_ENABLED: "an enabling of the autopilot", "plan-approval": "a plan's approval", "apply": "an apply",
            design_evidence.REVIEWS[0]: "an adversarial review"}.get(kind, "any other")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Earlier Log Establishes
def proves_what_stands(design, entries, i, changes):
    """Whether the log shows that the adversarial review whose entry stands at index i read a complete draft and began
    after every earlier entry withdrawing what was agreed: a design reassessment, a send-back or a set of steers
    changing the goals or the frame. Its start shows it, where a `review-started` entry names it. With no start, the
    version its work read shows it: a version the design first held at or after the last withdrawing entry. Where the
    review's report stands and gives no version, its entry's version is the one it was appended at, which shows
    nothing. A review with no withdrawing entry before it began after each of them. A review of a proposal read no
    complete draft."""
    kind, n, fields = entries[i]
    start = next((j for j in range(i - 1, -1, -1) if entries[j][0] == "review-started"
                  and design_evidence.activity_data(entries[j][2]).get("subject") == f"{kind}-{n}"), None)
    if start is not None and entries[start][2].get(design_evidence.BASIS, "").startswith("proposal:"):
        return False
    withdrawn = [j for j, e in enumerate(entries[:i]) if design_evidence.starts_major(e) or design_evidence.material(e, changes)
                 or (e[0] == "entered" and e[2].get("Reason") in design_evidence.SENT_BACK)]
    if not withdrawn:
        return True
    if start is not None:
        return start > withdrawn[-1]
    if design_evidence.report_file(design, kind, n).is_file() and design_evidence.report_version(design_evidence.load_report(design, kind, n)) is None:
        return False
    held = design_evidence.versions(entries, changes)
    return design_evidence.entry_version(entries[i]) > (held[withdrawn[-1] - 1] if withdrawn[-1] else design_evidence.FIRST_VERSION)

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the entry kinds of the builder's own two readings of the plan
READINGS = ("design-refactor-refine", "self-review")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def plan_digest(text):
    """Keep nested field names and examples. Exclude only header bookkeeping and the log."""
    lines = text.split("\n")
    dropping = False
    header = True
    kept = []
    headings = {n: title for title, n in design_evidence.level_two(text)}
    for i, line in enumerate(lines):
        if i in headings:
            header = False
            dropping = headings[i] == design_evidence.LOG
        if not dropping and not (header and re.match(r"\*\*(Status|Version|Validated):\*\*", line)):
            kept.append(line)
    return design_evidence.content_hash("\n".join(kept), leave_out=(), leave_out_sections=())


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def reading_before(entries, wanted):
    """Use only the latest reading of the current revision in this phase."""
    applied = design_evidence.over_applied(entries)
    for i in range(len(entries) - 1, design_report_research.phase_start(entries, applied) - 1, -1):
        kind, n, fields = entries[i]
        if kind == wanted:
            data = design_evidence.activity_data(fields)
            value = data.get("value")
            if data.get("subject") == f"{kind}-{n}" and isinstance(value, str) and not value.startswith("failed:"):
                return i, [fields["Entry"], value]
            break
        if design_evidence.withdraws_reading(kind, fields) or kind in (design_evidence.HISTORY, "design-refactor-refine", "frame-agreed"):
            break
    return None, None


def review_digest(kind, entries):
    if kind == "self-review" and not design_evidence.over_applied(entries):
        _, proof = reading_before(entries, READINGS[0])
        return proof and proof[1]


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § Facts
def run_limit(name):
    body = spec_text.canon_texts()["specs/methodology/design-workflow/order-of-a-designs-work.md"]
    fact = body.split("**Name:** " + name + " run length", 1)[1].split("\n\n", 1)[0]
    return int(fact.split("**Initial Value:**", 1)[1].split()[0])


# @canon-spec specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply
def reached_the_commit(entries, design=None):
    """Infer an unrecorded move to awaiting the commit from an apply and its settlements."""
    approved = bypassed = triaged = False
    required = set()
    # An earlier apply can only owe work visible in its own readings. A later
    # edit to the tree cannot add a required audit to the earlier decision.
    design_text = design_evidence.read_design(design)[3] if design and Path(design).is_file() else None
    held, last = set(), {}
    for kind, number, fields in entries:
        key, data = fields.get("Entry", f"{kind}-{number}"), design_evidence.activity_data(fields)
        if kind == "self-review" and design_text:
            assignment = design_evidence.report_file(design, kind, number).with_suffix(".assignment.json")
            if assignment.is_file():
                try:
                    paths = json.loads(spec_text.read(assignment))["scope"]
                    if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                        return False
                except (KeyError, TypeError, OSError, ValueError):
                    return False
                required.update(audit_requests.audit_types(design_evidence.repo_root(), design_text, paths))
        if kind == "steer":
            return False
        if kind in (*design_evidence.AUDITS, design_evidence.REVIEWS[1], "self-review"):
            if fields.get("Design Flaws", "0") != "0":
                return False
            if fields.get("Implementation Flaws", "0") != "0":
                settlements = design_evidence.load_report(design, kind, number)["settlements"] if design else []
                if not settlements or any(s.get("Lies In") == "the design plan" for s in settlements):
                    return False
        if kind == "result-reviewed":
            approved = data.get("value") == "approved"
        elif kind == "feedback-received":
            held.add(key)
        elif kind == "feedback-resolved":
            held.discard(data.get("subject"))
        elif kind in (design_evidence.REQUEST, design_evidence.BYPASS, design_evidence.UNFINISHED_CALL, *design_evidence.AUDIT_OUTCOMES, *design_evidence.AUDITS):
            last[fields.get("Audit")] = kind
            bypassed = kind == design_evidence.BYPASS
            triaged = kind in design_evidence.AUDITS and fields.get("Led To") == "proving the fixes"
        proof = (kind == "self-review" and triaged and fields.get("Implementation Flaws", "0") == "0"
                 and not str(data.get("value", "")).startswith("failed:"))
        if ((proof or approved and bypassed) and not held and required <= last.keys()
                and all(k == design_evidence.BYPASS or k in design_evidence.AUDITS for k in last.values())):
            return True
    return False


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs § A Run at Its Length
def step_back_due(entries, blocked=False, design=None):
    counts = [0, 0]
    due = approval = False
    active = False
    waiting = None
    limits = None
    sent_back, from_send_backs = 0, False
    applied = None
    for at, entry in enumerate(entries):
        kind, _, fields = entry
        if kind == "apply":
            applied = at
        elif kind == "entered" and applied is not None:
            if reached_the_commit(entries[applied + 1:at], design):
                sent_back = 0
            applied = None
        if design_evidence.starts_major(entry) or kind == "step-back":
            if from_send_backs and kind == "step-back":
                sent_back = 0
            else:
                counts = [0, 0]
                due = False
            from_send_backs = False
            waiting = fields["Entry"] if kind == "step-back" else None
            approval = active = False
        elif kind == "abandonment-chosen":
            due, from_send_backs, waiting = False, False, None
        elif kind == "step-back-choice" and design_evidence.activity_data(fields).get("subject") == waiting:
            waiting = None
        elif kind in ("committed", "applied-without-commit", "commit-authorized") or fields.get("Led To") == "awaiting the commit":
            sent_back = 0
        elif kind in ("review-started", "review-stopped", "entered"):
            if kind == "entered":
                reason = fields.get("Reason")
                if reason in design_evidence.SENT_BACK and reason != "sent back for a dependency":
                    sent_back += 1
                if reason in ("sent back to the step back", "sent back to reassess") or (
                        reason == "sent back" and sent_back >= run_limit("send-back")):
                    from_send_backs = True
            active = kind == "review-started"
            approval = False
        elif kind == "plan-approval":
            approval = active
        elif kind == design_evidence.REVIEWS[0]:
            if limits is None:
                limits = [run_limit("design flaw"), run_limit("implementation flaw")]
            for j, key in enumerate(("Design Flaws", "Implementation Flaws")):
                counts[j] = counts[j] + 1 if fields.get(key, "0") != "0" else 0
            if any(n >= limit for n, limit in zip(counts, limits)):
                table = design_evidence.draft_decision_table("A Run at Its Length", "specs/methodology/design-workflow/design-refactor-refine.md")
                facts = {"The run": "a run of flaws", "Blocked?": blocked, "Approval ended the round?": approval}
                due |= constructs.evaluate(*table, ["Follows"], facts)["Follows"] == "the step back"
            approval = active = False
    return due or from_send_backs or waiting is not None


# @canon-spec specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What
def dependency_named(text):
    field = design_evidence.field_of(design_evidence.header_text(text), design_evidence.DEPENDS_ON)
    return bool(field and design_evidence.named(record_types.value_of(field)))


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review
def already_reported(design, subject):
    """Whether the report the assignment a launch names would write already exists."""
    kind, _, n = str(subject or "").rpartition("-")
    return kind in design_evidence.REVIEWS and n.isdigit() and design_evidence.report_file(design, kind, int(n)).exists()
