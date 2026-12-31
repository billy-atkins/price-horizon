"""Records for constructs."""

import modeling
from . import _conventions as constructs_conventions


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def _record_type(r, line, fields, tables, found):
    """A record type's tables, a table of its section fields where it declares any, then
    its table of record fields, each row a field named once, its Default Value empty where it is required,
    its Values in one of its forms, its Unique true or false, and a Reference Key, its own or its base's, naming fields it
    gives and requires, a one-field key's field marked Unique, an extending type declaring none of its own; its table
    of record fields left out only by a type extending another, its records holding its base's fields alone."""
    rule = f"{modeling.RULE} § Record Form"
    heads = [t["header"] for t in tables]
    allowed = ([modeling.RECORD_FIELDS], [modeling.SECTION_FIELDS, modeling.RECORD_FIELDS]) + (([], [modeling.SECTION_FIELDS]) if extends(fields) else ())
    if heads not in allowed:
        # one table or two: each table at fault named by its columns; a table of section fields alone, or any other
        # count, by the tables the form gives
        if len(heads) == 2:
            forms = [("section fields", modeling.SECTION_FIELDS), ("record fields", modeling.RECORD_FIELDS)]
        elif len(heads) == 1 and heads[0] != modeling.SECTION_FIELDS:
            single = modeling.SECTION_FIELDS if extends(fields) and "Unique" not in heads[0] else modeling.RECORD_FIELDS
            forms = [("section fields" if single is modeling.SECTION_FIELDS else "record fields", single)]
        else:
            forms = []
        for head, (what, form) in zip(heads, forms):
            if head != form:
                found.append((rule, r, line, modeling.block_refusal(f"a record type's table of {what}", head, form, form,
                                                           noun="column", owner="its form")))
        if not forms and heads == [modeling.SECTION_FIELDS]:
            found.append((rule, r, line, "a record type with a table of its section fields alone, where its form gives "
                          "a table of its record fields after it"))
        elif not forms:
            found.append((rule, r, line, f"a record type with {len(heads)} tables, where its form gives a table of its "
                          f"record fields after any table of its section fields"))
        return
    for table in tables:
        header, seen = table["header"], set()
        for ln, row in table["rows"]:
            if len(row) != len(header):
                found.append((modeling.CONSTRUCT, r, ln, f"a row of {len(row)} cells under a header of {len(header)}"))
                continue
            cell = dict(zip(header, row))
            if not cell["Field"] or cell["Field"] in seen:
                found.append((rule, r, ln, f"a field unnamed, or named twice: {cell['Field']}"))
            seen.add(cell["Field"])
            if "Unique" in cell and cell["Unique"] not in modeling.answers("Record.Unique"):
                found.append((rule, r, ln, f"a Unique cell neither {' nor '.join(modeling.answers('Record.Unique'))}: {cell['Field']}"))
            if not constructs_conventions.valid_presence(cell["Required"]):
                found.append((rule, r, ln, constructs_conventions.presence_error(cell["Required"])))
            elif cell["Required"] != modeling.answers("Field.Required")[1] and cell["Default Value"]:
                found.append((rule, r, ln, f"a Default Value given for a required field: {cell['Field']}"))
            elif cell["Required"] == modeling.answers("Field.Required")[1] and not cell["Default Value"]:
                found.append((rule, r, ln, f"an empty Default Value for an optional field: {cell['Field']}"))
            elif (cell["Default Value"] and modeling.quoted_values(cell["Values"]) in (["true", "false"], ["false", "true"])
                  and cell["Default Value"] not in ("true", "false")):
                found.append((rule, r, ln, f"{cell['Field']} needs a bare true or false default: {cell['Default Value']}"))
            if not modeling.values_form(cell["Values"]):
                found.append((modeling.CONSTRUCT, r, ln, f"a Values cell in none of its forms: {cell['Values']}"))
            if not cell["Holds"]:
                found.append((modeling.CONSTRUCT, r, ln, f"a cell holding no value: ['Holds']"))
    # its Reference Key, of fields its own table gives and requires; a key reaching its base's is the declaring script's
    key = [k.strip() for k in dict((k, v) for _, k, v in fields).get("Reference Key", "").split(",") if k.strip()]
    rec = [row for t in tables if t["header"] == modeling.RECORD_FIELDS for _, row in t["rows"] if len(row) == len(modeling.RECORD_FIELDS)]
    own = {row[0]: row[2] for row in rec}
    unique = {row[0]: row[1] for row in rec}
    if key and extends(fields):
        found.append((rule, r, line, "a Reference Key on a type extending another, which takes its base's"))
    if len(key) == 1 and unique.get(key[0]) == modeling.answers("Record.Unique")[1]:
        found.append((rule, r, line, f"a one-field Reference Key whose field is not marked Unique: {key[0]}"))
    if not key and not extends(fields):
        found.append((rule, r, line, "a record type with no Reference Key"))
    for k in key:
        if k in own and own[k] != modeling.answers("Field.Required")[0] or k not in own and not extends(fields):
            found.append((rule, r, line, f"a Reference Key naming a field the type does not give or does not require: {k}"))


