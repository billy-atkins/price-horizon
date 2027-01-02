"""Declarations for record types."""

import reading
from . import _declarations as modeling_declarations
from . import _fields as modeling_fields
from . import _list_of_citation as modeling_list_of_citation
import source_text
from pathlib import PurePosixPath
from . import _basic_tables as record_basic_tables
from . import _record_fields as record_fields_module
from . import _parse_records as record_parse_records
from . import _records as record_records
import re


# every record type the specs declare, by its Plural Name, filled by declared_types before the checks run
TYPES = {}

# the record types a fenced `markdown` block declares, by the block's own path and the type's Plural Name, each
# reaching that block alone
BLOCK_TYPES = {}
_TEXT_OF = {}

# the texts the types in place were declared from, so a reader of the forms beside the script's own code alone can tell a setup another
# run left of a project's own texts from the canon's
SET_UP_FROM = [None]


# @canon-spec: specs/methodology/diagrams.md § Diagrams
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
def form_field_keys():
    """Map each field key to its block kind using modeling_declarations.FIELD_TABLE so drafts can rebuild the map."""
    return {"Kind": "environment",
            **{f: {"Diagrams": "diagram", "Record Form #2": "record section"}.get(c, "construct") for f, c, _, _ in modeling_declarations.FIELD_TABLE}}
FIELD_KEYS = form_field_keys()

# the keys the forms give before any record type is read, which each reading of the declared types starts again from
FORM_FIELD_KEYS = dict(FIELD_KEYS)

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# a Spec of Record address's `Key: value`, its key a field label, the construct module's one copy of the form, or a column headed in
# backticks, or a table's name and its key's, joined by a dot, where its construct has more than one keyed table
_LEVEL = rf'(?:{modeling_fields.LABEL}(?: {modeling_fields.LABEL})*|`[^`.]+`)'
KEY_VALUE = re.compile(rf'^({_LEVEL}(?:\.{_LEVEL})*): (.+)$')


def block_path(r, start):
    """-> the path a fenced `markdown` block is read by: its file's path, a hash and the 1-based line of its fence."""
    return f"{r}#L{start + 1}"


# @canon-spec: specs/methodology/scope/form-templates.md § Form Templates
def is_form_template(r):
    """Whether file `r` is a form template, a skill's or the core canon's, told by its name ending `-form-template`
    wherever it sits."""
    return PurePosixPath(r.split("#L")[0]).stem.endswith("-form-template")


def read_for_records(r):
    """Whether file `r` is one whose record types and records are read,
    a file of the canon or an application spec, but a form template, a skill's or the core canon's, whose fields are
    placeholders a copy fills."""
    return (r.startswith("specs/") or r.startswith(".ai/skills/")) and not is_form_template(r)


def type_of(title, r):
    """The record type a section titled `title` holds in file `r`, one whose Plural Name it is and whose records may sit
    there, or None. A canon type's records may sit in any file read_for_records reads, an application spec's type's in
    the application specs, outside a fenced `markdown` block, and a block's type's in that block alone."""
    if r in BLOCK_TYPES and title in BLOCK_TYPES[r]:
        return BLOCK_TYPES[r][title]
    spec = TYPES.get(title)
    if not spec or r is None:
        return None
    reached = not spec["reach"] if "#L" in r else r.startswith(spec["reach"])
    return spec if reached else None


