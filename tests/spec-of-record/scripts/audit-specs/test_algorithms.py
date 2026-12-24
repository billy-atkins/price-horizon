"""The construct checks of an Algorithm: each Output fact is set, each jump reaches a step the table holds, the last
step ends or jumps, and a Rounding Mode is one of FEEL's modes."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § Algorithm"
WATERING = "specs/garden/watering.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({WATERING: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration")
def test_an_algorithm_setting_its_output_on_every_path_passes(fixtures):
    assert findings(fixtures, "watering-ration") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=pytest.mark.reads("audit-constructs-algorithms.md", key))
    for key, found in [
        ("watering-ration-never-set", [(RULE, 5, "an Output fact nothing sets: water")]),
        ("watering-ration-unset-on-one-path", [(RULE, 15, "an End reached with an Output fact unset: water, step 2")]),
        ("watering-ration-set-only-within-a-loop", [(RULE, 18, "an End reached with an Output fact unset: water, step 3")]),
        ("watering-ration-jumping-past-its-end", [(RULE, 17, "a jump to a step the table does not hold: 7")]),
        ("watering-ration-without-an-end", [(RULE, 14, "a last step, or a branch of it, that neither ends nor jumps")]),
    ]
])
def test_an_algorithm_whose_steps_leave_its_run_unfinished_is_reported(fixtures, key, found):
    assert findings(fixtures, key) == found


# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration")
def test_a_rounding_mode_of_feels_passes(fixtures):
    assert findings(fixtures, "watering-ration") == []


# @canon-spec specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-rounded-to-nearest")
def test_a_rounding_mode_of_none_of_feels_modes_is_reported(fixtures):
    assert findings(fixtures, "watering-ration-rounded-to-nearest") == [
        (RULE, 5, "a Rounding Mode that is neither a mode nor a fact the Algorithm knows: nearest")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-set-whole-then-in-one-part")
def test_an_output_set_whole_and_then_in_one_part_passes(fixtures):
    assert findings(fixtures, "watering-ration-set-whole-then-in-one-part") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-set-in-one-part")
def test_an_output_set_in_one_part_alone_is_reported(fixtures):
    assert findings(fixtures, "watering-ration-set-in-one-part") == [
        (RULE, 14, "an End reached with an Output fact unset: water, step 1")]


ROUNDING = "specs/garden/rounding.md"


def rounded_by(fixtures, key):
    found, _, _ = constructs.run_checks({WATERING: fixtures["watering-ration-rounded-by-a-fact-elsewhere"], ROUNDING: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-rounded-by-a-fact-elsewhere", "ration-rounding-by-a-mode")
def test_a_rounding_mode_read_from_another_file_whose_values_are_modes_passes(fixtures):
    assert rounded_by(fixtures, "ration-rounding-by-a-mode") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-rounded-by-a-fact-elsewhere", "ration-rounding-by-a-color")
def test_a_rounding_mode_read_from_another_file_whose_values_are_no_modes_is_reported(fixtures):
    assert rounded_by(fixtures, "ration-rounding-by-a-color") == [
        (RULE, 5, "a Rounding Mode naming a fact whose Values hold no mode: ration rounding")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "ration-run-by-a-beds-algorithm")
def test_a_runs_when_citing_the_record_nesting_what_runs_it_passes(fixtures):
    assert findings(fixtures, "ration-run-by-a-beds-algorithm") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-algorithms.md", "ration-run-by-an-uncited-beds-algorithm")
def test_a_runs_when_leaving_out_the_record_nesting_what_runs_it_is_reported(fixtures):
    assert findings(fixtures, "ration-run-by-an-uncited-beds-algorithm") == [
        (RULE, 38, "a Runs When leaving out a construct that runs it: specs/garden/watering.md § Beds, line 20")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-algorithms.md", "ration-naming-a-bed-that-runs-nothing")
def test_a_runs_when_citing_a_record_whose_construct_does_not_run_it_is_reported(fixtures):
    assert findings(fixtures, "ration-naming-a-bed-that-runs-nothing") == [
        (RULE, 55, "a Runs When citing a construct that does not run it: § Beds, line 37")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "beds-algorithm-run-each-way")
def test_an_algorithm_nested_beneath_a_record_is_run_by_what_cites_the_record(fixtures):
    assert findings(fixtures, "beds-algorithm-run-each-way") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=pytest.mark.reads("audit-constructs-algorithms.md", key))
    for key, found in [
        ("morning-watering-running-a-step", [
            (RULE, 16, "a run citing no Algorithm or Decision Table: `§ Watering Ration [Step: 1]`")]),
        ("ration-run-when-a-step-comes", [
            (RULE, 23, "a Runs When citing a part of a construct, which does not run it: § Morning Watering [Step: 1]")]),
    ]
])
def test_a_step_cited_as_what_is_run_or_what_runs_is_reported(fixtures, key, found):
    assert findings(fixtures, key) == found


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-by-a-table-of-rain-and-dew", "weather-of-rain-and-dew")
def test_a_run_of_a_table_reading_a_fact_elsewhere_whose_name_holds_and_passes(fixtures):
    found, _, _ = constructs.run_checks({WATERING: fixtures["watering-by-a-table-of-rain-and-dew"],
                                         "specs/garden/weather.md": fixtures["weather-of-rain-and-dew"]})
    assert found == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Algorithm
@pytest.mark.action("--list-candidates")
@pytest.mark.reads("audit-constructs-algorithms.md", "watering-ration-rounded-by-a-fact-elsewhere")
@pytest.mark.parametrize("recorded, listed", [
    pytest.param({"ration-rounding-by-a-mode": ROUNDING}, [], id="the-record-stands", marks=[pytest.mark.passes,
        pytest.mark.reads("audit-constructs-algorithms.md", "ration-rounding-by-a-mode")]),
    pytest.param({}, [(WATERING, 5)], id="no-record-stands", marks=pytest.mark.reports),
])
def test_a_rounding_mode_is_a_candidate_only_where_no_record_of_its_fact_is_reached(fixtures, recorded, listed):
    placed = {WATERING: "watering-ration-rounded-by-a-fact-elsewhere"} | {path: key for key, path in recorded.items()}
    _, _, candidates = constructs.run_checks({path: fixtures[key] for path, key in placed.items()})
    assert [(path, line) for path, line, pattern, _ in candidates if pattern == "a Rounding Mode naming a fact known by name alone"] == listed
