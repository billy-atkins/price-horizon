"""The audit's check that every section of the methodology is named by a check or by a skipped step, and that each
section a skipped step names as stating operating rules is cited by a step of a registered skill's workflow."""
import pytest

from audit_set import messages, scope, spec_checks

HARBOR_RULES = pytest.mark.reads("audit-coverage.md", "harbor-moorings-section", "harbor-skipped-steps", "index-of-a-harbor-methodology",
    "registry-of-a-mooring-skill")
HARBOR_INDEX = pytest.mark.reads("audit-index-chains.md", "index-of-specs-holding-a-methodology")
TIDES, AUDITS = "specs/methodology/tides.md", "specs/methodology/semantic-check-methods/specification-reading-checks.md"
CODE, CODE_CHECKS = "specs/methodology/code.md", "specs/methodology/code-reading-checks.md"
HARBOUR = {"index-of-specs-holding-a-methodology": "specs/index.md", "index-of-a-harbor-methodology": "specs/methodology/index.md",
           "harbor-tides-of-two-sections": TIDES, "harbor-moorings-section": "specs/methodology/moorings.md",
           "harbor-audits-naming-tides": AUDITS, "harbor-skipped-steps": "specs/methodology/scope/rules-and-skills.md",
           "registry-of-a-mooring-skill": "specs/methodology/skills/registered-skills.md",
           "mooring-skill": ".ai/skills/moor-a-boat/SKILL.md",
           "harbor-code-checks": CODE_CHECKS, "harbor-code-section": CODE}


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@HARBOR_RULES
@HARBOR_INDEX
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


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@HARBOR_RULES
@HARBOR_INDEX
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section", "harbor-shared-steps",
    "harbor-tides-of-two-sections", "mooring-skill-citing-a-shared-step")
def test_what_a_shared_step_reaches_counts_as_the_skills_own(fixtures):
    assert with_shared_steps(fixtures, "mooring-skill-citing-a-shared-step") == []


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@HARBOR_RULES
@HARBOR_INDEX
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-coverage.md", "harbor-audits-naming-tides", "harbor-code-checks", "harbor-code-section", "harbor-shared-steps",
    "harbor-tides-of-two-sections", "mooring-skill-citing-the-shared-steps-whole")
def test_the_shared_steps_cited_whole_give_no_step_of_theirs(fixtures):
    assert ("no registered skill's Workflow step cites the section stating operating rules specs/methodology/moorings.md § Moorings"
            in with_shared_steps(fixtures, "mooring-skill-citing-the-shared-steps-whole"))


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@HARBOR_RULES
@HARBOR_INDEX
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


SHOAL = "specs/methodology/shoal.md"
GROUP = "specs/methodology/rule-checks/shoal.md"
OWNER = SHOAL + " § Shoal"


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("key,group", [
    pytest.param("shoal-direct", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-valid")),
    pytest.param("shoal-late", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-late", "group-valid")),
    pytest.param("shoal-direct", "group-both-types", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-both-types")),
])
def test_only_the_direct_owner_is_covered(fixtures, key, group):
    import record_checks
    files = {SHOAL: fixtures[key], GROUP: fixtures[group]}
    problems = []
    assert record_checks.check_owners(files, problems) == {OWNER}
    assert not problems


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("reference,group", [
    pytest.param("shoal-absent", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-absent", "group-valid")),
    pytest.param("shoal-direct", None, marks=pytest.mark.reads("rule-checks.md", "shoal-direct")),
    pytest.param("shoal-direct", "group-empty", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-empty")),
    pytest.param("shoal-direct", "group-wrong", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-wrong")),
    pytest.param("shoal-repeated", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-repeated", "group-valid")),
    pytest.param("shoal-shared", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-shared", "group-valid")),
    pytest.param("shoal-missing", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-missing", "group-valid")),
    pytest.param("shoal-direct", "group-sections", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-sections")),
    pytest.param("shoal-direct", "group-names", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-names")),
    pytest.param("shoal-direct", "group-nested-name", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-nested-name")),
    pytest.param("shoal-direct", "group-orphan", marks=pytest.mark.reads("rule-checks.md", "shoal-direct", "group-orphan")),
    pytest.param("shoal-empty", "group-valid", marks=pytest.mark.reads("rule-checks.md", "shoal-empty", "group-valid")),
])
def test_ownership_errors_are_reported(fixtures, reference, group):
    import record_checks
    problems = []
    files = {SHOAL: fixtures[reference]}
    if group:
        files[GROUP] = fixtures[group]
    record_checks.check_owners(files, problems)
    assert problems


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("rule-checks.md", "coast-single")
def test_a_missing_catalog_does_not_hide_an_unresolved_group(fixtures):
    problems = messages(spec_checks.coverage_findings(scope(fixtures, {"coast-single": "specs/AGENTS.md"})))
    assert any("specification reading checks are missing" in problem for problem in problems)
    assert any("agree uniquely" in problem and GROUP in problem for problem in problems)
