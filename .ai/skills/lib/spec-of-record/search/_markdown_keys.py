"""Markdown parts for search."""

import reading
import project_files
import source_text
import constructs
from pathlib import Path
import record_types
from . import _identity as search_identity
from . import _models as search_models
from . import _references as search_references
import functools
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def section_parts(rows):
    """-> (items, table rows) of a section's lines, [(line, text)], read once for every keyed part asked of it: each
    list item opening with a field, as (its place among the rows, its indentation, the field's key, its value), and
    each row of each table, as (its line, the Table Name standing above it, the table's header, the row's cells, the
    columns of the Reference Key standing above it)."""
    items, tabled, named, key, header = [], [], None, [], None
    for i, (n, text) in enumerate(rows):
        m, f = search_references.item_field(text), search_references.bare_field(text)
        if m:
            items.append((i, len(m[0]), search_models.squeeze(m[1]), search_models.squeeze(m[2])))
        if f and f[0] == "Table Name" and f[1]:
            named = search_models.squeeze(f[1])
        if not text.strip().startswith("|"):
            if header is not None:
                # a Table Name and a Reference Key open one table
                header, named, key = None, search_models.squeeze(f[1]) if f and f[0] == "Table Name" and f[1] else None, []
            if f and f[0] == "Reference Key":
                key = key_columns(f[1])
            continue
        cells = [search_models.squeeze(c) for c in constructs.cells(text)]
        if header is None:
            header = cells
            continue
        if set(text.strip()) <= set("|-: "):
            continue
        tabled.append((n, named, header, cells, key))
    return items, tabled


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def key_columns(value):
    """-> the columns a Reference Key field names."""
    return [search_models.squeeze(c) for c in re.split(r"[;,]", value) if search_models.squeeze(c)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def find_part(rows, key, parts=None):
    """-> (first line, last line) of the keyed part a key names within a section's lines, [(line, text)]: a record, by
    its identifying fields, or a table's row, by the columns its key names. Match each value as written with
    reference links set aside. Return None where the key names no part."""
    key = reading.spaced_key(key) or key
    # a value is compared with its curly marks straightened, on both sides
    pairs = [tuple(reading.straight(search_models.squeeze(x)) for x in p.split(":", 1)) for p in reading.pairs(key) if ":" in p]
    if not pairs:
        return None
    if rows and rows[0][1] == "## Test Fixtures":
        span = project_files.fixture_spans("\n".join(text for _, text in rows)).get(key)
        return tuple(rows[i - 1][0] for i in span) if span else None
    if parts is None:
        rows = [(n, search_models.strip_links(text)) for n, text in rows]
        parts = section_parts(rows)
    items, tabled = parts
    table = None
    if "." in pairs[0][0]:
        table = pairs[0][0].split(".", 1)[0]
        pairs = [(k.split(".", 1)[-1], v) for k, v in pairs]
    for i, indent, name, value in [] if table else items:
        if (name, reading.straight(value)) != pairs[0]:
            continue
        n = end = rows[i][0]
        for n2, t2 in rows[i + 1:]:
            if t2.strip() and len(t2) - len(t2.lstrip()) <= indent:
                break
            if t2.strip():
                end = n2
        item = reading.straight("\n".join(t for nn, t in rows[i:] if nn <= end))
        if all(re.search(r"\*\*" + re.escape(k) + r":\*\* " + re.escape(v) + r"(?: \\)?\s*$", item, re.M) for k, v in pairs[1:]):
            return n, end
    # a table whose Reference Key names the address's columns before one only holding them
    for n, named, header, cells, _ in sorted(tabled, key=lambda row: row[4] != [k for k, _ in pairs]):
        if table and named != table:
            continue
        names = header if all(k in header for k, _ in pairs) else constructs.keyed(header)
        held = [cells[names.index(k)] if k in names and names.index(k) < len(cells) else None for k, _ in pairs]
        if [h if h is None else reading.straight(h) for h in held] == [v for _, v in pairs]:
            return n, n
    return None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
@functools.lru_cache(maxsize=1)
def constructs_keys():
    """-> {construct: {key: its table's index, or None for every table}}, the Reference Key each construct's
    definition declares in the canon beside this script."""
    home = Path(__file__).resolve().parents[5] / record_types.CONSTRUCTS_HOME
    held = record_types.declared_construct_keys(source_text.read(home))[0] if home.is_file() else {}
    missing = [name for name in constructs.FORMS if name not in held]
    if missing:
        raise search_models.MissingRequirements(f"{search_identity.SKILL}: {record_types.CONSTRUCTS_HOME} declares no Reference Key the search can read for {', '.join(missing)}")
    return held


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def construct_tables(texts, fenced):
    """-> {line of a table's header: (the key its construct declares for it, its column's place) or None} for each
    table of each construct a file's live text declares, None where the table holds no column of a declared key."""
    if not any(text.lstrip().startswith("**Construct:**") for text in texts):
        return {}
    body = "\n".join("" if held else text for text, held in zip(texts, fenced))
    out = {}
    for _, name, _, tables, _ in constructs.declarations(body, source_text.sections(body)):
        for k, table in enumerate(tables):
            out[table["line"]] = next(((key, table["header"].index(column)) for key, at in (constructs_keys()[name] if name in constructs.FORMS else {}).items()
                                       for column in [key.split(".")[-1]] if at in (None, k) and column in table["header"]), None)
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def markdown_parts(texts, fenced, headings):
    """-> [(lineage, key, first line, last line)] for each keyed part a file's sections hold, as a Spec of Record address of the part
    writes its key: a record, by the field its item opens with, a row of a Basic Table declaring a Reference Key, by
    its key's columns, and a row of a construct's table, by the key its definition declares. A value keeps its
    backticks and leaves out the reference's link. Omit values that cannot be named in an address. A repeated key
    under one path, whether in one section or under two headings sharing the path, names its first part alone."""
    if any(h[0] == "Test Fixtures" for h in headings):
        return [("Test Fixtures", key, first, last)
                for key, (first, last) in project_files.fixture_spans("\n".join(texts)).items()]
    texts = [search_models.strip_links(text) for text in texts]
    out, listed, declared = [], set(), construct_tables(texts, fenced)
    for lineage, occurrence, _, start, own_end, subtree_end in headings:
        if not lineage:
            continue
        rows = [(n, texts[n - 1]) for n in range(start, min(subtree_end, len(texts) + 1))]
        parts = section_parts(rows)
        keys, fields, table = [], {}, None
        for n in range(start, min(own_end, len(texts) + 1)):
            text = texts[n - 1]
            if fenced[n - 1]:
                continue
            if not text.strip().startswith("|"):
                table = None
                m, f = search_references.item_field(text), search_references.bare_field(text)
                if m and not reading.VALUE_FAULT.search(m[2]):
                    keys.append((n, search_models.squeeze(m[1]) + ": " + reading.straight(search_models.squeeze(m[2]))))
                if f:
                    fields[search_models.squeeze(f[0])] = search_models.squeeze(f[1])
                elif text.strip() and not m:
                    fields = {}
                continue
            cells = [search_models.squeeze(c) for c in constructs.cells(text)]
            if table is None:
                named = fields.get("Table Name")
                columns = key_columns(fields.get("Reference Key", ""))
                key = [((named + "." if named else "") + c, cells.index(c)) for c in columns] if all(c in cells for c in columns) else []
                table = (cells, [declared[n]] if declared.get(n) else [] if n in declared else key)
                fields = {}
                continue
            header, key = table
            if (key and not set(text.strip()) <= set("|-: ") and len(cells) == len(header)
                    and all(cells[at] and not reading.VALUE_FAULT.search(cells[at]) for _, at in key)):
                keys.append((n, "; ".join(name + ": " + reading.straight(cells[at]) for name, at in key)))
        for n, key in keys:
            span = find_part(rows, key, parts)
            if span and span[0] == n and (lineage, key) not in listed:
                listed.add((lineage, key))
                out.append((lineage, key, span[0], span[1]))
    return out


def comment_annotations(lines):
    """-> [(line, written, path, lineage, key)] for each plain comment line holding a spec annotation."""
    out = []
    for i, line in enumerate(lines, 1):
        m = search_models.ANNOTATION.match(line)
        parsed = search_models.parse_citation(m.group(2)) if m else None
        if parsed and parsed[0]:
            out.append((i, search_models.squeeze(m.group(2)), parsed[0], parsed[1], parsed[2]))
    return out


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
def unit_covered(units, comments, lines, line):
    """-> the name of the unit an annotation on `line` covers: the function, method or class starting under it, comments,
    blank lines and the unit's own decorators passed over; or else the narrowest one it stands in; or else the file's own
    unit, where nothing but comments stands above it. Any other covers the statement under it, named by the constant the
    statement gives or stands in, and '' where there is none."""
    def passed(n):
        return n in (comments or ()) or not lines[n - 1].strip() or bool(search_models.ANNOTATION.match(lines[n - 1]))

    under = next((n for n in range(line + 1, len(lines) + 1) if not passed(n)), len(lines) + 1)
    definitions = [u for u in units if u[1] not in ("module", "file", "constant")]
    marks = under
    if under <= len(lines) and lines[under - 1].lstrip()[:1] in ("@", "["):
        while marks < len(lines) and lines[marks - 1].strip() and all(u[2] != marks for u in definitions):
            marks += 1
    held = ([u for u in definitions if u[2] in (under, marks)] or [u for u in definitions if u[2] <= line <= u[3]]
            or (units[:1] if all(map(passed, range(1, line))) else [])
            or [u for u in units if u[1] == "constant" and u[2] <= under <= u[3]])
    return min(held, key=lambda u: u[3] - u[2])[0] if held else ""
