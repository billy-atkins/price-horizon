"""The audit's check of a file's formatting: it reports what the formatter's own preview finds, each correction due
and each place left as written, and leaves to the other checks what they report."""
import pytest

from audit_set import spec_checks


class Scope:
    """The one thing the check asks of its scope: which scopes a file lies in."""

    class tree:
        @staticmethod
        def scopes_of(path):
            return ["specs"] if path.startswith("specs/") else ["documentation"]

DUE = "formatting correction required: "


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-formatting.md", key))
    for key in ("formatting-in-form", "formatting-field-list-out")
])
def test_text_in_form_and_a_fault_another_check_reports_pass(fixtures, key):
    assert spec_checks.formatting_findings("specs/bakery.md", fixtures[key], Scope) == []


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=pytest.mark.reads("audit-formatting.md", key))
    for key, found in [
        ("formatting-star-marker", (5, DUE + "list-markers")),
        ("formatting-key-gap", (1, DUE + "field-spacing")),
        ("formatting-curly-prose", (1, DUE + "quotation-marks")),
        ("formatting-address-spacing", (1, DUE + "reference-spacing")),
        ("formatting-curly-cell", (3, "a curly mark in a table's cell, left as written")),
    ]
])
def test_each_correction_due_and_each_place_left_is_reported_at_its_line(fixtures, key, found):
    assert [(line, message) for _, line, message in spec_checks.formatting_findings("specs/bakery.md", fixtures[key], Scope)] == [found]
    assert spec_checks.formatting_findings("docs/bakery.md", fixtures[key], Scope) == []
    assert spec_checks.formatting_findings("specs/bakery.py", fixtures[key], Scope) == []
