#!/usr/bin/env python3
"""Number a survey, map a project's files or check a completed survey brief."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL.parent / "lib" / "spec-of-record"))
import constructs
import reading
from design_documents import kebab

FLAGS = (
    ("--write-map", "Write the project's map to FILE, which must not stand yet"),
    ("--show-next-run", "Show the next run number for PROJECT"),
    ("--check-brief", "Check FILE against its template, maps and declared slices"),
    ("--show-handoff", "Check the survey brief FILE and print its question and design inputs as JSON"),
)
# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs
BRIEFS = Path(".ai/plans/briefs")
# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space
SCRATCH = Path(".ai/tmp") / SKILL.name  # holding a folder of maps for each run, named for it

# ---- what a file is, by its extension alone -------------------------------------------------------------------------

import languages

CODE = languages.CODE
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
    if ext in (".h", ".m"):
        return "code", f"unresolved {ext}"
    if ext in CODE:
        return "code", languages.CODE[ext]
    if ext in DOCS or path.stem.lower() in DOC_NAMES and ext in ("", ".txt", ".md"):
        return "docs", "docs"
    if ext in OTHER:
        return "other", "other"
    if variant := languages.variant(path):
        return "code", variant
    return "declaration", ext or name


# ---- the folders a survey opens ------------------------------------------------------------------------------------

def walk(root: Path, start: str, excludes: list[str]) -> dict:
    """-> the names of every file the project keeps, by its ignore rules, a level of folders at a time, each level
    checked in one call to git. No file is opened. A folder holding a repository of its own is not walked: it is a
    project of its own."""
    found = {"files": [], "nested": [], "licensed": []}
    root = root.resolve(strict=True)
    with languages.ignore_rules(root) as ignored_paths:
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
                ignored = ignored_paths(asked)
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
        self.examples: dict[str, str] = {}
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
            if what == "code":
                variant = languages.variant(rel) or label
                self.examples[variant] = min(rel, self.examples.get(variant, rel))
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
                    ranked = sorted(item, key=lambda f: -sum(self.counts[f].values()))
                    total: Counter = Counter()
                    for f in ranked[10:]:
                        total.update(self.counts[f])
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
             "Every folder the project keeps is walked and no file is opened. Folder summaries group code by language. "
             "A declaration file is one in no programming language: where builds, workspaces, containers, "
             f"pipelines and tools declare themselves. Each folder holding one is a line, within a budget of {budget} "
             "lines; `--folder <path>` maps a folder the budget closes. Every README is listed after the folders. Folders of "
             "one shape are one line. A size is shown from 10 KB.", "",
             "## Folders", ""]
    lines += tree.render(start, budget)
    if tree.examples:
        lines += ["", "## Language evidence", "", "One example path per variant in the mapped folders.", ""]
        lines.extend(f"- `{variant}` from `{path}`" for variant, path in sorted(tree.examples.items()))
    readmes = [f for f in tree.readmes if not start or f.startswith(start + "/")]
    if readmes:
        lines += ["", "## READMEs", "", f"{len(readmes):,} READMEs."]
        lines += [f"- `{f}`" + (f" ({size // 1000:,} KB)" if (size := tree.size(f)) >= BIG else "") for f in readmes]
    if (rep := tree.repeated(start)):
        lines += ["", "## Names declared in three folders or more", ""] + rep
    return "\n".join(lines) + "\n", len(found["files"])


def next_run(project: str, briefs: Path) -> int:
    """-> one more than the highest run number among the project's briefs, an archived one's number never given again."""
    pattern = re.compile(rf"survey-{re.escape(project)}-run-([0-9]+)\.md")
    runs = [0]
    for folder in (briefs, briefs / "archive"):
        if folder.is_dir():
            runs += [int(m[1]) for f in folder.iterdir() if (m := pattern.fullmatch(f.name)) and f.is_file()]
    return 1 + max(runs)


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


def maps_of(brief: Path) -> list[Path]:
    """-> each map of a brief's run, in the run's folder of the scratch space, which the brief's name gives."""
    named = re.fullmatch(r"survey-(.+-run-[0-9]+)\.md", brief.name)
    if not named or kebab(named[1]) != named[1]:
        raise ValueError(f"{brief.name} is no survey brief's name, survey-<project>-run-<n>.md, so its run's maps cannot be found")
    maps = sorted((SCRATCH / named[1]).glob("*.md"))
    if not maps:
        raise ValueError(f"no map of the brief's run stands in {(SCRATCH / named[1]).as_posix()}/")
    return maps


LEAD_COLUMNS = ["Result or action", "Observer", "Supporting paths", "Responsible slice",
                "Apparent product coverage", "Uncertainties"]


