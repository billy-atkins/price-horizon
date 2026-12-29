"""Agreement stands for design documents."""

import design_evidence
from . import _review_launches as design_review_launches


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
def agreement_stands(design, text, entries, changes, recorded):
    # Use only after replay has cleared material changes and invalidations.
    prior, separator, decision = recorded.partition("+")
    if separator:
        return decision == design_evidence.proposal_decisions(text)
    # Compare the historic full digest, without the new decision suffix.
    if prior == design_evidence.review_basis(text, "proposal").partition("+")[0]:
        return True
    return design_review_launches.corroborates_agreement(design, text, entries, changes, prior)
