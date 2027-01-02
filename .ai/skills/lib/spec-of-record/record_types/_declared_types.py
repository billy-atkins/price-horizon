"""Declared types for record types."""

import reading
import construct_rules
import modeling
import project_scope
import source_text
from . import _values as record_values
import layout
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def declared_types(text_of):
    """Each record type a Record Form declares in a file read_for_records reads, by its Plural Name, a type extending
    another holding its base's fields first; each added to TYPES and its fields' keys to FIELD_KEYS, and the closed-set
    resolver set. The types a fenced `markdown` block declares are read too, each reaching that block alone and none of
    their declarations' findings reported. -> the findings of each other declaration: its section's title, its Plural
    Name, its fields beside its base's, its Reference Key, the types its fields hold and what it does as an abstract
    type."""
    modeling.SET_UP_FROM[0] = text_of
    modeling.FIELD_KEYS.clear()
    modeling.FIELD_KEYS.update(modeling.FORM_FIELD_KEYS)
    out, raw = [], {}
    # the canon's declarations first, so a type sharing a canon type's Plural Name is the one reported
    methodology = project_scope.scope_folder(source_text.CORE_CANON)
    for r, body in sorted(text_of.items(), key=lambda kv: (not kv[0].startswith(methodology), kv[0])):
        if "**Plural Name:**" not in body or not modeling.read_for_records(r):
            continue
        for line, name, fields, tables, lineage in modeling.declarations(source_text.strip_fences(body), source_text.sections(body)):
            values = dict((k, v) for _, k, v in fields)
            plural = values.get("Plural Name", "").strip()
            rec = [t for t in tables if t["header"] == modeling.RECORD_FIELDS]
            # a type extending another may declare no table of record fields, its records holding its base's fields alone
            if name != "Record Form" or not plural or not rec and not construct_rules.extends(fields):
                continue  # its form is the construct check's to report
            title = reading.leaf(lineage)
            if re.match(r"(?:A|An|The) ", title) or title == plural:
                out.append((modeling.RECORD_FORM, r, line, f"a record type's section titled other than with the type's name, bare: {title}"))
            if plural in raw:
                out.append((modeling.RECORD_FORM, r, line, f"a Plural Name another record type declares: {plural}"))
                continue
            # a canon type's records may sit in any file read for records, an application type's in the application specs
            raw[plural] = modeling.raw_type(r, line, fields, tables, lineage,
                                    project_scope.scope_folder(source_text.APPLICATION_SPECS) if construct_rules.in_application_specs(r) else "")
    for p, spec in modeling.resolve_types(raw, out).items():
        modeling.TYPES[p] = spec
        for key in spec["fields"]:
            modeling.FIELD_KEYS.setdefault(key, "record")
        for key in spec["section_fields"]:
            modeling.FIELD_KEYS.setdefault(key, "record section")
    out += modeling.self_holding_findings(modeling.TYPES)
    # the types a fenced `markdown` block declares, read with the canon's, each reaching the block alone
    for r, body in sorted(text_of.items()):
        if layout.MARKDOWN_INFO not in body or not modeling.read_for_records(r):
            continue
        for start, _, inner in layout.markdown_blocks(body):
            if "**Plural Name:**" not in inner:
                continue
            path = modeling.block_path(r, start)
            modeling.DECLARATION_TEXTS[path] = inner
            block_raw = {}
            for line, name, fields, tables, lineage in modeling.declarations(source_text.strip_fences(inner), source_text.sections(inner)):
                values = dict((k, v) for _, k, v in fields)
                plural = values.get("Plural Name", "").strip()
                rec = [t for t in tables if t["header"] == modeling.RECORD_FIELDS]
                if name != "Record Form" or not plural or not rec and not construct_rules.extends(fields) or plural in block_raw:
                    continue
                block_raw[plural] = modeling.raw_type(path, line, fields, tables, lineage, path)
            if block_raw:
                modeling.BLOCK_TYPES[path] = modeling.resolve_types(block_raw, [], False, {p: spec for p, spec in modeling.TYPES.items() if not spec["reach"]})
                for spec in modeling.BLOCK_TYPES[path].values():
                    for key in spec["fields"]:
                        modeling.FIELD_KEYS.setdefault(key, "record")
    modeling.DECLARATION_TEXTS.update(text_of)
    section = next((p for p, spec in modeling.TYPES.items()
                    if spec["home"] == modeling.FACT_HOME), None)
    modeling.configure_fact_readers(section, modeling.closed_set, record_values.read_fact)
    return out
