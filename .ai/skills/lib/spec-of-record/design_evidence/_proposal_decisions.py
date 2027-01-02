"""Proposal decisions for design documents."""

from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _vocabulary as design_vocabulary
from . import _research_record
import hashlib
import json


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def proposal_sections(text, *, include_frame):
    """Read the proposal in fingerprint order for both review and agreement."""
    parts = [design_part_span.section(text, key) for key in ("Purpose", "Design Goals")]
    if include_frame:
        parts.append(design_part_span.section(_research_record.expanded(text), "The Design Frame"))
    # Keep the ending Out of Scope had at the end of the file when Kept Observations follows it.
    scope = design_part_span.section(text, "Out of Scope")
    parts.append(scope and scope.rstrip() + "\n")
    parts.append(design_part_span.section(text, design_vocabulary.IMPACT))
    return parts


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def proposal_decisions(text, *, agreed_account=False):
    # The agreement covers the commitments, including their stated grounds.
    frame = _research_record.frame_parts(text)
    parts = proposal_sections(text, include_frame=False)
    purpose = parts[0]
    if not purpose or not purpose.strip():
        raise ValueError("missing purpose")
    if agreed_account:
        before, marker, explanation = purpose.rpartition("\n**Clarifications:** ")
        if not marker or not before.strip() or not explanation.strip() or "\n" in explanation.rstrip("\n"):
            return None
        parts[0] = before + "\n"
    cases = design_field_of.records_read(frame.get("Scope"), "Cases")
    if not cases:
        raise ValueError("missing scope cases")
    scope = frame["Scope"].splitlines()
    parts.append([scope[row] for case in cases for row in case["lines"]])
    parts.extend(frame.get(key) for key in ("Approach", "Frame Outcomes"))
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()
