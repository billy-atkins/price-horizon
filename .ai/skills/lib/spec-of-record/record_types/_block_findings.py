"""Block findings for record types."""

import modeling
import source_text
import layout


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec specs/methodology/spec-style/markdown.md § Markdown
def block_findings(text, offset=0, consumed=None):
    """The reader's checks over every block of fields a file holds, a record's among
    them, a fenced `markdown` block's Markdown read as a file of its own -> [(rule, 1-based line, message)]."""
    lines = source_text.strip_fences(text.replace("\r\n", "\n")).split("\n")
    problems, consumed = [], set() if consumed is None else consumed
    i = 0
    while i < len(lines):
        if i in consumed or not lines[i].strip():
            i += 1
            continue
        line = lines[i]
        if modeling.opens_key(line):
            _, i = modeling.read_block(lines, i, modeling.indent(line), len(lines), problems, consumed)
            continue
        f = modeling.FIELD_LINE.match(line)
        if f and f["marker"]:
            _, i = modeling.read_item(lines, i, len(lines), problems, consumed)
            continue
        i += 1
    out = [(rule, line + 1 + offset, msg) for rule, line, msg in problems]
    for start, _, inner in layout.markdown_blocks(text):
        out += block_findings(inner, offset + start + 1)
    return out
