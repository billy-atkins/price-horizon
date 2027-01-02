"""Definitions for constructs."""

import construct_rules
import modeling
from . import _dag as constructs_dag
import re
import reading


def placed_declarations(body, sections):
    """declarations, for a caller keeping each construct by its section: one nested beneath a field, which is the
    field's own and no citation of the section names, is given a place of its own."""
    lines = body.split("\n")
    return [(line, name, fields, tables, lineage if modeling.margin_field(lines[line - 1]) else f"{lineage} § line {line}")
            for line, name, fields, tables, lineage in modeling.declarations(body, sections)]


# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def nested_places(text_of, sections, strip_fences):
    """Each construct nested beneath a field, by the place placed_declarations gives it -> {(path, place): (its section,
    its line, the (key, value) pairs of the record holding it, none where no record does)}."""
    import record_types
    out = {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        homes = {line: lineage for line, _, _, _, lineage in modeling.declarations(live, secs)}
        for line, _, _, _, place in placed_declarations(live, secs):
            home = homes[line]
            if place == home:
                continue
            records = record_types.parse_records(live, home)[0] if home in secs else []
            above = [rec for rec in records if rec[0][2] < line]
            pairs = {(k, v) for k, v, _ in above[-1] if isinstance(v, str)} if above else set()
            out[(r, place)] = (home, line, pairs)
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct § Part Identifier
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § References and Names
def construct_findings(r, body, found, sections):
    """Each declared construct checked for what its form lets a script decide. `body` is the file's live text, its fences stripped."""
    beneath = []
    decls = modeling.declarations(body, sections, beneath)
    for ln, msg in beneath:
        found.append((modeling.DECLARING, r, ln + 1, msg))
    records = modeling.fact_records(body, sections)
    facts, table_facts = modeling.facts_of(records), modeling.checked_facts(records)
    for ln, msg in modeling.fact_record_findings(records):
        found.append((f"{modeling.DECLARING} § Fact", r, ln, msg))
    lines = body.split(chr(10))
    for line, name, fields, tables, lineage in decls:
        construct_rules.paragraphs(r, lines, line, fields, found)
    # a field a construct sets, outside the block a Construct field opens; but a Reference Key a construct's definition
    # declares, or a Table Name, a Reference Key or a Required opening a Basic Table, the others between it and the table
    owned = {ln for _, _, fields, _, _ in decls for ln, _, _ in fields}
    own_keys = {k for keys in modeling.OWN_FIELDS.values() for k in keys}
    definitions = [(h, end) for lin, (h, end) in sections.items() if r == modeling.HOME
                   and reading.titles(lin)[0] == "Constructs" and reading.depth(lin) == 1 and reading.titles(lin)[1] in modeling.DEFINITIONS]
    for i, l in enumerate(lines, 1):
        f = modeling.margin_field(l)
        in_definition = any(h < i - 1 < end for h, end in definitions)
        # a record type's declaration gives a Modifier of its own, read with its block's fields
        if f and f["key"] in modeling.DEFINITION_FIELDS and not in_definition and not (f["key"] == "Modifier" and i in owned):
            found.append((modeling.DEFINING, r, i, f"a {f['key']} field outside a construct's definition"))
            continue
        if f and f["key"] in ("Extends",) + modeling.DEFINITION_FIELDS and in_definition:
            continue
        if f and f["key"] in modeling.TABLE_OPENERS:
            after = [n for n in lines[i:] if n.strip()]
            while after and modeling.margin_field(after[0]) and modeling.margin_field(after[0])["key"] in modeling.TABLE_OPENERS:
                after = after[1:]
            if (after and after[0].startswith("|")) or (in_definition and f["key"] == "Reference Key"):
                continue
        if f and f["key"] in own_keys and i not in owned:
            found.append((modeling.DECLARING, r, i, f"a {f['key']} field outside a construct's block"))
    seen = {}
    for line, name, fields, tables, lineage in decls:
        # a Construct field cites its definition, locally qualified; a bare name is read so in the application specs
        # alone, until they are migrated
        opening = modeling.FIELD.match(lines[line - 1])
        _, path = modeling.construct_named(opening["value"] or "")
        if path == "" and not construct_rules.in_application_specs(r) or path is None and r != modeling.HOME or path not in ("", None, modeling.HOME):
            found.append((modeling.REFERENCES, r, line, f"a Construct field that is no citation of its construct's definition, locally qualified: {name}"))
        if modeling.DEFINITIONS.get(name, (None,))[0]:
            what = "an interface" if modeling.DEFINITIONS[name][0] == "Interface" else "an abstract definition"
            found.append((modeling.MODIFIERS, r, line, f"a Construct field naming {what}, which no instance declares: {name}"))
            continue
        if name not in modeling.NAMES:
            found.append((modeling.DECLARING, r, line, f"a Construct field naming no construct: {name}"))
            continue
        # a construct nested beneath a field is the field's own, none of its section's, and the field's text introduces it
        nested = bool(opening["indent"])
        if lineage in seen and not nested:
            found.append((modeling.DECLARING, r, line, f"a second construct in one section: § {lineage}"))
        if not nested:
            seen[lineage] = line
        # a declared construct: its section opens with prose describing it, before its Construct field
        h = sections[lineage][0] if lineage in sections else -1
        if not nested and not any(l.strip() and reading.starts(l) is None and not modeling.FIELD.match(l) for l in lines[h + 1:line - 1]):
            found.append((modeling.DECLARED_RULE, r, line, f"{modeling.a(name)} whose section opens with no description before its Construct field"))
        construct_rules.fields(r, line, name, fields, found)
        # a State Machine: each of its tables opens with the Table Name its definition gives it
        if name == "State Machine" and [t.get("name") for t in tables[:2]] != ["States", "Transitions"]:
            found.append((f"{modeling.RULE} § State Machine", r, line,
                          f"a State Machine's tables named {[t.get('name') for t in tables[:2]]}, not their Table Names, States and Transitions"))
        # a Record Form: a type extending another may leave out its table of record fields, and so hold none
        if not tables and not (name == "Record Form" and construct_rules.extends(fields)):
            found.append((modeling.DECLARING, r, line, f"{modeling.a(name)} declared with no table"))
            continue
        if name == "Record Form":
            construct_rules.record_type(r, line, fields, tables, found)
            continue
        forms = modeling.FORMS[name]
        if len(tables) != len(forms):
            found.append((modeling.DECLARING, r, line, f"{modeling.a(name)} with {len(tables)} tables where its form gives {len(forms)}"))
            continue
        ok = True
        # a Decision Table's annotations may be left empty, describing no row
        notes = [c.strip() for _, k, v in fields if k == "Annotations" for c in v.split(",")]
        for k, (table, form) in enumerate(zip(tables, forms)):
            header, extra = table["header"], modeling.OPTIONAL_COLUMNS.get((name, k), [])
            if table["written"] != header and not construct_rules.in_application_specs(r):
                found.append((modeling.TABULAR, r, table["line"], f"{modeling.a(name)} table headed {table['written']}, not {form}"
                              + (f" and then any of {extra}, in order" if extra else "")))
            named = header[:1] == ["Name"] and k in modeling.NAMEABLE.get(name, set())
            cols = header[1:] if named else header
            # a configured instance's Why column passes here too: held_in_findings reports any column its data's
            # context does not hold
            why = name != "Decision Table" and cols[-1:] == [modeling.WHY_COLUMN]
            cols = cols[:-1] if why else cols
            # a Decision Table's annotation headed Why is the column the Tabular Construct has close a table
            if name == "Decision Table" and modeling.WHY_COLUMN in notes and header[-1:] != [modeling.WHY_COLUMN]:
                found.append((modeling.TABULAR, r, table["line"], "a Decision Table's Why annotation that does not close its table"))
            if form is not None and cols not in [form + [x for i, x in enumerate(extra) if n >> i & 1] for n in range(2 ** len(extra))]:
                found.append((modeling.TABULAR, r, table["line"], modeling.block_refusal(f"{modeling.a(name)}'s table", cols, form + extra, form,
                                                                       noun="column", owner="its form")))
                ok = False
            formed = form is not None and cols[:len(form)] == form
            for ln, row in table["rows"]:
                ident = [row[0]] if named or (name == "State Machine" and k == 0) or name == "DAG" else []
                for v in ident:
                    if reading.VALUE_FAULT.search(v):
                        found.append((modeling.KEYED, r, ln, f"a part's identifier holding a section sign, a semicolon or a bracket: {v}"))
            if named:
                names = [row[1][0] for row in table["rows"]]
                if any(not n for n in names) or len(set(names)) != len(names):
                    found.append((modeling.PART_IDENTIFIER, r, table["line"], "a Name column with a row unnamed, or two rows sharing a Name"))
            elif "Name" in header:
                found.append((modeling.PART_IDENTIFIER, r, table["line"], "a column headed Name that does not open a table it may open"))
            for ln, row in table["rows"]:
                empty = [header[c] for c, v in enumerate(row) if not v and c < len(header) and header[c] not in notes
                         and not (why and c == len(header) - 1)]
                if empty:
                    found.append((modeling.TABULAR, r, ln, f"a cell holding no value: {empty}"))
                for c, v in enumerate(row[:len(header)]):
                    if formed and (v == "none" and (name, header[c]) not in modeling.NONE_COLUMNS or v == "-"):
                        found.append((modeling.TABULAR, r, ln, f"a cell holding {v} where its form does not give it: {header[c]}"))
                if len(row) != len(header):
                    found.append((modeling.TABULAR, r, ln, f"a row of {len(row)} cells under a header of {len(header)}"))
                    ok = False
        if not ok:
            continue
        if name in ("Algorithm", "Constraint"):
            # its whole check runs across files, in algorithm_findings or constraint_findings
            continue
        # each per-file check takes its file's facts, read where its cells hold FEEL
        # a construct extending another holds a part of one: its tables are checked for their form alone
        if construct_rules.extends(fields):
            continue
        # a DAG's guards and timeouts also read the facts its Reads cites, typed by their records
        read = modeling.construct_reads(r, dict((k, v) for _, k, v in fields))[0] if name == "DAG" else {}
        own = modeling.with_reads(facts, {n: d for n, d in read.items() if d})
        {"State Machine": modeling.machine, "Decision Table": modeling.decision_table,
         "DAG": constructs_dag._dag}[name](r, line, name, fields, tables, found, table_facts if name == "Decision Table" else own)
