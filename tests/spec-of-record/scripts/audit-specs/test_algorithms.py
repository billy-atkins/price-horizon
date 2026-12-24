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
