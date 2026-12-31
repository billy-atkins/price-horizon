"""Owes ending for design documents."""

from . import _forms as design_forms
from . import _report_fields as design_report_fields


# @canon-spec: specs/methodology/working-files/checks-report/check-ending.md § Ending Statement Owed
def owes_ending(kind):
    """Whether the report of a check of this kind states how its check ended: a review's round, a research share or a
    handed-off judgment, and the audit's triage, but not the builder's own pass or self-review."""
    return kind in design_report_fields.REVIEWS + (design_report_fields.JUDGMENT,) + design_forms.AUDITS