def lead_errors(lines):
    """Check references in the optional leads table against the preceding slice list."""
    names = set()
    header = separator = False
    for line in lines:
        if line.fenced:
            continue
        text = line.text.strip()
        if not text:
            continue
        if not header and not text.startswith("|"):
            match = re.match(r"^- \*\*([^*]+)\*\*", text)
            if match:
                name = match[1].strip()
                if name in names:
                    yield f"Duplicate slice: {name}"
                names.add(name)
            continue
        cells = constructs.cells(text)
        if not header:
            if cells != LEAD_COLUMNS:
                yield "Expected lead columns: " + ", ".join(LEAD_COLUMNS)
                return
            header = True
        elif not separator:
            if len(cells) != len(LEAD_COLUMNS) or not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                yield "Expected a separator under the lead columns"
                return
            separator = True
        elif len(cells) != len(LEAD_COLUMNS):
            yield f"Invalid lead row: {text}"
        else:
            result, _, sources, owner, _, _ = cells
            if not any(path.strip() for path in re.findall(r"`([^`]+)`", sources)):
                yield f"Missing supporting path for lead: {result}"
            if not owner or owner not in names:
                yield f"Missing or unknown responsible slice for lead: {result} ({owner})"
    if header and not separator:
        yield "Expected a separator under the lead columns"


def handoff(brief):
    """Render the fixed message and design inputs from the same run and path."""
    path = brief.as_posix()
    run = brief.stem.rsplit("-run-", 1)[1]
    return {
        "question": (f"The survey brief is available at `{path}`. Would you like me to create a design "
                     "to bootstrap the application specs?\n\nA: Yes \\\nB: No"),
        "name": f"bootstrap-application-specs-run-{run}",
        "brief": path,
        "purpose": ("Engineers need to know which shared behavior the project promises. The application "
                    "specifications should cover the shared work identified by the survey while preserving "
                    "any existing coverage. The survey's brief, "
                    f"`{path}`, records what the code holds, the slices the specs are to be written in, "
                    "and what it leaves open."),
    }


# @canon-spec: specs/methodology/scope/form-templates.md § Form Templates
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
        if h.level == 2 and h.title == "Slices":
            yield from lead_errors(lines[h.line:h.subtree_ends - 1])
    for token in re.findall(r"\{[^{}]+\}", template):
        if token in text:
            yield f"Unfilled placeholder: {token}"
    covered = {path.rstrip("/") for line in lines if not line.fenced
               for path in re.findall(r"`([^`]+)`", line.text)}
    folders = {folder for path in maps for folder in mapped_paths(path.read_text(encoding="utf-8"))}
    for folder in sorted(folders - covered):
        yield f"Folder missing from brief: {folder}/"


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    actions = parser.add_mutually_exclusive_group(required=True)
    for flag, help_text in FLAGS:
        actions.add_argument(flag, help=help_text)
    parser.add_argument("--root", type=Path, help="project root for mapping, defaulting to the working folder")
    parser.add_argument("--folder", help="map one project-relative folder")
    parser.add_argument("--excluded-folder", action="append", help="omit a folder, repeat for each")
    parser.add_argument("--lines", type=int, help="folder line budget (300)")
    args = parser.parse_args(argv)
    if not args.write_map and any(x is not None for x in (args.root, args.folder, args.excluded_folder, args.lines)):
        parser.error("mapping options require --write-map")
    if args.lines is not None and args.lines < 1:
        parser.error("--lines must be positive")
    try:
        if args.show_next_run is not None:
            if not args.show_next_run or kebab(args.show_next_run) != args.show_next_run:
                parser.error("give the project name in kebab-case")
            print(next_run(args.show_next_run, BRIEFS))
        elif args.check_brief is not None or args.show_handoff is not None:
            brief = Path(args.show_handoff if args.show_handoff is not None else args.check_brief)
            problems = list(brief_errors(brief.read_text(encoding="utf-8"), maps_of(brief)))
            if problems:
                print("\n".join(problems), file=sys.stderr)
                return 1
            if args.show_handoff is not None:
                print(json.dumps(handoff(brief), indent=2))
        else:
            languages.require("Git", "tree-sitter-language-pack")
            root = (args.root or Path.cwd()).resolve(strict=True)
            folder = (root / (args.folder or ".")).resolve().relative_to(root).as_posix()
            output = Path(args.write_map)
            if output.exists():
                raise ValueError(f"{output} already stands, and a map is never written over. Name another file")
            text, count = survey(root, "" if folder == "." else folder, args.excluded_folder or [], args.lines or 300)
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
