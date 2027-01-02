"""Exercise the survey against small, isolated projects."""
import importlib.util
import json
from pathlib import Path

import pytest


def reads(key):
    return pytest.mark.reads("survey-project-for-specs.md", key)


def reported(key):
    """-> the marks of a brief the check reports."""
    return [pytest.mark.reports, reads(key)]


@pytest.fixture
def survey():
    path = Path(__file__).resolve().parents[4] / ".ai/skills/survey-project-for-specs/scripts/survey-project-for-specs.py"
    spec = importlib.util.spec_from_file_location("survey", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def laid_out(work, listing):
    """-> a project beside the map, holding an empty file at each path listed."""
    project = work / "project"
    project.mkdir()
    for name in listing.splitlines():
        path = project / name
        path.parent.mkdir(exist_ok=True)
        path.touch()
    return project


def mapped(survey, project, *options):
    """-> the map written of a project."""
    output = project.parent / "map.md"
    assert survey.main(["--write-map", str(output), "--root", str(project), *options]) == 0
    return output.read_text(encoding="utf-8")


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "ignore", "layout")
def test_the_map_leaves_out_what_the_project_ignores(survey, work, fixtures):
    project = laid_out(work, fixtures["layout"])
    (project / ".gitignore").write_text(fixtures["ignore"], encoding="utf-8")
    assert set(survey.mapped_paths(mapped(survey, project))) == {".", "app", "lib", "vendor", "{api}"}


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "layout")
def test_the_map_leaves_out_an_excluded_folder(survey, work, fixtures):
    text = mapped(survey, laid_out(work, fixtures["layout"]), "--excluded-folder", "vendor")
    assert set(survey.mapped_paths(text)) == {".", "app", "ignored", "lib", "{api}"}


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "layout")
def test_folders_of_one_shape_share_a_line_and_each_is_read_back(survey, work, fixtures):
    text = mapped(survey, laid_out(work, fixtures["layout"]))
    assert "- 4 folders of one shape, each like the first: `{app, ignored, lib, vendor}/`" in text
    assert list(survey.mapped_paths(text)) == [".", "app", "ignored", "lib", "vendor", "{api}"]


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "layout")
@pytest.mark.parametrize("options, shown", [(["--lines", "1"], ["."]), (["--folder", "app"], ["app"])], ids=["lines", "folder"])
def test_an_option_narrows_the_folders_mapped(survey, work, fixtures, options, shown):
    assert list(survey.mapped_paths(mapped(survey, laid_out(work, fixtures["layout"]), *options))) == shown


def no_git(survey, root, monkeypatch):
    monkeypatch.setenv("PATH", "")
    monkeypatch.setattr(survey.os, "scandir", lambda path: pytest.fail("a folder scanned before Git was looked for"))


def no_folder(survey, root, monkeypatch):
    scan = survey.os.scandir

    def deny_project(path):
        if path == root.resolve():
            raise PermissionError("folder inaccessible")
        return scan(path)

    monkeypatch.setattr(survey.os, "scandir", deny_project)


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
@pytest.mark.action("--write-map")
@pytest.mark.passes
def test_the_map_of_an_empty_project_says_no_file_was_seen(survey, work):
    assert "\n0 files seen" in mapped(survey, laid_out(work, ""))


def fails_and_writes_no_map(survey, work, monkeypatch, capsys, deny, said):
    """A project scanned under what `deny` takes away: the scan fails, saying why, and no map stands."""
    root = laid_out(work, "")
    deny(survey, root, monkeypatch)
    assert survey.main(["--write-map", str(work / "map.md"), "--root", str(root)]) == 1
    assert "Survey failed: " + said in capsys.readouterr().err
    assert not (work / "map.md").exists()


