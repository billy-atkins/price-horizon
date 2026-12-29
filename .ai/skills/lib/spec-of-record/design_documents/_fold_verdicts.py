"""Fold verdicts for design documents."""

import design_evidence
from . import _current_support as design_current_support
from . import _history as design_history


def fold_verdicts(plan, reports, evidence):
    """Replay replacements in report order, then fold the surviving questions at each exact pair."""
    folder = next(((design_evidence.repo_root() / path).parents[2] / "research" / "inputs"
                   for path, rep in reports if design_evidence.input_mark(rep)), None)
    history = design_history.replay_research(plan, reports, folder)
    contributions = {}
    for answer in history.effective():
        design_current_support.combine_answer(contributions, (answer.area, answer.goal), design_evidence.names_of_text(answer.verdict["Impact"]), answer.path)
    evidence.update(contributions)
