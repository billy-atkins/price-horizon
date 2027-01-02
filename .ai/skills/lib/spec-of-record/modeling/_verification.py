"""Verification for constructs."""

from . import _record_declarations as modeling_record_declarations
from . import _record_fields as modeling_record_fields
from . import _records as modeling_records
from . import _declarations as constructs_declarations
from . import _fields as constructs_fields
from . import _list_of_citation as constructs_list_of_citation
import contextlib
import re
import reading


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Inheritance
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
def definition_findings(text, sections):
    """Each construct's definition, its Modifier, Extends and Implements read from its own
    section, against DEFINITIONS, this script's copy of them; each Extends citing a definition before it, one alone but an
    interface's, an interface extending interfaces and no other definition an interface, every definition but Construct and
    an interface giving one; each Implements citing an interface before it; no definition giving a field or a column a
    definition it extends gives, an interface's members among them; each member a definition sets or bounds one of an interface it implements, its bases'
    and the interfaces they extend among them, and set by no definition it extends; and every concrete definition
    implementing an interface giving each member Specified By Definition, and none giving one Specified By Instance; every
    interface after Construct. -> [(rule, line, message)]"""
    lines, out, defs, order = text.split("\n"), [], {}, {}
    stands = reading.lines(text)  # where each line stands, the one reading's

    def cited_definition(value):
        c = reading.spanned(value)
        return c.lineage[1] if c and not c.file and not c.part and len(c.lineage) == 2 and c.lineage[0] == "Constructs" else None
    members = {m for ms in constructs_declarations.MEMBERS.values() for m in ms}
    for lineage, (h, end) in sorted(sections.items(), key=lambda x: x[1][0]):
        parts = reading.titles(lineage)
        if len(parts) != 2 or parts[0] != "Constructs":
            continue
        order[parts[1]] = h
        d = {"line": h + 1, "Modifier": None, "Extends": [], "Implements": [], "sets": set(), "lists": set(), "columns": set()}
        key, table = None, None
        for k in range(h + 1, end):
            l = lines[k]
            if stands[k].kind == reading.HEADING:
                break
            if stands[k].fenced:
                continue
            f = constructs_fields._margin_field(l)
            if f:
                key = f["key"]
                value = (f["value"] or "").strip()
                if key == "Modifier":
                    d["Modifier"] = value
                elif key in ("Extends", "Implements"):
                    # the field's value, or the list beneath its key, read through the one reader of a block of fields
                    read, _ = modeling_record_fields.read_block(lines, k, 0, end)
                    held = modeling_records.value_of(read[0]) if read else value
                    d[key] += [v.strip() for v in str(held).split("\n") if v.strip()]
                elif key in members:
                    d["sets"].add(key)
                continue
            if key in ("Extends", "Implements") and l.lstrip().startswith("- "):
                continue
            if l.strip():
                key = None
            if l.startswith(("| Field | Required |", "| Field | Specified By |")):
                table = "lists"
            elif l.startswith("| Column | Holds |"):
                table = "columns"
            elif table and l.startswith("|") and not l.startswith("|---"):
                cell = constructs_fields._cells(l)[0]
                if table == "lists":
                    d["lists"].add(cell)
                elif cell.startswith("`") and cell.endswith("`"):
                    d["columns"].add(cell[1:-1])
            elif not l.startswith("|"):
                table = None
        if d["Modifier"] or d["Extends"] or d["Implements"] or parts[1] in constructs_declarations.DEFINITIONS:
            for field in ("Extends", "Implements"):
                named = []
                for c in d[field]:
                    m = cited_definition(c)
                    if not m or "Constructs § " + m not in sections:
                        out.append((constructs_declarations.INHERITANCE if field == "Extends" else constructs_declarations.INTERFACES, d["line"], f"an {field} citing no definition: {c}"))
                    else:
                        named.append(m)
                d[field] = named
            defs[parts[1]] = d
    for name, d in defs.items():
        copy = constructs_declarations.DEFINITIONS.get(name)
        read = (d["Modifier"], tuple(d["Extends"]), tuple(d["Implements"]))
        if copy != read:
            out.append((constructs_declarations.DEFINING, d["line"], f"the definition of § Constructs § {name} reads {read}, the script's copy {copy}"))
        if d["Modifier"] not in (None, "Abstract", "Interface"):
            out.append((constructs_declarations.MODIFIERS, d["line"], f"a Modifier neither Abstract nor Interface: {d['Modifier']}"))
        interface = d["Modifier"] == "Interface"
        if len(d["Extends"]) > 1 and not interface:
            out.append((constructs_declarations.INHERITANCE, d["line"], f"a definition extending more than one: {name}"))
        if not d["Extends"] and not interface and name != "Construct":
            out.append((constructs_declarations.INHERITANCE, d["line"], f"a definition but Construct and an interface extending none: {name}"))
        for base in d["Extends"]:
            if order.get(base, -1) > order[name]:
                out.append((constructs_declarations.INHERITANCE, d["line"], f"a definition extending one whose section comes after its own: {base}"))
            if (defs.get(base, {}).get("Modifier") == "Interface") != interface:
                out.append((constructs_declarations.INTERFACES, d["line"], f"{'an interface extending what is no interface' if interface else 'a definition extending an interface'}: {base}"))
        for i in d["Implements"]:
            if defs.get(i, {}).get("Modifier") != "Interface":
                out.append((constructs_declarations.INTERFACES, d["line"], f"an Implements citing what is no interface: {i}"))
            elif order.get(i, -1) > order[name]:
                out.append((constructs_declarations.INTERFACES, d["line"], f"an Implements citing an interface whose section comes after its own: {i}"))
        if interface and order[name] < order.get("Construct", -1):
            out.append((constructs_declarations.INTERFACES, d["line"], f"an interface whose section comes before § Constructs § Construct's: {name}"))

    def chain_of(name):
        """The definitions `name` extends, its base first, stopping where a chain comes round."""
        chain, seen, at = [], {name}, name
        while defs.get(at, {}).get("Extends"):
            at = defs[at]["Extends"][0]
            if at in seen:
                break
            seen.add(at)
            chain.append(at)
        return chain

    def interfaces_of(names):
        """The interfaces `names` cite, with every interface each extends."""
        todo, got = list(names), set()
        while todo:
            i = todo.pop()
            if i not in got:
                got.add(i)
                todo += defs.get(i, {}).get("Extends", [])
        return got

    for name, d in defs.items():
        if d["Modifier"] == "Interface":
            for base in sorted(interfaces_of(d["Extends"]) - {name}):
                for x in sorted(d["lists"] & defs.get(base, {}).get("lists", set())):
                    out.append((constructs_declarations.INHERITANCE, d["line"], f"a field § Constructs § {base} gives, given again by {name}: {x}"))
            continue
        chain = chain_of(name)
        implemented = interfaces_of([i for n in [name, *chain] for i in defs.get(n, {}).get("Implements", [])])
        asked = {m for i in implemented for m in constructs_declarations.MEMBERS.get(i, ())}
        # who gives each member: one Specified By Definition given by every concrete implementer, its bases' giving counting,
        # and one Specified By Instance given by no definition
        given = d["sets"] | {m for b in chain for m in defs.get(b, {}).get("sets", ())}
        for i in sorted(implemented):
            for m, who in constructs_declarations.SPECIFIED.get(i, {}).items():
                if who == "Definition" and d["Modifier"] is None and m not in given:
                    out.append((constructs_declarations.INTERFACES, d["line"], f"a member of {i} Specified By Definition {name} does not set: {m}"))
                if who == "Instance" and m in d["sets"] and m not in constructs_declarations.OWN_DEFINITION_FIELDS:
                    out.append((constructs_declarations.INTERFACES, d["line"], f"a member of {i} Specified By Instance {name} sets: {m}"))
        for m in sorted((d["sets"] | d["lists"]) & members - asked):
            out.append((constructs_declarations.INTERFACES, d["line"], f"a definition setting or bounding {m}, a member of no interface it implements: {name}"))
        for base in chain:
            for kind, what in (("lists", "field"), ("columns", "column")):
                for x in sorted(d[kind] & defs.get(base, {}).get(kind, set())):
                    out.append((constructs_declarations.INHERITANCE, d["line"], f"a {what} § Constructs § {base} gives, given again by {name}: {x}"))
        for m in sorted(d["sets"]):
            if any(m in defs.get(b, {}).get("sets", ()) for b in chain):
                out.append((constructs_declarations.INTERFACES, d["line"], f"a member set again where a definition it extends sets it: {m}"))
    return out


