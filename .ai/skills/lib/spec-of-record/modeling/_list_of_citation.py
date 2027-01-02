"""List of citation for constructs."""

from . import _citations as constructs_citations
from . import _fields as constructs_fields
import re


# ---------------------------------------------------------------- the fields table, held to its home

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# a Values cell holding a list of records of a cited type: `a list of` and the citation of the type's definition
LIST_OF_CITATION = re.compile(r"^a list of (`[^`]+`)$")


def values_form(cell):
    """Whether a Values cell takes one of its forms: a quoted list, a citation of the section listing the values or of
    a record type's definition, `a list of` and that citation, or text."""
    m = LIST_OF_CITATION.fullmatch(cell)
    return cell == "text" or bool(constructs_fields.QUOTED_LIST.fullmatch(cell)) or bool(constructs_citations.CITATION.fullmatch(cell)) or bool(m and constructs_citations.CITATION.fullmatch(m.group(1)))

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# each construct whose columns this script holds a copy of, by the section defining it, the Tabular Construct's own
# Why column among them, as the Tabular Construct declares it in a Column | Holds table of its own
TABULAR = "modeling-constructs.md § Constructs § Tabular Construct"
