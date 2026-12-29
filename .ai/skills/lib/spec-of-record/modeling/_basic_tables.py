"""Basic tables for record types."""

from . import _fields as modeling_fields
from . import _forms as modeling_forms
from . import _forms_declarations as modeling_forms_declarations
import source_text
from . import _record_fields as record_fields_module
from . import _records as record_records
import reading


def basic_tables(body):
    """Each section's Basic Tables, opened in live text by a field in modeling_forms.TABLE_OPENERS ->
    {lineage: [table]}. What a table holds: `name`, its Table Name or None; `key` and `required`, the columns its
    Reference Key and its Required name; `openers`, its opening fields in the order written, and `order`, whether that
    is their form's order; `header`, its cells; `rows`, each (line, cells); `line`, its header's line; and `field`, its
    first opening field's line."""
    live = source_text.strip_fences(body)
    lines, secs = live.split("\n"), sorted(source_text.sections(body).items(), key=lambda x: x[1][0])
    decls = modeling_forms_declarations.declarations(live, source_text.sections(body))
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
        first = next((n for n in range(start + 1, k + 1) if record_fields_module.opens_key(lines[n]) and record_fields_module._indent(lines[n]) == 0), None)
        given = {}
        for f in (record_fields_module.read_block(lines, first, 0, k + 1)[0] if first is not None else []):
            if f["key"] not in modeling_forms.TABLE_OPENERS or f["key"] in given:
                given = {}
                continue
            value = record_records.value_of(f)
            value = value if isinstance(value, str) else ""
            given[f["key"]] = (f["line"] + 1, [c.strip() for c in value.split(",") if c.strip()])
        if not given:
            continue
        owner = [lin for lin, (h, end) in secs if h < i < end]
        rows, j = [], i + 2
        while j < len(lines) and lines[j].startswith("|"):
            rows.append((j + 1, modeling_fields._cells(lines[j])))
            j += 1
        lineage = owner[-1] if owner else ""
        out.setdefault(lineage, []).append({
            "key": given.get("Reference Key", (0, []))[1], "required": given.get("Required", (0, []))[1],
            "name": ", ".join(given.get("Table Name", (0, []))[1]) or None,
            "order": [f for f in modeling_forms.TABLE_OPENERS if f in given] == sorted(given, key=lambda g: given[g][0]),
            "openers": sorted(given, key=lambda g: given[g][0]),
            "header": modeling_fields._cells(l), "rows": rows, "line": i + 1,
            "field": min(n for n, _ in given.values())})
    return out
