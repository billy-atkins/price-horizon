"""The audit's check of each registered skill's form: its skill file opens with front matter naming the skill by its
folder's name and describing it, holds a Workflow section, and a skill keeping scripts keeps one named for it."""
import pytest

from audit_set import project, scope, spec_checks
import source_text

pytestmark = [pytest.mark.reads("audit-skill-form.md", "bread-script")]
REGISTRY = {"registry-of-a-bread-skill": "specs/methodology/skills/registered-skills.md"}
SKILL_FILE = ".ai/skills/bake-bread/SKILL.md"
SCRIPT = ".ai/skills/bake-bread/scripts/bake-bread.py"
LONG_NAME = "bake-a-loaf-of-bread-for-the-whole-harbor-town-on-each-market-morning"


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-skill-form.md", "bread-skill-in-its-form", "registry-of-a-bread-skill")
def test_a_skill_in_its_form_passes(fixtures):
    placed = dict(REGISTRY, **{"bread-skill-in-its-form": SKILL_FILE, "bread-script": SCRIPT})
    assert spec_checks.skill_findings(scope(fixtures, placed)) == []


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-skill-form.md", "registry-of-a-bread-skill")
@pytest.mark.parametrize("skill, script_at, found", [
    pytest.param(skill, script_at, found, marks=pytest.mark.reads("audit-skill-form.md", skill))
    for skill, script_at, found in [
        ("bread-skill-named-otherwise", SCRIPT, [(SKILL_FILE, "front matter name is not the kebab-case directory name bake-bread")]),
        ("bread-skill-undescribed", SCRIPT, [(SKILL_FILE, "front matter has no description")]),
        ("bread-skill-of-a-long-description", SCRIPT, [(SKILL_FILE, "front matter description is longer than 1024 characters")]),
        ("bread-skill-without-a-workflow", SCRIPT, [(SKILL_FILE, "SKILL.md has no ## Workflow section")]),
        ("bread-skill-without-front-matter", SCRIPT, [(SKILL_FILE, "SKILL.md does not open with YAML front matter"),
                                                  (SKILL_FILE, "front matter name is not the kebab-case directory name bake-bread"),
                                                  (SKILL_FILE, "front matter has no description")]),
        ("bread-skill-in-its-form", ".ai/skills/bake-bread/scripts/knead.py", [(".ai/skills/bake-bread/scripts", "no entry-point script named bake-bread.py")]),
    ]
])
def test_a_skill_out_of_its_form_is_reported(fixtures, skill, script_at, found):
    placed = dict(REGISTRY, **{skill: SKILL_FILE, "bread-script": script_at})
    assert [(f[1], f[3]) for f in spec_checks.skill_findings(scope(fixtures, placed))] == found


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-skill-form.md", "bread-skill-of-a-long-name", "registry-of-a-bread-skill-of-a-long-name")
def test_a_skills_name_past_its_limit_is_reported(fixtures):
    folder = f".ai/skills/{LONG_NAME}"
    placed = {"registry-of-a-bread-skill-of-a-long-name": REGISTRY["registry-of-a-bread-skill"],
              "bread-skill-of-a-long-name": f"{folder}/SKILL.md", "bread-script": f"{folder}/scripts/{LONG_NAME}.py"}
    assert [(f[1], f[3]) for f in spec_checks.skill_findings(scope(fixtures, placed))] == [
        (f"{folder}/SKILL.md", "front matter name is longer than 64 characters")]


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-skill-form.md", "bread-skill-in-its-form", "registry-of-a-bread-skill", "skill-fields-giving-no-limit-of-a-description")
def test_a_field_the_form_gives_no_limit_is_reported(fixtures, work, monkeypatch):
    held = scope(fixtures, dict(REGISTRY, **{"bread-skill-in-its-form": SKILL_FILE, "bread-script": SCRIPT}))
    forms = project(work, fixtures, {"skill-fields-giving-no-limit-of-a-description": spec_checks.AUTHORING_HOME})
    monkeypatch.setattr(source_text, "own_files", lambda: forms)
    assert [(f[1], f[3]) for f in spec_checks.skill_findings(held)] == [
        (spec_checks.AUTHORING_HOME, "no Most Characters given for a skill's description, so its length goes unchecked")]
