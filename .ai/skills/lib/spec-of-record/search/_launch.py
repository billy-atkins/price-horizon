"""Launch for search."""

import process_info
from pathlib import Path
from . import _identity as search_identity
from . import _processes as search_processes
from . import _records as search_records
from . import _requirements as search_requirements
from . import _snapshot as search_snapshot
from . import _transport as search_transport
import json
import os
import subprocess
import sys
import time


def served_code(root):
    """Return the project's search entry if present, or the installed worker for a fixture project."""
    held = Path(root) / ".ai" / "skills" / "lib" / "spec-of-record"
    if (held / "search/__init__.py").is_file() and (held / "search/__main__.py").is_file():
        return (held / "search/__main__.py").resolve()
    if (held / "search.py").is_file():
        return (held / "search.py").resolve()
    return STANDS_IN / "search/__main__.py"


NEW_PROCESS_GROUP, BREAKAWAY_FROM_JOB, NO_WINDOW = 0x00000200, 0x01000000, 0x08000000

# Workers run from the library that supplies the search, so they never hold the serving folder open.
STANDS_IN = Path(__file__).resolve().parents[1]


def _start(argv, cwd, detached=True):
    """-> a process started with no console and none of its starter's input or output; `detached`, in a session and
    process group of its own, out of its starter's job wherever the system lets it leave."""
    given = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True, cwd=str(cwd))
    if os.name == "nt":
        # A Windows venv redirector starts another process without forwarding the
        # console flags. Launch the interpreter directly, as multiprocessing does,
        # and let it use the selected environment's executable and packages.
        base = getattr(sys, "_base_executable", sys.executable)
        if argv[0] == sys.executable and base and os.path.normcase(base) != os.path.normcase(sys.executable):
            given.update(executable=base, env=dict(os.environ, __PYVENV_LAUNCHER__=sys.executable))
        # A detached console application can leave its children without a console to inherit.
        # Give both the server and its watcher a non-interactive console with no visible window.
        flags = NO_WINDOW | (NEW_PROCESS_GROUP if detached else 0)
        try:
            return subprocess.Popen(argv, creationflags=flags | BREAKAWAY_FROM_JOB, **given)
        except OSError:   # the starter's job lets no process leave it
            return subprocess.Popen(argv, creationflags=flags, **given)
    return subprocess.Popen(argv, start_new_session=detached, **given)


def _worker(action, payload, library=STANDS_IN, *, detached=True):
    """Run the search module in the library that supplied the worker."""
    return _start([sys.executable, "-B", "-m", "search", action, payload], library, detached=detached)


def _handed():
    return {name: getattr(search_snapshot, name) for name in search_snapshot.BOUNDS}


def launch(root, owner=None, began_with=None):
    """Start a process serving the project in `root` apart from the asker's own: a launcher is started that starts the
    serving process and ends at once, and is waited for, so the serving process stands in a session and process group
    of its own, out of the asker's job wherever the system allows, with no console and none of the asker's input or
    output, and its parent is gone, so no process tree walked from the asker by its parent links holds it. `owner` is a
    process it ends with; `began_with`, given by a test, the code of the search it is told it started with. Where
    `owner` is given and no longer alive, it starts nothing and stops, saying so, so a searcher its ended test left
    asks for no serving process that no owner's ending would end."""
    root = Path(root).resolve()
    owner_started = process_info.process_started(owner) if owner else None
    if owner and not owner_started:
        raise search_requirements.CannotSearch(f"{search_identity.SKILL}: the search's owner, process {owner}, has ended, so no process is started to serve it")
    folder = root / search_processes.PROCESS
    folder.mkdir(parents=True, exist_ok=True)
    given = {"root": str(root), "owner": owner, "owner_started": owner_started, "began_with": began_with, "bounds": _handed()}
    entry = served_code(root)
    library = entry.parents[1] if entry.name == "__main__.py" else entry.parent
    _worker("--launch", json.dumps(given), library).wait()


def dispose(root, project=None):
    """Dispose of the process serving the project in `root` -> whether one was up. It DELETEs the process's resource,
    which has the process stand down. It then waits for the process to end and to let go of every file it and its
    watcher held. It ends the process outright, by what its folder records, where anything but that process answers at
    its address, or where the search it ran has not finished STAND after the DELETE. It then marks the search the run
    record names as `mark_run` has it. `project` is the project's own folder where a test names the one it wrote; a
    dispose reads the serving folder of `root` either way."""
    root = Path(root).resolve()
    folder = root / search_processes.PROCESS
    address = search_records.read_address(folder)
    if not address or process_info.process_started(address["pid"]) != address["started"]:
        return False
    pid, started = address["pid"], address["started"]
    try:
        status, headers, _ = search_transport._request(address, "DELETE", f"/{search_snapshot.VERSION}/process")
        own = status == 202 and search_transport._names(headers, root, pid)
    except search_transport.ANSWERED_NOT:
        own = False
    if own:
        record = search_records.read_run(folder, pid) or {}
        running, since = record.get("search") if record.get("state") == search_processes.RUNNING else None, time.monotonic()
        while process_info.process_started(pid) == started:
            record = search_records.read_run(folder, pid) or {}
            still = running and record.get("search") == running and record.get("state") == search_processes.RUNNING
            if (still and time.monotonic() - since > search_snapshot.STAND) or time.monotonic() - since > search_snapshot.STAND + search_snapshot.KEEP + search_snapshot.LIVE:
                break
            time.sleep(0.05)
    if process_info.process_started(pid) == started:
        search_records._end_recorded(folder, address, disposed=True)
    if not search_records._wait_gone(address.get("watcher"), address.get("watcher_started"), 5):
        search_processes.end_outright(address.get("watcher"), address.get("watcher_started"))
    search_processes.released(pid, started)
    search_processes.released(address.get("watcher"), address.get("watcher_started"))
    return True
