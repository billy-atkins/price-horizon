"""The audit's check of the table of the scopes Spec of Record governs, where the project holds the file holding it: its
scopes, each with its parent, are those the script reads, and so are the working files the table of working files
names, and each file or folder a row names in backticks stands."""
import pytest

from audit_set import scope, spec_checks, spec_text

pytestmark = [pytest.mark.reads("audit-scope-table.md", "bakery-agent-instructions", "bakery-opening-hours")]
TABLE = "specs/methodology/scope/what-spec-of-record-governs.md"
WORKING_FILES = "specs/methodology/working-files/kinds-of-working-file.md"
BAKERY = {"scope-table-of-every-scope": TABLE, "bakery-agent-instructions": "AGENTS.md", "bakery-readme": "README.md",
          "bakery-opening-hours": "docs/opening-hours.md"}
WITHOUT_CODE = [pair for pair in spec_text.SCOPES if pair[0] != "code"]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("left_out", [pytest.param(None, marks=pytest.mark.reads("audit-scope-table.md", "scope-table-of-every-scope")),
    "scope-table-of-every-scope"], ids=["table-held", "no-table-held"])
@pytest.mark.reads("audit-scope-table.md", "bakery-readme")
def test_a_table_of_every_scope_naming_what_stands_passes(fixtures, left_out):
    placed = {k: p for k, p in BAKERY.items() if k != left_out}
    assert spec_checks.scope_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("left_out, added, message", [
    pytest.param("scope-table-of-every-scope", {"scope-table-without-code": TABLE},
     "the scopes, each with its parent, are %s, not the ones the script reads, %s" % (WITHOUT_CODE, list(spec_text.SCOPES)),
     marks=pytest.mark.reads("audit-scope-table.md", "bakery-readme", "scope-table-without-code")),
    pytest.param("scope-table-of-every-scope", {"scope-section-without-a-table": TABLE},
     "the section holds no table named Scopes",
     marks=pytest.mark.reads("audit-scope-table.md", "bakery-readme", "scope-section-without-a-table")),
    pytest.param("bakery-readme", {}, "the documentation row names README.md, which does not exist",
        marks=pytest.mark.reads("audit-scope-table.md", "scope-table-of-every-scope")),
], ids=["a-scope-missing", "no-table", "a-home-missing"])
def test_a_table_out_of_step_with_the_scopes_or_the_files_is_reported(fixtures, left_out, added, message):
    placed = {k: p for k, p in BAKERY.items() if k != left_out} | added
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, line, m) for _, path, line, m in found] == [(TABLE, 0, message)]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-scope-table.md", "scope-table-of-every-scope", "bakery-readme")
@pytest.mark.reads("audit-ignored.md", "bakery-working-files")
def test_working_files_other_than_the_script_s_are_reported(fixtures):
    placed = BAKERY | {"bakery-working-files": WORKING_FILES}
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, m) for _, path, _, m in found] == [(WORKING_FILES, "the working files are ['.bakery/drafts/', "
        "'.bakery/oven-log.md'], not the ones the script reads, %s" % list(spec_text.WORKING_FILE_PATHS))]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-scope-table.md", "scope-section-without-a-table", "bakery-readme")
@pytest.mark.reads("audit-ignored.md", "bakery-working-files")
def test_a_missing_table_of_scopes_hides_no_finding_of_the_working_files(fixtures):
    placed = {k: p for k, p in BAKERY.items() if p != TABLE} | {"scope-section-without-a-table": TABLE, "bakery-working-files": WORKING_FILES}
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, line) for _, path, line, _ in found] == [(WORKING_FILES, 0), (TABLE, 0)]
