"""The audit's readings of the tables it runs by: found by the Reference Key each declares, wherever its columns and its
section's other tables stand, and a cell's escaped pipe parting no column."""
import pytest

from audit_set import audit_run, code_checks, project


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
@pytest.mark.reads("audit-tables.md", "limits-with-their-values-written-last")
def test_the_limits_of_a_share_are_read_by_their_key_and_their_value_column(fixtures, work):
    root = project(work, fixtures, {"limits-with-their-values-written-last": audit_run.LIMITS_HOME})
    assert audit_run.limits(root) == (1000, 1.5, 4)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
@pytest.mark.reads("audit-tables.md", "stack-with-an-escaped-pipe")
def test_an_escaped_pipe_in_the_stacks_table_parts_no_column(fixtures, work):
    table = code_checks.stack_table(project(work, fixtures, {"stack-with-an-escaped-pipe": code_checks.STACK}))
    assert dict(zip(table[0], table[2])) == {"Language": "Python", "Use": "scripts | tools", "Code Roots": "`code`", "Excluded": "`code/old`"}
