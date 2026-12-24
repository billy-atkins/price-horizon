"""A name in a design's Depends On Designs, read from the plans folders as they stand: what a name reads as, what the
check of a design's names reports of it, and the workstack drawn and checked from the names."""
import os
import stat
from pathlib import Path

import pytest

from design_script_set import DESIGN, NAME, acted, design_documents as dd, held, plans_linked, project, workstack

PLANS, CODE_PLANS = ".ai/plans/design-specs", ".ai/plans/implement-specs"
CODE_DESIGN = "%s/%s.md" % (CODE_PLANS, NAME)
FINISHED_HEADING = "Finished, each one a design to archive by --archive-design:"


def designs_of(root, folder=PLANS):
    return {name: dict(fields) for name, fields, _, _ in dd.read_designs(root / folder)}


@pytest.mark.parametrize("name, reading", [("quay-rebuilt", "unfinished"), ("harbor-dredged", "finished"), ("pier-closed", "finished"),
                                           ("tide-tables-printed", "gone"), ("no-such-design", "gone")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_name_reads_as_the_design_of_that_name_stands_in_a_plans_folder(fixtures, work, name, reading):
    assert dd.read_name(designs_of(workstack(work, fixtures)), name) == reading


@pytest.mark.parametrize("name, reading", [("implement-specs/" + NAME, "unfinished"), ("implement-specs/tide-tables-printed", "gone")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "ferry-code-design-drafted-naming-an-unfinished-design", "pier-closed-abandoned",
    "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_name_of_another_plans_folder_is_read_from_that_folder(fixtures, work, name, reading):
    root = workstack(work, fixtures, {"ferry-code-design-drafted-naming-an-unfinished-design": CODE_DESIGN})
    assert dd.read_name(designs_of(root), name) == reading


@pytest.mark.action("--check-design-names")
@pytest.mark.reports
@pytest.mark.parametrize("key, said", [
    pytest.param("ferry-design-drafted-naming-a-complete-design",
        "harbor-dredged, finished: a design of that name stands in a plans folder complete or abandoned",
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-drafted-naming-an-abandoned-design",
        "pier-closed, finished: a design of that name stands in a plans folder complete or abandoned",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-abandoned-design")),
    pytest.param("ferry-design-drafted-naming-a-gone-design", "tide-tables-printed, gone: no design of that name stands in a plans folder",
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-gone-design")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_name_of_a_finished_or_gone_design_is_reported(fixtures, work, monkeypatch, capsys, key, said):
    assert acted(monkeypatch, workstack(work, fixtures, {key: DESIGN}), dd.check_design_names, DESIGN) == 1
    out = capsys.readouterr().out
    assert "its Depends On Designs names %s; its foundation has changed" % said in out and "\n1 problem\n" in out


@pytest.mark.action("--check-design-names")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-unfinished-design", "pier-closed-abandoned",
    "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_name_of_an_unfinished_design_is_listed_as_blocking_it(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures, {"ferry-design-drafted-naming-an-unfinished-design": DESIGN})
    assert acted(monkeypatch, root, dd.check_design_names, DESIGN) == 0
    assert "blocked by quay-rebuilt, unfinished: it is worked no further than its agreed goals and frame\n0 problems" in capsys.readouterr().out


@pytest.mark.action("--check-design-names")
@pytest.mark.passes
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("design-script-workstack.md", key))
    for key in [
        "ferry-design-complete-naming-a-gone-design",
        "ferry-design-abandoned-naming-an-unfinished-design",
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_names_of_a_finished_design_are_its_history(fixtures, work, monkeypatch, capsys, key):
    assert acted(monkeypatch, workstack(work, fixtures, {key: DESIGN}), dd.check_design_names, DESIGN) == 0
    out = capsys.readouterr().out
    assert "so each design its Depends On Designs names is its history, and nothing follows from it\n0 problems" in out and "blocked by" not in out


@pytest.mark.action("--check-design-names")
@pytest.mark.passes
@pytest.mark.parametrize("key, at", [
    pytest.param(key, at, marks=pytest.mark.reads("design-script-designs.md", key))
    for key, at in [
        ("ferry-design-agreed-undrafted", DESIGN),
        ("code-design-drafted", CODE_PLANS + "/code-design.md"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_naming_no_design_passes(fixtures, work, monkeypatch, capsys, key, at):
    assert acted(monkeypatch, workstack(work, fixtures, {key: at}), dd.check_design_names, at) == 0
    out = capsys.readouterr().out
    assert "0 problems" in out and "blocked by" not in out


@pytest.mark.action("--check-design-names")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_standing_in_an_archive_is_reported_as_in_no_plans_folder(fixtures, work, monkeypatch, capsys):
    at = PLANS + "/archive/%s.md" % NAME
    assert acted(monkeypatch, workstack(work, fixtures, {"ferry-design-drafted-naming-a-complete-design": at}), dd.check_design_names, at) == 1
    assert "it stands in no plans folder, so it is read as no design of the workstack and written by no action" in capsys.readouterr().out


@pytest.mark.action("--check-design-names")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-three-designs", "pier-closed-abandoned",
    "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_naming_several_has_each_finished_and_gone_name_reported(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures, {"ferry-design-drafted-naming-three-designs": DESIGN})
    assert acted(monkeypatch, root, dd.check_design_names, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(said in out for said in ("names harbor-dredged, finished", "names tide-tables-printed, gone", "blocked by quay-rebuilt, unfinished", "\n2 problems\n"))


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "design-first-naming-second", "design-second-spawned-by-first",
                   "ferry-design-drafted-naming-an-unfinished-design", "quay-rebuilt-in-progress")
def test_workstacks_follow_spawning_while_dependencies_order_work(fixtures, work):
    placed = {"design-first-naming-second": PLANS + "/first.md", "design-second-spawned-by-first": PLANS + "/second.md"}
    root = project(work, fixtures, {**placed, "ferry-design-drafted-naming-an-unfinished-design": DESIGN,
                                    "quay-rebuilt-in-progress": PLANS + "/quay-rebuilt.md"})
    project(work, fixtures, {key: path.replace(PLANS, CODE_PLANS) for key, path in placed.items()})
    lines = dd.check_stack(root / PLANS)[0]
    assert lines[:lines.index("Work next:")] == [
        "Workstack: first",
        "  first [in-progress, blocked by second]",
        "    second [in-progress], blocks first",
        "Workstack: implement-specs/first",
        "  implement-specs/first [in-progress, blocked by implement-specs/second]",
        "    implement-specs/second [in-progress], blocks implement-specs/first",
        "Standalone designs:",
        "  %s [in-progress, blocked by quay-rebuilt]" % NAME,
        "  quay-rebuilt [in-progress]",
    ]


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.reads("design-script-workstack.md", "design-first-naming-second", "design-second-spawned-by-first")
def test_archived_parent_leaves_its_child_standalone(fixtures, work):
    root = project(work, fixtures, {"design-first-naming-second": PLANS + "/archive/first.md",
                                    "design-second-spawned-by-first": PLANS + "/second.md"})
    lines = dd.check_stack(root / PLANS)[0]
    assert lines[:lines.index("Work next:")] == [
        "Workstacks:", "  none", "Standalone designs:", "  second [in-progress]"]


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.parametrize("key, drawn, listed", [
    pytest.param("ferry-design-drafted-naming-an-unfinished-design", "[in-progress, blocked by quay-rebuilt]", "frame or wait: ",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-unfinished-design")),
    pytest.param("ferry-design-approved-naming-an-unfinished-design", "[approved, blocked by quay-rebuilt, validated]", "move back: ",
        marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-approved-naming-an-unfinished-design")),
    pytest.param("ferry-design-drafted-naming-a-complete-design", "[in-progress, waiting to be freed of harbor-dredged finished]", "free: ",
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-complete-design")),
    pytest.param("ferry-design-drafted-naming-a-gone-design", "[in-progress, waiting to be freed of tide-tables-printed gone]", "free: ",
        marks=pytest.mark.reads("design-script-once-mishandled.md", "ferry-design-drafted-naming-a-gone-design")),
    pytest.param("ferry-design-complete-naming-a-gone-design", "[complete]", None, marks=pytest.mark.reads("design-script-workstack.md",
        "ferry-design-complete-naming-a-gone-design")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_workstack_draws_each_design_by_what_its_names_read_as(fixtures, work, key, drawn, listed):
    lines = dd.check_stack(workstack(work, fixtures, {key: DESIGN}) / PLANS)[0]
    assert "  %s %s" % (NAME, drawn) in lines
    assert listed is None or any(line.startswith("  %s%s %s" % (listed, NAME, drawn)) for line in lines)


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_workstack_lists_each_finished_design_in_a_plans_folder(fixtures, work):
    lines = dd.check_stack(workstack(work, fixtures, {"ferry-design-drafted": DESIGN}) / PLANS)[0]
    assert lines[lines.index(FINISHED_HEADING) + 1:] == ["  harbor-dredged", "  pier-closed"]


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.parametrize("folder, drawn", [
    (PLANS, "  implement-specs/%s [in-progress, blocked by quay-rebuilt]" % NAME),
    (CODE_PLANS, "  %s [in-progress, blocked by design-specs/quay-rebuilt]" % NAME),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "ferry-code-design-drafted-naming-an-unfinished-design", "pier-closed-abandoned",
    "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_workstack_names_a_design_beside_its_plans_folder_by_that_folder(fixtures, work, folder, drawn):
    root = workstack(work, fixtures, {"ferry-code-design-drafted-naming-an-unfinished-design": CODE_DESIGN})
    assert drawn in dd.check_stack(root / folder)[0]


@pytest.mark.action("--check-workstack")
@pytest.mark.reports
@pytest.mark.parametrize("key, status", [
    pytest.param(key, status, marks=pytest.mark.reads("design-script-workstack.md", key))
    for key, status in [
        ("ferry-design-approved-naming-an-unfinished-design", "approved"),
        ("ferry-design-applying-naming-an-unfinished-design", "applying"),
    ]
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_past_its_framing_naming_an_unfinished_design_is_reported(fixtures, work, key, status):
    assert dd.check_stack(workstack(work, fixtures, {key: DESIGN}) / PLANS)[1] == [
        (NAME, "%s, but its Depends On Designs names quay-rebuilt, unfinished: no agent takes a blocked design past its framing, "
               "so it goes back to in-progress as its builder next works it" % status)]


@pytest.mark.action("--check-workstack")
@pytest.mark.passes
@pytest.mark.parametrize("key, at", [pytest.param("ferry-design-drafted-naming-an-unfinished-design", DESIGN,
    marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-drafted-naming-an-unfinished-design")),
    pytest.param("ferry-design-drafted-naming-a-complete-design", DESIGN, marks=pytest.mark.reads("design-script-once-mishandled.md",
    "ferry-design-drafted-naming-a-complete-design")),
                                     pytest.param("ferry-design-not-started-naming-a-complete-design", DESIGN,
                                         marks=pytest.mark.reads("design-script-workstack.md",
                                         "ferry-design-not-started-naming-a-complete-design")),
                                         pytest.param("ferry-design-complete-naming-a-gone-design", DESIGN,
                                         marks=pytest.mark.reads("design-script-workstack.md", "ferry-design-complete-naming-a-gone-design")),
                                     pytest.param("ferry-design-abandoned-naming-an-unfinished-design", DESIGN,
                                         marks=pytest.mark.reads("design-script-workstack.md",
                                         "ferry-design-abandoned-naming-an-unfinished-design")),
                                     pytest.param("ferry-code-design-drafted-naming-an-unfinished-design", CODE_DESIGN,
                                         marks=pytest.mark.reads("design-script-workstack.md",
                                         "ferry-code-design-drafted-naming-an-unfinished-design"))])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_short_of_its_framing_or_finished_is_no_problem_of_the_workstack(fixtures, work, key, at):
    root = workstack(work, fixtures, {key: at})
    assert dd.check_stack(root / PLANS)[1] == [] and dd.check_stack(root / CODE_PLANS)[1] == []


@pytest.mark.action("--check-workstack")
@pytest.mark.reports
@pytest.mark.parametrize("first, second, problem", [
    pytest.param(first, second, problem, marks=pytest.mark.reads("design-script-workstack.md", first, second))
    for first, second, problem in [
        ("design-first-naming-second", "design-second-naming-first", "Depends On Designs runs in a cycle: first -> second -> first"),
        ("design-first-spawned-by-second", "design-second-spawned-by-first", "Spawned By runs in a loop: first -> second -> first"),
    ]
])
def test_designs_naming_each_other_in_a_loop_are_reported(fixtures, work, first, second, problem):
    root = project(work, fixtures, {first: PLANS + "/first.md", second: PLANS + "/second.md"})
    assert ("first", problem) in dd.check_stack(root / PLANS)[1]


@pytest.mark.reports
@pytest.mark.parametrize("action", [
    pytest.param(dd.show_workstack, marks=pytest.mark.action("--show-workstack")),
    pytest.param(dd.check_workstack, marks=pytest.mark.action("--check-workstack")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_folder_that_is_no_plans_folder_is_refused(fixtures, work, monkeypatch, capsys, action):
    assert acted(monkeypatch, workstack(work, fixtures), action, PLANS + "/archive") == 2
    assert "no plans folder, a skill's plans directory under .ai/plans/" in capsys.readouterr().err


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
def test_brief_with_design_heading_is_never_a_design(work, fixtures, monkeypatch, capsys):
    brief = ".ai/plans/briefs/notes.md"
    root = project(work, fixtures, {"harbor-dredged-complete": brief})
    for folder in (PLANS, CODE_PLANS):
        (root / folder).mkdir()
        assert not designs_of(root, folder)
    assert not dd.is_plans_folder((root / brief).parent)
    assert acted(monkeypatch, root, dd.archive_design, brief) == 1
    assert "no plans folder" in capsys.readouterr().out
    assert (root / brief).is_file()


@pytest.mark.action("--find-brief", "--archive-brief")
@pytest.mark.passes
@pytest.mark.parametrize("name", ["notes.md", "-notes.md", "--help"])
def test_original_name_follows_a_selected_brief(work, monkeypatch, capsys, name):
    active = work / ".ai/plans/briefs" / name
    active.parent.mkdir(parents=True)
    active.write_bytes(b"thoughts")
    monkeypatch.chdir(work)
    monkeypatch.setattr(dd, "PLANS", PLANS)
    assert dd.main(["design-specs.py", "--find-brief", "./" + name]) == 0
    path, selection = capsys.readouterr().out.splitlines()
    assert path == ".ai/plans/briefs/" + name
    assert dd.main(["implement-specs.py", "--archive-brief", "./" + name, selection.removeprefix("Selection: ")], CODE_PLANS) == 0
    archived = active.parent / "archive" / active.name
    assert archived.read_bytes() == b"thoughts" and not active.exists()
    capsys.readouterr()
    assert dd.main(["design-specs.py", "--find-brief", "./" + name]) == 0
    assert capsys.readouterr().out.strip() == ".ai/plans/briefs/archive/" + name


def selected_brief(work, monkeypatch):
    """-> (the brief notes.md written in its folder, its place in the archive, its Selection)."""
    active = work / ".ai/plans/briefs/notes.md"
    archived = active.parent / "archive" / active.name
    archived.parent.mkdir(parents=True)
    active.write_bytes(b"thoughts")
    monkeypatch.chdir(work)
    return active, archived, dd.locate_brief(active.name)[1]


@pytest.mark.action("--archive-brief")
@pytest.mark.reports
def test_brief_changed_since_its_selection_is_not_moved(work, monkeypatch, capsys):
    active, archived, selection = selected_brief(work, monkeypatch)
    active.write_bytes(b"new thoughts")
    assert dd.archive_brief([active.name, selection]) == 1
    assert "changed" in capsys.readouterr().err
    assert active.read_bytes() == b"new thoughts" and not archived.exists()


@pytest.mark.action("--archive-brief")
@pytest.mark.reports
def test_brief_whose_name_an_archived_one_holds_is_not_moved(work, monkeypatch, capsys):
    active, archived, selection = selected_brief(work, monkeypatch)
    archived.write_bytes(b"original")
    assert dd.archive_brief([active.name, selection]) == 1
    assert "ambiguous" in capsys.readouterr().err
    assert active.read_bytes() == b"thoughts" and archived.read_bytes() == b"original"


@pytest.mark.action("--find-brief")
@pytest.mark.reports
def test_lookup_refuses_a_name_two_briefs_hold(work, monkeypatch, capsys):
    active, archived, _ = selected_brief(work, monkeypatch)
    archived.write_bytes(b"original")
    assert dd.find_brief(active.name) == 1
    assert "ambiguous" in capsys.readouterr().err


@pytest.mark.action("--find-brief")
@pytest.mark.reports
@pytest.mark.parametrize("name, reason", [("absent.md", "missing"), ("../other.md", "filename")])
def test_lookup_refuses_missing_or_external_briefs(work, monkeypatch, capsys, name, reason):
    assert acted(monkeypatch, work, dd.find_brief, name) == 1
    assert reason in capsys.readouterr().err


def with_folder(root, name):
    """-> the folder of working files of the design of this name, holding a report and a file a reader marked
    read-only, which Windows refuses to delete unless its mark is cleared."""
    folder = root / ".ai/tmp/design-specs" / name
    (folder / "reports/self-review").mkdir(parents=True)
    (folder / "reports/self-review/1.md").write_text("# a report\n", encoding="utf-8")
    kept = folder / "backups/guide.md"
    kept.parent.mkdir()
    kept.write_text("a backup\n", encoding="utf-8")
    os.chmod(kept, stat.S_IREAD)
    return folder


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.parametrize("name, status", [("harbor-dredged", "complete"), ("pier-closed", "abandoned")])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_finished_design_is_archived_and_its_folder_deleted(fixtures, work, monkeypatch, capsys, name, status):
    root = workstack(work, fixtures)
    folder = with_folder(root, name)
    for parent in (folder / "tests", root / ".ai/tmp/tests", folder.parent / "other/tests"):
        parent.mkdir(parents=True, exist_ok=True)
        (parent / "report.xml").write_bytes(b"original")
    before = held(root, PLANS)
    assert acted(monkeypatch, root, dd.archive_design, "%s/%s.md" % (PLANS, name)) == 0
    assert (root / ".ai/tmp/tests/report.xml").read_bytes() == b"original"
    assert (root / ".ai/tmp/tests/turn.lock").exists()
    assert (folder.parent / "other/tests/report.xml").read_bytes() == b"original"
    after = held(root, PLANS)
    assert after.pop("%s/archive/%s.md" % (PLANS, name)) == before.pop("%s/%s.md" % (PLANS, name))
    assert after == before and not folder.exists() and (root / ".ai/tmp/design-specs").is_dir()
    out = capsys.readouterr().out
    assert "== archive-design %s [%s]" % (name, status) in out and "its folder .ai/tmp/design-specs/%s deleted" % name in out


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_read_through_a_linked_plans_folder_has_its_own_projects_folder_deleted(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    other = plans_linked(root)
    folder, elsewhere = with_folder(root, "pier-closed"), other / ".ai/tmp/design-specs/pier-closed"
    elsewhere.mkdir(parents=True)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/pier-closed.md") == 0
    assert not folder.exists() and elsewhere.is_dir() and (other / PLANS / "archive/pier-closed.md").is_file()
    assert "its folder .ai/tmp/design-specs/pier-closed deleted" in capsys.readouterr().out


def archived_cut_short(work, fixtures, monkeypatch):
    """-> (the project's root, the design's folder, the exit status) of an archiving whose deletion of the design's folder
    failed after its first file."""
    root = workstack(work, fixtures)
    folder = with_folder(root, "harbor-dredged")

    def cut_short(path, **kwargs):
        (Path(path) / "reports/self-review/1.md").unlink()
        raise PermissionError("a file is held open")

    with monkeypatch.context() as failing:
        failing.setattr(dd.shutil, "rmtree", cut_short)
        return root, folder, acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md")


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_deletion_cut_short_leaves_the_design_in_its_plans_folder(fixtures, work, monkeypatch, capsys):
    root, folder, status = archived_cut_short(work, fixtures, monkeypatch)
    assert status == 1 and folder.is_dir()
    assert (root / PLANS / "harbor-dredged.md").is_file() and not (root / PLANS / "archive/harbor-dredged.md").exists()
    assert (root / ".ai/tmp/tests/turn.lock").exists()
    assert "its design document stays in its plans folder" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_second_run_finishes_an_archiving_cut_short(fixtures, work, monkeypatch):
    root, folder, _ = archived_cut_short(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md") == 0
    assert (root / PLANS / "archive/harbor-dredged.md").is_file() and not folder.exists()


@pytest.mark.action("--archive-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_finished_design_holding_no_folder_is_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/harbor-dredged.md") == 0
    assert (root / PLANS / "archive/harbor-dredged.md").is_file() and not (root / PLANS / "harbor-dredged.md").exists()
    assert "it had no folder under .ai/tmp/, so none was deleted" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_unfinished_design_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    folder = with_folder(root, "quay-rebuilt")
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/quay-rebuilt.md") == 1
    assert held(root) == before and folder.is_dir()
    assert "its Status is in-progress, and only a finished design, complete or abandoned, is archived" in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_whose_name_an_archived_design_holds_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    (root / PLANS / "tide-tables-printed.md").write_bytes((root / PLANS / "archive/tide-tables-printed.md").read_bytes())
    folder = with_folder(root, "tide-tables-printed")
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/tide-tables-printed.md") == 1
    assert held(root) == before and folder.is_dir()
    assert "an archived design already holds its name, at %s/archive/tide-tables-printed.md" % PLANS in capsys.readouterr().out


@pytest.mark.action("--archive-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_design_in_no_plans_folder_is_not_archived(fixtures, work, monkeypatch, capsys):
    root = workstack(work, fixtures)
    before = held(root)
    assert acted(monkeypatch, root, dd.archive_design, PLANS + "/archive/tide-tables-printed.md") == 1
    assert held(root) == before
    assert "it stands in no plans folder, so it is read as no design of the workstack and written by no action" in capsys.readouterr().out


@pytest.mark.action("--show-workstack")
@pytest.mark.passes
@pytest.mark.parametrize("key, drawn", [
    pytest.param("ferry-design-drafted-keeping-the-cafe-hours", "[in-progress, 1 open observation]",
        marks=pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-keeping-the-cafe-hours")),
    pytest.param("ferry-design-drafted-keeping-observations-under-former-names", "[in-progress, 1 open observation]",
        marks=pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-keeping-observations-under-former-names")),
    pytest.param("ferry-design-drafted", "[in-progress]", marks=pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")),
])
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-once-mishandled.md", "harbor-dredged-complete")
@pytest.mark.reads("design-script-workstack.md", "pier-closed-abandoned", "quay-rebuilt-in-progress", "tide-tables-printed-complete")
def test_workstack_shows_beside_a_design_how_many_of_its_kept_observations_stand_open(fixtures, work, monkeypatch, capsys, key, drawn):
    assert acted(monkeypatch, workstack(work, fixtures, {key: DESIGN}), dd.show_workstack, PLANS) == 0
    lines = capsys.readouterr().out.split("\n")
    assert "  %s %s" % (NAME, drawn) in lines and not any("observation" in l for l in lines if NAME not in l)


CHILD = PLANS + "/child.md"
PARENT = "ferry-design-agreed-undrafted"
HANDOFF_INPUTS = pytest.mark.reads("design-script-designs.md", PARENT, "handoff-target-empty")
FIRST_WRITE = pytest.mark.reads("design-script-designs.md", "handoff-target-first")


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes("--check-activities", "activity-evidence-complete")
@HANDOFF_INPUTS
@FIRST_WRITE
@pytest.mark.reads("design-script-designs.md", "handoff-target-both")
def test_handoff_accepts_distinct_writes_to_same_destination(work, fixtures, monkeypatch):
    root, _ = repeated_handoffs(work, fixtures, monkeypatch)
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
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


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--check-activities", "--log-entry")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_follow_up_can_predate_its_first_design(work, fixtures, monkeypatch):
    root, status = handed_to_an_earlier_follow_up(
        work, fixtures, monkeypatch, f"{NAME} needs work-1. See [`docs/guide.md`](/docs/guide.md).")
    assert status == 0 and place_handoff(root, monkeypatch, 1) == 0
    assert acted(monkeypatch, root, dd.check_activities, DESIGN) == 0


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
@pytest.mark.parametrize("body", [f"{NAME} needs work-10.", f"Check tides.\n\n```\n{NAME} needs work-1.\n```"],
                         ids=["longer-name", "in-a-fenced-block"])
def test_follow_up_whose_text_does_not_name_the_work_takes_no_handoff(work, fixtures, monkeypatch, body):
    root, status = handed_to_an_earlier_follow_up(work, fixtures, monkeypatch, body)
    assert status == 1 and place_handoff(root, monkeypatch, 1) == 1


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@pytest.mark.action("--log-entry")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", PARENT)
def test_two_follow_up_decisions_need_distinct_writes(work, fixtures, monkeypatch):
    import follow_ups as todos

    root = project(work, fixtures, {PARENT: DESIGN})
    monkeypatch.chdir(root)
    assert todos.main(["--add-follow-up", "child", "--revision", "missing", "--priority", "Low",
                       "--category", "guide", "--location", "docs/guide.md", "--body", "Check tides."]) == 0
    choose_handoff(root, monkeypatch, 1)
    choose_handoff(root, monkeypatch, 2)
    args = ["--update-follow-up", "child", "--body", f"{NAME} needs work-1 and work-2."]
    def fail_save(data, expected):
        raise PermissionError("denied")

    with monkeypatch.context() as failing:
        failing.setattr(todos, "save", fail_save)
        assert todos.main(args + ["--revision", todos.revision(todos.load()), "--handoff", DESIGN, "handoff-chosen-2"]) == 1
    assert todos.main(args + ["--revision", todos.revision(todos.load()), "--handoff", DESIGN, "handoff-chosen-1"]) == 0
    assert place_handoff(root, monkeypatch, 1) == 0
    assert todos.main(args + ["--revision", todos.revision(todos.load()), "--handoff", DESIGN, "handoff-chosen-2"]) == 1
    assert place_handoff(root, monkeypatch, 2) == 1
