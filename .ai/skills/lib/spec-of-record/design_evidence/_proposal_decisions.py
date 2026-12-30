"""Proposal decisions for design documents."""

from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _vocabulary as design_vocabulary
import hashlib
import json


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def proposal_decisions(text, *, agreed_account=False):
    frame = design_part_span.frame_parts(text)
    purpose = design_part_span.section(text, "Purpose")
    if not purpose or not purpose.strip():
        raise ValueError("missing purpose")
    if agreed_account:
        before, marker, explanation = purpose.rpartition("\n**Clarifications:** ")
        if not marker or not before.strip() or not explanation.strip() or "\n" in explanation.rstrip("\n"):
            return None
        purpose = before + "\n"
    parts = [purpose] + [design_part_span.section(text, key) for key in ("Design Goals", "Out of Scope", design_vocabulary.IMPACT)]
    cases = design_field_of.records_read(frame.get("Scope"), "Cases")
    if not cases:
        raise ValueError("missing scope cases")
    scope = frame["Scope"].splitlines()
    parts.append([scope[row] for case in cases for row in case["lines"]])
    parts.extend(frame.get(key) for key in ("Approach", "Frame Outcomes"))
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()