@pytest.mark.action("--write-map")
@pytest.mark.reports
@pytest.mark.reads("survey-project-for-specs.md", "layout")
def test_a_map_is_never_written_over_one_that_stands(survey, work, fixtures, capsys):
    root = laid_out(work, fixtures["layout"])
    before = mapped(survey, root)
    assert survey.main(["--write-map", str(work / "map.md"), "--root", str(root), "--folder", "app"]) == 1
    assert "already stands" in capsys.readouterr().err
    assert (work / "map.md").read_text(encoding="utf-8") == before


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
@pytest.mark.action("--write-map")
@pytest.mark.reports
def test_a_scan_with_no_git_says_so_and_writes_no_map(survey, work, monkeypatch, capsys):
    fails_and_writes_no_map(survey, work, monkeypatch, capsys, no_git, "Git is missing")


@pytest.mark.action("--write-map")
@pytest.mark.reports
def test_a_scan_denied_a_folder_says_so_and_writes_no_map(survey, work, monkeypatch, capsys):
    fails_and_writes_no_map(survey, work, monkeypatch, capsys, no_folder, "folder inaccessible")


@pytest.mark.parametrize("args", [
    [],
    pytest.param(["--wri", "file"], marks=[pytest.mark.action("--write-map"), pytest.mark.reports]),
    pytest.param(["--write-map", "file", "--lin", "2"], marks=[pytest.mark.action("--write-map"), pytest.mark.reports]),
])
def test_action_and_options_must_be_explicit(survey, args):
    with pytest.raises(SystemExit) as error:
        survey.main(args)
    assert error.value.code == 2


def next_run(survey, capsys):
    assert survey.main(["--show-next-run", "store"]) == 0
    return capsys.readouterr().out.strip()


@pytest.mark.action("--show-next-run")
@pytest.mark.passes
def test_a_projects_first_run_is_numbered_one(survey, work, monkeypatch, capsys):
    monkeypatch.chdir(work)
    assert next_run(survey, capsys) == "1"


@pytest.mark.action("--show-next-run")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "previous-runs")
def test_the_next_run_follows_the_projects_own_highest(survey, work, monkeypatch, capsys, fixtures):
    monkeypatch.chdir(work)
    briefs = work / ".ai/plans/briefs"
    briefs.mkdir(parents=True)
    for name in fixtures["previous-runs"].splitlines():
        (briefs / name).touch()
    assert next_run(survey, capsys) == "11"


@pytest.mark.action("--show-next-run")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "archived-run")
def test_an_archived_runs_number_is_never_given_again(survey, work, monkeypatch, capsys, fixtures):
    monkeypatch.chdir(work)
    archive = work / ".ai/plans/briefs/archive"
    archive.mkdir(parents=True)
    (archive / fixtures["archived-run"].strip()).touch()
    assert next_run(survey, capsys) == "13"


@pytest.mark.action("--show-next-run")
@pytest.mark.reports
def test_run_rejects_path_instead_of_project_name(survey):
    with pytest.raises(SystemExit) as error:
        survey.main(["--show-next-run", "../store"])
    assert error.value.code == 2


SECTIONS = ["Parts", "What the parts rely on", "Environments", "Project structure", "Slices", "Left Open", "Left out"]


def out_of_order(*found):
    return f"Expected sections in order: {', '.join(SECTIONS)}. Found: {', '.join(found)}"


def checked(survey, work, monkeypatch, brief, maps, name="survey-store-run-1.md"):
    """-> what checking a brief gives, written under the name given, its run's folder holding the maps."""
    monkeypatch.chdir(work)
    run = work / ".ai/tmp/survey-project-for-specs/store-run-1"
    run.mkdir(parents=True)
    for number, text in enumerate(maps):
        (run / f"map-{number}.md").write_text(text, encoding="utf-8")
    (work / name).write_text(brief, encoding="utf-8")
    return survey.main(["--check-brief", name])


