"""Review evidence for design documents."""

from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _proposal_decisions as design_proposal_decisions
from . import _read_report as design_read_report
from . import _report_ending as design_report_ending
from . import _report_fields as design_report_fields
from . import _vocabulary as design_vocabulary
import spec_text
import reading
import constructs
import hashlib
import json


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def cited_names(text, section):
    """Return the record names in full citations to the requested section."""
    return [c.part[0][1].strip() for c in reading.citations(text)
            if c.lineage == (section,) and len(c.part) == 1 and c.part[0][0] == ("Name",)]


def steer_cited(text):
    return cited_names(text, "Steering Decisions")


STEER_CITED = steer_cited

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
HISTORY = "history-started"
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
ACTIVITY = "Activity"
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
VALIDATIONS = ("validation-passed", "validation-failed", "validation-interrupted")
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
AUTHORIZED = {"direct-edit": "change-authorized", "branch-created": "branch-authorized",
              "commit-failed": "commit-authorized", "committed": "commit-authorized",
              "design-spawned": "handoff-chosen", "follow-up-logged": "handoff-chosen",
              "handoff-updated": "handoff-chosen", "feedback-resolved": "feedback-received",
              "review-stopped": "review-started", "step-back-choice": "step-back"}
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
APPLY_ACTIVITY = {"required-work", "result-reviewed", "feedback-received", "commit-authorized", "change-authorized",
                  "review-requested", "applied-without-commit"}


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def activity_data(fields):
    """-> an entry's Activity, {} where it holds none or one out of its form: a `subject`, and a `value` of one
    string or a list of them where its kind gives it one."""
    try:
        data = json.loads(fields.get(ACTIVITY, "null"))
    except ValueError:
        return {}
    if not isinstance(data, dict) or set(data) - {"subject", "value"}:
        return {}
    subject, value = data.get("subject"), data.get("value", "")
    if not isinstance(subject, str) or not subject.strip():
        return {}
    if "value" in data:
        parts = value if isinstance(value, list) else [value]
        if not parts or not all(isinstance(v, str) and v.strip() for v in parts):
            return {}
    return data


def activity_progress(entries, changes):
    """Use None for a milestone the earlier form cannot establish."""
    agreed, drafted = (None, None) if entries else (False, False)
    for entry in entries:
        kind, _, fields = entry
        if design_vocabulary.starts_major(entry) or design_vocabulary.material(entry, changes) or kind == "frame-invalidated":
            agreed = drafted = False
        elif kind == HISTORY:
            initial = activity_data(fields).get("value", [])
            if isinstance(initial, list) and len(initial) >= 3:
                agreed, drafted = ({"yes": True, "no": False}.get(v) for v in initial[:2])
        elif kind == "frame-agreed":
            if agreed is not True:
                drafted = False
            agreed = True
        elif kind == "drafting-finished" and agreed is True:
            drafted = True
    return agreed, drafted

# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry
BASIS = "Review Basis"


def review_stage(text, *, self_review=False):
    entries = design_over_applied.log_entries(text)
    if not any(k == HISTORY for k, _, _ in entries) or design_over_applied.over_applied(entries):
        return None
    agreed, drafted = activity_progress(entries, design_vocabulary.steer_changes(text))
    if agreed is not True:
        return "proposal"
    # The builder checks the written steps before recording drafting completion.
    return "steps" if drafted or self_review else "drafting"


def review_text(text, stage=None):
    """Keep earlier steps on disk while reviewing a replacement proposal."""
    if (stage or review_stage(text)) == "proposal":
        body = design_part_span.section(text, "Design Plan Steps")
        if body is not None:
            start = design_part_span.part_span(text, "Design Plan Steps")[1]
            return text[:start] + "\n" + design_vocabulary.NOT_YET_DRAFTED + "\n\n" + text[start + len(body):]
    return text


