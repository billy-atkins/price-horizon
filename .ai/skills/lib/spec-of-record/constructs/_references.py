"""References for constructs."""

import modeling
from . import _definitions as constructs_definitions
import re
import reading


# ---------------------------------------------------------------- a Name column, present where it is referred to

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
def held_in_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A Held In, a list, gives an item for each table its construct's form
    gives, in that order, each a fact's name, a colon and the citation of the Facts record declaring it, whose Type
    is a list of a context whose entries are named as that table's columns; an Extends cites a construct of the
    same kind. `citation` and `resolve` are the reference check's own."""
    records, kinds = {}, {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        for lineage, span in secs.items():
            if lineage.rsplit(" § ", 1)[-1] == modeling.FACTS_SECTION:
                for _, name, d in modeling.fact_records(live, {lineage: span}):
                    records[(r, lineage, name)] = d.get("Type", "")
        for _, name, _, _, lineage in constructs_definitions.placed_declarations(live, secs):
            kinds[(r, lineage)] = name
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in modeling.declarations(strip_fences(body), sections(body)):
            values = dict((k, v) for _, k, v in fields)
            held, ext = values.get("Held In"), values.get("Extends")
            if held not in (None, "none") and "Configured Construct" in modeling.DEFINITIONS.get(name, (None, (), ()))[2]:
                items = [i.strip() for i in held.split("\n") if i.strip()]
                if name in modeling.FORMS and len(items) != len(modeling.FORMS[name]):
                    found.append((modeling.CONFIGURED, r, line, f"a Held In giving {len(items)} items for a construct of {len(modeling.FORMS[name])} tables"))
                for item, table in zip(items, tables):
                    mm, cites = modeling.READS_ITEM.fullmatch(item), citation.findall(item)
                    named = re.search(r'\[Name: ([^\]]+)\]', item)
                    if not mm or len(cites) != 1 or not named or named.group(1).strip() != mm.group(1).strip():
                        found.append((modeling.CONFIGURED, r, line, f"a Held In item that is not a fact's name, a colon and the citation of its Facts record: {item}"))
                        continue
                    path, section = resolve(cites[0], r)
                    typ = records.get((path, section, mm.group(1).strip()))
                    if typ is None:
                        found.append((modeling.CONFIGURED, r, line, f"a Held In item citing no Facts record: {item}"))
                        continue
                    m = re.fullmatch(r'list<context<(.*)>>', typ.strip())
                    if not m:
                        found.append((modeling.CONFIGURED, r, line, f"a Held In fact whose Type is no list of a context: {mm.group(1).strip()}"))
                        continue
                    entries = [e.split(":")[0].strip() for e in _split_entries(m.group(1))]
                    if entries != table["header"]:
                        found.append((modeling.CONFIGURED, r, line, f"a Held In fact whose context's entries are not the table's columns: {entries} against {table['header']}"))
            if ext not in (None, "none"):
                cites = citation.findall(ext)
                if len(cites) != 1 or "[" in cites[0] or citation.sub("", ext).strip():
                    found.append((modeling.DECLARED_RULE, r, line, f"an Extends that is not one citation of a construct's section: {ext}"))
                    continue
                kind = kinds.get(resolve(cites[0], r))
                if kind is None:
                    found.append((modeling.DECLARED_RULE, r, line, f"an Extends citing no construct: {ext}"))
                elif kind != name:
                    found.append((modeling.DECLARED_RULE, r, line, f"an Extends citing {modeling.a(kind)}, not {modeling.a(name)}: {ext}"))


def _split_entries(text):
    """A context type's entries, split on the commas at its top level."""
    out, depth, cur = [], 0, ""
    for ch in text:
        if ch in "<([{":
            depth += 1
        elif ch in ">)]}":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
def name_column_findings(text_of, cited, found, sections, strip_fences):
    """A table opens with a Name column exactly where a part
    of it is referred to from outside its construct's section. `cited` holds the (path, lineage) pairs a
    part's reference by Name resolved to."""
    for r, body in text_of.items():
        live = strip_fences(body)
        for line, name, fields, tables, lineage in modeling.declarations(live, sections(body)):
            named = any(t["header"][:1] == ["Name"] for t in tables)
            if named and (r, lineage) not in cited:
                found.append((modeling.PART_IDENTIFIER, r, line, f"a Name column no reference from outside its section names a part by: § {lineage}"))

# ---------------------------------------------------------------- candidates for the reading audit

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs
# a construct's tables known by their leading columns, so one written in an earlier form is found too
LEADS = (("State", "Description"), ("From", "To"), ("Task", "Work"), ("Step", "Action"), ("Constraint", "Applies To"))


def _choice_against_a_fact(transitions):
    """Whether an exclusive choice's guard compares a fact with another or is in another of FEEL's forms, which the
    script sets aside."""
    off = 1 if transitions["header"][:1] == ["Name"] else 0
    return any(modeling.symbolic(c) for rows in modeling.choice_groups(transitions, off).values() if len(rows) > 1
               for _, text in rows for c in (modeling.guard(text) or {}).values())


def _against_a_fact(fields, table):
    """Whether a Decision Table holds a cell testing against a fact, or in another of FEEL's forms, which the script
    sets aside."""
    header = table["header"]
    values = dict((k, v) for _, k, v in fields)
    conds = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
    idx = [header.index(c) for c in conds if c in header]
    return any(modeling.symbolic(modeling.feel(row[k])) for _, row in table["rows"] for k in idx)


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
def _kinds_named_only_here(fields, table, facts):
    """Each condition whose values are words named only in its table, in its Input Values item or, with none, in its
    cells alone: no question, no fact a Facts record declares, no closed set cited, no number, date or range. Whether
    its values hold every kind of case no check can tell, however the table's completeness is settled."""
    header = table["header"]
    values = dict((k, v) for _, k, v in fields)
    conds = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
    given = values.get("Input Values", "")
    items = {k.strip(): v for k, _, v in (item.lstrip("- ").partition(":") for item in given.split("\n")) if v}
    named = modeling.named(given)
    out = []
    for h in conds:
        if h.endswith("?") or h in facts or h not in header:
            continue
        if h in items:
            if modeling.CITATION.search(items[h]):
                continue
            tests = (named.get(h) or (False, []))[1]
        else:
            k = header.index(h)
            tests = [t for _, row in table["rows"] if len(row) > k for t in modeling.feel(row[k])[1] if t != ("any",)]
        if tests and all(t[0] == "is" and t[-1] == "word" for t in tests):
            out.append(h)
    return out


def _settled(fields, table, facts=None):
    """Whether a Decision Table's coverage is decided or settled: its values for every condition, an Input
    Values item, a question's true and false or a Facts record's Values, a Default Output, a hit policy taking every row
    a case matches, a row testing no condition, or, with one condition, a not(…) row whose excluded values the other
    rows match."""
    header = table["header"]
    off = 1 if header[:1] == ["Name"] else 0
    values = dict((k, v) for _, k, v in fields)
    if "Conditions" not in values:
        return True  # its missing Conditions field is reported, and there is nothing to read
    conds = [c.strip() for c in values["Conditions"].split(",")]
    if any(c not in header for c in conds):
        return False
    # a condition's values decide coverage, and a Default Output or a hit policy taking every row settles it
    domains = modeling.domains_of(header, [header.index(c) for c in conds], values, facts or {})
    if modeling.has_default(values) or modeling.multi_hit(values.get("Hit Policy", "Unique")) or all(c in domains for c in conds):
        return True
    idx = [header.index(c) for c in conds]
    rows = [[modeling.feel(row[k]) for k in idx] for _, row in table["rows"]]
    if any(all(c == (False, [("any",)]) for c in row) for row in rows):
        return True
    # with one condition and a not(…) row, every value the cells name, and one none names, is matched
    if len(idx) == 1 and any(row[0][0] for row in rows):
        return all(any(modeling.matches(row[0], x) for row in rows) for x in modeling.points(*[row[0] for row in rows]))
    return False
COLUMN_SECTIONS = {name: f"Constructs § {name}" for name in [*modeling.FORMS, "Construct", "Record Form", "Tabular Construct"]}


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
def column_table_findings(text, sections):
    """Each tabular construct's Column | Holds tables, in its own section's text, against this script's copy of its
    columns, the form, the optional columns and a Name column where it may open one, each column's header in backticks,
    a kind's row named in words read as no column; a table of fields' columns, Construct's, and the one more a record
    type's table of record fields takes, the Record Form's; and the Why column the Tabular Construct declares, closing a
    table of every construct extending it. -> [(rule, line, message)]"""
    lines, out = text.split("\n"), []
    stands = reading.lines(text)  # where each line stands, the one reading's
    for name, lineage in COLUMN_SECTIONS.items():
        rule = modeling.TABULAR if name in modeling.FORMS else f"{modeling.RULE} § {name}"
        if lineage not in sections:
            out.append((rule, 0, f"no section {lineage}"))
            continue
        start, tables = sections[lineage][0], []
        for i in range(start + 1, len(lines)):
            l = lines[i]
            if stands[i].fenced:
                continue
            elif stands[i].kind == reading.HEADING:
                break
            elif modeling.cells(l) == ["Column", "Holds"] and not lines[i - 1].startswith("|"):
                tables.append((i + 1, modeling.column_rows(lines, i)))
        if name == "Construct":
            want = [modeling.SECTION_FIELDS]
        elif name == "Record Form":
            want = [[col for col in modeling.RECORD_FIELDS if col not in modeling.SECTION_FIELDS]]
        elif name == "Tabular Construct":
            want = [[modeling.WHY_COLUMN]]  # the column it declares, every tabular construct holding it from its base
        else:
            want = [(["Name"] if k in modeling.NAMEABLE.get(name, set()) else []) + (form or []) + modeling.OPTIONAL_COLUMNS.get((name, k), [])
                    for k, form in enumerate(modeling.FORMS[name])]
            # a State Machine's Trigger Classes table, held as its Transitions table's, has its columns too
            if name == "State Machine":
                want.append(modeling.CLASS_COLUMNS)
        if len(tables) != len(want):
            out.append((rule, sections[lineage][0] + 1, f"{modeling.a(name)} defined with {len(tables)} Column | Holds tables, where the script's copy gives {len(want)}"))
            continue
        for (line, got), cols in zip(tables, want):
            if got != cols:
                out.append((rule, line, f"{modeling.a(name)} Column | Holds table giving {got}, where the script's copy gives {cols}"))
    return out
