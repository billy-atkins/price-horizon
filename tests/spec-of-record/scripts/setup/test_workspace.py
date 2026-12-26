"""Workspace setup checks the active runtime, preserves the user's environment and reports blocked work."""
import importlib.metadata
import importlib.util
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import search


def setup_script():
    script = Path(__file__).resolve().parents[4] / ".ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py"
    module_spec = importlib.util.spec_from_file_location("workspace_setup", script)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


@pytest.fixture
def prepared(monkeypatch):
    setup = setup_script()
    monkeypatch.setattr(setup, "local_diagram", lambda root, directory: "rendered a local PNG")
    monkeypatch.setattr(setup, "offline_search", lambda root, directory: "verified offline")
    monkeypatch.setattr(setup, "test_collection", lambda root, directory: "120 tests collected")
    monkeypatch.setattr(setup, "windows_paths", lambda directory: "usable")
    series = setup.external_references.required_version
    monkeypatch.setattr(setup.shutil, "which", lambda name: name)
    monkeypatch.setattr(setup, "run", lambda args, root, env=None:
                        series("@mermaid-js/mermaid-cli") + ".0" if args[0] == "mmdc" else "git version 2.test")
    return setup


@pytest.mark.action("--check-workspace")
@pytest.mark.passes
def test_verified_workspace_reports_observed_git_version_and_interpreter(prepared, work, capsys):
    assert prepared.main(["--check-workspace"], work) == 0
    report = capsys.readouterr().out
    assert "git version 2.test" in report and prepared.sys.executable in report
    assert "rendered a local PNG" in report
    assert "verified offline" in report and "120 tests collected" in report and "Workspace ready." in report


def no_git(prepared, monkeypatch):
    probe = prepared.run

    def refused(command, root, env=None):
        if command[0] == "git":
            raise PermissionError("launch denied")
        return probe(command, root, env)

    monkeypatch.setattr(prepared, "run", refused)


def old_pytest(prepared, monkeypatch):
    monkeypatch.setattr(importlib.metadata, "version", lambda name: "8.4.0")


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
@pytest.mark.parametrize("lacking, said", [
    ([no_git], ["launch denied", "correct PATH"]),
    ([old_pytest], ["found pytest 8.4.0"]),
    ([no_git, old_pytest], ["launch denied", "correct PATH", "found pytest 8.4.0"]),
], ids=["git", "pytest", "both"])
def test_missing_prerequisite_blocks_collection_and_reports_remedy(prepared, work, capsys, monkeypatch, lacking, said):
    monkeypatch.setattr(prepared, "test_collection", lambda *args: pytest.fail("setup attempted collection"))
    for prerequisite in lacking:
        prerequisite(prepared, monkeypatch)
    assert prepared.main(["--check-workspace"], work) == 1
    report = capsys.readouterr().out
    assert [words for words in said if words not in report] == []
    assert "BLOCKED Required test collection" in report and "Workspace ready." not in report


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
def test_unsupported_python_blocks_probes(prepared, work, capsys, monkeypatch):
    def unexpected_probe(*args, **kwargs):
        pytest.fail("setup started a probe under unsupported Python")

    monkeypatch.setattr(prepared.platform, "python_version", lambda: "3.9.1")
    for probe in ("run", "windows_paths", "local_diagram", "offline_search", "test_collection"):
        monkeypatch.setattr(prepared, probe, unexpected_probe)
    monkeypatch.setattr(importlib.metadata, "version", unexpected_probe)
    monkeypatch.setattr(importlib, "import_module", unexpected_probe)
    monkeypatch.setattr(search, "tree_sitter_parser", unexpected_probe)
    for requirement in search.REQUIREMENTS:
        monkeypatch.setattr(requirement, "present", unexpected_probe)
    assert prepared.main(["--check-workspace"], work) == 1
    required = prepared.external_references.required_version("Python")
    assert f"found Python 3.9.1, require {required}.x" in capsys.readouterr().out
    assert not (work / ".ai").exists()


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
def test_unusable_mermaid_blocks_readiness(prepared, work, capsys, monkeypatch):
    def broken(root, directory):
        raise RuntimeError("browser launch failed")
    monkeypatch.setattr(prepared, "local_diagram", broken)
    assert prepared.main(["--check-workspace"], work) == 1
    output = capsys.readouterr().out
    assert "browser launch failed" in output and "npm install -g @mermaid-js/mermaid-cli" in output
    assert "Workspace ready." not in output


