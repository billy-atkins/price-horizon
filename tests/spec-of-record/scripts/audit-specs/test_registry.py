"""The audit's check of the registry of skills: it stands, each of its registrations names a skill, it names at least
one, and each skill it names has its own skill file. A commit's registry is read by the form the commit held it in."""
import pytest

from audit_set import scope, spec_checks, spec_text

REGISTRY = "specs/methodology/skills/registered-skills.md"
SKILL = ".ai/skills/bake-bread/SKILL.md"


# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-skill-registry.md", "bread-skill-file", "registry-of-one-skill")
def test_a_registry_naming_a_skill_with_its_file_passes(fixtures):
    found = spec_checks.registry_findings(scope(fixtures, {"registry-of-one-skill": REGISTRY, "bread-skill-file": SKILL}))
    assert found == []


# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("placed, reported", [
    pytest.param({"registry-of-one-skill": REGISTRY}, [(0, "the registered skill bake-bread has no SKILL.md")],
        marks=pytest.mark.reads("audit-skill-registry.md", "registry-of-one-skill")),
    pytest.param({"bread-skill-file": SKILL}, [(0, "the skills registry is missing, so the scope cannot be read")],
        marks=pytest.mark.reads("audit-skill-registry.md", "bread-skill-file")),
    pytest.param({"registry-of-no-skill": REGISTRY, "bread-skill-file": SKILL},
     [(0, "the skills registry names no skill, so the scope cannot be read")], marks=pytest.mark.reads("audit-skill-registry.md",
         "bread-skill-file", "registry-of-no-skill")),
    pytest.param({"registry-of-a-skill-unnamed": REGISTRY, "bread-skill-file": SKILL},
     [(10, "a skill registration does not name a skill")], marks=pytest.mark.reads("audit-skill-registry.md", "bread-skill-file",
         "registry-of-a-skill-unnamed")),
], ids=["skill-file-missing", "registry-missing", "no-skill-named", "skill-unnamed"])
def test_a_registry_out_of_its_form_is_reported(fixtures, placed, reported):
    found = spec_checks.registry_findings(scope(fixtures, placed))
    assert [(line, message) for _, path, line, message in found] == reported
    assert {path for _, path, _, _ in found} == {REGISTRY}


# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
@pytest.mark.parametrize("held, registered", [
    pytest.param("registry-of-two-skills", ["bake-bread", "ice-cakes"], marks=pytest.mark.reads("audit-skill-registry.md", "registry-of-two-skills")),
    pytest.param("registry-of-a-table", ["bake-bread", "ice-cakes"], marks=pytest.mark.reads("audit-skill-registry.md", "registry-of-a-table")),
], ids=["records", "a-table"])
def test_a_commit_s_registry_is_read_by_the_form_it_held(fixtures, work, held, registered):
    commit = spec_text.CommitTree(work, "HEAD", store={"files": {REGISTRY: "held"}, "dirs": {""}, "blobs": {"held": fixtures[held].encode()}})
    assert spec_text.registry(commit) == (registered, [])


# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
@pytest.mark.reads("audit-skill-registry.md", "registry-of-a-table", "bread-skill-file")
def test_a_table_in_the_files_as_they_stand_registers_nothing(fixtures):
    names, problems = spec_text.registry(scope(fixtures, {"registry-of-a-table": REGISTRY, "bread-skill-file": SKILL}).root)
    assert names == [] and [message for _, _, _, message in problems] == ["the skills registry names no skill, so the scope cannot be read"]
