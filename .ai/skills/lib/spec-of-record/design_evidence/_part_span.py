"""Part span for design documents."""

import reading


def level_two(text):
    """-> [(title, the 0-based line of its heading)] for each level-two heading of a text, as the one reading gives a
    heading, so a line of a fenced block is none."""
    return [(h.title, h.line - 1) for h in reading.headings(text) if h.level == 2]


def level_three(text):
    """-> [(title, the text beneath it, to the next level-three heading)] for each level-three heading of a text."""
    lines = text.split("\n")
    heads = [h.line - 1 for h in reading.headings(text) if h.level == 3]
    titles = [h.title for h in reading.headings(text) if h.level == 3]
    return [(title, "\n".join(lines[at + 1:heads[n + 1] if n + 1 < len(heads) else len(lines)])) for n, (title, at) in enumerate(zip(titles, heads))]


def part_span(text, title):
    """-> (the offset the level-two heading of that title starts at, the offset its part's text is read from) of the
    first such heading, or None. The part's text is read from the last line break before its first text, the blank
    lines beneath the heading set aside."""
    starts, at = [], 0
    for line in text.split("\n"):
        starts.append(at)
        at += len(line) + 1
    for found, n in level_two(text):
        if found == title:
            line_end = starts[n + 1] - 1 if n + 1 < len(starts) else len(text)
            after = line_end - (len(text[starts[n]:line_end]) - len(text[starts[n]:line_end].rstrip()))
            first = next((i for i in range(after, len(text)) if not text[i].isspace()), len(text))
            return starts[n], len(text) if first == len(text) else text.rfind("\n", after, first)
    return None


def section(text, title):
    """-> the text of the document's part under the level-two heading of that title, to the next level-two heading,
    or None where it holds none."""
    span = part_span(text, title)
    if span is None:
        return None
    lines, at = text.split("\n"), 0
    for n, line in enumerate(lines):
        if at > span[0] and any(n == k for _, k in level_two(text)):
            return text[span[1]:at]
        at += len(line) + 1
    return text[span[1]:]


def frame_parts(text):
    """The design frame's parts, each heading with what it holds."""
    return {title: body.strip() for title, body in level_three(section(text, "The Design Frame") or "")}
