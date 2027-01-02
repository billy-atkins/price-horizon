"""Exercise list commands against isolated projects."""
import io
import os
import sys

import pytest

import follow_ups as todos
import format_selection

ADD = ["--add-follow-up", "tides", "--priority", "Low", "--category", "charts",
       "--location", "docs/guide.md", "--body", "Check tides."]
BOATS = ["--add-follow-up", "boats", "--priority", "High", "--category", "ferry",
         "--location", "docs/boats.md", "--body", "Check boats."]
FILE_VALID, CHANGE_VALID = "follow-up-file-valid", "follow-up-change-valid"


@pytest.fixture(autouse=True)
def isolated(work, monkeypatch):
    monkeypatch.chdir(work)


def write(*args):
    return todos.main([*args, "--revision", todos.revision(todos.load())])


def placed(text):
    """-> the bytes of the project's list, written as a fixture holds it."""
    todos.PATH.parent.mkdir()
    todos.PATH.write_text(text, encoding="utf-8")
    return todos.load()


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "protected-follow-up")
def test_protected_follow_up_endings_survive_preview_and_publication(fixtures, monkeypatch):
    body = fixtures["protected-follow-up"].replace("\n", "\r\n")
    with io.TextIOWrapper(io.BytesIO(), encoding="utf-8", newline="\r\n") as console, monkeypatch.context() as patch:
        patch.setattr(sys, "stdout", console)
        assert write(*ADD[:-1], body, "--preview") == 0
        console.flush()
        proposed = console.buffer.getvalue()
    assert b"-->\n\r\nFirst\r\nsecond\r\n\nThird\n\n" in proposed
    assert write(*ADD[:-1], body) == 0
    assert todos.load() == proposed
    assert write("--update-follow-up", "tides", "--status", "in-progress") == 0
    assert todos.load() == proposed.replace(b"not-started", b"in-progress")


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "indented-follow-up")
def test_metadata_change_retains_indentation_and_exact_body_bytes(fixtures):
    assert write(*ADD[:-1], fixtures["indented-follow-up"]) == 0
    assert todos.load().endswith(b"\n\n    Consider this command.\n\n")
    raw = todos.load().rstrip(b"\n") + b"\r\n"
    todos.PATH.write_bytes(raw)
    assert write("--update-follow-up", "tides", "--status", "in-progress") == 0
    assert todos.load() == raw.replace(b"not-started", b"in-progress")


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "indented-follow-up")
def test_moving_an_unterminated_body_preserves_the_following_heading(fixtures):
    assert write(*ADD[:-1], fixtures["indented-follow-up"]) == 0
    todos.PATH.write_bytes(todos.load().rstrip(b"\n"))
    assert write("--update-follow-up", "tides", "--priority", "High") == 0
    assert b"\n    Consider this command.\n\n## Low\n" in todos.load()


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "tides-continuation")
def test_add_leaves_unrelated_entry_bytes_unchanged(fixtures):
    todos.PATH.parent.mkdir()
    raw = fixtures["tides-continuation"].replace("\n", "\r\n").encode()
    todos.PATH.write_bytes(raw)
    assert write(*BOATS) == 0
    assert todos.load().endswith(raw[raw.index(b"## Low"):])
    assert b"### boats\n\n" in todos.load()
    assert b"\r" not in todos.load().split(b"## High")[1].split(b"## Low")[0]


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes
@pytest.mark.reads("ensure-spec-format.md", "tides-list")
def test_list_body_remains_separate_from_location_through_format_and_update(capsys, fixtures):
    body = fixtures["tides-list"]
    assert write(*ADD[:-1], body, "--preview") == 0
    proposed = capsys.readouterr().out
    assert write(*ADD[:-1], body) == 0
    assert todos.load().decode() == proposed
    # the list is a working file, its own script's to write, so the formatter refuses it and changes nothing
    assert format_selection.main(["--fix-format", "--files", todos.PATH.as_posix()]) == 2
    assert todos.load().decode() == proposed
    assert write("--update-follow-up", "tides", "--status", "in-progress") == 0
    assert todos.load().decode() == proposed.replace("not-started", "in-progress")


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up")
@pytest.mark.passes
@pytest.mark.reports
def test_preview_formats_only_the_body_and_requires_the_approved_text(capsys):
    supplied = "More details.\n- Text\n   continuation"
    approved = "More details.\n- Text\n  continuation"
    assert write(*ADD[:-1], supplied, "--preview") == 0
    proposed = capsys.readouterr().out
    assert approved in proposed and todos.load() is None
    assert write(*ADD[:-1], supplied) == 1
    assert todos.load() is None
    assert write(*ADD[:-1], approved) == 0
    assert todos.load().decode() == proposed


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--add-follow-up", "--show-follow-ups", "--check-follow-ups")
@pytest.mark.passes("--show-follow-ups", "--check-follow-ups", FILE_VALID)
def test_read_and_check_leave_the_list_intact(capsys):
    assert write(*ADD) == 0
    original = todos.load()
    assert todos.main(["--check-follow-ups"]) == 0
    assert todos.main(["--show-follow-ups", "tides"]) == 0
    assert "Check tides." in capsys.readouterr().out
    assert todos.load() == original


