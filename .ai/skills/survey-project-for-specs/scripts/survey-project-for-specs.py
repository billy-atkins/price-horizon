#!/usr/bin/env python3
"""Number a survey, map a project's files or check a completed survey brief."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL.parent / "lib"))
import reading

FLAGS = (
    ("--write-map", "Write the project's map to FILE"),
    ("--show-next-run", "Show the next run number for PROJECT"),
    ("--check-brief", "Check FILE against the template and the supplied maps"),
)

# ---- what a file is, by its extension alone -------------------------------------------------------------------------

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
    ".erb": "ERB", ".haml": "Haml", ".twig": "Twig", ".hbs": "Handlebars", ".j2": "Jinja", ".feature": "Gherkin",
}
DOCS = {".md", ".markdown", ".mdx", ".rst", ".adoc", ".asciidoc", ".txt", ".org", ".tex", ".rtf"}
DOC_NAMES = {"readme", "license", "licence", "copying", "notice", "authors", "contributors", "changelog", "changes",
             "history", "contributing", "code_of_conduct", "security", "maintainers", "codeowners"}
OTHER = {
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".icns", ".webp", ".svg", ".tif", ".tiff", ".psd", ".pdf",
    ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp3", ".mp4", ".wav", ".ogg", ".webm", ".mov", ".avi",
    ".zip", ".gz", ".tgz", ".tar", ".bz2", ".xz", ".7z", ".rar", ".jar", ".war", ".nupkg", ".whl",
    ".dll", ".exe", ".so", ".dylib", ".a", ".o", ".obj", ".lib", ".pdb", ".class", ".pyc", ".wasm", ".bin",
    ".csv", ".tsv", ".parquet", ".avro", ".db", ".sqlite", ".mdb", ".xls", ".xlsx", ".doc", ".docx", ".ppt",
    ".pptx", ".snap", ".map", ".pem", ".crt", ".cer", ".key", ".pfx", ".p12", ".resx", ".po", ".mo", ".xlf",
}
LICENSE_NAMES = {"license", "licence", "copying"}
BIG = 10_000  # bytes from which a declaration file's size is shown
ENTRIES = 40  # the most entries an opened folder shows
LOOSE = 10  # the most folders of code alone an opened folder shows a line each


def plural(n: int, word: str) -> str:
    return f"{n:,} {word}" + ("" if n == 1 else "s")


def kind(name: str) -> tuple[str, str]:
    """-> (code, its language) | (docs, docs) | (other, other) | (declaration, its extension or its name)."""
    path = PurePosixPath(name)
    ext = path.suffix.lower()
    if ext in CODE:
        return "code", CODE[ext]
    if ext in DOCS or path.stem.lower() in DOC_NAMES and ext in ("", ".txt", ".md"):
        return "docs", "docs"
    if ext in OTHER:
        return "other", "other"
    return "declaration", ext or name


# ---- the folders a survey opens ------------------------------------------------------------------------------------

def git(args: list[str], stdin: str | None = None, allowed=(0,)) -> subprocess.CompletedProcess:
    try:
        result = subprocess.run(["git", *args], input=stdin, capture_output=True, text=True, encoding="utf-8")
    except OSError as error:
        raise RuntimeError(f"Cannot run Git to read ignore rules. Check Git on PATH: {error}") from error
    if result.returncode not in allowed:
        raise RuntimeError(result.stderr.strip() or f"git {args} failed ({result.returncode})")
    return result


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def walk(root: Path, start: str, excludes: list[str]) -> dict:
    """-> the names of every file the project keeps, by its ignore rules, a level of folders at a time, each level
    checked in one call to git. No file is opened. A folder holding a repository of its own is not walked: it is a
    project of its own."""
    found = {"files": [], "nested": [], "licensed": []}
    with tempfile.TemporaryDirectory() as scratch:
        # inside a repository its own git reads the rules as the project does; outside one, a scratch repository
        root = root.resolve(strict=True)
        inside = git(["-C", str(root), "rev-parse", "--is-inside-work-tree"], allowed=(0, 128))
        if inside.stdout.strip() == "true":
            ask = ["-C", str(root), "check-ignore", "-z", "--stdin"]
        else:
            if (root / ".git").exists() or "not a git repository" not in inside.stderr:
                raise RuntimeError(inside.stderr.strip() or "Cannot determine the project's Git ignore rules")
            git(["init", "-q", "--bare", scratch])
            ask = ["-C", str(root), f"--git-dir={scratch}", f"--work-tree={root}",
                   "check-ignore", "--no-index", "-z", "--stdin"]
        found["rules"] = "the project's ignore rules, read by git"
        frontier = [start]
        while frontier:
            listing = []
            for folder in frontier:
                with os.scandir(root / folder) as directory:
                    entries = list(directory)
                names = {e.name for e in entries}
                if folder != start and ".git" in names:
                    found["nested"].append(folder)
                    continue
                dirs = [f"{folder}/{e.name}" if folder else e.name for e in entries
                        if e.is_dir(follow_symlinks=False) and e.name != ".git"]
                files = [f"{folder}/{e.name}" if folder else e.name for e in entries if e.is_file(follow_symlinks=False)]
                dirs = [d for d in dirs if not any(d == x or d.startswith(x + "/") for x in excludes)]
                listing.append((folder, dirs, files))
            ignored: set[str] = set()
            asked = [d + "/" for _, ds, _ in listing for d in ds] + [f for _, _, fs in listing for f in fs]
            if asked:
                checked = git(ask, "\0".join(asked) + "\0", allowed=(0, 1))
                ignored = {p.rstrip("/") for p in checked.stdout.split("\0") if p}
            frontier = []
            for folder, dirs, files in listing:
                files = [f for f in files if f not in ignored]
                dirs = [d for d in dirs if d not in ignored]
                found["files"] += files
                frontier += dirs
                if folder != start and any(PurePosixPath(f).stem.lower() in LICENSE_NAMES for f in files):
                    found["licensed"].append(folder)
    return found


# ---- the tree --------------------------------------------------------------------------------------------------------

class Tree:
    def __init__(self, root: Path, found: dict):
        files, nested = found["files"], found["nested"]
        self.root = root
        self.counts: dict[str, Counter] = defaultdict(Counter)  # folder -> {language, docs or other: files below}
        self.declared: dict[str, list[str]] = defaultdict(list)  # folder -> its own declaration files
        self.declared_below: Counter = Counter()  # folder -> declaration files in it and below
        self.formats: dict[str, Counter] = defaultdict(Counter)  # folder -> {declaration format: files below}
        self.children: dict[str, set[str]] = defaultdict(set)
        self.nested = set(nested)
        self.licensed = set(found["licensed"])
        # every README, wherever it is: the agent reads each in full
        self.readmes = sorted(rel for rel in files if rel.rpartition("/")[2].lower() == "readme.md")
        self.names: dict[str, list[str]] = defaultdict(list)  # a declaration's name -> the folders holding one
        for rel in files:
            folder, _, name = rel.rpartition("/")
            what, label = kind(name)
            ancestors = self.ancestors(folder)
            for a in ancestors:
                self.counts[a][label if what == "code" else what] += 1
            if what == "declaration":
                for a in ancestors:
                    self.formats[a][label] += 1
                self.declared[folder].append(name)
                self.names[name].append(folder)
                for a in ancestors:
                    self.declared_below[a] += 1
        for folder in list(self.counts) + list(self.nested):
            while folder:
                parent = folder.rpartition("/")[0]
                self.children[parent].add(folder)
                folder = parent
        self.shape: dict[str, int] = {}
        for folder in sorted(set(self.counts) | self.nested, key=lambda f: -f.count("/")):
            self.shape[folder] = hash((tuple(sorted(self.declared.get(folder, []))),
                                       tuple(sorted(k for k in self.counts[folder] if k not in ("docs", "other"))),
                                       tuple(sorted((PurePosixPath(c).name, self.shape.get(c))
                                                    for c in self.children.get(folder, ())))))

    @staticmethod
    def ancestors(folder: str) -> list[str]:
        parts = folder.split("/") if folder else []
        return [""] + ["/".join(parts[:i]) for i in range(1, len(parts) + 1)]

    def size(self, rel: str) -> int:
        return (self.root / rel).stat().st_size

    # ---- one line of the map --------------------------------------------------------------------------------------

    @staticmethod
    def tally(c: Counter, top: int = 6) -> str:
        """-> the languages a folder's files are in, the most common first, and whether it holds docs or other files;
        never a count, which says nothing a survey needs."""
        langs = [k for k, _ in c.most_common() if k not in ("docs", "other", "declaration")]
        named = ", ".join(langs[:top]) + (f" and {len(langs) - top} more languages" if len(langs) > top else "")
        rest = " and ".join(w for k, w in (("docs", "docs"), ("other", "other files")) if c[k])
        return "; ".join(x for x in (named, rest) if x)

    def declarations(self, folder: str, top: int = 14) -> str:
        names = sorted(self.declared.get(folder, []), key=str.lower)
        if not names:
            return ""
        by_ext = Counter(PurePosixPath(n).suffix.lower() for n in names)
        many = {e for e, n in by_ext.items() if e and n > 4} if len(names) > top else set()
        listed = [n for n in names if PurePosixPath(n).suffix.lower() not in many]
        out = []
        for n in listed[:top]:
            size = self.size(f"{folder}/{n}" if folder else n)
            out.append(f"`{n}`" + (f" ({size // 1000:,} KB)" if size >= BIG else ""))
        if len(listed) > top:
            out.append(f"{len(listed) - top} more")
        out += [f"`*{e}` ×{by_ext[e]}" for e in sorted(many)]
        return ", ".join(out)

    def line(self, folder: str, label: str | None = None, closed: bool = True) -> str:
        path = f"`{(label or folder) or '.'}/`"
        if folder in self.nested and folder not in self.counts:
            return f"{path} holds a repository of its own, not walked"
        bits = [b for b in [self.tally(self.counts[folder])] if b]
        if (f := self.formats.get(folder)) and folder in self.children:
            bits.append("declarations below in " + ", ".join(f"`{k}`" for k, _ in f.most_common(5)) +
                        (" and more" if len(f) > 5 else ""))
        if (d := self.declarations(folder)):
            bits.append(f"declares {d}")
        below = self.declared_below[folder] - len(self.declared.get(folder, []))
        if closed and label is None and (kids := len(self.children.get(folder, ()))):
            bits.append(f"closed by the budget: {plural(kids, 'folder')} in it" +
                        (f", {below:,} declaration files below" if below else ""))
        marks = [m for m, yes in (("its own license", folder in self.licensed), ("its own repository",
                                                                                 folder in self.nested)) if yes]
        return f"{path} " + " · ".join(b for b in bits if b) + (f" · {', '.join(marks)}" if marks and folder else "")

    # ---- the map within its budget --------------------------------------------------------------------------------

    def entries(self, folder: str) -> list[tuple]:
        """-> the entries shown under a folder: each child holding a declaration file, siblings of one shape as one
        entry, and one entry for every child holding none."""
        kids = sorted(self.children.get(folder, ()))
        declaring = [k for k in kids if self.declared_below[k] or k in self.nested]
        plain = [k for k in kids if k not in declaring]
        by_shape: dict[int, list[str]] = defaultdict(list)
        for k in kids:
            by_shape[self.shape.get(k, hash(k))].append(k)
        out: list[tuple] = []
        for group in sorted(by_shape.values(), key=lambda g: g[0]):
            if len(group) > 1:
                out.append(("same", group))
            elif group[0] in declaring:
                out.append(("folder", group[0]))
        if len(out) > ENTRIES - 1:
            weight = lambda e: -sum(self.declared_below[f] for f in (e[1] if e[0] == "same" else [e[1]]))
            kept = sorted(sorted(out, key=weight)[:ENTRIES - 1], key=lambda e: e[1][0] if e[0] == "same" else e[1])
            rest = [f for e in out if e not in kept for f in (e[1] if e[0] == "same" else [e[1]])]
            out = kept + [("rest", rest)]
        alone = [k for k in plain if len(by_shape[self.shape.get(k, hash(k))]) == 1]
        if 0 < len(alone) <= LOOSE:
            out += [("folder", k) for k in alone]
        elif alone:
            out.append(("plain", alone))
        return out

    def render(self, start: str, budget: int) -> list[str]:
        cost = 1 + len(self.entries(start))
        if cost > budget:
            return ["- " + self.line(start)]
        opened = {start}
        queue = [k for what, k in self.entries(start) if what == "folder"]
        while queue:
            queue.sort(key=lambda f: (not self.declared_below[f], f.count("/"), -self.declared_below[f], f))
            folder = queue.pop(0)
            more = self.entries(folder)
            if not more or cost + len(more) > budget:
                continue
            opened.add(folder)
            cost += len(more)
            queue += [k for what, k in more if what == "folder"]
        lines: list[str] = []

        def emit(folder: str, depth: int):
            lines.append(f"{'  ' * depth}- " + self.line(folder, closed=folder not in opened))
            if folder not in opened:
                return
            pad = "  " * (depth + 1)
            for what, item in self.entries(folder):
                if what == "folder":
                    emit(item, depth + 1)
                elif what == "same":
                    names = [PurePosixPath(f).name for f in item]
                    parent = item[0].rpartition("/")[0]
                    label = (parent + "/" if parent else "") + "{" + ", ".join(names[:30]) + \
                        (f", and {len(names) - 30} more" if len(names) > 30 else "") + "}"
                    below = sum(self.declared_below[f] for f in item)
                    lines.append(f"{pad}- {len(item)} folders of one shape, each like the first: " +
                                 self.line(item[0], label) + (f" · {below:,} declaration files in them" if below
                                                              else ""))
                elif what == "rest":
                    total = Counter()
                    for f in item:
                        total.update(self.counts[f])
                    lines.append(f"{pad}- and {len(item):,} more folders holding declaration files, "
                                 f"{sum(self.declared_below[f] for f in item):,} of them; {self.tally(total)}")
                else:
                    total: Counter = Counter()
                    for f in item[10:] if len(item) > 10 else ():
                        total.update(self.counts[f])
                    ranked = sorted(item, key=lambda f: -sum(self.counts[f].values()))
                    named = ", ".join(f"`{PurePosixPath(f).name}/` ({self.tally(self.counts[f], top=3)})"
                                      for f in ranked[:10])
                    lines.append(f"{pad}- holding no declaration file: {named}" +
                                 (f", and {len(item) - 10:,} more folders: {self.tally(total)}" if len(item) > 10
                                  else ""))
        emit(start, 0)
        return lines

    def repeated(self, start: str, top: int = 30) -> list[str]:
        """-> each declaration file's name standing in three folders or more under the start, with where most are."""
        rows = []
        for name, folders in self.names.items():
            folders = [f for f in folders if not start or f == start or f.startswith(start + "/")]
            if len(folders) < 3:
                continue
            by_depth: dict[int, list[list[str]]] = defaultdict(list)
            for f in folders:
                by_depth[f.count("/") + bool(f)].append(f.split("/") if f else [])
            where = Counter()
            for depth, paths in by_depth.items():
                pattern = "/".join(next(iter(p)) if len(p := {x[i] for x in paths}) == 1 else "*" for i in range(depth))
                where[pattern or "."] += len(paths)
            rows.append((len(folders), name, where))
        rows.sort(key=lambda r: (-r[0], r[1].lower()))
        out = [f"- `{name}` ×{n:,}: " + ", ".join(f"`{w}/` ×{c:,}" for w, c in where.most_common(6)) +
               (f", and {len(where) - 6} more places" if len(where) > 6 else "") for n, name, where in rows[:top]]
        if len(rows) > top:
            out.append(f"- and {len(rows) - top} more names")
        return out


