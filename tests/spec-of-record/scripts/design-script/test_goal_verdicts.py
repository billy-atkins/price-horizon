"""Goal identities, verdict attribution and the boundaries of research evidence."""
import pytest

from design_script_set import design_documents as dd


@pytest.mark.parametrize("name, version, expected", [
    pytest.param("crossing", (1, 0, 0), ("first-record", None), id="its-first-name"),
    pytest.param("winter", (1, 1, 0), ("first-record", None), id="renamed"),
    pytest.param("summer", (1, 2, 0), ("first-record", None), id="renamed-again"),
    pytest.param("winter", (1, 0, 0), None, id="a-name-not-yet-given"),
    pytest.param("crossing", (1, 3, 0), None, id="a-name-of-no-record-then"),
    pytest.param("crossing", (1, 4, 0), ("second-record", "crossing"), id="reused-by-a-later-record"),
    pytest.param("crossing", None, None, id="read-at-no-version"),
])
@pytest.mark.parametrize("kind", ["goal", "objective"])
def test_a_reports_name_is_the_record_holding_it_at_the_version_read(kind, name, version, expected):
    plan = {kind + "s": ["crossing"], "major": 1, "name_history": {
        (1, kind, "first-record"): [((1, 0, 0), "crossing"), ((1, 1, 0), "winter"),
                                   ((1, 2, 0), "summer"), ((1, 3, 0), None)],
        (1, kind, "second-record"): [((1, 4, 0), "crossing")],
    }}
    assert dd.resolve_report_name(plan, kind, name, version) == expected


SECTION, WINTER, SUMMER = "`docs/guide.md § Ferry`", "`docs/guide.md § Ferry [Name: winter]`", "`docs/guide.md § Ferry [Name: summer]`"


@pytest.mark.parametrize("what, area, reached", [
    pytest.param(WINTER, WINTER, True, id="itself"), pytest.param(SECTION, WINTER, True, id="a-part-within-it"),
    pytest.param(SUMMER, SECTION, True, id="the-section-holding-it"), pytest.param(WINTER, SUMMER, False, id="a-sibling"),
])
def test_a_place_reaches_what_holds_it_or_lies_within_it_and_no_sibling(what, area, reached):
    assert dd.reaches(dd.place_of(what), dd.place_of(area)) == reached


@pytest.mark.parametrize("goals, attributed", [
    pytest.param("crossing-times\npassenger-fares", [], id="shared-by-two-goals"),
    pytest.param("crossing-times", ["crossing-times"], id="one-goals-own"),
])
def test_an_earlier_reason_gives_a_verdict_to_one_goal_alone(goals, attributed):
    legacy = {"Goals": goals, "Impact": "changes", "Reason": "The guide names fares."}
    assert [verdict["Goal"] for verdict in dd.assessment_verdicts(legacy)] == attributed