def extends(fields):
    """Whether a construct's fields declare an Extends: its tables then hold a part of a construct, which the checks
    of a whole one would report, so they are checked for their form alone."""
    values = fields if isinstance(fields, dict) else dict((k, v) for _, k, v in fields)
    return values.get("Extends", "none") != "none"


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Fields
def _paragraphs(r, lines, line, fields, found):
    """A field whose value is a list holds its key on a line of its own and its items beneath, an Algorithm's Inputs or
    Output alone writing `none` on the key's line; and a Default Output written as a list holds two items or more."""
    for ln, key, value in fields:
        i = ln - 1
        inline = (modeling.FIELD.match(lines[i])["value"] or "").strip()
        items = value.count("\n") + 1 if value and not inline else 0
        if key in modeling.LIST_FIELDS and inline and not (key in ("Inputs", "Output") and inline == "none"):
            found.append((modeling.FIELDS_RULE, r, ln, f"the {key} field's list written on its key's line, not beneath it"))
        elif key == "Default Output" and not inline and items < 2:
            # one outcome column takes a value on the key's line; several, an item for each
            found.append((modeling.RULE + " § Decision Table", r, ln, "a Default Output written beneath its key with fewer than two items"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def _fields(r, line, name, fields, found):
    allowed = modeling.OWN_FIELDS.get(name, ())
    keys = [k for _, k, _ in fields]
    for ln, key, value in fields:
        if key not in allowed:
            found.append((modeling.CONSTRUCT, r, ln, f"a {key} field {modeling.a(name)} does not set"))
    order = [k for k in allowed if k in keys]
    if [k for k in keys if k in allowed] != order:
        found.append((modeling.DECLARING, r, line, modeling.block_refusal(modeling.a(name), [k for k in keys if k in allowed], allowed,
                                                        owner="the construct")))
    for key in modeling.REQUIRED.get(name, ()):
        if key not in keys:
            found.append((modeling.field_rule(name, key), r, line, f"{modeling.a(name)} with no {key} field"))
    for ln, key, value in fields:
        if key in modeling.DEFAULTS and value == modeling.DEFAULTS[key]:
            found.append((modeling.field_rule(name, key), r, ln, f"the {key} field written at its default value, {value}"))
        listed = modeling.quoted_values(modeling.field_values(name, key))
        if listed is not None and value not in listed:
            found.append((modeling.field_rule(name, key), r, ln, f"the {key} field holds a value its definition does not allow: {value}"))
    # a Hit Policy other than Unique: one DMN names owes a Why, and two of them an Output Values; one DMN does not
    # name is reported as that alone
    for ln, key, policy in fields:
        if key != "Hit Policy" or policy == modeling.DEFAULTS["Hit Policy"]:
            continue
        if policy not in modeling.POLICIES:
            found.append((modeling.RULE + " § Decision Table", r, ln, f"a Hit Policy that is none of DMN's: {policy}"))
            continue
        if policy in ("Priority", "Output order") and "Output Values" not in keys:
            found.append((modeling.FIELD_RULE["Output Values"], r, line, f"a {policy} table with no Output Values field"))
        if name == "Decision Table" and "Why" not in keys:
            found.append((modeling.RULE + " § Decision Table", r, line, f"a {policy} table with no Why field"))
