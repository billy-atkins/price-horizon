"""A spec's text as the skills' scripts share it: its sections and their lineages, where a Spec of Record address resolves, the
tree of scopes placing each file, the files in scope with their texts, and the tests' fixture files. It also holds
what a run of the tests and the scripts starting one share: the run's folder, its turn and its environment. Where a
line stands, in a fenced block or under a heading, and the form a Spec of Record address takes are the one reading's, which each
function here gives in the shape its callers read. Every skill's script reads the project through it."""
import fnmatch
import functools
import os
import re
import subprocess
from pathlib import Path, PurePosixPath

import citation_links
import reading

# On Windows, a console program a process with no console starts, as the search's serving process starts git, opens
# a console window of its own, which takes the user's focus; the flag gives it none.
NO_WINDOW = {"creationflags": 0x08000000} if os.name == "nt" else {}


def publish_manual_report(staged, destination, selected, finished, exitstatus):
    """Publish a complete manual JUnit run after the writer closes it, still under the project turn."""
    import xml.etree.ElementTree as ET
    if not selected or any(item not in finished for item in selected) or exitstatus not in (0, 1) or not staged.is_file():
        return False
    try:
        report = ET.parse(staged)
    except ET.ParseError:
        return False
    if report.find(".//testcase") is None:
        return False
    staged.replace(destination)
    return True


def manual_attempt(root, source, node):
    """The same case can be invoked with different pytest root directories."""
    import hashlib
    identity = source + "::" + node.partition("::")[2]
    return Path(root) / TEST_RUN / "evidence" / "manual" / hashlib.sha256(identity.encode()).hexdigest()


def pytest_environment(run):
    """Run the project's pytest configuration independently of the caller's test selection and plugins."""
    env = dict(os.environ, **{TEST_RUN_NAMED: str(run)}, **run_starter())
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_PLUGINS", None)
    # Exclude caller tracing context from both the child and its input fingerprint.
    # Leave unrelated application thread and session settings alone.
    for key in tuple(env):
        if key.endswith("_TOOL_CALL_ID"):
            prefix = key.removesuffix("_TOOL_CALL_ID")
            for suffix in ("_TOOL_CALL_ID", "_THREAD_ID", "_SESSION_ID"):
                env.pop(prefix + suffix, None)
    env.pop("SPEC_OF_RECORD_TEST_DESIGN", None)
    env.pop("SPEC_OF_RECORD_AUDIT_REPORT", None)
    env.pop("SPEC_OF_RECORD_FULL_TESTS", None)
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    return env


def run_starter():
    """-> the variable naming this process and when it started, for a run it starts, so the run can tell whether its
    starter, holding the project root's turn, still runs."""
    import search
    return {TEST_RUN_STARTER: "%d %s" % (os.getpid(), search.process_started(os.getpid()))}


def background_worker():
    """Give a Windows worker a hidden console that its own console children can inherit."""
    if os.name != "nt":
        return {}
    startup = subprocess.STARTUPINFO()
    startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow = subprocess.SW_HIDE
    return {"startupinfo": startup, "creationflags": subprocess.CREATE_NEW_CONSOLE}


class CommitTree:
    """A commit's files read through git in memory, a path of the tree as pathlib.Path gives one: the one reader a check
    reads a tree through, the working tree being a pathlib.Path, so every check runs over either tree and writes no
    file. A file's text is read as the working tree's is, its line endings made newlines."""

    def __init__(self, repo, commit="HEAD", rel="", store=None, run_git=None):
        self.repo, self.commit, self.rel = Path(repo), commit, rel
        if run_git is not None:
            self.run_git = run_git
        if store is None:
            out = self.run_git(["git", "ls-tree", "-r", "-z", commit], self.repo)
            files = {}
            for entry in out.decode("utf-8").split("\0"):
                if entry:
                    meta, path = entry.split("\t", 1)
                    if meta.split()[1] == "blob":
                        files[path] = meta.split()[2]
            dirs = {""} | {p.rsplit("/", 1)[0] for f in files for p in [f] if "/" in f}
            dirs |= {d.rsplit("/", i)[0] for d in list(dirs) for i in range(1, d.count("/") + 1)}
            store = {"files": files, "dirs": dirs, "blobs": {}}
        self.store = store

    @staticmethod
    def run_git(command, root, **kwargs):
        return subprocess.run(command, cwd=root, capture_output=True, check=True, **NO_WINDOW, **kwargs).stdout

    def _at(self, rel):
        node = object.__new__(type(self))
        node.repo, node.commit, node.rel, node.store = self.repo, self.commit, rel, self.store
        node.run_git = self.run_git
        return node

    def __truediv__(self, other):
        rel = posix_join(self.rel, str(other).replace("\\", "/"))
        return self._at(rel)

    def joinpath(self, *others):
        node = self
        for other in others:
            node = node / other
        return node

    @property
    def name(self):
        return PurePosixPath(self.rel).name

    @property
    def stem(self):
        return PurePosixPath(self.rel).stem

    @property
    def suffix(self):
        return PurePosixPath(self.rel).suffix

    @property
    def parts(self):
        return PurePosixPath(self.rel).parts

    @property
    def parent(self):
        return self._at(self.rel.rsplit("/", 1)[0] if "/" in self.rel else "")

    def as_posix(self):
        return self.rel

    def __str__(self):
        return f"{self.commit}:{self.rel}"

    __repr__ = __str__

    def __eq__(self, other):
        return isinstance(other, CommitTree) and (self.commit, self.rel) == (other.commit, other.rel)

    def __hash__(self):
        return hash((self.commit, self.rel))

    def __lt__(self, other):
        return self.rel < other.rel

    def resolve(self):
        return self

    def relative_to(self, other):
        base = other.rel if isinstance(other, CommitTree) else str(other)
        return PurePosixPath(self.rel).relative_to(base or ".")

    def is_relative_to(self, other):
        base = other.rel if isinstance(other, CommitTree) else str(other)
        return not base or self.rel == base or self.rel.startswith(base + "/")

    def is_file(self):
        return self.rel in self.store["files"]

    def is_dir(self):
        return self.rel in self.store["dirs"]

    def exists(self):
        return self.is_file() or self.is_dir()

    def _below(self):
        """Every file and directory under this one, as paths from the tree's root."""
        prefix = self.rel + "/" if self.rel else ""
        return sorted(p for p in self.store["files"].keys() | self.store["dirs"] if p and p.startswith(prefix))

    def iterdir(self):
        prefix = self.rel + "/" if self.rel else ""
        return [self._at(p) for p in self._below() if "/" not in p[len(prefix):]]

    def glob(self, pattern):
        prefix, steps = (self.rel + "/" if self.rel else ""), pattern.split("/")
        return [self._at(p) for p in self._below() if len(p[len(prefix):].split("/")) == len(steps)
                and all(fnmatch.fnmatchcase(s, g) for s, g in zip(p[len(prefix):].split("/"), steps))]

    def rglob(self, pattern):
        return [self._at(p) for p in self._below() if fnmatch.fnmatchcase(p.rsplit("/", 1)[-1], pattern)]

    def read_bytes(self):
        if not self.is_file():
            raise FileNotFoundError(str(self))
        blobs = self.store["blobs"]
        if not blobs:
            # every blob read in one call, as a check reads most of the tree
            shas = sorted(set(self.store["files"].values()))
            out = self.run_git(["git", "cat-file", "--batch"], self.repo, input="\n".join(shas).encode() + b"\n")
            at, loaded = 0, {}
            for sha in shas:
                end = out.find(b"\n", at)
                header = out[at:end].split() if end >= 0 else []
                if header == [sha.encode(), b"missing"]:
                    raise ValueError(f"Git reports object {sha} missing")
                if len(header) != 3 or header[:2] != [sha.encode(), b"blob"] or not header[2].isdigit():
                    raise ValueError(f"Git returned an invalid batch header for object {sha}")
                start = end + 1
                stop = start + int(header[2])
                if out[stop:stop + 1] != b"\n":
                    raise ValueError(f"Git returned incomplete content for object {sha}")
                loaded[sha] = out[start:stop]
                at = stop + 1
            blobs.update(loaded)
        return blobs[self.store["files"][self.rel]]

    def read_text(self, encoding="utf-8"):
        return self.read_bytes().decode(encoding).replace("\r\n", "\n").replace("\r", "\n")

    def tracked(self):
        """-> every file the commit holds, the tracked set a check of the working tree reads from git ls-files."""
        return set(self.store.get("tracked", self.store["files"]))


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
def audit_read(operation, *args, **kwargs):
    """Retry a busy file at the operation that needs it. Never substitute an empty or cached input."""
    import errno
    import time
    for delay in (0.05, 0.2, None):
        try:
            return operation(*args, **kwargs)
        except OSError as error:
            if delay is None or not (isinstance(error, (PermissionError, BlockingIOError))
                                     or error.errno in (errno.EBUSY, errno.ETXTBSY)
                                     or getattr(error, "winerror", None) in (32, 33)):
                raise
            time.sleep(delay)


