"""Part citation for record types."""

import reading
import construct_rules
import modeling
import project_files
import source_text
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def part_citation(sel, path, target, text_of, r, line, found):
    """A part's reference names one identifier
    of the construct its section declares, and a part of that construct holds it."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    sel = reading.spaced_key(sel) or sel
    body = text_of[path]
    declared = [d for d in modeling.declarations(source_text.strip_fences(body), source_text.sections(body)) if d[4] == target]
    keyed = [t for t in modeling.basic_tables(body).get(target, []) if t["key"]]
    cols = [(modeling.KEY_VALUE.match(p.strip()) or re.match(r'()', '')).group(1) for p in reading.pairs(sel)]
    named = cols[0].split(".")[0] if "." in cols[0] else None
    # the Basic Table the reference's path or its key's columns name, where it names no construct's key
    own = {k.split(".")[-1] for k in modeling.CONSTRUCT_KEYS.get(declared[0][1], {})} if declared else set()
    picked = [t for t in keyed if (t["name"] == named if named else t["key"] == cols and not t["name"])]
    if keyed and (not declared or picked or cols[0].split(".")[-1] not in own):
        if len(picked) != 1:
            found.append((rule, r, line, f"a row reference naming no one table its section holds by its path or its key's columns: § {target} [{sel}]"))
        else:
            modeling.row_citation(sel, target, picked[0], r, line, found)
        return
    if not declared:
        found.append((rule, r, line, f"a bracket on a section that is no record section, declares no construct and holds no Basic Table declaring a Reference Key: § {target}"))
        return
    _, construct, _, tables, _ = declared[0]
    modeling.cited_value_findings(sel, r, line, found)
    m = modeling.KEY_VALUE.match(sel.strip())
    keys = modeling.CONSTRUCT_KEYS.get(construct, {})
    key = m.group(1) if m else None
    # a key its construct names by its table, written alone, is read so in the application specs alone until they are
    # migrated
    if m and key not in keys and construct_rules.in_application_specs(r):
        key = next((k for k in keys if k.endswith("." + key)), key)
    if not m or key not in keys or ";" in sel:
        found.append((rule, r, line, f"a part reference not written as one key a {construct} has: [{sel}]"))
        return
    column, value = key.split(".")[-1], m.group(2).strip()
    k = keys[key]
    values = [row[t["header"].index(column)] for t in (tables if k is None else tables[k:k + 1])
              if column in t["header"]
              for _, row in t["rows"] if len(row) == len(t["header"])]
    if not [v for v in values if v == value]:
        found.append((rule, r, line, f"a part reference matches no part: § {target} [{sel}]"))
    elif column == "Name" and (path != r or not source_text.sections(body)[target][0] < line - 1 < source_text.sections(body)[target][1]):
        modeling.NAME_CITED.add((path, target))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def record_citation(sel, path, target, text_of, r, line, found):
    """A reference to a keyed part matches exactly one part. In a record section it names every identifying field of
    the section's type, in order, and matches one of the section's own items. In a file of the tests' fixtures it names
    a fixture by its key, read through the fixtures' own reader, since a fixture's snippet may hold records of its own.
    In any other section it is a part's reference, which part_citation reads."""
    rule = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
    sel = reading.spaced_key(sel) or sel
    modeling.cited_value_findings(sel, r, line, found)
    if target == source_text.FIXTURES_SECTION:
        if sel not in project_files.fixture_spans(text_of[path]):
            found.append((rule, r, line, f"a record reference matches 0 records: § {target} [{sel}]"))
        return
    spec = modeling.type_of(reading.leaf(target), path)
    if not spec:
        part_citation(sel, path, target, text_of, r, line, found)
        return
    pairs = [modeling.KEY_VALUE.match(p.strip()) for p in reading.pairs(sel)]
    if not all(pairs):
        found.append((rule, r, line, f"a record reference not written as Key: value pairs: [{sel}]"))
        return
    keys = [p.group(1) for p in pairs]
    if keys != spec["identifying"]:
        found.append((rule, r, line, f"a record reference names {keys}, not {spec['identifying']}"))
        return
    wanted = [reading.straight(p.group(2).strip()) for p in pairs]
    records, _ = modeling.parse_records(text_of[path], target, spec["section_fields"])
    hits = [rec for rec in records
            if [reading.straight(str(dict((k, v) for k, v, _ in rec).get(key, "")).strip()) for key in keys] == wanted]
    if len(hits) != 1:
        found.append((rule, r, line, f"a record reference matches {len(hits)} records: § {target} [{sel}]"))
