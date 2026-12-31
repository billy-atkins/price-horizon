"""Typography for spec checks."""

import modeling
import source_text
from . import _records as checks_records
import re
import reading


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# a word in a proper noun's own casing, a capital after a lowercase letter within the word, which a header keeps
OWN_CASING = re.compile(r"^[A-Za-z0-9]*[a-z][A-Z][A-Za-z0-9]*$")

# what stands before a table's row in a list item, a quote or an indented block
NESTED_TABLE = re.compile(r"^[\s>]*(?:(?:[-*+]|\d+[.)])\s+)?[\s>]*\|")


def _headed_tables(body, nested=False):
    """-> [(0-based line, header cells)] of each table standing at its file's own level that lies in no construct's
    block: a construct's table follows its construct's definition and is no Basic Table. Asked for the `nested` ones
    too, those of a list item, a quote or an indented block are among them."""
    live = source_text.strip_fences(body)
    lines = live.split("\n")
    if nested:
        lines = [NESTED_TABLE.sub("|", l) for l in lines]
    in_construct = {t["line"] for _, _, _, tables, _ in modeling.declarations(live, source_text.sections(body)) for t in tables}
    return [(i, modeling.cells(l)) for i, l in enumerate(lines)
            if l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[-| :]+\|\s*$", lines[i + 1])
            and not (i > 0 and lines[i - 1].startswith("|")) and i + 1 not in in_construct]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
def header_findings(r, body, found):
    """Each header of a Basic Table, wherever the table stands, is a field label, but a header in backticks and a word
    in a proper noun's own casing."""
    for i, header in _headed_tables(body, nested=True):
        for h in header:
            # a label's first word opens with a capital, a later word made of digits alone
            if h.startswith("`") or (all(modeling.LABEL_WORD.match(w) or OWN_CASING.match(w) for w in h.split(" "))
                                     and not h.split(" ")[0].isdigit()):
                continue
            found.append((checks_records.TABLES, r, i + 1, f"a header that is no field label: {h}"))


def _is_mapping(header, standards):
    """Whether a table headed so is a mapping onto a registered standard: its first header the standard's Name, and a
    Treatment column among the others."""
    return bool(header) and header[0] in standards and "Treatment" in header


# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
def _mapping_formed(t):
    """Whether a mapping's opening fields and columns are those of its one form."""
    std = t["header"][0]
    return (t["header"] == [std, "Section", "Treatment", "Departs For", "Why"] and t["key"] == [std]
            and t["required"] == ["Section", "Treatment"] and t["name"] == f"{std} Elements")


# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
def mapping_table_findings(path, text, scope):
    """Each mapping onto a registered standard is in its one form, opened by its fields, with a Departs For and a Why
    on each row that departs and on no other."""
    found, lines = [], source_text.strip_fences(text).split("\n")
    for i, header in _headed_tables(text):
        above = next((l for l in reversed(lines[:i]) if l.strip()), "")
        if _is_mapping(header, scope.standards) and not above.startswith(tuple(f"**{f}:**" for f in modeling.TABLE_OPENERS)):
            found.append((checks_records.MAPPING, i + 1, f"a mapping onto a standard opened by none of its fields: {header[0]}"))
    for t in (t for ts in modeling.basic_tables(text).values() for t in ts if _is_mapping(t["header"], scope.standards)):
        if not _mapping_formed(t):
            found.append((checks_records.MAPPING, t["field"], "a mapping onto a standard not in its form: its Table Name the standard's "
                          "Name and `Elements`, its Reference Key that Name, its Required `Section, Treatment`, and its "
                          "columns that Name, Section, Treatment, Departs For and Why"))
            continue
        for ln, row in t["rows"]:
            treatment, kind, why = (row[k].strip() if k < len(row) else "" for k in (2, 3, 4))
            kinds = [k.strip() for k in kind.split(",")] if kind else []
            if not treatment.startswith(("the same", "differs:", "not written")):
                found.append((checks_records.MAPPING, ln, "a Treatment opening neither `the same`, `differs:` nor `not written`"))
            elif treatment.startswith("the same"):
                if kind or why:
                    found.append((checks_records.MAPPING, ln, "a Departs For or a Why on a row whose Treatment is the same"))
            elif not kinds or len(kinds) > 2 or any(k not in checks_records.DEPARTS_FOR for k in kinds) \
                    or kinds != sorted(set(kinds), key=checks_records.DEPARTS_FOR.index):
                found.append((checks_records.MAPPING, ln, "a departure whose Departs For is not one or two of " + ", ".join(checks_records.DEPARTS_FOR)
                              + ", in that order"))
            elif not why:
                found.append((checks_records.MAPPING, ln, "a departure with no Why"))
    return found


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def field_findings(r, body, found):
    """Each field's key is one a form declares, and it sits where that form places it,
    a record's fields, a nested record's among them, placed by the one reader through the type its field cites, and the
    fields of a construct nested beneath a record's field placed as that construct's."""
    raw = body.split("\n")
    live = source_text.strip_fences(body).split("\n")
    secs = sorted(source_text.sections(body).items(), key=lambda x: x[1][0])
    unnamed = checks_records.unnamed_record_sections(r, body)
    # the lines the reader places as a record's fields, in a record section of a known type, at any depth
    placed = set()
    for lineage in source_text.sections(body):
        spec = modeling.type_of(lineage.split(" § ")[-1], r)
        if spec and spec["home"] != f"{r} § {lineage}":
            records, _ = modeling.parse_records(body, lineage, spec["section_fields"])
            # a construct's fields nested beneath a record's field are that construct's
            placed |= {i for rec in records for i in modeling.nested_lines(rec)}
            todo = list(records)
            while todo:
                rec = todo.pop()
                for key, value, i in rec:
                    placed.add(i)
                    if isinstance(value, list):
                        todo += value
    for i, line in enumerate(live):
        mm = modeling.FIELD_LINE.match(line)
        if not mm or i in placed:
            continue
        indent, dash, key = mm["indent"], mm["marker"], mm["key"]
        owner = [(lin, s) for lin, s in secs if s[0] < i < s[1]]
        lineage, (h, end) = owner[-1] if owner else ("", (-1, len(raw)))
        if lineage in unnamed:
            continue  # record_findings reports the section once, its type unknown
        title = lineage.split(" § ")[-1]
        spec = modeling.type_of(title, r)
        if spec and spec["home"] == f"{r} § {lineage}":
            spec = None  # its type's own definition, no record section of it
        if spec and (indent or dash) and key in spec["fields"]:
            continue  # a record's own field, whatever another form declares by the same key
        # a type's own section field, whatever another form declares by the same key
        place = "record section" if spec and not indent and not dash and key in spec["section_fields"] else modeling.FIELD_KEYS.get(key)
        if place is None:
            found.append((checks_records.FIELDS, r, i + 1, f"a field whose key no form declares: {key}"))
            continue
        if place == "diagram":
            ok = any(b.word == "mermaid" and h < b.opens - 1 < end for b in reading.blocks(body))
        elif place == "record section":
            ok = spec is not None and not indent and not dash
        elif place == "environment":
            ok = checks_records.in_environments(r) and not indent and not dash
        elif place == "construct":
            # a field of the construct's block
            ok = not indent and not dash
        else:
            ok = spec is not None and key in spec["fields"] and bool(indent or dash)
        if not ok:
            found.append((checks_records.FIELDS, r, i + 1, f"the {key} field outside the place its form gives it"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
def basic_findings(r, body, found, standards):
    """What a table's opening fields get wrong. Of a Basic Table: a Reference Key naming no column of its header, or a
    key value blank or held by two rows; a Required naming no column, or one of the key; and a blank cell under a
    Required column. A mapping onto a standard out of its own form is left at that, its key and the order of its fields
    being part of the form mapping_table_findings reports. Of a section's tables, a construct's among them: a Table Name
    that is no field label or that another table declares, and two tables keyed alike sharing one or both unnamed."""
    for lineage, t in ((lin, t) for lin, ts in modeling.basic_tables(body).items() for t in ts):
        missing = [k for k in t["required"] if k not in t["header"]]
        if missing:
            found.append((checks_records.TABLES, r, t["field"], f"a Required naming no column its table holds: {', '.join(missing)}"))
        both = [k for k in t["required"] if k in t["key"]]
        if both:
            found.append((checks_records.TABLES, r, t["field"], f"a Required naming a column its Reference Key names: {', '.join(both)}"))
        for ln, row in t["rows"]:
            for c in t["required"]:
                if c in t["header"] and not (row[t["header"].index(c)] if t["header"].index(c) < len(row) else ""):
                    found.append((checks_records.TABLES, r, ln, f"a blank cell in a column its Required names: {c}"))
        if _is_mapping(t["header"], standards) and not _mapping_formed(t):
            continue
        if not t["order"]:
            found.append((checks_records.TABLES, r, t["field"], modeling.block_refusal("a table", t["openers"], modeling.TABLE_OPENERS, owner="its form")))
        if not t["key"]:
            continue
        missing = [k for k in t["key"] if k not in t["header"]]
        if missing:
            found.append((checks_records.TABLES, r, t["field"], f"a Reference Key naming no column its table holds: {', '.join(missing)}"))
            continue
        idx = [t["header"].index(k) for k in t["key"]]
        seen = set()
        for ln, row in t["rows"]:
            values = tuple(row[i].strip() if i < len(row) else "" for i in idx)
            if any(not v for v in values):
                found.append((checks_records.TABLES, r, ln, f"a key value left blank: {values}"))
            if values in seen:
                found.append((checks_records.TABLES, r, ln, f"two rows sharing their key: {values}"))
            seen.add(values)
    # each section's tables by their names and by their keys, its Basic Tables' and its constructs'
    names, keyed = {}, {}
    for lineage, ts in modeling.basic_tables(body).items():
        names.setdefault(lineage, []).extend((t["name"], t["field"]) for t in ts if t["name"])
        keyed.setdefault(lineage, []).extend((tuple(t["key"]), t["name"], t["field"]) for t in ts if t["key"])
    for _, construct, _, tables, lineage in modeling.declarations(source_text.strip_fences(body), source_text.sections(body)):
        names.setdefault(lineage, []).extend((t["name"], t["line"]) for t in tables if t.get("name"))
        for key, k in modeling.CONSTRUCT_KEYS.get(construct, {}).items():
            column = key.split(".")[-1]
            for t in (tables if k is None else tables[k:k + 1]):
                if column in t["header"]:
                    keyed.setdefault(lineage, []).append(((column,), t.get("name"), t["line"]))
    for lineage, ns in names.items():
        for n, (name, ln) in enumerate(ns):
            if not all(modeling.LABEL_WORD.match(w) for w in name.split(" ")) or name.split(" ")[0].isdigit():
                found.append(("modeling-constructs.md § Constructs § Tabular Construct", r, ln, f"a Table Name that is no field label: {name}"))
            if any(name == n2 for n2, _ in ns[:n]):
                found.append(("modeling-constructs.md § Constructs § Tabular Construct", r, ln, f"a Table Name another table of its section declares: {name}"))
    for lineage, ks in keyed.items():
        for n, (key, name, ln) in enumerate(ks):
            if any(key == k2 and name == n2 for k2, n2, _ in ks[:n]):
                found.append((checks_records.TABLES, r, ln, f"two tables in one section keyed by {list(key)}, sharing a Table Name or both unnamed: § {lineage}"))