class FileTree(CommitTree):
    """Files held in memory by their paths from the tree's root, a path of the tree as CommitTree gives one: what the
    audit reads a folder's files into once, and what a test hands a check in place of a folder. `files` maps each path to
    its text or its bytes; `tracked`, the files version control tracks, is every file where none is given."""

    def __init__(self, files, tracked=None):
        data = {p: (t.encode("utf-8") if isinstance(t, str) else t) for p, t in files.items()}
        dirs = {""}
        for p in data:
            parts = p.split("/")
            dirs |= {"/".join(parts[:i]) for i in range(1, len(parts))}
        self.repo, self.commit, self.rel = None, "files", ""
        self.store = {"files": {p: p for p in data}, "dirs": dirs, "blobs": data,
                      "tracked": set(data) if tracked is None else set(tracked)}

    @classmethod
    def of_folder(cls, root):
        """Read tracked and unignored files, or the unpacked project. Stack exclusions need no content."""
        root = Path(root)
        held, listed = file_inventory(root)
        tree = scope_tree(root)
        if listed is None:
            listed = {p for _, p in files_under(root, root, (SCRATCH_SPACE,), tree.excluded_from_code)}
        files = {}
        for p in sorted(listed):
            if tree.excluded_from_code(p):
                continue
            try:
                files[p] = audit_read((root / p).read_bytes)
            except FileNotFoundError:
                continue  # listed by version control and gone from the working tree
        return cls(files, held if held is not None else set(files))

    def __str__(self):
        return self.rel

    __repr__ = __str__


def posix_join(base, rel):
    """-> rel joined to base, a path from the tree's root, '.' and '..' folded."""
    out = [p for p in base.split("/") if p]
    for part in rel.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            out = out[:-1]
        else:
            out.append(part)
    return "/".join(out)


def file_inventory(root):
    """Return the tracked set and the complete visible set from one Git listing.
    The question mark marks an untracked path. NUL separators keep path spelling intact."""
    def has_repository():
        ceilings = {os.path.normcase(os.path.abspath(p))
                    for p in os.environ.get("GIT_CEILING_DIRECTORIES", "").split(os.pathsep) if p}
        folder = Path(root).resolve()
        for path in (folder, *folder.parents):
            if path != folder and os.path.normcase(str(path)) in ceilings:
                break
            if (path / ".git").exists():
                return True
        return False

    def inventory():
        try:
            result = subprocess.run(["git", "ls-files", "-t", "-z", "--cached", "--others", "--exclude-standard"],
                                    cwd=root, capture_output=True, **NO_WINDOW)
        except FileNotFoundError:
            if not has_repository():
                return None
            raise
        if not result.returncode:
            return result.stdout
        reason = result.stderr.decode("utf-8", "replace").strip()
        if "not a git repository" in reason.lower() and not has_repository():
            return None
        raise PermissionError(f"cannot list files in {root}: {reason}")

    output = audit_read(inventory)
    if output is None:
        return None, None
    held, listed = set(), set()
    for item in output.split(b"\0"):
        if item:
            path = os.fsdecode(item[2:])
            listed.add(path)
            if item[:1] != b"?":
                held.add(path)
    return held, listed


def tracked(root, others=False):
    """-> the set of files version control tracks under root, as paths from it, and with others the untracked files
    git does not ignore too, or None where root is under no version control: the commit's own files, for a commit's
    tree."""
    if isinstance(root, CommitTree):
        return set(root.store["files"]) if others else root.tracked()
    command = ["git", "ls-files"] + (["--cached", "--others", "--exclude-standard"] if others else [])
    try:
        out = subprocess.run(command, cwd=root, capture_output=True, text=True, check=True, **NO_WINDOW).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return set(out.split("\n")) - {""}


def as_root(root):
    """-> the tree a check reads: a CommitTree as it is, anything else the working tree at that path."""
    return root if isinstance(root, CommitTree) else Path(root).resolve()


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def read(path):
    """-> a file's text with each reference's link stripped, so every check reads the reference as written."""
    path = path if isinstance(path, CommitTree) else Path(path)
    return citation_links.strip(path.read_text(encoding="utf-8"))


HEADING = reading.SECTION_HEADING  # a heading naming a section, the one reading's


RECORD_SELECTOR = reading.KEYED  # a Spec of Record address's keyed part, the one reading's


def strip_fences(text):
    """-> the text with each line of a fenced block blank, its fences among them, so a check reads no example as live
    content and each other line keeps its number. An indented code block's lines stand."""
    return reading.live(text, blank="")


def headings(text):
    """-> [(level, title)] of the headings naming sections, the file's title among them, from live content only."""
    return [(h.level, h.title) for h in reading.headings(text)]


def section_at_level(text, title, level=2):
    """Read the named heading at its required level, including its subsections."""
    lines = text.split("\n")
    headings = [h for h in reading.headings(text) if h.level <= level]
    for index, heading in enumerate(headings):
        if heading.level == level and heading.title == title:
            end = headings[index + 1].line - 1 if index + 1 < len(headings) else len(lines)
            return "\n" + "\n".join(lines[heading.line:end]) + ("\n" if end < len(lines) else "")
    return None


def sections(text):
    """-> {lineage: (heading_line, end_line)}, 0-based, over raw lines.

    A section's own text is the lines after its heading up to the next heading at any
    level. A fenced block's lines hold no heading, and are kept in the numbering,
    since a diagram's fence is part of the section it sits in. Of two headings sharing
    a lineage, the lineage names the first.
    """
    return {" § ".join(lineage): (h.line - 1, h.ends - 1) for lineage, h in reading.sections(text).items()}


