"""Workspace setup checks the active runtime, preserves the user's environment and reports blocked work."""
import importlib.metadata
import importlib.util
from pathlib import Path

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


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
@pytest.mark.parametrize("git_missing, pytest_old", [(True, False), (False, True), (True, True)])
def test_missing_prerequisite_blocks_collection_and_reports_remedy(prepared, work, capsys, monkeypatch, git_missing, pytest_old):
    probe = prepared.run

    def versions_only(command, root, env=None):
        assert command in (["git", "--version"], ["mmdc", "--version"]), command
        if git_missing and command[0] == "git":
            raise PermissionError("launch denied")
        return probe(command, root, env)

    def unexpected_collection(*args):
        pytest.fail("setup attempted collection with a missing prerequisite")

    monkeypatch.setattr(prepared, "run", versions_only)
    monkeypatch.setattr(prepared, "test_collection", unexpected_collection)
    if pytest_old:
        monkeypatch.setattr(importlib.metadata, "version", lambda name: "8.4.0")
    assert prepared.main(["--check-workspace"], work) == 1
    report = capsys.readouterr().out
    if git_missing:
        assert "launch denied" in report and "correct PATH" in report
    if pytest_old:
        assert "found pytest 8.4.0" in report
    assert "BLOCKED Required test collection" in report and "Workspace ready." not in report


@pytest.mark.action("--check-workspace")
@pytest.mark.reports
def test_unsupported_python_blocks_probes(prepared, work, capsys, monkeypatch):
    def unexpected_probe(*args, **kwargs):
        pytest.fail("setup started a probe under unsupported Python")

    monkeypatch.setattr(prepared.sys, "version_info", (3, 9))
    for probe in ("run", "windows_paths", "local_diagram", "offline_search", "test_collection"):
        monkeypatch.setattr(prepared, probe, unexpected_probe)
    monkeypatch.setattr(importlib.metadata, "version", unexpected_probe)
    monkeypatch.setattr(importlib, "import_module", unexpected_probe)
    monkeypatch.setattr(search, "tree_sitter_parser", unexpected_probe)
    for requirement in search.REQUIREMENTS:
        monkeypatch.setattr(requirement, "present", unexpected_probe)
    assert prepared.main(["--check-workspace"], work) == 1
    assert "Python 3.11 or later" in capsys.readouterr().out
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
    source.write_text(fixtures["workspace-package-series"], encoding="utf-8")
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


def test_preferences_survive_index_loss_and_stay_local(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    a, b = work / "first", work / "second"
    prepared.languages.change(a, ["Go", "tsx"], [])
    assert prepared.languages.manual(a) == {"go", "tsx"}
    assert prepared.languages.manual(b) == set()
    prepared.languages.change(a, [], ["Go"])
    assert prepared.languages.manual(a) == {"tsx"}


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


@pytest.mark.action("--add-language", "--remove-language")
@pytest.mark.passes
def test_manual_choices_do_not_download_or_hide_observations(prepared, work, monkeypatch):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "home"))
    monkeypatch.setattr(prepared.languages, "pack", lambda: pytest.fail("unexpected grammar access"))
    root = work / "project"
    root.mkdir()
    assert prepared.main(["--add-language", "Go"], root) == 0
    assert prepared.languages.selected(root) == {"go"}
    (root / "main.go").touch()
    assert prepared.main(["--remove-language", "go"], root) == 0
    assert not prepared.languages.manual(root)
    assert prepared.languages.selected(root) == {"go"}


@pytest.mark.action("--add-language", "--remove-language")
@pytest.mark.reports
def test_invalid_choice_leaves_preferences_intact(prepared, work, monkeypatch, capsys):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    prepared.languages.change(work, ["tsx"], [])
    for option in ("--add-language", "--remove-language"):
        assert prepared.main([option, "../lang"], work) == 1
        assert "Expected a parser name" in capsys.readouterr().out
        assert prepared.languages.manual(work) == {"tsx"}


@pytest.mark.action("--prepare-languages")
@pytest.mark.parametrize("blocked", [pytest.param(False, marks=pytest.mark.passes),
                                     pytest.param(True, marks=pytest.mark.reports)])
def test_prepare_only_selected_grammars(prepared, work, monkeypatch, capsys, blocked):
    monkeypatch.setattr(prepared.languages, "selected", lambda root: {"go"} if blocked else set())
    class Cache:
        def download(self, names):
            assert blocked and names == ["go"]
            raise PermissionError("blocked")
    monkeypatch.setattr(prepared.languages, "pack", Cache)
    assert prepared.main(["--prepare-languages"], work) == int(blocked)
    report = capsys.readouterr().out
    assert ("Unavailable go: blocked" in report) == blocked
    assert ("--prepare-languages" in report) == blocked


