"""Check frame records for design documents."""

import reading
import design_evidence
import constructs
from . import _scope_holding_sub_scopes_alone as design_scope_holding_sub_scopes_alone
import record_types


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Approach Principle
# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Frame Outcome
# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Frame Part
# @canon-spec: specs/methodology/working-files/design-document/frame-part.md § Scope Case
def check_frame_records(plural, body, field="Records", label=None):
    """-> problems with the frame's Assessed Areas or Frame Outcomes, or with the Cases of the frame's Scope or the
    Approach's Principles, each read by field against its own kind's type, its base's fields first, under its label:
    `Not yet stated.`, or the field and each record its type's fields in order. An Assessed Area's Area is one place
    used once and its Impact a list of the members of Read Assessment Impacts other than `none`. Its Assessments are
    records, each a goal and the reports its verdict rests on, and an area of the older form holds one place as its
    Assessment. Each Frame Part's Name is a slug used once and its Goals a list of Names."""
    if body is None or design_scope_holding_sub_scopes_alone.not_stated(body):
        return []
    where = plural if field == "Records" else "the frame's " + field
    items = design_evidence.records_read(body, field)
    if items is None:
        return ["%s has no %s field" % (plural if field == "Records" else "the frame", field)]
    if not items:
        return ["%s holds no record" % where]
    fields, required, declared = design_evidence.plan_type(plural)
    if not fields:
        return [p for _, p in declared] or ["the %s type declares no fields" % reading.leaf(design_evidence.PLAN_TYPES[plural][0][1])]
    label = label or ("an assessed area" if plural == design_evidence.AREAS else "a frame outcome")
    members = [m for m in design_evidence.impact_members()[0] if m != "none"]
    problems, seen = [], set()
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        legacy_area = plural == design_evidence.AREAS and keys == ["Area", "Impact", "Assessment"]
        if not legacy_area and not design_evidence.typed(it, fields, required):
            problems.append(constructs.block_refusal(label, keys, fields, required))
            continue
        values = design_evidence.values_of(it)
        key = str(record_types.value_of(values[design_evidence.PLAN_TYPES[plural][1]])).strip()
        if key in seen:
            problems.append("two %ss share the %s %s" % (label.split(" ", 1)[1], design_evidence.PLAN_TYPES[plural][1], key))
        seen.add(key)
        if plural in design_evidence.FRAME_PART_TYPES:
            noun = label.split(" ", 1)[1]
            if design_evidence.kebab(key) != key:
                problems.append("%s's Name is not in kebab-case: %s" % (label, key))
            if not design_evidence.names_of(values["Goals"]):
                problems.append("%s %s's Goals is not a list of goals' Names, one to an item" % (noun, key))
            continue
        for source in (record_types.value_of(values["Assessments"]) if "Assessments" in values else []):
            rec = design_evidence.as_record(source) if isinstance(source, list) else {}
            keys = list(rec)[1:]
            # an older source names its one Report
            held = [l for l in str(rec.get(keys[-1], "")).split("\n") if l.strip()] if keys else []
            if (keys not in (["Goal", "Reports"], ["Goal", "Report"]) or not held or len(design_evidence.place_list("\n".join(held))) != len(held)
                    or keys[-1] == "Report" and len(held) != 1):
                problems.append("assessed area %s needs a goal and its original reports in each Assessment" % key)
        for k in (("Area", "Assessment") if legacy_area else ("Area",)):
            if not design_evidence.place_of(str(record_types.value_of(values[k]))):
                problems.append("assessed area %s's %s is no one place named with its path" % (key, k))
        impact = design_evidence.names_of(values["Impact"])
        if not impact or any(i not in members for i in impact) or len(set(impact)) != len(impact):
            problems.append("assessed area %s's Impact is not a list of %s, one to an item" % (key, " or ".join(members)))
    return problems