def parse_citation(cite, host):
    """A Spec of Record address's (file, lineage, selector), as the one reading reads its form; a same-file form resolves to its
    host, and the selector is the text of a record or part address's `[...]`, or None. Text that is no Spec of Record address
    names itself as a file."""
    c = reading.parse_citation(cite)
    if c is None:
        return cite.strip(), "", None
    return c.file or host, c.path, c.selector


def resolve(cite, host):
    """A Spec of Record address's (file, lineage); a same-file form resolves to its host. A record
    address's `[...]` selector is dropped: this names the record section holding it."""
    path, target, _ = parse_citation(cite, host)
    return path, target


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def lineages(text):
    """-> {the path of a section below the file's title, its headings joined by the section sign}, one to each
    section."""
    return {" § ".join(lineage) for lineage in reading.sections(text)}


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# the home of the tree of scopes: scope_tree reads its Scopes records and the table placing a file that serves several
# sub-scopes, so a scope's paths are read from there
SCOPE_HOME = "scope/what-spec-of-record-governs.md § What Spec of Record Governs"
SCOPE_TREE_HOME = "specs/methodology/scope/what-spec-of-record-governs.md"
SCOPES_TITLE = "What Spec of Record Governs"
SCOPES_SECTION = SCOPES_TITLE + " § Scopes"
# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# the script's copy of the tree's scopes, each with its parent, in the records' order, held to the Scopes records by the
# audit's check so a difference is reported for the user to review; the names the scripts take a scope by
SCOPES = (("spec-of-record", None), ("specs", "spec-of-record"), ("canon-specs", "specs"), ("core-canon", "canon-specs"),
          ("skills", "canon-specs"), ("application-specs", "specs"), ("code", "spec-of-record"),
          ("documentation", "spec-of-record"), ("working-files", "spec-of-record"), ("other", "spec-of-record"))
SPEC_OF_RECORD, SPECS, CANON_SPECS, APPLICATION_SPECS = "spec-of-record", "specs", "canon-specs", "application-specs"
CORE_CANON, SKILLS = "core-canon", "skills"
CODE, DOCUMENTATION, WORKING_FILES, OTHER = "code", "documentation", "working-files", "other"
# @canon-spec specs/methodology/checks.md § Check
# the value a reader names the fixture files by, which no scope's name takes in
FIXTURE_FILES = "fixture-files"


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
READING_CHECKS = "specs/methodology/semantic-check-methods/specification-reading-checks.md"
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
CODE_READING_CHECKS = "specs/methodology/code-reading-checks.md"
# Each skill is responsible only for its own methodology table.
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
OWNED_CHECK_TABLES = {
    "audit-specs": ("specs/methodology/audit-script-checks.md", "Audit Script Checks"),
    "audit-spec-implementation": (CODE_READING_CHECKS, "Code Reading Checks"),
}

REGISTRY = "specs/methodology/skills/registered-skills.md"


REGISTRY_RULE = "skills/registered-skills.md § Registered Skills"
REGISTRATIONS = "Registered Skills § Skill Registrations"


def section_records(text, lineage):
    """-> [({field: value}, 1-based line)] of the records a record section of a file's text holds, in their order, or
    None where the text holds no section of that lineage."""
    import record_types
    if lineage not in sections(text):
        return None
    records, _ = record_types.parse_records(text, lineage)
    return [({k: v for k, v, _ in rec}, rec[0][2] + 1) for rec in records]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec specs/methodology/skills/registered-skills.md § Registered Skills
def registry(root):
    """-> (skill names, problems): the skills the skills registry registers, read from its registrations.

    A missing registry, one registering no skill, or a registration not naming one is a problem, so a broken registry
    is reported rather than read as an empty scope. A commit made before the registry held records is read by the
    table it held.
    """
    p = root / REGISTRY
    if not p.exists():
        return [], [(SCOPE_HOME, REGISTRY, 0, "the skills registry is missing, so the scope cannot be read")]
    text, names, problems = read(p), [], []
    registered = section_records(text, REGISTRATIONS)
    if registered is None and type(root) is CommitTree:
        names = re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", section_at_level(text, "Registered Skills") or "", re.M)
    for values, line in registered or []:
        name = values.get("Skill", "")
        if isinstance(name, str) and re.fullmatch(r"[a-z0-9-]+", name):
            names.append(name)
        else:
            problems.append((REGISTRY_RULE, REGISTRY, line, "a skill registration does not name a skill"))
    if not names:
        problems.append((SCOPE_HOME, REGISTRY, 0, "the skills registry names no skill, so the scope cannot be read"))
    return names, problems


def skill_dirs(root):
    """Each registered skill's directory name, and lib, the code their scripts share, where it is there."""
    return registry(root)[0] + (["lib"] if (root / ".ai/skills/lib").is_dir() else [])


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
# the folder of the skills' tests, the one folder of their fixture files, and the section holding a file's fixtures
TESTS = "tests/spec-of-record"
FIXTURES, FIXTURES_SECTION = TESTS + "/fixtures", "Test Fixtures"
OPERATIVE, FIXTURE = "operative", "fixture"  # the two kinds of durable file


def durable_kind(path):
    """-> the kind of durable file a path from the root is: a fixture file where it stands under the tests'
    fixtures folder, whatever it holds, and an operative file anywhere else."""
    return FIXTURE if path == FIXTURES or path.startswith(FIXTURES + "/") else OPERATIVE


def own_files():
    """-> the files whose canon each form is read from: those the skills' shared code stands in, the folder holding
    its lib folder, whatever folder the script is run in and whatever root it is given; for the shared code as a
    commit held it, read from that commit, the commit's own tree. A script standing in a copy of the project's
    files reads the copy's canon."""
    commit, sep, _ = __file__.partition(":.ai/skills/lib/")
    if sep:
        if commit not in own_files.trees:
            own_files.trees[commit] = CommitTree(Path.cwd(), commit)
        return own_files.trees[commit]
    return Path(__file__).resolve().parents[3]


own_files.trees = {}


def canon_texts():
    """-> {path: text, references' links stripped} of each Markdown file of the canon beside the script's own code, the tests'
    files aside, read once, for a check taking its setup from the canon apart from the texts it checks."""
    if not canon_texts.held:
        base = own_files()
        canon = {p for p in canon_files(base) if not p.startswith(TESTS + "/")}
        # Keep the same indexed Markdown order. Only open files retained in the canon.
        files = ((path.relative_to(base).as_posix(), path) for path in md_files(base))
        canon_texts.held.update({name: read(path) for name, path in files if name in canon})
    return canon_texts.held


canon_texts.held = {}


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
# the project's root instructions, and the title of the one section Spec of Record adds to them
ROOT_INSTRUCTIONS, ADDED_SECTION = "AGENTS.md", "Spec of Record"


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
def lines_reached(path, text):
    """-> the 1-based lines of a file the methodology's rules reach: of the project's root instructions, the section Spec
    of Record adds, with the sections beneath it, and none where the file holds no such section; of any other file,
    every line."""
    if path != ROOT_INSTRUCTIONS:
        return range(1, text.count("\n") + 2)
    added = next((heading for lineage, heading in reading.sections(text).items() if lineage[-1:] == (ADDED_SECTION,)), None)
    return range(added.line, added.subtree_ends) if added else range(0)


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
def reached(root, found, at):
    """-> of what the scripts found in the files, each a tuple holding a path at the index given and its line next, those
    standing where the methodology's rules reach."""
    home = root / ROOT_INSTRUCTIONS
    lines = lines_reached(ROOT_INSTRUCTIONS, read(home)) if home.is_file() else range(0)
    return [one for one in found if one[at] != ROOT_INSTRUCTIONS or one[at + 1] in lines]


