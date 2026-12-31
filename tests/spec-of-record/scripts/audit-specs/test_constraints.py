"""The construct checks of a Constraint: each rule is a FEEL yes or no, holds always or after or before an
operation referred to, and is enforced by references."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § Constraint"
PLOTS = "specs/garden/plots.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({PLOTS: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-constraints.md", "allotment-rules")
def test_rules_holding_always_and_after_an_algorithm_each_enforced_pass(fixtures):
    assert findings(fixtures, "allotment-rules") == []


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, found", [
    pytest.param(key, found, marks=pytest.mark.reads("audit-constructs-constraints.md", key))
    for key, found in [
        ("allotment-rules-held-sometimes", [(RULE, 9, "an Applies To that is neither `always` nor `after` or `before` a reference: sometimes")]),
        ("allotment-rules-kept-by-the-committee", [(RULE, 9, "a rule stated but enforced nowhere: its Enforced By refers to nothing")]),
        ("allotment-rules-counting-plots", [(RULE, 9, "a rule giving no yes or no, a number: count(plots)")]),
    ]
])
def test_a_rule_out_of_its_form_is_reported(fixtures, key, found):
    assert findings(fixtures, key) == found


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-constraints.md", "plot-requests", "request-rules")
def test_a_rule_before_a_dag_naming_what_its_first_tables_reads_cite_passes(fixtures):
    found, _, _ = constructs.run_checks({"specs/garden/requests.md": fixtures["plot-requests"], PLOTS: fixtures["request-rules"]})
    assert found == []
