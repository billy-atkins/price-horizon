"""The search's set of tests: which files are the search's, and what the set's tests share.

A test calls a unit of the search, or of the one reading it reads a file by, over a project of fixtures it writes
within its own folder (`project`), each fixture at the path the test gives it: the project's glossary and its registry
of skills among them where a test needs them, since the search reads those of the project it searches and no form of
the canon. A search a test opens is closed as the test ends (`opened`). What the tests of one file share is built once
by that file's own fixture, in the file's folder within the run's folder (`shared`). A test of an action calls `main`,
the unit the entry script runs, with the project's root; a few tests run the entry script as a process to hold its
wiring (`run_entry`). The search writes in the scratch space it is given, or the one under the project it searches,
and so always within the run's folder, and reads the model's files from where it installs them once on a machine,
which are no run's output. A test file takes these names by `from search_set import ...`, the name this file is
registered under as the runner reads it.
"""
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

# The files of the script these tests are of, the search: its code, and each file of the canon it reads a form from
# as it runs. A path ending in a slash names each file beneath it.
SCRIPT_FILES = (
    ".ai/skills/lib/spec-of-record/search/",
    ".ai/skills/lib/spec-of-record/search_targets.py",
    ".ai/skills/lib/spec-of-record/process_info.py",
    ".ai/skills/lib/spec-of-record/construct_rules/",
    ".ai/skills/lib/spec-of-record/design_evidence/",
    ".ai/skills/lib/spec-of-record/feel/",
    ".ai/skills/lib/spec-of-record/follow_up_items/",
    ".ai/skills/lib/spec-of-record/modeling/",
    ".ai/skills/lib/spec-of-record/project_files/",
    ".ai/skills/lib/spec-of-record/project_scope/",
    ".ai/skills/lib/spec-of-record/record_checks/",
    ".ai/skills/lib/spec-of-record/source_text/",
    ".ai/skills/lib/spec-of-record/spec_rules/",

    ".ai/skills/lib/spec-of-record/library_inputs.py",
    ".ai/skills/lib/spec-of-record/design_documents/",
    ".ai/skills/lib/spec-of-record/reading.py",
    ".ai/skills/lib/spec-of-record/spec_text/",
    ".ai/skills/lib/spec-of-record/citation_links.py",
    ".ai/skills/lib/spec-of-record/reference_text.py",
    ".ai/skills/lib/spec-of-record/code_checks/",
    ".ai/skills/lib/spec-of-record/constructs/",
    ".ai/skills/lib/spec-of-record/expressions/",
    ".ai/skills/lib/spec-of-record/external_references.py",
    ".ai/skills/lib/spec-of-record/runtime.py",
    ".ai/skills/lib/spec-of-record/languages/",
    ".ai/skills/lib/spec-of-record/record_types/",
    ".ai/skills/search-spec-of-record-scope/scripts/",
)
FORM_FILES = ("specs/methodology/external-references.md",
              "specs/methodology/modeling-constructs.md",
              "specs/methodology/scope/what-spec-of-record-governs.md")
ACTIONS_IN = ".ai/skills/lib/spec-of-record/search/_commands.py"

PROJECT_FILES = Path(__file__).resolve().parents[4]
LIB = PROJECT_FILES / ".ai" / "skills" / "lib" / "spec-of-record"
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))
import reading  # noqa: E402
import search._snapshot as search_snapshot
import search  # noqa: E402
import spec_text  # noqa: E402
import process_info
import search._transport as search_transport
import code_checks
import languages

ENTRY = PROJECT_FILES / ".ai" / "skills" / search.SKILL / "scripts" / (search.SKILL + ".py")
SKILL_FOLDER = ".ai/skills/" + search.SKILL

# where each fixture of a project stands in it: the corpus of forms, the small project about a heron, and the
# invented library, whose files refer to each other by these paths
CORPUS = {"forms-spec": "specs/forms.md", "target-spec": "specs/target.md", "promise-product-file": "product/promise.md",
          "ledger-glossary": "specs/methodology/glossary/glossary.md", "ledger-python": "code/sample.py", "ledger-typescript": "code/sample.ts",
          "ledger-csharp": "code/sample.cs", "ledger-table-sql": "code/schema.sql", "ledger-settings-yaml": "code/settings.yaml"}