def canon_files(root):
    """-> each file of the canon by its path from the root, in the paths' order: each file of `canon-specs`, the
    tests' fixture files among them, and the overviews of `specs` above it, as the tree of scopes places them."""
    tree = scope_tree(root)
    return sorted(p for p in tree.walk(tree.paths(SPECS))
                  if CANON_SPECS in tree.scopes_of(p) or tree.scope_naming(p) == SPECS)


def scope_paths(root, kind=OPERATIVE):
    """The places in scope holding durable files of a kind, as the tree of scopes names them. The operative files: the
    paths every scope names but `code`, whose files the stack's code roots give, and `working-files`, no path lying
    under another, the tests' folder among them, whose fixtures folder a caller walking it leaves out by
    `durable_kind`. The fixture files: the fixtures folder alone."""
    if kind == FIXTURE:
        return [FIXTURES]
    tree = scope_tree(root)
    return tree.top_paths([s for s in tree.names if s not in (CODE, WORKING_FILES)])


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes
# the conditions of the table placing a file serving several sub-scopes, and their values, a copy of the names the
# table gives, compared with them as it is read
THE_FILE, READ_FOR, DESIGN_SCOPE = "The file", "Read for", "The design's Scope"
OVERVIEW, TEST_SET_FILE, FIXTURE_FILE, TESTS_FILE = "an overview", "a test set's file", "a fixture file", "another file of the tests"
DESIGNS_CHANGE, A_RUN = "a design's change", "a run"
SERVING_VALUES = {THE_FILE: (OVERVIEW, TEST_SET_FILE, FIXTURE_FILE, TESTS_FILE), READ_FOR: (DESIGNS_CHANGE, A_RUN)}
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# where the sets of tests stand, each a folder of them holding its declaring file, which names its script's files by
# these names; the marker naming the fixture files a test reads
TEST_SETS, TEST_DECLARES, SET_FILE_NAMES, READS_MARKER = TESTS + "/scripts", "conftest.py", ("SCRIPT_FILES", "FORM_FILES"), "reads"
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
# the table of the working files the working-files scope names, by its column
WORKING_FILES_HOME, WORKING_FILES_SECTION, WORKING_FILES_COLUMN = "specs/methodology/working-files/kinds-of-working-file.md", "Kinds of Working File", "File"


def scope_records(text):
    """-> [(scope, parent or None, its Named By items, one to a line)] of the Scopes records a scope home's text holds,
    in their order, or None where it holds no section of them."""
    held = section_records(text, SCOPES_SECTION)
    return None if held is None else [(v.get("Name", ""), v.get("Parent"), v.get("Named By", "")) for v, _ in held]


def named_by(items):
    """-> ([path], [home]) a scope's Named By items name: each path they write in backticks, a directory's ending in a
    slash, and each reference to a section, the home naming the paths it stands for."""
    paths, homes = [], []
    for m in re.finditer(r"`([^`]+)`", items):
        span = m.group(1).strip()
        if " § " in span:
            homes.append(span)
        else:
            paths.append(span)
    return paths, homes


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def scope_tree(root):
    """Reads the Scopes records and the table placing a file that serves several sub-scopes from the canon beside
    the script, and from the project at root its registered skills, its code roots and each test set's
    conftest and its tests' reads markers. Returns a ScopeTree. Every script placing a file in a scope or a
    sub-scope asks this tree, and none holds a scope's path."""
    return ScopeTree(root, canon_scope_home())


def canon_scope_home():
    """-> (its scopes, the serving table, problems) of the tree's home in the canon beside the script, read once."""
    base = own_files()
    if base not in canon_scope_home.held:
        home = base / SCOPE_TREE_HOME
        problems = []
        text = read(home) if home.is_file() else ""
        scopes = scope_records(text) or []
        if not scopes:
            problems.append("the tree's home holds no Scopes records: " + SCOPE_TREE_HOME)
        canon_scope_home.held[base] = (scopes, serving_table(text, problems), problems)
    return canon_scope_home.held[base]


canon_scope_home.held = {}


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def scope_folder(scope):
    """-> the one folder the canon's Scopes records name on a scope, written with its closing slash, read from the tree's
    home beside the script, so a check reading whether a file lies in that folder holds no scope's path; a scope the
    records name no one folder on is a fault of the script's caller."""
    scopes, _, _ = canon_scope_home()
    folders = [p for s, _, items in scopes if s == scope for p in named_by(items)[0] if p.endswith("/")]
    if len(folders) != 1:
        raise ValueError("the Scopes records name no one folder on %s: %s" % (scope, folders))
    return folders[0]


def canon_leaves():
    """-> the leaves of the tree of scopes the canon beside the script names, the sub-scopes, in the records' order."""
    scopes = canon_scope_home()[0]
    parents = {p for _, p, _ in scopes}
    return [s for s, _, _ in scopes if s not in parents]


# @canon-spec specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def run_sub_scopes():
    """-> the sub-scopes an audit of the specs is given: the tree's leaves but `code`, the code audit's, and
    `working-files`, which no audit is given."""
    return [s for s in canon_leaves() if s not in (CODE, WORKING_FILES)]


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
# the script's copy of the working files the table of their home names, a directory's ending in a slash, held to that
# table by the audit's check so a difference is reported for the user to review; the paths every skill writes to
SCRATCH_SPACE = ".ai/tmp/"
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
WORKING_FILE_PATHS = (".ai/plans/", ".ai/follow-ups.md", SCRATCH_SPACE)


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def working_files_table(text):
    """-> the paths the table of working files names in the text of its home, a directory's ending in a slash, or
    None where the home holds no such table."""
    import record_types
    table = record_types.table_holding(section_at_level(text, WORKING_FILES_SECTION) or "", WORKING_FILES_COLUMN)
    return [m.group(1) for row in table[1] if row for m in [re.match(r"`([^`]+)`", row[0])] if m] if table else None


def is_working_file(path):
    """Whether a path from the root is a working file, or a directory of them (WORKING_FILE_PATHS)."""
    path = path.removeprefix("./")
    return any(path == w.rstrip("/") or (w.endswith("/") and path.startswith(w)) for w in WORKING_FILE_PATHS)


