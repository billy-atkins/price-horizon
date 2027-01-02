"""Work a design hands on, to a design spawned from it, another design or a follow-up: what the log records of each
handoff, and what the check of activities finds missing or changed."""
import pytest

from design_script_set import DESIGN, NAME, acted, design_documents as dd, project
import follow_ups._storage as follow_ups_storage

PLANS = ".ai/plans/design-specs"
CHILD = PLANS + "/child.md"
PARENT = "ferry-design-agreed-undrafted"
HANDOFF_INPUTS = pytest.mark.reads("design-script-designs.md", PARENT, "handoff-target-empty")
FIRST_WRITE = pytest.mark.reads("design-script-designs.md", "handoff-target-first")


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT, "child-of-ferry")
def test_surviving_child_establishes_an_unrecorded_spawn(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {PARENT: DESIGN, "child-of-ferry": CHILD})
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "missing activity for design-spawned:child" in capsys.readouterr().out


def choose_handoff(root, monkeypatch, number):
    decision = [DESIGN, "handoff-chosen", f"Subject=work-{number}", "Value=child"]
    assert acted(monkeypatch, root, dd.log_entry, decision) == 0


def place_handoff(root, monkeypatch, number, destination="child"):
    event = [DESIGN, "handoff-updated", f"Subject=handoff-chosen-{number}", "Value=" + destination]
    return acted(monkeypatch, root, dd.log_entry, event)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@HANDOFF_INPUTS
@pytest.mark.parametrize("destination, reason", [
    ("other", "destination differs"),
    ("child", "missing destination work"),
])
def test_handoff_rejects_unwitnessed_destination(work, fixtures, monkeypatch, capsys, destination, reason):
    root = project(work, fixtures, {PARENT: DESIGN, "handoff-target-empty": CHILD})
    choose_handoff(root, monkeypatch, 1)
    assert place_handoff(root, monkeypatch, 1, destination) == 1
    assert reason in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@HANDOFF_INPUTS
@FIRST_WRITE
def test_handoff_detects_missing_update(work, fixtures, monkeypatch, capsys):
    root = project(work, fixtures, {PARENT: DESIGN, "handoff-target-empty": CHILD})
    choose_handoff(root, monkeypatch, 1)
    project(work, fixtures, {"handoff-target-first": CHILD})
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "missing handoff update for handoff-chosen-1" in capsys.readouterr().out


