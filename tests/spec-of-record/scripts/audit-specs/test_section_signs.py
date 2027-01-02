"""The audit's check of the section sign: each stands inside a backtick span, a Spec of Record address's or any other, and one
outside every span, in prose or in a table, is reported, while a fenced block is left aside."""
import pytest

from audit_set import spec_checks


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param("section-signs-in-backticks", marks=pytest.mark.reads("audit-section-signs.md", "section-signs-in-backticks")),
    pytest.param("literal-citation-wrapped-key-value", marks=pytest.mark.reads("audit-literal-text.md", "literal-citation-wrapped-key-value")),
])
def test_section_signs_in_backticks_pass(fixtures, key):
    assert spec_checks.loose_section_findings("specs/harbor.md", fixtures[key]) == []


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-section-signs.md", key))
    for key in [
        "section-sign-in-prose",
        "section-sign-in-a-table-cell",
        "section-sign-after-an-unpaired-backtick",
    ]
])
def test_a_section_sign_outside_backticks_is_reported(fixtures, key):
    assert [(line, message) for _, line, message in spec_checks.loose_section_findings("specs/harbor.md", fixtures[key])] == [
        (5, "a § outside a backtick span")]