def serving_table(text, problems):
    """-> (the Decision Table's fields, rows, conditions, outcome column) placing a file serving several sub-scopes,
    read from the tree's home, or None, each condition or value the script does not work out named in problems."""
    import constructs
    body = section_at_level(text, SCOPES_TITLE) or ""
    for _, name, fields, tables, _ in constructs.declarations(strip_fences(body), sections(body)):
        if name != "Decision Table" or not tables:
            continue
        values = dict((k, v) for _, k, v in fields)
        conditions = [c.strip() for c in values.get("Conditions", "").split(",") if c.strip()]
        header = tables[0]["header"]
        outcome = next((c for c in header if c not in conditions), None)
        problems += ["the table placing a served file names a condition the script does not work out: " + c
                     for c in conditions if c not in (THE_FILE, READ_FOR, DESIGN_SCOPE)]
        given = {}
        for item in values.get("Input Values", "").split("\n"):
            if ":" in item:
                given[item.split(":", 1)[0].strip(" -")] = constructs.quoted_values(item.split(":", 1)[1].strip()) or ()
        problems += ["the table placing a served file gives %s values the script does not hold: %s" % (c, ", ".join(sorted(set(given.get(c, ())) ^ set(v))))
                     for c, v in SERVING_VALUES.items() if set(given.get(c, ())) != set(v)]
        rows = [dict(zip(header, cells)) for _, cells in tables[0]["rows"] if len(cells) == len(header)]
        return values, rows, conditions, outcome
    problems.append("the tree's home holds no table placing a file serving several sub-scopes")
    return None


@functools.lru_cache(maxsize=128)
def exclusion_patterns(entries):
    """Compile project-relative stack entries once for a traversal. A match ends at a path boundary."""
    patterns = []
    for entry in entries:
        parts = entry.rstrip("/").split("/")
        if not entry or "" in parts or any(part in (".", "..") for part in parts):
            continue
        while len(parts) > 1 and parts[-1] == "**":
            parts.pop()  # prune a matched directory before attempting to enumerate its descendants
        expression = ""
        for i, part in enumerate(parts):
            if part == "**":
                if i == len(parts) - 1:
                    expression += ".*"
                else:
                    expression += "(?:[^/]+/)*"
            else:
                expression += re.escape(part).replace(r"\*", "[^/]*")
                if i < len(parts) - 1:
                    expression += "/"
        patterns.append(expression)
    return re.compile("(?:" + "|".join(patterns) + ")(?:/|$)") if patterns else None


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def excluded_path(path, entries):
    """A file and the descendants of an excluded directory have the same status, independent of file access."""
    pattern = exclusion_patterns(tuple(entries))
    return bool(pattern and pattern.match(path))


def files_under(base, root, excluded=(), skip=None):
    """Walk files in a checkout or a preserved tree. Reject an excluded name before inspecting its target."""
    def omitted(name):
        return ".git" in name.split("/") or excluded_path(name, excluded) or (skip and skip(name))

    if isinstance(base, CommitTree):
        for file in base.rglob("*"):
            if not omitted(file.rel) and file.is_file():
                yield file, file.rel
        return

    def unreadable(error):
        raise error

    for folder, folders, files in os.walk(base, onerror=unreadable):
        prefix = Path(folder).relative_to(root)
        folders[:] = sorted(name for name in folders if not omitted((prefix / name).as_posix()))
        for name in sorted(files):
            rel = (prefix / name).as_posix()
            if not omitted(rel):
                yield root / rel, rel


