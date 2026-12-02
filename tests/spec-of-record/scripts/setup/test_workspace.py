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
    assert "Python 3.10 or later" in capsys.readouterr().out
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
    original = search.tree_sitter_parser
    def parser(language):
        if language == "tsx":
            raise TypeError("incompatible binding")
        return original(language)
    monkeypatch.setattr(search, "tree_sitter_parser", parser)
    assert prepared.main(["--check-workspace"], work) == 1
    output = capsys.readouterr().out
    assert "tsx: incompatible binding" in output and "--upgrade" in output
    assert "Workspace ready." not in output
