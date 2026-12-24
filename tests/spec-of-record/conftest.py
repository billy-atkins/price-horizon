"""What every test of Spec of Record's scripts is given.

Standalone runs share the project turn with runs in design folders. Each child writes in the
folder its caller assigned. Cleanup preserves completed reports, evidence and the turn file.

A test is handed:
  work       its own folder within the run's folder, empty as the test starts and removed as it ends
  fixtures   the snippets of the fixtures its `reads` marker names, by key
  project_files   the folder holding the files the tests are run from: the project root, or a copy's folder
  run_folder the run's folder

A run runs every test it finds. It takes --action FLAG and --script-check NAME, each choosing the tests naming it, and
--test-links FILE, writing what each test names, for the design script's checks of coverage.
"""
from contextlib import contextmanager
import hashlib
import json
import os
import sys
from pathlib import Path

import pytest

PROJECT_FILES = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_FILES / ".ai" / "skills" / "lib"))
import spec_text  # noqa: E402  the reading the skills' scripts share: the form of a fixture file, and the one clean-up

RUN = Path(os.environ.get(spec_text.TEST_RUN_NAMED) or PROJECT_FILES / spec_text.TEST_RUN).resolve()
NAMED = bool(os.environ.get(spec_text.TEST_RUN_NAMED))   # a run another run started, in the folder it was named
STARTER = os.environ.get(spec_text.TEST_RUN_STARTER)   # the run that started it, which it holds to still be running
TURN = []   # the run's turn over its folder, held from the run's start to its end
FIXTURES = PROJECT_FILES / spec_text.FIXTURES
WAYS = ("passes", "reports")
HELD = {}  # a fixture file's name -> {key: snippet}, read once in a run

# each process a test starts writes no compiled module, finds no repository above the run's folder, and is told no
# folder of a run: a run a test starts names its own
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["GIT_CEILING_DIRECTORIES"] = str(RUN.parent)
os.environ.pop(spec_text.TEST_RUN_NAMED, None)
os.environ.pop(spec_text.TEST_RUN_STARTER, None)


def pytest_addoption(parser):
    group = parser.getgroup("the tests of Spec of Record")
    group.addoption("--action", action="append", default=[], help="run the tests naming this action of their script alone")
    group.addoption("--script-check", action="append", default=[], help="run the tests naming this Script Check alone")
    group.addoption("--test-links", default=None, help="write what each test names to this file: its actions, the way it holds them, its Script Checks and its fixtures")


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # a compiled module left beside a kept file, by a run started without -B, is cleared as any run starts
    for compiled in sorted(Path(__file__).parent.rglob("__pycache__")):
        spec_text.clear_run(compiled)
        compiled.rmdir()
    if not sys.dont_write_bytecode:
        raise pytest.UsageError("the tests are run with python -B, so a run compiles no module beside a file it reads: "
                                "<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --launch-runtime -B -m pytest tests/spec-of-record")
    # a run leaves the machine to the person using it: this process, and each one a test starts, runs below the
    # priority of a person's own work
    spec_text.yield_the_machine()
    turn = spec_text.take_run_turn(RUN, named=NAMED, starter=STARTER)
    if turn is None:
        # its starter ended before this run marked its folder, so the project root's next run may already write there
        pytest.exit("the run that started this run of the tests has ended, so it writes nothing: %s" % RUN, returncode=4)
    TURN.append(turn)
    if NAMED:
        spec_text.clear_run(RUN, keep=(spec_text.TEST_RUN_TURN,))
    destination = RUN / spec_text.TEST_REPORT
    if not NAMED and (not config.option.xmlpath or Path(config.option.xmlpath).resolve() == destination):
        config.option.xmlpath = str(RUN / "manual.pending.xml")
    elif not config.option.xmlpath:
        config.option.xmlpath = str(destination)
    if not config.option.basetemp:
        config.option.basetemp = str(RUN / "runner")


FINISHED_ITEMS = pytest.StashKey[set]()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    # Even a failed teardown ends the item. JUnit can emit several records for it.
    if not NAMED and call.when == "teardown":
        item.session.stash.setdefault(FINISHED_ITEMS, set()).add(item)
    return report


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_protocol(item):
    """Invalidate an older pass before a manual case begins, including setup."""
    if NAMED:
        return
    source = Path(item.path).resolve().relative_to(PROJECT_FILES).as_posix()
    path = spec_text.manual_attempt(PROJECT_FILES, source, item.nodeid)
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_suffix(".pending")
    pending.write_bytes(os.urandom(32))
    pending.replace(path)


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_sessionfinish(session, exitstatus):
    result = yield
    staged = RUN / "manual.pending.xml"
    if (not NAMED and not session.config.option.collectonly and not session.config.option.setuponly
            and session.config.option.xmlpath == str(staged)):
        spec_text.publish_manual_report(staged, RUN / spec_text.TEST_REPORT, session.items,
                                        session.stash.get(FINISHED_ITEMS, set()), exitstatus)
    return result


def pytest_unconfigure(config):
    if not TURN:
        # a run that took no turn clears nothing, its folder another run's
        return
    spec_text.clear_run(RUN, keep=(spec_text.TEST_REPORT, spec_text.TEST_RUN_TURN, "evidence"))
    while TURN:
        TURN.pop().free()