def test_update_publishes_only_after_verification_and_preserves_running_children(prepared, work, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    runtime = prepared.languages.runtime
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    monkeypatch.setenv("VIRTUAL_ENV", str(work / "application"))
    monkeypatch.setenv("PYTHONPATH", str(work / "packages"))
    original_path = runtime.os.environ["PATH"]
    before = runtime.home() / runtime.uuid.uuid4().hex
    before.mkdir(parents=True)
    runtime.atomic_write(runtime.home() / "active", before.name)
    running = runtime.environment(runtime.active())
    checking, release = Event(), Event()
    staged = []

    def verify(folder):
        staged.append(folder)
        checking.set()
        assert release.wait(10)

    monkeypatch.setattr(runtime, "verify", verify)
    monkeypatch.setattr(runtime.subprocess, "check_output", lambda *a, **kw: "uv 0.13.10")
    monkeypatch.setattr(runtime.subprocess, "run", lambda *a, **kw: None)
    with ThreadPoolExecutor(max_workers=1) as pool:
        update = pool.submit(runtime.update, prepared.sys.executable)
        try:
            assert checking.wait(10)
            assert runtime.active() == before
            with pytest.raises(FileExistsError):
                runtime.update(prepared.sys.executable)
            assert runtime.active() == before
        finally:
            release.set()
        update.result(timeout=10)
    assert runtime.active() == staged[0] != before
    assert running["SOR_GENERATION"] == str(before) and before.is_dir()
    assert "VIRTUAL_ENV" not in running and "PYTHONPATH" not in running
    assert runtime.os.environ["PATH"] == original_path
    assert runtime.os.environ["VIRTUAL_ENV"] == str(work / "application")
    assert runtime.os.environ["PYTHONPATH"] == str(work / "packages")


@pytest.mark.action("--runtime")
@pytest.mark.reports
def test_shared_generation_is_checked_against_each_checkout(prepared, work, monkeypatch, capsys):
    runtime = prepared.runtime
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    generation = runtime.home() / runtime.uuid.uuid4().hex
    generation.mkdir(parents=True)
    runtime.atomic_write(runtime.home() / "active", generation.name)
    first, second, third = (work / name for name in ("first", "second", "third"))
    for root in (first, second, third):
        root.mkdir()
    installed = dict.fromkeys(runtime.refs.PACKAGES, "99.41.0")
    installed["Python"] = "3.11.9"
    incompatible = {"Python": "3.12", "fastembed": "99.42"}

    def requirement(name):
        if Path.cwd() == third and name in incompatible:
            return incompatible[name]
        return "3.11" if name == "Python" else "99.41"

    def inventory(command, **kwargs):
        assert command[0] == runtime.executable(generation)
        return runtime.json.dumps(installed)

    launched = []
    monkeypatch.setattr(runtime.refs, "required_version", requirement)
    monkeypatch.setattr(runtime.subprocess, "check_output", inventory)
    monkeypatch.setattr(runtime.subprocess, "call", lambda command, env: launched.append((Path.cwd(), command[0])) or 0)
    for root, status in ((first, 0), (third, 1), (second, 0)):
        monkeypatch.chdir(root)
        assert prepared.main(["--runtime", "-B", "check.py"], root) == status
        assert runtime.active() == generation
    assert launched == [(root, runtime.executable(generation)) for root in (first, second)]
    errors = capsys.readouterr().err
    assert "found Python 3.11.9, require 3.12.x" in errors
    assert "found fastembed 99.41.0, require 99.42.x" in errors


@pytest.mark.action("--runtime")
@pytest.mark.reports
def test_launch_before_setup_explains_repair(prepared, work, monkeypatch, capsys):
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "empty"))
    assert prepared.main(["--runtime", "-m", "pytest"], work) == 1
    assert "setup-spec-of-record" in capsys.readouterr().err
    assert not prepared.runtime.home().exists()


@pytest.mark.action("--runtime")
@pytest.mark.passes
def test_launch_passes_the_call_to_the_checked_generation(prepared, work, monkeypatch):
    runtime = prepared.runtime
    monkeypatch.setenv("SPEC_OF_RECORD_HOME", str(work / "private"))
    folder = runtime.home() / runtime.uuid.uuid4().hex
    runtime.atomic_write(runtime.home() / "active", folder.name)
    checked = []
    monkeypatch.setattr(runtime, "verify", checked.append)
    def child(command, env):
        assert checked == [folder]
        assert command == [runtime.executable(folder), "-E", "-s", "-B", "-m", "pytest", "-q"]
        assert env["SOR_GENERATION"] == str(folder)
        return 0
    monkeypatch.setattr(runtime.subprocess, "call", child)
    assert prepared.main(["--runtime", "-m", "pytest", "-q"], work) == 0