def test_collection_preserves_prior_runner_evidence(work, monkeypatch):
    setup = setup_script()
    calls = []
    monkeypatch.setenv("PYTEST_ADDOPTS", "--ignore=tests/spec-of-record/scripts/search --junitxml=previous.xml")
    monkeypatch.setenv("PYTEST_PLUGINS", "extra_plugin")
    def collect(command, root, env):
        assert "PYTEST_ADDOPTS" not in env and "PYTEST_PLUGINS" not in env
        assert env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] == "1"
        import spec_text
        calls.append(command)
        folder = Path(env[spec_text.TEST_RUN_NAMED])
        assert folder.is_relative_to(work) and folder != work
        return "305 tests collected in 1.3s"
    monkeypatch.setattr(setup, "run", collect)
    assert setup.test_collection(work, work) == "305 tests collected"
    assert calls == [[setup.sys.executable, "-B", "-m", "pytest", "--collect-only", "-q", "tests/spec-of-record"]]
    assert list(work.iterdir()) == []


def test_path_probe_cleans_temporary_tree(work):
    setup = setup_script()
    assert "reopened" in setup.windows_paths(work)
    assert list(work.iterdir()) == []


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
@pytest.mark.reads("setup-package-versions.md", "workspace-package-series")
def test_canon_change_updates_setup_repair(prepared, work, fixtures, monkeypatch, capsys):
    source = work / "external-references.md"
    running = "%d.%d" % prepared.sys.version_info[:2]
    source.write_text(fixtures["workspace-package-series"].replace("{python}", running), encoding="utf-8")
    monkeypatch.setattr(prepared.external_references, "REGISTER", source)
    monkeypatch.setattr(importlib.metadata, "version", lambda name: "99.41.0")
    assert prepared.main(["--check-workspace"], work) == 1
    output = capsys.readouterr().out
    assert "require 99.42.x" in output and "fastembed==99.42.*" in output


@pytest.mark.reads("setup-package-versions.md", "workspace-package-series")
def test_canon_change_updates_search_repair(prepared, work, fixtures, monkeypatch):
    source = work / "external-references.md"
    source.write_text(fixtures["workspace-package-series"], encoding="utf-8")
    monkeypatch.setattr(prepared.external_references, "REGISTER", source)
    monkeypatch.setattr(importlib.metadata, "version", lambda name: "99.41.0")
    package = next(req for req in search.REQUIREMENTS if req.name == "fastembed")
    assert not package.present(work) and "fastembed==99.42.*" in package.install


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
def test_incompatible_grammar_reports_the_language_and_repair(prepared, work, monkeypatch, capsys):
    monkeypatch.setattr(prepared.languages, "selected", lambda root: {"tsx"})
    original = search.tree_sitter_parser
    def parser(language):
        if language == "tsx":
            raise TypeError("incompatible binding")
        return original(language)
    monkeypatch.setattr(search, "tree_sitter_parser", parser)
    assert prepared.main(["--check-workspace"], work) == 1
    output = capsys.readouterr().out
    assert "tsx: incompatible binding" in output and "--prepare-languages" in output
    assert "Workspace ready." not in output


@pytest.mark.action("--check-workspace")
@pytest.mark.passes
def test_unused_grammar_never_loaded(prepared, work, monkeypatch):
    monkeypatch.setattr(prepared.languages, "selected", lambda root: {"python"})
    monkeypatch.setattr(search, "tree_sitter_parser", lambda name: pytest.fail(name))
    assert prepared.main(["--check-workspace"], work) == 0