@pytest.mark.action("--add-follow-up", "--show-follow-ups")
@pytest.mark.reports("--show-follow-ups")
def test_showing_a_name_the_list_lacks_is_refused(capsys):
    assert write(*ADD) == 0
    assert todos.main(["--show-follow-ups", "absent"]) == 1
    assert "expected one item named 'absent', found 0" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up")
@pytest.mark.passes
def test_priority_insertion_preserves_original_group():
    assert write(*ADD) == 0
    original = todos.load()
    assert write(*BOATS) == 0
    assert todos.load().endswith(original[original.index(b"## Low"):])


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes("--update-follow-up", CHANGE_VALID)
@pytest.mark.parametrize("change, held", [
    (["--status", "in-progress"], ("tides", "Low", "in-progress")),
    (["--priority", "Medium"], ("tides", "Medium", "not-started")),
    (["--rename", "low-tides"], ("low-tides", "Low", "not-started")),
], ids=["status", "priority", "name"])
def test_an_update_changes_the_one_field_it_is_given(change, held):
    assert write(*ADD) == 0
    assert write("--update-follow-up", "tides", *change) == 0
    item, = todos.read_items(todos.PATH)
    assert (item.name, item.priority, item.values["status"]) == held
    assert (item.values["location"], item.values["body"]) == ("docs/guide.md", "Check tides.")


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes("--update-follow-up", CHANGE_VALID)
def test_work_taken_up_returns_to_waiting():
    assert write(*ADD) == 0
    waiting = todos.load()
    assert write("--update-follow-up", "tides", "--status", "in-progress") == 0
    assert write("--update-follow-up", "tides", "--status", "not-started") == 0
    assert todos.load() == waiting


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.passes("--delete-follow-up", CHANGE_VALID)
def test_delete_keeps_only_the_other_item():
    assert write(*ADD) == 0
    assert write(*BOATS) == 0
    assert write("--delete-follow-up", "tides") == 0
    assert b"Check tides." not in todos.load() and b"Check boats." in todos.load()
    assert list(todos.PATH.parent.iterdir()) == [todos.PATH]


