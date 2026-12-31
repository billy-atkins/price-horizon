"""The audit's check of the records of the scopes Spec of Record governs, where the project holds the file holding it: its
scopes, each with its parent, are those the script reads, and so are the working files the table of working files
names, and each file or folder a scope names in backticks stands."""
import pytest

from audit_set import scope, spec_checks, spec_text

pytestmark = [pytest.mark.reads("audit-scope-table.md", "bakery-agent-instructions", "bakery-opening-hours")]
SCOPES_HOME = "specs/methodology/scope/what-spec-of-record-governs.md"
WORKING_FILES = "specs/methodology/working-files/kinds-of-working-file.md"
BAKERY = {"records-of-every-scope": SCOPES_HOME, "bakery-agent-instructions": "AGENTS.md", "bakery-readme": "README.md",
          "bakery-opening-hours": "docs/opening-hours.md"}
WITHOUT_CODE = [pair for pair in spec_text.SCOPES if pair[0] != "code"]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("left_out", [pytest.param(None, marks=pytest.mark.reads("audit-scope-table.md", "records-of-every-scope")),
    "records-of-every-scope"], ids=["records-held", "no-file-held"])
@pytest.mark.reads("audit-scope-table.md", "bakery-readme")
def test_records_of_every_scope_naming_what_stands_pass(fixtures, left_out):
    placed = {k: p for k, p in BAKERY.items() if k != left_out}
    assert spec_checks.scope_findings(scope(fixtures, placed)) == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("left_out, added, message", [
    pytest.param("records-of-every-scope", {"records-without-code": SCOPES_HOME},
     "the scopes, each with its parent, are %s, not the ones the script reads, %s" % (WITHOUT_CODE, list(spec_text.SCOPES)),
     marks=pytest.mark.reads("audit-scope-table.md", "bakery-readme", "records-without-code")),
    pytest.param("records-of-every-scope", {"scope-section-without-records": SCOPES_HOME},
     "the section holds no section titled Scopes",
     marks=pytest.mark.reads("audit-scope-table.md", "bakery-readme", "scope-section-without-records")),
    pytest.param("bakery-readme", {}, "the scope documentation names README.md, which does not exist",
        marks=pytest.mark.reads("audit-scope-table.md", "records-of-every-scope")),
], ids=["a-scope-missing", "no-records", "a-home-missing"])
def test_records_out_of_step_with_the_scopes_or_the_files_are_reported(fixtures, left_out, added, message):
    placed = {k: p for k, p in BAKERY.items() if k != left_out} | added
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, line, m) for _, path, line, m in found] == [(SCOPES_HOME, 0, message)]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-scope-table.md", "records-of-every-scope", "bakery-readme")
@pytest.mark.reads("audit-ignored.md", "bakery-working-files")
def test_working_files_other_than_the_script_s_are_reported(fixtures):
    placed = BAKERY | {"bakery-working-files": WORKING_FILES}
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, m) for _, path, _, m in found] == [(WORKING_FILES, "the working files are ['.bakery/drafts/', "
        "'.bakery/oven-log.md'], not the ones the script reads, %s" % list(spec_text.WORKING_FILE_PATHS))]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-scope-table.md", "scope-section-without-records", "bakery-readme")
@pytest.mark.reads("audit-ignored.md", "bakery-working-files")
def test_missing_records_of_scopes_hide_no_finding_of_the_working_files(fixtures):
    placed = {k: p for k, p in BAKERY.items() if p != SCOPES_HOME} | {"scope-section-without-records": SCOPES_HOME, "bakery-working-files": WORKING_FILES}
    found = spec_checks.scope_findings(scope(fixtures, placed))
    assert [(path, line) for _, path, line, _ in found] == [(WORKING_FILES, 0), (SCOPES_HOME, 0)]
