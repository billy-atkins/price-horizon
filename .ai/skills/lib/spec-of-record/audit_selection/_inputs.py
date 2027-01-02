"""Inputs for audit run."""

from contextvars import ContextVar
from functools import wraps
import spec_text
import json
import os
import re
import sys
import threading
import time

READING_CHECKS = spec_text.READING_CHECKS
METHODS = "specs/methodology/semantic-check-methods/"
READING_UNITS = METHODS + "reading-units.md"
LIMITS_HOME = "specs/methodology/design-workflow/audit-assignment.md"

# @canon-spec: specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share
# the files the entry cost counts for every reader, before its brief, its share and its checks' methods
ENTRY = ("specs/AGENTS.md", "specs/methodology/glossary/glossary.md")

# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
# Check names from the Audit column of Reading Units.
INDEX_DESCRIPTIONS = "Index descriptions"
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
CONSTRUCT_READING = "Construct choice and form"
# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
RULE_LIVES, HOME_HOLDS, SUMMARIES = "Where a rule lives", "Whether the home holds the fact", "Directory summary currency"

# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
SKILL_FORM = "Skill form"
RUN = ".assignment.json"  # the run's file beside its report, where the design script reads a run's revisions
FORM = 4  # the form of a run's file, so a run packed in another form is refused and never misread
BRIEF_TOKENS = 600

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
RECORDS_LABEL = "**Records:**"  # the line a section's records stand under
PIECE = 24000  # the characters of a printed piece, fewer than an agent's tool was seen to cut a command's output at

# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
ANNOTATION = re.compile(r"^\W*@(?:app|canon)-spec\s*:\s*(?=\S)")  # a spec annotation's line, a comment in any language
ROW = re.compile(r"^(.+/index\.md) row `([^`]+)`$")  # a directory's index and the row it gives one name
LINES = re.compile(r"^`?(.+?)`?(?::| lines? )(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)$")  # a file's lines, one run or several
_timing = ContextVar("audit_timing", default=None)
PROGRESS_SECONDS = 15


def write_timing(path, event):
    try:
        with open(path, "a", encoding="utf-8") as stream:
            stream.write(json.dumps(event) + "\n")
    except (OSError, ValueError) as error:
        print(f"Cannot write audit timings: {error}", file=sys.stderr)


def watch_operation(stop, record, destination, began):
    """Report even a single blocking search while the calling thread waits for it."""
    while not stop.wait(PROGRESS_SECONDS):
        chain = record.get("active", [])[:]
        if not chain:
            continue
        now = time.perf_counter_ns()
        progress = dict(pid=record["pid"], operation=record["operation"], started_ns=record["started_ns"],
                        elapsed_ns=now - began, phase_ns=now - chain[-1][1],
                        stack=[name for name, _ in chain], counts=record["counts"].copy())
        if destination:
            write_timing(destination + ".progress.jsonl", progress)
        print("Audit %.1fs | %s (%.1fs) | %s" % (
            progress["elapsed_ns"] / 1e9, " > ".join(progress["stack"]), progress["phase_ns"] / 1e9,
            " ".join(f"{k}={v}" for k, v in progress["counts"].items())), file=sys.stderr, flush=True)


def measured(function, label=None):
    """Collect inclusive timings and publish progress for long preparation and join operations."""
    name = label or getattr(function, "__qualname__", type(function).__name__)
    @wraps(function)
    def timed(*args, **kwargs):
        record = _timing.get()
        owner = record is None
        if owner:
            destination = os.environ.get("SPEC_OF_RECORD_AUDIT_TIMINGS")
            watch = name in ("start", "Run.join")
            if not destination and not watch:
                return function(*args, **kwargs)
            record = dict(operation=name, pid=os.getpid(), started_ns=time.time_ns(), phases={}, counts={},
                          active=[], ok=False)
            token = _timing.set(record)
        phase = record["phases"].setdefault(name, dict(calls=0, wall_ns=0, cpu_ns=0))
        phase["calls"] += 1
        wall, cpu = time.perf_counter_ns(), time.process_time_ns()
        record["active"].append((name, wall))
        if owner and watch:
            stop = threading.Event()
            worker = threading.Thread(target=watch_operation, args=(stop, record, destination, wall), daemon=True)
            try:
                worker.start()
            except RuntimeError:
                watch = False
        try:
            result = function(*args, **kwargs)
            if owner:
                record["ok"] = True
            return result
        finally:
            record["active"].pop()
            phase["wall_ns"] += time.perf_counter_ns() - wall
            phase["cpu_ns"] += time.process_time_ns() - cpu
            if owner:
                _timing.reset(token)
                if watch:
                    stop.set()
                    worker.join(timeout=0.1)
                record.pop("active", None)
                if destination:
                    write_timing(destination, record)
    return timed


def count_work(name, number):
    record = _timing.get()
    if record is not None:
        counts = record["counts"]
        counts[name] = counts.get(name, 0) + number


def tokens(text):
    """-> an estimate of the tokens a text costs a reader, four characters to a token."""
    return len(text) // 4