# @canon-spec specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def review_basis(text, stage):
    parts = design_proposal_decisions.proposal_sections(text, include_frame=True)
    digest = hashlib.sha256(json.dumps(parts).encode()).hexdigest()
    if stage == "steps":
        digest += ":" + hashlib.sha256((design_part_span.section(text, "Design Plan Steps") or "").encode()).hexdigest()
    else:
        digest += "+" + design_proposal_decisions.proposal_decisions(text)
    return stage + ":" + digest


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def withdraws_reading(kind, fields):
    """Both validation and launch lose their reading when this revision changes."""
    return kind in ("frame-invalidated", "plan-change") or bool(fields.get("Diagnosis"))


# @canon-spec specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review § A Settled Round
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def review_evidence(design, entries, changes):
    """Replay each launch against its own reading. A late settlement cannot revive superseded work."""
    from . import _drafts as design_drafts
    checked = validated = settled = agreement = None
    launches, errors = {}, []
    for entry in entries:
        kind, n, fields = entry
        key, basis = fields["Entry"], fields.get(BASIS)
        changed = design_vocabulary.starts_major(entry) or design_vocabulary.material(entry, changes)
        if changed or kind == "frame-invalidated":
            agreement = None
        if (changed or withdraws_reading(kind, fields)
                or (kind == "entered" and fields.get("Reason") != "taken up")
                or kind in ("apply", "another-round", "steer")):
            checked = validated = settled = None
            launches.clear()
        if kind == "frame-agreed" and basis:
            if agreement != basis:
                if settled != basis or not basis.startswith("proposal:"):
                    errors.append(f"{key}: current proposal needs completed independent review")
                checked = validated = settled = None
                agreement = basis
        if kind == "self-review" and basis:
            path = design_report_fields.report_file(design, kind, n)
            text = spec_text.read(path) if path.is_file() else ""
            rep = design_read_report.read_report(text)
            output = design_part_span.section(text, "Script Output")
            if "Review Basis: " + basis not in (output or "").splitlines():
                errors.append(f"{key}: self-review belongs to different work")
            complete = (design_report_fields.STOPPED_AT not in rep["title"] and design_report_fields.GOAL_COMPARISON in rep["title"]
                        and design_report_fields.FRAME_COMPARISON in rep["title"] and design_report_ending.report_ending(rep) != design_report_fields.CUT_SHORT)
            checked = basis if complete else None
            launches.clear()
            validated = None
            # Proving an unchanged decision preserves its independent reading.
            if checked != settled:
                settled = None
        if kind == "validation-passed" and basis and basis == checked:
            validated = basis
        if kind in ("validation-failed", "validation-interrupted"):
            validated = settled = None
        if kind == "review-started" and basis:
            if validated != basis:
                errors.append(f"{key}: current self-review followed by successful validation required")
            launches[activity_data(fields).get("subject")] = (key, basis)
            settled = None
        if kind == "review-stopped":
            launches = {k: v for k, v in launches.items() if v[0] != activity_data(fields).get("subject")}
        if kind == design_report_fields.REVIEWS[0] and key in launches:
            _, launch = launches.pop(key)
            rep = design_over_applied.load_report(design, kind, n)
            if (not launch or design_report_fields.GOAL_COMPARISON not in rep["title"]
                    or design_report_fields.FRAME_COMPARISON not in rep["title"]
                    or design_report_ending.report_ending(rep) != design_report_fields.OWN_SETTLING):
                continue
            table = design_drafts.draft_decision_table("A Settled Round", "specs/methodology/design-workflow/design-refactor-refine.md", level=4)
            facts = {"Finds a design flaw?": fields.get("Design Flaws") != "0",
                     "Revises the decision?": launch != validated,
                     "Stopped at the structure?": design_report_fields.STOPPED_AT in rep["title"],
                     "Only harmless nits or nothing?": fields.get("Design Flaws") == fields.get("Implementation Flaws") == "0"}
            if constructs.evaluate(*table, ["Follows"], facts)["Follows"] == "the user, for the decision in hand":
                settled = launch
    return errors, agreement, settled