def test_preferences_survive_the_loss_of_the_index(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    project = work / "project"
    index = project / search.SCRATCH
    index.mkdir(parents=True)
    prepared.languages.change(project, ["Go", "tsx"], [])
    shutil.rmtree(index)
    assert prepared.languages.manual(project) == {"go", "tsx"}


def test_one_checkouts_choices_reach_no_other(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    prepared.languages.change(work / "first", ["Go"], [])
    assert prepared.languages.manual(work / "second") == set()


def test_a_removed_choice_leaves_the_others(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    prepared.languages.change(work, ["Go", "tsx"], [])
    prepared.languages.change(work, [], ["Go"])
    assert prepared.languages.manual(work) == {"tsx"}


@pytest.mark.action("--update-runtime")
@pytest.mark.reports
def test_failed_update_preserves_active_runtime(prepared, work, monkeypatch):
    runtime = prepared.languages.runtime
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work))
    previous = runtime.uuid.uuid4().hex
    runtime.atomic_write(runtime.home() / "active", previous)
    monkeypatch.setattr(runtime.subprocess, "check_output", lambda *a, **k: "uv 0.13.10")
    def failed(*args, **kwargs):
        raise OSError("update interrupted")
    monkeypatch.setattr(runtime.subprocess, "run", failed)
    with pytest.raises(OSError, match="interrupted"):
        runtime.update(prepared.sys.executable)
    assert runtime.active().name == previous
    assert not (runtime.home() / "updating").exists()


@pytest.mark.action("--add-language")
@pytest.mark.passes
def test_adding_a_language_selects_it_and_downloads_nothing(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "home"))
    monkeypatch.setattr(prepared.languages, "pack", lambda: pytest.fail("unexpected grammar access"))
    root = work / "project"
    root.mkdir()
    assert prepared.main(["--add-language", "Go"], root) == 0
    assert prepared.languages.selected(root) == {"go"}


@pytest.mark.action("--remove-language")
@pytest.mark.passes
def test_removing_a_choice_leaves_a_language_the_files_show(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "home"))
    monkeypatch.setattr(prepared.languages, "pack", lambda: pytest.fail("unexpected grammar access"))
    root = work / "project"
    root.mkdir()
    (root / "main.go").touch()
    prepared.languages.change(root, ["go"], [])
    assert prepared.main(["--remove-language", "go"], root) == 0
    assert not prepared.languages.manual(root)
    assert prepared.languages.selected(root) == {"go"}


@pytest.mark.reports
@pytest.mark.parametrize("option", [pytest.param(flag, marks=pytest.mark.action(flag))
                                    for flag in ("--add-language", "--remove-language")])
def test_invalid_choice_leaves_preferences_intact(prepared, work, monkeypatch, capsys, option):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    prepared.languages.change(work, ["tsx"], [])
    assert prepared.main([option, "../lang"], work) == 1
    assert "Expected a parser name" in capsys.readouterr().out
    assert prepared.languages.manual(work) == {"tsx"}


@pytest.mark.reports
@pytest.mark.parametrize("asked", [pytest.param(asked, marks=pytest.mark.action(asked[0])) for asked in (
    ["--add-language", "Go"], ["--remove-language", "Go"], ["--prepare-languages"])], ids=lambda asked: asked[0].strip("-"))
def test_without_the_language_pack_the_script_says_so_and_writes_nothing(prepared, work, monkeypatch, capsys, asked):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    found = importlib.util.find_spec
    monkeypatch.setattr(importlib.util, "find_spec", lambda name, *a: None if name == "tree_sitter_language_pack" else found(name, *a))
    monkeypatch.setattr(prepared.languages, "pack", lambda: pytest.fail("unexpected grammar access"))
    assert prepared.main(asked, work) == 1
    assert "tree-sitter-language-pack is missing" in capsys.readouterr().out
    assert list(work.iterdir()) == []


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
@pytest.mark.reports
@pytest.mark.parametrize("asked", [pytest.param(asked, marks=pytest.mark.action(asked[0])) for asked in (
    ["--add-language", "Go"], ["--remove-language", "Go"], ["--prepare-languages"])], ids=lambda asked: asked[0].strip("-"))
def test_without_git_the_script_says_so_and_writes_nothing(prepared, work, monkeypatch, capsys, asked):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    monkeypatch.setattr(prepared.languages.shutil, "which", lambda name: None)
    assert prepared.main(asked, work) == 1
    assert "Git is missing" in capsys.readouterr().out
    assert list(work.iterdir()) == []