HERON = {"heron-spec": "specs/target.md", "stack-naming-one-code-root": code_checks.STACK, "heron-function": "code/sample.py",
         "egret-function": "src/other.py", "design-citing-the-heron": ".ai/plans/design-specs/a-design.md",
         "plan-citing-the-heron": ".ai/plans/other-plan.md", "follow-ups-naming-a-heron": ".ai/follow-ups.md"}
LIBRARY = {"library-" + name: "specs/library/%s.md" % name
           for name in ("membership", "loans", "overdue", "holds", "catalogue", "donations", "opening", "volunteers", "rooms", "events")}
# the `reads` marker of each of those projects
READS_CORPUS = [pytest.mark.reads("search-corpus-specs.md", "forms-spec", "target-spec", "promise-product-file", "ledger-glossary"),
                pytest.mark.reads("search-corpus-code.md", "ledger-python", "ledger-typescript", "ledger-csharp", "ledger-table-sql", "ledger-settings-yaml")]
READS_HERON = [pytest.mark.reads("search-heron-project.md", *HERON)]
READS_LIBRARY = [pytest.mark.reads("search-library-lending.md", *list(LIBRARY)[:5]), pytest.mark.reads("search-library-premises.md", *list(LIBRARY)[5:])]


def project(root, fixtures, placed):
    """-> the root of a project of fixtures written at `root`, each fixture at its path, `placed` mapping a fixture's
    key to the path it stands at."""
    root = Path(root)
    for key, path in placed.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(fixtures[key], encoding="utf-8", newline="\n")
    return root