def repeated_handoffs(work, fixtures, monkeypatch):
    root = project(work, fixtures, {PARENT: DESIGN, "handoff-target-empty": CHILD})
    for number, key in enumerate(("handoff-target-first", "handoff-target-both"), 1):
        choose_handoff(root, monkeypatch, number)
        project(work, fixtures, {key: CHILD})
        previous = (root / DESIGN).read_bytes()
        assert place_handoff(root, monkeypatch, number) == 0
    return root, previous


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@HANDOFF_INPUTS
@FIRST_WRITE
@pytest.mark.reads("design-script-designs.md", "handoff-target-both")
def test_handoff_accepts_distinct_writes_to_same_destination(work, fixtures, monkeypatch):
    root, _ = repeated_handoffs(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.reports("--check-activities", "activity-evidence-complete")
@HANDOFF_INPUTS
@FIRST_WRITE
@pytest.mark.reads("design-script-designs.md", "handoff-target-both")
def test_handoff_detects_rollback_of_second_update(work, fixtures, monkeypatch, capsys):
    root, previous = repeated_handoffs(work, fixtures, monkeypatch)
    (root / DESIGN).write_bytes(previous)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 1
    assert "missing or changed handoff for handoff-chosen-2" in capsys.readouterr().out


def follow_up_named(monkeypatch, root, *entries):
    """Hand the design's work-1 on to a follow-up it adds, then log each entry given."""
    import follow_ups as todos

    choose_handoff(root, monkeypatch, 1)
    assert todos.main(["--add-follow-up", "child", "--revision", "missing", "--priority", "Medium",
                       "--category", "guide", "--location", "docs/guide.md", "--handoff", DESIGN, "handoff-chosen-1",
                       "--body", f"{NAME} needs work-1."]) == 0
    assert acted(monkeypatch, root, dd.log_entry, [DESIGN, "follow-up-logged", "Subject=handoff-chosen-1", "Value=child"]) == 0
    return todos


def handed_on_again(todos, monkeypatch, root):
    """Hand work-2 on to the same follow-up -> the exit status of logging it."""
    choose_handoff(root, monkeypatch, 2)
    assert todos.main(["--update-follow-up", "child", "--revision", todos.revision(todos.load()),
                       "--body", f"{NAME} needs work-1 and work-2.", "--handoff", DESIGN, "handoff-chosen-2"]) == 0
    return place_handoff(root, monkeypatch, 2)


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_second_handoff_to_one_follow_up_is_logged(work, fixtures, monkeypatch):
    root = project(work, fixtures, {PARENT: DESIGN})
    assert handed_on_again(follow_up_named(monkeypatch, root), monkeypatch, root) == 0


@pytest.mark.action("--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_baseline_of_a_handoff_keeps_none_of_its_destinations_text(work, fixtures, monkeypatch):
    root = project(work, fixtures, {PARENT: DESIGN})
    follow_up_named(monkeypatch, root)
    choose_handoff(root, monkeypatch, 2)
    baseline = dd.design_folder(root / DESIGN) / "scratch/destinations/handoff-chosen-2.json"
    assert "needs work-1" not in baseline.read_text()


RENAMED = ["--update-follow-up", "child", "--rename", "renamed"]
NAME_TAKEN = ["--add-follow-up", "child", "--priority", "Low", "--category", "guide", "--location", "docs/guide.md", "--body", "Check tides."]
DELETED = ["--delete-follow-up", "renamed"]


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@pytest.mark.reads("design-script-designs.md", PARENT)
@pytest.mark.parametrize("since", [[RENAMED], [RENAMED, NAME_TAKEN], [RENAMED, NAME_TAKEN, DELETED]],
                         ids=["renamed", "its-name-taken", "deleted"])
def test_follow_up_receipt_survives_what_becomes_of_the_follow_up(work, fixtures, monkeypatch, since):
    root = project(work, fixtures, {PARENT: DESIGN})
    todos = follow_up_named(monkeypatch, root)
    assert handed_on_again(todos, monkeypatch, root) == 0
    for change in since:
        assert todos.main(change + ["--revision", todos.revision(todos.load())]) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


def handed_to_an_earlier_follow_up(work, fixtures, monkeypatch, body):
    """-> (the project's root, the exit status) of handing work-1 on to a follow-up standing before the design chose it,
    by an update writing the body given."""
    import follow_ups as todos

    root = project(work, fixtures, {PARENT: DESIGN})
    monkeypatch.chdir(root)
    assert todos.main(["--add-follow-up", "child", "--revision", "missing", "--priority", "Low",
                       "--category", "guide", "--location", "docs/guide.md", "--body", "Check tides."]) == 0
    todos.PATH.write_bytes(todos.load().replace(b"\n", b"\r\n"))
    choose_handoff(root, monkeypatch, 1)
    return root, todos.main(["--update-follow-up", "child", "--revision", todos.revision(todos.load()),
                             "--handoff", DESIGN, "handoff-chosen-1", "--body", body])


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_follow_up_can_predate_its_first_design(work, fixtures, monkeypatch):
    root, status = handed_to_an_earlier_follow_up(
        work, fixtures, monkeypatch, f"{NAME} needs work-1. See [`docs/guide.md`](/docs/guide.md).")
    assert status == 0 and place_handoff(root, monkeypatch, 1) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
@pytest.mark.parametrize("body", [f"{NAME} needs work-10.", f"Check tides.\n\n```\n{NAME} needs work-1.\n```"],
                         ids=["longer-name", "in-a-fenced-block"])
def test_follow_up_whose_text_does_not_name_the_work_takes_no_handoff(work, fixtures, monkeypatch, body):
    root, status = handed_to_an_earlier_follow_up(work, fixtures, monkeypatch, body)
    assert status == 1 and place_handoff(root, monkeypatch, 1) == 1


def two_follow_up_decisions(work, fixtures, monkeypatch):
    import follow_ups as todos

    root = project(work, fixtures, {PARENT: DESIGN})
    monkeypatch.chdir(root)
    assert todos.main(["--add-follow-up", "child", "--revision", "missing", "--priority", "Low",
                       "--category", "guide", "--location", "docs/guide.md", "--body", "Check tides."]) == 0
    choose_handoff(root, monkeypatch, 1)
    choose_handoff(root, monkeypatch, 2)
    args = ["--update-follow-up", "child", "--body", f"{NAME} needs work-1 and work-2."]
    assert todos.main(args + ["--revision", todos.revision(todos.load()), "--handoff", DESIGN, "handoff-chosen-1"]) == 0
    assert place_handoff(root, monkeypatch, 1) == 0
    return root, todos, args


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_two_follow_up_decisions_need_distinct_writes(work, fixtures, monkeypatch):
    root, todos, args = two_follow_up_decisions(work, fixtures, monkeypatch)
    assert todos.main(args + ["--revision", todos.revision(todos.load()), "--handoff", DESIGN, "handoff-chosen-2"]) == 1


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_second_placement_needs_a_distinct_write(work, fixtures, monkeypatch):
    root, _, _ = two_follow_up_decisions(work, fixtures, monkeypatch)
    assert place_handoff(root, monkeypatch, 2) == 1


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_handoff_whose_write_failed_is_not_witnessed_by_a_later_write_of_the_same_text(work, fixtures, monkeypatch):
    import follow_ups as todos

    root = project(work, fixtures, {PARENT: DESIGN})
    monkeypatch.chdir(root)
    assert todos.main(["--add-follow-up", "child", "--revision", "missing", "--priority", "Low",
                       "--category", "guide", "--location", "docs/guide.md", "--body", "Check tides."]) == 0
    choose_handoff(root, monkeypatch, 1)
    args = ["--update-follow-up", "child", "--body", f"{NAME} needs work-1.", "--revision", todos.revision(todos.load())]

    def fail_save(data, expected):
        raise PermissionError("denied")

    with monkeypatch.context() as failing:
        failing.setattr(follow_ups_storage, "save", fail_save)
        assert todos.main(args + ["--handoff", DESIGN, "handoff-chosen-1"]) == 1
    assert todos.main(args) == 0
    assert place_handoff(root, monkeypatch, 1) == 1
