"""Parse records for record types."""

import source_text
from . import _record_fields as record_fields_module
from . import _records as record_records
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def parse_records(body, lineage, section_keys=()):
    """A record section's records, read through the one reader.

    -> (records, problems): each record a list of (key, value, line) in the order written, a field holding records
    giving them as a list of records and a field holding plain items their texts one to a line; each problem (rule,
    0-based line, message). A record section holds only fields: an optional Diagrams list, then the section fields
    its type declares, then Records, whose value is one list item per record.
    """
    lines = body.split("\n")
    h, end = source_text.sections(body)[lineage]
    while end > h + 1 and lines[end - 1].strip() in ("", "---"):
        end -= 1
    problems, records = [], []
    k = record_fields_module._next_nonblank(lines, h + 1, end)
    fields, j = record_fields_module.read_block(lines, k, 0, end, problems) if k < end and record_fields_module.opens_key(lines[k]) and record_fields_module._indent(lines[k]) == 0 else ([], k)
    keys = [f["key"] for f in fields]
    if fields and fields[0]["key"] == "Diagrams":
        cites = []
        for it in fields[0]["items"] or []:
            mm = re.fullmatch(r'`([^`]+)`', it["text"] or "") if it["fields"] is None else None
            if mm:
                cites.append(mm.group(1))
            else:
                problems.append((record_fields_module.RECORD_FORM, it["line"], "a Diagrams bullet is not one reference"))
        if not cites:
            problems.append((record_fields_module.RECORD_FORM, h, "a record section's Diagrams field lists no diagram"))
        elif cites != sorted(cites):
            problems.append((record_fields_module.RECORD_FORM, h, "a record section's Diagrams list is not sorted"))
    elif "Diagrams" in keys:
        problems.append((record_fields_module.RECORD_FORM, fields[keys.index("Diagrams")]["line"], "a record section's Diagrams field standing after another field"))
    if "Records" not in keys or keys[-1] != "Records":
        problems.append((record_fields_module.RECORD_FORM, h, "a record section does not hold its records under **Records:**"))
        return records, problems
    recs = fields[-1]
    if recs["inline"]:
        problems.append((record_fields_module.RECORD_FORM, recs["line"], "a record section's Records written on its key's line, not beneath it"))
    for it in recs["items"] or []:
        if it["fields"] is None:
            problems.append((record_fields_module.RECORD_FORM, it["line"], "a record does not open with a field"))
            continue
        records.append(record_records.record_of(it))
    k = record_fields_module._next_nonblank(lines, j, end)
    if k < end:
        problems.append((record_fields_module.RECORD_FORM, k, "a record section holds something other than its fields"))
    if not records:
        problems.append((record_fields_module.RECORD_FORM, h, "a record section holds no record"))
    return records, problems
