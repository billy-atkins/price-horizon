"""Handoffs for follow-ups."""

import design_evidence
import follow_up_items
from contextlib import contextmanager
from . import _editing as follow_editing
from pathlib import Path
import json
import re


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@contextmanager
def approve_handoff(design, decision, name, text):
    import spec_text

    if not re.fullmatch(r"handoff-chosen-[1-9]\d*", decision):
        raise ValueError("expected a handoff-chosen entry")
    design = Path(design).resolve()
    if design.parent.parent != Path(".ai/plans").resolve() or design.parent.name not in ("design-specs", "implement-specs"):
        raise ValueError("use a current design path")
    entries = design_evidence.log_entries(spec_text.read(design))
    choice = next((design_evidence.activity_data(fields) for kind, _, fields in entries
                   if kind == "handoff-chosen" and fields["Entry"] == decision), None)
    item = follow_editing.select(follow_up_items.parse(text)[0], name)
    if not choice or choice["value"] != name or not all(follow_up_items.mentions(item, w) for w in (design.stem, choice["subject"])):
        raise ValueError("entry must identify the selected work and source design")
    path = design_evidence.design_folder(design) / "scratch" / "destinations" / (decision + ".json")
    baseline = json.loads(spec_text.read(path))
    prior = design_evidence.destination_records(design, name).get("follow-up-logged")
    if prior != baseline.get("follow-up-logged"):
        raise ValueError("the selected follow-up changed since the handoff decision")
    if baseline.get("follow-up-logged") == follow_up_items.item_revision(item):
        raise ValueError("handoff requires a changed entry")
    design_evidence.save_attempt(path, dict(baseline, approved=follow_up_items.item_revision(item)))
    try:
        yield
    except BaseException:
        design_evidence.save_attempt(path, baseline)
        raise
