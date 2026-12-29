"""The record types, facts, closed sets, Basic Tables and construct keys the specs declare, and the parts a
reference names: what the construct checks read before they run, read here once for every skill's script that runs them.
declared_types fills TYPES; the checks then read it.

The one reader of a block of fields is here too: every script reads where a block of fields, a field's value, a field's
list and a record begin and end through read_block and read_item, as the canon's rule on fields states them. Where a
list item ends is the canon's Markdown rule, read here for a record's item and, by the same rule, by the blank-line
check's element reader."""
import re
from pathlib import PurePosixPath

import constructs
import layout
import reading
from spec_text import (APPLICATION_SPECS, CORE_CANON, FIXTURES_SECTION, RECORD_SELECTOR, fixture_spans, resolve, scope_folder,
                       sections, strip_fences)

CITATION = constructs.CITATION  # the form written once, in the construct module


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# every record type is read from its declaration, by declared_types, the canon's own among them; the checks hold no
# copy of one. A type's own placement is audit-specs' to carry out.
RECORD_FORM = "modeling-constructs.md § Constructs § Record Form"


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# the rule the reader's checks name: a block's backslashes and a field's list's indentation
FIELDS = "modeling-constructs.md § Fields"


# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec specs/methodology/spec-placement/open-question.md § Open Question
# the homes of the types a rule of the checks reads by their declaration: the Fact type, whose Plural Name titles a
# file's Facts sections, and the types whose record section is its file's last top-level section
FACT_HOME = "specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact"
LAST_TOP_LEVEL = ("specs/methodology/spec-placement/open-question.md § Open Question",)


FIELD_LINE = constructs.FIELD  # the form written once, in the construct module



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


# @canon-spec specs/methodology/modeling-constructs.md § Fields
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


# @canon-spec specs/methodology/modeling-constructs.md § Fields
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


# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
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


class Record(list):
    """A record as the checks read one, [(key, value, 0-based line)], and `constructs`, {key: its nested block}, for
    each of its fields holding a construct nested beneath it."""
    constructs = {}


def record_of(item):
    """-> a record as the checks read one, a Record, from an item opening a field's key: a field holding records gives
    them as a list of records, and a field holding plain items the items' texts, one to a line. A block nested beneath
    a field's text that opens with a Construct field is that field's construct; each field of any other nested block is
    a field of the record."""
    out = Record()
    out.constructs = {f["key"]: f["nested"] for f in item["fields"] if f["nested"] is not None and f["nested"]["construct"]}
    out += [(f["key"], value_of(f), f["line"]) for f in record_fields(item)]
    return out


def record_fields(item):
    """-> the fields of a record's item as the one reader gives them, in order, each field of a block nested beneath a
    field's text that opens with no Construct field among them, after the field it stands beneath."""
    out = []
    for f in item["fields"] or []:
        out.append(f)
        if f["nested"] is not None and not f["nested"]["construct"]:
            out += f["nested"]["fields"]
    return out


def nested_lines(rec):
    """-> the 0-based lines of each field of the constructs a record and the records it holds hold nested, at any depth."""
    out, todo = set(), [rec]
    while todo:
        r = todo.pop()
        for block in getattr(r, "constructs", {}).values():
            out |= {g["line"] for g in block["fields"]}
        todo += [x for _, value, _ in r if isinstance(value, list) for x in value]
    return out


def value_of(field):
    """-> a field's value: its text, or, beneath its key, its records as a list of records, or its plain items' texts
    one to a line, after any text on its key's line."""
    if field["items"] is None:
        return field["value"]
    if any(it["fields"] is not None for it in field["items"]):
        return [record_of(it) if it["fields"] is not None else [(None, it["text"], it["line"])] for it in field["items"]]
    items = "\n".join(it["text"] for it in field["items"])
    return (field["value"] + "\n" + items) if field["value"] else items


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec specs/methodology/spec-style/markdown.md § Markdown
def block_findings(text, offset=0, consumed=None):
    """The reader's checks over every block of fields a file holds, a record's among
    them, a fenced `markdown` block's Markdown read as a file of its own -> [(rule, 1-based line, message)]."""
    lines = strip_fences(text.replace("\r\n", "\n")).split("\n")
    problems, consumed = [], set() if consumed is None else consumed
    i = 0
    while i < len(lines):
        if i in consumed or not lines[i].strip():
            i += 1
            continue
        line = lines[i]
        if opens_key(line):
            _, i = read_block(lines, i, _indent(line), len(lines), problems, consumed)
            continue
        f = FIELD_LINE.match(line)
        if f and f["marker"]:
            _, i = read_item(lines, i, len(lines), problems, consumed)
            continue
        i += 1
    out = [(rule, line + 1 + offset, msg) for rule, line, msg in problems]
    for start, _, inner in layout.markdown_blocks(text):
        out += block_findings(inner, offset + start + 1)
    return out