def _raw_type(r, line, fields, tables, lineage, reach):
    values = dict((k, v) for _, k, v in fields)
    rec = [t for t in tables if t["header"] == modeling_fields.RECORD_FIELDS]
    sec = [t for t in tables if t["header"] == modeling_fields.SECTION_FIELDS]
    home = f"{r} § {lineage}"
    rows = [row for _, row in rec[0]["rows"] if len(row) == 6] if rec else []
    return {"table": tuple(tuple(row[:5]) for row in rows),
            # the fields whose Holds cites the canon's nested construct, each holding a construct nested beneath its
            # text
            "own_nested": tuple(row[0] for row in rows if any(source_text.resolve(c, r) == record_fields_module.NESTED_HOME for c in record_fields_module.CITATION.findall(row[5]))),
            "key": [k.strip() for k in values.get("Reference Key", "").split(",") if k.strip()],
            "section_table": tuple(tuple(row[:4]) for _, row in sec[0]["rows"] if len(row) == 5) if sec else (),
            "home": home, "last_top_level": home in record_fields_module.LAST_TOP_LEVEL, "declared": (r, line),
            "reach": reach, "extends": values.get("Extends", "none"),
            # an abstract type, a base holding no records of its own
            "abstract": values.get("Modifier", "none").strip() == "Abstract"}


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def _resolve_types(raw, out, report=True, resolved=()):
    """Each type's chain of bases read once, its fields and its Reference Key its own or its base's, and each field
    holding records resolved to the type it cites; -> {plural: spec}, the problems appended to out where reported.
    `resolved` gives types resolved before, {plural: spec}, which a type may extend or hold and none of which is
    given back."""
    held_by = {spec["home"]: (p, spec) for types in (dict(resolved), raw) for p, spec in types.items()}
    before = {spec["home"] for spec in dict(resolved).values()}

    def base_of(home):
        spec = held_by[home][1]
        cites = record_fields_module.CITATION.findall(spec["extends"]) if spec["extends"] != "none" else []
        base = reading.MARK.join(source_text.resolve(cites[0], spec["declared"][0])) if len(cites) == 1 else None
        return base if base in held_by else None

    def chain(home, seen=()):
        # a type resolved before holds its bases' fields already
        b = None if home in before else base_of(home)
        return (chain(b, seen + (home,)) if b and b not in seen + (home,) else ()) + (home,)
    own = {home: (spec["table"], spec["section_table"], spec["key"],
                  spec["nested"] if home in before else spec["own_nested"],
                  spec["origin"] if home in before else {row[0]: spec["declared"][0] for row in spec["table"]})
           for home, (_, spec) in held_by.items()}
    done = {}
    for p, spec in raw.items():
        types = chain(spec["home"])
        spec["table"] = tuple(row for t in types for row in own[t][0])
        # the fields holding a construct nested beneath them, its own or its bases'
        spec["nested"] = {f for t in types for f in own[t][3]}
        # each field with the file declaring it, where a citation in its Values resolves
        spec["origin"] = {f: r for t in types for f, r in own[t][4].items()}
        # its Reference Key, its own or its nearest base's, of fields it gives and requires
        spec["key"] = next((own[t][2] for t in reversed(types) if own[t][2]), [])
        required = {row[0]: row[2] for row in spec["table"]}
        for k in spec["key"] if len(types) > 1 else []:
            if required.get(k) != modeling_declarations.answers("Field.Required")[0] and report:
                out.append((record_fields_module.RECORD_FORM, *spec["declared"], f"a Reference Key naming a field the type does not give or does not require: {k}"))
        spec["section_table"] = tuple(row for t in types for row in own[t][1])
        spec["section_fields"] = [row[0] for row in spec["section_table"]]
        names = [row[0] for row in spec["table"]] + spec["section_fields"]
        for f in sorted({f for f in names if names.count(f) > 1}):
            if report:
                out.append((record_fields_module.RECORD_FORM, *spec["declared"], f"a field a record type and its base both name: {f}"))

        def holds(field, cell, spec=spec):
            # a citation of a record type's definition, alone or after `a list of`, names the section declaring a type
            m = modeling_list_of_citation.LIST_OF_CITATION.match(cell.strip())  # the one pattern, in the construct module
            cite = m.group(1) if m else cell.strip()
            if not record_fields_module.CITATION.fullmatch(cite) or "[" in cite:
                return None
            origin = spec["origin"].get(field, spec["declared"][0])
            target = reading.MARK.join(source_text.resolve(record_fields_module.CITATION.findall(cite)[0], origin))
            held, held_spec = held_by.get(target, (None, None))
            # an abstract type holds no records, so no field cites its definition
            if held and held_spec["abstract"] and report:
                out.append((record_fields_module.RECORD_FORM, *spec["declared"], f"a field citing an abstract type's definition: {field}"))
            return (held, m is not None) if held else None
        done[p] = record_records.derive(spec, holds)
    # an abstract type is a base, so a type extends it
    bases = {base_of(spec["home"]) for spec in raw.values()}
    for p, spec in raw.items():
        if spec["abstract"] and spec["home"] not in bases and report:
            out.append((record_fields_module.RECORD_FORM, *spec["declared"], f"an abstract type no type extends: {p}"))
    return done


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def _self_holding_findings(types):
    """A type holding itself through fields whose Required is true,
    its own or through other types' in turn, each citing a record type's definition, since no record could end its
    nesting -> findings at each such type's declaration."""
    out = []
    edges = {p: {held for f, (held, _) in spec["holds"].items() if f in spec["required"]} for p, spec in types.items()}

    def reaches(start, p, seen):
        for q in edges.get(p, ()):
            if q == start or (q not in seen and reaches(start, q, seen | {q})):
                return True
        return False
    for p, spec in types.items():
        if reaches(p, p, {p}):
            out.append((record_fields_module.RECORD_FORM, *spec["declared"], f"a record type holding itself through fields whose Required is true: {p}"))
    return out


def closed_set(body, cell, host=None):
    """The identifying values of the members of the
    closed set a Facts record's Values cites, the records of its record section, of a type identifying them by one field,
    or the rows of its Basic Table keyed by one column, or None where it cites no such section; `host` the path the
    citing text is read by, a fenced block's own among them."""
    cites = record_fields_module.CITATION.findall(cell)
    if len(cites) != 1 or "[" in cites[0]:
        return None
    path, target = source_text.resolve(cites[0], None)
    text = body if path is None else _TEXT_OF.get(path)
    title = reading.leaf(target)
    # a section of another file read as the type reaching that file; one of the citing file read by its title's type,
    # record_findings reporting it where that type's records may not sit
    spec = type_of(title, path) if path else (type_of(title, host) if host else TYPES.get(title))
    if text is not None and target in source_text.sections(text) and not spec:
        # a closed set kept as a Basic Table keyed by one column, its members that column's values
        keyed = [t for t in record_basic_tables.basic_tables(text).get(target, []) if len(t["key"]) == 1 and t["key"][0] in t["header"]]
        if len(keyed) == 1:
            i = keyed[0]["header"].index(keyed[0]["key"][0])
            return [row[i] for _, row in keyed[0]["rows"] if i < len(row)]
    if text is None or target not in source_text.sections(text) or not spec or len(spec["identifying"]) != 1:
        return None
    records, _ = record_parse_records.parse_records(text, target, spec["section_fields"])
    return [v for rec in records for k, v, _ in rec if k == spec["identifying"][0]]
