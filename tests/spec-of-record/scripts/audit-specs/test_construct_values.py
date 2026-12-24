"""The construct checks of a record type's Values cell: a cell holding a list of records of a cited type, `a list of`
and the citation of the type's definition, takes one of a Values cell's forms, and the words alone take none."""
import pytest

from audit_set import constructs

RULE = "modeling-constructs.md § Constructs § Construct"
BEDS = "specs/garden/beds.md"


def findings(fixtures, key):
    found, _, _ = constructs.run_checks({BEDS: fixtures[key]})
    return [(rule, line, message) for rule, _, line, message in found]


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-record-values.md", "beds-holding-plantings")
def test_a_list_of_a_cited_record_type_passes(fixtures):
    assert findings(fixtures, "beds-holding-plantings") == []


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Construct
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-constructs-record-values.md", "beds-holding-plantings-in-words")
def test_a_list_of_records_named_in_words_is_reported(fixtures):
    assert findings(fixtures, "beds-holding-plantings-in-words") == [
        (RULE, 26, "a Values cell in none of its forms: a list of plantings")]


# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-constructs-record-values.md", "beds-each-holding-a-table")
def test_two_records_each_nesting_a_table_pass(fixtures):
    found, _, _ = constructs.run_checks({"specs/application/beds.md": fixtures["beds-each-holding-a-table"]})
    assert found == []


@pytest.mark.reports
@pytest.mark.reads("audit-constructs-record-values.md", "bed-fields-required-on-conditions")
def test_under_a_changed_convention_a_condition_opening_with_no_listed_word_is_reported(fixtures):
    found = []
    with constructs.drafted_copy({}, {"Field.Required": ("yes", "no")}):
        constructs.check_decisions(BEDS, fixtures["bed-fields-required-on-conditions"], found)
    assert [(line, message) for _, _, line, message in found if "Required marker" in message] == [
        (13, "invalid Required marker: after harvest, expected yes or no or a condition")]


@pytest.mark.reports
@pytest.mark.reads("audit-constructs-record-values.md", "bed-fields-required-on-conditions")
def test_under_a_changed_convention_a_canon_holding_no_table_of_opening_words_is_reported_once(fixtures, monkeypatch):
    monkeypatch.setattr(constructs.opening_words, "held", set())
    monkeypatch.setattr(constructs, "OPENING_WORDS_HOME", (constructs.OPENING_WORDS_HOME[0], "Retitled"))
    found, _, _ = constructs.run_checks({BEDS: fixtures["bed-fields-required-on-conditions"]}, draft=True,
                                        decisions={"Field.Required": ("yes", "no")})
    assert [message for _, _, _, message in found if "words that open" in message or "after harvest" in message] == [
        "no table of the words that open a condition for presence under § Retitled"]
