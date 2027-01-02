"""The reading of FEEL expressions: a type `instance of` names, a name opening with no word FEEL keeps, a part a path
names on a date, and a call giving a function, FEEL's own or the canon's, what it takes; and the copies the checks
keep of FEEL's kept words, its built-in functions and the canon's functions, each held to its table where the texts
checked hold the file it stands in."""
import json

import pytest

import expressions
from audit_set import constructs, messages

HOME = "specs/methodology/expressions.md"
FEEL = "expressions.md § Expressions § FEEL"


def checked(fixtures, key):
    """-> (kind, problems) of the fixture's expression, the bakery's facts in scope."""
    return expressions.check(fixtures[key], json.loads(fixtures["bakery-facts-in-scope"]))


def held_to_home(fixtures, key, rule):
    """-> the messages of the construct checks over the fixture placed at the file the copies are held to, of one rule."""
    found, _, _ = constructs.run_checks({HOME: fixtures[key]})
    return messages(found, rule)


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "pickup-day-instance-of-date")
def test_instance_of_a_type_feel_names_passes(fixtures):
    assert checked(fixtures, "pickup-day-instance-of-date") == ("boolean", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "pickup-day-instance-of-loaf")
def test_instance_of_a_type_feel_does_not_name_is_reported(fixtures):
    assert checked(fixtures, "pickup-day-instance-of-loaf") == ("boolean", ["no type FEEL names: loaf"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "loaves-in-stock-and-one")
def test_a_name_holding_a_kept_word_after_its_first_passes(fixtures):
    assert checked(fixtures, "loaves-in-stock-and-one") == ("number", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "loaves-in-stock-within-a-loop-of-loaves")
def test_a_fact_wins_over_a_shorter_name_a_loop_binds(fixtures):
    assert checked(fixtures, "loaves-in-stock-within-a-loop-of-loaves")[1] == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "in-stock-and-one")
def test_a_name_opening_with_a_kept_word_is_reported(fixtures):
    assert checked(fixtures, "in-stock-and-one") == (
        None, ["an expression in no form FEEL has: a name opening with a word FEEL keeps: in"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-tables.md", "kept-words-listed-whole")
def test_kept_words_listed_as_the_copy_holds_them_pass(fixtures):
    assert held_to_home(fixtures, "kept-words-listed-whole", f"{FEEL} § Names") == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-tables.md", "kept-words-listed-with-unless")
def test_kept_words_listed_out_of_sync_with_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "kept-words-listed-with-unless", f"{FEEL} § Names") == [
        "a word FEEL keeps the script's copy does not hold: unless",
        "a word the script keeps the file does not list: satisfies"]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-tables.md", "kept-words-listed-with-every-before-else")
def test_kept_words_listed_in_another_order_than_the_copy_are_reported(fixtures):
    assert held_to_home(fixtures, "kept-words-listed-with-every-before-else", f"{FEEL} § Names") == [
        "a word FEEL keeps out of the order of the script's copy: every"]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-tables.md", "kept-words-shown-only-in-an-example")
def test_example_cannot_supply_a_missing_declaration(fixtures):
    text = fixtures["kept-words-shown-only-in-an-example"]
    section_line = text.splitlines().index("#### Names") + 1
    assert expressions.keyword_findings(text) == [
        (section_line, "expected one declaration of Kept Word in Expressions § FEEL § Names")]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "pickup-day-month")
def test_a_part_a_date_holds_passes(fixtures):
    assert checked(fixtures, "pickup-day-month") == ("number", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "pickup-day-hour")