# ---- the map ---------------------------------------------------------------------------------------------------------

def survey(root: Path, start: str, excludes: list[str], budget: int) -> tuple[str, int]:
    excludes = [e.strip("/") for e in excludes]
    if start and not (root / start).is_dir():
        raise SystemExit(f"{start}: no such folder under the root")
    found = walk(root, start, excludes)
    tree = Tree(root, found)
    lines = [f"# Map of `{root.resolve().name}`" + (f", from `{start}/`" if start else ""), "",
             f"{len(found['files']):,} files seen, none of them opened, by {found['rules']}" +
             (f", less {', '.join(f'`{e}/`' for e in excludes)}" if excludes else "") + ". The project is in " +
             tree.tally(tree.counts[start], top=12) + ".", "",
             "Every folder the project keeps is walked and no file is opened. Code is named by its language, never "
             "counted or listed. A declaration file is one in no programming language: where builds, workspaces, containers, "
             f"pipelines and tools declare themselves. Each folder holding one is a line, within a budget of {budget} "
             "lines; `--folder <path>` maps a folder the budget closes. Every README is listed after the folders. Folders of "
             "one shape are one line. A size is shown from 10 KB.", "",
             "## Folders", ""]
    lines += tree.render(start, budget)
    readmes = [f for f in tree.readmes if not start or f.startswith(start + "/")]
    if readmes:
        lines += ["", "## READMEs", "", f"{len(readmes):,} READMEs, each to be read in full."]
        lines += [f"- `{f}`" + (f" ({size // 1000:,} KB)" if (size := tree.size(f)) >= BIG else "") for f in readmes]
    if (rep := tree.repeated(start)):
        lines += ["", "## Names declared in three folders or more", ""] + rep
    return "\n".join(lines) + "\n", len(found["files"])


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def next_run(project: str, briefs: Path) -> int:
    pattern = re.compile(rf"survey-{re.escape(project)}-run-([0-9]+)\.md")
    try:
        return 1 + max((int(m[1]) for f in briefs.iterdir()
                        if (m := pattern.fullmatch(f.name)) and f.is_file()), default=0)
    except FileNotFoundError:
        return 1