def names(item, marker):
    return [str(a) for m in item.iter_markers(marker) for a in m.args]


def read_fixtures(item):
    """-> [(fixture file, key)] for each fixture a test's `reads` markers name."""
    return [(str(m.args[0]), str(key)) for m in item.iter_markers("reads") for key in m.args[1:]]


def script_checks(item):
    """-> the Name of each Script Check a test's canon-spec annotations cite."""
    import inspect
    function = inspect.unwrap(getattr(item, "obj", None))
    path = Path(str(item.path))
    name = getattr(item, "originalname", None) or item.name
    if inspect.isfunction(function) or inspect.ismethod(function):
        path = Path(inspect.getsourcefile(function) or path)
        name = function.__qualname__
    held = item.session.stash.setdefault(ANNOTATIONS, {})
    if path not in held:
        held[path] = spec_text.test_annotations(path.read_text(encoding="utf-8"))
    cited = held[path].get(name, [])
    return [n for n in (spec_text.check_named(c) for c in cited) if n]


ANNOTATIONS = pytest.StashKey()


def pytest_collection_modifyitems(config, items):
    actions, checks = set(config.getoption("--action")), set(config.getoption("--script-check"))
    kept, left = [], []
    for item in items:
        chosen = (not actions or actions & set(names(item, "action"))) and (not checks or checks & set(script_checks(item)))
        (kept if chosen else left).append(item)
    links = config.getoption("--test-links")
    if links:
        # every test found, the ones a choice by action or by Script Check leaves out among them: what the tests hold
        # is read of them all
        rows = [{"test": item.nodeid, "selection": str(Path(item.path).resolve().relative_to(PROJECT_FILES).as_posix())
                 + "::" + item.nodeid.split("::", 1)[1], "file": Path(str(item.path)).resolve().relative_to(PROJECT_FILES).as_posix(),
                 "actions": names(item, "action"), "script_checks": script_checks(item),
                 "ways": {way: names(item, way) for way in WAYS if item.get_closest_marker(way) is not None},
                 "repository": getattr(item.module, "REPOSITORY_INPUTS", ()),
                 "reads": read_fixtures(item)} for item in items]
        Path(links).parent.mkdir(parents=True, exist_ok=True)
        Path(links).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    if left:
        config.hook.pytest_deselected(items=left)
        items[:] = kept


@pytest.fixture(scope="session")
def project_files():
    return PROJECT_FILES


@pytest.fixture(scope="session")
def run_folder():
    """The run's one folder among the working files."""
    return RUN


@pytest.fixture(autouse=True)
def work(request):
    """The test's own folder within the run's folder: cleared before the test starts and after it ends."""
    folder = RUN / "work" / hashlib.sha256(request.node.nodeid.encode("utf-8")).hexdigest()[:16]
    spec_text.clear_run(folder)
    yield folder
    spec_text.clear_run(folder)
    try:
        folder.rmdir()
    except OSError:
        pass


def snippets(name):
    if name not in HELD:
        path = FIXTURES / name
        if not path.is_file():
            raise pytest.UsageError(f"fixture file {name} does not exist")
        found, problems = spec_text.fixtures_of(path.read_text(encoding="utf-8"))
        if problems:
            line, problem = problems[0]
            raise pytest.UsageError(f"{name}:{line}: {problem}")
        HELD[name] = {record["key"]: record["snippet"] for record in found}
    return HELD[name]


class CaseFixtures:
    """Snippet identities declared by one case, and those actually used to supply its inputs."""

    def __init__(self, node):
        self.case = node.nodeid
        self.declared = set(read_fixtures(node))
        self.exercised = set()
        self.files = {}
        for name, key in sorted(self.declared):
            if key not in snippets(name):
                raise pytest.UsageError(f"{self.case} declares {name} / {key}, which the file does not hold")
            self.files.setdefault(key, []).append(name)

    def __getitem__(self, reference):
        if isinstance(reference, tuple):
            name, key = reference
        else:
            key = reference
            names = self.files.get(key, [])
            if len(names) > 1:
                raise AssertionError(f"{self.case}: fixture {key!r} is ambiguous in {names}; select it by (file, key)")
            name = names[0] if names else None
        if (name, key) not in self.declared:
            candidates = [p.name for p in sorted(FIXTURES.glob("*.md")) if p.name != "index.md" and key in snippets(p.name)]
            raise AssertionError(f"{self.case}: undeclared fixture {reference!r}, candidate files: {candidates}")
        self.exercised.add((name, key))
        return snippets(name)[key]

    @contextmanager
    def capture(self):
        """Keep a cached build's inputs independently of any use earlier in the case."""
        outer = self.exercised
        self.exercised = set()
        try:
            yield self.exercised
        finally:
            self.exercised = outer

    def verify(self):
        unused = self.declared - self.exercised
        missing = self.exercised - self.declared
        if unused or missing:
            pytest.fail(f"{self.case}: unused fixture declarations {sorted(unused)}; "
                        f"missing fixture declarations {sorted(missing)}")


@pytest.fixture(autouse=True)
def fixtures(request):
    """Supply each snippet on lookup, and verify the collected declarations after each case."""
    case = CaseFixtures(request.node)
    yield case
    case.verify()
