"""Check this workspace using the Python executable the user selected."""
import importlib
import os
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / ".ai" / "skills" / "lib" / "spec-of-record"))
# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space
SCRATCH = ".ai/tmp/setup-spec-of-record"


import external_references
import languages
import runtime


def command_line(args):
    if os.name == "nt":
        return "& " + " ".join("'" + str(arg).replace("'", "''") + "'" for arg in args)
    return shlex.join(map(str, args))


def run(command, root, env=None):
    from spec_text import NO_WINDOW, background_worker
    done = subprocess.run(command, cwd=root, capture_output=True, text=True, errors="replace", env=env, **(NO_WINDOW if command[0] == 'git' else background_worker()))
    if done.returncode:
        raise RuntimeError((done.stderr or done.stdout).strip() or f"exit status {done.returncode}")
    return done.stdout.strip()


def windows_paths(directory):
    """Exercise ordinary paths in this workspace, in the actual process."""
    with tempfile.TemporaryDirectory(dir=directory) as name:
        folder = Path(name)
        short = folder / "short"
        short.write_bytes(b"workspace")
        if short.read_bytes() != b"workspace":
            raise OSError("short-path readback failed")
        deep = folder
        while len(str(deep / "probe").encode("utf-16-le")) // 2 <= 259:
            deep /= "long-path-probe"
        try:
            deep.mkdir(parents=True, exist_ok=True)
            probe = deep / "probe"
            probe.write_bytes(b"workspace")
            if probe.read_bytes() != b"workspace":
                raise OSError("long-path readback failed")
        except OSError as error:
            import winreg
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\FileSystem") as key:
                try:
                    enabled = winreg.QueryValueEx(key, "LongPathsEnabled")[0]
                except FileNotFoundError:
                    enabled = 0
            remedy = ("check permissions and restart the selected runtime" if enabled
                      else "ask an administrator to enable the machine-wide LongPathsEnabled setting and start a fresh process")
            raise OSError(f"{error}. {remedy}") from error
    return "wrote and reopened a path beyond 259 characters"


def test_collection(root, scratch):
    import spec_text
    args = [sys.executable, "-B", "-m", "pytest", "--collect-only", "-q", "tests/spec-of-record"]
    with tempfile.TemporaryDirectory(dir=scratch) as name:
        output = run(args, root, spec_text.pytest_environment(name))
    count = re.search(r"\b([1-9][0-9]*) tests? collected\b", output)
    if not count:
        raise RuntimeError("pytest did not report a positive test count: " + output[-400:])
    return count[0]


def local_diagram(root, scratch):
    renderer = root / ".ai/skills/author-mermaid-diagram/scripts/author-mermaid-diagram.py"
    with tempfile.TemporaryDirectory(dir=scratch) as name:
        directory = Path(name)
        source = directory / "probe.mmd"
        source.write_text("flowchart LR\n    A --> B\n", encoding="utf-8")
        run([sys.executable, "-B", renderer, "--render-diagrams", source,
             "--output-directory", directory], root)
    return "rendered a local PNG with mmdc"


def offline_search(root, scratch):
    import search
    with tempfile.TemporaryDirectory(dir=scratch) as name:
        engine = search.Search(root, cover=["specs/methodology/skills/registered-skills.md"], scratch=name, quiet=True)
        try:
            result = engine.meaning("The registered skills apply the methodology rules.", limit=1)
            if not result.places or not all(search.valid_place(place) for place in result.places):
                raise RuntimeError("offline search did not return a verifiable hit")
        finally:
            engine.db.close()
    return "verified the places a model-backed search answered with"


def verify_grammar(name, parser):
    """Use search's effective queries, including corrections for broken provider tags."""
    import search
    from tree_sitter import QueryCursor
    tree = parser.parse(b"")
    if name in ("typescript", "tsx", "javascript", "csharp", "go", "python"):
        return
    tags, relations = search.compiled_queries(name, parser.language)
    for query in (tags, relations):
        if query is not None:
            QueryCursor(query).matches(tree.root_node)
    if tags is None or name not in search.TAGGED_CALLS | search.TAGGED_REFERENCES:
        print(f"LIMITED {name}: check structural coverage in results.")


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
def prepare_languages(root, argv):
    import argparse
    parser = argparse.ArgumentParser(allow_abbrev=False)
    for option in ("--add-language", "--remove-language"):
        parser.add_argument(option, action="append", default=[])
    parser.add_argument("--prepare-languages", action="store_true")
    args = parser.parse_args(argv)
    try:
        languages.require("Git", "tree-sitter-language-pack", *(["tree-sitter"] if args.prepare_languages else []))
    except RuntimeError as error:
        print(f"Cannot select or prepare a language: {error}")
        return 1
    if args.add_language or args.remove_language:
        try:
            languages.change(root, args.add_language, args.remove_language)
        except (OSError, ValueError) as error:
            print(f"Cannot update language selection: {error}")
            return 1
    selected = sorted(languages.selected(root))
    print("Selected languages:", ", ".join(selected) or "none")
    if not args.prepare_languages:
        return 0
    pack = languages.pack()
    failed = []
    for name in selected:
        try:
            pack.download([name])
            from tree_sitter import Parser
            verify_grammar(name, Parser(pack.language_cache_only(name)))
            print("Ready:", name)
        except Exception as error:
            failed.append(name)
            print(f"Unavailable {name}: {error}. Retry setup-spec-of-record.py --prepare-languages.")
    return int(bool(failed))