@pytest.mark.action("--add-follow-up")
def test_a_shortened_flag_is_refused_and_leaves_the_list():
    assert write(*ADD) == 0
    before = todos.load()
    with pytest.raises(SystemExit) as refused:
        write("--del", "tides")
    assert refused.value.code == 2
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--add-follow-up")
@pytest.mark.parametrize("args, reason", [
    pytest.param(ADD, "give the entry a unique kebab-case name", id="a-name-the-list-holds",
                 marks=pytest.mark.reports("--add-follow-up", FILE_VALID)),
    pytest.param([*BOATS, "--status", "in-progress"], "new items start not-started", id="a-new-item-in-progress",
                 marks=pytest.mark.reports("--add-follow-up", CHANGE_VALID)),
    pytest.param(["--update-follow-up", "tides", "--body", ".ai/tmp/a.md"], "replace temporary report paths with lasting context",
                 id="a-body-naming-a-scratch-file",
                 marks=[pytest.mark.action("--update-follow-up"), pytest.mark.reports("--update-follow-up", FILE_VALID)]),
    pytest.param(["--update-follow-up", "tides", "--body", "Text\n\n### extra"], "use prose without extra headings or fields in the body",
                 id="a-body-holding-a-heading",
                 marks=[pytest.mark.action("--update-follow-up"), pytest.mark.reports("--update-follow-up", FILE_VALID)]),
    pytest.param(["--delete-follow-up", "tides", "--revision", "missing"], "supply the current --revision", id="another-revision",
                 marks=[pytest.mark.action("--delete-follow-up"), pytest.mark.reports("--delete-follow-up", CHANGE_VALID)]),
])
def test_a_refused_write_says_why_and_leaves_the_list(capsys, args, reason):
    assert write(*ADD) == 0
    before = todos.load()
    capsys.readouterr()
    assert (todos.main(args) if "--revision" in args else write(*args)) == 1
    assert reason in capsys.readouterr().out
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.reports("--delete-follow-up", CHANGE_VALID)
def test_a_failed_write_leaves_the_list_and_no_temporary_file(monkeypatch, capsys):
    assert write(*ADD) == 0
    before = todos.load()

    def refuse(*args):
        raise PermissionError("denied")

    monkeypatch.setattr(os, "replace", refuse)
    assert write("--delete-follow-up", "tides") == 1
    assert "denied" in capsys.readouterr().out
    assert todos.load() == before
    assert list(todos.PATH.parent.iterdir()) == [todos.PATH]


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.reports("--delete-follow-up", CHANGE_VALID)
def test_a_write_is_refused_while_another_writer_holds_the_list(capsys):
    assert write(*ADD) == 0
    before = todos.load()
    with todos.exclusive_write(todos.revision(before)):
        assert write("--delete-follow-up", "tides") == 1
        assert todos.load() == before
    assert "follow-up write in progress" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.passes("--delete-follow-up", CHANGE_VALID)
def test_a_write_is_taken_once_another_writer_is_done():
    assert write(*ADD) == 0
    with todos.exclusive_write(todos.revision(todos.load())):
        pass
    assert write("--delete-follow-up", "tides") == 0


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "duplicate-tides")
def test_a_check_reports_every_fault_of_the_list_together(fixtures, capsys):
    placed(fixtures["duplicate-tides"])
    assert todos.main(["--check-follow-ups"]) == 1
    output = capsys.readouterr().out
    assert all(said in output for said in ("supply a nonempty Location", "give the entry a unique kebab-case name", "in the introduction"))


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--delete-follow-up")
@pytest.mark.reports("--delete-follow-up", CHANGE_VALID)
@pytest.mark.reads("follow-ups.md", "duplicate-tides")
def test_a_deletion_by_a_name_two_items_hold_is_refused(fixtures, capsys):
    before = placed(fixtures["duplicate-tides"])
    assert write("--delete-follow-up", "tides") == 1
    assert "expected one item named 'tides', found 2" in capsys.readouterr().out
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--update-follow-up")
@pytest.mark.reports("--update-follow-up", FILE_VALID)
@pytest.mark.reads("follow-ups.md", "duplicate-tides")
def test_a_repair_leaving_the_list_at_fault_is_refused(fixtures, capsys):
    before = placed(fixtures["duplicate-tides"])
    assert write("--update-follow-up", "--fix-header") == 1
    assert "supply a nonempty Location" in capsys.readouterr().out
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--update-follow-up", "--check-follow-ups")
@pytest.mark.passes
@pytest.mark.reads("follow-ups.md", "duplicate-tides")
def test_one_write_repairs_every_fault_and_keeps_the_other_item(fixtures):
    placed(fixtures["duplicate-tides"])
    assert write("--update-follow-up", "tides", "--line", "7", "--fix-header", "--rename", "first-tides",
                 "--location", "docs/first.md") == 0
    assert todos.main(["--check-follow-ups"]) == 0
    assert b"Keep the second tide chart." in todos.load()


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "unclosed-tide-example")
def test_an_unclosed_fence_is_reported_on_its_opening_line(fixtures, capsys):
    placed(fixtures["unclosed-tide-example"])
    assert todos.main(["--check-follow-ups"]) == 1
    assert f"{todos.PATH}:15: close the Markdown code fence before the next entry" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "unclosed-tide-example")
