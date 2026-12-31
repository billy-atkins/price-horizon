"""Forms declarations for constructs."""

from . import _forms as constructs_forms
from . import _read_declarations as constructs_read_declarations


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
def declarations(body, sections, problems=None):
    """-> [(line, construct, fields, tables, lineage)] for each **Construct:** field in live text, at the margin or
    opening a construct nested beneath a field, the declaration, the fields it sets and the Table Name opening each of
    its tables read as one block of fields through the one reader of a block of fields, a list a field holds given as
    its items one to a line. A field the construct sets standing beneath a Table Name, where only a Table Name opens a
    table, is appended to `problems` as (0-based line, message) where a list is given."""
    if "Construct" not in body:
        return []
    readings = constructs_forms._declarations.get()
    if readings is None:
        return constructs_read_declarations._read_declarations(body, sections, problems)
    key = body, tuple(sections.items())
    if key not in readings:
        errors = []
        readings[key] = constructs_read_declarations._read_declarations(body, sections, errors), errors
    result, errors = readings[key]
    if problems is not None:
        problems.extend(errors)
    return result
