"""Fields for record types."""

from . import _citations as modeling_citations
from . import _fields as modeling_fields
import re
import reading

CITATION = modeling_citations.CITATION  # the form written once, in the construct module

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# every record type is read from its declaration, by declared_types, the canon's own among them; the checks hold no
# copy of one. A type's own placement is audit-specs' to carry out.
RECORD_FORM = "modeling-constructs.md § Constructs § Record Form"

# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# the rule the reader's checks name: a block's backslashes and a field's list's indentation
FIELDS = "modeling-constructs.md § Fields"

# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
# the homes of the types a rule of the checks reads by their declaration: the Fact type, whose Plural Name titles a
# file's Facts sections, and the types whose record section is its file's last top-level section
FACT_HOME = "specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact"
LAST_TOP_LEVEL = ("specs/methodology/spec-placement/open-question.md § Open Question",)
FIELD_LINE = modeling_fields.FIELD  # the form written once, in the construct module


# ---------------------------------------------------------------- the one reader of a block of fields

def _indent(line):
    expanded = line.expandtabs(4)
    return len(expanded) - len(expanded.lstrip(" "))


def opens_key(line):
    """-> the FIELD match where the line opens a field's key, its first characters after its indentation the key in
    bold, so a record's first line, opening with a list marker, is none; else None."""
    m = FIELD_LINE.match(line)
    return m if m and not m["marker"] else None


def _is_item(line):
    """Whether a line is a list item whose marker is a hyphen and a space, a record's or a plain item's."""
    return re.match(r"^\s*-\s+\S", line) is not None or re.match(r"^\s*-\s*$", line) is not None


def _strip_break(line):
    """-> (the line's text without its last backslash and the space around it, whether the line ends with that
    backslash, whether exactly one space stands before it). A backslash with a space after it ends no line."""
    stripped = line.rstrip()
    if not stripped.endswith("\\"):
        return stripped, False, False
    body = stripped[:-1]
    return body.rstrip(), line.endswith("\\"), body.endswith(" ") and not body.endswith("  ") and len(body.rstrip()) < len(body)


def _next_nonblank(lines, j, end):
    while j < end and not lines[j].strip():
        j += 1
    return j


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
def _own_line(lines, i, end, problems, consumed):
    """A line of a block of fields, a key line or one continuing a value: -> its text without the backslash, after
    checking that it ends with one space and a backslash exactly where a line opening a field's key directly follows."""
    text, had, one_space = _strip_break(lines[i])
    follows = i + 1 < end and opens_key(lines[i + 1]) is not None
    if follows and not had:
        problems.append((FIELDS, i, "A backslash is missing before the next field key. "
                                    "End this line with exactly one space followed by a backslash."))
    elif follows and not one_space:
        problems.append((FIELDS, i, "other than one space before the final backslash on a line immediately before the next field key"))
    elif not follows and had:
        problems.append((FIELDS, i, "a backslash ending a line of a block of fields that no line opening a field's key follows"))
    if consumed is not None:
        consumed.add(i)
    return text


