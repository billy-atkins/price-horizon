"""Classification for languages."""

from pathlib import Path
import importlib.util
import shutil


# @canon-spec: specs/methodology/code.md § Tests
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


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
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