# ---------------------------------------------------------------- the record types the specs declare

def derive(spec, holds=None):
    """A type's fields, its identifying fields, its Reference Key, and its unique, required, defaulted, listed and
    record-holding fields, from its tables; `holds` resolves a Values cell citing a record type's definition to
    (the type's Plural Name, whether the field holds a list) or None."""
    spec["fields"] = [f for f, _, _, _, _ in spec["table"]]
    spec["identifying"] = list(spec["key"])
    spec["unique"] = [f for f, unique, _, _, _ in spec["table"] if unique == constructs.answers("Record.Unique")[0]]
    spec["required"] = [f for f, _, req, _, _ in spec["table"] if req == constructs.answers("Field.Required")[0]]
    spec["defaults"] = {f: d for f, _, _, d, _ in spec["table"] if d}
    # a field's values, where its Values cell lists them
    spec["values"] = {f: constructs.quoted_values(v) for f, _, _, _, v in spec["table"]
                      if constructs.quoted_values(v) is not None}
    # a field whose Values cite a record type's definition holds its records, one or a list; a field whose Values cite
    # a closed set's record section takes its values from that set's members
    spec["holds"] = {}
    for f, _, _, _, v in spec["table"]:
        held = holds(f, v) if holds else None
        if held:
            spec["holds"][f] = held
    spec["cited"] = {f: v for f, _, _, _, v in spec["table"] if CITATION.fullmatch(v) and f not in spec["holds"]}
    # its section fields, each row's Field, Required, Default Value and Values
    sec = spec.get("section_table", ())
    spec["section_required"] = [f for f, req, _, _ in sec if req == constructs.answers("Field.Required")[0]]
    spec["section_defaults"] = {f: d for f, _, d, _ in sec if d}
    spec["section_values"] = {f: constructs.quoted_values(v) for f, _, _, v in sec if constructs.quoted_values(v) is not None}
    return spec


# every record type the specs declare, by its Plural Name, filled by declared_types before the checks run
TYPES = {}


# the record types a fenced `markdown` block declares, by the block's own path and the type's Plural Name, each
# reaching that block alone
BLOCK_TYPES = {}


_TEXT_OF = {}

# the texts the types in place were declared from, so a reader of the forms beside the script's own code alone can tell a setup another
# run left of a project's own texts from the canon's
SET_UP_FROM = [None]


# @canon-spec specs/methodology/diagrams.md § Diagrams
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/spec-placement/environments.md § Environments
def form_field_keys():
    """-> each field key the forms give with the kind of block it stands in, worked out from constructs.FIELD_TABLE,
    so a drafted copy of the definitions works it out again."""
    return {"Kind": "environment",
            **{f: {"Diagrams": "diagram", "Record Form #2": "record section"}.get(c, "construct") for f, c, _, _ in constructs.FIELD_TABLE}}


FIELD_KEYS = form_field_keys()
# the keys the forms give before any record type is read, which each reading of the declared types starts again from
FORM_FIELD_KEYS = dict(FIELD_KEYS)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# a Spec of Record address's `Key: value`, its key a field label, the construct module's one copy of the form, or a column headed in
# backticks, or a table's name and its key's, joined by a dot, where its construct has more than one keyed table
_LEVEL = rf'(?:{constructs.LABEL}(?: {constructs.LABEL})*|`[^`.]+`)'
KEY_VALUE = re.compile(rf'^({_LEVEL}(?:\.{_LEVEL})*): (.+)$')


