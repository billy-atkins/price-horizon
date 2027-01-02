"""Tables for record types."""

from . import _declarations as modeling_declarations
from . import _fields as modeling_fields
import reading
import source_text
from . import _basic_tables as record_basic_tables
from . import _record_declarations as record_declarations
from . import _record_fields as record_fields_module
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# a part of a construct is named by its construct's section and its key, the column its construct's definition
# declares in a Reference Key field, read from the canon before any reference: {construct: {key, ...}}
CONSTRUCT_KEYS = {}
CONSTRUCTS_HOME = "specs/methodology/modeling-constructs.md"

# the (path, lineage) of each construct a part's reference by Name names, from outside its section
NAME_CITED = set()


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def declared_construct_keys(canon):
    """Each construct's Reference Key, read from its definition's section, one
    column or a list's items, one to a keyed table in the order its tables come, each the table and its column joined by a
    dot, the place's name the path's own and the column one of that place's table, from the text of the constructs'
    home -> ({construct: {key: its table's index, or None for every table}}, the findings)"""
    out, held, home = [], {}, CONSTRUCTS_HOME
    body = source_text.strip_fences(canon)
    lines = body.split("\n")
    for lineage, (h, end) in source_text.sections(body).items():
        parts = reading.titles(lineage)
        if len(parts) != 2 or parts[0] != "Constructs" or parts[1] not in modeling_fields.FORMS:
            continue
        i = next((k for k in range(h + 1, end) if record_fields_module.opens_key(lines[k]) and record_fields_module.opens_key(lines[k])["key"] == "Reference Key" and record_fields_module._indent(lines[k]) == 0), None)
        if i is None:
            continue
        fields, _ = record_fields_module.read_block(lines, i, 0, end)
        field = fields[0]
        if field["value"]:
            held[parts[1]] = {field["value"]: None}
            continue
        items = [it["text"] for it in field["items"] or [] if it["fields"] is None]
        forms = modeling_fields.FORMS[parts[1]]

        def keyed(k, item):
            levels = item.strip().split(".")
            return len(levels) == 2 and levels[-1] in (forms[k] or []) + ["Name"]
        if not items or len(items) != len(forms) or any(not record_declarations.KEY_VALUE.match(it.strip() + ": x") or not keyed(k, it) for k, it in enumerate(items)):
            out.append((modeling_declarations.KEYED, home, i + 1, f"a construct's definition whose Reference Key is empty, or a list not giving, for each of its tables, a path to one of its columns: {parts[1]}"))
            continue
        held[parts[1]] = {it.strip(): k for k, it in enumerate(items)}
    return held, out


def construct_keys(text_of):
    """Fills CONSTRUCT_KEYS from the constructs' definitions among the texts given -> the findings."""
    held, out = declared_construct_keys(text_of.get(CONSTRUCTS_HOME, ""))
    CONSTRUCT_KEYS.update(held)
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def table_holding(body, column=None):
    """-> (header, rows of cells) of the live table of a text whose Reference Key is the column given, else of the first
    whose header holds it, or of the first table where no column is given; or None. The key's columns come first,
    wherever the table writes them, and the column given first in a table declaring no key, so a reader takes a row's
    key from its first cell."""
    lines = source_text.strip_fences(body).split("\n")
    keys = {t["line"]: t["key"] for tables in record_basic_tables.basic_tables(body).values() for t in tables}
    tables = []
    for i, line in enumerate(lines):
        if line.startswith("|") and not (i and lines[i - 1].startswith("|")) and lines[i + 1:i + 2] and lines[i + 1].startswith("|"):
            header = modeling_fields._cells(line)
            if column is None or column in header:
                tables.append((i, header, keys.get(i + 1, [])))
    if not tables:
        return None
    at, header, key = next((t for t in tables if column and t[2] == [column]), tables[0])
    first = [c for c in key if c in header] or ([column] if column else [])
    order = [header.index(c) for c in first] + [k for k, c in enumerate(header) if c not in first]
    rows = []
    for line in lines[at + 2:]:
        if not line.startswith("|"):
            break
        cells = modeling_fields._cells(line)
        rows.append([cells[k] for k in order] if len(cells) == len(header) else cells)
    return [header[k] for k in order], rows


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def cited_value_findings(sel, r, line, found):
    """A key value a Spec of Record address names holds no section sign, semicolon or
    bracket, whatever it names, a row, a record or a construct's part."""
    sel = reading.spaced_key(sel) or sel
    for p in reading.pairs(sel):
        m = record_declarations.KEY_VALUE.match(p.strip())
        if m and reading.VALUE_FAULT.search(m.group(2)):
            found.append(("modeling-constructs.md § Constructs § Keyed Construct", r, line,
                          f"a key value a Spec of Record address names holding a section sign, a semicolon or a bracket: [{sel}]"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def row_citation(sel, target, table, r, line, found):
    """A Basic Table's row is named by the columns its Reference Key
    names, in their order, and matches exactly one row."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    sel = reading.spaced_key(sel) or sel
    pairs = [record_declarations.KEY_VALUE.match(p.strip()) for p in reading.pairs(sel)]
    # a named table's key written as the path its name and its column make
    prefix = f"{table['name']}." if table.get("name") else ""
    if not all(pairs) or [p.group(1) for p in pairs] != [prefix + k for k in table["key"]]:
        found.append((rule, r, line, f"a row reference naming {[p.group(1) for p in pairs if p] or sel}, not its table's Reference Key {[prefix + k for k in table['key']]}: § {target}"))
        return
    idx = [table["header"].index(k) for k in table["key"] if k in table["header"]]
    wanted = [reading.straight(p.group(2).strip()) for p in pairs]
    cited_value_findings(sel, r, line, found)
    hits = [row for _, row in table["rows"] if len(idx) == len(wanted)
            and [reading.straight(row[i].strip()) if i < len(row) else "" for i in idx] == wanted]
    if len(hits) != 1:
        found.append((rule, r, line, f"a row reference matches {len(hits)} rows: § {target} [{sel}]"))
