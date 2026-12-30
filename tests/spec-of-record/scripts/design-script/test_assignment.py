"""What the assignment of a reading of applied work owes: --prepare-assignment's units of a file of text and of a file of
code, the evaluation cases a project declares, and the readers of the fixtures it owes, held against the evidence a
review gives."""
import pytest
import spec_text

from design_script_set import (GUIDE_TESTS, TEST_FIXTURES, TEST_FOLDER, design_documents as dd, make_test_set, project)

FARES = "docs/fares.md"


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide-with-linked-crossings")
def test_each_linked_crossing_has_its_own_assignment_unit(fixtures):
    units = dd.text_units("docs/guide.md", fixtures["island-guide-with-linked-crossings"])
    section = "docs/guide.md § The Ferry"
    assert units[section + " [Name: `docs/winter.md`]"][1] == {8}
    assert units[section + " [Name: `docs/summer.md`]"][1] == {9}
    assert units[section][1].isdisjoint({8, 9})


def units_changed(before, after):
    """-> the units of the fares guide whose digest the change from before to after moved."""
    old, new = dd.text_units(FARES, before), dd.text_units(FARES, after)
    return {unit for unit, (digest, _) in new.items() if old.get(unit, (None,))[0] != digest}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-fares-guide", "ferry-fares-guide-opening-the-harbour-earlier")
def test_a_changed_row_of_a_collection_owes_that_row_alone(fixtures):
    before, after = fixtures["ferry-fares-guide"], fixtures["ferry-fares-guide-opening-the-harbour-earlier"]
    assert units_changed(before, after) == {FARES + " § Ferry Fares § Ferry Stops [Stop: Harbour]"}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("audit-case-evidence.md", "ferry-fares-guide", "ferry-fares-guide-raising-the-weekday-fare")
def test_a_changed_row_of_a_logic_construct_owes_the_whole_construct(fixtures):
    before, after = fixtures["ferry-fares-guide"], fixtures["ferry-fares-guide-raising-the-weekday-fare"]
    assert units_changed(before, after) == {FARES + " § Ferry Fares § Fare by Day"}
    assert not any(unit.startswith(FARES + " § Ferry Fares § Fare by Day [") for unit in dd.text_units(FARES, before))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.parametrize("key, path, units", [
    pytest.param(key, path, units, marks=pytest.mark.reads("search-corpus-code.md", key))
    for key, path, units in [
        ("ledger-python", "src/ledger.py", ["Base", "Ledger", "Receipt", "append_entry"]),
        ("ledger-typescript", "src/ledger.ts", ["Auditable", "Base", "Ledger", "appendEntry"]),
        ("ledger-tsx", "src/ledger.tsx", ["Ledger", "Store", "Store.save"]),
        ("ledger-csharp", "src/Ledger.cs", ["Base", "Ledger"]),
    ]
])
def test_code_in_each_language_the_search_parses_owes_its_units_of_code(fixtures, key, path, units):
    assert set(dd.text_units(path, fixtures[key])) == {path, *(path + "::" + unit for unit in units)}


@pytest.mark.parametrize("key, path, wrote, unit", [
    pytest.param("ledger-typescript-returning-a-copy", "ledger.ts", "receipt.copy()", ["function appendEntry", "receipt.copy()", "}"],
                 marks=pytest.mark.reads("search-corpus-code.md", "ledger-typescript-returning-a-copy")),
    pytest.param("ferry-diagnosis", "diagnosis.md", "**Account:**", ["**Root Cause:**", "**Question:**", "**Description:**", "**Account:**"],
                 marks=pytest.mark.reads("design-script-ferry.md", "ferry-diagnosis")),
], ids=["a-function-in-typescript", "a-record"])
def test_a_line_the_change_wrote_rewrites_the_unit_holding_it_and_no_other(fixtures, work, key, path, wrote, unit):
    root = project(work, fixtures, {key: path})
    lines = fixtures[key].split("\n")
    at = next(n for n, line in enumerate(lines, 1) if wrote in line)
    [(first, last)] = dd.rewritten_units(root, {path: {at}})[path]
    held = [line for line in lines[first - 1:last] if line.strip()]
    assert len(held) == len(unit) and all(words in line for words, line in zip(unit, held))