def block_path(r, start):
    """-> the path a fenced `markdown` block is read by: its file's path, a hash and the 1-based line of its fence."""
    return f"{r}#L{start + 1}"


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates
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
    rec = [t for t in tables if t["header"] == constructs.RECORD_FIELDS]
    sec = [t for t in tables if t["header"] == constructs.SECTION_FIELDS]
    home = f"{r} § {lineage}"
    rows = [row for _, row in rec[0]["rows"] if len(row) == 6] if rec else []
    return {"table": tuple(tuple(row[:5]) for row in rows),
            # the fields whose Holds cites the canon's nested construct, each holding a construct nested beneath its
            # text
            "own_nested": tuple(row[0] for row in rows if any(resolve(c, r) == NESTED_HOME for c in CITATION.findall(row[5]))),
            "key": [k.strip() for k in values.get("Reference Key", "").split(",") if k.strip()],
            "section_table": tuple(tuple(row[:4]) for _, row in sec[0]["rows"] if len(row) == 5) if sec else (),
            "home": home, "last_top_level": home in LAST_TOP_LEVEL, "declared": (r, line),
            "reach": reach, "extends": values.get("Extends", "none"),
            # an abstract type, a base holding no records of its own
            "abstract": values.get("Modifier", "none").strip() == "Abstract"}


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
def _resolve_types(raw, out, report=True, resolved=()):
    """Each type's chain of bases read once, its fields and its Reference Key its own or its base's, and each field
    holding records resolved to the type it cites; -> {plural: spec}, the problems appended to out where reported.
    `resolved` gives types resolved before, {plural: spec}, which a type may extend or hold and none of which is
    given back."""
    held_by = {spec["home"]: (p, spec) for types in (dict(resolved), raw) for p, spec in types.items()}
    before = {spec["home"] for spec in dict(resolved).values()}

    def base_of(home):
        spec = held_by[home][1]
        cites = CITATION.findall(spec["extends"]) if spec["extends"] != "none" else []
        base = " § ".join(resolve(cites[0], spec["declared"][0])) if len(cites) == 1 else None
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
            if required.get(k) != constructs.answers("Field.Required")[0] and report:
                out.append((RECORD_FORM, *spec["declared"], f"a Reference Key naming a field the type does not give or does not require: {k}"))
        spec["section_table"] = tuple(row for t in types for row in own[t][1])
        spec["section_fields"] = [row[0] for row in spec["section_table"]]
        names = [row[0] for row in spec["table"]] + spec["section_fields"]
        for f in sorted({f for f in names if names.count(f) > 1}):
            if report:
                out.append((RECORD_FORM, *spec["declared"], f"a field a record type and its base both name: {f}"))

        def holds(field, cell, spec=spec):
            # a citation of a record type's definition, alone or after `a list of`, names the section declaring a type
            m = constructs.LIST_OF_CITATION.match(cell.strip())  # the one pattern, in the construct module
            cite = m.group(1) if m else cell.strip()
            if not CITATION.fullmatch(cite) or "[" in cite:
                return None
            origin = spec["origin"].get(field, spec["declared"][0])
            target = " § ".join(resolve(CITATION.findall(cite)[0], origin))
            held, held_spec = held_by.get(target, (None, None))
            # an abstract type holds no records, so no field cites its definition
            if held and held_spec["abstract"] and report:
                out.append((RECORD_FORM, *spec["declared"], f"a field citing an abstract type's definition: {field}"))
            return (held, m is not None) if held else None
        done[p] = derive(spec, holds)
    # an abstract type is a base, so a type extends it
    bases = {base_of(spec["home"]) for spec in raw.values()}
    for p, spec in raw.items():
        if spec["abstract"] and spec["home"] not in bases and report:
            out.append((RECORD_FORM, *spec["declared"], f"an abstract type no type extends: {p}"))
    return done


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
def declared_types(text_of):
    """Each record type a Record Form declares in a file read_for_records reads, by its Plural Name, a type extending
    another holding its base's fields first; each added to TYPES and its fields' keys to FIELD_KEYS, and the closed-set
    resolver set. The types a fenced `markdown` block declares are read too, each reaching that block alone and none of
    their declarations' findings reported. -> the findings of each other declaration: its section's title, its Plural
    Name, its fields beside its base's, its Reference Key, the types its fields hold and what it does as an abstract
    type."""
    SET_UP_FROM[0] = text_of
    FIELD_KEYS.clear()
    FIELD_KEYS.update(FORM_FIELD_KEYS)
    out, raw = [], {}
    # Only a declaration with a Plural Name can register a type. The separate
    # construct check still diagnoses missing fields in every submitted text.
    methodology = scope_folder(CORE_CANON)
    for r, body in sorted(text_of.items(), key=lambda kv: (not kv[0].startswith(methodology), kv[0])):
        if "**Plural Name:**" not in body or not read_for_records(r):
            continue
        for line, name, fields, tables, lineage in constructs.declarations(strip_fences(body), sections(body)):
            values = dict((k, v) for _, k, v in fields)
            plural = values.get("Plural Name", "").strip()
            rec = [t for t in tables if t["header"] == constructs.RECORD_FIELDS]
            # a type extending another may declare no table of record fields, its records holding its base's fields alone
            if name != "Record Form" or not plural or not rec and not constructs.extends(fields):
                continue  # its form is the construct check's to report
            title = lineage.split(" § ")[-1]
            if re.match(r"(?:A|An|The) ", title) or title == plural:
                out.append((RECORD_FORM, r, line, f"a record type's section titled other than with the type's name, bare: {title}"))
            if plural in raw:
                out.append((RECORD_FORM, r, line, f"a Plural Name another record type declares: {plural}"))
                continue
            # a canon type's records may sit in any file read for records, an application type's in the application specs
            raw[plural] = _raw_type(r, line, fields, tables, lineage,
                                    scope_folder(APPLICATION_SPECS) if constructs.in_application_specs(r) else "")
    for p, spec in _resolve_types(raw, out).items():
        TYPES[p] = spec
        for key in spec["fields"]:
            FIELD_KEYS.setdefault(key, "record")
        for key in spec["section_fields"]:
            FIELD_KEYS.setdefault(key, "record section")
    out += _self_holding_findings(TYPES)
    # the types a fenced `markdown` block declares, read with the canon's, each reaching the block alone
    for r, body in sorted(text_of.items()):
        if layout.MARKDOWN_INFO not in body or not read_for_records(r):
            continue
        for start, _, inner in layout.markdown_blocks(body):
            path = block_path(r, start)
            _TEXT_OF[path] = inner
            if "**Plural Name:**" not in inner:
                continue
            block_raw = {}
            for line, name, fields, tables, lineage in constructs.declarations(strip_fences(inner), sections(inner)):
                values = dict((k, v) for _, k, v in fields)
                plural = values.get("Plural Name", "").strip()
                rec = [t for t in tables if t["header"] == constructs.RECORD_FIELDS]
                if name != "Record Form" or not plural or not rec and not constructs.extends(fields) or plural in block_raw:
                    continue
                block_raw[plural] = _raw_type(path, line, fields, tables, lineage, path)
            if block_raw:
                BLOCK_TYPES[path] = _resolve_types(block_raw, [], False, {p: spec for p, spec in TYPES.items() if not spec["reach"]})
                for spec in BLOCK_TYPES[path].values():
                    for key in spec["fields"]:
                        FIELD_KEYS.setdefault(key, "record")
    _TEXT_OF.update(text_of)
    constructs.CLOSED_SET = closed_set
    constructs.FACTS_SECTION = next((p for p, spec in TYPES.items() if spec["home"] == FACT_HOME), None)
    constructs.READ_FACT = read_fact
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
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
            out.append((RECORD_FORM, *spec["declared"], f"a record type holding itself through fields whose Required is true: {p}"))
    return out


