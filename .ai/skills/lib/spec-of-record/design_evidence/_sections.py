"""Sections for design documents."""

import constructs
from . import _canon_table_error as design_canon_table_error
from . import _content_hash as design_content_hash
from . import _field_of as design_field_of
from . import _over_applied as design_over_applied
from . import _part_span as design_part_span
from . import _read_report as design_read_report
from . import _report_fields as design_report_fields
from . import _research_record
from . import _require as design_require
from . import _vocabulary as design_vocabulary
import record_types
import spec_text
import datetime
import re


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § When a Working File Takes a Changed Form
def hash_as_stamped(text, stamped):
    """-> a design's content hash as it stands, taken the way its stamped hash was: the stamped hash itself where the
    text matches it by the way stamps were once made, else the hash the form in force gives."""
    original = _research_record.expanded(text)
    if original != text and stamped == design_content_hash.content_hash(original):
        return stamped
    return stamped if stamped == design_content_hash.content_hash(original, labelled_results=True) else design_content_hash.content_hash(text)


def stamp(text):
    """A stamp for the text as it stands: the UTC time to the second, and its content hash."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return now + " " + design_content_hash.content_hash(text)


def validation(text, fields):
    """-> (state, stamped hash, current hash): whether a design's Validated stamp matches
    it as it stands, read rather than recorded: none, validated or stale."""
    value = dict(fields).get("Validated", "")
    if not design_vocabulary.STAMP.match(value):
        return "none", None, design_content_hash.content_hash(text)
    stamped = value.split(" ")[1]
    current = hash_as_stamped(text, stamped)
    return ("validated" if stamped == current else "stale"), stamped, current


# @canon-spec: specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion
def kebab(text):
    """The text in kebab-case, by the canon's one conversion: letters lowercased, an ampersand the word and, an
    apostrophe dropped, the letters a to z and the digits kept, each run of any other characters one hyphen, none
    leading or trailing."""
    text = text.lower().replace("&", " and ").replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec: specs/methodology/working-files/steering-decision.md § Steering Decision
def check_steers(body, logged=()):
    """-> problems with a Steering Decisions section: a Records field, and each record its type's fields in order,
    those it requires always present, Changes present where a `steer` entry names the record, by logged, and absent
    where none does, each field giving values holding one of them, a Changes holding `application research` holding
    `the Assessed Areas` beside it, no two sharing a Name."""
    items = design_field_of.records_read(body)
    if items is None:
        return ["Steering Decisions has no Records field"]
    if not items:
        return ["Steering Decisions holds no record"]
    problems, seen = [], set()
    fields, required, given, declared = design_vocabulary.steer_type()
    if not fields:
        return [p for _, p in declared] or ["the Steering Decision type declares no fields"]
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != [k for k in fields if k in keys] or not set(required) <= set(keys):
            problems.append(constructs.block_refusal("a steering decision", keys, fields, required))
            continue
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"]}
        name = values["Name"]
        design_require.require(problems, "steering decision " + name, values, design_vocabulary.CHANGES, name in logged, "where a steer entry names it")
        for k, v in values.items():
            # Changes holds a list, each item one of its values
            for item in (design_vocabulary.changes_parts(v) if k == design_vocabulary.CHANGES else [v]):
                # a design written before a steer's types were renamed is read under their old names
                if k == "Type" and item in design_vocabulary.OLD_STEER_TYPES:
                    continue
                if given.get(k) and item not in given[k]:
                    problems.append("steering decision %s has a %s that is not one of %s: %s" % (name, k, ", ".join(given[k]), item))
        parts = design_vocabulary.changes_parts(values.get(design_vocabulary.CHANGES))
        # the mark of the user's choice to research the application is held only beside the part its research changes
        if design_vocabulary.APPLICATION_RESEARCH in parts and design_vocabulary.ASSESSED_AREAS not in parts:
            problems.append("steering decision %s has a %s holding `%s` without `%s`" % (name, design_vocabulary.CHANGES, design_vocabulary.APPLICATION_RESEARCH, design_vocabulary.ASSESSED_AREAS))
        if name in seen:
            problems.append("two steering decisions share the Name " + name)
        seen.add(name)
    return problems

# @canon-spec: specs/methodology/working-files/kept-observation.md § Kept Observation
# where the Kept Observation type is declared, its fields read from that declaration and its Triages from the table
# beneath it
OBSERVATION_HOME = ("specs/methodology/working-files/kept-observation.md", "Kept Observation")
TRIAGES_HOME = ("specs/methodology/working-files/kept-observation.md", "Kept Observation § Triages")
OBSERVATION_RULE = "specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]"

# a triage taking a route, and the triage the user has given none
# @canon-spec: specs/methodology/working-files/kept-observation.md § Kept Observation § Triages
ROUTED, OPEN_TRIAGE = ("folded in", "handed on"), "open"


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def canon_table(home, *columns):
    """-> (header, rows) of the table keyed by the first column in a section of the canon beside the script, the key
    first; raises CanonTableError where no table there holds every column asked for."""
    body, path = design_vocabulary.declaration(home)
    table = record_types.table_holding(body or "", columns[0])
    if table is None or any(c not in table[0] for c in columns):
        raise design_canon_table_error.CanonTableError("%s § %s holds no table of %s" % (path, home[1], ", ".join(columns)))
    return table


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def triages():
    """-> the Triages the canon declares beneath the Kept Observation type, its table's key."""
    return tuple(row[0] for row in canon_table(TRIAGES_HOME, "Triage")[1])


