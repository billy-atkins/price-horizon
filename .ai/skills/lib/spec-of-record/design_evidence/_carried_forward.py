"""Carried forward for design documents."""

from . import _vocabulary as design_vocabulary


def carried_forward(parts):
    """-> what a frame's parts, by their titles, hold of the research it carries forward, under either title, or None."""
    body = next((parts[title] for title in design_vocabulary.CARRIED_FORWARD if title in parts), None)
    # Existing readers use the older collection key internally.
    if isinstance(body, str) and body.startswith("**Records:**"):
        return "**Links:**" + body[len("**Records:**"):]
    return body
