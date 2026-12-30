"""Proposal decisions for design documents."""

from . import _field_of as design_field_of
from . import _part_span as design_part_span
from . import _vocabulary as design_vocabulary
import hashlib
import json


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § When an Entry Is Appended
def proposal_decisions(text):
    # The agreement covers the commitments, including their stated grounds.
    frame = design_part_span.frame_parts(text)
    parts = [design_part_span.section(text, key) for key in ("The Problem", "Design Goals", "Out of Scope", design_vocabulary.IMPACT)]
    # The blank line before a section that later follows Out of Scope is no part of what was agreed.
    parts[2] = parts[2] and parts[2].rstrip() + "\n"
    cases = design_field_of.records_read(frame.get("Scope"), "Cases")
    if not cases:
        raise ValueError("missing scope cases")
    parts.append([frame["Scope"].splitlines()[row] for case in cases for row in case["lines"]])
    parts.extend(frame.get(key) for key in ("Approach", "Frame Outcomes"))
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()
