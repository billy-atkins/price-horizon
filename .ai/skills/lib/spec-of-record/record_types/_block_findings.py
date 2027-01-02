"""Block findings for record types."""

from bisect import bisect_right

import follow_up_items
import modeling
import reading
import layout
import format_directives


class _Problems(list):
    def __init__(self):
        super().__init__()
        self.items_to_align = {}


def _blocks(text, problems, consumed):
    """Read each block once, keeping fields inside records and nested blocks with their parents."""
    text = text.replace("\r\n", "\n")
    lines = format_directives.field_lines(reading.lines(text), reading.span_continuations(text))
    boundaries = (*follow_up_items.body_starts(text), len(lines))
    blocks = []
    i = 0
    while i < len(lines):
        if i in consumed or not lines[i].strip():
            i += 1
            continue
        line = lines[i]
        if modeling.opens_key(line):
            end = boundaries[bisect_right(boundaries, i)]
            fields, i = modeling.read_block(lines, i, modeling.indent(line), end, problems, consumed)
            blocks.append(fields)
            continue
        f = modeling.FIELD_LINE.match(line)
        if f and f["marker"]:
            item, i = modeling.read_item(lines, i, len(lines), problems, consumed)
            blocks.append(item["fields"])
            continue
        i += 1
    return blocks


def field_structure(text):
    """Compare owners rather than line numbers, which change when gaps are corrected."""
    def structure(fields):
        return tuple((field["key"], structure((field["nested"] or {}).get("fields")),
                      tuple(structure(item["fields"]) for item in field["items"] or ()))
                     for field in fields or ())

    return tuple(structure(fields) for fields in _blocks(text, [], set()))


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def block_findings(text, offset=0, consumed=None, *, corrections=None, examples=None, inherited=()):
    """The reader's checks over every block of fields a file holds, a record's among
    them, a fenced `markdown` block's Markdown read as a file of its own -> [(rule, 1-based line, message)]."""
    problems = _Problems()
    _blocks(text, problems, set() if consumed is None else consumed)
    mask = format_directives.exclusions(text, inherited)[0] if inherited or format_directives.mentions(text) else None
    out = []
    for index, (rule, line, msg) in enumerate(problems):
        item = problems.items_to_align.get(index)
        name = "list-indentation" if item else "field-breaks"
        if mask and name in mask[line]:
            continue
        if corrections is not None:
            corrections.append((line, name, item))
        if examples is not None and offset:
            examples.append((line + offset, name, msg))
        out.append((rule, line + 1 + offset, msg))
    for start, _, inner in layout.markdown_blocks(text):
        out += block_findings(inner, offset + start + 1, examples=examples, inherited=mask[start] if mask else ())
    return out
