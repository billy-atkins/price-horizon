"""The audit's check of a reference's link: a reference in a file a person reads carries the link reaching the heading
it names, and a reference in a file agents read carries none."""
import pytest

from audit_set import scope, spec_checks

pytestmark = [pytest.mark.reads("audit-citation-links.md", "harbor-tides")]
TIDES = {"harbor-tides": "docs/tides.md"}


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-citation-links.md", "harbor-readme-citing-by-link")
def test_a_citation_carrying_the_link_it_resolves_to_passes(fixtures):
    placed = dict(TIDES, **{"harbor-readme-citing-by-link": "README.md"})
    assert spec_checks.citation_link_findings(scope(fixtures, placed)) == []


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-pilot-skill")
def test_a_missing_directory_link_is_reported(fixtures):
    placed = {"harbor-tides": ".ai/skills/pilot/references/tides.md",
              "notes-citing-the-pilot-skill": "README.md"}
    findings = spec_checks.citation_link_findings(scope(fixtures, placed))
    assert [finding[1:3] for finding in findings] == [("README.md", 3)]


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("key, at, message", [
    pytest.param(key, at, message, marks=pytest.mark.reads("audit-citation-links.md", key))
    for key, at, message in [
        ("harbor-readme-citing-bare", "README.md", "a reference's link missing, not reaching what the reference resolves to, or standing where none belongs"),
        ("harbor-readme-citing-by-a-stale-link", "README.md", "a reference's link missing, not reaching what the reference resolves to, or standing where none belongs"),
        ("harbor-readme-citing-by-link", ".ai/skills/moor-a-boat/SKILL.md", "a reference's link in a file agents read, which carries none"),
    ]
])
def test_a_citation_out_of_step_with_its_link_is_reported(fixtures, key, at, message):
    placed = dict(TIDES, **{key: at})
    assert [f[1:] for f in spec_checks.citation_link_findings(scope(fixtures, placed))] == [(at, 3, message)]


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-citation-links.md", "harbor-readme-citing-a-script-bare")
def test_a_missing_link_to_a_file_that_is_not_markdown_is_reported(fixtures):
    placed = {"harbor-tides": "tools/tide.py", "harbor-readme-citing-a-script-bare": "README.md"}
    findings = spec_checks.citation_link_findings(scope(fixtures, placed))
    assert [finding[1:3] for finding in findings] == [("README.md", 3)]
