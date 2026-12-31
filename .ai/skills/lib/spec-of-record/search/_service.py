"""Service for search."""

import process_info
from pathlib import Path
from . import _clients as search_clients
from . import _identity as search_identity
from . import _install_model as search_install_model
from . import _launch as search_launch
from . import _models as search_models
from . import _processes as search_processes
from . import _records as search_records
from . import _requirements as search_requirements
from . import _snapshot as search_snapshot
from . import _transport as search_transport
import collections
import hmac
import http.server
import json
import os
import re
import secrets
import socketserver
import threading
import time


def watch(root, pid, started, owner=None, owner_started=None):
    """The watcher, a small process the serving process starts beside it as it takes the serving lock. While the
    serving process lives, it ends it outright where its `owner`, given by a test, has ended, marking the search its
    run record names as ended by a dispose, as the owner's teardown would have disposed of it, and where that search
    began more than RUN ago and has not ended, marking it run past RUN, whatever the search holds of the serving
    process's own interpreter and whether or not any searcher waits on it. Either way it removes the address the
    process wrote, as the process does at its own ending. It ends as the serving process ends."""
    folder = Path(root) / search_processes.PROCESS
    while process_info.process_started(pid) == started:
        record = search_records.read_run(folder, pid) or {}
        owner_gone = bool(owner) and process_info.process_started(owner) != owner_started
        if owner_gone or (record.get("state") == search_processes.RUNNING and time.time() - record.get("began", 0) > search_snapshot.RUN):
            search_records.mark_run(folder, pid, disposed=owner_gone)
            search_processes.end_outright(pid, started)
            search_records.forget_address(folder, pid)
            return 0
        time.sleep(max(0.05, min(1.0, search_snapshot.RUN / 10)))
    return 0


# -- the serving process

class _Listening(http.server.ThreadingHTTPServer):
    """The service's listener on the machine's own address, at the port the system gives it free."""
    allow_reuse_address = False
    daemon_threads = True

    def server_bind(self):
        socketserver.TCPServer.server_bind(self)   # no name of the machine looked up
        self.server_name, self.server_port = self.server_address[:2]


class _Answering(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *args):
        pass

    def do_GET(self):
        self.server.service.answer(self, "GET")

    def do_POST(self):
        self.server.service.answer(self, "POST")

    def do_DELETE(self):
        self.server.service.answer(self, "DELETE")


