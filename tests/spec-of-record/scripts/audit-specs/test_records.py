"""The audit's checks of records and fields: a record section titled with a declared type's name, standing where its
type places it and holding records of its type's fields; and each field keyed as a form declares, where that form
places it."""
import pytest

from audit_set import constructs, messages, scope, spec_checks

DUES = "specs/dues.md"
APPLICATION = {"index-of-a-layered-harbor-guide": "specs/index.md", "index-of-the-harbor-application": "specs/application/index.md",
               "index-of-the-harbor-product": "specs/application/product/index.md"}
QUESTION = "specs/methodology/spec-placement/open-question.md § Open Question"
RECORD = "specs/methodology/modeling-constructs.md § Constructs § Record Form"


def harbor(fixtures, key):
    """-> the scope of a harbor's project: its guide, and the fixture `key` as its dues."""
    return scope(fixtures, {"index-of-a-harbor-dues-guide": "specs/index.md", key: DUES})


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-records.md", "dues-with-open-questions-last")
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_a_record_section_of_its_type_in_its_place_passes(fixtures):
    held = harbor(fixtures, "dues-with-open-questions-last")
    assert spec_checks.record_form_findings(DUES, held.text_of[DUES], held) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("key, rule, line, message", [
    pytest.param(key, rule, line, message, id=key, marks=[pytest.mark.reads("audit-records.md", key),
                                                  pytest.mark.reports("--check-scope", rule)])
    for key, rule, line, message in [
        ("dues-with-open-questions-first", QUESTION, 3, "the Open Questions section is not its file's last top-level section"),
        ("dues-with-an-open-question-of-no-impacts", QUESTION, 10, "a record without the field its type requires: Impacts"),
        ("dues-with-moorings-let", RECORD, 3, "a record section titled with no declared type's Plural Name: Moorings Let"),
    ]
])
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_a_record_section_out_of_its_type_is_reported(fixtures, key, rule, line, message):
    held = harbor(fixtures, key)
    findings = spec_checks.record_form_findings(DUES, held.text_of[DUES], held)
    assert [(source.removeprefix("specs/methodology/"), n, text) for source, n, text in findings] == [
        (rule.removeprefix("specs/methodology/"), line, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Fields
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-records.md", "dues-with-open-questions-last")
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_fields_each_in_their_place_pass(fixtures):
    held = harbor(fixtures, "dues-with-open-questions-last")
    assert spec_checks.field_place_findings(DUES, held.text_of[DUES], held) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    pytest.param(key, message, marks=pytest.mark.reads("audit-records.md", key))
    for key, message in [
        ("dues-with-a-tide-height", "a field whose key no form declares: Tide Height"),
        ("dues-with-a-caption", "the Caption field outside the place its form gives it"),
    ]
])
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_a_field_out_of_its_place_is_reported(fixtures, key, message):
    held = harbor(fixtures, key)
    findings = spec_checks.field_place_findings(DUES, held.text_of[DUES], held)
    assert [(rule.removeprefix("specs/methodology/"), n, detail) for rule, n, detail in findings] == [
        ("modeling-constructs.md § Fields", 7, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("key, expected", [
    pytest.param("quay-height", [], marks=[pytest.mark.passes, pytest.mark.reads("audit-records.md", "quay-height")]),
    pytest.param("quay-height-without-type", ["a record without the field its type requires: Type"],
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-records.md", "quay-height-without-type")]),
])
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_fact_record_requires_its_type(fixtures, key, expected):
    held = harbor(fixtures, key)
    assert messages(spec_checks.record_form_findings(DUES, held.text_of[DUES], held)) == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-records.md", "mooring-field-defaults")
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_default_corrections_match_each_fields_requirement(fixtures):
    held = harbor(fixtures, "mooring-field-defaults")
    found, _, _ = constructs.run_checks({DUES: held.text_of[DUES]})
    rule = "modeling-constructs.md § Constructs § Record Form"
    assert found == [
        (rule, DUES, 12, "a Default Value given for a required field: Boat"),
        (rule, DUES, 13, "a Default Value given for a required field: Owner"),
        (rule, DUES, 14, "an empty Default Value for an optional field: Note"),
    ]


# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("key, expected", [
    pytest.param("harbor-chart-standard", [], marks=[pytest.mark.passes, pytest.mark.reads("audit-records.md", "harbor-chart-standard")]),
    pytest.param("harbor-chart-standard-without-title", ["a record without the field its type requires: Title"],
                 marks=[pytest.mark.reports, pytest.mark.reads("audit-records.md", "harbor-chart-standard-without-title")]),
])
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")
def test_external_reference_record_requires_its_title(fixtures, key, expected):
    held = harbor(fixtures, key)
    assert messages(spec_checks.record_form_findings(DUES, held.text_of[DUES], held)) == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide", "mooring-type-titled-with-the")
def test_a_record_types_section_titled_with_an_article_is_reported(fixtures):
    assert [f[1:] for f in harbor(fixtures, "mooring-type-titled-with-the").construct_found] == [
        (DUES, 5, "a record type's section titled other than with the type's name, bare: The Mooring")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide", "guest-mooring-in-a-block-without-its-berth")
def test_a_blocks_type_holds_the_fields_of_the_type_it_extends(fixtures):
    held = harbor(fixtures, "guest-mooring-in-a-block-without-its-berth")
    assert [f[1:] for f in spec_checks.record_form_findings(DUES, held.text_of[DUES], held)] == [
        (29, "a record without the field its type requires: Berth")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-records.md", "mooring-type-with-records-in-a-block")
@pytest.mark.parametrize("path, indexes, expected", [
    pytest.param(DUES, {"index-of-a-harbor-dues-guide": "specs/index.md"}, [], id="a-type-of-the-canon", marks=[pytest.mark.passes,
        pytest.mark.reads("audit-records.md", "index-of-a-harbor-dues-guide")]),
    pytest.param("specs/application/product/moorings.md", APPLICATION, [
        (14, "a record section titled with no declared type's Plural Name: Moorings")], id="a-type-of-the-application",
        marks=[pytest.mark.reports, pytest.mark.reads("audit-layered-indexes.md", *APPLICATION)]),
])
def test_a_blocks_records_take_the_canons_types_and_none_of_the_applications(fixtures, path, indexes, expected):
    held = scope(fixtures, {**indexes, "mooring-type-with-records-in-a-block": path})
    assert [f[1:] for f in spec_checks.record_form_findings(path, held.text_of[path], held)] == expected
