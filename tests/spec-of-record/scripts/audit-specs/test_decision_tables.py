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


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need")
def test_a_table_deciding_each_case_once_passes(fixtures):
    assert checked(fixtures, "watering-need")[0] == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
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


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "garden-tasks-collected-with-a-why")
def test_a_table_of_another_hit_policy_stating_its_why_passes(fixtures):
    assert checked(fixtures, "garden-tasks-collected-with-a-why")[0] == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "garden-tasks-collected-without-a-why")
def test_a_table_of_another_hit_policy_with_no_why_is_reported(fixtures):
    assert checked(fixtures, "garden-tasks-collected-without-a-why")[0] == [(RULE, 7, "a Collect table with no Why field")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-by-questions")
def test_conditions_asked_as_questions_are_not_listed_for_reading(fixtures):
    found, candidates = checked(fixtures, "watering-by-questions")
    assert found == [] and [c for c in candidates if c[2] == KINDS] == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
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


WATER = [{"soil": 'not("clay")', "season": "winter", "water": "light"},
         {"soil": 'not("clay")', "season": "summer", "water": "heavy"}]
MOST = [{"soil": "sand", "season": "-", "water": "heavy"},
        {"soil": "-", "season": "summer", "water": "light"},
        {"soil": "-", "season": "-", "water": "little"}]
TASKS = [{"soil": "clay", "season": "-", "task": "aerate"}, {"soil": "-", "season": "winter", "task": "mulch"}]
SAME = [{"soil": "clay", "season": "-", "task": "aerate"}, {"soil": "-", "season": "winter", "task": "aerate"}]
LITRES = [{"soil": "clay", "season": "-", "litres": "2"}, {"soil": "-", "season": "winter", "litres": "3"}]
SOIL_SEASON = ["soil", "season"]


def outcome_of(decided, outputs):
    """-> a decided outcome as the test compares it: None for null, a list of outcomes for every matched row, or one."""
    read = lambda row: tuple(row[o] for o in outputs)
    if decided is constructs.NULL:
        return None
    return [read(r) for r in decided] if isinstance(decided, list) else read(decided)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("values, rows, given, outcome", [
    # under Unique, a row testing by not(...) decides the case it matches
    ({}, WATER, {"soil": "sand", "season": "winter"}, ("light",)),
    # a case no row matches takes the Default Output
    ({"Default Output": "little"}, WATER, {"soil": "clay", "season": "summer"}, ("little",)),
    # under Any, the one outcome the matched rows share
    ({"Hit Policy": "Any"}, SAME, {"soil": "clay", "season": "winter"}, ("aerate",)),
    # under Priority, the matched row whose outcome stands first in the Output Values
    ({"Hit Policy": "Priority", "Output Values": 'water: "heavy", "light", "little"'}, MOST, {"soil": "clay", "season": "summer"}, ("light",)),
    # under First, the first matched row in the table's order
    ({"Hit Policy": "First"}, MOST, {"soil": "sand", "season": "summer"}, ("heavy",)),
    # under Rule order, every matched row in the table's order
    ({"Hit Policy": "Rule order"}, MOST, {"soil": "sand", "season": "summer"}, [("heavy",), ("light",), ("little",)]),
    # under Output order, every matched row in the order of the Output Values
    ({"Hit Policy": "Output order", "Output Values": 'water: "little", "light", "heavy"'}, MOST, {"soil": "sand", "season": "summer"},
     [("little",), ("light",), ("heavy",)]),
    # under Collect, every matched row, and null where no row applies
    ({"Hit Policy": "Collect", "Order": "any"}, TASKS, {"soil": "clay", "season": "winter"}, [("aerate",), ("mulch",)]),
    ({"Hit Policy": "Collect", "Order": "any"}, TASKS, {"soil": "sand", "season": "summer"}, None),
])
def test_a_table_run_at_run_time_decides_as_written(values, rows, given, outcome):
    outputs = [c for c in rows[0] if c not in SOIL_SEASON]
    assert outcome_of(constructs.evaluate(values, rows, SOIL_SEASON, outputs, given), outputs) == outcome


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("policy, outcome", [("Collect sum", 5), ("Collect count", 2), ("Collect min", 2), ("Collect max", 3)])
def test_an_aggregating_collect_gives_its_aggregate_of_the_matched_rows(policy, outcome):
    given = {"soil": "clay", "season": "winter"}
    assert constructs.evaluate({"Hit Policy": policy}, LITRES, SOIL_SEASON, ["litres"], given) == outcome


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("nullable, outcome", [({"soil"}, [TASKS[1]]), (set(), constructs.NULL)])
def test_an_absent_fact_meets_any_only_where_its_values_hold_null(nullable, outcome):
    given = {"soil": constructs.NULL, "season": "winter"}
    assert constructs.evaluate({"Hit Policy": "Collect"}, TASKS, SOIL_SEASON, ["task"], given, nullable) == outcome


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("frost, task", [(True, "cover"), (False, "water")])
def test_a_question_column_is_matched_by_a_yes_or_no_given(frost, task):
    rows = [{"frost?": "true", "task": "cover"}, {"frost?": "false", "task": "water"}]
    assert constructs.evaluate({}, rows, ["frost?"], ["task"], {"frost?": frost})["task"] == task


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("rainfall, water", [(10, "the shortfall"), (30, "none")])
def test_a_cell_naming_a_fact_is_read_against_that_fact(rainfall, water):
    rows = [{"rainfall": "< weekly need", "water": "the shortfall"}, {"rainfall": ">= weekly need", "water": "none"}]
    assert constructs.evaluate({}, rows, ["rainfall"], ["water"], {"rainfall": rainfall, "weekly need": 25})["water"] == water


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "watering-need-two-rows-for-clay-in-summer")
def test_a_case_two_unique_rows_match_is_reported_not_settled_by_order(fixtures):
    values, rows, conditions = table_of(fixtures["watering-need-two-rows-for-clay-in-summer"])
    with pytest.raises(constructs.Overlapping):
        constructs.evaluate(values, rows, conditions, ["water"], {"soil": "clay", "season": "summer"})


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
def test_two_rows_giving_different_outcomes_under_any_are_reported():
    with pytest.raises(constructs.Overlapping):
        constructs.evaluate({"Hit Policy": "Any"}, TASKS, SOIL_SEASON, ["task"], {"soil": "clay", "season": "winter"})


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Decision Table
@pytest.mark.action("--check-scope")
@pytest.mark.reports
def test_a_case_no_row_decides_under_a_single_hit_policy_is_reported():
    with pytest.raises(constructs.Undecided):
        constructs.evaluate({}, WATER, SOIL_SEASON, ["water"], {"soil": "clay", "season": "summer"})


# @canon-spec specs/methodology/spec-style/markdown.md § Blank Lines
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-decision-tables.md", "blank-lines-leaving-a-heading-above-a-paragraph")
def test_a_case_a_table_run_at_run_time_leaves_undecided_is_reported(fixtures):
    text = fixtures["blank-lines-leaving-a-heading-above-a-paragraph"]
    table, _ = layout.rules(text)
    assert layout.findings(text, table)[0] == (
        "spec-style/markdown.md § Blank Lines", 5, "a case the table of blank lines decides no outcome for: a heading above a paragraph")
