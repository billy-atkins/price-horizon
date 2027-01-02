"""Processes for search."""

import process_info
from pathlib import Path
from . import _identity as search_identity
from . import _models as search_models
import os
import subprocess
import sys
import time


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Serving Process
PROCESS = ".ai/tmp/" + search_identity.SKILL + "-process"   # the serving process's own folder among the working files, apart from SCRATCH

# the files of PROCESS: the serving lock, the address with the key and the process it is reached at, and why the last
# process to fail before it was ready failed; each process's run record stands beside them as run-<its id>.json
ADDRESS, SERVING_LOCK, FAILURE = "address.json", "serving.lock", "failure.txt"
SEARCH_LOCK = "search.lock"   # the search lock of a folder searched in its asker's own process, in its scratch space

# the headers naming, in every answer, the project root a process serves and its own process
ROOT_HEADER, PROCESS_HEADER = "X-Project-Root", "X-Serving-Process"

# the calls a search is requested by, each a search of `Search`
CALLS = ("citers", "cited_sections", "lines", "terms", "code_structure", "pattern", "meaning", "snapshot_code")

# what a run record says of the search it names: running, ended by its process, run past RUN, or ended by a dispose
RUNNING, ENDED, RUN_PAST, DISPOSED = "running", "ended", "run past", "disposed"

# what a searcher finds at an address: the project's own process ready, one live and not ready, one silent while a
# search it began within RUN runs, or an address left by a process gone
READY_NOW, NOT_READY, BUSY, GONE = "ready", "not ready", "busy", "gone"


class NotServed(search_models.MissingRequirements):
    """A search no serving process could answer: it stops as on a missing requirement, and is never read as the search
    refusing what it was asked."""


def released(pid, started, seconds=10):
    """-> whether the process recorded by its id and when it started has let go of every file it held, waiting up to
    `seconds` for it. Windows sets a process's exit code before it closes the process's files, so a process
    `process_started` finds no longer alive may still hold them until the system signals its end, which this waits
    for; elsewhere a process no longer alive holds none."""
    if os.name != "nt" or not started:
        return True
    k = process_info.kernel()
    handle = k.OpenProcess(process_info.QUERY | process_info.SYNCHRONIZE, False, int(pid))
    if not handle:
        return True
    try:
        return process_info.creation_of(handle) != started or k.WaitForSingleObject(handle, int(seconds * 1000)) == 0
    finally:
        k.CloseHandle(handle)


