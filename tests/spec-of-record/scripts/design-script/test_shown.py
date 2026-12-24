"""What the actions showing a design give: the header and the goals of one standing in a plans folder and nothing else
of it, the index rows its changes reach, and the Misses its current phase's record holds."""
import pytest

from design_script_set import DESIGN, NAME, REPORTS, acted, committed, design_documents as dd, held, project

CODE_DESIGN = ".ai/plans/implement-specs/code-design.md"
ARCHIVED = ".ai/plans/design-specs/archive/%s.md" % NAME


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.parametrize("given", [DESIGN, NAME])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_header_and_goals_are_shown_and_nothing_else(fixtures, work, monkeypatch, capsys, given):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, given) == 0
    out = capsys.readouterr().out
    assert "== show-design %s [in-progress]" % NAME in out and "0 problems" in out
    assert all(w in out for w in ("Name: " + NAME, "Version: 1.0.1", "Status: in-progress", "Validated: none",
                                  "Design Goals:\n  - Name: guide-says-when-the-ferry-runs\n    Description: The guide says when the ferry runs."))
    assert not any(w in out for w in ("names the ferry without saying when it runs", "ferry-times-stated", "crossing-planned-from-the-guide", "Entry:"))
    assert held(root) == before


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "code-design-drafted", "ferry-design-drafted")
def test_design_of_the_plans_folder_beside_is_shown_by_its_name(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-drafted": DESIGN, "code-design-drafted": CODE_DESIGN})
    assert acted(monkeypatch, root, dd.show_design, "implement-specs/code-design") == 0
    out = capsys.readouterr().out
    assert "== show-design implement-specs/code-design [in-progress]" in out and "Name: code-design" in out


@pytest.mark.action("--show-design")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-not-started")
def test_goals_not_yet_stated_are_shown_as_the_section_holds_them(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-not-started": DESIGN})
    assert acted(monkeypatch, root, dd.show_design, DESIGN) == 0
    assert "Design Goals:\n  Not yet stated.\n0 problems" in capsys.readouterr().out


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-of-an-older-form")
def test_older_form_is_shown_as_far_as_it_reads(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"ferry-design-of-an-older-form": DESIGN})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, DESIGN) == 1
    out = capsys.readouterr().out
    assert all(w in out for w in ("Name: " + NAME, "Depends On: quay-rebuilt", "Design Goals:\n  The guide is to say when the ferry runs.",
                                  "Missing or not valid, so the design is old and suspect", "its header", "Scope is not ",
                                  "Design Goals has no Records field"))
    assert "names the ferry without saying when it runs" not in out and held(root) == before


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "design-holding-no-goals")
def test_goals_section_missing_is_named(fixtures, work, monkeypatch, capsys):
    root = project(work, fixtures, {"design-holding-no-goals": ".ai/plans/design-specs/no-goals.md"})
    assert acted(monkeypatch, root, dd.show_design, ".ai/plans/design-specs/no-goals.md") == 1
    assert "it holds no Design Goals section" in capsys.readouterr().out


@pytest.mark.action("--show-design")
@pytest.mark.reports
@pytest.mark.parametrize("at, given", [
    (ARCHIVED, ARCHIVED),
    (ARCHIVED, NAME),
    ("elsewhere/%s.md" % NAME, "elsewhere/%s.md" % NAME),
    (DESIGN, "no-such-design"),
])
@pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")
def test_nothing_is_shown_outside_the_plans_folders(fixtures, work, monkeypatch, capsys, at, given):
    root = project(work, fixtures, {"ferry-design-drafted": at})
    before = held(root)
    assert acted(monkeypatch, root, dd.show_design, given) == 1
    out = capsys.readouterr().out
    assert "no design of that name stands in a plans folder, so nothing of it is shown" in out
    assert "Name:" not in out and "Design Goals" not in out and held(root) == before


INDEXED = ("docs/index.md", "docs/guide.md", "docs/quay.md", "docs/tides/index.md", "docs/tides/spring.md", "notes/walks.md")


def indexed(work, fixtures):
    """-> the root of a committed project whose folders docs and docs/tides each hold an index beside their pages."""
    root = project(work, fixtures, {"ferry-design-applying": DESIGN})
    for path in INDEXED:
        project(work, fixtures, {"island-guide": path})
    return committed(root)


@pytest.mark.action("--show-index-rows")
@pytest.mark.passes
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
def test_no_index_row_is_shown_where_nothing_changed(fixtures, work, monkeypatch, capsys):
    assert acted(monkeypatch, indexed(work, fixtures), dd.show_index_rows, DESIGN) == 0
    assert "== show-index-rows %s\n0 index.md\n" % NAME in capsys.readouterr().out


@pytest.mark.action("--show-index-rows")
@pytest.mark.reports
@pytest.mark.reads("design-script-designs.md", "ferry-design-applying")
@pytest.mark.reads("design-script-ferry.md", "island-guide")
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
def test_index_rows_shown_are_those_the_designs_changes_reach(fixtures, work, monkeypatch, capsys):
    root = indexed(work, fixtures)
    for path in ("docs/guide.md", "docs/winter.md", "docs/tides/index.md", "docs/tides/spring.md", "notes/walks.md"):
        project(work, fixtures, {"guide-giving-the-first-ferry": path})
    (root / "docs/quay.md").unlink()
    assert acted(monkeypatch, root, dd.show_index_rows, DESIGN) == 0
    assert ("docs/index.md\n  guide.md\n  quay.md, removed\n  tides/\n  winter.md\ndocs/tides/index.md\n  spring.md\n"
            "2 index.md\n") in capsys.readouterr().out


@pytest.mark.action("--show-phase")
@pytest.mark.parametrize("design, said", [
    pytest.param("ferry-design-drafted", ("0 Misses in the phase's record",), marks=[pytest.mark.passes,
                 pytest.mark.reads("design-script-designs.md", "ferry-design-drafted")]),
    pytest.param("ferry-design-drafted-after-its-first-round",
                 (REPORTS + "/adversarial-review/1.md: 2 Misses", "2 Misses in the phase's record"), marks=[pytest.mark.reports,
                 pytest.mark.reads("design-script-settled.md", "ferry-design-drafted-after-its-first-round")]),
])
@pytest.mark.reads("design-script-settled.md", "review-holding-misses-for-the-judgments-cause")
def test_misses_of_the_phases_record_are_counted(fixtures, work, monkeypatch, capsys, design, said):
    root = project(work, fixtures, {design: DESIGN, "review-holding-misses-for-the-judgments-cause": REPORTS + "/adversarial-review/1.md"})
    assert acted(monkeypatch, root, dd.show_phase, DESIGN) == 0
    out = capsys.readouterr().out
    assert "the adversarial-review's phase" in out and all(line in out for line in said) and "passes in a row" not in out
