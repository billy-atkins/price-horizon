"""Legacy places for design documents."""

from . import _judgments as design_judgments


def findings_of(rep, s):
    """-> the Findings of a report a Settlement settles, in the order the report holds them."""
    keys = set(design_judgments.settled_findings(s))
    return [f for f in rep["records"]["Findings"] if f.get("Finding") in keys]


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
def legacy_places(message):
    """-> whether a record check's message is one a Proposed Change's Places draws where written as a list of paths,
    as a report settled before a Changed Place was a record writes it."""
    return message == "a field holding records whose value is no list of records: Places" \
        or message.startswith("an item of the Places field ")
