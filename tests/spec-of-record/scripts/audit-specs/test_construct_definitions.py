"""The construct checks' copies of the definitions, held to the file holding the definitions where the texts checked
hold it: a definition's Modifier, Extends and Implements, each table of fields or of members, and each Column | Holds
table, each read against the copy the checks keep, and each Values cell in one of its forms; and the Why field and the
Why column every construct holds from the root and from the Tabular Construct, each admitted in its place on an
instance and reported out of it."""
import pytest

from audit_set import constructs, scope, spec_checks

HOME = "specs/methodology/modeling-constructs.md"
DEFINING = "modeling-constructs.md § Defining Constructs"
CONSTRUCT = "modeling-constructs.md § Constructs § Construct"
DECLARED = "modeling-constructs.md § Constructs § Declared Construct"
ORDERED = "modeling-constructs.md § Constructs § Ordered Construct"
CONFIGURED = "modeling-constructs.md § Constructs § Configured Construct"
DECISION = "modeling-constructs.md § Constructs § Decision Table"
TABULAR = "modeling-constructs.md § Constructs § Tabular Construct"
INHERITANCE = "modeling-constructs.md § Defining Constructs § Inheritance"
MODIFIERS = "modeling-constructs.md § Defining Constructs § Modifiers"
REFERENCES = "modeling-constructs.md § Defining Constructs § References and Names"
MEMBERS = "modeling-constructs.md § Defining Constructs § Interfaces and Members"
DECLARING = "modeling-constructs.md § Defining Constructs § Declaring a Construct"
CONSTRAINT = "modeling-constructs.md § Constructs § Constraint"
STATE_MACHINE = "modeling-constructs.md § Constructs § State Machine"
BASIC = "modeling-constructs.md § Constructs § Basic Table"
BEDS = "specs/garden/beds.md"
ALLOTMENTS = "specs/garden/allotments.md"
CANON_WATERING = "specs/methodology/watering.md"
WATERING = "specs/garden/watering.md"
BOATS = "docs/boats.md"
TIDE_RECORDS = "docs/tide-records.md"
REGISTER = "specs/methodology/external-references.md"


def held_to_home(fixtures, key, rule):
    """-> (line, message) of each finding of `rule` the construct checks give with the fixture `key` standing as the
    file holding the definitions."""
    found, _, _ = constructs.run_checks({HOME: fixtures[key]})
    return [(line, message) for r, _, line, message in found if r == rule]


def instance_findings(fixtures, key, path):
    """-> (rule, line, message) of each finding the construct checks give the fixture `key` standing at `path`, read
    with the canon's definitions."""
    found, _, _ = constructs.run_checks({path: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-defining-and-construct")
def test_a_definitions_fields_and_its_modifier_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-defining-and-construct", DEFINING) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, line, message", [
    pytest.param(key, line, message, marks=pytest.mark.reads("audit-constructs-definitions.md", key))
    for key, line, message in [
        ("garden-forms-implements-required", 11, "the fields table's row ('Implements', 'true', '', 'text') differs from the script's copy ('Implements', 'false', 'none', 'text')"),
        ("garden-forms-construct-without-a-modifier", 15, "the definition of § Constructs § Construct reads (None, (), ()), the script's copy ('Abstract', (), ())"),
    ]
])
def test_a_definitions_fields_or_its_modifier_out_of_step_with_the_copy_is_reported(fixtures, key, line, message):
    assert held_to_home(fixtures, key, DEFINING) == [(line, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-defining-and-construct")
def test_a_table_of_fields_columns_and_values_cells_in_their_forms_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-defining-and-construct", CONSTRUCT) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, line, message", [
    pytest.param(key, line, message, marks=pytest.mark.reads("audit-constructs-definitions.md", key))
    for key, line, message in [
        ("garden-forms-construct-columns-without-holds", 11, "a Construct Column | Holds table giving ['Field', 'Required', 'Default Value', 'Values'], "
     "where the script's copy gives ['Field', 'Required', 'Default Value', 'Values', 'Holds']"),
        ("garden-forms-implements-values-in-words", 11, "a Values cell in none of its forms: the names of some beds"),
    ]
])
def test_a_table_of_fields_columns_or_a_values_cell_out_of_its_form_is_reported(fixtures, key, line, message):
    assert held_to_home(fixtures, key, CONSTRUCT) == [(line, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-declared-construct")
def test_declared_constructs_members_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-declared-construct", DECLARED) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-declared-construct-extends-required")
def test_declared_constructs_members_out_of_step_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-declared-construct-extends-required", DECLARED) == [
        (14, "the fields table's row ('Extends', 'true', '', 'text') differs from the script's copy ('Extends', 'false', 'none', 'text')")]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-declared-construct")
def test_an_interfaces_members_specified_as_the_copy_gives_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-declared-construct", MEMBERS) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-declared-construct-extends-by-definition")
def test_an_interfaces_member_specified_otherwise_than_the_copy_is_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-declared-construct-extends-by-definition", MEMBERS) == [
        (11, "the members of § Constructs § Declared Construct Specified By ('Instance', 'Definition'), "
             "the script's copy ('Instance', 'Instance')")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-ordered-construct")
def test_ordered_constructs_members_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-ordered-construct", ORDERED) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Ordered Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-ordered-construct-order-optional")
def test_ordered_constructs_members_out_of_step_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-ordered-construct-order-optional", ORDERED) == [
        (13, "the fields table's row ('Order', 'false', 'any', 'text') differs from the script's copy "
             "('Order', 'where the construct leaves open the order it takes its inputs or gives its results in', '', 'text')")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-configured-construct")
