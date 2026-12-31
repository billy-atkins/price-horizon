"""The lineage check of a design's frame: a change a place only inherits from an area covering it is answered at that
area and asks no entry of the place, whose frame entry holds the verdicts it holds of its own; a place changed by a
verdict of its own still needs its entry and a step. Each design's section is changed for the ferry's times, and its
winter subsection holds a verdict of its own for the fares, the research handed to the check as its evidence. And the
reports an area's answer rests on, each named in its Assessment, in the form the frame gives them."""
import pytest

from design_script_set import design_documents as dd
import design_documents._coverage as design_documents_coverage
import design_documents._fold_verdicts as design_documents_fold_verdicts

SOURCED = "ferry-step-with-goal-source"
TWICE_SOURCED = SOURCED + "-in-two-reports"
APPLYING, HOLDING, CHANGING = (SOURCED + "-and-winter-sailings-" + v for v in ("applying", "holding-the-sections-goal", "changing"))
FERRY, WINTER = "docs/guide.md § The Ferry", "docs/guide.md § The Ferry § Winter Sailings"
REPORT = ".ai/tmp/design-specs/ferry-times-in-the-guide/reports/handed-off-judgment/%d.md"


def reading(key, *rest):
    """-> a case of a test, the design of this key and the values given, declaring the one fixture it reads."""
    return pytest.param(key, *rest, marks=pytest.mark.reads("design-script-designs.md", key))


def lineage(fixtures, monkeypatch, key, winter):
    """-> what the lineage check reports of the design of this key, the winter subsection's verdict for the fares of
    the Impact given."""
    text = fixtures[key]
    evidence = {(dd.place_of("`%s`" % FERRY), "guide-says-when-the-ferry-runs"): ({"changes"}, REPORT % 1),
                (dd.place_of("`%s`" % WINTER), "passenger-fares"): ({winter}, REPORT % 2)}
    monkeypatch.setattr(design_documents_coverage, "admitted_research", lambda design, text, plan: (dict(evidence), None, []))
    monkeypatch.setattr(design_documents_fold_verdicts, "fold_verdicts", lambda plan, reports, evidence: None)
    return dd.verdict_lineage(None, text, dd.read_plan(text), [])


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.parametrize("key, winter", [reading(SOURCED, "none"), reading(APPLYING, "applies")])
def test_change_a_place_inherits_asks_no_entry_of_it(fixtures, monkeypatch, key, winter):
    assert lineage(fixtures, monkeypatch, key, winter) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", HOLDING)
def test_entry_holding_an_inherited_verdict_is_reported(fixtures, monkeypatch):
    assert lineage(fixtures, monkeypatch, HOLDING, "applies") == [
        "Assessments must identify every contributing goal and original report for `%s`" % WINTER]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.parametrize("key, said", [
    reading(SOURCED, "effective verdict for `%s` needs a frame entry or a supported scope decision" % WINTER),
    reading(CHANGING, "no step reaches the change at `%s`" % WINTER),
])
def test_place_changed_by_a_verdict_of_its_own_still_needs_its_entry_and_a_step(fixtures, monkeypatch, key, said):
    assert said in lineage(fixtures, monkeypatch, key, "changes")


def answered_twice(fixtures, monkeypatch, key):
    """-> what the lineage check reports of the design of this key, two reports each answering its one area."""
    evidence, answer = {}, (dd.place_of("`%s`" % FERRY), "guide-says-when-the-ferry-runs")
    for i in (1, 2):
        dd.combine_answer(evidence, answer, {"changes"}, REPORT % i)
    monkeypatch.setattr(design_documents_coverage, "admitted_research", lambda *args: (dict(evidence), [], []))
    text = fixtures[key]
    return dd.verdict_lineage(None, text, dd.read_plan(text), [])


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", TWICE_SOURCED)
def test_assessment_citing_each_report_that_answers_it_has_no_problem(fixtures, monkeypatch):
    assert answered_twice(fixtures, monkeypatch, TWICE_SOURCED) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", SOURCED)
def test_assessment_leaving_out_a_report_that_answers_it_is_reported(fixtures, monkeypatch):
    assert answered_twice(fixtures, monkeypatch, SOURCED) == [
        "Assessments must identify every contributing goal and original report for `%s`" % FERRY]


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.passes
@pytest.mark.parametrize("key", [reading("areas-citing-one-report"), reading("areas-listing-one-report"), reading("areas-listing-two-reports")])
def test_source_holding_its_reports_passes_its_form(fixtures, key):
    assert dd.check_frame_records(dd.AREAS, fixtures[key]) == []


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
@pytest.mark.action("--check-design-form")
@pytest.mark.reports
@pytest.mark.parametrize("key", [reading("areas-citing-no-report"), reading("areas-listing-a-report-in-prose"),
                                 reading("areas-citing-evidence-in-place-of-a-report")])
def test_source_holding_no_report_place_is_reported(fixtures, key):
    assert dd.check_frame_records(dd.AREAS, fixtures[key]) == [
        "assessed area `%s` needs a goal and its original reports in each Assessment" % FERRY]
