"""The audit's check that every section of the methodology is named by a check or by a skipped step, and that each
section a skipped step names as stating operating rules is cited by a step of a registered skill's workflow."""
import pytest

from audit_set import messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-coverage.md", "harbor-moorings-section", "harbor-skipped-steps", "index-of-a-harbor-methodology",
    "registry-of-a-mooring-skill"),
              pytest.mark.reads("audit-index-chains.md", "index-of-specs-holding-a-methodology")]
TIDES, AUDITS = "specs/methodology/tides.md", "specs/methodology/semantic-check-methods/specification-reading-checks.md"
CODE, CODE_CHECKS = "specs/methodology/code.md", "specs/methodology/code-reading-checks.md"
HARBOUR = {"index-of-specs-holding-a-methodology": "specs/index.md", "index-of-a-harbor-methodology": "specs/methodology/index.md",
           "harbor-tides-of-two-sections": TIDES, "harbor-moorings-section": "specs/methodology/moorings.md",
           "harbor-audits-naming-tides": AUDITS, "harbor-skipped-steps": "specs/methodology/scope/rules-and-skills.md",
           "registry-of-a-mooring-skill": "specs/methodology/skills/registered-skills.md",
           "mooring-skill": ".ai/skills/moor-a-boat/SKILL.md",
           "harbor-code-checks": CODE_CHECKS, "harbor-code-section": CODE}


# @canon-spec specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section",
    "harbor-tides-of-two-sections", "mooring-skill")
def test_sections_each_named_and_operating_rules_each_cited_pass(fixtures):
    assert spec_checks.coverage_findings(scope(fixtures, HARBOUR)) == []


def with_shared_steps(fixtures, skill):
    """-> what the coverage check reports of a harbor whose skill, the one given, refers to its shared steps."""
    placed = {k: p for k, p in HARBOUR.items() if k != "mooring-skill"}
    return messages(spec_checks.coverage_findings(scope(fixtures, {
        **placed, skill: HARBOUR["mooring-skill"], "harbor-shared-steps": spec_checks.SHARED_STEPS})))


# @canon-spec specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section", "harbor-shared-steps",
    "harbor-tides-of-two-sections", "mooring-skill-citing-a-shared-step")
def test_what_a_shared_step_reaches_counts_as_the_skills_own(fixtures):
    assert with_shared_steps(fixtures, "mooring-skill-citing-a-shared-step") == []


# @canon-spec specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section", "harbor-shared-steps",
    "harbor-tides-of-two-sections", "mooring-skill-citing-the-shared-steps-whole")
def test_the_shared_steps_cited_whole_give_no_step_of_theirs(fixtures):
    assert ("no registered skill's Workflow step cites the section stating operating rules specs/methodology/moorings.md § Moorings"
            in with_shared_steps(fixtures, "mooring-skill-citing-the-shared-steps-whole"))


# @canon-spec specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("swapped, left_out, found", [
    pytest.param({"harbor-tides-with-neap-tides": TIDES}, None, ["no check or step names § Neap Tides"],
        marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section",
        "harbor-tides-with-neap-tides", "mooring-skill")),
    pytest.param({"harbor-tides-with-neap-tides": TIDES, "harbor-code-checks-naming-neap-tides": CODE_CHECKS}, None,
     ["no check or step names § Neap Tides"],
         marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks-naming-neap-tides",
         "harbor-code-section", "harbor-tides-with-neap-tides", "mooring-skill")),
    pytest.param({"harbor-code-and-lamp-code-sections": CODE, "harbor-audits-naming-tides-and-lamp-code": AUDITS}, None,
     ["no check or step names § Lamp Code"],
         marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides-and-lamp-code", "harbor-code-and-lamp-code-sections",
         "harbor-code-checks", "harbor-tides-of-two-sections", "mooring-skill")),
    pytest.param({"harbor-audits-without-enforces": AUDITS}, None,
     ["no Enforces column in a table under Specification Reading Checks", "no check or step names § Tides", "no check or step names § Tides § Springs"],
         marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-without-enforces", "harbor-code-checks", "harbor-code-section",
         "harbor-tides-of-two-sections", "mooring-skill")),
    pytest.param({}, "mooring-skill",
     ["no registered skill's Workflow step cites the section stating operating rules specs/methodology/moorings.md § Moorings"],
         marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section",
         "harbor-tides-of-two-sections")),
    pytest.param({}, "harbor-code-checks",
     ["no table of the code's checks, so no rule for code is named", "no check or step names § Harbor Code"],
         marks=pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-section",
         "harbor-tides-of-two-sections", "mooring-skill")),
])
def test_a_section_no_check_or_step_reaches_is_reported(fixtures, swapped, left_out, found):
    placed = {k: p for k, p in HARBOUR.items() if p not in swapped.values() and k != left_out}
    assert messages(spec_checks.coverage_findings(scope(fixtures, dict(placed, **swapped)))) == found
