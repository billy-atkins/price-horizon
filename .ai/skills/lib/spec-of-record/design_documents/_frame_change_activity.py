"""Frame change activity for design documents."""

import design_evidence
from . import _questions as design_questions


def frame_change_activity(text, subject):
    # Capture before editing, even when the steer itself is logged at set closure.
    present = design_evidence.read_steps(text)
    if present is None and (design_evidence.section(text, "Design Plan Steps") or "").strip() != design_evidence.NOT_YET_DRAFTED:
        raise ValueError("cannot identify steps present at frame change")
    steps = [step["name"] for step in present or []]
    return design_questions.activity_fields(subject, [str(len(steps)), *steps])
