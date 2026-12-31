"""The audit's check of a file's blocks of fields: each line a field's key directly follows ends with one space and a
backslash, and no other line of a block does, a block nested beneath a field's text and a fenced Markdown block's
fields among them, and a field's list stands two spaces beyond its key."""
import pytest

from audit_set import spec_checks

MISSING_BREAK = ("A backslash is missing before the next field key. "
                 "End this line with exactly one space followed by a backslash.")
BREAK_SPACING = "other than one space before the final backslash on a line immediately before the next field key"
LAST = "a backslash ending a line of a block of fields that no line opening a field's key follows"
LIST = "a field's list whose items stand other than two spaces beyond its key: Fillings"


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-block-fields.md", "block-fields-in-form")
def test_blocks_of_fields_in_form_pass(fixtures):
    assert spec_checks.block_field_findings("specs/bakery.md", fixtures["block-fields-in-form"]) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
@pytest.mark.action("--check-scope")
@pytest.mark.reports("--check-scope", 'specs/methodology/modeling-constructs.md § Fields', 'specs/methodology/spec-style/markdown.md § Markdown')
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=[*checks, pytest.mark.reads("audit-block-fields.md", key)])
    for key, found, checks in [
        ("block-field-line-without-backslash", [(3, MISSING_BREAK)], ()),
        ("block-field-line-with-two-spaces-before-backslash", [(3, BREAK_SPACING)], ()),
        ("block-field-line-with-a-space-after-its-backslash", [(3, MISSING_BREAK)], ()),
        ("block-field-last-line-with-backslash", [(4, LAST)], ()),
        ("block-field-list-indented-four-spaces", [(4, LIST), (5, LIST)], ()),
        ("block-field-nested-line-without-backslash", [(5, MISSING_BREAK)], (pytest.mark.reports('specs/methodology/modeling-constructs.md § Fields § A Nested Construct'),)),
        ("block-field-in-markdown-block-without-backslash", [(4, MISSING_BREAK)], ()),
    ]
])
def test_a_block_of_fields_out_of_its_form_is_reported(fixtures, key, found):
    assert [(line, message) for _, line, message in spec_checks.block_field_findings("specs/bakery.md", fixtures[key])] == found