def closed_set(body, cell, host=None):
    """The identifying values of the members of the
    closed set a Facts record's Values cites, the records of its record section, of a type identifying them by one field,
    or the rows of its Basic Table keyed by one column, or None where it cites no such section; `host` the path the
    citing text is read by, a fenced block's own among them."""
    cites = CITATION.findall(cell)
    if len(cites) != 1 or "[" in cites[0]:
        return None
    path, target = resolve(cites[0], None)
    text = body if path is None else _TEXT_OF.get(path)
    title = target.split(" § ")[-1]
    # a section of another file read as the type reaching that file; one of the citing file read by its title's type,
    # record_findings reporting it where that type's records may not sit
    spec = type_of(title, path) if path else (type_of(title, host) if host else TYPES.get(title))
    if text is not None and target in sections(text) and not spec:
        # a closed set kept as a Basic Table keyed by one column, its members that column's values
        keyed = [t for t in basic_tables(text).get(target, []) if len(t["key"]) == 1 and t["key"][0] in t["header"]]
        if len(keyed) == 1:
            i = keyed[0]["header"].index(keyed[0]["key"][0])
            return [row[i] for _, row in keyed[0]["rows"] if i < len(row)]
    if text is None or target not in sections(text) or not spec or len(spec["identifying"]) != 1:
        return None
    records, _ = parse_records(text, target, spec["section_fields"])
    return [v for rec in records for k, v, _ in rec if k == spec["identifying"][0]]


