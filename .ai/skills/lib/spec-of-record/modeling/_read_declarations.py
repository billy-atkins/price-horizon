"""Read declarations for constructs."""

from . import _record_fields as modeling_record_fields
from . import _records as modeling_records
from . import _classes_table as constructs_classes_table
from . import _fields as constructs_fields
from . import _forms as constructs_forms
import reading


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def _read_declarations(body, sections, problems):
    body_lines = body.split("\n")
    secs = sorted(sections.items(), key=lambda x: x[1][0])
    out = []
    for i, line in enumerate(body_lines):
        m = constructs_fields.FIELD.match(line)
        if not m or m["marker"] or m["key"] != "Construct":
            continue
        lines, at = body_lines, len(m["indent"].expandtabs(4))
        if at:
            # a construct nested beneath a field's text, after one blank line, read as its block stands dedented to the margin, to its first line indented less
            if i == 0 or body_lines[i - 1].strip():
                continue
            stop = next((n for n in range(i, len(body_lines)) if body_lines[n].strip() and modeling_record_fields._indent(body_lines[n]) < at), len(body_lines))
            lines = body_lines[:i] + [l[at:] for l in body_lines[i:stop]] + body_lines[stop:]
        name = constructs_forms.construct_named(m["value"] or "")[0]
        owner = [lin for lin, (h, end) in secs if h < i < end]
        lineage = owner[-1] if owner else ""
        fields, tables, named, j = [], [], None, i
        while j < len(lines):
            # the block's fields, a Table Name among them, read to the next table or the block's end
            read, j = modeling_record_fields.read_block(lines, j, 0, len(lines))
            for f in read:
                value = modeling_records.value_of(f)
                if f["line"] == i:
                    continue  # the Construct field itself
                if f["key"] == "Table Name":
                    # a tabular construct: a table's name opens it, before its first table or between its tables
                    named = value.strip()
                elif not tables and named is None:
                    fields.append((f["line"] + 1, f["key"], value.strip()))
                elif problems is not None:
                    problems.append((f["line"], f"a {f['key']} field standing beneath a Table Name, where only a Table Name opens a table"))
            k = j
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or not lines[k].startswith("|"):
                break
            table = {"header": constructs_fields._keyed(constructs_fields._cells(lines[k]), name), "written": constructs_fields._cells(lines[k]), "rows": [], "line": k + 1, "name": named}
            named = None
            tables.append(table)
            k += 1
            while k < len(lines) and lines[k].startswith("|"):
                if not constructs_fields._rule_row(lines[k]):
                    table["rows"].append((k + 1, constructs_fields._cells(lines[k])))
                k += 1
            j = k
            # the block ends with the last table its form gives; a table beside it is no part of it
            if name in constructs_fields.FORMS and len(tables) == len(constructs_fields.FORMS[name]):
                break
            # a record type's block ends with its table of record fields
            if name == "Record Form" and tables[-1]["header"] == constructs_fields.RECORD_FIELDS:
                break
            k = j
            while k < len(lines) and not lines[k].strip():
                k += 1
            if k >= len(lines) or not (constructs_fields._margin_field(lines[k]) and constructs_fields._margin_field(lines[k])["key"] == "Table Name"):
                break
            j = k
        # a State Machine: a machine's Trigger Classes table, wherever its section holds one after its
        # Transitions table, held as that table's, so the machine's tables stay the two its form gives
        if name == "State Machine" and len(tables) == 2:
            stop = next((end for lin, (h, end) in secs if lin == lineage), len(lines))
            classes = constructs_classes_table._classes_table(lines, j, stop)
            if classes:
                tables[1]["classes"] = classes
        out.append((i + 1, name, fields, tables, lineage))
    return out


def paths(name, fields, tables):
    """-> the paths a Decision Table or a State Machine allows, each named by its cells separated by commas: a Decision
    Table's rows by their condition cells, which tell its rows apart, and the rows of a State Machine's Transitions
    table by all their cells; none for another construct. `fields` and `tables` are a declaration's, as declarations
    gives them."""
    if name == "Decision Table" and tables:
        conds = [c.strip() for _, key, value in fields if key == "Conditions" for c in value.split(",") if c.strip()]
        at = [i for i, h in enumerate(tables[0]["written"]) if h in conds] or range(len(tables[0]["written"]))
        return [", ".join(cells[i] for i in at if i < len(cells)) for _, cells in tables[0]["rows"]]
    if name == "State Machine" and len(tables) > 1:
        return [", ".join(cells) for _, cells in tables[1]["rows"]]
    return []


# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def cited_records_constructs(cite, place, nested):
    """-> the place of each construct nested beneath the record a reference names, `place` the file and the section it
    resolves to and `nested` as nested_places gives it; none where it names no such record."""
    written = reading.parse_citation(cite.strip("`"))
    part = written.part if written else ()
    return {k for k, (home, _, pairs) in nested.items()
            if part and (k[0], home) == place and all((names[-1], v) in pairs for names, v in part)}

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# what a step or a transition runs
RUN_KINDS = ("Algorithm", "Decision Table")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# what does a task's work
WORK_KINDS = (*RUN_KINDS, "DAG")


# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def named_whole(cite, r, kinds, decls, nested, resolve):
    """-> the place a reference in the file `r` names whole: the section it refers to, or the construct nested beneath the
    record it refers to, one of `kinds` before another; None where it names another part, which runs nothing."""
    place = resolve(cite.strip("`"), r)
    if "[" not in cite:
        return place
    held = sorted(cited_records_constructs(cite, place, nested), key=lambda k: (decls[k][1] not in kinds, nested[k][1]))
    return held[0] if held else None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
def runs_when_findings(key, line, value, runners, decls, nested, citation, resolve, unread=()):
    """A Runs When names each construct that runs its construct, `runners`, whole, and no other, one nested beneath a
    record's field referred to by its record -> [(line, message)]. A reference naming no construct is the reference
    check's to report, and one an unread table may run is not reported, its own table's finding standing."""
    cited, parts = set(), []
    for c in citation.findall(value):
        place = resolve(c, key[0])
        held = cited_records_constructs(c, place, nested) if "[" in c else set()
        if "[" in c and not held and place in runners:
            parts.append(c)
        cited |= (held & runners or held) or {place}

    def shown(k):
        return f"{nested[k][0]}, line {nested[k][1]}" if k in nested else k[1]

    return ([(line, f"a Runs When referring to a part of a construct, which does not run it: {c}") for c in parts] +
            [(line, f"a Runs When referring to a construct that does not run it: § {shown(k)}")
             for k in sorted(k for k in cited - runners if k in decls and k not in unread)] +
            [(line, f"a Runs When leaving out a construct that runs it: {k[0]} § {shown(k)}")
             for k in sorted(runners - cited)])