def test_a_part_a_date_does_not_hold_is_reported(fixtures):
    assert checked(fixtures, "pickup-day-hour") == (None, ["a date holding no part named hour"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "one-to-five-start")
def test_a_part_a_range_holds_passes(fixtures):
    assert checked(fixtures, "one-to-five-start") == ("number", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "one-to-five-length")
def test_a_part_a_range_does_not_hold_is_reported(fixtures):
    assert checked(fixtures, "one-to-five-length") == (None, ["a range holding no part named length"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "crust-length")
def test_a_built_in_call_given_what_it_takes_passes(fixtures):
    assert checked(fixtures, "crust-length") == ("number", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "crust-length-of-two")
def test_a_built_in_call_given_more_than_it_takes_is_reported(fixtures):
    assert checked(fixtures, "crust-length-of-two") == (
        "number", ["a call giving string length 2 arguments, which it does not take"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-tables.md", "built-in-functions-listed-whole")
def test_built_in_functions_tabled_as_the_copy_holds_them_pass(fixtures):
    assert held_to_home(fixtures, "built-in-functions-listed-whole", f"{FEEL} § Its Functions") == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-tables.md", "built-in-functions-counting-in-words")
def test_a_built_in_function_tabled_out_of_step_with_the_copy_is_reported(fixtures):
    assert held_to_home(fixtures, "built-in-functions-counting-in-words", f"{FEEL} § Its Functions") == [
        "a function row the script's copy does not hold: ['count', 'list', 'string']",
        "a function row the table does not hold, of the script's copy: ['count', 'list', 'number']"]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "pickup-month-end")
def test_a_canon_function_call_given_what_it_takes_passes(fixtures):
    assert checked(fixtures, "pickup-month-end") == ("date", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, problem", [
    pytest.param(key, problem, marks=pytest.mark.reads("audit-feel-expressions.md", key))
    for key, problem in [
        ("pickup-day-two-business-days-on", "a call giving add business days 2 arguments, which it does not take"),
        ("pickup-day-adjusted-sideways", "a call giving adjust's convention a value it is not held to: SIDEWAYS"),
    ]
])
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope")
def test_a_canon_function_call_given_what_it_does_not_take_is_reported(fixtures, key, problem):
    assert checked(fixtures, key) == ("date", [problem])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-tables.md", "calendar-functions-listed-whole")
def test_canon_functions_tabled_as_the_copy_holds_them_pass(fixtures):
    assert held_to_home(fixtures, "calendar-functions-listed-whole", f"{FEEL} § The Canon's Functions") == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-tables.md", "calendar-functions-without-adjust")
def test_a_canon_function_left_out_of_its_table_is_reported(fixtures):
    assert held_to_home(fixtures, "calendar-functions-without-adjust", f"{FEEL} § The Canon's Functions") == [
        "a function row the table does not hold, of the script's copy: ['adjust', 'day: date, convention: string, "
        "calendar: context<weekend: list<number>, holidays: list<date>>', 'date', '`convention`: `\"FOLLOWING\"`, "
        "`\"MODFOLLOWING\"`, `\"PRECEDING\"`, `\"MODPRECEDING\"`, `\"NONE\"`']"]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Expressions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope")
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-feel-expressions.md", key))
    for key in ("rye-crust-and-loaves-above-five", "rye-crust-and-a-list-of-one-yes")])
def test_a_yes_or_no_on_each_side_of_an_and_passes(fixtures, key):
    assert checked(fixtures, key) == ("boolean", [])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Expressions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope")
@pytest.mark.parametrize("key, given", [
    pytest.param(key, given, marks=pytest.mark.reads("audit-feel-expressions.md", key))
    for key, given in (("rye-crust-and-a-range", "range"), ("rye-crust-and-a-list-of-loaves", "list"))])
def test_a_side_of_an_and_that_is_no_yes_or_no_is_reported(fixtures, key, given):
    assert checked(fixtures, key) == ("boolean", [f"an and given a {given} of number, not a boolean"])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "loaves-from-one-to-five-or-above-ten")
def test_a_cell_of_unary_tests_passes(fixtures):
    assert expressions.check_tests(fixtures["loaves-from-one-to-five-or-above-ten"], {}, "number") == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "loaves-from-one-to-five-or-above-nothing")
def test_a_cell_in_no_form_of_unary_tests_is_reported(fixtures):
    (problem,) = expressions.check_tests(fixtures["loaves-from-one-to-five-or-above-nothing"], {}, "number")
    assert problem.startswith("a cell in no form FEEL has: ")


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope")
@pytest.mark.parametrize("key, where", [
    pytest.param(key, where, marks=pytest.mark.reads("audit-feel-expressions.md", key))
    for key, where in (("null-and-loaves", "an and"), ("loaves-or-null-in-parentheses", "an or"), ("not-null", "a not"),
                       ("if-null", "an if's condition"), ("some-loaf-satisfies-null", "a quantifier's test"))])
def test_a_null_where_a_yes_or_no_is_read_is_reported(fixtures, key, where):
    assert checked(fixtures, key)[1] == [f"{where} given a null, not a boolean"]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-feel-expressions.md", "bakery-facts-in-scope", "loaves-equal-to-null")
def test_a_comparison_with_null_passes_as_a_side_of_an_and(fixtures):
    assert checked(fixtures, "loaves-equal-to-null") == ("boolean", [])