class Service:
    """The serving process's state, which its threads share under one condition: its state (starting, idle, searching,
    standing down, ended), its one queue in the order searches arrive, each search's status, and the search running."""

    def __init__(self, root, began_with, owner, owner_started):
        self.root, self.folder = root, root / search_processes.PROCESS
        self.me, self.started, self.since = os.getpid(), process_info.process_started(os.getpid()), time.monotonic()
        self.began_with, self.owner, self.owner_started = began_with, owner, owner_started
        self.key, self.state, self.cond = secrets.token_urlsafe(32), "starting", threading.Condition()
        self.queue, self.items, self.keys, self.running, self.last = collections.deque(), {}, {}, None, time.monotonic()

    def live(self):
        return {"root": str(self.root), "pid": self.me, "started": self.started, "state": self.state, "version": search_snapshot.VERSION,
                "held": len(self.queue) + (1 if self.running else 0), "loads": search_models.MODEL_LOADS, "threads": search_requirements.model_threads()}

    def answer(self, handler, method):
        """Answer one request: each answer names the project root and the process, and a request without the key is
        refused as unauthorized."""
        try:
            status, body, headers = self._answered(handler, method)
            data = b"" if body is None else json.dumps(body).encode("utf-8")
            handler.send_response(status)
            handler.send_header(search_processes.ROOT_HEADER, search_transport._quoted(self.root))
            handler.send_header(search_processes.PROCESS_HEADER, str(self.me))
            for name, value in headers:
                handler.send_header(name, value)
            if data:
                handler.send_header("Content-Type", "application/json")
            handler.send_header("Content-Length", str(len(data)))
            handler.end_headers()
            handler.wfile.write(data)
        except (ConnectionError, OSError):
            pass

    def _answered(self, handler, method):
        if not hmac.compare_digest(handler.headers.get("Authorization", ""), "Bearer " + self.key):
            return 401, {"error": "a request bears the key the process wrote beside its address"}, [("WWW-Authenticate", "Bearer")]
        length = int(handler.headers.get("Content-Length") or 0)
        try:
            body = json.loads(handler.rfile.read(length)) if length else None
        except ValueError:
            body = None
        parts = [p for p in handler.path.split("?")[0].split("/") if p]
        if method == "GET" and parts == ["health", "live"]:
            with self.cond:
                return 200, self.live(), []
        if method == "GET" and parts == ["health", "ready"]:
            with self.cond:
                state = self.state
            if state in ("idle", "searching"):
                return 200, {"state": state}, []
            return 503, {"state": state}, [("Retry-After", "0" if state == "starting" else "1")]
        if not parts or not re.fullmatch(r"v\d+", parts[0]):
            return 404, {"error": "no such resource"}, []
        if method == "POST" and parts[1:] == ["searches"]:
            # the search's own code is weighed as each search is requested, before the version it names
            try:
                changed = search_identity.code_reading() != self.began_with
                if isinstance(body, dict) and body.get("generation"):
                    changed |= body["generation"] != os.environ.get("SPEC_OF_RECORD_GENERATION")
            except OSError:
                changed = True
            if changed:
                self.stand_down()
                return 503, {"error": "the search's own code changed under the process, which stands down"}, [("Retry-After", "1")]
        if parts[0] != search_snapshot.VERSION:
            return 404, {"error": f"the version `{parts[0]}` is not served: this process serves `{search_snapshot.VERSION}`"}, []
        if method == "POST" and parts[1:] == ["searches"]:
            return self._accept(body, handler.headers.get("Idempotency-Key"))
        if len(parts) == 3 and parts[1] == "searches" and method == "GET":
            return self._status(parts[2], handler.headers.get("Prefer", ""))
        if len(parts) == 3 and parts[1] == "searches" and method == "DELETE":
            with self.cond:
                held = self.items.pop(parts[2], None)
                self.cond.notify_all()
            return (204, None, []) if held else (410, {"error": "no such status, deleted or expired"}, [])
        if method == "DELETE" and parts[1:] == ["process"]:
            self.stand_down()
            return 202, {"state": "standing down"}, []
        return 404, {"error": "no such resource"}, []

    def _accept(self, body, key):
        with self.cond:
            if self.state not in ("idle", "searching"):
                return 503, {"state": self.state}, [("Retry-After", "0" if self.state == "starting" else "1")]
            search = self.keys.get(key) if key else None
            if search not in self.items:
                if not isinstance(body, dict) or body.get("call") not in search_processes.CALLS:
                    return 400, {"error": "no search the service makes"}, []
                search = secrets.token_hex(8)
                self.items[search] = {"state": "queued", "body": body, "set": None}
                if key:
                    self.keys[key] = search
                self.queue.append(search)
                self.state = "searching"
                self.cond.notify_all()
            state = self.items[search]["state"]
        return 202, {"state": state}, [("Location", f"/{search_snapshot.VERSION}/searches/{search}"), ("Retry-After", "1")]

    def _status(self, search, prefer):
        """Reading a status changes nothing: it is waited on, up to what the request prefers, while the search is
        queued or running."""
        asked = re.search(r"wait=(\d+(?:\.\d+)?)", prefer)
        until = time.monotonic() + min(float(asked.group(1)) if asked else 0.0, search_snapshot.LIVE)
        with self.cond:
            while search in self.items and self.items[search]["state"] in ("queued", search_processes.RUNNING) and time.monotonic() < until:
                self.cond.wait(until - time.monotonic())
            item = self.items.get(search)
            if item is None:
                return 410, {"error": "no such status, deleted or expired"}, []
            if item["state"] in ("queued", search_processes.RUNNING):
                return 202, {"state": item["state"]}, [("Retry-After", "1")]
            return 200, {"state": item["state"], **item.get("outcome", {})}, []

    def stand_down(self):
        """Stand down, on a change of code or a dispose: answer that it is not ready and accept no search, withdraw
        each search queued behind the one it runs, and finish that one."""
        with self.cond:
            if self.state in ("standing down", "ended"):
                return
            self.state = "standing down"
            for search in self.queue:
                self.items[search].update(state="withdrawn", set=time.monotonic())
                self.items[search].pop("body", None)
            self.queue.clear()
            self.cond.notify_all()

    def work(self):
        """The one queue processor: it runs the searches first in, first out, one at a time, recording in its run
        record which search it runs and when it began it, and marking it ended there as it ends."""
        while True:
            with self.cond:
                while not self.queue and self.state != "ended":
                    self.cond.wait(0.5)
                if self.state == "ended":
                    return
                search = self.queue.popleft()
                item = self.items[search]
                item["state"], self.running = search_processes.RUNNING, search
                self.cond.notify_all()
            body, began = item.pop("body"), time.time()
            record = {"pid": self.me, "started": self.started, "search": search, "asked": _described(body), "began": began, "state": search_processes.RUNNING}
            try:
                search_records._write_json(search_records._run_record(self.folder, self.me), record)
            except OSError:
                pass
            try:
                value, commit = search_clients._searched(self.root, body.get("search") or {}, body["call"], body.get("args") or [], body.get("kwargs") or {})
                state, outcome = "answered", {"answer": dict(search_clients._value_data(value), commit=commit)}
            except Exception as error:
                state, outcome = "failed", {"error": search_clients._error_data(error)}
            ended = time.time()
            try:
                search_records._write_json(search_records._run_record(self.folder, self.me), dict(record, state=search_processes.ENDED, ended=ended))
            except OSError:
                pass
            outcome["served"] = {"process": self.me, "began": began, "ended": ended, "threads": search_requirements.model_threads(), "loads": search_models.MODEL_LOADS}
            with self.cond:
                item.update(state=state, outcome=outcome, set=time.monotonic())
                self.running, self.last = None, time.monotonic()
                if self.state == "searching" and not self.queue:
                    self.state = "idle"
                self.cond.notify_all()

    def tend(self):
        """-> why the process ends, once it should: its owner ended; standing down, or idle IDLE after its last
        search, with no search held and no status kept. Each status finished or withdrawn is let go KEEP after it was
        set, and each run record of a process gone is deleted once KEEP has passed since this one started."""
        now = time.monotonic()
        if self.owner and process_info.process_started(self.owner) != self.owner_started:
            return "owner"
        with self.cond:
            for search, item in list(self.items.items()):
                if item["set"] is not None and now - item["set"] > search_snapshot.KEEP:
                    del self.items[search]
            kept = sum(1 for item in self.items.values() if item["set"] is not None)
            held = len(self.queue) + (1 if self.running else 0)
            if held == 0 and kept == 0 and self.state == "standing down":
                return "stood down"
            if held == 0 and kept == 0 and self.state == "idle" and now - self.last > search_snapshot.IDLE:
                return "idle"
        if now - self.since > search_snapshot.KEEP:
            for path in self.folder.glob("run-*.json"):
                held = search_records._read_json(path) or {}
                if held.get("pid") != self.me and process_info.process_started(held.get("pid")) != held.get("started"):
                    try:
                        path.unlink()
                    except OSError:
                        pass
        return None