def _process_table():
    """-> {the id of each process: (its parent's id, when it started, whether it runs Python)}, each process's row read
    from the system at one moment, so no id given again between two readings mixes two processes in it. Whether a
    process runs Python is read on Windows alone."""
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class Entry(ctypes.Structure):
            # the opening fields of Windows's SYSTEM_PROCESS_INFORMATION
            _fields_ = [("next", wintypes.ULONG), ("threads", wintypes.ULONG), ("private", ctypes.c_int64),
                        ("faults", wintypes.ULONG), ("most_threads", wintypes.ULONG), ("cycles", ctypes.c_uint64),
                        ("created", ctypes.c_int64), ("user", ctypes.c_int64), ("kernel", ctypes.c_int64),
                        ("name_bytes", wintypes.USHORT), ("name_room", wintypes.USHORT), ("name", ctypes.c_void_p),
                        ("priority", ctypes.c_long), ("id", ctypes.c_size_t), ("parent", ctypes.c_size_t)]
        ask = ctypes.WinDLL("ntdll").NtQuerySystemInformation
        ask.argtypes = (ctypes.c_int, ctypes.c_void_p, wintypes.ULONG, ctypes.POINTER(wintypes.ULONG))
        ask.restype = wintypes.LONG
        room, needed, processes, too_small = 1 << 20, wintypes.ULONG(), 5, -0x3FFFFFFC
        while True:
            held = ctypes.create_string_buffer(room)
            answer = ask(processes, held, room, ctypes.byref(needed))
            if answer != too_small:
                break
            room = max(room, needed.value) * 2
        if answer < 0:
            return {}
        table, at = {}, 0
        while True:
            entry = Entry.from_buffer(held, at)
            name = ctypes.wstring_at(entry.name, entry.name_bytes // 2) if entry.name else ""
            table[entry.id] = entry.parent, str(entry.created), name.casefold() in ("python.exe", "pythonw.exe")
            if not entry.next:
                return table
            at += entry.next
    if Path("/proc/self/stat").is_file():
        table = {}
        for stat in Path("/proc").glob("[0-9]*/stat"):
            try:
                text = stat.read_text()
            except OSError:
                continue
            fields = text[text.rindex(")") + 2:].split()
            table[int(stat.parent.name)] = int(fields[1]), fields[19], False
        return table
    said = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,lstart="], capture_output=True, text=True).stdout
    rows = [line.split() for line in said.splitlines() if line.strip()]
    return {int(row[0]): (int(row[1]), " ".join(row[2:]), False) for row in rows}


class Started:
    """What one process, known by its id and when it started, started. A process names its parent by the id alone, so
    one is told as started by another only while that id can name no third. On Windows a process keeps its parent's id
    after the parent has ended, and an open handle keeps an id from being given again: one is held on the process, and
    on each redirector found, until this closes. Elsewhere the system gives an ended process's children another parent
    at once, so only a process still alive after the table was read is read as having started any."""

    def __init__(self, pid, started):
        self.first, self.starters, self.handles = int(pid), [], []
        self._keep(self.first, started)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        for handle in self.handles:
            process_info.kernel().CloseHandle(handle)

    def _keep(self, pid, started):
        if os.name == "nt":
            handle = process_info.kernel().OpenProcess(process_info.QUERY, False, pid)
            if not handle:
                return
            self.handles.append(handle)
            if process_info.creation_of(handle) != started:
                return
        self.starters.append((pid, started))

    def read(self):
        """-> [(id, when it started)] of each process, alive or ending, the process started. A virtual environment's
        Python on Windows is a redirector starting the interpreter it stands for, so the Python processes a Python
        process there started count too. A process older than its parent there was started by an earlier process of
        the parent's id."""
        table, out = _process_table(), {}
        redirected = os.name == "nt" and sys.prefix != sys.base_prefix
        for starter, born in self.starters:
            if os.name != "nt" and process_info.process_started(starter) != born:
                continue
            for child, (parent, when, python) in table.items():
                if parent != starter or child == self.first or child in out or starter != self.first and not python:
                    continue
                if os.name == "nt" and int(when) < int(born):
                    continue
                out[child] = when
                if redirected and python and child != os.getpid() and (child, when) not in self.starters:
                    self._keep(child, when)
        return list(out.items())


def started_by(pid, started):
    """-> [(id, when it started)] of each process alive that the process of `pid`, started at `started`, started."""
    with Started(pid, started) as begun:
        return [child for child in begun.read() if process_info.process_started(child[0]) == child[1]]


def end_outright(pid, started):
    """End outright, from outside it, the process recorded by its id and when it started, and only where the process
    alive with that id started then, never by what any answer names -> whether it was so ended. It returns once the
    process is gone. Each process it started that still stands, a git process its search runs among them, is ended
    after it, the process making the ending never among them, so none outlives it holding a folder open, and a watcher
    ending its serving process ends that process before anything else. What it started is read before it is ended, since
    a system may give an ended process's children another parent. It is read again once those found have ended, until a
    reading finds no more, since only an ended process starts no other. Each is waited for until it has let go of its
    files, one the system ended with its redirector among them. `Started` tells what it started from a process it did
    not, and one it cannot tell is left standing."""
    if not started or process_info.process_started(pid) != started:
        return False
    with Started(pid, started) as begun:
        met = set()
        found = begun.read()
        ended = _end_one(pid, started)
        while True:
            for child, when in found:
                if child != os.getpid():
                    _end_one(child, when)
                    released(child, when)
            met.update(found)
            found = [child for child in begun.read() if child not in met]
            if not found:
                return ended


def _end_one(pid, started):
    if not started or process_info.process_started(pid) != started:
        return False
    if os.name == "nt":
        k = process_info.kernel()
        handle = k.OpenProcess(process_info.QUERY | process_info.TERMINATE | process_info.SYNCHRONIZE, False, int(pid))
        if not handle:
            return False
        try:
            if process_info.started_of(handle) != started:
                return False
            k.TerminateProcess(handle, 1)
            k.WaitForSingleObject(handle, 10000)
        finally:
            k.CloseHandle(handle)
        return True
    import signal
    os.kill(int(pid), signal.SIGKILL)
    until = time.monotonic() + 10
    while process_info.process_started(pid) == started and time.monotonic() < until:
        time.sleep(0.02)
    return True
