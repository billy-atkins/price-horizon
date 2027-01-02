"""Test runtime for design documents."""

import constructs
from . import _drafts as design_drafts
from . import _historical_checks as design_historical_checks
from . import _suites as design_suites
from . import _with_version as design_with_version
from pathlib import Path
import spec_text
import datetime
import functools
import hashlib
import json
import subprocess
import sys


def test_run_folder(root):
    return Path(root) / spec_text.TEST_RUN


def run_pytest(root, folder, args, threads=None):
    """Runs the registered runner over the tests, as a process of its own, from the root of the files worked over, told the
    folder it writes within, to compile no module to a file and, where threads is given, the threads the search's
    model works on -> the completed process."""
    env = spec_text.pytest_environment(folder)
    env.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", **model_threads_env(threads))
    return subprocess.run([sys.executable, "-B", "-m", "pytest"] + args, cwd=root, capture_output=True,
                          env=env, **spec_text.background_worker())


def model_threads_env(threads):
    """-> the variable naming the threads the search's model works on, for a process a run starts, or nothing where
    no number is given."""
    return {spec_text.MODEL_THREADS_NAMED: str(threads)} if threads else {}


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def run_size(memory, processors, each=None):
    """How many processes of tests a run has at once, and how many threads the search's model works on in each: as
    many processes as keep their memory under half the machine's, each counted at the most a process holding the
    search's model takes and not at what it takes as it starts, and as many threads as keep their sum under half its
    processors, never fewer than one of either -> (processes, threads)."""
    import search
    each = each or search.MODEL_MEMORY
    half = max(1, processors // 2)
    processes = max(1, min(half, (memory // 2) // each))
    return processes, max(1, half // processes)


def collect_test_links(root, run):
    """-> (what the runner gives of each test it finds, running none: its file, the actions it names, the way it
    holds them, the Script Checks it cites and the fixtures it takes; None), or (None, why the runner could not find
    the tests)."""
    links = run / "links.json"
    found = run_pytest(root, run / "found", [spec_text.TESTS, "--collect-only", "-q", "--test-links", str(links)])
    try:
        rows = json.loads(links.read_text(encoding="utf-8")) if links.is_file() else None
    except ValueError:
        rows = None
    if found.returncode not in (0, 5) or rows is None:
        said = (found.stdout + found.stderr).decode("utf-8", "replace").replace("\r\n", "\n").strip().split("\n")
        return None, "the runner could not find the tests, exit %d: %s" % (found.returncode, " | ".join(l for l in said[-6:] if l.strip()))
    records = design_suites.script_check_records(root)
    return list(design_suites.addressed_tests(root, rows, records)), None


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
def runner_identity(node):
    """Use pytest's JUnit identity, preserving parameter text including dots and slashes."""
    path, opening, parameters = node.partition("[")
    parts = path.split("::")
    parts[0] = parts[0].removesuffix(".py").replace("/", ".")
    return ".".join(parts[:-1]) + "::" + parts[-1] + opening + parameters


def atomic_result(path, data):
    """Publish only complete files while holding the project turn."""
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_suffix(path.suffix + ".partial")
    pending.write_bytes(data)
    pending.replace(path)


def result_digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    try:
        return result_digest(path.read_bytes())
    except FileNotFoundError:
        return None


def result_history(run):
    """Newest complete attempt first. The independent digest log binds each snapshot to its predecessor."""
    folder = run / "evidence/history"
    return sorted(folder.glob("*.json"), reverse=True)


def write_results(run, state):
    """Record pending and completed generations in order, even when a later retry succeeds."""
    history = result_history(run)
    previous = history[0].name if history else None
    sequence = 1 + max((int(p.name[:12]) for p in history if p.name[:12].isdigit()), default=0)
    snapshot = {"previous": previous, "cases": state,
                "time": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    raw = json.dumps(snapshot, sort_keys=True).encode()
    name = "%012d-%s.json" % (sequence, result_digest(raw))
    atomic_result(run / "evidence/history" / name, raw)
    atomic_result(run / "evidence/index.json", json.dumps(state, sort_keys=True).encode())


class TestDecisionError(ValueError):
    """The authored test policy supplied no unique usable result."""


@functools.lru_cache(maxsize=None)
def test_policy(title):
    return design_drafts.draft_decision_table(title, "specs/methodology/skills/authoring-a-skill.md",
                                4 if title == "When Script Tests Run" else 5)


def test_decision(title, output, facts, expected):
    try:
        values, rows, conditions = test_policy(title)
        answer = constructs.evaluate(values, rows, conditions, [output], facts)[output]
        if answer in expected:
            return answer
    except (ValueError, KeyError, constructs.Undecided, constructs.Overlapping) as error:
        raise TestDecisionError(f"{title} cannot decide {facts}: {error}") from error
    raise TestDecisionError(f"{title} gave an unknown outcome for {facts}: {answer}")


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § Test Selection Baseline
def selection_source(root, paths=False, audit=False, copy=None):
    return test_decision("Test Selection Baseline", "Source", {
        "Paths supplied?": bool(paths), "Audit assigned?": bool(audit),
        "Commit available?": bool(design_historical_checks.last_commit(root)), "Apply copy available?": bool(copy and copy.is_file())
    }, ("paths", "assignment", "commit", "copy", "all"))


def previous_declaration(root, path, design):
    """Read the declarations as data, including declarations removed from a surviving file."""
    import ast
    if design_historical_checks.last_commit(root):
        saved = subprocess.run(["git", "show", "HEAD:./" + path], cwd=root, capture_output=True, **spec_text.NO_WINDOW)
        if saved.returncode:
            return {}
        source = saved.stdout
    elif design and (design_with_version.design_folder(design) / design_with_version.APPLYING_COPY / path).is_file():
        source = (design_with_version.design_folder(design) / design_with_version.APPLYING_COPY / path).read_bytes()
    else:
        return {}
    try:
        nodes = ast.parse(source).body
    except (SyntaxError, ValueError):
        return {}
    fields = {}
    for node in nodes:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            key = getattr(node.targets[0], "id", None)
            if key in design_suites.SUITE_FILE_FIELDS + (design_suites.TEST_ACTIONS,):
                try:
                    fields[key] = ast.literal_eval(node.value)
                except (ValueError, TypeError):
                    fields.pop(key, None)
    return fields


# @canon-spec specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]
def lost_coverage(root, changed, sets, design):
    """Find surviving implementations independently of today's test directories."""
    held = [one["files"] for one in sets if one["files"]]
    action_files = {one["actions_in"] for one in sets if one["files"]}
    candidates = {}
    for path in changed:
        if not path.startswith(design_suites.TEST_SCRIPTS_DIR + "/") or not path.endswith("/" + design_suites.TEST_DECLARES):
            continue
        old = previous_declaration(root, path, design)
        for source in old.get("SCRIPT_FILES", ()):
            if not (root / source).exists() or any(design_suites.suite_covers_path(files, source) for files in held):
                continue
            candidates[source] = (Path(path).parent.name, old.get(design_suites.TEST_ACTIONS))
        actions = old.get(design_suites.TEST_ACTIONS)
        if actions and actions not in action_files and (root / actions).is_file():
            candidates.setdefault(actions, (Path(path).parent.name, actions))
    for skill in spec_text.skill_dirs(root):
        folder = ".ai/skills/%s/scripts/" % skill
        entry = folder + skill + ".py"
        if ((root / entry).is_file() and any(p.startswith(folder) for p in changed)
                and not any(design_suites.suite_covers_path(files, entry) for files in held)):
            candidates[folder] = (skill, entry)
    if not candidates:
        return []
    records = design_suites.script_check_records(root)
    gaps = set()
    for source, (script, entry) in candidates.items():
        files = (source,)
        sources = {entry} if entry else set()
        if source.endswith("/") and (root / source).is_dir():
            sources.update(file.relative_to(root).as_posix() for file in (root / source).rglob("*.py"))
        actions = sorted({name for file in sources - action_files
                          for name in design_suites.stated_actions(root, file) or []})
        checks = design_suites.held_by_script(files, records)
        sections = sorted(p for p in design_suites.check_units(root, files, design_suites.table_enforced(root, files)) if p not in records)
        for kind, names in (("action", actions), ("Script Check", checks), ("section", sections)):
            for name, way in design_suites.held_both_ways(names, []):
                gaps.add((design_suites.TEST_HELD_RULE, f"the {kind} {name} of {script} is held by no test where it {way}"))
    return sorted(gaps)