def _described(body):
    """-> a few words saying which search a request asked, for a run record's reader."""
    args = [a for a in body.get("args") or [] if a]
    return f"{body.get('call')} {json.dumps(args)[:200]} over `{(body.get('search') or {}).get('target') or search_identity.CURRENT_OPERATIVE}`"


def start_watcher(root, pid, started, owner=None, owner_started=None):
    """Start the watcher of the serving process `pid`, working from the folder holding the search's code, never from
    the serving folder -> the watcher's process."""
    given = {"root": str(root), "pid": pid, "started": started, "owner": owner,
             "owner_started": owner_started, "bounds": search_launch._handed()}
    return search_launch._worker("--watch", json.dumps(given), detached=False)


def serve(root, owner=None, owner_started=None, began_with=None):
    """The serving process over the project in `root`.

    Election: it takes the project's serving lock in PROCESS, the operating system's, freed if it dies, and holds it for
    its whole life, ending as soon as it finds another live process's address written, waiting for the lock while none
    is, and ending READY after it started without taking it. Holding it, it starts its watcher (`watch`), and before it
    loads anything it listens on 127.0.0.1 at the port the system gives it free and writes that address, a key it made,
    its process id and when it started in PROCESS. Where it fails before it is ready, or is not ready READY after it
    started, it writes why in PROCESS, deletes its address and ends.

    It answers the liveness and readiness checks apart from its queue processor, takes each search into its one queue
    and runs them one at a time (`Service.work`) over the code it started with, `began_with` where a test names other,
    filing and finding each kept answer under that reading alone. It loads the model on the first search needing a
    vector and keeps it. Whenever no search runs, it holds no file of the scratch space open. It ends IDLE after its
    last search, once stood down, and as soon as `owner`, where given, ends, deleting its address as it ends."""

    root = Path(root).resolve()
    folder = root / search_processes.PROCESS
    folder.mkdir(parents=True, exist_ok=True)
    me, since, lock = os.getpid(), time.monotonic(), search_records.FileLock(folder / search_processes.SERVING_LOCK)
    while not lock.take(wait=False):
        other = search_records.read_address(folder)
        if other and other["pid"] != me and process_info.process_started(other["pid"]) == other["started"]:
            return 0
        if time.monotonic() - since > search_snapshot.READY or (owner and process_info.process_started(owner) != owner_started):
            return 0
        time.sleep(0.05)
    service = Service(root, began_with, owner, owner_started)

    def ended(code):
        with service.cond:
            service.state = "ended"
            service.cond.notify_all()
        search_records.forget_address(folder, me)
        lock.free()
        os._exit(code)

    try:
        watcher = start_watcher(root, me, service.started, owner, owner_started)
        listening = _Listening(("127.0.0.1", 0), _Answering)
        listening.service = service
        threading.Thread(target=listening.serve_forever, kwargs={"poll_interval": 0.2}, daemon=True).start()
        search_records._write_json(folder / search_processes.ADDRESS, {"host": "127.0.0.1", "port": listening.server_address[1], "key": service.key, "pid": me,
                                       "started": service.started, "root": str(root), "watcher": watcher.pid, "watcher_started": process_info.process_started(watcher.pid)})
        search_identity._OWN_READING = service.began_with = began_with or search_identity.code_reading()
        search_install_model.check_requirements(root)
        if time.monotonic() - since > search_snapshot.READY:
            raise TimeoutError(f"it was not ready within {search_snapshot.READY} seconds of its start")
        with service.cond:
            if service.state == "starting":
                service.state, service.last = "idle", time.monotonic()
        threading.Thread(target=service.work, daemon=True).start()
    except BaseException as error:
        try:
            (folder / search_processes.FAILURE).write_text(f"the process {me} failed before it was ready: {type(error).__name__}: {error}\n", encoding="utf-8", newline="\n")
        except OSError:
            pass
        ended(1)
    while True:
        time.sleep(0.1)
        why = service.tend()
        watcher.poll()
        if why:
            if why == "owner":
                search_records.mark_run(folder, me, disposed=True)
            else:
                try:
                    search_records._run_record(folder, me).unlink()
                except OSError:
                    pass
            ended(0)


def internal(argv):
    """The serving process's own steps, run by this script as a process of its own: --launch, which starts the serving
    process and ends at once; --serve, the serving process; and --watch, its watcher. Each is given what it serves and
    the bounds its starter holds."""
    if len(argv) != 2 or argv[0] not in ("--launch", "--serve", "--watch"):
        return 2
    given = json.loads(argv[1])
    for name, value in (given.get("bounds") or {}).items():
        if name in search_snapshot.BOUNDS:
            setattr(search_snapshot, name, value)
    if argv[0] == "--launch":
        search_launch._worker("--serve", argv[1])
        return 0
    if argv[0] == "--serve":
        return serve(given["root"], owner=given.get("owner"), owner_started=given.get("owner_started"), began_with=given.get("began_with"))
    return watch(given["root"], given["pid"], given["started"], given.get("owner"), given.get("owner_started"))