class ScopeTree:
    """The tree of scopes as its home names it, for the project at a root: each scope with its parent, the paths it
    names, and the sub-scopes a file lies in, a served file's by the table placing it. A path is a path from the root,
    a directory's written with or without its closing slash."""

    def __init__(self, root, home):
        self.root = root
        scopes, self.serving, problems = home
        self.problems = list(problems)
        self.names = [s for s, _, _ in scopes]
        self.parent = {s: p for s, p, _ in scopes}
        self.named, self.excluded = {}, {}
        for scope, _, items in scopes:
            paths, homes = named_by(items)
            excluded = []
            for h in homes:
                found = self._home_paths(h)
                if found is None:
                    self.problems.append("the scope %s names %s, a home the script does not read" % (scope, h))
                    continue
                paths += found[0]
                excluded += found[1]
            self.named[scope], self.excluded[scope] = paths, excluded
        self._sets = None

    def _home_paths(self, home):
        """-> ([path], [excluded path]) a home a Named By item names stands for, or None for a home not read here."""
        path = home.split(" § ")[0].strip()
        if path == REGISTRY:
            return [".ai/skills/%s/" % n for n in registry(self.root)[0]], []
        if path.endswith("technical-stack.md"):
            import code_checks
            roots, excluded = code_checks.code_roots(self.root) or ([], [])
            return [r.rstrip("/") + "/" for r in roots], [x.rstrip("/") for x in excluded]
        if path == WORKING_FILES_HOME and home.split(" § ")[-1] == WORKING_FILES_SECTION:
            return list(WORKING_FILE_PATHS), []
        return None

    def children(self, scope):
        return [s for s in self.names if self.parent.get(s) == scope]

    def is_leaf(self, scope):
        return scope in self.parent and not self.children(scope)

    def leaves(self):
        """-> the tree's leaves, the sub-scopes, in the records' order."""
        return [s for s in self.names if self.is_leaf(s)]

    def above(self, scope):
        """-> scope, then each scope above it up to the root."""
        out = []
        while scope is not None and scope not in out:
            out.append(scope)
            scope = self.parent.get(scope)
        return out

    def beneath(self, scope):
        """-> scope and each scope beneath it."""
        return [s for s in self.names if scope in self.above(s)]

    @staticmethod
    def _names_path(named, path):
        path = path.rstrip("/")
        return path == named.rstrip("/") or (named.endswith("/") and path.startswith(named))

    def excluded_from_code(self, path):
        """A stack pattern applies beneath the declared roots alone, including in a whole-project walk."""
        return (any(self._names_path(p, path) for p in self.named.get(CODE, ()))
                and excluded_path(path, self.excluded.get(CODE, ())))

    def scope_naming(self, path):
        """-> the scope whose Named By names path, the one naming it most closely where a directory one scope names holds
        a path another names; None for a file no scope names."""
        best = None
        for scope in self.names:
            if excluded_path(path, self.excluded.get(scope, ())):
                continue
            for named in self.named.get(scope, ()):
                if self._names_path(named, path) and (best is None or len(named.rstrip("/")) > best[0]):
                    best = (len(named.rstrip("/")), scope)
        return best[1] if best else None

    def scopes_of(self, path):
        """The scopes path lies in, nearest first: the scope naming it, then each scope above that one up to
        the root; none where no scope names it, a file outside the scope."""
        scope = self.scope_naming(path)
        return self.above(scope) if scope else []

    def is_working_file(self, path):
        return self.scope_naming(path.removeprefix("./")) == WORKING_FILES

    def paths(self, scope):
        """-> each path a scope and the scopes beneath it name."""
        return [p for s in self.beneath(scope) for p in self.named.get(s, ())]

    def top_paths(self, scopes):
        """-> the paths the scopes given name, none lying under a directory another names, without a closing slash."""
        paths = sorted({p.rstrip("/") for s in scopes for p in self.named.get(s, ())})
        return [p for p in paths if not any(o != p and p.startswith(o + "/") for o in paths)]

    def walk(self, paths):
        """List the declared paths without entering an excluded directory or a cache."""
        out = set()
        for p in {p.rstrip("/") for p in paths}:
            if self.excluded_from_code(p):
                continue
            base = self.root / p
            if base.is_file():
                out.add(p)
            elif base.is_dir():
                out.update(rel for _, rel in files_under(base, self.root, ("**/__pycache__",), self.excluded_from_code))
        return sorted(out)

    def test_sets(self):
        """-> [{folder, files, reads}] for each set of tests standing under the tests' scripts folder at the root: the
        files its conftest names, and the fixture files its tests' reads markers name, read from their text and never
        run."""
        if self._sets is None:
            import ast
            self._sets, folder = [], self.root / TEST_SETS
            for held in sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []:
                declares = held / TEST_DECLARES
                if not declares.is_file():
                    continue
                files, reads = [], set()
                try:
                    for node in ast.parse(declares.read_text(encoding="utf-8")).body:
                        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) in SET_FILE_NAMES:
                            value = ast.literal_eval(node.value)
                            files += [p for p in value if isinstance(p, str)] if isinstance(value, (tuple, list)) else []
                except (SyntaxError, ValueError):
                    pass
                for test in held.rglob("test_*.py"):
                    try:
                        reads |= {FIXTURES + "/" + f for f in reads_markers(test.read_text(encoding="utf-8"))}
                    except (SyntaxError, ValueError, UnicodeDecodeError):
                        continue
                self._sets.append({"folder": held.relative_to(self.root).as_posix(), "files": files, "reads": reads})
        return self._sets

    def set_sub_scopes(self, one):
        """-> the sub-scopes holding a file a test set's conftest names, each placed by the leaf naming it, or for a run
        where a scope above the leaves names it; a file of the tests it names adding none."""
        out = []
        for p in one["files"]:
            scope = self.scope_naming(p)
            found = [scope] if scope and self.is_leaf(scope) else [] if scope is None or CANON_SPECS in self.above(scope) \
                else self.sub_scopes_of(p)
            out += [s for s in found if s not in out]
        return out

    def tests_sub_scopes(self):
        """-> the sub-scopes any set of tests lies in, those the tests' files and their fixture files lie in for a run."""
        return self._ordered([s for one in self.test_sets() for s in self.set_sub_scopes(one)])

    def _ordered(self, found):
        return [s for s in self.leaves() if s in found]

    def serving_kind(self, path):
        """-> the kind of file a file a scope above the leaves names is, for the table placing it."""
        if CANON_SPECS not in self.scopes_of(path):
            return OVERVIEW
        path = path.rstrip("/")
        if any(path.startswith(one["folder"] + "/") for one in self.test_sets()):
            return TEST_SET_FILE
        if durable_kind(path) == FIXTURE and any(path in one["reads"] for one in self.test_sets()):
            return FIXTURE_FILE
        return TESTS_FILE

    def served(self, path, design_scope=None):
        """-> the sub-scopes the table places a file a scope above the leaves names in, for a design's change where
        design_scope is given and for a run where it is None."""
        if self.serving is None:
            return []
        import constructs
        values, rows, conditions, outcome = self.serving
        kind = self.serving_kind(path)
        given = {THE_FILE: kind, READ_FOR: A_RUN if design_scope is None else DESIGNS_CHANGE, DESIGN_SCOPE: design_scope}
        try:
            cell = constructs.evaluate(values, rows, conditions, [outcome], {c: given.get(c) for c in conditions},
                                      absent=frozenset(c for c in conditions if given.get(c) is None))[outcome]
        except (constructs.Undecided, constructs.Overlapping, KeyError):
            self.problems.append("the table placing a served file decides no one outcome for %s, %s" % (kind, given[READ_FOR]))
            return []
        spans = re.findall(r"`([^`]+)`", cell)
        if spans and all(s in self.parent for s in spans) and not re.sub(r"`[^`]+`|,|\band\b|\s", "", cell):
            return self._ordered(spans)
        sets = self.test_sets()
        if "conftest.py" in spans:
            found = [s for one in sets if path.startswith(one["folder"] + "/") for s in self.set_sub_scopes(one)]
        elif "read it" in cell:
            found = [s for one in sets if path in one["reads"] for s in self.set_sub_scopes(one)]
        elif "any set" in cell:
            found = [s for one in sets for s in self.set_sub_scopes(one)]
        else:
            self.problems.append("the table placing a served file gives an outcome the script does not read: " + cell)
            return []
        return self._ordered(found)

    def sub_scopes_of(self, path, design_scope=None):
        """The sub-scopes path lies in: the leaf it lies in where a leaf names it, `other` for a design's
        change of a file no scope names, and otherwise the sub-scopes the serving table gives it, for a design's
        change where design_scope is given and for a run where it is None; a test set's file and a fixture file by
        the test sets' conftest names and their tests' reads markers."""
        scope = self.scope_naming(path)
        if scope is None:
            return [] if design_scope is None else [OTHER]
        if self.is_leaf(scope):
            return [scope]
        return self.served(path, design_scope)

    def read_by(self, path):
        """-> the scopes whose readers read path: a fixture file's readers name the fixture files alone; any other file's
        name a scope it lies in, or a scope a sub-scope the serving table places it in for a run lies in."""
        if durable_kind(path.rstrip("/")) == FIXTURE:
            return {FIXTURE_FILES}
        out = set(self.scopes_of(path))
        scope = self.scope_naming(path)
        if scope and not self.is_leaf(scope):
            for s in self.served(path):
                out.update(self.above(s))
        return out


def reads_markers(text):
    """-> the fixture files a file of tests' reads markers name, each the marker's first argument, a string written
    out or a name the file binds to one at its top level, read from its text and never run."""
    import ast
    tree = ast.parse(text)
    bound = {t.id: n.value.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets
             if isinstance(t, ast.Name) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)}
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == READS_MARKER and node.args:
            first = node.args[0]
            value = first.value if isinstance(first, ast.Constant) else bound.get(first.id) if isinstance(first, ast.Name) else None
            if isinstance(value, str):
                out.add(value)
    return out


# @canon-spec specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def navigation_index(path):
    """Identify a directory or fixture index by its project-relative path."""
    return (path.startswith("specs/") and path.endswith("/index.md")) or path == FIXTURES + "/" + FIXTURES_INDEX


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def index_entries(text):
    """Return the listed names and structural problems, without interpreting the descriptions."""
    import record_types
    tables = [table for group in record_types.basic_tables(text).values() for table in group]
    names, problems = set(), []
    if len(tables) != 1 or tables[0]["header"] != ["File", "Description"]:
        problems.append("expected one index table with File and Description columns")
    for table in tables:
        for line, cells in table["rows"]:
            name = re.fullmatch(r"`([^`]+)`", cells[0]) if cells else None
            if not name:
                problems.append(f"line {line} has no file or directory name in code spans")
                continue
            if name[1] in names:
                problems.append(f"line {line} repeats the entry for {name[1]}")
            names.add(name[1])
            if len(cells) != 2 or not cells[1]:
                problems.append(f"line {line} needs a name and one nonempty description cell")
    return names, problems


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
# @canon-spec specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def indexed(root, folder="specs"):
    """The files the index tables name, walked from `folder`'s index down -> [path]: each index, then each file
    its rows name in their order, a row naming a subdirectory, its name ending `/`, walked in turn. A row naming what is
    not there is the index check's to report, which alone walks the filesystem."""
    idx = root / folder / "index.md"
    if not idx.is_file():
        return []
    out = [idx]
    for name in re.findall(r'^\|\s*`([^`]+)`', read(idx), re.M):
        if name.endswith("/"):
            out += indexed(root, f"{folder}/{name.rstrip('/')}")
        elif (root / folder / name).is_file():
            out.append(root / folder / name)
    return out


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
# the worked examples, which keep a tree of their own
EXAMPLES = "specs/methodology/examples/"


