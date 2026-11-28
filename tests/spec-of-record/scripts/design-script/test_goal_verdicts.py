"""Goal identities, verdict attribution and the boundaries of research evidence."""
import pytest

from design_script_set import design_documents as dd


@pytest.mark.parametrize("kind", ["goal", "objective"])
def test_report_name_follows_its_identity_after_renames_and_reuse(kind):
    plan = {kind + "s": ["crossing"], "major": 1, "name_history": {
        (1, kind, "first-record"): [((1, 0, 0), "crossing"), ((1, 1, 0), "winter"),
                                   ((1, 2, 0), "summer"), ((1, 3, 0), None)],
        (1, kind, "second-record"): [((1, 4, 0), "crossing")],
    }}
    for minor, name in enumerate(("crossing", "winter", "summer")):
        assert dd.resolve_report_name(plan, kind, name, (1, minor, 0)) == ("first-record", None)
    assert dd.resolve_report_name(plan, kind, "winter", (1, 0, 0)) is None
    assert dd.resolve_report_name(plan, kind, "crossing", (1, 3, 0)) is None
    assert dd.resolve_report_name(plan, kind, "crossing", (1, 4, 0)) == ("second-record", "crossing")
    assert dd.resolve_report_name(plan, kind, "crossing", None) is None


def test_keyed_step_cannot_borrow_its_siblings_change():
    first = dd.place_of("`docs/guide.md § Ferry [Name: winter]`")
    other = dd.place_of("`docs/guide.md § Ferry [Name: summer]`")
    section = dd.place_of("`docs/guide.md § Ferry`")
    assert dd.reaches(first, first) and dd.reaches(section, first) and dd.reaches(other, section)
    assert not dd.reaches(first, other)


def test_shared_legacy_reason_needs_individual_attribution():
    legacy = {"Goals": "crossing-times\npassenger-fares", "Impact": "changes\napplies", "Reason": "The guide names fares."}
    assert dd.assessment_verdicts(legacy) == []
    legacy["Goals"] = "crossing-times"
    assert dd.assessment_verdicts(legacy)[0]["Goal"] == "crossing-times"
