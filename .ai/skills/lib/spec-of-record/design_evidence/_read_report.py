"""Read report for design documents."""

import reading
from . import _report_fields as design_report_fields
from . import _what_paths as design_what_paths
import record_types
import spec_text
import re


# @canon-spec: specs/methodology/working-files/checks-report/who-writes-each-part.md § Who Writes Each Part
# the parts a cold agent writes in a review's or a handed-off judgment's report, its Title among them, the parts the
# builder and the design script write in it, and the parts holding records, each by its type's Plural Name
REVIEWER_PARTS = ("Title", "Reading", design_report_fields.GOAL_JUDGMENTS, design_report_fields.FRAME_JUDGMENTS, "Findings", "Searches", design_what_paths.COMPARISONS, "Read Assessments", "Traces", "Builder Checks",
                  "Delivery Records")
RECORD_PARTS = (design_report_fields.GOAL_JUDGMENTS, design_report_fields.FRAME_JUDGMENTS, "Findings", "Searches", design_what_paths.COMPARISONS, "Read Assessments", "Traces", "Builder Checks",
                "Delivery Records", "Causes")

# @canon-spec: specs/methodology/working-files/checks-report/builder-check.md § Builder Check
# @canon-spec: specs/methodology/working-files/checks-report/cause.md § Cause
# @canon-spec: specs/methodology/working-files/checks-report/cause.md § Miss
# @canon-spec: specs/methodology/working-files/checks-report/cause.md § Proposed Change § Changed Place
# @canon-spec: specs/methodology/working-files/checks-report/delivery-record.md § Delivery Record
# @canon-spec: specs/methodology/working-files/checks-report/finding.md § Finding
# @canon-spec: specs/methodology/working-files/checks-report/finding.md § Report Evidence
# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading
# @canon-spec: specs/methodology/working-files/checks-report/read-assessment.md § Read Assessment
# @canon-spec: specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Reading's Fields
# @canon-spec: specs/methodology/working-files/checks-report/reading-and-the-settlement.md § The Reading and the Settlement § The Settlement's Fields
# @canon-spec: specs/methodology/working-files/checks-report/reviewer-reading.md § Reviewer Reading
# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search
# @canon-spec: specs/methodology/working-files/checks-report/settlement.md § Settlement
# the fields holding places, by the Plural Name of the type giving them or the part holding them, a Lands On and a
# Cause's Continues aside, which key_problems holds to their form and to a record that stands; those holding a single
# place; and those holding `none` where they hold no place
PLACE_FIELDS = {"Reading": ("Reads",), "Settlement": ("Earlier Reports", "Settling Reads"),
                "Reviewer Readings": ("Collecting Reads", "Earlier Reports", "Weighing Reads"),
                "Findings": (design_report_fields.BROKEN_RULES,), "Report Evidence Items": ("Places",),
                design_what_paths.COMPARISONS: ("Area",), "Questions for Reading": ("Place",),
                "Searches": ("Places",), "Read Assessments": ("Area",), "Builder Checks": ("Places Checked",),
                "Delivery Records": ("Places",),
                "Causes": ("Conflicting Steers",), "Misses": ("Place", "Reads"),
                "Settlements": ("Justifying Rules", design_report_fields.CONFIRMED_BY), "Changed Places": ("Place", "Follows")}

# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison
# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Change Comparison § Question for Reading
ONE_PLACE = {(design_what_paths.COMPARISONS, "Area"), ("Questions for Reading", "Place"), ("Misses", "Place"), ("Read Assessments", "Area"), ("Changed Places", "Place"), ("Changed Places", "Follows"),
             ("Settlements", design_report_fields.CONFIRMED_BY)}


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def read_report(text):
    """-> a check's report as its form reads it: {"in_form", "title" {field: (value, 0-based line)}, "parts"
    [(part, 0-based line)], "blocks" {part: [field]}, "raw" {plural: records as the one reader gives them}, "records"
    {plural: [record]}, "settlements", "lines", "problems" [(rule, 1-based line, message)], "text"}. A report not opening with
    its title is one written before the form, read as holding no records. A Weighs Again, the field's name before Lands
    On, is read as its Lands On, as the canon has the design script read a logged report."""
    text = re.sub(r"^(\s*(?:- )?)\*\*Weighs Again:\*\*", r"\1**%s:**" % design_report_fields.LANDS_ON, text.replace("\r\n", "\n"), flags=re.M)
    lines = text.split("\n")
    out = {"in_form": False, "title": {}, "parts": [], "blocks": {}, "raw": {}, "records": {p: [] for p in RECORD_PARTS},
           "settlements": [], "lines": lines, "problems": [], "text": text}
    first = next((i for i, l in enumerate(lines) if l.strip()), None)
    if first is None or lines[first].strip() != design_report_fields.REPORT_TITLE:
        return out
    out["in_form"] = True
    k = record_types.next_nonblank(lines, first + 1, len(lines))
    if k < len(lines) and record_types.opens_key(lines[k]) and not record_types.indent(lines[k]):
        block, _ = record_types.read_block(lines, k, 0, len(lines))
        out["title"] = {f["key"]: (str(record_types.value_of(f)).strip(), f["line"]) for f in block}
    for lineage, (h, end) in sorted(spec_text.sections(text).items(), key=lambda s: s[1][0]):
        if reading.nested(lineage):
            out["problems"].append((design_report_fields.FORM_RULE, h + 1, "a heading beneath a part's, where the form gives none: " + lineage))
            continue
        out["parts"].append((lineage, h))
        if lineage in RECORD_PARTS:
            recs, problems = record_types.parse_records(text, lineage)
            out["problems"] += [(rule, i + 1, msg) for rule, i, msg in problems]
            out["raw"][lineage] = recs
            out["records"][lineage] = [design_report_fields.as_record(r) for r in recs if r and r[0][0] is not None]
        elif lineage in ("Reading", "Settlement"):
            k = next((i for i in range(h + 1, end) if record_types.opens_key(lines[i]) and not record_types.indent(lines[i])), None)
            block, j = record_types.read_block(lines, k, 0, end) if k is not None else ([], h + 1)
            out["blocks"][lineage] = block
            rest = record_types.next_nonblank(lines, j, end)
            if rest < end:
                out["problems"].append((design_report_fields.FORM_RULE, rest + 1, "the %s part holds something other than its fields" % lineage))
            # a field of the part holding records: the Reading's Reviewer Readings and the Settlement's Settlements
            for f in block:
                value = record_types.value_of(f)
                if (lineage, f["key"]) in (("Reading", design_report_fields.REVIEW_READING), ("Settlement", "Settlements")):
                    recs = value if isinstance(value, list) else []
                    out["raw"][f["key"]] = recs
                    if f["key"] == "Settlements":
                        out["settlements"] = [design_report_fields.as_record(r) for r in recs if r and r[0][0] is not None]
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: places-in-their-form]
def places_problems(rep, types, taken_up=frozenset()):
    """-> [(rule, message)]: each value holding places in a report out of the form the canon gives a report, a list
    of Spec of Record addresses with their paths, one to an item, or one such address alone; `none` where its field holds it; a
    value standing at a line taken_up gives passed over."""
    out = []

    def check(line, where, owner, key, value):
        items = [l.strip() for l in str(value).split("\n") if l.strip()]
        if line in taken_up or (items == ["none"] and (owner, key) in design_report_fields.NONE_HELD):
            return
        where = "line %d, %s" % (line + 1, where)
        if (owner, key) in ONE_PLACE and len(items) != 1:
            out.append("%s's %s holds %d places, where it holds one Spec of Record address" % (where, key, len(items)))
        out.extend("%s's %s holds an item that is no Spec of Record address of a place with its path: %s" % (where, key, i)
                   for i in items if not design_report_fields.place_of(i))

    def walk(plural, recs):
        for rec in recs:
            for key, value, line in rec:
                if key is None:
                    continue
                if isinstance(value, list):
                    held = types.get(plural, {}).get("holds", {}).get(key)
                    if held:
                        walk(held[0], value)
                elif key in PLACE_FIELDS.get(plural, ()):
                    check(line, "a record of %s" % plural, plural, key, value)
    for plural, recs in rep["raw"].items():
        walk(plural, recs)
    for part, fields in rep["blocks"].items():
        for f in fields:
            if f["key"] in PLACE_FIELDS.get(part, ()):
                check(f["line"], "the %s part" % part, part, f["key"], record_types.value_of(f))
    return [(design_report_fields.FORM_RULE, p) for p in out]


# @canon-spec: specs/methodology/working-files/value-holding-places.md § A Value Holding Places
def report_places(rep, taken_up=frozenset()):
    """Collect live citations and their search keys. An assigned historical identifier belongs to its
    own comparison only. Exempt its Reads entry only when no current comparison needs that place."""
    out = []
    comparisons = rep["records"].get(design_what_paths.COMPARISONS, [])
    def historical(row):
        return row.get("Result") == "no reading" or row.get("Source") == "none"

    retired = {design_report_fields.place_of(row["Area"]) for row in comparisons if row.get("Area") and historical(row)}
    live = {design_report_fields.place_of(row["Area"]) for row in comparisons if row.get("Area") and not historical(row)}
    historical_reads = retired - live

    def walk(plural, recs, search=None):
        for rec in recs:
            key_of = next((str(v).strip().strip("`") for k, v, _ in rec if k == "Search"), None) if plural == "Searches" else search
            for key, value, line in rec:
                if key is None:
                    continue
                if isinstance(value, list):
                    held = design_report_fields.report_types().get(plural, {}).get("holds", {}).get(key)
                    if held:
                        walk(held[0], value, key_of)
                elif key in PLACE_FIELDS.get(plural, ()) and line not in taken_up:
                    if plural == design_what_paths.COMPARISONS and key == "Area" and historical(design_report_fields.as_record(rec)):
                        continue
                    out.extend((p, key_of) for p in design_report_fields.place_list(value))
    for plural, recs in rep["raw"].items():
        walk(plural, recs)
    for part, fields in rep["blocks"].items():
        for f in fields:
            if f["key"] in PLACE_FIELDS.get(part, ()) and f["line"] not in taken_up:
                out.extend((p, None) for p in design_report_fields.place_list(record_types.value_of(f))
                           if part != "Reading" or f["key"] != design_report_fields.OWN_READING or p not in historical_reads)
    return out