# @canon-spec: specs/methodology/diagrams.md § Diagrams
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
def field_table_findings(text, sections, path=constructs_declarations.HOME):
    """FIELD_TABLES, this script's copy of each table of the fields a construct or a diagram declares, for each
    table the canon's file at `path` holds, against that table in `text`, the file as it stands, whose sections are
    `sections`: each row's Field, Required, Default Value and Values, in its order, an interface's members' Specified
    By, and each Values cell in one of the forms the Construct definition gives it. -> [(rule, line, message)]."""
    lines, found = text.split("\n"), []
    for title, copy in constructs_declarations.FIELD_TABLES.items():
        if constructs_declarations.table_home(title) != path:
            continue
        # "#2" names a section's second table of fields
        section, _, nth = title.partition(" #")
        start, end = sections.get(section, (0, 0))
        own = lines[start:end]
        heads = _field_table_heads(own)
        h = heads[int(nth or 1) - 1] if len(heads) >= int(nth or 1) else None
        if h is None:
            found.append((constructs_declarations.table_rule(title), start + 1, f"no table of the fields § {title} defines"))
            continue
        members = own[h].startswith("| Field | Specified By |")
        read, who = _field_rows(own, h)
        rows = [(start + i + 1, row) for i, row in read]
        found += [(constructs_declarations.table_rule(title), ln, f"the fields table's row {row} differs from the script's copy {c}")
                  for (ln, row), c in zip(rows, copy) if row != c]
        if members and tuple(who) != constructs_declarations.SPECIFIED_BY.get(title):
            found.append((constructs_declarations.INTERFACES, start + h + 1, f"the members of § {title} Specified By {tuple(who)}, the script's copy {constructs_declarations.SPECIFIED_BY.get(title)}"))
        found += [(constructs_declarations.CONSTRUCT, ln, f"a Values cell in none of its forms: {row[3]}")
                  for ln, row in rows if len(row) > 3 and not constructs_list_of_citation.values_form(row[3])]
        if len(rows) != len(copy):
            found.append((constructs_declarations.table_rule(title), start + h + 1,
                          f"the fields table of § {title} holds {len(rows)} fields, the script's copy {len(copy)}"))
    return found