def read_fact(host, cite, name):
    """The fact a Reads item cites, in its file or another, as a
    Decision Table takes it, untyped where its record breaks the Fact's Checks -> (Type, Values, May Be Absent), or
    None where it cites none."""
    path, target = resolve(cite, host)
    text = _TEXT_OF.get(path)
    if text is None or target not in sections(text):
        return None
    body, secs = strip_fences(text), sections(text)
    for _, n, d in constructs.fact_records(body, {target: secs[target]}):
        if n == name:
            # its record judged with its file's Facts records, as its file's own check judges it
            return constructs.checked_facts(constructs.fact_records(body, secs)).get(n)
    return None


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
def closed_set_findings(text_of):
    """A closed set's records sit in the one record section a Values
    cites, a fact's or a field's; another section of its type holding records where they may sit is reported, and so is
    a field whose Values cite the definition of the set's type, since a field naming a member cites the set's section."""
    # Fact values and second record sections both require a Records field.
    # A candidate still goes through the ordinary Markdown and field readers.
    candidates = {r: body for r, body in text_of.items() if "**Records:**" in body}
    out, homes = [], {}
    for r, body in candidates.items():
        if not read_for_records(r):
            continue
        for _, _, d in constructs.fact_records(strip_fences(body), sections(body)):
            if d.get("cited"):
                path, target = resolve(CITATION.findall(d["cited"])[0], r)
                homes[(path, target)] = target.split(" § ")[-1]
    for spec in TYPES.values():
        for f, cell in spec["cited"].items():
            path, target = resolve(CITATION.findall(cell)[0], spec["origin"].get(f, spec["declared"][0]))
            homes[(path, target)] = target.split(" § ")[-1]
    closed = set()
    for (path, target), title in homes.items():
        spec = type_of(title, path)
        if not spec:
            continue
        closed.add(title)
        for r, body in candidates.items():
            if not r.startswith(spec["reach"]):
                continue
            live = strip_fences(body).split("\n")
            for lineage, (h, end) in sections(body).items():
                if lineage.split(" § ")[-1] == title and (r, lineage) != (path, target) and any(opens_key(l) and opens_key(l)["key"] == "Records" for l in live[h + 1:end]):
                    out.append((RECORD_FORM, r, h + 1, f"a second record section of the closed set {path} § {target}"))
    for p, spec in TYPES.items():
        for f, (held, _) in spec["holds"].items():
            if held in closed:
                out.append((RECORD_FORM, *spec["declared"], f"a field whose Values cite the definition of a type whose record section a Values cites, the set's home, where a field naming a member cites that section: {f}"))
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
def parse_records(body, lineage, section_keys=()):
    """A record section's records, read through the one reader.

    -> (records, problems): each record a list of (key, value, line) in the order written, a field holding records
    giving them as a list of records and a field holding plain items their texts one to a line; each problem (rule,
    0-based line, message). A record section holds only fields: an optional Diagrams list, then the section fields
    its type declares, then Records, whose value is one list item per record.
    """
    lines = body.split("\n")
    h, end = sections(body)[lineage]
    while end > h + 1 and lines[end - 1].strip() in ("", "---"):
        end -= 1
    problems, records = [], []
    k = _next_nonblank(lines, h + 1, end)
    fields, j = read_block(lines, k, 0, end, problems) if k < end and opens_key(lines[k]) and _indent(lines[k]) == 0 else ([], k)
    keys = [f["key"] for f in fields]
    if fields and fields[0]["key"] == "Diagrams":
        cites = []
        for it in fields[0]["items"] or []:
            mm = re.fullmatch(r'`([^`]+)`', it["text"] or "") if it["fields"] is None else None
            if mm:
                cites.append(mm.group(1))
            else:
                problems.append((RECORD_FORM, it["line"], "a Diagrams bullet is not one reference"))
        if not cites:
            problems.append((RECORD_FORM, h, "a record section's Diagrams field lists no diagram"))
        elif cites != sorted(cites):
            problems.append((RECORD_FORM, h, "a record section's Diagrams list is not sorted"))
    elif "Diagrams" in keys:
        problems.append((RECORD_FORM, fields[keys.index("Diagrams")]["line"], "a record section's Diagrams field standing after another field"))
    if "Records" not in keys or keys[-1] != "Records":
        problems.append((RECORD_FORM, h, "a record section does not hold its records under **Records:**"))
        return records, problems
    recs = fields[-1]
    if recs["inline"]:
        problems.append((RECORD_FORM, recs["line"], "a record section's Records written on its key's line, not beneath it"))
    for it in recs["items"] or []:
        if it["fields"] is None:
            problems.append((RECORD_FORM, it["line"], "a record does not open with a field"))
            continue
        records.append(record_of(it))
    k = _next_nonblank(lines, j, end)
    if k < end:
        problems.append((RECORD_FORM, k, "a record section holds something other than its fields"))
    if not records:
        problems.append((RECORD_FORM, h, "a record section holds no record"))
    return records, problems


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# a part of a construct is named by its construct's section and its key, the column its construct's definition
# declares in a Reference Key field, read from the canon before any reference: {construct: {key, ...}}
CONSTRUCT_KEYS = {}
CONSTRUCTS_HOME = "specs/methodology/modeling-constructs.md"


