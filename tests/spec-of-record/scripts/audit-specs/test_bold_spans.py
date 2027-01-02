"""The audit's check of bold: a bold span opens a line and closes on a colon, a field in its form, or on a period or a
question mark, a lead-in; bold italic, underscore bold and a dash serving as punctuation are reported wherever they
stand outside code."""
import pytest

from audit_set import spec_checks


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/spec-style/clear-prose.md § Clear Prose
# @canon-spec: specs/methodology/spec-style/markdown.md § Bold Lead-ins
# @canon-spec: specs/methodology/spec-style/markdown.md § Emphasis
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-bold-spans.md", "bold-at-line-openings")
def test_bold_opening_lines_passes(fixtures):
    assert spec_checks.bold_span_findings("specs/bakery.md", fixtures["bold-at-line-openings"]) == []


# @canon-spec: specs/methodology/spec-style/markdown.md § Emphasis
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    pytest.param(key, message, marks=pytest.mark.reads("audit-bold-spans.md", key))
    for key, message in [
        ("bold-in-a-line-middle", "bold outside a line's opening: **dark**"),
        ("bold-italic-lead-in", "bold italic or underscore bold"),
        ("bold-in-underscores", "bold italic or underscore bold"),
    ]
])
def test_bold_within_a_line_bold_italic_and_underscore_bold_are_each_reported(fixtures, key, message):
    assert spec_checks.bold_span_findings("specs/bakery.md", fixtures[key]) == [
        (spec_checks.EMPHASIS, 3, message)
    ]


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-bold-spans.md", "bold-field-after-an-asterisk-marker")
def test_a_field_after_an_asterisk_list_marker_is_reported(fixtures):
    message = "a field not in its form, its key in bold, then a space, any list marker a hyphen: **Oven:** Deck"
    assert spec_checks.bold_span_findings("specs/bakery.md", fixtures["bold-field-after-an-asterisk-marker"]) == [
        (spec_checks.FIELDS, 3, message)
    ]


# @canon-spec: specs/methodology/spec-style/markdown.md § Bold Lead-ins
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-bold-spans.md", "bold-opening-closing-on-a-word")
def test_bold_opening_a_line_and_closing_on_a_word_is_reported(fixtures):
    message = "bold opening a line must close on a colon, period or question mark: **Fresh bread**"
    assert spec_checks.bold_span_findings("specs/bakery.md", fixtures["bold-opening-closing-on-a-word"]) == [
        (spec_checks.BOLD_LEAD_INS, 3, message)
    ]


# @canon-spec: specs/methodology/spec-style/clear-prose.md § Clear Prose
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-bold-spans.md", "bold-prose-with-an-em-dash")
def test_an_em_dash_in_a_sentence_is_reported(fixtures):
    message = "an em dash or an en dash, where a sentence takes a period, a comma, a colon or parentheses"
    assert spec_checks.bold_span_findings("specs/bakery.md", fixtures["bold-prose-with-an-em-dash"]) == [
        (spec_checks.CLEAR_PROSE, 3, message)
    ]
