"""What the audit's script reports of the project's root instructions: what stands in the part Spec of Record adds, and
nothing of the project's own text."""
import pytest

from audit_set import project, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-scope-table.md", "bakery-opening-hours")]
READS_TWICE = pytest.mark.reads("audit-scope-table.md", "bakery-agent-instructions-with-the-same-faults-twice")
TWICE = {"bakery-agent-instructions-with-the-same-faults-twice": "AGENTS.md", "bakery-opening-hours": "docs/opening-hours.md"}


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@READS_TWICE
def test_a_fault_of_the_root_instructions_is_reported_where_spec_of_record_added_it_and_not_in_the_projects_own_text(fixtures):
    read = scope(fixtures, TWICE)
    units = (spec_checks.bold_span_findings, spec_checks.citation_findings, spec_checks.citation_link_findings)
    text = read.text_of["AGENTS.md"]
    alone = [unit(*given) for unit, given in zip(units, (("AGENTS.md", text), ("AGENTS.md", text, read), (read,)))]
    assert all(len(found) == 2 for found in alone)  # a check of one file, one across files and one of the scope, each fault met twice
    found = [(rule, line) for rule, path, line, _ in spec_checks.check(read) if path == "AGENTS.md"]
    assert {line for _, line in found} == {9} and len({rule for rule, _ in found}) == 3


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@READS_TWICE
def test_a_candidate_of_the_root_instructions_is_listed_where_spec_of_record_added_it_alone(work, fixtures):
    groups = spec_checks.candidate_groups(project(work, fixtures, TWICE))
    # the count of loaves stands in both sections
    assert [line for heading, listed, _ in groups if "Ordinals and counts audit: numbers" in heading
            for path, line, *_ in listed if path == "AGENTS.md"] == [9]


STANDS = "scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File § Script Checks [Name: added-section-stands]"


def with_the_entry_point(work, fixtures, instructions):
    """-> a bakery's project holding the specs' entry point and the fixture given as its instructions."""
    return project(work, fixtures, {instructions: "AGENTS.md", "bakery-opening-hours": "specs/AGENTS.md"})


def found_in_the_instructions(root):
    return [(rule, line) for rule, path, line, _ in spec_checks.check(root) if path == "AGENTS.md"]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File § Script Checks [Name: added-section-stands]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@READS_TWICE
def test_root_instructions_holding_the_added_section_are_not_reported_as_without_it(work, fixtures):
    root = with_the_entry_point(work, fixtures, "bakery-agent-instructions-with-the-same-faults-twice")
    assert STANDS not in {rule for rule, _ in found_in_the_instructions(root)}


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File § Script Checks [Name: added-section-stands]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("instructions", [
    pytest.param(key, id=named, marks=pytest.mark.reads("audit-scope-table.md", key)) for named, key in [
        ("titled-otherwise", "bakery-agent-instructions-titling-the-added-section-otherwise"),
        ("missing", "bakery-agent-instructions-without-the-added-section")]])
def test_root_instructions_without_the_added_section_are_reported_and_read_no_further(work, fixtures, instructions):
    root = with_the_entry_point(work, fixtures, instructions)
    assert found_in_the_instructions(root) == [(STANDS, 1)]
    told, = (message for _, path, _, message in spec_checks.check(root) if path == "AGENTS.md")
    assert '"Spec of Record"' in told and "specs/AGENTS.md" in told


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-scope-table.md", "bakery-agent-instructions-with-a-section-beneath-the-added-one")
def test_the_added_part_runs_to_the_next_section_of_its_level_with_the_sections_beneath_it(work, fixtures):
    root = with_the_entry_point(work, fixtures, "bakery-agent-instructions-with-a-section-beneath-the-added-one")
    bold = {line for rule, line in found_in_the_instructions(root) if "Emphasis" in rule}
    assert bold == {9, 13}


@pytest.mark.action("--check-scope")
@pytest.mark.passes
@READS_TWICE
def test_a_warning_of_the_root_instructions_is_given_for_the_added_part_alone(fixtures):
    read, warned = scope(fixtures, TWICE), []
    read.warned += [("a rule", "AGENTS.md", 5, "the bakery's own"), ("a rule", "AGENTS.md", 9, "the added part")]
    spec_checks.check(read, warned)
    assert [line for _, path, line, _ in warned if path == "AGENTS.md"] == [9]