@pytest.mark.usefixtures("terraform_naming_no_definition")
@pytest.mark.reads("search-corpus-code.md", "hcl-test-file")
def test_a_line_written_in_code_holding_no_definition_rewrites_the_whole_file(fixtures, work):
    root = project(work, fixtures, {"hcl-test-file": "fares.tftest.hcl"})
    whole = (1, len((root / "fares.tftest.hcl").read_text(encoding="utf-8").split("\n")))
    assert dd.rewritten_units(root, {"fares.tftest.hcl": {2}}) == {"fares.tftest.hcl": [whole]}


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.reports
@pytest.mark.reads("audit-case-evidence.md", "unit-table-giving-an-entry-its-whole-section")
def test_a_unit_the_canons_table_gives_and_the_script_does_not_carry_out_is_refused(fixtures):
    # the action reports the table's fault, as it reports any canon table giving no decision it can carry out
    with pytest.raises(dd.CanonTableError, match="gives a part of a collection of entries the whole section"):
        dd.unit_table_held(fixtures["unit-table-giving-an-entry-its-whole-section"])


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-assignment-owes-its-units]
@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
def test_the_canons_own_table_of_units_is_one_the_script_carries_out():
    assert dd.unit_table_held()


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
def test_checking_the_unit_table_reads_only_its_home_on_first_use(monkeypatch):
    reads = []
    read = spec_text.read

    def counted(path):
        reads.append(path)
        return read(path)

    monkeypatch.setattr(spec_text, "read", counted)
    monkeypatch.setattr(spec_text, "canon_texts", lambda: pytest.fail("The unit table needs no canon inventory"))
    dd.unit_table_held.cache_clear()
    try:
        assert dd.unit_table_held()
        assert dd.unit_table_held()
        assert reads == [spec_text.own_files() / dd.UNIT_HOME]
    finally:
        dd.unit_table_held.cache_clear()


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
@pytest.mark.parametrize("key, valid", [
    pytest.param(key, valid, marks=[pytest.mark.reads("design-script-test-coverage.md", key), pytest.mark.passes if valid else pytest.mark.reports])
    for key, valid in [("eval-case", True), ("eval-case-leaving-out-its-scope", False), ("eval-case-leaving-out-its-checks", False),
                       ("eval-case-leaving-out-its-task", False), ("eval-case-leaving-out-its-criteria", False)]
])
def test_an_eval_case_declares_each_field_its_type_requires(fixtures, work, key, valid):
    place = TEST_FOLDER + "/evals/ferry-script-read.json"
    cases, gaps = dd.eval_case_checks(project(work, fixtures, {key: place}), ["code"])
    assert (cases, gaps) == (({"ferry-script-read": {"Skill form"}}, []) if valid else ({}, ["invalid eval declaration: " + place]))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]
@pytest.mark.action("--check-settled-report")
@pytest.mark.parametrize("changed, case, missing_reader", [
    pytest.param(GUIDE_TESTS, "reader-only", True, marks=[
        pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "reader-only-assignment", "reader-only-review")]),
    pytest.param(TEST_FIXTURES + "/guide.md", "fixture-only", True, marks=[
        pytest.mark.reports, pytest.mark.reads("audit-case-evidence.md", "fixture-only-assignment", "fixture-only-review")]),
    pytest.param(TEST_FIXTURES + "/guide.md", "fixture-with-reader", False, marks=[
        pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "fixture-with-reader-assignment", "fixture-with-reader-review")]),
    pytest.param(TEST_FIXTURES + "/index.md", "index-only", False, marks=[
        pytest.mark.passes, pytest.mark.reads("audit-case-evidence.md", "index-only-assignment", "index-only-review")]),
])
@pytest.mark.reads("design-script-test-runs.md", "test-runner-conftest", "test-runner-settings")
@pytest.mark.reads("design-script-test-sets.md", "fixture-file-of-one-line", "guide-script", "guide-set-conftest",
                   "guide-set-tests", "index-listing-one-file")
def test_applied_review_compares_a_fixture_with_its_collected_reader(fixtures, work, changed, case, missing_reader):
    root = make_test_set(work, fixtures)
    report = work / "review.md"
    revision = dd.evidence_revision(root)
    report.with_suffix(".assignment.json").write_text(fixtures[case + "-assignment"].replace("REVISION", revision), encoding="utf-8")
    text = fixtures[case + "-review"].replace("REVISION", revision)
    link = "tests/spec-of-record/fixtures/guide.md [Fixture: quay-line] -> scripts.guide.test_guide::test_the_quay_is_named"
    assert dd.assigned_evidence(root, report, text, [changed]) == (
        ["Skill form: inventory missing " + link] if missing_reader else [])
