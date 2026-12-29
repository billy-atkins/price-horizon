"""Read results for design documents."""

import design_evidence
import json


def read_results(run):
    """A mutable lookup table alone never certifies a pass."""
    history = design_evidence.result_history(run)
    if not history:
        return {}
    try:
        latest = history[0]
        raw = latest.read_bytes()
        if design_evidence.result_digest(raw) != latest.stem.split("-")[-1]:
            return {}
        snapshot = json.loads(raw, object_pairs_hook=design_evidence.unique_evidence_fields)
        state = json.loads((run / "evidence/index.json").read_text(encoding="utf8"),
                           object_pairs_hook=design_evidence.unique_evidence_fields)
        if isinstance(state, dict) and state == snapshot.get("cases") and all(isinstance(v, dict) for v in state.values()):
            return state
    except (OSError, ValueError, AttributeError):
        pass
    return {}
