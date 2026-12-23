"""Exercise the survey against small, isolated projects."""
import importlib.util
from pathlib import Path

import pytest


@pytest.fixture
def survey():
    path = Path(__file__).resolve().parents[4] / ".ai/skills/survey-project-for-specs/scripts/survey-project-for-specs.py"
    spec = importlib.util.spec_from_file_location("survey", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "ignore", "layout")
def test_map_respects_ignores_exclusions_groups_and_budget(survey, work, fixtures):
    project = work / "project"
    project.mkdir()
    (project / ".gitignore").write_text(fixtures["ignore"], encoding="utf-8")
    for name in fixtures["layout"].splitlines():
        path = project / name
        path.parent.mkdir()
        path.touch()
    output = work / "map.md"
    args = ["--write-map", str(output), "--root", str(project), "--exclude", "vendor"]
    assert survey.main(args) == 0
    text = output.read_text(encoding="utf-8")
    assert "build.xml" in text and "ignored" not in text
    assert set(survey.mapped_paths(text)) == {".", "app", "lib", "{api}"}
    assert survey.main(args + ["--lines", "1"]) == 0
    assert list(survey.mapped_paths(output.read_text(encoding="utf-8"))) == ["."]
    assert survey.main(args + ["--folder", "app"]) == 0
    assert list(survey.mapped_paths(output.read_text(encoding="utf-8"))) == ["app"]


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
@pytest.mark.action("--write-map")
@pytest.mark.reports
@pytest.mark.parametrize("missing", ["git", "folder"])
def test_scan_failure_keeps_previous_empty_project_map(survey, work, monkeypatch, capsys, missing):
    root = work / "empty"
    root.mkdir()
    output = work / "map.md"
    args = ["--write-map", str(output), "--root", str(root)]
    assert survey.main(args) == 0
    before = output.read_bytes()
    assert b"0 files seen" in before
    (root / "new.xml").touch()
    if missing == "git":
        monkeypatch.setenv("PATH", "")
    else:
        scan = survey.os.scandir

        def deny_project(path):
            if path == root.resolve():
                raise PermissionError("folder inaccessible")
            return scan(path)

        monkeypatch.setattr(survey.os, "scandir", deny_project)
    assert survey.main(args) == 1
    assert "Survey failed" in capsys.readouterr().err
    assert output.read_bytes() == before


@pytest.mark.action("--write-map")
@pytest.mark.reports
@pytest.mark.parametrize("args", [[], ["--wri", "file"], ["--write-map", "file", "--lin", "2"]])
def test_action_and_options_must_be_explicit(survey, args):
    with pytest.raises(SystemExit) as error:
        survey.main(args)
    assert error.value.code == 2


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
@pytest.mark.action("--show-next-run")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "previous-runs")
def test_run_sequence_is_per_project(survey, work, monkeypatch, capsys, fixtures):
    monkeypatch.chdir(work)
    args = ["--show-next-run", "store"]
    assert survey.main(args) == 0
    assert capsys.readouterr().out.strip() == "1"
    briefs = work / ".ai/plans/briefs"
    briefs.mkdir(parents=True)
    for name in fixtures["previous-runs"].splitlines():
        (briefs / name).touch()
    assert survey.main(args) == 0
    assert capsys.readouterr().out.strip() == "11"


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
@pytest.mark.action("--show-next-run")
@pytest.mark.reports
def test_run_rejects_path_instead_of_project_name(survey):
    with pytest.raises(SystemExit) as error:
        survey.main(["--show-next-run", "../store"])
    assert error.value.code == 2


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates
@pytest.mark.action("--check-brief")
@pytest.mark.reads("survey-project-for-specs.md", "brief", "folders")
@pytest.mark.parametrize("before,after,expected", [
    pytest.param("", "", "", marks=pytest.mark.passes),
    pytest.param("## Parts", "Parts", "Expected sections", marks=pytest.mark.reports),
    pytest.param("## Parts", "## Parts\n## Parts", "Expected sections", marks=pytest.mark.reports),
    pytest.param("## Parts", "## Extra\n## Parts", "Expected sections", marks=pytest.mark.reports),
    pytest.param("## Parts", "## Slices", "Expected sections", marks=pytest.mark.reports),
    pytest.param("None open.", "{each slice in its order, the shared one first: its parts, its paths, and the slices it relies on. See `.ai/skills/survey-project-for-specs/SKILL.md § The Survey's Brief`}", "Unfilled template", marks=pytest.mark.reports),
    pytest.param("None open.", "", "Empty section", marks=pytest.mark.reports),
    pytest.param("`app/`", "`other/`", "Folder missing", marks=pytest.mark.reports),
])
def test_brief_sections_and_paths(survey, work, fixtures, capsys, before, after, expected):
    brief = work / "brief.md"
    source = work / "map.md"
    source.write_text(fixtures["folders"], encoding="utf-8")
    brief.write_text(fixtures["brief"].replace(before, after), encoding="utf-8")
    assert survey.main(["--check-brief", str(brief), "--map", str(source)]) == int(bool(expected))
    assert expected in capsys.readouterr().err


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "mixed-map")
def test_variant_evidence_survives_summary_limits(survey, fixtures, work):
    paths = fixtures["mixed-map"].splitlines()
    for rel in paths:
        path = work / rel
        path.parent.mkdir(exist_ok=True)
        path.touch()
    assert [survey.kind(p)[1] for p in paths] == ["TypeScript", "TypeScript", "Go"]
    (work / "acceptance.feature").touch()
    assert survey.kind("acceptance.feature") == ("declaration", ".feature")
    assert survey.languages.selected(work) == {"typescript", "tsx", "go"}
    for ext in ("py", "rb", "rs", "cs", "js", "cpp", "c", "java", "kt", "hs", "php", "lua", "h"):
        (work / f"sample.{ext}").touch()
    (work / "src" / "z.tsx").touch()
    output = work / "map.md"
    args = ["--write-map", str(output), "--root", str(work), "--lines", "1"]
    assert survey.main(args) == 0
    summary, evidence = output.read_text(encoding="utf-8").split("## Language evidence")
    assert "more languages" in summary
    for path in paths:
        assert f"`{survey.languages.variant(path)}` from `{path}`" in evidence
    assert "`unresolved .h` from `sample.h`" in evidence
    assert "acceptance.feature" not in evidence and "z.tsx" not in evidence
    assert survey.main(args + ["--folder", "src"]) == 0
    focused = output.read_text(encoding="utf-8").split("## Language evidence")[1]
    assert "`tsx` from `src/a.tsx`" in focused and "services/main.go" not in focused