def read_item(lines, i, end=None, problems=None, consumed=None):
    """-> an item of a field's list opening at line i: {"line", "indent", "text_indent", "lines", "text", "fields"},
    its fields read as a block where it opens a field's key, a record, and None where it is a plain item, whose text
    is its first line's content. The item ends as the canon's Markdown rule has a list item end."""
    end = len(lines) if end is None else end
    problems = [] if problems is None else problems
    raw = lines[i]
    indent = _indent(raw)
    m = re.match(r"^(\s*)(-\s*)", raw)
    marker = len(m.group(2)) if m else 2
    text_indent = indent + marker
    item = {"line": i, "indent": indent, "text_indent": text_indent, "lines": [i], "text": None, "fields": None}
    f = FIELD_LINE.match(raw)
    if f and f["marker"]:
        fields, j = read_block(lines, i, text_indent, end, problems, consumed, first=True)
        item["fields"] = fields
        item["lines"] = list(range(i, j))
        return item, j
    item["text"] = _strip_break(raw)[0][text_indent:].strip() if len(raw) >= text_indent else raw.strip()[marker:].strip()
    if consumed is not None:
        consumed.add(i)
    j = i + 1
    while j < end:
        if not lines[j].strip():
            k = _next_nonblank(lines, j, end)
            if k < end and _indent(lines[k]) >= text_indent:
                item["lines"] += list(range(j, k))
                j = k
                continue
            break
        if _indent(lines[j]) < text_indent:
            break
        item["lines"].append(j)
        if consumed is not None:
            consumed.add(j)
        j += 1
    return item, j


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
def read_block(lines, i, indent, end=None, problems=None, consumed=None, first=False):
    """The one reader of a block of fields. Reads the fields standing at `indent` from
    line i, a line opening a field's key, or a record's first line where `first` is given: each field's key, its value
    running to the next line opening a field's key or to the block's end, each line between continuing it, without the
    space and the backslash ending a line, and the list beneath a key, its items at the key's indentation or beyond,
    each item ending as the canon's Markdown rule has a list item end, or the fenced blocks beneath a key holding no
    text, each fence two spaces beyond the key, each block one code block toward the block of fields, so none of its
    lines is read as a field, a record or a list item of it. A list, a table or a fenced block ends the block's
    paragraph, and a field opening the next paragraph is the block's. A block standing two spaces beyond a field's key
    after its text and one blank line is the field's nested block, as the canon has a nested construct stand.
    -> ([field], the line after the block), each field {"key", "value", "line", "lines",
    "items", "inline", "nested", "blocks"}, "nested" as _read_nested gives it, or None, and "blocks" as _read_fenced
    gives each, or None; the reader's checks are appended to `problems` as (rule, 0-based line, message), and the
    lines read to `consumed`."""
    end = len(lines) if end is None else end
    problems = [] if problems is None else problems
    fields = []
    j = i
    while j < end:
        line = lines[j]
        if not line.strip():
            k = _next_nonblank(lines, j, end)
            m = opens_key(lines[k]) if k < end else None
            if m and _indent(lines[k]) == indent:
                j = k
                continue
            break
        m = FIELD_LINE.match(line)
        if not m or (m["marker"] and not (first and j == i)) or (_indent(line) != indent and not (first and j == i)):
            break
        text = _own_line(lines, j, end, problems, consumed)
        value_text = FIELD_LINE.match(text)
        field = {"key": m["key"], "value": ((value_text["value"] if value_text else m["value"]) or "").strip(),
                 "line": j, "lines": [j], "items": None, "inline": bool((m["value"] or "").strip()), "nested": None,
                 "blocks": None}
        fields.append(field)
        j += 1
        # the value's continuation lines, then the list beneath the key, the fenced blocks beneath it, or the block nested
        # beneath its text
        while j < end:
            line = lines[j]
            beneath = field["items"] is None and not field["value"]
            if not line.strip():
                k = _next_nonblank(lines, j, end)
                if k < end and _is_item(lines[k]) and _indent(lines[k]) >= indent and (field["items"] or not opens_key(lines[k])):
                    j = k
                    continue
                if beneath and k < end and _fence(lines[k]) and _indent(lines[k]) == indent + 2:
                    j = k
                    continue
                if field["items"] is None and k < end and opens_key(lines[k]) and _indent(lines[k]) == indent + 2:
                    field["nested"], j = _read_nested(lines, k, indent + 2, end, problems, consumed)
                break
            if beneath and _fence(line) and _indent(line) == indent + 2:
                block, j = _read_fenced(lines, j, end, consumed)
                field["blocks"] = (field["blocks"] or []) + [block]
                continue
            if _is_item(line) and _indent(line) >= indent:
                item, j = read_item(lines, j, end, problems, consumed)
                if field["items"] is None:
                    field["items"] = []
                if item["indent"] != indent + 2:  # each item of the list, not its first alone
                    if hasattr(problems, "items_to_align"):
                        # A record's opening line can independently need a field break.
                        problems.items_to_align[len(problems)] = (item["lines"], indent + 2 - item["indent"])
                    problems.append((FIELDS, item["line"], f"a field's list whose items stand other than two spaces beyond its key: {field['key']}"))
                field["items"].append(item)
                continue
            if field["items"] is not None or _indent(line) < indent or opens_key(line) or reading.starts(line) is not None:
                break
            field["value"] = (field["value"] + " " + _own_line(lines, j, end, problems, consumed).strip()).strip()
            field["lines"].append(j)
            j += 1
        first = False
    return fields, j


def _fence(line):
    """-> the match where the line, past its indentation, opens a fenced block, as the one reading reads a fence, else
    None."""
    return reading.opens_fence(line.expandtabs(4).lstrip(" "))


def _read_fenced(lines, k, end, consumed):
    """A fenced block of a field's value, opening with its fence at line k and closing
    at the first line after it that is a fence of the same character at least as long, or at `end` ->
    ({"line", "lines", "closed", "info", "text"}, the line after it): its 0-based lines, its fences among them, the info string's
    first word, and the lines between its fences dedented by the opening fence's indentation, the block read as the
    one reading reads one."""
    at = _indent(lines[k])
    block = reading.blocks("\n".join(reading.dedented(l.expandtabs(4), at) for l in lines[k:end]))[0]
    close = min(k + block.closes - 1, end - 1)
    if consumed is not None:
        consumed.update(range(k, close + 1))
    return {"line": k, "lines": list(range(k, close + 1)), "closed": block.closed, "info": block.word, "text": block.content}, close + 1

# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
NESTED_HOME = ("specs/methodology/modeling-constructs.md", "Fields § A Nested Construct")


def _read_nested(lines, k, at, end, problems, consumed):
    """The block nested beneath a field's text, opening at line k
    with a key at indentation `at` and running to its last line before one that is not blank and is indented less ->
    ({"line", "lines", "fields", "tables", "construct"}, the line after it): its fields read as blocks of fields at
    `at`, the 0-based first lines of its tables, and whether it opens with a Construct field."""
    last, n = k, k
    while n < end and (not lines[n].strip() or _indent(lines[n]) >= at):
        last = n if lines[n].strip() else last
        n += 1
    fields, tables, j = [], [], k
    while j <= last:
        if lines[j].lstrip().startswith("|"):
            tables.append(j)
            while j <= last and lines[j].lstrip().startswith("|"):
                if consumed is not None:
                    consumed.add(j)
                j += 1
        elif opens_key(lines[j]) and _indent(lines[j]) == at:
            read, j = read_block(lines, j, at, last + 1, problems, consumed)
            fields += read
        else:
            j += 1
    return {"line": k, "lines": list(range(k, last + 1)), "fields": fields, "tables": tables,
            "construct": bool(fields) and fields[0]["key"] == "Construct"}, last + 1