def test_configured_constructs_members_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-configured-construct", CONFIGURED) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-configured-construct-held-in-required")
def test_configured_constructs_members_out_of_step_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-configured-construct-held-in-required", CONFIGURED) == [
        (13, "the fields table's row ('Held In', 'true', '', 'text') differs from the script's copy ('Held In', 'false', 'none', 'text')")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-decision-table-fields")
def test_a_decision_tables_fields_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-decision-table-fields", DECISION) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-decision-table-hit-policy-first")
def test_a_decision_tables_fields_out_of_step_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-decision-table-hit-policy-first", DECISION) == [
        (11, "the fields table's row ('Hit Policy', 'false', 'First', '`§ Constructs § Decision Table`') differs from the script's copy "
             "('Hit Policy', 'false', 'Unique', '`§ Constructs § Decision Table`')")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-tabular-columns")
def test_each_tabular_constructs_columns_in_step_with_the_copy_pass(fixtures):
    assert held_to_home(fixtures, "garden-forms-tabular-columns", TABULAR) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-tabular-columns-decision-table-unnamed")
def test_a_tabular_constructs_columns_out_of_step_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-tabular-columns-decision-table-unnamed", TABULAR) == [
        (86, "a Decision Table Column | Holds table giving [], where the script's copy gives ['Name']")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-tabular-columns-why-named-note")
def test_a_tabular_constructs_why_column_out_of_step_with_the_copy_is_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-tabular-columns-why-named-note", TABULAR) == [
        (15, "a Tabular Construct Column | Holds table giving ['Note'], where the script's copy gives ['Why']")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "garden-bed-watering-why-after-its-fields")
def test_a_why_after_a_constructs_other_fields_and_a_why_annotation_closing_its_table_pass(fixtures):
    assert instance_findings(fixtures, "garden-bed-watering-why-after-its-fields", BEDS) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-bed-watering-why-before-its-fields")
def test_a_why_before_a_constructs_other_fields_is_reported_for_its_order(fixtures):
    assert instance_findings(fixtures, "garden-bed-watering-why-before-its-fields", BEDS) == [
        (DECLARING, 7, "a Decision Table gives its fields out of order: the construct gives them as Conditions, Annotations, Why")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-bed-watering-why-annotation-before-another")
def test_a_decision_tables_why_annotation_before_another_is_reported(fixtures):
    assert instance_findings(fixtures, "garden-bed-watering-why-annotation-before-another", BEDS) == [
        (TABULAR, 11, "a Decision Table's Why annotation that does not close its table")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes("--check-scope", "specs/methodology/" + TABULAR)
@pytest.mark.parametrize("key, path", [
    pytest.param(key, path, marks=[pytest.mark.passes("specs/methodology/" + construct),
                 pytest.mark.reads("audit-constructs-definitions.md", key)])
    for key, path, construct in [
        ("allotment-rules-with-a-why-column", ALLOTMENTS, CONSTRAINT),
        ("bed-season-with-a-why-column-transitions", BEDS, STATE_MACHINE),
    ]
])
def test_a_why_column_closing_a_constraints_or_a_transitions_table_a_cell_blank_passes(fixtures, key, path):
    assert instance_findings(fixtures, key, path) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "allotment-rules-with-a-why-column-and-an-unfinished-rule")
def test_a_constraint_closing_with_a_why_column_has_its_rules_read(fixtures):
    assert instance_findings(fixtures, "allotment-rules-with-a-why-column-and-an-unfinished-rule", ALLOTMENTS) == [
        (CONSTRAINT, 28, "a rule: an expression in no form FEEL has: no FEEL expression at: the end"),
        (CONSTRAINT, 29, "a rule: a name no fact declares: rainfall"),
        (CONSTRAINT, 30, "an Applies To that is neither `always` nor `after` or `before` a reference: weekly")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("key, path, finding", [
    pytest.param(key, path, finding, marks=[pytest.mark.reports("--check-scope", "specs/methodology/" + finding[0]),
                 pytest.mark.reads("audit-constructs-definitions.md", key)])
    for key, path, finding in [
        ("allotment-rules-with-a-why-column-before-another", ALLOTMENTS, (TABULAR, 26, "a Constraint's table gives Why, a column its form does not take")),
        ("bed-season-with-why-columns", BEDS, (STATE_MACHINE, 26, "a Trigger Classes table gives Why, a column its form does not take")),
        ("bed-waterings-held-without-a-why", WATERING, (CONFIGURED, 14, "a Held In fact whose context's entries are not the table's columns: ['soil', 'water'] against ['soil', 'water', 'Why']")),
    ]
])
def test_a_why_column_out_of_its_place_is_reported(fixtures, key, path, finding):
    assert instance_findings(fixtures, key, path) == [finding]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Configured Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Tabular Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "bed-waterings-held-with-a-why")
def test_a_configured_decision_tables_why_annotation_its_data_holds_passes(fixtures):
    assert instance_findings(fixtures, "bed-waterings-held-with-a-why", WATERING) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "visiting-boats-table-with-a-why")