@pytest.mark.action("--prepare-languages")
@pytest.mark.passes
def test_preparing_no_language_downloads_no_grammar(prepared, work, monkeypatch, capsys):
    monkeypatch.setattr(prepared.languages, "selected", lambda root: set())
    monkeypatch.setattr(prepared.languages, "pack", lambda: SimpleNamespace(download=pytest.fail))
    assert prepared.main(["--prepare-languages"], work) == 0
    assert "Selected languages: none" in capsys.readouterr().out


@pytest.mark.action("--prepare-languages")
@pytest.mark.reports
def test_a_grammar_that_cannot_be_had_is_named_with_its_repair(prepared, work, monkeypatch, capsys):
    asked = []

    def blocked(names):
        asked.append(names)
        raise PermissionError("blocked")

    monkeypatch.setattr(prepared.languages, "selected", lambda root: {"go"})
    monkeypatch.setattr(prepared.languages, "pack", lambda: SimpleNamespace(download=blocked))
    assert prepared.main(["--prepare-languages"], work) == 1
    assert asked == [["go"]]
    assert "Unavailable go: blocked. Retry setup-spec-of-record.py --prepare-languages." in capsys.readouterr().out


@pytest.fixture
def published(prepared, work, monkeypatch):
    """-> the private runtime with a generation active, its installs done by stand-ins."""
    runtime = prepared.runtime
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    folder = runtime.home() / runtime.uuid.uuid4().hex
    folder.mkdir(parents=True)
    runtime.atomic_write(runtime.home() / "active", folder.name)
    monkeypatch.setattr(runtime.subprocess, "check_output", lambda *a, **kw: "uv 0.13.10")
    monkeypatch.setattr(runtime.subprocess, "run", lambda *a, **kw: None)
    return runtime


@pytest.mark.action("--update-runtime")
@pytest.mark.passes
def test_an_update_is_published_only_once_it_is_verified(published, monkeypatch):
    before = published.active()
    staged = []

    def verify(folder):
        assert published.active() == before
        staged.append(folder)

    monkeypatch.setattr(published, "verify", verify)
    published.update(sys.executable)
    assert [published.active()] == staged != [before]


@pytest.mark.action("--update-runtime")
@pytest.mark.passes
def test_an_update_through_the_action_publishes_a_new_generation(prepared, published, work, monkeypatch):
    before = published.active()
    monkeypatch.setattr(published, "verify", lambda folder: None)
    assert prepared.main(["--update-runtime", sys.executable], work) == 0
    assert published.active() != before


@pytest.mark.action("--update-runtime")
@pytest.mark.reports
def test_an_update_that_fails_says_why_and_leaves_the_active_generation(prepared, published, work, capsys):
    before = published.active()
    assert prepared.main(["--update-runtime", str(work / "absent-uv")], work) == 1
    assert "Private runtime: " in capsys.readouterr().err and published.active() == before


@pytest.mark.action("--update-runtime")
@pytest.mark.reports
@pytest.mark.parametrize("uv, said", [("absent-uv", "absent-uv"), (sys.executable, "found uv 0.1.0")], ids=["no-uv", "another-release-of-uv"])
def test_an_update_without_the_uv_it_requires_writes_nothing(prepared, work, monkeypatch, capsys, uv, said):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    monkeypatch.setattr(prepared.runtime.subprocess, "check_output", lambda *a, **kw: "uv 0.1.0")
    monkeypatch.setattr(prepared.runtime.subprocess, "run", lambda *a, **kw: pytest.fail("the update went on"))
    assert prepared.main(["--update-runtime", str(work / uv)], work) == 1
    assert said in capsys.readouterr().err and list(work.iterdir()) == []


@pytest.mark.action("--update-runtime")
@pytest.mark.reports
def test_an_update_naming_no_uv_prints_the_usage(prepared, work, capsys):
    assert prepared.main(["--update-runtime"], work) == 2
    assert "--update-runtime UV" in capsys.readouterr().out


