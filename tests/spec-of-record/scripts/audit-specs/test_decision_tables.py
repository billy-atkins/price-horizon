"""The construct checks of a Decision Table: one row deciding each case, no case left out, a hit policy DMN names,
each cell within its column's values and each Reads item a name and a citation; a condition whose kinds only its
table names, listed for the reading audit; and a table run at run time through the one evaluator the skills share,
deciding each case as the canon writes it and reporting a case it decides by no row or by two."""
import pytest

from audit_set import constructs, layout, spec_text

RULE = "modeling-constructs.md § Constructs § Decision Table"
WATERING = "specs/garden/watering.md"
KINDS = "a condition whose kinds only its table names"


def checked(fixtures, key):
    """-> the findings and the candidates of the construct checks over the fixture `key`, standing as the garden's
    watering file."""
    found, _, candidates = constructs.run_checks({WATERING: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found], candidates


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need")
def test_a_table_deciding_each_case_once_passes(fixtures):
    assert checked(fixtures, "watering-need")[0] == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, line, message", [
    pytest.param(key, line, message, marks=pytest.mark.reads("audit-constructs-decision-tables.md", key))
    for key, line, message in [
        ("watering-need-two-rows-for-clay-in-summer", 16, "a case two rows match, where the hit policy is Unique"),
        ("watering-need-without-sand-in-winter", 13, "a case no row matches: ('sand', 'winter')"),
        ("watering-need-hit-policy-highest", 8, "a Hit Policy that is none of DMN's: Highest"),
        ("watering-need-a-loam-row", 18, "a cell outside its column's values: soil"),
        ("watering-need-reads-rainfall-bare", 7, "a Reads item that is not a name, a colon and a citation: rainfall"),
    ]
])
def test_a_table_out_of_its_checks_is_reported(fixtures, key, line, message):
    assert checked(fixtures, key)[0] == [(RULE, line, message)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "garden-tasks-collected-with-a-why")
def test_a_table_of_another_hit_policy_stating_its_why_passes(fixtures):
    assert checked(fixtures, "garden-tasks-collected-with-a-why")[0] == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "garden-tasks-collected-without-a-why")
def test_a_table_of_another_hit_policy_with_no_why_is_reported(fixtures):
    assert checked(fixtures, "garden-tasks-collected-without-a-why")[0] == [(RULE, 7, "a Collect table with no Why field")]


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-by-questions")
def test_conditions_asked_as_questions_are_not_listed_for_reading(fixtures):
    _, candidates = checked(fixtures, "watering-by-questions")
    assert [c for c in candidates if c[2] == KINDS] == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-by-questions")
def test_a_table_whose_conditions_are_questions_passes(fixtures):
    assert checked(fixtures, "watering-by-questions")[0] == []


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need")
def test_conditions_of_words_only_the_table_names_are_listed_for_reading(fixtures):
    _, candidates = checked(fixtures, "watering-need")
    assert [(line, context) for _, line, pattern, context in candidates if pattern == KINDS] == [
        (7, "§ Watering Need: whether the values of soil hold every kind of case is read, or it is written as the questions defining its kinds"),
        (7, "§ Watering Need: whether the values of season hold every kind of case is read, or it is written as the questions defining its kinds"),
    ]


def table_of(text):
    """-> (its fields' values, its rows each {column: cell}, its conditions) of the one Decision Table a text holds."""
    for _, name, fields, tables, _ in constructs.declarations(text, spec_text.sections(text)):
        if name == "Decision Table":
            values = dict((k, v) for _, k, v in fields)
            header = tables[0]["header"]
            rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"]]
            return values, rows, [c.strip() for c in values["Conditions"].split(",")]