def mapped_paths(text: str):
    """Recover only visible names. Grouped names share their prefix, loose names their parent's indentation."""
    parents = {}
    for line in reading.lines(text):
        if line.fenced:
            continue
        row = line.text
        match = re.match(r"^( *)- (.*)", row)
        if not match:
            continue
        depth = len(match[1]) // 2
        body = match[2]
        if body.startswith("holding no declaration file:"):
            for name in re.findall(r"`([^`]+)/`", body):
                yield parents.get(depth - 1, "") + name
        elif path := re.match(r"(?P<group>[0-9,]+ folders of one shape, each like the first: )?`([^`]+)/`", body):
            folder = path[2]
            if path["group"] and (group := re.fullmatch(r"(.*)\{(.+)\}", folder)):
                for name in group[2].split(", "):
                    if not re.fullmatch(r"and \d+ more", name):
                        yield group[1] + name
            else:
                parents[depth] = "" if folder == "." else folder + "/"
                yield folder


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates
def brief_errors(text: str, maps: list[Path]):
    template = (SKILL / "references/survey-brief-form-template.md").read_text(encoding="utf-8")
    expected = [h.title for h in reading.headings(template) if h.level == 2]
    headings = reading.headings(text)
    actual = [h.title for h in headings if h.level == 2]
    if actual != expected or sum(h.level == 1 for h in headings) > 1:
        yield f"Expected sections in order: {', '.join(expected)}. Found: {', '.join(actual)}"
    lines = reading.lines(text)
    for h in headings:
        if h.level == 2 and not any(line.text.strip() for line in lines[h.line:h.subtree_ends - 1]):
            yield f"Empty section: {h.title}"
    for token in re.findall(r"\{[^{}]+\}", template):
        if token in text:
            yield f"Unfilled template field: {token}"
    covered = {path.rstrip("/") for line in lines if not line.fenced
               for path in re.findall(r"`([^`]+)`", line.text)}
    folders = {folder for path in maps for folder in mapped_paths(path.read_text(encoding="utf-8"))}
    for folder in sorted(folders - covered):
        yield f"Folder missing from brief: {folder}/"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    actions = parser.add_mutually_exclusive_group(required=True)
    for flag, help_text in FLAGS:
        actions.add_argument(flag, help=help_text)
    parser.add_argument("--map", type=Path, action="append", help="map used for the brief, repeat for each")
    parser.add_argument("--root", type=Path, help="project root for mapping, defaulting to the working folder")
    parser.add_argument("--folder", help="map one project-relative folder")
    parser.add_argument("--exclude", action="append", help="omit a folder, repeat for each")
    parser.add_argument("--lines", type=int, help="folder line budget (300)")
    args = parser.parse_args(argv)
    if bool(args.map) != bool(args.check_brief):
        parser.error("--check-brief requires --map and only this action uses it")
    if not args.write_map and any(x is not None for x in (args.root, args.folder, args.exclude, args.lines)):
        parser.error("mapping options require --write-map")
    if args.lines is not None and args.lines < 1:
        parser.error("--lines must be positive")
    try:
        if args.show_next_run is not None:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.show_next_run):
                parser.error("give the project name in kebab-case")
            print(next_run(args.show_next_run, Path(".ai/plans/briefs")))
        elif args.check_brief:
            problems = list(brief_errors(Path(args.check_brief).read_text(encoding="utf-8"), args.map))
            if problems:
                print("\n".join(problems), file=sys.stderr)
                return 1
        else:
            root = (args.root or Path.cwd()).resolve(strict=True)
            folder = (root / (args.folder or ".")).resolve().relative_to(root).as_posix()
            text, count = survey(root, "" if folder == "." else folder, args.exclude or [], args.lines or 300)
            output = Path(args.write_map)
            output.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as pending:
                partial = Path(pending.name)
            try:
                partial.write_text(text, encoding="utf-8")
                partial.replace(output)
            finally:
                partial.unlink(missing_ok=True)
            print(f"{output}: {count:,} files seen, {len(text.splitlines()):,} lines")
        return 0
    except (OSError, RuntimeError, ValueError) as error:
        print(f"Survey failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
