"""The audit's check of a diagram's form: a section of its own opening with the diagram, then its Caption and its
Sources, the sources sorted, and each source referring to the diagram back."""
import pytest

from audit_set import messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-diagrams.md", "index-of-a-ferry-guide")]
CROSSING = "specs/crossing.md"


def ferry(fixtures, key):
    """-> the scope of a ferry's project: its guide, and the fixture `key` as its crossing."""
    return scope(fixtures, {"index-of-a-ferry-guide": "specs/index.md", key: CROSSING})


# @canon-spec: specs/methodology/diagrams.md § Diagrams
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-diagrams.md", "crossing-drawn-from-its-sections")
def test_a_diagram_in_its_form_cited_back_by_its_sources_passes(fixtures):
    held = ferry(fixtures, "crossing-drawn-from-its-sections")
    assert spec_checks.diagram_form_findings(CROSSING, held.text_of[CROSSING], held) == []


# @canon-spec: specs/methodology/diagrams.md § Diagrams
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    pytest.param(key, message, marks=pytest.mark.reads("audit-diagrams.md", key))
    for key, message in [
        ("crossing-drawn-without-a-caption", "a diagram not followed by its **Caption:**"),
        ("crossing-drawn-from-a-silent-section", "source does not refer to the diagram back: specs/crossing.md § Sailing"),
        ("crossing-drawn-from-sections-out-of-order", "a diagram's Sources list is not sorted"),
        ("crossing-drawn-after-a-sentence", "a diagram's section holds something before the diagram"),
    ]
])
def test_a_diagram_out_of_its_form_is_reported(fixtures, key, message):
    held = ferry(fixtures, key)
    assert messages(spec_checks.diagram_form_findings(CROSSING, held.text_of[CROSSING], held)) == [message]


# @canon-spec: specs/methodology/diagrams.md § Diagrams
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("key, found", [
    pytest.param("crossing-captioned-with-a-slash", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-diagrams.md", "crossing-captioned-with-a-slash")]),
    pytest.param("crossing-captioned-with-a-citation", ["a diagram's caption carries a citation"], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-diagrams.md", "crossing-captioned-with-a-citation")]),
])
def test_a_caption_holding_a_citation_is_reported_and_one_holding_a_slash_is_not(fixtures, key, found):
    held = ferry(fixtures, key)
    assert messages(spec_checks.diagram_form_findings(CROSSING, held.text_of[CROSSING], held)) == found
