"""Fixtures for spec text."""

import modeling
import source_text
from pathlib import Path
from . import _scope_paths as spec_scope_paths
from . import _scope_tree as spec_scope_tree
import re


# @canon-spec: specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
# the worked examples, which keep a tree of their own
EXAMPLES = "specs/methodology/examples/"


def methodology_files(root):
    """The methodology's own files, as the index walk finds them: each file under specs/methodology/ its index tables
    name, a document laid out as a folder's files among them, its worked examples and each index aside -> [path]."""
    return [p for p in spec_scope_tree.indexed(root, "specs/methodology")
            if p.name != "index.md" and not p.relative_to(root).as_posix().startswith(EXAMPLES)]


def md_files(root, kind=source_text.OPERATIVE):
    """The Markdown files in scope of a kind of durable file: of the operative files, the specifications' as the index
    walk finds them and every other scope path's, no fixture file among them; of the fixture files, each Markdown file of
    the fixtures folder."""
    out = []
    for s in spec_scope_paths.scope_paths(root, kind):
        p = root / s
        if s == "specs":
            out += spec_scope_tree.indexed(root, "specs")
        elif p.is_file() and p.suffix == ".md":
            out.append(p)
        elif p.is_dir():
            out += [f for f in p.rglob("*.md") if source_text.durable_kind(f.relative_to(root).as_posix()) == kind]
    return sorted(set(out))


def spec_texts(root):
    """-> {path from the root: text, references' links stripped} for every Markdown file in scope."""
    root = root if isinstance(root, source_text.CommitTree) else Path(root)
    return {f.relative_to(root).as_posix(): source_text.read(f) for f in md_files(root)}

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
# the form of a fixture file: its one field opening the fixtures, each fixture's three fields in their order, and the
# name of the index of the fixtures' folder
FIXTURE_RECORDS, FIXTURE_FIELDS, FIXTURES_INDEX = "**Records:**", ("Fixture", "Holds", "Snippet"), "index.md"
FIXTURE_INDENT = 6  # the spaces a fixture's fenced block stands in from, as a record's block field stands
FIXTURE_KEY = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture
def fixtures_of(text):
    """-> ([{key, holds, language, snippet, line, body_lines}], [(1-based line, problem)]) for a fixture file's text: each fixture
    it holds, its snippet as the tests read it, the fenced block's own indent taken off and each line ending in a line
    feed, and each line that is no part of a fixture in its form. body_lines is the zero-based, half-open range of
    the snippet body in the supplied text, excluding its fences."""
    lines = text.replace("\r\n", "\n").split("\n")
    found, problems, n = [], [], 0
    while n < len(lines) and not lines[n].strip():
        n += 1
    if n == len(lines) or lines[n] != "## " + source_text.FIXTURES_SECTION:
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
        errors = []
        # A sibling cannot be part of the payload. Bound the search for a close at its key.
        limit = next((i for i in range(m + 1, len(lines)) if opening.fullmatch(lines[i])), len(lines))
        item, following = modeling.read_item(lines, n, limit, errors)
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


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture
def fixture_spans(text):
    """Map reference keys to inclusive source lines only when the entire collection is sound."""
    records, problems = fixtures_of(text)
    if problems:
        return {}
    return {"Fixture: " + r["key"]: (r["line"], r["body_lines"][1] + 1) for r in records}

# the variable a run of the tests names to each process it starts the threads the search's model works on
MODEL_THREADS_NAMED = "SPEC_OF_RECORD_MODEL_THREADS"

# the priority a run of the tests takes, below that of a person's own work, by each system's own name for it
BELOW_NORMAL_PRIORITY, NICER_BY = 0x00004000, 10


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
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
