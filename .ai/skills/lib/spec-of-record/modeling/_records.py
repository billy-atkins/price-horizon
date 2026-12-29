"""Records for record types."""

from . import _declarations as modeling_declarations
from . import _fields as modeling_fields
from . import _record_fields as record_fields_module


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


# ---------------------------------------------------------------- the record types the specs declare

def derive(spec, holds=None):
    """A type's fields, its identifying fields, its Reference Key, and its unique, required, defaulted, listed and
    record-holding fields, from its tables; `holds` resolves a Values cell citing a record type's definition to
    (the type's Plural Name, whether the field holds a list) or None."""
    spec["fields"] = [f for f, _, _, _, _ in spec["table"]]
    spec["identifying"] = list(spec["key"])
    spec["unique"] = [f for f, unique, _, _, _ in spec["table"] if unique == modeling_declarations.answers("Record.Unique")[0]]
    spec["required"] = [f for f, _, req, _, _ in spec["table"] if req == modeling_declarations.answers("Field.Required")[0]]
    spec["defaults"] = {f: d for f, _, _, d, _ in spec["table"] if d}
    # a field's values, where its Values cell lists them
    spec["values"] = {f: modeling_fields.quoted_values(v) for f, _, _, _, v in spec["table"]
                      if modeling_fields.quoted_values(v) is not None}
    # a field whose Values cite a record type's definition holds its records, one or a list; a field whose Values cite
    # a closed set's record section takes its values from that set's members
    spec["holds"] = {}
    for f, _, _, _, v in spec["table"]:
        held = holds(f, v) if holds else None
        if held:
            spec["holds"][f] = held
    spec["cited"] = {f: v for f, _, _, _, v in spec["table"] if record_fields_module.CITATION.fullmatch(v) and f not in spec["holds"]}
    # its section fields, each row's Field, Required, Default Value and Values
    sec = spec.get("section_table", ())
    spec["section_required"] = [f for f, req, _, _ in sec if req == modeling_declarations.answers("Field.Required")[0]]
    spec["section_defaults"] = {f: d for f, _, d, _ in sec if d}
    spec["section_values"] = {f: modeling_fields.quoted_values(v) for f, _, _, v in sec if modeling_fields.quoted_values(v) is not None}
    return spec
