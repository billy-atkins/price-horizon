"""The audit's check that each working file the table of working files names is ignored by a line of the project's
ignore file naming it or a folder holding it, and un-ignored by none, a line ending in a slash naming a folder alone."""
import tempfile

import pytest

from audit_set import scope, spec_checks, spec_text

WORKING_FILES = "specs/methodology/working-files/kinds-of-working-file.md"


@pytest.fixture(autouse=True)
def git_temp_folder(work, monkeypatch):
    monkeypatch.setattr(tempfile, "tempdir", str(work))


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.parametrize("ignore", [
    pytest.param(key, marks=pytest.mark.reads("audit-ignored.md", "bakery-working-files", key))
    for key in ("ignore-the-bakery-folder", "ignore-the-bakery-folder-but-its-log", "exclude-the-log-again")
])
def test_each_working_file_ignored_passes(fixtures, ignore):
    placed = {"bakery-working-files": WORKING_FILES, ignore: ".gitignore"}
    assert spec_checks.ignored_findings(scope(fixtures, placed)) == []


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.parametrize("table, ignore, message", [
    pytest.param(table, ignore, message, marks=pytest.mark.reads("audit-ignored.md", table, ignore))
    for table, ignore, message in [
        ("bakery-working-files", "ignore-the-drafts-alone", "a working file is not ignored: .bakery/oven-log.md"),
        ("bakery-working-files", "open-the-log", "a working file is not ignored: .bakery/oven-log.md"),
        ("bakery-working-files", "ignore-the-log-as-a-folder", "a working file is not ignored: .bakery/oven-log.md"),
        ("bakery-working-files", "ignore-the-log-after-a-blank-line", "a working file is not ignored: .bakery/drafts/"),
        ("bakery-working-files-under-a-table-of-ovens", "ignore-the-drafts-alone", "a working file is not ignored: .bakery/oven-log.md"),
        ("bakery-working-files-naming-no-path", "ignore-the-bakery-folder", "the table of working files names no path to check"),
        ("bakery-working-files-untabled", "ignore-the-bakery-folder", "no table of working files to check"),
    ]
])
def test_a_working_file_left_unignored_is_reported(fixtures, table, ignore, message):
    placed = {table: WORKING_FILES, ignore: ".gitignore"}
    findings = spec_checks.ignored_findings(scope(fixtures, placed))
    assert [(rule, detail) for rule, _, _, detail in findings] == [(WORKING_FILES + " § Kinds of Working File", message)]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
@pytest.mark.reads("audit-ignored.md", "bakery-working-files-under-a-table-of-ovens")
def test_the_table_of_working_files_is_found_by_its_reference_key_wherever_its_column_stands(fixtures):
    assert spec_text.working_files_table(fixtures["bakery-working-files-under-a-table-of-ovens"]) == [".bakery/drafts/", ".bakery/oven-log.md"]