# @canon-spec: specs/methodology/scope/form-templates.md § Form Templates
@pytest.mark.action("--check-brief")
@pytest.mark.reads("survey-project-for-specs.md", "folders")
@pytest.mark.parametrize("key, said", [
    pytest.param("brief", "", marks=[pytest.mark.passes, reads("brief")]),
    pytest.param("brief-with-parts-unheaded", out_of_order(*SECTIONS[1:]), marks=reported("brief-with-parts-unheaded")),
    pytest.param("brief-with-parts-twice", out_of_order("Parts", *SECTIONS), marks=reported("brief-with-parts-twice")),
    pytest.param("brief-with-a-section-added", out_of_order("Extra", *SECTIONS), marks=reported("brief-with-a-section-added")),
    pytest.param("brief-with-a-heading-renamed", out_of_order("Slices", *SECTIONS[1:]),
                 marks=reported("brief-with-a-heading-renamed")),
    pytest.param("brief-with-a-field-unfilled", "Unfilled placeholder: {each slice in its order "
                 "(`.ai/skills/survey-project-for-specs/SKILL.md § The Survey's Brief`)}",
                 marks=reported("brief-with-a-field-unfilled")),
    pytest.param("brief-with-an-empty-section", "Empty section: Left Open", marks=reported("brief-with-an-empty-section")),
    pytest.param("brief-naming-another-folder", "Folder missing from brief: app/", marks=reported("brief-naming-another-folder")),
])
def test_a_brief_is_held_to_its_template_and_its_map(survey, work, fixtures, monkeypatch, capsys, key, said):
    assert checked(survey, work, monkeypatch, fixtures[key], [fixtures["folders"]]) == int(bool(said))
    assert capsys.readouterr().err.strip() == said


@pytest.mark.action("--check-brief")
@pytest.mark.reports
@pytest.mark.reads("survey-project-for-specs.md", "brief", "folders", "folders-of-other")
def test_a_brief_is_held_to_every_map_of_its_run(survey, work, fixtures, monkeypatch, capsys):
    assert checked(survey, work, monkeypatch, fixtures["brief"], [fixtures["folders"], fixtures["folders-of-other"]]) == 1
    assert capsys.readouterr().err.strip() == "Folder missing from brief: other/"


@pytest.mark.action("--check-brief")
@pytest.mark.reports
@pytest.mark.reads("survey-project-for-specs.md", "brief")
def test_a_brief_whose_run_left_no_map_is_refused(survey, work, fixtures, monkeypatch, capsys):
    assert checked(survey, work, monkeypatch, fixtures["brief"], []) == 1
    assert "no map of the brief's run stands in .ai/tmp/survey-project-for-specs/store-run-1/" in capsys.readouterr().err


@pytest.mark.action("--check-brief")
@pytest.mark.reports
@pytest.mark.reads("survey-project-for-specs.md", "brief", "folders")
def test_a_brief_whose_name_gives_no_run_is_refused(survey, work, fixtures, monkeypatch, capsys):
    assert checked(survey, work, monkeypatch, fixtures["brief"], [fixtures["folders"]], name="brief.md") == 1
    assert "brief.md is no survey brief's name" in capsys.readouterr().err


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "folders-of-code")
def test_folders_past_the_named_ones_give_their_own_languages(survey, fixtures, work):
    text = mapped(survey, laid_out(work, fixtures["folders-of-code"]))
    line = next(row for row in text.splitlines() if "holding no declaration file" in row)
    assert "`zulu/`" in line and "`alpha/`" not in line and line.endswith("and 1 more folders: Go")


@pytest.mark.action("--write-map")
@pytest.mark.reports
@pytest.mark.reads("survey-project-for-specs.md", "mixed-map")
def test_no_map_is_written_without_the_language_pack(survey, fixtures, work, monkeypatch, capsys):
    monkeypatch.setattr(importlib.util, "find_spec", lambda name: None)
    project = laid_out(work, fixtures["mixed-map"])
    assert survey.main(["--write-map", str(work / "map.md"), "--root", str(project)]) == 1
    assert "tree-sitter-language-pack is missing" in capsys.readouterr().err
    assert not (work / "map.md").exists()


