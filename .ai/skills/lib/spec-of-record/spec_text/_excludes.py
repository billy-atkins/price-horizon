"""Excludes for spec text."""

import reading
import source_text
from pathlib import Path
import re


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

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
# the file in a run's folder whose lock, the system's, is the run's turn there: freed as the run's process ends,
# however it ends, and kept by every clean-up
TEST_RUN_TURN = "turn.lock"


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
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
    shared = Path(project) / source_text.TEST_RUN if project is not None else folder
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
        clear_run(folder, keep=(TEST_RUN_TURN, source_text.TEST_REPORT, "evidence", *keep))
    return turn

# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
# the comment sign is written by its code, so the line reads as no annotation itself
ANNOTATION = re.compile(r"\s*\x23+\s*@canon-spec\s*:\s*(\S.*?)\s*$")
CHECK_NAMED = re.compile(reading.NAMED.pattern + r"\s*$")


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
