"""What the design script reads of a design's header and of a diagnosis's fields, and what it says of a validation with
no entry of its outcome: the action that started it, or that it is running still."""
import pytest

from design_script_set import DESIGN, acted, design_documents as dd, held, project

DRAFTED = pytest.mark.reads("design-script-designs.md", "ferry-design-agreed-undrafted")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("purpose, action", [("review", "--check-design"), ("approval", "--stamp-validation")])
@DRAFTED
def test_an_abandoned_validation_names_the_action_that_started_it(fixtures, work, monkeypatch, capsys, purpose, action):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    folder = dd.validation_folder(root / DESIGN)
    dd.save_attempt(folder / "trial.pending", {"purpose": purpose})
    dd.validation_turn(root / DESIGN).free()  # the turn's file stays when its writer has gone
    before = held(root)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 1
    assert capsys.readouterr().out.count("run %s, which records it" % action) == 2
    assert held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
@DRAFTED
def test_a_validation_running_still_is_no_problem(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-agreed-undrafted": DESIGN})
    dd.save_attempt(dd.validation_folder(root / DESIGN) / "trial.pending", {"purpose": "review"})
    turn = dd.validation_turn(root / DESIGN)
    try:
        assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0
        assert "a validation of this design is running" in capsys.readouterr().out
        assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "drafting-finished"]) == 1
    finally:
        turn.free()
    assert "log the entry once it ends" in capsys.readouterr().out


@pytest.mark.parametrize("key, declared", [
    pytest.param("ferry-header-scope-of-the-canon", "canon-specs", marks=pytest.mark.reads("design-script-fields.md", "ferry-header-scope-of-the-canon")),
    pytest.param("ferry-header-without-a-scope", None, marks=pytest.mark.reads("design-script-fields.md", "ferry-header-without-a-scope")),
])
def test_a_design_gives_the_scope_it_declares_or_none(fixtures, key, declared):
    assert dd.design_scope_of(fixtures[key]) == declared


@pytest.mark.reads("design-script-fields.md", "ferry-header-scope-with-a-remark")
def test_a_scope_no_design_may_declare_is_refused_by_its_value(fixtures):
    with pytest.raises(dd.UndeclaredScope, match=r"canon-specs \(the canon\)"):
        dd.design_scope_of(fixtures["ferry-header-scope-with-a-remark"])


# @canon-spec specs/methodology/working-files/diagnosis.md § A Diagnosis § Script Checks [Name: diagnosis-whole-and-in-form]
@pytest.mark.passes
@pytest.mark.reads("design-script-fields.md", "ferry-diagnosis-scope-in-two-blocks")
def test_a_diagnosis_field_after_a_sentence_is_read(fixtures):
    scope = dd.read_diagnosis(fixtures["ferry-diagnosis-scope-in-two-blocks"])[3]
    assert scope == {"Question": "Is the scope too narrow?", "Answer": "It is not."}