def outcome_of(decided, outputs):
    """-> a decided outcome as the test compares it: None for null, a list of outcomes for every matched row, or one."""
    read = lambda row: tuple(row[o] for o in outputs)
    if decided is constructs.NULL:
        return None
    return [read(r) for r in decided] if isinstance(decided, list) else read(decided)


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key, given, expected", [
    pytest.param(key, given, expected, marks=pytest.mark.reads("audit-constructs-decision-tables.md", key))
    for key, given, expected in [
        ("watering-unique", {"soil": "sand", "season": "winter"}, ("light",)),
        ("watering-default", {"soil": "clay", "season": "summer"}, ("little",)),
        ("shared-task", {"soil": "clay", "season": "winter"}, ("aerate",)),
        ("watering-first", {"soil": "sand", "season": "summer"}, ("heavy",)),
        ("watering-rule-order", {"soil": "sand", "season": "summer"}, [("heavy",), ("light",), ("little",)]),
        ("watering-output-order", {"soil": "sand", "season": "summer"}, [("little",), ("light",), ("heavy",)]),
        ("bed-tasks", {"soil": "clay", "season": "winter"}, [("aerate",), ("mulch",)]),
        ("bed-tasks", {"soil": "sand", "season": "summer"}, None),
        ("frost-tasks", {"frost?": True}, ("cover",)),
        ("frost-tasks", {"frost?": False}, ("water",)),
        ("rainfall-shortfall", {"rainfall": 10, "weekly need": 25}, ("the shortfall",)),
        ("rainfall-shortfall", {"rainfall": 30, "weekly need": 25}, ("none",)),
    ]
])
def test_a_table_decides_as_written(fixtures, key, given, expected):
    values, rows, conditions = table_of(fixtures[key])
    outputs = [column for column in rows[0] if column not in conditions]
    assert outcome_of(constructs.evaluate(values, rows, conditions, outputs, given), outputs) == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-priority")
def test_priority_selects_the_higher_ranked_output_from_overlapping_rows(fixtures):
    fields, rows, conditions = table_of(fixtures["watering-priority"])
    given = {"soil": "clay", "season": "summer"}
    assert constructs.evaluate(fields, rows, conditions, ["water"], given)["water"] == "light"


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key, expected", [
    pytest.param(key, expected, marks=pytest.mark.reads("audit-constructs-decision-tables.md", key))
    for key, expected in [("litres-sum", 5), ("litres-count", 2), ("litres-min", 2), ("litres-max", 3)]
])
def test_a_collect_table_aggregates_the_outcomes_of_the_rows_matched(fixtures, key, expected):
    values, rows, conditions = table_of(fixtures[key])
    assert constructs.evaluate(values, rows, conditions, ["litres"], {"soil": "clay", "season": "winter"}) == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "bed-tasks")
@pytest.mark.parametrize("nullable, expected", [({"soil"}, [("mulch",)]), (set(), None)])
def test_an_absent_fact_meets_any_only_where_its_values_hold_null(fixtures, nullable, expected):
    values, rows, conditions = table_of(fixtures["bed-tasks"])
    decided = constructs.evaluate(values, rows, conditions, ["task"], {"soil": constructs.NULL, "season": "winter"}, nullable)
    assert outcome_of(decided, ["task"]) == expected


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need-two-rows-for-clay-in-summer")
def test_a_case_two_unique_rows_match_is_reported_not_settled_by_order(fixtures):
    values, rows, conditions = table_of(fixtures["watering-need-two-rows-for-clay-in-summer"])
    with pytest.raises(constructs.Overlapping):
        constructs.evaluate(values, rows, conditions, ["water"], {"soil": "clay", "season": "summer"})


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "conflicting-tasks")
def test_two_rows_giving_different_outcomes_under_any_are_reported(fixtures):
    values, rows, conditions = table_of(fixtures["conflicting-tasks"])
    with pytest.raises(constructs.Overlapping):
        constructs.evaluate(values, rows, conditions, ["task"], {"soil": "clay", "season": "winter"})


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-unique")
def test_a_case_no_row_decides_under_a_single_hit_policy_is_reported(fixtures):
    values, rows, conditions = table_of(fixtures["watering-unique"])
    with pytest.raises(constructs.Undecided):
        constructs.evaluate(values, rows, conditions, ["water"], {"soil": "clay", "season": "summer"})


