"""A design's Status read against the states a design moves through: a Status missing or written as none of them is no
state, never an unfinished design. The design's own such Status is reported and refused by every action writing it;
a named design's blocks the design naming it, and the workstack lists it apart."""
import pytest

from design_script_set import DESIGN, NAME, WORKSTACK_READS, acted, design_documents as dd, held, workstack

pytestmark = WORKSTACK_READS
PLANS = ".ai/plans/design-specs"
DRAFTED = "ferry-design-drafted-naming-an-unfinished-design"
COMPLETED, NO_STATUS = DRAFTED + "-its-status-completed", DRAFTED + "-holding-no-status"
QUAY = "quay-rebuilt-its-status-completed"
OWN = [pytest.param(key, shown, marks=pytest.mark.reads("design-script-workstack.md", key))
       for key, shown in ((COMPLETED, "`completed`"), (NO_STATUS, "missing"))]
NO_STATE = "Status no state, each one a design whose state the user names before any act on it:"


def naming_a_quay_with_no_state(work, fixtures):
    """-> the root of a project whose ferry design names the quay's rebuilding, its Status written completed."""
    return workstack(work, fixtures, {DRAFTED: DESIGN, QUAY: PLANS + "/quay-rebuilt.md"})


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.action("--check-design-names")
@pytest.mark.reports
@pytest.mark.parametrize("key, shown", OWN)
def test_own_status_no_state_is_reported_beside_the_names(fixtures, work, monkeypatch, capsys, key, shown):
    root = workstack(work, fixtures, {key: DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.check_design_names, DESIGN) == 1
    out = capsys.readouterr().out
    assert "its Status is %s, which is no state of a design" % shown in out and dd.STATUS_RULE in out
    assert "blocked by quay-rebuilt, unfinished" in out and "\n1 problem\n" in out and held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.action("--check-design-names")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", DRAFTED, QUAY)
def test_named_design_whose_status_is_no_state_blocks_the_design_naming_it(fixtures, work, monkeypatch, capsys):
    root = naming_a_quay_with_no_state(work, fixtures)
    assert dd.read_name({n: dict(f) for n, f, _, _ in dd.read_designs(root / PLANS)}, "quay-rebuilt") == "unfinished"
    assert acted(monkeypatch, root, dd.check_design_names, DESIGN) == 0
    assert "blocked by quay-rebuilt, unfinished, its Status `completed`, no state, until its own builder writes a state" in capsys.readouterr().out


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.reports
@pytest.mark.parametrize("action", [
    pytest.param(dd.free_design, marks=pytest.mark.action("--free-design")),
    pytest.param(dd.stamp_validation, marks=pytest.mark.action("--stamp-validation")),
])
@pytest.mark.parametrize("key, shown", OWN)
def test_design_whose_status_is_no_state_is_written_by_no_action(fixtures, work, monkeypatch, capsys, action, key, shown):
    root = workstack(work, fixtures, {key: DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, action, DESIGN) == 1
    assert "its Status is %s, which is no state of a design" % shown in capsys.readouterr().out and held(root) == before


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.parametrize("kind", ["entered", "goals-agreed", "self-review"])
@pytest.mark.parametrize("key, shown", OWN)
def test_design_whose_status_is_no_state_takes_no_entry(fixtures, work, kind, key, shown):
    problems = dd.held_back(workstack(work, fixtures, {key: DESIGN}) / DESIGN, kind)
    assert len(problems) == 1 and "its Status is %s, which is no state of a design" % shown in problems[0]


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", DRAFTED, QUAY)
def test_workstack_lists_a_design_whose_status_is_no_state_apart_and_its_dependent_blocked(fixtures, work):
    lines = dd.check_stack(naming_a_quay_with_no_state(work, fixtures) / PLANS)[0]
    assert lines[lines.index(NO_STATE) + 1] == "  quay-rebuilt: `completed`"
    blocked = lines.index("Blocked, worked no further than its agreed goals and frame:")
    assert any(line.startswith("  frame or wait: %s" % NAME) for line in lines[blocked + 1:])


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: status-a-state-of-a-design]
@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", DRAFTED)
def test_workstack_holding_every_status_a_state_lists_none_apart(fixtures, work):
    lines = dd.check_stack(workstack(work, fixtures, {DRAFTED: DESIGN}) / PLANS)[0]
    assert lines[lines.index(NO_STATE) + 1] == "  none"


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.passes
def test_abandonment_before_drafting_preserves_decision_and_outcome(work, fixtures, monkeypatch):
    root = workstack(work, fixtures)
    path = PLANS + "/pier-closed.md"
    assert acted(monkeypatch, root, dd.check_activities, path) == 0
    text = (root / path).read_text(encoding="utf-8")
    assert [k for k, _, _ in dd.log_entries(text)][-2:] == ["abandonment-chosen", "abandoned"]
    assert dd.activity_progress(dd.log_entries(text), {}) == (False, False)