# the (path, lineage) of each construct a part's reference by Name names, from outside its section
NAME_CITED = set()


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def declared_construct_keys(canon):
    """Each construct's Reference Key, read from its definition's section, one
    column or a list's items, one to a keyed table in the order its tables come, each the table and its column joined by a
    dot, the place's name the path's own and the column one of that place's table, from the text of the constructs'
    home -> ({construct: {key: its table's index, or None for every table}}, the findings)"""
    out, held, home = [], {}, CONSTRUCTS_HOME
    body = strip_fences(canon)
    lines = body.split("\n")
    for lineage, (h, end) in sections(body).items():
        parts = lineage.split(" § ")
        if len(parts) != 2 or parts[0] != "Constructs" or parts[1] not in constructs.FORMS:
            continue
        i = next((k for k in range(h + 1, end) if opens_key(lines[k]) and opens_key(lines[k])["key"] == "Reference Key" and _indent(lines[k]) == 0), None)
        if i is None:
            continue
        fields, _ = read_block(lines, i, 0, end)
        field = fields[0]
        if field["value"]:
            held[parts[1]] = {field["value"]: None}
            continue
        items = [it["text"] for it in field["items"] or [] if it["fields"] is None]
        forms = constructs.FORMS[parts[1]]

        def keyed(k, item):
            levels = item.strip().split(".")
            return len(levels) == 2 and levels[-1] in (forms[k] or []) + ["Name"]
        if not items or len(items) != len(forms) or any(not KEY_VALUE.match(it.strip() + ": x") or not keyed(k, it) for k, it in enumerate(items)):
            out.append((constructs.KEYED, home, i + 1, f"a construct's definition whose Reference Key is empty, or a list not giving, for each of its tables, a path to one of its columns: {parts[1]}"))
            continue
        held[parts[1]] = {it.strip(): k for k, it in enumerate(items)}
    return held, out