@pytest.mark.action("--update-runtime")
@pytest.mark.passes
def test_an_update_leaves_the_generation_a_running_child_uses(published, monkeypatch):
    before = published.active()
    monkeypatch.setattr(published, "verify", lambda folder: None)
    published.update(sys.executable)
    assert published.active() != before and before.is_dir()


@pytest.mark.action("--update-runtime")
@pytest.mark.reports
def test_a_second_update_is_refused_while_one_is_under_way(published, monkeypatch):
    before = published.active()
    refused = []

    def verify(folder):
        with pytest.raises(FileExistsError):
            published.update(sys.executable)
        refused.append(published.active())

    monkeypatch.setattr(published, "verify", verify)
    published.update(sys.executable)
    assert refused == [before] and published.active() != before


def test_a_childs_environment_drops_the_callers_packages_and_leaves_the_callers_own(published, work, monkeypatch):
    monkeypatch.setenv("VIRTUAL_ENV", str(work / "application"))
    monkeypatch.setenv("PYTHONPATH", str(work / "packages"))
    callers = dict(published.os.environ)
    child = published.environment(published.active())
    assert child["SPEC_OF_RECORD_GENERATION"] == str(published.active())
    assert "VIRTUAL_ENV" not in child and "PYTHONPATH" not in child
    assert dict(published.os.environ) == callers


@pytest.fixture
def launched(published, monkeypatch):
    """-> the calls handed to a generation holding Python 3.11.9 and every package at 99.41.0."""
    installed = dict.fromkeys(published.refs.PACKAGES, "99.41.0") | {"Python": "3.11.9"}
    calls = []
    monkeypatch.setattr(published.subprocess, "check_output", lambda command, **kwargs: published.json.dumps(installed))
    monkeypatch.setattr(published.subprocess, "call", lambda command, env: calls.append(command[0]) or 0)
    return calls


def required(monkeypatch, runtime, **others):
    """Have the checkout require the versions installed, but for the ones named."""
    monkeypatch.setattr(runtime.refs, "required_version",
                        lambda name: others.get(name, "3.11" if name == "Python" else "99.41"))


@pytest.mark.action("--launch-runtime")
@pytest.mark.passes
def test_a_generation_fitting_a_checkouts_versions_is_launched(prepared, published, launched, work, monkeypatch):
    required(monkeypatch, published)
    assert prepared.main(["--launch-runtime", "-B", "check.py"], work) == 0
    assert launched == [published.executable(published.active())]


@pytest.mark.action("--launch-runtime")
@pytest.mark.reports
def test_a_generation_another_checkout_cannot_use_is_named_and_left_active(prepared, published, launched, work, monkeypatch, capsys):
    before = published.active()
    required(monkeypatch, published, Python="3.12", fastembed="99.42")
    assert prepared.main(["--launch-runtime", "-B", "check.py"], work) == 1
    assert launched == [] and published.active() == before
    errors = capsys.readouterr().err
    assert "found Python 3.11.9, require 3.12.x" in errors
    assert "found fastembed 99.41.0, require 99.42.x" in errors


@pytest.mark.action("--launch-runtime")
@pytest.mark.reports
def test_launch_before_setup_explains_repair(prepared, work, monkeypatch, capsys):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "empty"))
    assert prepared.main(["--launch-runtime", "-m", "pytest"], work) == 1
    assert "setup-spec-of-record" in capsys.readouterr().err
    assert not prepared.runtime.home().exists()


@pytest.mark.action("--launch-runtime")
@pytest.mark.passes
def test_launch_passes_the_call_to_the_checked_generation(prepared, published, work, monkeypatch):
    folder = published.active()
    done = []
    monkeypatch.setattr(published, "verify", lambda checked: done.append(("checked", checked)))
    monkeypatch.setattr(published.subprocess, "call", lambda command, env: done.append((command, env["SPEC_OF_RECORD_GENERATION"])) or 0)
    assert prepared.main(["--launch-runtime", "-m", "pytest", "-q"], work) == 0
    assert done == [("checked", folder),
                    ([published.executable(folder), "-E", "-s", "-B", "-m", "pytest", "-q"], str(folder))]
