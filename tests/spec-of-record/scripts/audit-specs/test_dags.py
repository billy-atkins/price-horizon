"""The construct checks of a DAG: each dependency names a task its table holds, no task depends on itself, and no two
tasks free at once give one fact."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § DAG"
BAKE = "specs/bakery/bake.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({BAKE: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-dags.md", "morning-bake")
def test_a_dag_whose_tasks_wait_for_what_they_read_passes(fixtures):
    assert findings(fixtures, "morning-bake") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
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


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-dags.md", "morning-bake-two-mixers")
def test_two_tasks_free_at_once_giving_one_fact_are_reported(fixtures):
    assert findings(fixtures, "morning-bake-two-mixers") == [
        (RULE, 8, "two tasks free at once whose work gives one fact: mix by hand and mix by machine, dough")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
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
        (RULE, 17, conjunction + "and"),
        (RULE, 19, conjunction + "and bake"),
        (RULE, 20, conjunction + "bake and"),
    ]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-constructs-dags.md", key))
    for key in ("morning-bake-priced-as-it-is-weighed", "morning-bake-defaulting-as-it-is-weighed")])
def test_a_task_whose_table_computes_from_what_a_task_free_at_once_gives_is_reported(fixtures, key):
    assert findings(fixtures, key) == [
        (RULE, 8, "a task reading a fact a task free at once gives: size batch reads flour, which weigh flour gives")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-dags.md", "bed-care-run-by-a-beds-machine")
def test_a_runs_when_citing_the_record_nesting_the_machine_that_runs_it_passes(fixtures):
    assert findings(fixtures, "bed-care-run-by-a-beds-machine") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-dags.md", "bed-care-run-by-an-uncited-beds-machine")
def test_a_runs_when_leaving_out_the_record_nesting_the_machine_that_runs_it_is_reported(fixtures):
    assert findings(fixtures, "bed-care-run-by-an-uncited-beds-machine") == [
        (RULE, 38, "a Runs When leaving out a construct that runs it: specs/bakery/bake.md § Beds, line 20")]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG § A Sure Giver
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-constructs-dags.md", key))
    for key in ("flour-weighed-surely", "flour-topped-up-under-a-guard")])
def test_a_task_reading_a_fact_the_task_before_it_gives_surely_passes(fixtures, key):
    assert findings(fixtures, key) == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG § A Sure Giver
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-constructs-dags.md", key))
    for key in ("flour-weighed-under-a-guard", "flour-weighing-ended", "flour-weighed-past-a-tolerated-failure")])
def test_a_task_reading_a_fact_no_task_before_it_gives_surely_is_reported(fixtures, key):
    assert findings(fixtures, key) == [
        (RULE, 8, "a task reading a fact no task before it gives surely, whose record does not say it may be absent: "
                  "mix dough reads flour, which weigh flour gives")]
