"""Scope holding sub scopes alone for design documents."""

import design_evidence
import re


# @canon-spec: specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document
def not_stated(body):
    """-> whether a frame part reads `Not yet stated.`."""
    if body is None:
        return False
    b = body.strip()
    return b == design_evidence.NOT_YET_STATED or scope_holding_sub_scopes_alone(b)


# @canon-spec: specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks
def scope_holding_sub_scopes_alone(b):
    """-> whether a frame's Scope written before research searched every operative file reads `Not yet stated.` with its
    Search Sub-scopes field alone after it, which is read as not yet stated."""
    rest = b[len(design_evidence.NOT_YET_STATED):].strip() if b.startswith(design_evidence.NOT_YET_STATED + "\n") else ""
    keys = re.findall(r"^\*\*([^*]+):\*\*", rest, re.M)
    return keys == [design_evidence.SEARCH_SUB_SCOPES] and design_evidence.field_of(rest, design_evidence.SEARCH_SUB_SCOPES) is not None