def _field_table_heads(lines):
    """-> the index of each line of `lines` heading a table of fields or of members, in order."""
    return [i for i, l in enumerate(lines) if l.startswith(("| Field | Required | Default Value | Values |",
                                                            "| Field | Specified By | Required | Default Value | Values |"))]


def _field_rows(lines, h):
    """-> ([(index, (Field, Required, Default Value, Values))], [Specified By]) of the table of fields or of members
    `lines[h]` heads, each row as FIELD_TABLES holds one, a member's Specified By apart."""
    members = lines[h].startswith("| Field | Specified By |")
    rows, who = [], []
    for i in range(h + 2, len(lines)):
        if not lines[i].startswith("|"):
            break
        cells = constructs_fields._cells(lines[i])
        if members:
            who.append(cells[1])
            cells = cells[:1] + cells[2:]
        rows.append((i, tuple(cells[:4])))
    return rows, who


def _column_rows(lines, i):
    """-> the columns the Column | Holds table `lines[i]` heads gives, each header in backticks, a kind's row named in
    words read as no column."""
    rows = []
    for nxt in lines[i + 2:]:
        if not nxt.startswith("|"):
            break
        cell = constructs_fields._cells(nxt)[0]
        if cell.startswith("`") and cell.endswith("`"):
            rows.append(cell[1:-1])
    return rows


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def field_table_of(text):
    """The rows of the first table of fields a definition's text holds, each as (Field, Required, Default Value,
    Values), as FIELD_TABLES holds a definition's rows, read as field_table_findings reads a definition as the specs
    stand; () where it holds none."""
    lines = text.split("\n")
    heads = _field_table_heads(lines)
    return tuple(row for _, row in _field_rows(lines, heads[0])[0]) if heads else ()


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def column_tables_of(text):
    """The columns of each Column | Holds table a definition's text holds, in order, read as column_table_findings
    reads a definition's tables as the specs stand."""
    lines = text.split("\n")
    return [_column_rows(lines, i) for i, l in enumerate(lines)
            if l.startswith("|") and constructs_fields._cells(l) == ["Column", "Holds"] and not (i and lines[i - 1].startswith("|"))]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@contextlib.contextmanager
