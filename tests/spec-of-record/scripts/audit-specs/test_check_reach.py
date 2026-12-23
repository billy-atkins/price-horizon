"""The audit's check that each reading audit of the specification and the code reading checks declares in its row one
of the reaches the checks' section gives."""
import pytest

from audit_set import messages, scope, spec_checks

# the reaches come from the canon beside the script, a form; each test places only the project's tables of checks
AUDITS, CODE_CHECKS = "specs/methodology/semantic-check-methods/specification-reading-checks.md", "specs/methodology/code-reading-checks.md"


# @canon-spec specs/methodology/checks.md § Check § Script Checks [Name: audit-check-declares-its-reach]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-check-reach.md", "ferry-audits-each-with-a-reach")
def test_check_declaring_a_reach_passes(fixtures):
    placed = {"ferry-audits-each-with-a-reach": AUDITS}
    assert spec_checks.reach_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/checks.md § Check § Script Checks [Name: audit-check-declares-its-reach]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("audits, found", [
    pytest.param("ferry-audit-without-a-reach",
                 ["Crossings declares no reach, where a reading audit declares one of `local`, `compared`, `canon-wide`"],
                 marks=pytest.mark.reads("audit-check-reach.md", "ferry-audit-without-a-reach")),
    pytest.param("ferry-audit-with-another-reach",
                 ["Crossings declares the reach `harbor-wide`, where a reading audit declares one of `local`, `compared`, `canon-wide`"],
                 marks=pytest.mark.reads("audit-check-reach.md", "ferry-audit-with-another-reach")),
])
def test_check_declaring_no_reach_or_another_refused(fixtures, audits, found):
    placed = {audits: AUDITS}
    assert messages(spec_checks.reach_findings(scope(fixtures, placed))) == found


# @canon-spec specs/methodology/checks.md § Check § Script Checks [Name: audit-check-declares-its-reach]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-check-reach.md", "ferry-audits-each-with-a-reach", "ferry-code-check-without-a-reach")
def test_code_reading_check_declaring_no_reach_refused(fixtures):
    placed = {"ferry-audits-each-with-a-reach": AUDITS, "ferry-code-check-without-a-reach": CODE_CHECKS}
    assert messages(spec_checks.reach_findings(scope(fixtures, placed))) == [
        "Moorings declares no reach, where a reading audit declares one of `local`, `compared`, `canon-wide`"]
