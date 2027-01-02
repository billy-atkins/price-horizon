"""Recognize linked references in live Markdown and strip the links while preserving each reference's text."""

import re
import reading

SPAN = re.compile(reading.SPAN.pattern)  # a code span, the one reading's form, read here within one line
LINKED = re.compile(r"\[(?P<span>" + reading.span_pattern("d", "held") + r")\]\((?P<target>[/#][^)\s]*)\)")


def live_lines(text):
    """-> the file's lines, a fenced block's and the front matter's blanked, so neither is read as text a reader sees,
    as the one reading of a text finds them."""
    return reading.live(text, front_matter=True, blank="").split("\n")


def strip(text):
    """-> the text with each link a reference carries removed, the reference's span left as written, a fenced block's
    example of a link left as it stands."""
    if "[`" not in text:
        return text
    live = reading.live(text, front_matter=True, blank="")
    # LINKED never crosses a newline. Split only when a protected line must be kept.
    if live == text:
        return LINKED.sub(r"\g<span>", text)
    return "\n".join(LINKED.sub(r"\g<span>", line) if visible else line
                     for line, visible in zip(text.split("\n"), live.split("\n")))
