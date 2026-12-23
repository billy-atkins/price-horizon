"""The construct checks of a DAG: each dependency names a task its table holds, no task depends on itself, and no two
tasks free at once give one fact."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § DAG"
BAKE = "specs/bakery/bake.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({BAKE: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-dags.md", "morning-bake")
def test_a_dag_whose_tasks_wait_for_what_they_read_passes(fixtures):
    assert findings(fixtures, "morning-bake") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=pytest.mark.reads("audit-constructs-dags.md", key))
    for key, found in [
        ("morning-bake-waiting-on-a-missing-task", [(RULE, 11, "a dependency naming a task the table does not hold: proof dough")]),
        ("morning-bake-in-a-circle", [(RULE, 8, "a task that depends on itself, directly or through others: mix dough"),
                                  (RULE, 8, "a task that depends on itself, directly or through others: bake loaves")]),
    ]
])
def test_a_dependency_out_of_a_dags_order_is_reported(fixtures, key, found):
    assert findings(fixtures, key) == found


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-dags.md", "morning-bake-two-mixers")
def test_two_tasks_free_at_once_giving_one_fact_are_reported(fixtures):
    assert findings(fixtures, "morning-bake-two-mixers") == [
        (RULE, 8, "two tasks free at once whose work gives one fact: mix by hand and mix by machine, dough")]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-dags.md", "morning-bake-task-names")
def test_each_task_name_fault_is_reported_once_even_in_combination(fixtures):
    comma = "a task's name holding a comma: "
    conjunction = "a task's name holding the word and: "
    ending = "a task's name ending in the word ended: "
    assert findings(fixtures, "morning-bake-task-names") == [
        (RULE, 10, comma + "mix, stir"),
        (RULE, 11, conjunction + "mix and stir"),
        (RULE, 12, ending + "bake ended"),
        (RULE, 13, comma + "mix, stir and bake"),
        (RULE, 13, conjunction + "mix, stir and bake"),
        (RULE, 14, comma + "mix, bake ended"),
        (RULE, 14, ending + "mix, bake ended"),
        (RULE, 15, conjunction + "mix and bake ended"),
        (RULE, 15, ending + "mix and bake ended"),
        (RULE, 16, comma + "mix, stir and bake ended"),
        (RULE, 16, conjunction + "mix, stir and bake ended"),
        (RULE, 16, ending + "mix, stir and bake ended"),
    ]