def check_workspace(root):
    failures = []

    def check(label, probe, remedy):
        try:
            detail = probe()
        except Exception as error:
            failures.append(label)
            print(f"FAILED  {label}: {error}\n        {remedy}")
            return False
        print(f"OK      {label}: {detail}")
        return True

    print(f"Python  {sys.executable} ({sys.version.split()[0]})")
    try:
        external_references.check_version("Python", platform.python_version())
    except (RuntimeError, ValueError) as error:
        print(f"FAILED  Python: {error}. Select or install the required Python and rerun setup.\n"
              "BLOCKED  Package and model checks, workspace checks and test collection.")
        return 1
    git_ok = check("Git", lambda: run(["git", "--version"], root), "Install Git or correct PATH for this Python process.")
    try:
        import search
    except ImportError as error:
        print(f"FAILED  Python search runtime: {error}. Select a full Python build with SQLite support.\n"
              "BLOCKED Search verification and test collection.")
        return 1
    scratch = root / SCRATCH
    try:
        scratch.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        print(f"FAILED  Workspace scratch: {error}\nBLOCKED  Workspace probes. Select a writable workspace and rerun.")
        return 1
    if os.name == "nt":
        check("Windows long paths", lambda: windows_paths(scratch), "Verify workspace access, then rerun in a fresh process.")

    mermaid = "@mermaid-js/mermaid-cli"
    try:
        mermaid_series = external_references.required_version(mermaid)
        pins = {req.name: external_references.pip_requirement(req.name) for req in search.REQUIREMENTS if req.module}
        pins["pytest"] = external_references.pip_requirement("pytest")
    except ValueError as error:
        print(f"FAILED  Package register: {error}")
        return 1

    def verify_mermaid():
        executable = shutil.which("mmdc") or shutil.which("mmdc.cmd")
        if not executable:
            raise RuntimeError("mmdc is missing from PATH")
        version = external_references.check_version(mermaid, run([executable, "--version"], root))
        return f"{version}, {local_diagram(root, scratch)}"

    check("Local Mermaid rendering", verify_mermaid,
          f"Install with npm install -g {mermaid}@{mermaid_series}.x and check the browser launch diagnostic.")
    packages_ok = True
    for requirement in search.REQUIREMENTS:
        if requirement.name == "the model's files":
            continue
        def probe(req=requirement):
            if req.module:
                importlib.import_module(req.module)
                return external_references.check_version(req.name)
            elif not req.present(root):
                raise RuntimeError(req.why)
            return "available"
        remedy = ("Update the private runtime through setup-spec-of-record for " + pins[requirement.name]
                  if requirement.module else requirement.install)
        if not check(requirement.name, probe, remedy):
            packages_ok = False

    def verify_parsers():
        selected = sorted(languages.selected(root) - {"python"})
        for language in selected:
            try:
                verify_grammar(language, search.tree_sitter_parser(language))
            except Exception as error:
                raise RuntimeError(f"{language}: {error}") from error
        return ", ".join(selected) or "no external parser required"

    if packages_ok:
        check("Parser compatibility", verify_parsers, "Run setup-spec-of-record.py --prepare-languages.")

    pytest_ok = check("pytest", lambda: external_references.check_version("pytest"),
                      "Update the private runtime for " + pins["pytest"])

    if packages_ok:
        install = [sys.executable, "-B", root / ".ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py",
                   "--install-model"]
        check("Offline model-backed search", lambda: offline_search(root, scratch),
              "For a missing or unusable model, run " + command_line(install) + ". For a runtime or access error, correct it and retry.")
    else:
        print("BLOCKED Offline model-backed search until its Python dependencies are usable.")
    if pytest_ok and git_ok:
        check("Required test collection", lambda: test_collection(root, scratch), "Correct the reported collection error and rerun setup.")
    else:
        print("BLOCKED Required test collection until pytest and Git are usable.")
    print("Workspace needs attention." if failures else "Workspace ready.")
    return int(bool(failures))


FLAGS = (
    ("--launch-runtime", "ARGS", runtime.launch, "check the private environment and launch a command in it"),
    ("--update-runtime", "UV", runtime.update, "install or update the private environment with the uv named"),
    ("--check-workspace", "", check_workspace, "verify local rendering, search and test readiness"),
    ("--add-language", "NAME", prepare_languages, "record a project language"),
    ("--remove-language", "NAME", prepare_languages, "remove a manual selection"),
    ("--prepare-languages", "", prepare_languages, "prepare selected grammars"),
)


def main(argv, root=ROOT):
    for flag, _, action, _ in FLAGS:
        if argv and argv[0] == flag:
            if action is runtime.launch:
                return runtime.attempt(action, argv[1:])
            if action is runtime.update and len(argv) == 2:
                return runtime.attempt(action, argv[1])
            if action is prepare_languages:
                return action(root, argv)
            if argv == [flag] and action is not runtime.update:
                return action(root)
    print("Usage: setup-spec-of-record.py --launch-runtime [ARGS] | --update-runtime UV | --check-workspace | [--add-language NAME] [--remove-language NAME] [--prepare-languages]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
