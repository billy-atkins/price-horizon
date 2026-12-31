"""Records for search."""

import process_info
from pathlib import Path
from . import _processes as search_processes
from . import _snapshot as search_snapshot
import json
import os
import threading
import time


class FileLock:
    """A lock of the operating system's on a file, freed by the system where the process holding it dies."""

    def __init__(self, path):
        self.path, self.fd = Path(path), None

    def take(self, wait=True):
        """Take the lock, waiting for it while another holds it unless told not to -> whether it was taken."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT, 0o666)
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    os.lseek(fd, 0, os.SEEK_SET)
                    msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(fd, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
                self.fd = fd
                return True
            except OSError:
                if not wait:
                    os.close(fd)
                    return False
                time.sleep(0.05)

    def free(self):
        if self.fd is None:
            return
        try:
            if os.name == "nt":
                import msvcrt
                os.lseek(self.fd, 0, os.SEEK_SET)
                msvcrt.locking(self.fd, msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.fd, fcntl.LOCK_UN)
        except OSError:
            pass
        os.close(self.fd)
        self.fd = None


# -- the files the serving process keeps in its folder

def _write_json(path, data):
    """Write a file whole, so a reader finds either the file it replaces or this one."""
    path = Path(path)
    temporary = path.with_name(f"{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    temporary.write_text(json.dumps(data), encoding="utf-8", newline="\n")
    for _ in range(100):
        try:
            os.replace(temporary, path)
            return
        except PermissionError:   # a reader holds it open for a moment, on a system that keeps it from being replaced
            time.sleep(0.02)
    os.replace(temporary, path)


def _read_json(path):
    for _ in range(25):
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError):
            time.sleep(0.02)
            continue
        return data if isinstance(data, dict) else None
    return None


def read_address(folder):
    """-> what the serving folder records of the process that wrote its address, its port, key, process id and when
    that process started among it, or None where no address is written."""
    held = _read_json(Path(folder) / search_processes.ADDRESS)
    return held if held and all(k in held for k in ("port", "key", "pid", "started")) else None


def _run_record(folder, pid):
    return Path(folder) / f"run-{int(pid)}.json"


def read_run(folder, pid):
    """-> the run record of a process, by its id: which search it runs or ran last, when it began it and how it ended."""
    return _read_json(_run_record(folder, pid))


def mark_run(folder, pid, disposed=False):
    """Before a process is ended outright: mark the search its run record names, where that search has not ended, as
    run past RUN where it began more than RUN ago, whatever ends the process, and else as ended by a dispose where a
    dispose ends it, so the search's searcher reads one ending whoever acts first."""
    record = read_run(folder, pid)
    if not record or record.get("state") != search_processes.RUNNING:
        return
    if time.time() - record.get("began", 0) > search_snapshot.RUN:
        record["state"] = search_processes.RUN_PAST
    elif disposed:
        record["state"] = search_processes.DISPOSED
    else:
        return
    try:
        _write_json(_run_record(folder, pid), record)
    except OSError:
        pass


def _end_recorded(folder, address, disposed=False):
    """End outright the process an address records, where it is the one alive, marking its run record first."""
    if not address or process_info.process_started(address["pid"]) != address["started"]:
        return False
    mark_run(folder, address["pid"], disposed)
    return search_processes.end_outright(address["pid"], address["started"])


def forget_address(folder, pid):
    """Remove a serving folder's address where it records the process `pid`: the process at its own ending, and its
    watcher or a run's start ending it outright after it, so a serving process reads the same once ended, whichever
    process heard the ending first. A delete refused while a reader holds the address open for a moment is tried again,
    each try first reading that the address still records `pid`, so a try made once the next process has written its
    address deletes nothing."""
    for _ in range(100):
        written = read_address(folder)
        if not written or written["pid"] != pid:
            return
        try:
            (Path(folder) / search_processes.ADDRESS).unlink(missing_ok=True)
            return
        except PermissionError:   # a reader holds it open for a moment, on a system that keeps it from being deleted
            time.sleep(0.02)
        except OSError:
            return


def end_serving_within(folder):
    """End outright each serving process, and its watcher, whose address a serving folder within `folder` records,
    where the process alive with that id started then -> how many it ended. A process serving a project outside
    `folder` is left as it stands, so a run ends only what its own project root's work started."""
    ended = 0
    for written in sorted(Path(folder).glob("**/" + search_processes.PROCESS + "/" + search_processes.ADDRESS)):
        address = read_address(written.parent)
        if _end_recorded(written.parent, address, disposed=True):
            forget_address(written.parent, address["pid"])
            ended += 1
        if address:
            search_processes.end_outright(address.get("watcher"), address.get("watcher_started"))
    return ended


def _wait_gone(pid, started, seconds):
    until = time.monotonic() + seconds
    while started and process_info.process_started(pid) == started and time.monotonic() < until:
        time.sleep(0.05)
    return not started or process_info.process_started(pid) != started
