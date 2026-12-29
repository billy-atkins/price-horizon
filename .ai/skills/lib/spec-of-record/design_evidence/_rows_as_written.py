"""Rows as written for design documents."""

from . import _report_fields as design_report_fields
from . import _search_evidence as design_search_evidence


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def rows_as_written(plural, rows, spec, earlier, logged):
    """-> [(rows, the type they are read as)] of one kind of record of a report: today's type less each field the report
    was written before, `earlier` as written_before gives it. In a report the log holds, an old label of an Outcome is
    read as the label it became, and a Search written before its record held a Kind is read under the fields it was
    written with."""
    unheld = ()
    if plural == "Settlements":
        unheld = design_report_fields.ASSESSED if "Order" in earlier else design_report_fields.INDICATORS if "Required By" in earlier else ()
    elif plural == design_report_fields.GOAL_JUDGMENTS and design_report_fields.FRAME_JUDGMENTS in earlier:
        unheld = ("Reason",)
    spec = dict(spec, required=[f for f in spec["required"] if f not in unheld])
    if not logged:
        return [(rows, spec)]
    if plural in ("Causes", "Traces"):
        rows = [[(k, "cover the mechanism" if k == "Outcome" and v == "name the mechanism" else v, line)
                 for k, v, line in r] for r in rows]
    if plural == "Searches":
        old = [r for r in rows if design_search_evidence.logged_form({k: v for k, v, _ in r})]
        was = dict(spec, fields=list(design_search_evidence.LOGGED_SEARCH_FIELDS), required=list(design_search_evidence.LOGGED_SEARCH_FIELDS[:4]), values={}, defaults={})
        return [(old, was), ([r for r in rows if r not in old], spec)]
    return [(rows, spec)]
