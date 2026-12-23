"""The audit's check that each code reading check declares in its row one of the reaches the checks' section gives."""
import pytest

from audit_set import messages, scope, spec_checks

# the reaches come from the canon beside the script, a form; each test places only the project's table of code checks
CODE_CHECKS = "specs/methodology/code-reading-checks.md"
ALLOWED = ", ".join("`%s`" % reach for reach in spec_checks.reaches())


# @canon-spec specs/methodology/checks.md § Check § Script Checks [Name: audit-check-declares-its-reach]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-check-reach.md", "ferry-code-check-with-a-reach")
def test_check_declaring_a_reach_passes(fixtures):
    assert spec_checks.reach_findings(scope(fixtures, {"ferry-code-check-with-a-reach": CODE_CHECKS})) == []


# @canon-spec specs/methodology/checks.md § Check § Script Checks [Name: audit-check-declares-its-reach]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("checks, said", [
    pytest.param("ferry-code-check-without-a-reach", "declares no reach",
                 marks=pytest.mark.reads("audit-check-reach.md", "ferry-code-check-without-a-reach")),
    pytest.param("ferry-code-check-with-another-reach", "declares the reach `harbor-wide`",
                 marks=pytest.mark.reads("audit-check-reach.md", "ferry-code-check-with-another-reach")),
])
def test_check_declaring_no_reach_or_another_refused(fixtures, checks, said):
    assert messages(spec_checks.reach_findings(scope(fixtures, {checks: CODE_CHECKS}))) == [
        "Moorings %s, where a code reading check declares one of %s" % (said, ALLOWED)]
