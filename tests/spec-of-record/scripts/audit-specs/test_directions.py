"""The audit's check of the direction a reference points: a product spec referring to a product spec, and never the
methodology, by a section or by the whole file, nor the methodology a product spec."""
import pytest

from audit_set import constructs, messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-directions.md", "product-berths"),
              pytest.mark.reads("audit-layered-indexes.md", "index-of-a-layered-harbor-guide", "index-of-the-harbor-application",
                  "index-of-the-harbor-method", "index-of-the-harbor-product")]
TIDES = "specs/methodology/tides.md"
MOORINGS = "specs/application/product/moorings.md"
# the harbor's project by path: each path's fixture
HARBOUR = {"specs/index.md": "index-of-a-layered-harbor-guide", "specs/methodology/index.md": "index-of-the-harbor-method",
           "specs/application/index.md": "index-of-the-harbor-application",
           "specs/application/product/index.md": "index-of-the-harbor-product", TIDES: "method-tides",
           "specs/application/product/berths.md": "product-berths", MOORINGS: "moorings-citing-berths"}


def harbor(fixtures, path=None, key=None):
    """-> the scope of the harbor's project, the fixture `key` standing at `path` where one is given."""
    files = {**HARBOUR, **({path: key} if path else {})}
    return scope(fixtures, {k: p for p, k in files.items()})


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-directions.md", "method-tides", "moorings-citing-berths")
def test_a_product_spec_citing_a_product_spec_passes(fixtures):
    held = harbor(fixtures)
    assert spec_checks.direction_findings(MOORINGS, held.text_of[MOORINGS], held) == []


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-directions.md", "method-tides", "moorings-holding-a-nested-table")
def test_a_nested_constructs_field_citing_its_definition_passes(fixtures):
    held = harbor(fixtures, MOORINGS, "moorings-holding-a-nested-table")
    held.known = held.known | {constructs.HOME}  # the definitions stand in the scope, as in any project
    assert spec_checks.direction_findings(MOORINGS, held.text_of[MOORINGS], held) == []


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("path, key, message", [
    pytest.param(MOORINGS, "moorings-citing-tides", "product refers to methodology: specs/methodology/tides.md",
        marks=pytest.mark.reads("audit-directions.md", "method-tides", "moorings-citing-tides")),
    pytest.param(MOORINGS, "moorings-naming-the-tides-file", "product refers to methodology: specs/methodology/tides.md",
        marks=pytest.mark.reads("audit-directions.md", "method-tides", "moorings-naming-the-tides-file")),
    pytest.param(TIDES, "method-tides-citing-berths", "methodology refers to product: specs/application/product/berths.md",
        marks=pytest.mark.reads("audit-directions.md", "method-tides-citing-berths", "moorings-citing-berths")),
])
def test_a_citation_crossing_between_the_methodology_and_the_application_is_reported(fixtures, path, key, message):
    held = harbor(fixtures, path, key)
    assert messages(spec_checks.direction_findings(path, held.text_of[path], held)) == [message]