@pytest.mark.parametrize("args", [
    pytest.param(["--delete-follow-up", "tides"], id="delete", marks=pytest.mark.action("--delete-follow-up")),
    pytest.param(["--update-follow-up", "tides", "--body", "Check tides."], id="update", marks=pytest.mark.action("--update-follow-up")),
])
def test_an_unclosed_fence_blocks_edits_before_selecting_a_range(fixtures, capsys, args):
    before = placed(fixtures["unclosed-tide-example"])
    assert write(*args) == 1
    assert ":15: close the Markdown code fence before the next entry" in capsys.readouterr().out
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--update-follow-up", "--delete-follow-up", "--show-follow-ups")
@pytest.mark.passes
@pytest.mark.reads("follow-ups.md", "unclosed-tide-example")
def test_closing_the_fence_gives_back_the_item_it_hid(fixtures, capsys):
    placed(fixtures["unclosed-tide-example"])
    assert write("--update-follow-up", "--close-fence-before", "17") == 0
    assert write("--delete-follow-up", "tides") == 0
    capsys.readouterr()
    assert todos.main(["--show-follow-ups", "boats"]) == 0
    assert "### boats" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "external-tide-header")
def test_header_must_link_to_the_project_rule(fixtures, capsys):
    placed(fixtures["external-tide-header"])
    assert todos.main(["--check-follow-ups"]) == 1
    assert f"cite [A Follow-up]({todos.CITATION}) in the introduction" in capsys.readouterr().out


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--update-follow-up", "--check-follow-ups")
@pytest.mark.passes
@pytest.mark.reads("follow-ups.md", "tide-repairs")
def test_close_fence_and_repair_original_line_in_one_write(fixtures):
    placed(fixtures["tide-repairs"])
    assert write("--update-follow-up", "--close-fence-before", "17", "--fix-header",
                 "--repair", '{"name":"boats","line":17,"location":"docs/boats.md"}') == 0
    assert todos.main(["--check-follow-ups"]) == 0
    boats = next(item for item in todos.read_items(todos.PATH) if item.name == "boats")
    assert boats.values["location"] == "docs/boats.md"


FENCES = pytest.mark.parametrize("fence", ["```python", "~~~python"])


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@FENCES
@pytest.mark.action("--add-follow-up")
@pytest.mark.parametrize("args", [
    pytest.param(["--update-follow-up", "tides", "--body"], id="update",
                 marks=[pytest.mark.action("--update-follow-up"), pytest.mark.reports("--update-follow-up", FILE_VALID)]),
    pytest.param(["--add-follow-up", "winds", "--priority", "High", "--category", "weather", "--location", "docs/winds.md", "--body"],
                 id="add", marks=pytest.mark.reports("--add-follow-up", FILE_VALID)),
])
def test_a_body_leaving_a_fence_open_is_refused(capsys, args, fence):
    assert write(*ADD) == 0
    before = todos.load()
    assert write(*args, "Example\n\n" + fence) == 1
    assert "close the Markdown code fence in the proposed body" in capsys.readouterr().out
    assert todos.load() == before


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@FENCES
@pytest.mark.action("--add-follow-up", "--update-follow-up", "--delete-follow-up")
@pytest.mark.passes
def test_a_heading_inside_a_closed_fence_bounds_no_item(fence):
    assert write(*ADD) == 0
    assert write(*BOATS) == 0
    assert write("--update-follow-up", "tides", "--body", f"{fence}\n### example\n{fence[:3]}") == 0
    assert [item.name for item in todos.read_items(todos.PATH)] == ["boats", "tides"]
    assert write("--delete-follow-up", "tides") == 0
    assert [item.name for item in todos.read_items(todos.PATH)] == ["boats"] and b"example" not in todos.load()
