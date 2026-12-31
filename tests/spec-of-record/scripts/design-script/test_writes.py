"""What an action writes: no design but the one it is run on, nothing in the designs naming a design that finishes,
and, of an action that checks or shows, no file at all."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, design_documents as dd, held, workstack
import spec_text

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"),
              pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete"),
              pytest.mark.reads("design-script-workstack.md", "design-waiting-on-the-ferry", "pier-closed-abandoned",
                  "quay-rebuilt-in-progress", "tide-tables-printed-complete")]
PLANS = ".ai/plans/design-specs"
RESEARCH, REVIEW = REPORTS + "/handed-off-judgment/1.md", REPORTS + "/independent-review/1.md"
# a design naming the one acted on, in the plans folder and in its archive
WAITING = {"design-waiting-on-the-ferry": PLANS + "/waits-on-it.md"}
KEPT = {"design-waiting-on-the-ferry": PLANS + "/archive/waits-on-it.md"}


def around(work, fixtures, placed):
    """-> the root of a project holding the workstack, a design naming the design acted on in the plans folder and one
    in its archive, and each fixture placed."""
    workstack(work, fixtures, KEPT)
    return workstack(work, fixtures, {**WAITING, **placed})


def others(files, own=DESIGN):
    return {path: text for path, text in files.items() if path != own}


@pytest.mark.passes
@pytest.mark.parametrize("key, action, value", [
    pytest.param("ferry-design-applying-edited-since-its-stamp", dd.stamp_validation, DESIGN, marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-applying-edited-since-its-stamp"), pytest.mark.action("--stamp-validation")]),
    pytest.param("ferry-design-drafted-naming-a-complete-design", dd.free_design, DESIGN, marks=[pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design"), pytest.mark.action("--free-design")]),
    pytest.param("ferry-design-drafted", dd.log_entry, [DESIGN, "user-edit", "Places=docs/guide.md"], marks=[pytest.mark.reads("design-script-designs.md", "ferry-design-drafted"), pytest.mark.action("--log-entry")]),
])
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
def test_writing_action_writes_the_design_it_is_run_on_alone(fixtures, work, monkeypatch, key, action, value):
    root = around(work, fixtures, {key: DESIGN, "ferry-research-report": RESEARCH})
    before = held(root)
    assert acted(monkeypatch, root, action, value) == 0
    after = held(root)
    assert after[DESIGN] != before[DESIGN] and others(after) == others(before)


@pytest.mark.action("--take-up-report")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back")
def test_take_up_writes_the_report_alone(fixtures, work, monkeypatch):
    root = around(work, fixtures, {"ferry-design-drafted": DESIGN, "review-handed-back": REVIEW})
    before = held(root)
    assert acted(monkeypatch, root, dd.take_up_report, REVIEW) == 0
    after = held(root)
    assert "## Hand-back" in after[REVIEW].decode("utf-8") and others(after, REVIEW) == others(before, REVIEW)


@pytest.mark.action("--refresh-links")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_refreshing_the_links_writes_no_design(fixtures, work, monkeypatch):
    root = around(work, fixtures, {"ferry-design-drafted": DESIGN})
    before = held(root, ".ai/plans")
    assert acted(monkeypatch, root, dd.refresh_links, ".") == 0
    assert held(root, ".ai/plans") == before


@pytest.mark.action("--check-design-names")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
def test_design_naming_one_unfinished_is_blocked_by_it(fixtures, work, monkeypatch, capsys):
    root = around(work, fixtures, {"ferry-design-applying": DESIGN})
    assert acted(monkeypatch, root, dd.check_design_names, WAITING["design-waiting-on-the-ferry"]) == 0
    assert "blocked by %s, unfinished" % NAME in capsys.readouterr().out


@pytest.mark.action("--check-design-names")
@pytest.mark.reports
@pytest.mark.parametrize("placed, reading", [pytest.param({"ferry-design-complete-naming-a-gone-design": DESIGN}, "finished",
    marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-complete-naming-a-gone-design")), ({}, "gone")])
def test_design_naming_one_that_finishes_reads_it_from_the_files_as_they_stand(fixtures, work, monkeypatch, capsys, placed, reading):
    root = around(work, fixtures, placed)
    assert acted(monkeypatch, root, dd.check_design_names, WAITING["design-waiting-on-the-ferry"]) == 1
    out = capsys.readouterr().out
    assert "== check-design-names waits-on-it" in out and "its Depends On Designs names %s, %s" % (NAME, reading) in out


@pytest.mark.parametrize("action, value", [
    pytest.param(dd.check_cited_headings, DESIGN, marks=pytest.mark.action("--check-cited-headings")),
    pytest.param(dd.check_design_form, DESIGN, marks=pytest.mark.action("--check-design-form")),
    pytest.param(dd.check_activities, DESIGN, marks=pytest.mark.action("--check-activities")),
    pytest.param(dd.check_scope_of_steps, DESIGN, marks=pytest.mark.action("--check-scope")),
    pytest.param(dd.check_design, DESIGN, marks=pytest.mark.action("--check-design")),
    pytest.param(dd.check_workstack, PLANS, marks=pytest.mark.action("--check-workstack")),
    pytest.param(dd.show_workstack, PLANS, marks=pytest.mark.action("--show-workstack")),
    pytest.param(dd.show_design, DESIGN, marks=pytest.mark.action("--show-design")),
    pytest.param(dd.check_design_names, DESIGN, marks=pytest.mark.action("--check-design-names")),
    pytest.param(dd.show_dependents, (DESIGN, "guide-says-when-the-ferry-runs"), marks=pytest.mark.action("--show-dependents")),
    pytest.param(dd.show_validation, DESIGN, marks=pytest.mark.action("--show-validation")),
    pytest.param(dd.show_index_rows, DESIGN, marks=pytest.mark.action("--show-index-rows")),
    pytest.param(dd.show_phase, DESIGN, marks=pytest.mark.action("--show-phase")),
    pytest.param(dd.check_handed_back, REVIEW, marks=pytest.mark.action("--check-handed-back")),
    pytest.param(dd.check_audits, DESIGN, marks=pytest.mark.action("--check-audits")),
    pytest.param(dd.check_changed_files, DESIGN, marks=pytest.mark.action("--check-changed-files")),
    pytest.param(dd.check_constructs, "docs/guide.md", marks=pytest.mark.action("--check-constructs")),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-approved-researched")
@pytest.mark.reads("design-script-reports.md", "ferry-research-report")
@pytest.mark.reads("design-script-handed-back.md", "review-handed-back")
def test_action_that_checks_or_shows_writes_no_file(fixtures, work, monkeypatch, action, value):
    root = around(work, fixtures, {"ferry-design-approved-researched": DESIGN, "ferry-research-report": RESEARCH,
                                   "review-handed-back": REVIEW})
    before = held(root)
    acted(monkeypatch, root, action, value)
    assert held(root) == before


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.parametrize("action, value", [
    pytest.param(dd.check_activities, DESIGN, marks=pytest.mark.action("--check-activities")),
    pytest.param(dd.log_entry, [DESIGN, "drafting-finished"], marks=pytest.mark.action("--log-entry")),
])
@pytest.mark.reads("design-script-fields.md", "pending-passed-review")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_a_validation_without_its_entry_is_reported_and_left_to_the_next_validation(fixtures, work, monkeypatch, capsys, action, value):
    import json
    root = around(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    dd.save_attempt(dd.validation_folder(root / DESIGN) / "trial.pending", json.loads(fixtures["pending-passed-review"]))
    before = held(root)
    assert acted(monkeypatch, root, action, value) == 1
    assert capsys.readouterr().out.count("an earlier validation has no entry of its outcome") == 1
    assert held(root) == before


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: saved-validations-match]
@pytest.mark.action("--check-design", "--check-activities")
@pytest.mark.passes("--check-activities", "activity-evidence-complete", "saved-validations-match")
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
@pytest.mark.parametrize("result", ["failed", "passed", "interrupted"])
def test_recovery_publishes_each_validation_once(fixtures, work, monkeypatch, result):
    root = around(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    path = dd.validation_folder(root / DESIGN) / "trial.pending"
    item = {"purpose": "review"}
    if result != "interrupted":
        item["outcome"] = result
    # the same outcome found again, as after an end between the entry's writing and the attempt's closing
    for _ in range(2):
        dd.save_attempt(path, item)
        acted(monkeypatch, root, dd.check_design, DESIGN)
        recorded = [(kind, dd.activity_data(fields)["subject"]) for kind, _, fields in dd.log_entries(spec_text.read(root / DESIGN))
                    if kind in dd.VALIDATIONS and dd.activity_data(fields)["value"] == "trial"]
        assert recorded == [("validation-" + result, "review")] and not path.exists()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
# @canon-spec specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: saved-validations-match]
@pytest.mark.action("--check-activities", "--check-design")
@pytest.mark.reports("--check-activities", "activity-evidence-complete", "saved-validations-match")
@pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")
def test_recorded_validation_at_odds_with_its_entry_is_reported(fixtures, work, monkeypatch, capsys):
    root = around(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    path = dd.validation_folder(root / DESIGN) / "trial.pending"
    dd.save_attempt(path, {"purpose": "review", "outcome": "passed"})
    acted(monkeypatch, root, dd.check_design, DESIGN)
    dd.save_attempt(path.with_suffix(".recorded"), {"purpose": "approval", "outcome": "passed"})
    before = held(root)
    capsys.readouterr()
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "conflicting validation result for trial" in capsys.readouterr().out and held(root) == before