def methodology_files(root):
    """The methodology's own files, as the index walk finds them: each file under specs/methodology/ its index tables
    name, a document laid out as a folder's files among them, its worked examples and each index aside -> [path]."""
    return [p for p in indexed(root, "specs/methodology")
            if p.name != "index.md" and not p.relative_to(root).as_posix().startswith(EXAMPLES)]


def md_files(root, kind=OPERATIVE):
    """The Markdown files in scope of a kind of durable file: of the operative files, the specifications' as the index
    walk finds them and every other scope path's, no fixture file among them; of the fixture files, each Markdown file of
    the fixtures folder."""
    out = []
    for s in scope_paths(root, kind):
        p = root / s
        if s == "specs":
            out += indexed(root, "specs")
        elif p.is_file() and p.suffix == ".md":
            out.append(p)
        elif p.is_dir():
            out += [f for f in p.rglob("*.md") if durable_kind(f.relative_to(root).as_posix()) == kind]
    return sorted(set(out))


def spec_texts(root):
    """-> {path from the root: text, references' links stripped} for every Markdown file in scope."""
    root = root if isinstance(root, CommitTree) else Path(root)
    return {f.relative_to(root).as_posix(): read(f) for f in md_files(root)}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# the form of a fixture file: its one field opening the fixtures, each fixture's three fields in their order, and the
# name of the index of the fixtures' folder
FIXTURE_RECORDS, FIXTURE_FIELDS, FIXTURES_INDEX = "**Records:**", ("Fixture", "Holds", "Snippet"), "index.md"
FIXTURE_INDENT = 6  # the spaces a fixture's fenced block stands in from, as a record's block field stands
FIXTURE_KEY = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
def fixtures_of(text):
    """-> ([{key, holds, language, snippet, line, body_lines}], [(1-based line, problem)]) for a fixture file's text: each fixture
    it holds, its snippet as the tests read it, the fenced block's own indent taken off and each line ending in a line
    feed, and each line that is no part of a fixture in its form. body_lines is the zero-based, half-open range of
    the snippet body in the supplied text, excluding its fences."""
    lines = text.replace("\r\n", "\n").split("\n")
    found, problems, n = [], [], 0
    while n < len(lines) and not lines[n].strip():
        n += 1
    if n == len(lines) or lines[n] != "## " + FIXTURES_SECTION:
        return [], [(n + 1 if n < len(lines) else 1, "expected ## Test Fixtures at the start of the file")]
    heading = n
    n += 1
    while n < len(lines) and not lines[n].strip():
        n += 1
    if n == len(lines) or lines[n] != FIXTURE_RECORDS:
        return [], [(n + 1 if n < len(lines) else heading + 1, "expected **Records:** after ## Test Fixtures")]
    n += 1
    opening = re.compile(r"  - \*\*%s:\*\* (.+?) \\$" % FIXTURE_FIELDS[0])
    while n < len(lines):
        if not lines[n].strip():
            n += 1
            continue
        at, start = n + 1, opening.match(lines[n])
        if not start:
            problems.append((at, "text that is no part of a fixture: %s" % lines[n].strip()[:80]))
            n += 1
            continue
        key = start.group(1).strip()
        if not FIXTURE_KEY.fullmatch(key):
            problems.append((at, "the fixture's key, %s, is not lower-case words joined by hyphens" % key))
        if key in [f["key"] for f in found]:
            problems.append((at, "the key %s is held by an earlier fixture of the file" % key))
        holds = re.match(r"    \*\*%s:\*\* (.+?) \\$" % FIXTURE_FIELDS[1], lines[n + 1]) if n + 1 < len(lines) else None
        named = n + 2 < len(lines) and lines[n + 2].rstrip() == "    **%s:**" % FIXTURE_FIELDS[2]
        m = n + 3
        while m < len(lines) and not lines[m].strip():
            m += 1
        fence = re.match(r" {%d}(`{3,}|~{3,})(\S*)\s*$" % FIXTURE_INDENT, lines[m]) if m < len(lines) else None
        if not holds or not named or not fence:
            fault = n + 1 if not holds else n + 2 if not named else m
            location = min(fault + 1, len(lines))
            problems.append((location, "the fixture %s lacks %s" % (key, "its Holds, what the snippet holds" if not holds else
                                                             "its Snippet" if not named else "a fenced block holding its snippet")))
            n += 1
            continue
        if not fence.group(2):
            problems.append((m + 1, "the fenced block of the fixture %s names no language" % key))
        # Import here because the record reader uses this module's section reader.
        import record_types
        errors = []
        # A sibling cannot be part of the payload. Bound the search for a close at its key.
        limit = next((i for i in range(m + 1, len(lines)) if opening.fullmatch(lines[i])), len(lines))
        item, following = record_types.read_item(lines, n, limit, errors)
        fields = item["fields"] or []
        blocks = fields[2]["blocks"] or [] if len(fields) >= 3 else []
        if not blocks or blocks[0]["line"] != m:
            problems.append((m + 1, "expected a snippet block for %s" % key))
            n += 1
            continue
        block = blocks[0]
        if not block["closed"]:
            problems.append((m + 1, "the fenced block of the fixture %s is never closed" % key))
            n = limit
            continue
        end = block["lines"][-1]
        if not lines[end].startswith(" " * FIXTURE_INDENT + fence.group(1)):
            problems.append((end + 1, "the fixture %s needs a longer outer fence around its snippet" % key))
            break
        after = next((i for i in range(end + 1, len(lines)) if lines[i].strip()), None)
        if after is not None and lines[after].startswith(" " * FIXTURE_INDENT):
            problems.append((end + 1, "the fixture %s needs a longer outer fence around its snippet" % key))
            break
        if errors or len(blocks) != 1 or [f["key"] for f in fields] != list(FIXTURE_FIELDS):
            line = errors[0][1] + 1 if errors else at
            problems.append((line, "expected one complete fixture record for %s" % key))
            n = end + 1
            continue
        extra = next((i for i in range(end + 1, following) if lines[i].strip()), None)
        if extra is not None:
            problems.append((extra + 1, "text after the snippet of %s" % key))
            n = following
            continue
        body = lines[m + 1:end]
        shallow = [m + 2 + i for i, l in enumerate(body) if l.strip() and not l.startswith(" " * FIXTURE_INDENT)]
        if shallow:
            problems.append((shallow[0], "a line of the fixture %s's snippet stands outside its fenced block's indent" % key))
        found.append({"key": key, "holds": holds.group(1).strip(), "language": fence.group(2), "line": at,
                      "body_lines": (m + 1, end), "snippet": "".join(l[FIXTURE_INDENT:] + "\n" for l in body)})
        n = end + 1
    if not found and not problems:
        problems.append((heading + 1, "the Test Fixtures section has no records"))
    return found, problems


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
def fixture_spans(text):
    """Map reference keys to inclusive source lines only when the entire collection is sound."""
    records, problems = fixtures_of(text)
    if problems:
        return {}
    return {"Fixture: " + r["key"]: (r["line"], r["body_lines"][1] + 1) for r in records}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Where a Test Run Writes
