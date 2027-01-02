"""The construct checks of a State Machine read across its file: an Effect cell cites an Algorithm or a Decision Table,
a guard tests a fact for one of its Values, each state is among the Values of the fact the machine is recorded in, and
two guards from one state on one trigger never both hold."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § State Machine"
ORDERS = "specs/bakery/orders.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({ORDERS: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order")
def test_a_machine_with_its_effect_guards_and_recorded_states_in_form_passes(fixtures):
    assert findings(fixtures, "bakery-order") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-effect-on-a-fact")
def test_an_effect_citing_no_algorithm_or_decision_table_is_reported(fixtures):
    assert findings(fixtures, "bakery-order-effect-on-a-fact") == [
        (RULE, 18, "an Effect cell citing no Algorithm or Decision Table: `§ Facts`")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-guard-on-a-word")
def test_a_guard_testing_a_fact_for_a_word_outside_its_values_is_reported(fixtures):
    assert findings(fixtures, "bakery-order-guard-on-a-word") == [
        (RULE, 20, "a guard testing crust for a value outside its Values: burnt")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-recorded-without-a-state")
def test_a_state_outside_the_values_of_the_fact_its_machine_is_recorded_in_is_reported(fixtures):
    assert findings(fixtures, "bakery-order-recorded-without-a-state") == [
        (RULE, 14, "a state not among the Values of the fact its machine is recorded in: cancelled")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-overlapping-guards")
def test_two_guards_from_one_state_on_one_trigger_that_can_both_hold_are_reported(fixtures):
    assert findings(fixtures, "bakery-order-overlapping-guards") == [
        (RULE, 19, "two guards from placed on the baker packs it that can both hold")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-state-named-and")
def test_a_state_named_by_the_word_and_is_reported(fixtures):
    assert findings(fixtures, "bakery-order-state-named-and") == [
        (RULE, 11, "a state's name holding a comma or the word and: and")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-guards-joined-by-or")
def test_guards_joined_by_or_over_declared_facts_pass(fixtures):
    assert findings(fixtures, "bakery-order-guards-joined-by-or") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-guards-naming-rolls")
def test_a_guard_joined_by_or_naming_a_fact_nothing_declares_is_reported(fixtures):
    assert findings(fixtures, "bakery-order-guards-naming-rolls") == [
        (RULE, 18, "a name no fact declares: rolls, in the guard loaves = 1 or rolls > 5"),
        (RULE, 19, "a name no fact declares: rolls, in the guard not(loaves = 1 or rolls > 5)")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Declared Construct
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-closed-at-night", "holiday-order-extending-the-bread-order")
def test_an_extending_machine_resting_on_what_its_base_holds_passes(fixtures):
    found, _, _ = constructs.run_checks({ORDERS: fixtures["bakery-order-closed-at-night"],
                                         "specs/bakery/holidays.md": fixtures["holiday-order-extending-the-bread-order"]})
    assert found == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-wrapped-by-backticked-keys")
def test_a_guard_testing_a_closed_sets_key_kept_in_backticks_passes(fixtures):
    assert findings(fixtures, "bakery-order-wrapped-by-backticked-keys") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-wrapped-in-a-crate")
def test_a_guard_testing_a_value_outside_backticked_keys_is_reported(fixtures):
    (_, line, message), = findings(fixtures, "bakery-order-wrapped-in-a-crate")
    assert line == 19 and "crate" in message


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-state-machines.md", "bakery-order-guards-on-a-fact-nothing-declares")
def test_a_choice_guarded_by_a_fact_its_file_neither_declares_nor_reads_is_reported(fixtures):
    said = "a guard naming a fact its file does not declare and its Reads does not cite: loaves"
    assert findings(fixtures, "bakery-order-guards-on-a-fact-nothing-declares") == [(RULE, 18, said), (RULE, 19, said)]
