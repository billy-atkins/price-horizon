"""The audit's check of a form template among the specifications: its first placeholder cites the section stating its
form, each heading it lays out is one of that form's parts, in their order, and each field it lays out for a record
type is a field the type declares, in the type's order."""
import pytest

from audit_set import scope, spec_checks

pytestmark = [pytest.mark.reads("audit-form-templates.md", "index-of-the-loaf-card", "loaf-card-form")]
TEMPLATE = "specs/loaf-card-form-template.md"
BAKERY = {"index-of-the-loaf-card": "specs/index.md", "loaf-card-form": "specs/loaf-card.md"}


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-form-templates.md", "loaf-card-template-in-its-form")
def test_a_template_in_its_form_passes(fixtures):
    placed = BAKERY | {"loaf-card-template-in-its-form": TEMPLATE}
    assert spec_checks.form_template_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, line, message", [
    pytest.param(key, line, message, marks=pytest.mark.reads("audit-form-templates.md", key))
    for key, line, message in [
        ("loaf-card-template-citing-no-form", 1, "a form template whose first placeholder cites no section stating its form"),
        ("loaf-card-template-of-a-rolls-heading", 9, "a heading no part of its form gives: ## Rolls"),
        ("loaf-card-template-of-notes-first", 9, "a heading out of its form's order: ## Loaves"),
        ("loaf-card-template-of-a-shape-field", 10, "a field its record type does not declare: Shape"),
        ("loaf-card-template-of-crust-before-weight", 10, "a field out of its record type's order: Weight"),
    ]
])
def test_a_template_out_of_its_form_is_reported(fixtures, key, line, message):
    found = spec_checks.form_template_findings(scope(fixtures, BAKERY | {key: TEMPLATE}))
    assert [(path, n, m) for _, path, n, m in found] == [(TEMPLATE, line, message)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.reads("audit-form-templates.md", "loaf-card-form-under-a-table-of-ovens")
def test_a_forms_parts_are_read_from_the_table_keyed_by_part_wherever_its_columns_stand(fixtures):
    held = scope(fixtures, BAKERY | {"loaf-card-form-under-a-table-of-ovens": "specs/oven-card.md"})
    assert spec_checks._form_parts(held.root, "specs/oven-card.md", "Loaf Card") == ["# Loaf Card", "## Loaves"]
