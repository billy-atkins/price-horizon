"""The audit's checks of where a citation of a section leads: to a heading that stands in a file of the project, named
by its path from the root, never to an index, a record citation to the one record it names; and a skill's file
citing a section of no other skill's file."""
import pytest
import search

from audit_set import messages, scope, spec_checks

BAKERY = "docs/bakery.md"
SKILL = ".ai/skills/bake-bread/SKILL.md"
SKILLS = {"registry-of-two-skills": "specs/methodology/skills/registered-skills.md",
          "bake-bread-proving-reference": ".ai/skills/bake-bread/references/proving.md",
          "read-tides-skill": ".ai/skills/read-tides/SKILL.md"}


def bakery(fixtures, key):
    """-> the scope of a bakery's project: its ovens, its guide, and the fixture `key` as its own file."""
    return scope(fixtures, {"bakery-ovens": "docs/ovens.md", "index-of-a-bakery-guide": "specs/index.md", key: BAKERY})


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-citations.md", "bakery-citing-its-ovens", "bakery-ovens", "index-of-a-bakery-guide")
def test_citations_reaching_their_sections_and_records_pass(fixtures):
    held = bakery(fixtures, "bakery-citing-its-ovens")
    assert spec_checks.citation_findings(BAKERY, held.text_of[BAKERY], held) == []


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, message", [
    pytest.param(key, message, marks=pytest.mark.reads("audit-citations.md", key))
    for key, message in [
        ("bakery-citing-a-flour-file", "cites a file that does not exist: docs/flour.md"),
        ("bakery-citing-ovens-from-its-folder", "not a project-root path: ovens.md"),
        ("bakery-citing-a-baking-section", "no such heading path in docs/ovens.md: § Baking"),
        ("bakery-citing-a-flour-stock-record", "a record citation matches 0 records: § Open Questions [Name: Flour Stock]"),
        ("bakery-citing-its-guide", "cites an index.md, which is never a citation target"),
    ]
])
@pytest.mark.reads("audit-citations.md", "bakery-ovens", "index-of-a-bakery-guide")
def test_a_citation_reaching_no_section_it_may_cite_is_reported(fixtures, key, message):
    held = bakery(fixtures, key)
    assert messages(spec_checks.citation_findings(BAKERY, held.text_of[BAKERY], held)) == [message]


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-citations.md", "bake-bread-citing-its-reference", "bake-bread-proving-reference", "read-tides-skill",
    "registry-of-two-skills")
def test_a_skill_citing_its_own_files_passes(fixtures):
    held = scope(fixtures, {**SKILLS, "bake-bread-citing-its-reference": SKILL})
    assert spec_checks.skill_citation_findings(SKILL, held.text_of[SKILL], held) == []


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-citations.md", "bake-bread-citing-read-tides", "bake-bread-proving-reference", "read-tides-skill",
    "registry-of-two-skills")
def test_a_skill_citing_another_skills_file_is_reported(fixtures):
    held = scope(fixtures, {**SKILLS, "bake-bread-citing-read-tides": SKILL})
    assert messages(spec_checks.skill_citation_findings(SKILL, held.text_of[SKILL], held)) == [
        "cites another skill's file: .ai/skills/read-tides/SKILL.md"]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-specs-index")
@pytest.mark.parametrize("key, line, message", [
    pytest.param(key, line, message, marks=pytest.mark.reads("audit-literal-text.md", key))
    for key, line, message in [
        ("literal-citation-wrapped-key-value", 3, "cites a file that does not exist: specs/bakery.md"),
        ("literal-citation-wrapped-target", 6, "a row citation matches 0 rows: § Berths [Name: West]"),
    ]
])
def test_wrapped_citations_resolve_at_the_opening_line(fixtures, key, line, message):
    path = "specs/moorings.md"
    held = scope(fixtures, {"project-specs-index": "specs/index.md", key: path})
    assert spec_checks.citation_findings(path, held.text_of[path], held) == [(spec_checks.WRITING_A_CITATION, line, message)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-citations.md", "bakery-citing-a-column-headed-in-backticks", "bakery-ovens", "index-of-a-bakery-guide")
def test_a_key_headed_in_backticks_reaches_its_row_and_no_other(fixtures):
    held = bakery(fixtures, "bakery-citing-a-column-headed-in-backticks")
    assert messages(spec_checks.citation_findings(BAKERY, held.text_of[BAKERY], held)) == [
        "a row citation matches 0 rows: § Doughs [`rise`: `never`]"]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
@pytest.mark.action("--list-candidates")
@pytest.mark.parametrize("key, lines", [
    pytest.param("bakery-citing-outside-its-clauses", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-citations.md", "bakery-citing-outside-its-clauses")]),
    pytest.param("bakery-citing-inside-its-clauses", [3, 5, 7], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-citations.md", "bakery-citing-inside-its-clauses")]),
])
@pytest.mark.reads("audit-citations.md", "bakery-ovens", "index-of-a-bakery-guide")
def test_each_citation_inside_its_clause_is_a_candidate(fixtures, key, lines):
    assert [(path, line) for path, line, kind, _ in search.citation_candidates(bakery(fixtures, key).root)
            if kind == "a citation inside its clause"] == [(BAKERY, line) for line in lines]