# @canon-spec: specs/methodology/spec-style/markdown.md § Blank Lines
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "blank-lines-leaving-a-heading-above-a-paragraph")
def test_a_case_a_table_run_at_run_time_leaves_undecided_is_reported(fixtures):
    text = fixtures["blank-lines-leaving-a-heading-above-a-paragraph"]
    table, _ = layout.rules(text)
    assert layout.findings(text, table)[0] == (
        "spec-style/markdown.md § Blank Lines", 5, "a case the table of blank lines decides no outcome for: a heading above a paragraph")


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, reported", [
    pytest.param(key, reported, marks=pytest.mark.reads("audit-constructs-decision-tables.md", key))
    for key, reported in [
        ("watering-need-default-output-in-no-form",
         [(5, 'an @ value in no form a date, a time or a duration has: @"often", in the Default Output @"often"')]),
        ("watering-need-default-output-none",
         [(10, "the Default Output field written at its default value, none"), (12, "a case no row matches: ('loam',)")]),
    ]
])
def test_a_default_output_in_no_form_or_none_is_judged_as_written(fixtures, key, reported):
    assert [(line, message) for _, line, message in checked(fixtures, key)[0]] == reported


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need-no-default-and-no-values")
def test_a_table_whose_default_output_is_none_is_listed_for_its_coverage(fixtures):
    _, candidates = checked(fixtures, "watering-need-no-default-and-no-values")
    assert [line for _, line, pattern, _ in candidates if pattern == "coverage the cells do not settle"] == [5]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-ranked-by-two-columns")
def test_a_table_ranked_by_two_outcome_columns_passes(fixtures):
    assert checked(fixtures, "watering-ranked-by-two-columns")[0] == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-ranked-by-two-columns")
def test_rows_rank_by_their_outcome_columns_from_left_to_right(fixtures):
    values, rows, conditions = table_of(fixtures["watering-ranked-by-two-columns"])
    assert constructs.evaluate(values, rows, conditions, ["water", "shade"], {"frost?": True})["water"] == "heavy"


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "rainfall-against-need")
@pytest.mark.parametrize("rainfall, need, bed", [
    (constructs.NULL, constructs.NULL, "met"), (5, constructs.NULL, "unknown"), (25, 25, "met"), (30, 25, "soaked"),
    (10, 25, "unknown")])
def test_a_cell_ending_at_an_absent_fact_gives_what_feel_gives(fixtures, rainfall, need, bed):
    values, rows, conditions = table_of(fixtures["rainfall-against-need"])
    given = {"rainfall": rainfall, "weekly need": need}
    assert constructs.evaluate(values, rows, conditions, ["bed"], given)["bed"] == bed


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "rainfall-in-one-expression")
def test_a_cell_that_is_one_expression_opening_with_not_passes(fixtures):
    assert checked(fixtures, "rainfall-in-one-expression")[0] == []


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Expressions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-constructs-decision-tables.md", key))
    for key in ("watering-need-two-negations", "watering-need-negation-beside-a-test")])
def test_a_negation_among_several_tests_is_reported(fixtures, key):
    assert any(line == 10 and "a not given a string, not a boolean" in message for _, line, message in checked(fixtures, key)[0])


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need-a-number-against-words")
def test_a_cell_of_another_kind_than_its_columns_values_is_reported(fixtures):
    assert checked(fixtures, "watering-need-a-number-against-words")[0] == [(RULE, 14, "a cell outside its column's values: soil")]


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-by-a-depth-other-than-five")
def test_a_negated_cell_is_not_met_by_a_value_of_another_kind(fixtures):
    values, rows, conditions = table_of(fixtures["watering-by-a-depth-other-than-five"])
    assert constructs.evaluate(values, rows, conditions, ["water"], {"depth": 6})["water"] == "light"
    with pytest.raises(constructs.Undecided):
        constructs.evaluate(values, rows, conditions, ["water"], {"depth": "deep"})


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-by-an-instant-with-no-offset")
def test_two_rows_overlapping_on_an_instant_with_no_offset_are_reported(fixtures):
    assert checked(fixtures, "watering-by-an-instant-with-no-offset")[0] == [
        (RULE, 14, "a case two rows match, where the hit policy is Unique")]


@pytest.mark.parametrize("header, computes", [
    ("tier.rate", True), ("tier1.rate", True), ("grower's.rate", True), ("bed 1", False), ("tier1", False)])
def test_a_header_with_a_dot_between_two_words_computes(header, computes):
    assert constructs.computing(header) is computes