# where a run of the tests writes, among the working files, the report it leaves there, and the name a run
# started by another is told its own folder under
TEST_RUN, TEST_REPORT, TEST_RUN_NAMED = ".ai/tmp/tests", "report.xml", "SPEC_OF_RECORD_TEST_RUN"
# the process that started a run, and when it started, handed to the run it starts
TEST_RUN_STARTER = "SPEC_OF_RECORD_TEST_RUN_STARTER"
# the variable a run of the tests names to each process it starts the threads the search's model works on
MODEL_THREADS_NAMED = "SPEC_OF_RECORD_MODEL_THREADS"
# the priority a run of the tests takes, below that of a person's own work, by each system's own name for it
BELOW_NORMAL_PRIORITY, NICER_BY = 0x00004000, 10


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def machine():
    """-> (the machine's memory, in bytes, and its processors), read as a run starts: the physical memory by
    GlobalMemoryStatusEx on Windows and by os.sysconf elsewhere, and the processors by os.cpu_count."""
    import os
    processors = os.cpu_count() or 2
    if os.name == "nt":
        import ctypes

        class Status(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32)] + [
                (n, ctypes.c_uint64) for n in ("ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
                                               "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual")]
        status = Status()
        status.dwLength = ctypes.sizeof(Status)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
        return status.ullTotalPhys, processors
    return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES"), processors


def yield_the_machine():
    """Puts the process it is called in below the priority of a person's own work, so the system gives the machine to
    what the person is using first. Each process this one starts takes the same priority from it. -> whether the
    process now stands below ordinary priority."""
    import os
    if os.name == "nt":
        import ctypes
        kernel = ctypes.windll.kernel32
        kernel.GetCurrentProcess.restype = ctypes.c_void_p
        kernel.SetPriorityClass.argtypes = (ctypes.c_void_p, ctypes.c_uint32)
        kernel.GetPriorityClass.argtypes = (ctypes.c_void_p,)
        kernel.GetPriorityClass.restype = ctypes.c_uint32
        here = kernel.GetCurrentProcess()
        # an idle or a below-normal process is left as it stands, and a child of one starts as its parent stands
        if kernel.GetPriorityClass(here) not in (BELOW_NORMAL_PRIORITY, 0x00000040):
            kernel.SetPriorityClass(here, BELOW_NORMAL_PRIORITY)
        return kernel.GetPriorityClass(here) in (BELOW_NORMAL_PRIORITY, 0x00000040)
    if os.getpriority(os.PRIO_PROCESS, 0) < NICER_BY:
        os.nice(NICER_BY - os.getpriority(os.PRIO_PROCESS, 0))
    return os.getpriority(os.PRIO_PROCESS, 0) >= NICER_BY


def clear_run(folder, keep=()):
    """The one clean-up of a run of the tests: removes everything a folder holds but the names kept, files git
    left read-only among it, and leaves the folder standing. It runs before and after a test, over the test's own
    folder, and before and after a run, over the run's, where the run's report is kept."""
    import os
    import shutil
    import stat

    def writable(function, path, _):
        try:
            os.chmod(path, stat.S_IWRITE)
            function(path)
        except OSError:
            pass
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for held in folder.iterdir():
        if held.name in keep:
            continue
        if held.is_dir() and not held.is_symlink():
            shutil.rmtree(held, onerror=writable)
        else:
            try:
                held.unlink()
            except OSError:
                writable(os.unlink, str(held), None)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
# the file in a run's folder whose lock, the system's, is the run's turn there: freed as the run's process ends,
# however it ends, and kept by every clean-up
TEST_RUN_TURN = "turn.lock"


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def take_run_turn(folder, named=False, say=print, starter=None, keep=(), project=None, clean=True):
    """Take a turn over a run's folder for as long as the run writes there -> the turn, freed by `free` or as the
    run's process ends, or None for a run whose starter has ended.

    The one run of a project at a time holds the turn of the project's shared folder of runs, that of the root
    `project`, or of `folder` where no project is given. Where another run holds it, this one says so and waits for it
    to end. It then waits for each run an earlier run started that still writes: one marking a folder within the shared
    one, or, for a project's own shared folder, one marking a `tests` folder within the scratch space of a skill. Its
    starter's ending ended none of these. Where `clean` is true it ends each serving process an earlier run left within
    `folder` and clears `folder`, keeping the turn's file, the report, the folder of evidence and each name in `keep`.

    A run another run starts, `named`, marks `folder`, the one its starter names it, with a turn the project's next run
    waits on. It waits on nothing and clears nothing. Given its `starter`, the "pid started" its starter handed it, it
    marks the folder only while its starter still runs, so the project's next run either waits for the mark or cleared
    the folder before it. Where the starter has ended before the mark is taken, nothing is written. Where it ended as
    the mark was taken, the mark is freed, and its file alone is left, which the next clean-up removes."""
    import search
    folder = Path(folder)
    shared = Path(project) / TEST_RUN if project is not None else folder
    turn = search.FileLock((folder if named else shared) / TEST_RUN_TURN)
    if named:
        pid, _, started = (starter or "").partition(" ")
        starter_runs = lambda: not starter or search.process_started(int(pid)) == started
        if not starter_runs():
            return None
        # a mark held here is a late run's whose starter ended, which frees it at once
        folder.mkdir(parents=True, exist_ok=True)
        turn.take()
        if not starter_runs():
            turn.free()
            return None
        return turn
    if not turn.take(wait=False):
        say("another run of this project's tests is going on; waiting for it to end")
        turn.take()
    # A stopped coordinator may leave a live child in a different design.
    marks = set(shared.glob("*/**/" + TEST_RUN_TURN))
    if shared.name == "tests" and shared.parent.name == "tmp":
        marks.update(shared.parent.glob("*/*/tests/**/" + TEST_RUN_TURN))
    for left in sorted(marks - {shared / TEST_RUN_TURN}):
        started = search.FileLock(left)
        if not started.take(wait=False):
            say("a run an earlier run of this project's tests started is still going on; waiting for it to end")
            started.take()
        started.free()
    if clean:
        folder.mkdir(parents=True, exist_ok=True)
        search.end_serving_within(folder)
        clear_run(folder, keep=(TEST_RUN_TURN, TEST_REPORT, "evidence", *keep))
    return turn


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
# the comment sign is written by its code, so the line reads as no annotation itself
ANNOTATION = re.compile(r"\s*\x23\s*@canon-spec\s+(.+?)\s*$")
CHECK_NAMED = re.compile(r"\[Name: ([^\]]+)\]\s*$")


def test_annotations(text):
    """Map each function's Python qualified name to the canon annotations immediately above it."""
    import ast
    lines = text.splitlines()
    out = {}

    def collect(node, prefix):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            name = prefix + node.name
            at = min([node.lineno] + [d.lineno for d in node.decorator_list]) - 2
            cited = []
            while at >= 0 and lines[at].lstrip().startswith("#"):
                named = ANNOTATION.match(lines[at])
                if named:
                    cited.append(named.group(1))
                at -= 1
            if cited:
                out[name] = list(reversed(cited))
            prefix = name + ".<locals>."
        elif isinstance(node, ast.ClassDef):
            prefix += node.name + "."
        for child in ast.iter_child_nodes(node):
            collect(child, prefix)

    collect(ast.parse(text), "")
    return out


def check_named(citation):
    """-> the place a citation names for a check: the Name of the check's record it names, a record kept by its Name
    alone, or the section it cites, the one its table entry enforces for a check without a record."""
    named = CHECK_NAMED.search(citation)
    return named.group(1).strip() if named else citation.strip()