@pytest.mark.parametrize("path, held", [
    ("src/a.ts", ("code", "TypeScript")),
    ("src/a.tsx", ("code", "TypeScript")),
    ("services/main.go", ("code", "Go")),
    ("sample.h", ("code", "unresolved .h")),
    ("acceptance.feature", ("declaration", ".feature")),
])
def test_a_files_kind_is_told_by_its_extension(survey, path, held):
    assert survey.kind(path) == held


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "mixed-map")
def test_the_evidence_gives_one_path_for_each_variant(survey, fixtures, work):
    project = laid_out(work, fixtures["mixed-map"])
    for name in ("src/z.tsx", "sample.h", "acceptance.feature"):
        (project / name).touch()
    evidence = mapped(survey, project).split("## Language evidence")[1]
    assert [row for row in evidence.splitlines() if row.startswith("- ")] == [
        "- `go` from `services/main.go`", "- `tsx` from `src/a.tsx`", "- `typescript` from `src/a.ts`",
        "- `unresolved .h` from `sample.h`"]


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "mixed-map")
def test_a_variant_the_summary_leaves_out_keeps_its_evidence(survey, fixtures, work):
    project = laid_out(work, fixtures["mixed-map"])
    for ext in ("py", "rb", "rs", "cs", "js", "cpp", "c", "java", "kt", "hs", "php", "lua"):
        (project / f"sample.{ext}").touch()
    summary, evidence = mapped(survey, project, "--lines", "1").split("## Language evidence")
    assert "more languages" in summary
    assert evidence.count("\n- ") == 15


@pytest.mark.action("--write-map")
@pytest.mark.passes
@pytest.mark.reads("survey-project-for-specs.md", "mixed-map")
def test_a_map_of_one_folder_gives_evidence_from_that_folder_alone(survey, fixtures, work):
    evidence = mapped(survey, laid_out(work, fixtures["mixed-map"]), "--folder", "src").split("## Language evidence")[1]
    assert "`tsx` from `src/a.tsx`" in evidence and "services/main.go" not in evidence


@pytest.mark.action("--check-brief")
@reads("brief")
@reads("folders")
@pytest.mark.parametrize("key, expected", [
    pytest.param("lead-valid", "", marks=[pytest.mark.passes, reads("lead-valid")]),
    pytest.param("lead-missing-path", "Missing supporting path", marks=reported("lead-missing-path")),
    pytest.param("lead-unknown-slice", "unknown responsible slice", marks=reported("lead-unknown-slice")),
    pytest.param("lead-missing-slice", "unknown responsible slice", marks=reported("lead-missing-slice")),
])
def test_each_lead_has_evidence_and_a_listed_owner(survey, work, fixtures, monkeypatch, capsys, key, expected):
    brief = fixtures["brief"].replace("Shared, then store.", fixtures[key])
    assert checked(survey, work, monkeypatch, brief, [fixtures["folders"]]) == int(bool(expected))
    assert expected in capsys.readouterr().err


@pytest.mark.action("--check-brief", "--show-handoff")
@pytest.mark.passes("--check-brief", "--show-handoff")
@reads("brief")
@reads("folders")
def test_question_and_handoff_share_the_brief_path_and_run(survey, work, fixtures, monkeypatch, capsys):
    path = "survey-store-run-1.md"
    assert checked(survey, work, monkeypatch, fixtures["brief"], [fixtures["folders"]], path) == 0
    assert survey.main(["--show-handoff", path]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["question"] == (f"The survey brief is available at `{path}`. Would you like me to create a design "
                                  "to bootstrap the application specs?\n\nA: Yes \\\nB: No")
    assert result["name"] == "bootstrap-application-specs-run-1"
    assert result["brief"] == path
    assert f"`{path}`" in result["purpose"] and "preserving any existing coverage" in result["purpose"]


@pytest.mark.action("--show-handoff")
@pytest.mark.reports
@reads("brief")
def test_no_handoff_without_a_map(survey, work, fixtures, monkeypatch, capsys):
    monkeypatch.chdir(work)
    path = work / "survey-store-run-2.md"
    path.write_text(fixtures["brief"], encoding="utf-8")
    assert survey.main(["--show-handoff", str(path)]) == 1
    captured = capsys.readouterr()
    assert not captured.out and "no map" in captured.err