def drafted_copy(drafted, conventions=None):
    """The script's copy of the definitions as a design's Drafts leave them, restored on leaving.

    `drafted` maps each definition's key in FIELD_TABLES to its drafted fields and columns. The fields replace
    that definition's fields in FIELD_TABLES. The columns replace the corresponding form in FORMS, omitting
    the Name column where allowed and the columns in OPTIONAL_COLUMNS. The script then recomputes the derived
    constants, including FIELD_KEYS and FORM_FIELD_KEYS in modeling_record_declarations.

    `conventions` is {a role: (its word for yes, its word for no)}, read by every check through `answers`. A role it
    leaves out takes INSTALLED's words. With neither parameter given the copy stands as the script holds it."""

    previous = constructs_declarations._conventions
    if not drafted and not conventions and not previous:
        yield
        return
    tables, forms = dict(constructs_declarations.FIELD_TABLES), {k: list(v) for k, v in constructs_fields.FORMS.items()}
    keys, form_keys = dict(modeling_record_declarations.FIELD_KEYS), dict(modeling_record_declarations.FORM_FIELD_KEYS)
    try:
        constructs_declarations._conventions = conventions or {}
        for lineage, d in drafted.items():
            if d.get("fields"):
                constructs_declarations.FIELD_TABLES[lineage] = tuple(d["fields"])
            name = reading.leaf(lineage)
            for k, cols in enumerate(d.get("columns") or []):
                if name in constructs_fields.FORMS and k < len(constructs_fields.FORMS[name]) and constructs_fields.FORMS[name][k] is not None:
                    cols = cols[1:] if cols[:1] == ["Name"] and k in constructs_fields.NAMEABLE.get(name, set()) else cols
                    constructs_fields.FORMS[name][k] = [c for c in cols if c not in constructs_fields.OPTIONAL_COLUMNS.get((name, k), [])]
        constructs_declarations._derive()
        modeling_record_declarations.FORM_FIELD_KEYS.clear()
        modeling_record_declarations.FORM_FIELD_KEYS.update(modeling_record_declarations.form_field_keys())
        modeling_record_declarations.FIELD_KEYS.clear()
        modeling_record_declarations.FIELD_KEYS.update(modeling_record_declarations.FORM_FIELD_KEYS)
        yield
    finally:
        constructs_declarations._conventions = previous
        constructs_declarations.FIELD_TABLES.clear()
        constructs_declarations.FIELD_TABLES.update(tables)
        constructs_fields.FORMS.clear()
        constructs_fields.FORMS.update(forms)
        constructs_declarations._derive()
        modeling_record_declarations.FIELD_KEYS.clear()
        modeling_record_declarations.FIELD_KEYS.update(keys)
        modeling_record_declarations.FORM_FIELD_KEYS.clear()
        modeling_record_declarations.FORM_FIELD_KEYS.update(form_keys)
