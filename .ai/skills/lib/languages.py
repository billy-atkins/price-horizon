"""Classify project paths without loading parsers. Keep per-checkout preferences outside indexes."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from contextlib import contextmanager

import runtime

# @canon-spec specs/methodology/code.md § Tests
# files defining test scenarios, which are no code and count toward no language
TEST_DEFINITIONS = {".feature": "gherkin"}
CODE = {
    ".c": "C", ".h": "C", ".cc": "C++", ".cpp": "C++", ".cxx": "C++", ".hpp": "C++", ".hh": "C++", ".cs": "C#",
    ".fs": "F#", ".fsx": "F#", ".vb": "Visual Basic", ".java": "Java", ".kt": "Kotlin", ".kts": "Kotlin",
    ".scala": "Scala", ".groovy": "Groovy", ".gradle": "Groovy", ".clj": "Clojure", ".go": "Go", ".rs": "Rust",
    ".swift": "Swift", ".m": "Objective-C", ".mm": "Objective-C", ".py": "Python", ".pyi": "Python", ".rb": "Ruby",
    ".php": "PHP", ".pl": "Perl", ".pm": "Perl", ".lua": "Lua", ".r": "R", ".jl": "Julia", ".dart": "Dart",
    ".ex": "Elixir", ".exs": "Elixir", ".erl": "Erlang", ".hs": "Haskell", ".ml": "OCaml", ".elm": "Elm",
    ".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript",
    ".mts": "TypeScript", ".cts": "TypeScript", ".tsx": "TypeScript", ".vue": "Vue", ".svelte": "Svelte",
    ".html": "HTML", ".htm": "HTML", ".css": "CSS", ".scss": "CSS", ".sass": "CSS", ".less": "CSS",
    ".sh": "Shell", ".bash": "Shell", ".zsh": "Shell", ".ps1": "PowerShell", ".psm1": "PowerShell",
    ".psd1": "PowerShell", ".bat": "Batch", ".cmd": "Batch", ".sql": "SQL", ".tf": "HCL", ".hcl": "HCL",
    ".tfvars": "HCL", ".proto": "Protocol Buffers", ".graphql": "GraphQL", ".gql": "GraphQL", ".sol": "Solidity",
    ".zig": "Zig", ".nim": "Nim", ".cr": "Crystal", ".asm": "Assembly", ".s": "Assembly", ".f90": "Fortran",
    ".cob": "COBOL", ".pas": "Pascal", ".ada": "Ada", ".razor": "Razor", ".cshtml": "Razor", ".jsp": "JSP",
    ".erb": "ERB", ".haml": "Haml", ".twig": "Twig", ".hbs": "Handlebars", ".j2": "Jinja",
}

ALIASES = {"c#": "csharp", "c_sharp": "csharp", "c++": "cpp", "cpython": "python",
           "js": "javascript", "ts": "typescript", "shell": "bash", "f#": "fsharp",
           "objective-c": "objc", "visual basic": "vb", "assembly": "asm", "jinja": "jinja2", "erb": "embeddedtemplate", "jsx": "javascript", "protocol buffers": "proto"}
IGNORED = {".git", ".ai", ".venv", "venv", "__pycache__", "node_modules", "vendor", "dist",
           "artifacts", "target", "obj", "generated", "build", "coverage", ".cache", ".next"}


def canonical(name):
    lower = name.strip().casefold()
    return ALIASES.get(lower, lower)


# what a caller may require, Git and each package, with why
WHY = {"Git": "it reads the project's ignore files, which say what is no file of the project",
       "tree-sitter-language-pack": "it recognizes a source file whose extension this script does not list, and holds each language's grammar",
       "tree-sitter": "it reads a source file by its language's grammar"}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
def require(*names):
    """Raise where anything named, a key of WHY, is missing, saying which, why it is needed and how to install it. A
    caller asks before it reads or writes."""
    missing = [name for name in names
               if not (shutil.which("git") if name == "Git" else importlib.util.find_spec(name.replace("-", "_")))]
    if missing:
        remedies = ["Install Git or correct PATH for this Python process."] if "Git" in missing else []
        if missing != ["Git"]:
            remedies.append("Update the private runtime through setup-spec-of-record to install each package.")
        raise RuntimeError("; ".join(f"{name} is missing, and {WHY[name]}" for name in missing) + ". " + " ".join(remedies))


def variant(path):
    """-> the grammar a file's name calls for, or None for no code. A name whose extension CODE lacks needs the
    language pack."""
    suffix = Path(path).suffix.lower()
    if suffix in TEST_DEFINITIONS:
        return None
    if suffix in (".h", ".m"):
        return None  # Header and MATLAB/Objective-C ownership require more evidence.
    if suffix in (".tsx", ".scss", ".less", ".zsh"):
        return suffix[1:]
    if suffix in (".tf", ".tfvars"):
        return "terraform"
    if suffix == ".sass":
        return "sass"  # Do not pass indented syntax to the CSS grammar.
    if suffix in CODE:
        return canonical(CODE[suffix])
    if suffix in ("", ".md", ".txt", ".toml", ".json", ".ini", ".yaml", ".yml"):
        return None
    require("tree-sitter-language-pack")
    from tree_sitter_language_pack import detect_language_from_path
    try:
        detected = detect_language_from_path(str(path))
        return detected if detected not in ("markdown", "json", "yaml", "toml", "ini", "csv", "tsv", "text",
                                             "xml", "pem", "gitignore", "gitattributes", "git_config", "gitcommit",
                                             "editorconfig", "dotenv", "po", "log", "properties") else None
    except (ValueError, RuntimeError):
        return None


def preference_path(root):
    identity = os.path.normcase(str(Path(root).resolve()))
    return runtime.home() / "projects" / (hashlib.sha256(identity.encode()).hexdigest() + ".json")


def manual(root):
    path = preference_path(root)
    if not path.is_file():
        return set()
    return set(json.loads(path.read_text(encoding="utf-8"))).difference(TEST_DEFINITIONS.values())


def change(root, add, remove):
    path = preference_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_suffix(".lock")
    with lock.open("x") as handle:
        try:
            added, removed = set(map(canonical, add)), set(map(canonical, remove))
            if added.intersection(TEST_DEFINITIONS.values()):
                raise ValueError("Gherkin defines tests. Select the language implementing their steps.")
            if not all(re.fullmatch(r"[a-z0-9_+-]+", item) for item in added | removed):
                raise ValueError("Expected a parser name")
            selected = (manual(root) | added) - removed
            runtime.atomic_write(path, json.dumps(sorted(selected)))
        finally:
            handle.close()
            lock.unlink()


def application_path(rel):
    path = Path(rel)
    return (not rel.startswith(("specs/", "tests/spec-of-record/"))
            and not any(part in IGNORED for part in path.parts[:-1])
            and not re.search(r"\.(?:min|generated|g)\.", path.name))


def application_paths(root, paths):
    """Filter language evidence independently of the formal inventory. A commit already omits submodule contents."""
    from functools import cache

    @cache
    def owned(directory):
        if directory == root:
            return True
        return (directory != directory.parent and not directory.is_symlink()
                and not (directory / ".git").exists() and owned(directory.parent))

    for rel in paths:
        if not application_path(rel):
            continue
        if isinstance(root, Path):
            path = root / rel
            if path.is_symlink() or not owned(path.parent):
                continue
        yield rel


def provisional_source(rel):
    if not application_path(rel):
        return False
    path = Path(rel)
    return path.suffix.lower() in TEST_DEFINITIONS or path.suffix.lower() in CODE or bool(variant(rel))


def candidates(root):
    """Provisional application evidence only. Formal code checks keep their own boundaries."""
    for base, folders, files in os.walk(root):
        folders[:] = [d for d in folders if d not in IGNORED and not (Path(base) / d / ".git").exists()]
        for filename in files:
            path = Path(base) / filename
            rel = path.relative_to(root).as_posix()
            if not path.is_symlink() and provisional_source(rel):
                yield rel


def under_git(root):
    """Respect the same discovery ceiling as Git, including for a checkout inside another repository."""
    ceilings = {os.path.normcase(os.path.abspath(c))
                for c in os.environ.get("GIT_CEILING_DIRECTORIES", "").split(os.pathsep) if c}
    folder = os.path.abspath(root)
    while not os.path.exists(os.path.join(folder, ".git")):
        parent = os.path.dirname(folder)
        if parent == folder or os.path.normcase(parent) in ceilings:
            return False
        folder = parent
    return True


@contextmanager
def ignore_rules(root):
    """Apply the project's ignore files even when it was unpacked without a repository."""
    import spec_text

    def git(args, data=None, allowed=(0,)):
        try:
            answer = subprocess.run(["git", *args], cwd=root, **spec_text.NO_WINDOW,
                                    input=data, capture_output=True)
        except OSError as error:
            raise RuntimeError(f"Cannot run Git to read ignore rules. Check Git on PATH: {error}") from error
        if answer.returncode not in allowed:
            raise RuntimeError(answer.stderr.decode(errors="replace") or f"Git exited with {answer.returncode}")
        return answer.stdout

    with tempfile.TemporaryDirectory() as scratch:
        args = ["check-ignore", "-z", "--stdin"]
        if not under_git(root):
            git(["init", "-q", "--bare", scratch])
            args = [f"--git-dir={scratch}", f"--work-tree={root}", *args, "--no-index"]

        def ignored(paths):
            data = ("\0".join(paths) + "\0").encode()
            return {p.rstrip("/") for p in git(args, data, (0, 1)).decode().split("\0") if p}

        yield ignored


def project_paths(root):
    if not isinstance(root, Path):
        # A commit supplies its own tracked inventory, independent of today's ignore files.
        return sorted(rel for rel in root.store["files"] if provisional_source(rel))
    paths = list(candidates(root))
    if not paths:
        return []
    with ignore_rules(root) as ignored:
        return sorted(set(paths) - ignored(paths))


def selected(root):
    import code_checks
    roots = code_checks.code_roots(root)
    paths = (application_paths(root, (rel for _, rel in code_checks.code_files(root, *roots)))
             if roots else project_paths(root))
    return ({v for path in paths if (v := variant(path))} | manual(root)
            | set(code_checks.stack_languages(root)))


def pack():
    import tree_sitter_language_pack as provider
    return provider.pack_with_config(provider.PackConfig(cache_dir=str(runtime.home() / "grammars")))
