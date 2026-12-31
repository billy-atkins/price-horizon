"""The audit's check of the glossary's form: it holds no reference and holds one table of bare terms under its one header,
in sorted order, each abbreviation in its own column and each definition ending with its other full names, none of
them a term or another term's."""
import pytest

from audit_set import scope, spec_checks

GLOSSARY = "specs/methodology/glossary/glossary.md"


# @canon-spec: specs/methodology/glossary/writing-an-entry.md § Writing an Entry
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-glossary.md", "bakery-glossary")
def test_a_glossary_in_its_form_passes(fixtures):
    assert spec_checks.glossary_findings(scope(fixtures, {"bakery-glossary": GLOSSARY})) == []


# @canon-spec: specs/methodology/glossary/writing-an-entry.md § Writing an Entry
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    (None, [(0, "the glossary is missing")]),
    pytest.param("bakery-glossary-unsorted", [(0, "the terms are not in sorted order")], marks=pytest.mark.reads("audit-glossary.md",
        "bakery-glossary-unsorted")),
    pytest.param("bakery-glossary-citing", [(5, "the glossary holds no reference")], marks=pytest.mark.reads("audit-glossary.md",
        "bakery-glossary-citing")),
    pytest.param("bakery-glossary-citing-a-folder", [(5, "the glossary holds no reference")], marks=pytest.mark.reads("audit-glossary.md",
        "bakery-glossary-citing-a-folder")),
    pytest.param("bakery-glossary-under-another-header", [(0, "the table's header is not | Term | Abbreviation | Definition |")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-under-another-header")),
    pytest.param("bakery-glossary-of-two-tables", [(0, "the glossary does not hold exactly one table"), (0,
        "the terms are not in sorted order")], marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-of-two-tables")),
    pytest.param("bakery-glossary-other-name-a-term", [(5, "Crust: the other name proving drawer is a term")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-other-name-a-term")),
    pytest.param("bakery-glossary-other-name-shared", [(6, "Sourdough Starter: the other name rind also belongs to Crust")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-other-name-shared")),
    pytest.param("bakery-glossary-abbreviated-in-a-definition", [(5, "Proving Drawer: an abbreviation goes in its Abbreviation column")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-abbreviated-in-a-definition")),
    pytest.param("bakery-glossary-other-name-mid-definition", [(5, "Crust: other full names are the trailing sentence, Also called")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-other-name-mid-definition")),
    pytest.param("bakery-glossary-term-not-bare", [(5, "not a bare term: Crust (baked)")], marks=pytest.mark.reads("audit-glossary.md",
        "bakery-glossary-term-not-bare")),
    pytest.param("bakery-glossary-abbreviation-holding-a-space", [(5, "Proving Drawer: not a bare abbreviation: P D")],
        marks=pytest.mark.reads("audit-glossary.md", "bakery-glossary-abbreviation-holding-a-space")),
])
def test_a_glossary_out_of_its_form_is_reported(fixtures, key, found):
    placed = {key: GLOSSARY} if key else {}
    assert [(f[2], f[3]) for f in spec_checks.glossary_findings(scope(fixtures, placed))] == found


# @canon-spec: specs/methodology/glossary/writing-an-entry.md § Writing an Entry
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-glossary.md", "bakery-glossary-with-a-slash-in-a-code-span")
def test_a_slash_in_a_code_span_is_no_citation(fixtures):
    assert spec_checks.glossary_findings(scope(fixtures, {"bakery-glossary-with-a-slash-in-a-code-span": GLOSSARY})) == []