def observations_section(text):
    """-> the text of a design's Kept Observations, or None where it holds none, a design holding the section and the
    field under their former names read as holding them under the names the form gives now."""
    body = design_part_span.section(text, design_vocabulary.OBSERVATIONS)
    if body is None:
        body = design_part_span.section(text, design_vocabulary.FORMER_OBSERVATIONS)
    return body and re.sub(r"(?m)^( *)\*\*%s:\*\*" % design_vocabulary.FORMER_USER_WORDS, r"\1**User Words:**", body)


def observation_records(text):
    """-> [{field: value}] of each record a design's Kept Observations holds, or None where it holds no Records field."""
    items = design_field_of.records_read(observations_section(text) or "")
    return None if items is None else [{f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"] or []}
                                       for it in items]


# @canon-spec: specs/methodology/rule-checks/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def observation_problems(design, text):
    """-> problems with a design's Kept Observations, where it holds the section: a Records field, each record its type's
    fields in order, those it requires present, its Name a slug no other record shares, its Triages each one the canon
    declares, Route held where its Triage is folded in or handed on, User Words where its Triage is other than open,
    and its Source a Finding of a report standing in the design's folder, by its report and its key, or an Entry of the
    design's log."""
    body = observations_section(text)
    if body is None:
        return []
    rows, declared = design_vocabulary.declared_type(OBSERVATION_HOME, design_vocabulary.OBSERVATIONS)
    if declared:
        return [p for _, p in declared]
    fields = tuple(r[0] for r in rows)
    required = tuple(r[0] for r in rows if len(r) > 2 and r[2] == "true")
    items = design_field_of.records_read(body)
    if not items:
        return ["Kept Observations holds no record" if items is not None else "Kept Observations has no Records field"]
    given, problems, seen = triages(), [], set()
    root = design_report_fields.as_given(design).parents[3]
    folder = design_report_fields.rel_to(design_report_fields.report_file(design_report_fields.as_given(design), "x", 1).parents[2], root)
    logged = {"%s-%d" % (k, n) for k, n, _ in design_over_applied.log_entries(text)}
    for it in items:
        keys = [f["key"] for f in record_types.record_fields(it)]
        if keys != [k for k in fields if k in keys] or not set(required) <= set(keys):
            problems.append(constructs.block_refusal("a kept observation", keys, fields, required))
            continue
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"]}
        name, where = values["Name"], "kept observation " + values["Name"]
        if name in seen:
            problems.append("two kept observations share the Name " + name)
        seen.add(name)
        if kebab(name) != name:
            problems.append("%s's Name is no slug in kebab-case" % where)
        triage = values.get("Triage", OPEN_TRIAGE)
        for key in ("Recommended Triage", "Triage"):
            if key in values and values[key] not in given:
                problems.append("%s has a %s that is not one of %s: %s" % (where, key, ", ".join(given), values[key]))
        design_require.require(problems, where, values, "Route", triage in ROUTED, "where its Triage is folded in or handed on")
        design_require.require(problems, where, values, "User Words", triage != OPEN_TRIAGE, "where its Triage is other than open")
        source = values["Source"].strip("` ")
        if source in logged:
            continue
        place = design_report_fields.place_of(values["Source"])
        if place and place[0] == design_report_fields.rel_to(design, root) and place[1] == design_vocabulary.LOG and (place[2] or "").startswith("Entry: ") and place[2][len("Entry: "):] in logged:
            continue
        finding = (place[2] or "")[len("Finding: "):] if place and (place[2] or "").startswith("Finding: ") else ""
        path = root / place[0] if place else None
        if not (place and place[0].startswith(folder + "/") and place[1] == "Findings" and finding and path.is_file()
                and finding in {f.get("Finding", "") for f in design_read_report.read_report(spec_text.read(path))["records"]["Findings"]}):
            problems.append("%s's Source names neither a Finding of a report standing in the design's folder, by its "
                            "report and its key, nor an Entry of the design's log: %s" % (where, values["Source"]))
    return problems