def test_a_basic_table_whose_why_closes_its_opening_fields_passes(fixtures):
    held = scope(fixtures, {"visiting-boats-table-with-a-why": BOATS})
    assert spec_checks.table_findings(BOATS, held.text_of[BOATS], held) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "visiting-boats-table-with-a-why-naming-curlew-twice")
def test_a_basic_table_whose_why_closes_its_opening_fields_keeps_its_key_checked(fixtures):
    held = scope(fixtures, {"visiting-boats-table-with-a-why-naming-curlew-twice": BOATS})
    assert spec_checks.table_findings(BOATS, held.text_of[BOATS], held) == [
        (BASIC, 12, "two rows sharing their key: ('Curlew',)")]


# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "harborml-mapping-with-a-why")
@pytest.mark.reads("audit-tables.md", "register-of-harborml")
def test_a_mapping_whose_last_opening_line_is_its_why_passes_the_mapping_check(fixtures):
    held = scope(fixtures, {"register-of-harborml": REGISTER, "harborml-mapping-with-a-why": TIDE_RECORDS})
    assert spec_checks.mapping_table_findings(TIDE_RECORDS, held.text_of[TIDE_RECORDS], held) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "harborml-mapping-with-a-why")
@pytest.mark.reads("audit-tables.md", "register-of-harborml")
def test_a_mapping_whose_last_opening_line_is_its_why_passes_the_table_check(fixtures):
    held = scope(fixtures, {"register-of-harborml": REGISTER, "harborml-mapping-with-a-why": TIDE_RECORDS})
    assert spec_checks.table_findings(TIDE_RECORDS, held.text_of[TIDE_RECORDS], held) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Inheritance
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
@pytest.mark.action("--check-scope")
@pytest.mark.passes("--check-scope")
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-a-table-extending-a-form")
@pytest.mark.parametrize("rule", [
    pytest.param(rule, marks=pytest.mark.passes("specs/methodology/" + rule)) for rule in (INHERITANCE, MODIFIERS)])
def test_a_definition_of_a_known_modifier_extending_one_before_it_passes(fixtures, rule):
    assert held_to_home(fixtures, "garden-forms-a-table-extending-a-form", rule) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Inheritance
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-a-table-extending-nothing")
def test_a_definition_extending_nothing_is_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-a-table-extending-nothing", INHERITANCE) == [
        (11, "a definition but Construct and an interface extending none: Tabular Construct")]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-a-table-of-another-modifier")
def test_a_modifier_that_is_neither_abstract_nor_interface_is_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-a-table-of-another-modifier", MODIFIERS) == [
        (11, "a Modifier neither Abstract nor Interface: Partial")]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § References and Names
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-definitions.md", "watering-rules-under-a-cited-definition")
def test_a_construct_field_citing_a_definition_an_instance_may_declare_passes(fixtures):
    assert instance_findings(fixtures, "watering-rules-under-a-cited-definition", CANON_WATERING) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § References and Names
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "watering-rules-under-a-bare-construct-name")
def test_a_canon_construct_field_giving_a_bare_name_is_reported(fixtures):
    assert instance_findings(fixtures, "watering-rules-under-a-bare-construct-name", CANON_WATERING) == [
        (REFERENCES, 7, "a Construct field that is no citation of its construct's definition, locally qualified: Constraint")]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Modifiers
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "watering-rules-under-an-abstract-definition")
def test_a_construct_field_citing_an_abstract_definition_is_reported(fixtures):
    assert instance_findings(fixtures, "watering-rules-under-an-abstract-definition", CANON_WATERING) == [
        (MODIFIERS, 7, "a Construct field naming an abstract definition, which no instance declares: Tabular Construct")]


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Inheritance
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-definitions.md", "garden-forms-an-interface-repeating-a-member")
def test_an_interface_repeating_a_member_it_inherits_is_reported(fixtures):
    assert held_to_home(fixtures, "garden-forms-an-interface-repeating-a-member", INHERITANCE) == [
        (22, "a field § Constructs § Declared Construct gives, given again by Ordered Construct: Extends")]
