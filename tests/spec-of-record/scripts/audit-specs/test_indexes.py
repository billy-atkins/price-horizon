"""The audit's check that each folder of the specifications holds an index naming each file and folder beside it,
and nothing that is not there."""
import pytest

from audit_set import messages, scope, spec_checks

pytestmark = [pytest.mark.reads("audit-indexes.md", "harbor-nightly-fees", "index-of-a-harbor-guide")]
GUIDE = {"index-of-a-harbor-guide": "specs/index.md", "project-moorings": "specs/moorings.md",
         "index-of-the-harbor-fees": "specs/fees/index.md", "harbor-nightly-fees": "specs/fees/nightly.md"}


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-indexes.md", "index-of-the-harbor-fees")
@pytest.mark.reads("audit-whole-project.md", "project-moorings")
def test_folders_each_indexed_whole_pass(fixtures):
    assert spec_checks.index_findings(scope(fixtures, GUIDE)) == []


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
@pytest.mark.action("--check-scope")
@pytest.mark.parametrize("index, expected", [
    pytest.param("index-of-the-harbor-fees-and-their-rates", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-indexes.md", "index-of-the-harbor-fees-and-their-rates")]),
    pytest.param("index-of-the-harbor-fees", ["no row names rates.yaml"], marks=[pytest.mark.reports,
        pytest.mark.reads("audit-indexes.md", "index-of-the-harbor-fees")]),
])
@pytest.mark.reads("audit-indexes.md", "harbor-fee-rates")
@pytest.mark.reads("audit-whole-project.md", "project-moorings")
def test_a_file_that_is_no_markdown_is_named_by_its_index_too(fixtures, index, expected):
    placed = {k: p for k, p in GUIDE.items() if k != "index-of-the-harbor-fees"}
    placed |= {index: "specs/fees/index.md", "harbor-fee-rates": "specs/fees/rates.yaml"}
    assert messages(spec_checks.index_findings(scope(fixtures, placed))) == expected


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("left_out, message", [
    pytest.param("index-of-the-harbor-fees", "directory has no index.md", marks=pytest.mark.reads("audit-whole-project.md", "project-moorings")),
    pytest.param("project-moorings", "a row names moorings.md, which is not here", marks=pytest.mark.reads("audit-indexes.md",
        "index-of-the-harbor-fees")),
])
def test_a_folder_indexed_out_of_step_with_what_it_holds_is_reported(fixtures, left_out, message):
    placed = {k: p for k, p in GUIDE.items() if k != left_out}
    assert messages(spec_checks.index_findings(scope(fixtures, placed))) == [message]


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
@pytest.mark.action("--check-scope")
@pytest.mark.reads("audit-whole-project.md", "project-moorings")
@pytest.mark.parametrize("index, expected", [
    pytest.param("harbor-fee-index-different-subject", [], marks=[pytest.mark.passes,
        pytest.mark.reads("audit-indexes.md", "harbor-fee-index-different-subject")]),
    pytest.param("harbor-fee-index-repeated-entry", [
        "line 9 repeats the entry for nightly.md", "line 9 needs a name and one nonempty description cell"],
        marks=[pytest.mark.reports, pytest.mark.reads("audit-indexes.md", "harbor-fee-index-repeated-entry")]),
])
def test_index_entries_are_checked_for_structure_without_judging_description_text(fixtures, index, expected):
    placed = {k: p for k, p in GUIDE.items() if k != "index-of-the-harbor-fees"}
    placed[index] = "specs/fees/index.md"
    assert messages(spec_checks.index_findings(scope(fixtures, placed))) == expected
