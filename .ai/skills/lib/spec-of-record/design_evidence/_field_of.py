"""Field of for design documents."""

import record_types


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry
# the field an entry holds its design's version in, right after its Timestamp, stamped by --log-entry
VERSIONED = "Design Version"


# a record's own fields, a design's header and every field's value are read through the one reader of a block of
# fields, record_types.read_block, wherever the form indents them


def field_of(body, key):
    """-> a section's field key as the one reader gives it, wherever the form indents the key, or None where the
    section has no such field."""
    if body is None:
        return None
    lines = body.split("\n")
    i = next((i for i, l in enumerate(lines) if record_types.opens_key(l) and record_types.opens_key(l)["key"] == key), None)
    if i is None:
        return None
    fields, _ = record_types.read_block(lines, i, record_types.indent(lines[i]), len(lines))
    return next((f for f in fields if f["key"] == key), None)


def records_read(body, key="Records"):
    """-> the items of a section's Records field, or of its field key holding records, as the one reader gives them,
    wherever the form indents the key, or None where the section has no such field."""
    field = field_of(body, key)
    return list(field["items"] or []) if field is not None else None


def records(body):
    """-> each record of a record section as [(field, value)], or None where it has no Records field; an item opening
    no field is a record of no fields."""
    items = records_read(body)
    if items is None:
        return None
    return [[(f["key"], str(record_types.value_of(f))) for f in it["fields"]] if it["fields"] is not None else [] for it in items]