def construct_keys(text_of):
    """Fills CONSTRUCT_KEYS from the constructs' definitions among the texts given -> the findings."""
    held, out = declared_construct_keys(text_of.get(CONSTRUCTS_HOME, ""))
    CONSTRUCT_KEYS.update(held)
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def part_citation(sel, path, target, text_of, r, line, found):
    """A part's reference names one identifier
    of the construct its section declares, and a part of that construct holds it."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    body = text_of[path]
    declared = [d for d in constructs.declarations(strip_fences(body), sections(body)) if d[4] == target]
    keyed = [t for t in basic_tables(body).get(target, []) if t["key"]]
    cols = [(KEY_VALUE.match(p.strip()) or re.match(r'()', '')).group(1) for p in sel.split("; ")]
    named = cols[0].split(".")[0] if "." in cols[0] else None
    # the Basic Table the reference's path or its key's columns name, where it names no construct's key
    own = {k.split(".")[-1] for k in CONSTRUCT_KEYS.get(declared[0][1], {})} if declared else set()
    picked = [t for t in keyed if (t["name"] == named if named else t["key"] == cols and not t["name"])]
    if keyed and (not declared or picked or cols[0].split(".")[-1] not in own):
        if len(picked) != 1:
            found.append((rule, r, line, f"a row reference naming no one table its section holds by its path or its key's columns: § {target} [{sel}]"))
        else:
            row_citation(sel, target, picked[0], r, line, found)
        return
    if not declared:
        found.append((rule, r, line, f"a bracket on a section that is no record section, declares no construct and holds no Basic Table declaring a Reference Key: § {target}"))
        return
    _, construct, _, tables, _ = declared[0]
    cited_value_findings(sel, r, line, found)
    m = KEY_VALUE.match(sel.strip())
    keys = CONSTRUCT_KEYS.get(construct, {})
    key = m.group(1) if m else None
    # a key its construct names by its table, written alone, is read so in the application specs alone until they are
    # migrated
    if m and key not in keys and constructs.in_application_specs(r):
        key = next((k for k in keys if k.endswith("." + key)), key)
    if not m or key not in keys or ";" in sel:
        found.append((rule, r, line, f"a part reference not written as one key a {construct} has: [{sel}]"))
        return
    column, value = key.split(".")[-1], m.group(2).strip()
    k = keys[key]
    values = [row[t["header"].index(column)] for t in (tables if k is None else tables[k:k + 1])
              if column in t["header"]
              for _, row in t["rows"] if len(row) == len(t["header"])]
    if not [v for v in values if v == value]:
        found.append((rule, r, line, f"a part reference matches no part: § {target} [{sel}]"))
    elif column == "Name" and (path != r or not sections(body)[target][0] < line - 1 < sections(body)[target][1]):
        NAME_CITED.add((path, target))


def basic_tables(body):
    """Each section's Basic Tables, a table opened by any of the fields constructs.TABLE_OPENERS gives, in live text ->
    {lineage: [table]}. What a table holds: `name`, its Table Name or None; `key` and `required`, the columns its
    Reference Key and its Required name; `openers`, its opening fields in the order written, and `order`, whether that
    is their form's order; `header`, its cells; `rows`, each (line, cells); `line`, its header's line; and `field`, its
    first opening field's line."""
    live = strip_fences(body)
    lines, secs = live.split("\n"), sorted(sections(body).items(), key=lambda x: x[1][0])
    decls = constructs.declarations(live, sections(body))
    in_construct = {t["line"] for _, _, _, tables, _ in decls for t in tables}
    in_construct |= {t["classes"]["line"] for _, _, _, tables, _ in decls for t in tables if "classes" in t}
    out = {}
    for i, l in enumerate(lines):
        if not l.startswith("|") or (i and lines[i - 1].startswith("|")) or i + 1 in in_construct:
            continue
        # the table's opening fields, the trailing run of them in the block of fields directly before it, read through
        # the one reader of a block of fields
        k = i - 1
        while k >= 0 and not lines[k].strip():
            k -= 1
        start = k
        while start >= 0 and lines[start].strip() and reading.starts(lines[start]) is None:
            start -= 1
        first = next((n for n in range(start + 1, k + 1) if opens_key(lines[n]) and _indent(lines[n]) == 0), None)
        given = {}
        for f in (read_block(lines, first, 0, k + 1)[0] if first is not None else []):
            if f["key"] not in constructs.TABLE_OPENERS or f["key"] in given:
                given = {}
                continue
            value = value_of(f)
            value = value if isinstance(value, str) else ""
            given[f["key"]] = (f["line"] + 1, [c.strip() for c in value.split(",") if c.strip()])
        if not given:
            continue
        owner = [lin for lin, (h, end) in secs if h < i < end]
        rows, j = [], i + 2
        while j < len(lines) and lines[j].startswith("|"):
            rows.append((j + 1, constructs._cells(lines[j])))
            j += 1
        lineage = owner[-1] if owner else ""
        out.setdefault(lineage, []).append({
            "key": given.get("Reference Key", (0, []))[1], "required": given.get("Required", (0, []))[1],
            "name": ", ".join(given.get("Table Name", (0, []))[1]) or None,
            "order": [f for f in constructs.TABLE_OPENERS if f in given] == sorted(given, key=lambda g: given[g][0]),
            "openers": sorted(given, key=lambda g: given[g][0]),
            "header": constructs._cells(l), "rows": rows, "line": i + 1,
            "field": min(n for n, _ in given.values())})
    return out


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def table_holding(body, column=None):
    """-> (header, rows of cells) of the live table of a text whose Reference Key is the column given, else of the first
    whose header holds it, or of the first table where no column is given; or None. The key's columns come first,
    wherever the table writes them, and the column given first in a table declaring no key, so a reader takes a row's
    key from its first cell."""
    lines = strip_fences(body).split("\n")
    keys = {t["line"]: t["key"] for tables in basic_tables(body).values() for t in tables}
    tables = []
    for i, line in enumerate(lines):
        if line.startswith("|") and not (i and lines[i - 1].startswith("|")) and lines[i + 1:i + 2] and lines[i + 1].startswith("|"):
            header = constructs._cells(line)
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
        cells = constructs._cells(line)
        rows.append([cells[k] for k in order] if len(cells) == len(header) else cells)
    return [header[k] for k in order], rows


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def cited_value_findings(sel, r, line, found):
    """A key value a Spec of Record address names holds no section sign, semicolon or
    bracket, whatever it names, a row, a record or a construct's part."""
    for p in sel.split("; "):
        m = KEY_VALUE.match(p.strip())
        if m and re.search(r'[§;\]]', m.group(2)):
            found.append(("modeling-constructs.md § Constructs § Keyed Construct", r, line,
                          f"a key value a Spec of Record address names holding a section sign, a semicolon or a bracket: [{sel}]"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def row_citation(sel, target, table, r, line, found):
    """A Basic Table's row is named by the columns its Reference Key
    names, in their order, and matches exactly one row."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    pairs = [KEY_VALUE.match(p.strip()) for p in sel.split("; ")]
    # a named table's key written as the path its name and its column make
    prefix = f"{table['name']}." if table.get("name") else ""
    if not all(pairs) or [p.group(1) for p in pairs] != [prefix + k for k in table["key"]]:
        found.append((rule, r, line, f"a row reference naming {[p.group(1) for p in pairs if p] or sel}, not its table's Reference Key {[prefix + k for k in table['key']]}: § {target}"))
        return
    idx = [table["header"].index(k) for k in table["key"] if k in table["header"]]
    wanted = [p.group(2).strip() for p in pairs]
    cited_value_findings(sel, r, line, found)
    hits = [row for _, row in table["rows"] if len(idx) == len(wanted) and [row[i].strip() if i < len(row) else "" for i in idx] == wanted]
    if len(hits) != 1:
        found.append((rule, r, line, f"a row reference matches {len(hits)} rows: § {target} [{sel}]"))


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def record_citation(sel, path, target, text_of, r, line, found):
    """A reference to a keyed part matches exactly one part. In a record section it names every identifying field of
    the section's type, in order, and matches one of the section's own items. In a file of the tests' fixtures it names
    a fixture by its key, read through the fixtures' own reader, since a fixture's snippet may hold records of its own.
    In any other section it is a part's reference, which part_citation reads."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    cited_value_findings(sel, r, line, found)
    if target == FIXTURES_SECTION:
        if sel not in fixture_spans(text_of[path]):
            found.append((rule, r, line, f"a record reference matches 0 records: § {target} [{sel}]"))
        return
    spec = type_of(target.split(" § ")[-1], path)
    if not spec:
        part_citation(sel, path, target, text_of, r, line, found)
        return
    pairs = [KEY_VALUE.match(p.strip()) for p in sel.split("; ")]
    if not all(pairs):
        found.append((rule, r, line, f"a record reference not written as Key: value pairs: [{sel}]"))
        return
    keys = [p.group(1) for p in pairs]
    if keys != spec["identifying"]:
        found.append((rule, r, line, f"a record reference names {keys}, not {spec['identifying']}"))
        return
    wanted = [p.group(2).strip() for p in pairs]
    records, _ = parse_records(text_of[path], target, spec["section_fields"])
    hits = [rec for rec in records
            if [str(dict((k, v) for k, v, _ in rec).get(key, "")).strip() for key in keys] == wanted]
    if len(hits) != 1:
        found.append((rule, r, line, f"a record reference matches {len(hits)} records: § {target} [{sel}]"))
