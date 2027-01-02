"""Scope for spec text."""

import reading
import modeling
import source_text
from pathlib import Path
from . import _registry as spec_registry
import functools
import os
import re


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File
def reached(root, found, at):
    """-> of what the scripts found in the files, each a tuple holding a path at the index given and its line next, those
    standing where the methodology's rules reach."""
    home = root / source_text.ROOT_INSTRUCTIONS
    lines = source_text.lines_reached(source_text.ROOT_INSTRUCTIONS, source_text.read(home)) if home.is_file() else range(0)
    return [one for one in found if one[at] != source_text.ROOT_INSTRUCTIONS or one[at + 1] in lines]

# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § A File Serving Several Sub-scopes
# the conditions of the table placing a file serving several sub-scopes, and their values, a copy of the names the
# table gives, compared with them as it is read
THE_FILE, READ_FOR, DESIGN_SCOPE = "The file", "Read for", "The design's Scope"
OVERVIEW, TEST_SET_FILE, FIXTURE_FILE, TESTS_FILE = "an overview", "a test set's file", "a fixture file", "another file of the tests"
DESIGNS_CHANGE, A_RUN = "a design's change", "a run"
SERVING_VALUES = {THE_FILE: (OVERVIEW, TEST_SET_FILE, FIXTURE_FILE, TESTS_FILE), READ_FOR: (DESIGNS_CHANGE, A_RUN)}

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests
# where the sets of tests stand, each a folder of them holding its declaring file, which names its script's files by
# these names; the marker naming the fixture files a test reads
TEST_SETS, TEST_DECLARES, SET_FILE_NAMES, READS_MARKER = source_text.TESTS + "/scripts", "conftest.py", ("SCRIPT_FILES", "FORM_FILES"), "reads"

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
# the table of the working files the working-files scope names, by its column
WORKING_FILES_HOME, WORKING_FILES_SECTION, WORKING_FILES_COLUMN = "specs/methodology/working-files/kinds-of-working-file.md", "Kinds of Working File", "File"


def scope_records(text):
    """-> [(scope, parent or None, its Named By items, one to a line)] of the Scopes records a scope home's text holds,
    in their order, or None where it holds no section of them."""
    held = spec_registry.section_records(text, source_text.SCOPES_SECTION)
    return None if held is None else [(v.get("Name", ""), v.get("Parent"), v.get("Named By", "")) for v, _ in held]


def named_by(items):
    """-> ([path], [home]) a scope's Named By items name: each path they write in backticks, a directory's ending in a
    slash, and each reference to a section, the home naming the paths it stands for."""
    paths, homes = [], []
    for m in re.finditer(r"`([^`]+)`", items):
        span = m.group(1).strip()
        if reading.nested(span):
            homes.append(span)
        else:
            paths.append(span)
    return paths, homes


def canon_scope_home():
    """-> (its scopes, the serving table, problems) of the tree's home in the canon beside the script, read once."""
    base = source_text.own_files()
    if base not in canon_scope_home.held:
        home = base / source_text.SCOPE_TREE_HOME
        problems = []
        text = source_text.read(home) if home.is_file() else ""
        scopes = scope_records(text) or []
        if not scopes:
            problems.append("the tree's home holds no Scopes records: " + source_text.SCOPE_TREE_HOME)
        canon_scope_home.held[base] = (scopes, serving_table(text, problems), problems)
    return canon_scope_home.held[base]
canon_scope_home.held = {}


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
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


# @canon-spec: specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews
def run_sub_scopes():
    """-> the sub-scopes an audit of the specs is given: the tree's leaves but `code`, the code audit's, and
    `working-files`, which no audit is given."""
    return [s for s in canon_leaves() if s not in (source_text.CODE, source_text.WORKING_FILES)]

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
# the script's copy of the working files the table of their home names, a directory's ending in a slash, held to that
# table by the audit's check so a difference is reported for the user to review; the paths every skill writes to
SCRATCH_SPACE = ".ai/tmp/"

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
WORKING_FILE_PATHS = (".ai/plans/", ".ai/follow-ups.md", SCRATCH_SPACE)


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def working_files_table(text):
    """-> the paths the table of working files names in the text of its home, a directory's ending in a slash, or
    None where the home holds no such table."""
    table = modeling.table_holding(source_text.section_at_level(text, WORKING_FILES_SECTION) or "", WORKING_FILES_COLUMN)
    return [m.group(1) for row in table[1] if row for m in [re.match(r"`([^`]+)`", row[0])] if m] if table else None


def is_working_file(path):
    """Whether a path from the root is a working file, or a directory of them (WORKING_FILE_PATHS)."""
    path = path.removeprefix("./")
    return any(path == w.rstrip("/") or (w.endswith("/") and path.startswith(w)) for w in WORKING_FILE_PATHS)


def serving_table(text, problems):
    """-> (the Decision Table's fields, rows, conditions, outcome column) placing a file serving several sub-scopes,
    read from the tree's home, or None, each condition or value the script does not work out named in problems."""
    body = source_text.section_at_level(text, source_text.SCOPES_TITLE) or ""
    for _, name, fields, tables, _ in modeling.declarations(source_text.strip_fences(body), source_text.sections(body)):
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
                given[item.split(":", 1)[0].strip(" -")] = modeling.quoted_values(item.split(":", 1)[1].strip()) or ()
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


# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def excluded_path(path, entries):
    """A file and the descendants of an excluded directory have the same status, independent of file access."""
    pattern = exclusion_patterns(tuple(entries))
    return bool(pattern and pattern.match(path))


def files_under(base, root, excluded=(), skip=None):
    """Walk files in a checkout or a preserved tree. Reject an excluded name before inspecting its target."""
    def omitted(name):
        return ".git" in name.split("/") or excluded_path(name, excluded) or (skip and skip(name))

    if isinstance(base, source_text.CommitTree):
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