def result_file(folder, text):
    """-> the path of a result's text, a fixture, written in a folder under the key its Result field holds."""
    path = Path(folder) / (re.search(r"^  - \*\*Result:\*\* (\S+) \\$", text, re.M).group(1) + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def every_file(root):
    """-> each file under a project's root, by its path from the root, for a search told to cover them all."""
    return sorted(p.relative_to(root).as_posix() for p in Path(root).rglob("*") if p.is_file())


def lines_of(places):
    """-> {(path, first line)} of a result's places."""
    return {(place.path, place.first) for place in places}


def paths_of(result):
    return sorted({p.path for p in result.places})


def line_holding(text, words):
    """-> the number of the first line of a text holding the words."""
    return next(n for n, line in enumerate(text.split("\n"), 1) if words in line)


def printed_places(printed):
    """-> any place a run printed, each on a line of its own: a run prints none, its places being in the file it
    wrote."""
    return [line.strip() for line in printed.split("\n") if line.startswith("  `")]


def places_in(path):
    """-> the places a result's file holds, as its Places lists them."""
    listed = re.search(r"^    \*\*Places:\*\*\n((?:      - .*\n)*)", Path(path).read_text(encoding="utf-8"), re.M)
    return [line[8:] for line in listed.group(1).splitlines()] if listed else []


ASKED = {"count": 0}


def ask(root, *argv):
    """-> the exit code of the entry script's `main` asked over a project, what it prints being the test's to read. A
    search of places not given --output is given a file of its own beside the project, which `asked_file` names."""
    argv = [str(a) for a in argv]
    if argv and argv[0] in search.WRITES_A_RESULT and "--output" not in argv:
        ASKED["count"] += 1
        ASKED["file"] = Path(root).parent / "asked" / f"{os.getpid()}-{ASKED['count']}.md"
        argv += ["--output", str(ASKED["file"])]
    return search.main(["search"] + argv, root=root)


def asked_places():
    """-> the places the file the last `ask` gave a search of places holds."""
    return places_in(ASKED["file"])


def run_entry(root, *argv, env=None):
    """-> (the exit code, what was printed) of the entry script run as a process in a project. The project is given
    the skill's folder, empty, by which a run there takes the project for the files it answers over and writes in."""
    (Path(root) / SKILL_FOLDER).mkdir(parents=True, exist_ok=True)
    done = subprocess.run([sys.executable, "-B", str(ENTRY)] + [str(a) for a in argv], cwd=root, capture_output=True, env=dict(os.environ, **(env or {})), **spec_text.background_worker())
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def git(root, *args):
    done = subprocess.run(["git", "-c", "user.name=search-tests", "-c", "user.email=search-tests@example.invalid", "-c", "core.autocrlf=false",
                           "-c", "commit.gpgsign=false"] + list(args), cwd=root, capture_output=True, text=True, **spec_text.NO_WINDOW)
    if done.returncode:
        raise AssertionError("git %s: %s" % (" ".join(args), done.stderr))
    return done.stdout.strip()


def vectors_held(s):
    """-> (the vectors an index holds, the passages and sentences it holds): each a count."""
    held = sum(s.db.execute("select count(*) from %s" % t).fetchone()[0] for t in ("passage_vectors", "sentence_vectors"))
    texts = sum(s.db.execute("select count(*) from %s" % t).fetchone()[0] for t in ("passages", "sentences"))
    return held, texts


class Opened:
    """The searches a test or a file's own fixture opened, each index closed as the test or the file ends, so the
    clean-up that follows finds no file held open."""

    def __init__(self):
        self.held = []

    def __call__(self, root, **given):
        given.setdefault("quiet", True)
        found = search.Search(root, **given)
        self.held.append(found)
        return found

    def close(self):
        for found in self.held:
            found.db.close()
        self.held = []


@pytest.fixture
def opened(work):
    """-> opened(root, **given): a search over a project, its index closed as the test ends, before its folder is cleared."""
    held = Opened()
    yield held
    held.close()


class Shared:
    """What the tests of one file share: a folder of the file's own within the run's folder, and each thing built in
    it once, by the first test asking for it."""

    def __init__(self, folder):
        self.folder, self.opened, self.built = folder, Opened(), {}

    def once(self, name, build):
        if name not in self.built:
            with self.fixtures.capture() as dependencies:
                self.built[name] = build(), dependencies
        value, dependencies = self.built[name]
        self.fixtures.exercised.update(dependencies)
        return value


@pytest.fixture(scope="module")
def shared_cache(request, run_folder):
    """The file's own folder within the run's folder, named for the file, cleared before its first test and after its last."""
    folder = run_folder / Path(str(request.path)).stem
    spec_text.clear_run(folder)
    held = Shared(folder)
    yield held
    held.opened.close()
    spec_text.clear_run(folder)
    try:
        folder.rmdir()
    except OSError:
        pass


@pytest.fixture
def shared(shared_cache, fixtures):
    shared_cache.fixtures = fixtures
    yield shared_cache
    shared_cache.fixtures = None


# What the tests of the serving process share. A test holds the serving process over a project it wrote, naming that
# project as the one served: its process owns the serving process, and its teardown disposes of it (`served`). Its
# bounds are shortened, so a process lost or never ready is found in seconds. Searches made at once are made by
# searcher processes of the test's own, each calling the search's code directly (`Serving.searcher`).

# where the served project's fixtures stand in it: the heron project, the seven wading birds a search by meaning ranks,
# a fixture file of the project's own tests, and the long run of one letter a pattern takes long to match
SERVED = dict(HERON, **{"seven-wading-birds": "specs/birds.md", "herons-text-holding-a-sentence-of-the-reeds": spec_text.FIXTURES + "/herons.md",
                        "a-long-run-of-one-letter": "specs/letters.md"})
READS_SERVED = [pytest.mark.reads("search-heron-project.md", *HERON, "seven-wading-birds", "herons-text-holding-a-sentence-of-the-reeds"),
                pytest.mark.reads("search-served.md", "a-long-run-of-one-letter")]
SHORT = {"LIVE": 2, "READY": 20, "KEEP": 5, "STAND": 5, "POLL": 1, "TRIES": 3, "STARTS": 2}
RUN_OF_ONE_LETTER = 64   # the letters a of the long run, after which the line holds another letter


def slow(letters):
    """-> a pattern taking a time doubling with each letter of the long run it is left to match, the run then failing
    to end its line: some twenty letters take a moment, some twenty-seven seconds, and sixty never end."""
    return r"^a{%d}(a+)+$" % (RUN_OF_ONE_LETTER - letters)


SEARCHER = r"""
import json, os, sys
sys.path.insert(0, sys.argv[1])
import search
import search._snapshot as search_snapshot
given = json.loads(sys.argv[2])
for name, value in given["bounds"].items():
    setattr(search_snapshot, name, value)
owner = os.getpid() if given["owner"] == "self" else given["owner"]
asked = search.search_of(given["root"], target=given["target"], paths=given["paths"], project=given["project"], owner=owner)
try:
    found = getattr(asked, given["call"])(*given["args"])
    said = {"places": [str(p) for p in getattr(found, "places", [found])], "served": getattr(found, "served", None)}
except Exception as e:
    said = {"error": type(e).__name__, "said": str(e)}
print(json.dumps(said), flush=True)
"""


class Serving:
    """The serving processes and the searcher processes of one test, each ended as the test ends."""

    def __init__(self):
        self.roots, self.searchers = [], []

    def __call__(self, root, owner=None):
        """-> the SDK's search over a project the test wrote, named as the one served, its serving process the test's."""
        self.roots.append(Path(root))
        return search.search_of(root, project=root, owner=owner or os.getpid())

    def searcher(self, root, call, *args, target=None, paths=None, served=True, owner=None):
        """-> a searcher process asking one search of a project, by the search's code called directly, the project
        named as the one served unless told not to; the serving process it starts owned by the test unless `owner`
        is "self", the searcher itself."""
        given = {"root": str(root), "call": call, "args": list(args), "target": target or search.CURRENT_OPERATIVE, "paths": paths,
                 "project": str(root) if served else None, "owner": owner or os.getpid(), "bounds": {n: getattr(search_snapshot, n) for n in search_snapshot.BOUNDS}}
        if served:
            self.roots.append(Path(root))
        started = subprocess.Popen([sys.executable, "-B", "-c", SEARCHER, str(LIB), json.dumps(given)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, **spec_text.background_worker())
        self.searchers.append(started)
        return started

    def end(self):
        for started in self.searchers:
            if started.poll() is None:
                end_tree(started.pid)
            started.communicate()
        for root in self.roots:
            search.dispose(root)


@pytest.fixture
def served(work, monkeypatch):
    """-> a Serving: the bounds shortened, and every serving process and searcher process the test started ended as
    it ends, before its folder is cleared."""
    for name, value in SHORT.items():
        monkeypatch.setattr(search_snapshot, name, value)
    held = Serving()
    yield held
    held.end()


def answer_of(started, seconds=120):
    """-> what a searcher process printed of its search: its places and how it was served, or its error."""
    out, _ = started.communicate(timeout=seconds)
    return json.loads(out.decode("utf-8").strip().splitlines()[-1])


def live(root):
    """-> the liveness answer of the process serving a project, or None where none answers."""
    address = search.read_address(Path(root) / search.PROCESS)
    try:
        status, _, body = search_transport._request(address, "GET", "/health/live") if address else (None, None, None)
    except search.ANSWERED_NOT:
        return None
    return body if status == 200 else None


def until(holds, seconds=60, every=0.05):
    """-> once `holds()` is true, waiting up to the seconds given; a test failing where it never comes."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        found = holds()
        if found:
            return found
        time.sleep(every)
    raise AssertionError("waited %s seconds for what never came" % seconds)


def run_record(root):
    """-> the run record of the process serving a project, or {}."""
    address = search.read_address(Path(root) / search.PROCESS)
    return (search.read_run(Path(root) / search.PROCESS, address["pid"]) or {}) if address else {}


class Asking(threading.Thread):
    """A search asked in a thread of the test's own process, so the test acts while it waits: its answer or its error."""

    def __init__(self, ask):
        super().__init__(daemon=True)
        self.ask, self.found, self.error = ask, None, None
        self.start()

    def run(self):
        try:
            self.found = self.ask()
        except Exception as e:
            self.error = e

    def answer(self, seconds=120):
        self.join(seconds)
        assert not self.is_alive(), "the search never answered"
        return self.found


def parents():
    """-> {process id: its parent's id} of every process the system runs."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class Entry(ctypes.Structure):
            _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_void_p),
                        ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD),
                        ("pcPriClassBase", ctypes.c_long), ("dwFlags", wintypes.DWORD), ("szExeFile", ctypes.c_wchar * 260)]
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.CreateToolhelp32Snapshot.argtypes, k.CreateToolhelp32Snapshot.restype = (wintypes.DWORD, wintypes.DWORD), wintypes.HANDLE
        k.Process32FirstW.argtypes = k.Process32NextW.argtypes = (wintypes.HANDLE, ctypes.POINTER(Entry))
        k.CloseHandle.argtypes = (wintypes.HANDLE,)
        snap, entry, out = k.CreateToolhelp32Snapshot(0x2, 0), Entry(), {}
        entry.dwSize = ctypes.sizeof(Entry)
        more = k.Process32FirstW(snap, ctypes.byref(entry))
        while more:
            out[entry.th32ProcessID] = entry.th32ParentProcessID
            more = k.Process32NextW(snap, ctypes.byref(entry))
        k.CloseHandle(snap)
        return out
    if Path("/proc/self/stat").is_file():
        out = {}
        for stat in Path("/proc").glob("[0-9]*/stat"):
            try:
                text = stat.read_text()
            except OSError:
                continue
            out[int(stat.parent.name)] = int(text[text.rindex(")") + 2:].split()[1])
        return out
    listed = subprocess.run(["ps", "-A", "-o", "pid=,ppid="], capture_output=True, text=True).stdout.split()
    return {int(listed[i]): int(listed[i + 1]) for i in range(0, len(listed) - 1, 2)}


def end_tree(pid):
    """End a process and every process found beneath it by its parent links, as an agent's tool ends a call it cuts off."""
    links, tree = parents(), [pid]
    for held in tree:
        tree += [child for child, parent in links.items() if parent == held and child not in tree and child != held]
    for held in tree:
        search.end_outright(held, search.process_started(held))


def suspend(pid):
    """Stop a process where it stands, holding all it holds, so it answers nothing."""
    if os.name == "nt":
        import ctypes
        k, nt = process_info.kernel(), ctypes.WinDLL("ntdll")
        nt.NtSuspendProcess.argtypes = (ctypes.c_void_p,)
        handle = k.OpenProcess(0x0800, False, int(pid))
        nt.NtSuspendProcess(handle)
        k.CloseHandle(handle)
    else:
        import signal
        os.kill(int(pid), signal.SIGSTOP)


sys.modules["search_set"] = sys.modules[__name__]


def reader_missing(variant):
    """-> why a language's reader cannot be had on this machine, asked of the private provider itself and never of the
    index or its cached verdict, or None where it can."""
    import tree_sitter_language_pack as pack

    try:
        languages.pack().language_cache_only(languages.canonical(variant))
    except (pack.CacheMissError, pack.DynamicLoadError, pack.UntrustedLibraryError, OSError) as error:
        return error
    return None


def reader_blocked(variant):
    """-> whether a language's reader cannot be had, with a warning that its examples are then unverified."""
    import warnings

    error = reader_missing(variant)
    if error:
        warnings.warn(f"{variant} structural examples unverified: {error}")
    return bool(error)


@pytest.fixture
def variant_project(work, fixtures):
    """An explicit root so a grammar repair and a rename can share one index."""
    return project(work / "variants", fixtures, {"ledger-tsx": "code/sample.tsx"})


@pytest.fixture
def launches(monkeypatch):
    """-> the console flags of each process launched, none where a launch gives none, a job here letting no process
    leave it."""
    flags = []

    def start(argv, **options):
        flags.append(options.get("creationflags", 0))
        if flags[-1] & search.BREAKAWAY_FROM_JOB:
            raise PermissionError("job does not allow breakaway")
        return SimpleNamespace(returncode=0, stdout=b"")

    monkeypatch.setattr(subprocess, "Popen", start)
    monkeypatch.setattr(subprocess, "run", start)
    return flags


def unseen(flags):
    """-> whether a launch asks for no window and for no console that would show one. Only Windows opens a console for a
    process, and only it takes the flags, so elsewhere a launch gives none."""
    if os.name != "nt":
        return not flags
    return bool(flags & subprocess.CREATE_NO_WINDOW) and not flags & (subprocess.CREATE_NEW_CONSOLE | subprocess.DETACHED_PROCESS)
