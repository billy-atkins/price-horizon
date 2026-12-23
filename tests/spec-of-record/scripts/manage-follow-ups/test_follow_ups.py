"""Exercise list commands against isolated projects."""
import os

import pytest

import follow_ups as todos

ADD = ["--add-follow-up", "tides", "--priority", "Low", "--category", "charts",
       "--location", "docs/guide.md", "--body", "Check tides."]


@pytest.fixture(autouse=True)
def isolated(work, monkeypatch):
    monkeypatch.chdir(work)


def write(*args):
    return todos.main([*args, "--revision", todos.revision(todos.load())])

# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--add-follow-up", "--show-follow-ups", "--check-follow-ups")
@pytest.mark.passes
def test_read_and_check_leave_the_list_intact(capsys):
    assert write(*ADD) == 0
    original = todos.load()
    assert todos.main(["--check-follow-ups"]) == 0
    assert todos.main(["--show-follow-ups", "tides"]) == 0
    assert "Check tides." in capsys.readouterr().out
    assert todos.load() == original


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up")
@pytest.mark.passes
def test_priority_insertion_preserves_original_group():
    assert write(*ADD) == 0
    original = todos.load()
    assert write("--add-follow-up", "boats", "--priority", "High", "--category", "ferry",
                 "--location", "docs/boats.md", "--body", "Check boats.") == 0
    assert todos.load().endswith(original[original.index(b"## Low"):])


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up")
@pytest.mark.passes
def test_take_up_and_return_to_waiting():
    assert write(*ADD) == 0
    assert write("--update-follow-up", "tides", "--priority", "Medium", "--status", "in-progress") == 0
    assert write("--update-follow-up", "tides", "--status", "not-started", "--rename", "low-tides") == 0
    item, = todos.read_items(todos.PATH)
    assert (item.name, item.priority, item.values["status"]) == ("low-tides", "Medium", "not-started")


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.passes
def test_delete_keeps_only_the_other_item():
    assert write(*ADD) == 0
    assert write("--add-follow-up", "boats", "--priority", "High", "--category", "ferry",
                 "--location", "docs/boats.md", "--body", "Check boats.") == 0
    assert write("--delete-follow-up", "tides") == 0
    assert b"Check tides." not in todos.load() and b"Check boats." in todos.load()
    assert list(todos.PATH.parent.iterdir()) == [todos.PATH]


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.reports
def test_delete_requires_the_full_flag():
    assert write(*ADD) == 0
    before = todos.load()
    with pytest.raises(SystemExit) as refused:
        write("--del", "tides")
    assert refused.value.code == 2
    assert todos.load() == before


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--add-follow-up", "--update-follow-up", "--delete-follow-up", "--show-follow-ups")
@pytest.mark.reports
@pytest.mark.parametrize("args", [
    ADD, [*ADD, "--status", "in-progress"], ["--show-follow-ups", "absent"],
    ["--update-follow-up", "tides", "--body", ".ai/tmp/a.md"],
    ["--update-follow-up", "tides", "--body", "Text\n\n### extra"],
    ["--delete-follow-up", "tides", "--revision", "missing"],
])
def test_refusals_preserve_the_original(args):
    assert write(*ADD) == 0
    before = todos.load()
    assert (todos.main(args) if "--revision" in args else write(*args)) == 1
    assert todos.load() == before


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.reports
def test_write_failure(monkeypatch):
    assert write(*ADD) == 0
    before = todos.load()


    def refuse(*args):
        raise PermissionError("denied")

    monkeypatch.setattr(os, "replace", refuse)
    assert write("--delete-follow-up", "tides") == 1
    assert todos.load() == before
    assert list(todos.PATH.parent.iterdir()) == [todos.PATH]


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups", "--update-follow-up", "--delete-follow-up")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "duplicate-tides")
def test_repairs_are_checked_together(fixtures, capsys):
    todos.PATH.parent.mkdir()
    todos.PATH.write_text(fixtures["duplicate-tides"], encoding="utf-8")
    before = todos.load()
    assert todos.main(["--check-follow-ups"]) == 1
    output = capsys.readouterr().out
    assert all(word in output for word in ("Location", "unique", "introduction"))
    assert write("--delete-follow-up", "tides") == 1
    assert write("--update-follow-up", "--fix-header") == 1
    assert todos.load() == before
    assert write("--update-follow-up", "tides", "--line", "7", "--fix-header", "--rename", "first-tides",
                 "--location", "docs/first.md") == 0
    assert b"Keep the second tide chart." in todos.load()


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups", "--update-follow-up", "--delete-follow-up", "--show-follow-ups")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "unclosed-tide-example")
def test_unclosed_fence_blocks_edits_before_selecting_a_range(fixtures, capsys):
    todos.PATH.parent.mkdir()
    todos.PATH.write_text(fixtures["unclosed-tide-example"], encoding="utf-8")
    before = todos.load()
    check = todos.main(["--check-follow-ups"])
    deletion = write("--delete-follow-up", "tides")
    assert todos.load() == before
    assert check == deletion == 1
    assert ":15:" in capsys.readouterr().out
    assert write("--update-follow-up", "tides", "--body", "Check tides.") == 1
    assert todos.load() == before
    assert write("--update-follow-up", "--close-fence-before", "17") == 0
    assert write("--delete-follow-up", "tides") == 0
    assert todos.main(["--show-follow-ups", "boats"]) == 0


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--add-follow-up", "--delete-follow-up")
@pytest.mark.reports
def test_another_writer_cannot_replace_the_reviewed_list():
    assert write(*ADD) == 0
    before = todos.load()
    with todos.exclusive_write(todos.revision(before)):
        assert write("--delete-follow-up", "tides") == 1
        assert todos.load() == before
    assert write("--delete-follow-up", "tides") == 0


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--check-follow-ups")
@pytest.mark.reports
@pytest.mark.reads("follow-ups.md", "external-tide-header")
def test_header_must_link_to_the_project_rule(fixtures):
    todos.PATH.parent.mkdir()
    todos.PATH.write_text(fixtures["external-tide-header"], encoding="utf-8")
    assert todos.main(["--check-follow-ups"]) == 1


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--update-follow-up", "--check-follow-ups", "--show-follow-ups")
@pytest.mark.passes
@pytest.mark.reads("follow-ups.md", "tide-repairs")
def test_close_fence_and_repair_original_line_in_one_write(fixtures, capsys):
    todos.PATH.parent.mkdir()
    todos.PATH.write_text(fixtures["tide-repairs"], encoding="utf-8")
    assert todos.main(["--check-follow-ups"]) == 1
    assert "introduction" in capsys.readouterr().out
    assert write("--update-follow-up", "--close-fence-before", "17", "--fix-header",
                 "--repair", '{"name":"boats","line":17,"location":"docs/boats.md"}') == 0
    assert todos.main(["--show-follow-ups", "boats"]) == 0


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
@pytest.mark.action("--update-follow-up", "--add-follow-up", "--delete-follow-up", "--show-follow-ups")
@pytest.mark.reports
@pytest.mark.parametrize("fence", ["```python", "~~~python"])
def test_new_fence_cannot_hide_a_neighbour(fence):
    assert write(*ADD) == 0
    assert write("--add-follow-up", "boats", "--priority", "Low", "--category", "ferry",
                 "--location", "docs/boats.md", "--body", "Check boats.") == 0
    before = todos.load()
    assert write("--update-follow-up", "tides", "--body", "Example\n\n" + fence) == 1
    assert write("--add-follow-up", "winds", "--priority", "High", "--category", "weather",
                 "--location", "docs/winds.md", "--body", fence) == 1
    assert todos.load() == before
    assert write("--update-follow-up", "tides", "--body", f"{fence}\n### example\n{fence[:3]}") == 0
    assert write("--delete-follow-up", "tides") == 0
    assert todos.main(["--show-follow-ups", "boats"]) == 0
