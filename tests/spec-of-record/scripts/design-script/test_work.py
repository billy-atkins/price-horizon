"""--check-work: the specs' and the code's script checks run over a design's work, the files a project of fixtures
holds changed against the files before the design's changes, its last commit or the copy kept as the design first
applied, each finding new against those files reported."""
import pytest

from design_script_set import DESIGN, NAME, acted, committed, design_documents as dd, project

pytestmark = [pytest.mark.reads("design-script-ferry.md", "island-guide"), pytest.mark.reads("design-script-designs.md", "ferry-design-applying")]
SKILLS = ("design-specs", "implement-specs")


def worked(work, fixtures, skill, changed):
    """-> the root of a project holding the guide and the design applying in a skill's plans folder, committed, then
    the fixtures changed maps written at their paths, and the design's path."""
    design = ".ai/plans/%s/%s.md" % (skill, NAME)
    root = committed(project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": design}))
    project(work, fixtures, changed)
    return root, design


def kept_in(root, kept_by):
    """-> the earlier files of the design's changes, held by a commit or by the design's copy."""
    if kept_by == "commit":
        committed(root)
    else:
        dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    return dd.before(root, root / DESIGN)


@pytest.mark.action("--check-work")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
@pytest.mark.parametrize("cut, put, changed, added", [
    pytest.param("The ferry leaves", "A ferry leaves", {5}, {5}, id="a-line-changed"),
    pytest.param("## The Ferry\n", "", {3}, set(), id="a-line-cut"),
    pytest.param("## The Ferry\n", "It runs daily.\nIt rests on Sunday.\n## The Ferry\n", {3, 4}, {3, 4}, id="lines-added"),
])
def test_lines_the_work_changed_are_told_alike_by_a_commit_and_by_the_copy(fixtures, work, kept_by, cut, put, changed, added):
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN})
    earlier = kept_in(root, kept_by)
    text = fixtures["island-guide"]
    assert text.count(cut) == 1
    (root / "docs/guide.md").write_text(text.replace(cut, put), encoding="utf-8", newline="\n")
    project(work, fixtures, {"notes-citing-nothing": "docs/notes.md"})
    lines, wrote = dd.work_changes(root, earlier)
    assert (lines["docs/guide.md"], wrote["docs/guide.md"]) == (changed, added)
    assert set(lines) == {"docs/guide.md", "docs/notes.md"} and lines["docs/notes.md"] == wrote["docs/notes.md"] >= {1, 2, 3}
    assert earlier.text("docs/guide.md") == text and earlier.text("docs/notes.md") is None


@pytest.mark.action("--check-work")
@pytest.mark.passes
@pytest.mark.parametrize("kept_by", ["commit", "copy"])
def test_an_edited_file_outside_the_scope_keeps_its_earlier_text(fixtures, work, kept_by):
    text, path = fixtures["island-guide"], "data/guide.md"
    root = project(work, fixtures, {"island-guide": path, "ferry-design-applying": DESIGN})
    earlier = kept_in(root, kept_by)
    (root / path).write_text(text.replace("The ferry leaves", "A ferry leaves"), encoding="utf-8", newline="\n")
    assert earlier.text(path) == text == (earlier.tree / path).read_text(encoding="utf-8").replace("\r\n", "\n")
    assert dd.work_changes(root, earlier) == ({path: {5}}, {path: {5}})


@pytest.mark.action("--prepare-assignment")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.reads("design-script-pages.md", "notes-citing-nothing")
def test_units_the_work_touched_are_told_alike_by_a_commit_and_by_the_copy(fixtures, work):
    told = []
    for kept_by in ("copy", "commit"):
        root = project(work / kept_by, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN,
                                                  "notes-citing-nothing": "docs/notes.md"})
        kept_in(root, kept_by)
        project(work / kept_by, fixtures, {"guide-giving-the-first-ferry": "docs/guide.md"})
        (root / "docs/notes.md").unlink()
        told.append(dd.touched_units(root, fixtures["ferry-design-applying"], root / DESIGN))
    assert told[0] == told[1] and told[0]["docs/notes.md"] == {"docs/notes.md"}
    assert len(told[0]["docs/guide.md"]) < len(dd.units_of(root, "docs/guide.md"))


@pytest.mark.action("--check-work")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
def test_without_a_commit_a_finding_the_copy_held_is_no_finding_of_the_work(fixtures, work, monkeypatch, capsys):
    # docs/old.md holds the missing link before the design applies, and docs/notes.md only since
    root = project(work, fixtures, {"island-guide": "docs/guide.md", "ferry-design-applying": DESIGN,
                                    "notes-citing-the-ferry": "docs/old.md"})
    dd.keep_earlier(root, dd.design_folder(root / DESIGN) / dd.APPLYING_COPY)
    project(work, fixtures, {"notes-citing-the-ferry": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_work, DESIGN) == 1
    out = capsys.readouterr().out
    assert "1 finding new against the copy kept as the design first applied, over 1 changed file" in out
    assert "  docs/notes.md:3\n    a reference's link missing" in out and "docs/old.md:3" not in out


@pytest.mark.action("--check-work")
@pytest.mark.passes
@pytest.mark.reads("design-script-pages-changed.md", "guide-giving-the-first-ferry")
@pytest.mark.parametrize("skill", SKILLS)
def test_work_adding_no_finding_passes(fixtures, work, monkeypatch, capsys, skill):
    root, design = worked(work, fixtures, skill, {"guide-giving-the-first-ferry": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_work, design, plans=".ai/plans/" + skill) == 0
    assert "== check-work %s\n\n0 findings new against the last commit, over 1 changed file\n" % NAME in capsys.readouterr().out


@pytest.mark.action("--check-work")
@pytest.mark.reports
@pytest.mark.reads("design-script-pages.md", "notes-citing-the-ferry")
@pytest.mark.parametrize("skill", SKILLS)
def test_finding_the_work_added_is_reported(fixtures, work, monkeypatch, capsys, skill):
    root, design = worked(work, fixtures, skill, {"notes-citing-the-ferry": "docs/notes.md"})
    assert acted(monkeypatch, root, dd.check_work, design, plans=".ai/plans/" + skill) == 1
    out = capsys.readouterr().out
    assert "  docs/notes.md:3\n    a reference's link missing" in out and "1 finding new against the last commit, over 1 changed file" in out


@pytest.mark.action("--check-work")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-moorings-counting-boats")
def test_candidates_of_the_work_are_listed_at_their_lines(fixtures, work, monkeypatch, capsys):
    root, design = worked(work, fixtures, "design-specs", {"project-moorings-counting-boats": "docs/guide.md"})
    assert acted(monkeypatch, root, dd.check_work, design) == 0
    out = capsys.readouterr().out
    assert "Candidates for the Ordinals and counts audit" in out and "docs/guide.md:3" in out


@pytest.mark.action("--check-work")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-moorings-counting-boats")
@pytest.mark.parametrize("read, counted", [
    pytest.param(dd.last_commit, False, id="the-last-commit"),
    pytest.param(lambda root: None, True, id="the-files-as-they-stand"),
])
def test_candidate_locations_follow_the_revision_read(fixtures, work, read, counted):
    root, _ = worked(work, fixtures, "design-specs", {"project-moorings-counting-boats": "docs/guide.md"})
    lines = [(path, line) for group, rows in dd.checks_over(root, read(root))["candidates"]
             if group.startswith("Candidates for the Ordinals and counts audit: numbers") for path, line, _, _ in rows]
    assert (("docs/guide.md", 3) in lines) == counted
