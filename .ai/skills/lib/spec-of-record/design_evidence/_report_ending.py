"""Report ending for design documents."""

from . import _report_fields as design_report_fields
import record_types


def settlement_block(rep):
    return {f["key"]: record_types.value_of(f) for f in rep["blocks"].get("Settlement", [])}


# @canon-spec: specs/methodology/working-files/checks-report/check-ending.md § Check Ending
def report_ending(rep):
    """-> the ending a report's Settlement states, `its own settling`, `decided` or `cut short`; None where it states
    none, or one out of the field's form."""
    value = str(settlement_block(rep).get("Ending", "") or "").replace("`", "").strip()
    if value == design_report_fields.OWN_SETTLING:
        return design_report_fields.OWN_SETTLING
    for ending in (design_report_fields.DECIDED, design_report_fields.CUT_SHORT):
        if value.startswith(ending + ",") and value[len(ending) + 1:].strip():
            return ending
    return None
