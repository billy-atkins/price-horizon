"""The audit's check of a form template, the specifications' or a skill's: its first placeholder cites the section
stating its form, each heading it lays out is one of that form's parts, in their order, and each field it lays out for
a record type is a field the type declares, in the type's order."""
import pytest

from audit_set import scope, spec_checks
import spec_rules._coverage as spec_checks_coverage

TEMPLATE = "specs/loaf-card-form-template.md"
SKILLS_TEMPLATE = ".ai/skills/bake-bread/references/loaf-card-form-template.md"
BAKERY = {"index-of-the-loaf-card": "specs/index.md", "loaf-card-form": "specs/loaf-card.md"}


# @canon-spec: specs/methodology/rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-form-templates.md", "index-of-the-loaf-card", "loaf-card-form", "loaf-card-template-in-its-form")
def test_a_template_in_its_form_passes(fixtures):
    placed = BAKERY | {"loaf-card-template-in-its-form": TEMPLATE}
    assert spec_checks.form_template_findings(scope(fixtures, placed)) == []


# @canon-spec: specs/methodology/rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-form-templates.md", "index-of-the-loaf-card", "loaf-card-form")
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


# @canon-spec: specs/methodology/rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-skill-form.md", "bread-skill-holding-a-card-form", "registry-of-a-bread-skill")
@pytest.mark.parametrize("key, expected", [
    pytest.param("loaf-card-template-citing-the-bread-skill", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-form-templates.md", "loaf-card-template-citing-the-bread-skill")]),
    pytest.param("loaf-card-template-of-notes-citing-the-bread-skill",
        [(SKILLS_TEMPLATE, 5, "a heading no part of its form gives: ## Notes")], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-form-templates.md", "loaf-card-template-of-notes-citing-the-bread-skill")]),
])
def test_a_skills_template_is_held_to_the_form_its_skill_gives(fixtures, key, expected):
    placed = {"registry-of-a-bread-skill": "specs/methodology/skills/registered-skills.md",
              "bread-skill-holding-a-card-form": ".ai/skills/bake-bread/SKILL.md", key: SKILLS_TEMPLATE}
    assert [f[1:] for f in spec_checks.form_template_findings(scope(fixtures, placed))] == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
@pytest.mark.reads("audit-form-templates.md", "index-of-the-loaf-card", "loaf-card-form", "loaf-card-form-under-a-table-of-ovens")
def test_a_forms_parts_are_read_from_the_table_keyed_by_part_wherever_its_columns_stand(fixtures):
    held = scope(fixtures, BAKERY | {"loaf-card-form-under-a-table-of-ovens": "specs/oven-card.md"})
    parts, _ = spec_checks_coverage._form_parts(held.root, "specs/oven-card.md", "Loaf Card")
    assert parts == ["# Loaf Card", "## Loaves"]


# @canon-spec: specs/methodology/rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-form-templates.md", "index-of-the-loaf-card")
@pytest.mark.parametrize("form, template, expected", [
    pytest.param(form, template, expected, id=template, marks=[
        pytest.mark.reports if expected else pytest.mark.passes, pytest.mark.reads("audit-form-templates.md", form, template)])
    for form, template, expected in [
        ("oven-log-form-keyed-by-form", "oven-log-template", []),
        ("oven-log-form-keyed-by-form", "oven-log-template-of-an-odor", [
            (4, "a field no part of its form gives: **Odor:**"), (16, "a heading no part of its form gives: ### Crumbs")]),
        ("oven-log-form-keyed-by-section", "oven-log-template-of-sections", []),
        ("oven-log-form-keyed-by-section", "oven-log-template-of-sections-reversed", [
            (9, "a heading out of its form's order: ## Loads")]),
        ("oven-log-form-keyed-by-field", "oven-log-template-of-fields", []),
        ("oven-log-form-keyed-by-field", "oven-log-template-of-fields-reversed", [
            (4, "a field out of its form's order: **Baker:**")]),
        ("oven-log-form-without-its-table", "oven-log-template-of-no-table", [
            (3, "a form template citing a section that holds no table of its form's parts: specs/loaf-card.md § Oven Log")]),
    ]
])
def test_a_template_is_held_to_its_forms_table_of_parts_whatever_keys_it(fixtures, form, template, expected):
    placed = {"index-of-the-loaf-card": "specs/index.md", form: "specs/loaf-card.md", template: TEMPLATE}
    found = spec_checks.form_template_findings(scope(fixtures, placed))
    assert [(n, m) for _, _, n, m in found] == expected
