"""Clients for search."""

import process_info
from pathlib import Path
from . import _identity as search_identity
from . import _index as search_index
from . import _install_model as search_install_model
from . import _launch as search_launch
from . import _models as search_models
from . import _processes as search_processes
from . import _records as search_records
from . import _requirements as search_requirements
from . import _results as search_results
from . import _snapshot as search_snapshot
from . import _transport as search_transport
import os
import re
import secrets
import time


def search_of(root, target=search_identity.CURRENT_OPERATIVE, commit=None, paths=None, project=None, owner=None, cover=None, scratch=None,
              verify_contents=False, quiet=True):
    """-> what answers a search over the files standing in `root`, the SDK's one entry for every caller: a `Served`
    requesting each search of the project's serving process where `root` is the project's own folder (`is_served`),
    else a `Local`, searching in the asker's own process under that folder's search lock. `owner`, given by a test,
    is the process a serving process the SDK starts ends with; `cover` and `scratch`, given by a test, reach a search
    in the asker's process alone."""
    if search_transport.is_served(root, project):
        if cover is not None or scratch is not None:
            raise ValueError("a search of the project's own folder covers the project's files in its own scratch space")
        return Served(root, target, commit, paths, owner=owner, verify_contents=verify_contents)
    return Local(root, target, commit, paths, cover=cover, scratch=scratch, verify_contents=verify_contents, quiet=quiet)


class Searcher:
    """A search over one project's files and one target, as the SDK gives it: each search method of `Search`, and
    `snapshot_code`, asked of whatever answers it. Nothing stays open between calls."""

    def __init__(self, root, target=search_identity.CURRENT_OPERATIVE, commit=None, paths=None, verify_contents=False):
        self.root = Path(root).resolve()
        self.target, self.commit, self.named = target or search_identity.CURRENT_OPERATIVE, commit, bool(commit)
        self.paths = [p.replace("\\", "/").strip("/") for p in paths or []]
        self.verify_contents = verify_contents

    def _given(self):
        return {"target": self.target, "commit": self.commit if self.named else None, "paths": self.paths or None,
                "verify_contents": bool(self.verify_contents)}

    def citers(self, citation, narrowed=None):
        return self._call("citers", [citation, narrowed])

    def cited_sections(self, narrowed=None):
        return self._call("cited_sections", [narrowed])

    def lines(self, citation, narrowed=None):
        return self._call("lines", [citation, narrowed])

    def terms(self, term, narrowed=None, exact=False):
        return self._call("terms", [term, narrowed], {"exact": exact})

    def code_structure(self, structure, name, narrowed=None):
        return self._call("code_structure", [structure, name, narrowed])

    def pattern(self, expression, narrowed=None):
        return self._call("pattern", [expression, narrowed])

    def meaning(self, passage, narrowed=None, limit=None, start=None):
        return self._call("meaning", [passage, narrowed], {"limit": limit, "start": start})

    def snapshot_code(self):
        return self._call("snapshot_code")

    def close(self):
        """Nothing stays open between calls, so nothing is closed."""

    def _answered(self, value, commit):
        if not self.named:
            self.commit = commit
        return value


def _searched(root, given, call, args=(), kwargs=None, cover=None, scratch=None, quiet=True, locked=False):
    """-> (what one search gives, the commit it read): a `Search` opened over the target given, asked one call, and
    closed, so nothing of the scratch space stays open once it answers."""
    if call not in search_processes.CALLS:
        raise ValueError(f"no search `{call}`: a search is one of {', '.join(search_processes.CALLS)}")
    search = search_index.Search(root, cover=cover, scratch=scratch, quiet=quiet, target=given.get("target") or search_identity.CURRENT_OPERATIVE, commit=given.get("commit"),
                    paths=given.get("paths"), verify_contents=bool(given.get("verify_contents")), locked=locked)
    try:
        value = search.snapshot_code() if call == "snapshot_code" else getattr(search, call)(*args, **(kwargs or {}))
        return value, search.commit
    finally:
        search.close()


class Local(Searcher):
    """A search of a copy of the project's files, a worktree copy among them, or of a project a test wrote: each
    call runs in its asker's own process, holding that folder's search lock while it runs, taken once the search has
    passed its checks of what it requires and of the commit it was given, so searches of one such folder made at once
    wait their turn and none fails on its index."""

    def __init__(self, root, target=search_identity.CURRENT_OPERATIVE, commit=None, paths=None, cover=None, scratch=None, verify_contents=False, quiet=True):
        super().__init__(root, target, commit, paths, verify_contents)
        self.cover, self.scratch, self.quiet = cover, scratch, quiet

    def _call(self, call, args=(), kwargs=None):
        return self._answered(*_searched(self.root, self._given(), call, args, kwargs, self.cover, self.scratch, self.quiet, locked=True))


# -- a search's result and its error, carried between the serving process and its searcher

def _carried(item):
    return {"place": [item.path, item.lineage, item.key, item.first, item.last, item.stands, item.apart]} if isinstance(item, search_results.Place) else {"text": str(item)}


def _uncarried(item):
    return search_results.Place(*item["place"]) if "place" in item else item["text"]


def _value_data(value):
    if not isinstance(value, search_results.Result):
        return {"value": value}
    return {"result": {"coverage": value.coverage, "kind": value.kind, "query": value.query, "narrowed": value.narrowed, "run_as": value.run_as, "completeness": value.completeness,
                       "places": [_carried(p) for p in value.places], "notes": [_carried(n) for n in value.notes], "target": value.target,
                       "commit": value.commit, "last_commit": value.last_commit, "apply_copy": value.apply_copy, "snapshot": value.snapshot, "operative": value.operative,
                       "names_nothing": value.names_nothing, "kept": value.kept, "exact": value.exact, "part": list(value.part) if value.part else None,
                       "name": value.name or value.key()}}


def _value_of(data):
    if "result" not in data:
        return data.get("value")
    held = data["result"]
    result = search_results.Result(held["kind"], held["query"], held["narrowed"], held["run_as"], held["completeness"], [_uncarried(p) for p in held["places"]],
                    [_uncarried(n) for n in held["notes"]], target=held["target"], commit=held["commit"], part=tuple(held["part"]) if held["part"] else None,
                    names_nothing=held["names_nothing"], exact=held["exact"])
    result.coverage = held.get("coverage", "unverified")
    result.last_commit, result.snapshot, result.operative, result.kept, result.name = held["last_commit"], held["snapshot"], held["operative"], held["kept"], held["name"]
    result.apply_copy = held.get("apply_copy", False)
    if result.name != result.key():
        raise ValueError("Served result content or coverage does not match its key")
    return result


def _error_data(error):
    kind = ("requirements" if isinstance(error, search_models.MissingRequirements) else "cannot" if isinstance(error, search_requirements.CannotSearch)
            else "pattern" if isinstance(error, re.error) else "refused" if isinstance(error, ValueError) else "failed")
    return {"kind": kind, "said": str(error) if kind != "failed" else f"{type(error).__name__}: {error}"}


def _raised(error):
    """Raise again the error a search raised in the serving process, as the kind of error it was."""
    kinds = {"requirements": search_models.MissingRequirements, "cannot": search_requirements.CannotSearch, "refused": ValueError, "pattern": re.error}
    said = error.get("said", "")
    if error.get("kind") not in kinds:
        said = f"{search_identity.SKILL}: the search failed in the process serving it: {said}"
    raise kinds.get(error.get("kind"), RuntimeError)(said)


# -- the SDK's client of the serving process

class Served(Searcher):
    """Each search method of `Search`, and `snapshot_code`, requested of the project's serving process.

    Up: it reads the address in PROCESS and asks the liveness and the readiness checks. An answer is the project's own
    process's only where it names the project root and the process PROCESS records. Where no address is written, or
    anything else answers at it, a refusal among it, or it is silent past LIVE while the run record names no search
    begun within RUN that still runs, the address is one left by a process gone: it ends outright the process PROCESS
    records where that process is the one alive, then starts a process through a launcher (`launch`) and waits up to
    READY for a ready one, starting no other in that time. A live process not ready, or silent while a search it began
    within RUN runs, is waited on, counting nothing.

    Search: it POSTs the search and polls its status until it answers, however long the searches ahead take. Where a
    POST is answered 503 or the status withdrawn it goes back to Up and requests the search again. Where the process
    is lost, it reads the lost process's run record at once, as `mark_run` has a search's ending recorded: its search
    run past RUN stops and says why; its search named as running is counted against it, TRIES such losses stopping
    it; every other is requested again with nothing counted. STARTS starts that never serve stop it too, saying what
    the last process to fail wrote. Its reply is the result, or the error the search raised, raised again here."""

    def __init__(self, root, target=search_identity.CURRENT_OPERATIVE, commit=None, paths=None, owner=None, verify_contents=False):
        super().__init__(root, target, commit, paths, verify_contents)
        self.owner, self.folder, self._checked = owner, self.root / search_processes.PROCESS, False

    def _call(self, call, args=(), kwargs=None):
        if not self._checked:
            # what the search requires is asked here before any process is started, so a search lacking it stops at once
            search_install_model.check_requirements(self.root)
            self._checked = True
        body = {"call": call, "args": list(args), "kwargs": kwargs or {}, "search": self._given(),
                "generation": os.environ.get("SPEC_OF_RECORD_GENERATION")}
        losses, starts, key = 0, {"count": 0, "at": None, "first": None}, secrets.token_hex(16)
        while True:
            address = self._up(starts)
            try:
                status, headers, data = search_transport._request(address, "POST", f"/{search_snapshot.VERSION}/searches", body, headers={"Idempotency-Key": key})
            except search_transport.ANSWERED_NOT:
                continue   # what answers at the address is weighed again by Up
            if not search_transport._names(headers, self.root, address["pid"]):
                continue
            if status == 503:
                time.sleep(search_transport._retry(headers))
                continue
            if status == 404:
                raise search_processes.NotServed(f"{search_identity.SKILL}: the process serving the project does not serve the version `{search_snapshot.VERSION}` of the search's service, "
                                f"though it serves the search's code as the project's files hold it: {(data or {}).get('error', '')}")
            if status != 202 or not headers.get("Location"):
                raise search_processes.NotServed(f"{search_identity.SKILL}: the process serving the project answered the search with {status}: {(data or {}).get('error', '')}")
            location = headers["Location"]
            how, data = self._await(address, location)
            if how == "done":
                self._let_go(address, location)
                if data.get("state") == "failed":
                    _raised(data.get("error", {}))
                value = _value_of(data["answer"])
                if isinstance(value, search_results.Result):
                    value.served = data.get("served")
                return self._answered(value, data["answer"].get("commit", data.get("commit")))
            if how == "withdrawn":
                self._let_go(address, location)
            else:
                # the process is lost: its run record, read at once, says how the search ended
                record, search = search_records.read_run(self.folder, address["pid"]) or {}, location.rsplit("/", 1)[-1]
                if record.get("search") == search:
                    past = record.get("state") == search_processes.RUN_PAST or (record.get("state") == search_processes.RUNNING and time.time() - record.get("began", 0) > search_snapshot.RUN)
                    if past:
                        raise search_processes.NotServed(f"{search_identity.SKILL}: the search ran past {search_snapshot.RUN} seconds, the most one search may run, so its process was ended and it is not sent again: {record.get('asked', '')}")
                    if record.get("state") == search_processes.RUNNING:
                        losses += 1
                        if losses >= search_snapshot.TRIES:
                            raise search_processes.NotServed(f"{search_identity.SKILL}: the process running the search was lost {losses} times while it ran it, so it is not sent again: {record.get('asked', '')}")
            key = secrets.token_hex(16)

    def _probe(self, address):
        """-> (what answers at the address, the seconds to wait before asking again)."""
        status = headers = None
        for path in ("/health/live", "/health/ready"):
            try:
                status, headers, _ = search_transport._request(address, "GET", path)
            except TimeoutError:
                return (search_processes.BUSY, 0) if self._busy(address) else (search_processes.GONE, 0)
            except search_transport.ANSWERED_NOT:
                return search_processes.GONE, 0
            if not search_transport._names(headers, self.root, address["pid"]) or (path == "/health/live" and status != 200):
                return search_processes.GONE, 0
        if status == 200:
            return search_processes.READY_NOW, 0
        return (search_processes.NOT_READY, search_transport._retry(headers)) if status == 503 else (search_processes.GONE, 0)

    def _busy(self, address):
        """Whether a silent process is busy: the process its folder records is alive, and its run record names a search
        it began within RUN that still runs, as a search holding the interpreter's lock through one long match keeps
        it silent."""
        if process_info.process_started(address["pid"]) != address["started"]:
            return False
        record = search_records.read_run(self.folder, address["pid"]) or {}
        return record.get("state") == search_processes.RUNNING and time.time() - record.get("began", 0) <= search_snapshot.RUN

    def _up(self, starts):
        """-> the address of the project's own process once it is ready, a process started where none is up."""
        while True:
            address = search_records.read_address(self.folder)
            verdict, wait = self._probe(address) if address else (search_processes.GONE, 0)
            if verdict == search_processes.READY_NOW:
                starts["at"] = None   # the start served, so it is no start that never served
                return address
            if verdict in (search_processes.NOT_READY, search_processes.BUSY):
                time.sleep(min(wait or 0.2, search_snapshot.LIVE))
                continue
            if starts["at"] is not None and time.monotonic() - starts["at"] < search_snapshot.READY:
                time.sleep(0.05)
                continue
            if starts["at"] is not None:
                starts["count"], starts["at"] = starts["count"] + 1, None
                if starts["count"] >= search_snapshot.STARTS:
                    raise search_processes.NotServed(self._never_served(starts))
            search_records._end_recorded(self.folder, address)
            starts["first"] = starts["first"] or time.time()
            search_launch.launch(self.root, owner=self.owner)
            starts["at"] = time.monotonic()

    def _never_served(self, starts):
        said = ""
        try:
            if (self.folder / search_processes.FAILURE).stat().st_mtime >= starts["first"] - 1:
                said = (self.folder / search_processes.FAILURE).read_text(encoding="utf-8").strip()
        except OSError:
            pass
        return (f"{search_identity.SKILL}: no process came to serve the project's searches: {starts['count']} were started, and none was ready within {search_snapshot.READY} seconds of its start. "
                + (f"The last to fail wrote: {said}" if said else "None wrote why it failed."))

    def _await(self, address, location):
        """-> ("done", the status), ("withdrawn", None) or ("lost", None): the status polled until the search ends,
        each poll asking the process to wait for its end up to POLL seconds."""
        wait = max(0, min(search_snapshot.POLL, search_snapshot.LIVE - 1))
        while True:
            try:
                status, headers, data = search_transport._request(address, "GET", location, timeout=search_snapshot.LIVE + wait, headers={"Prefer": f"wait={wait}"})
            except search_transport.ANSWERED_NOT:
                if self._probe(address)[0] == search_processes.GONE:
                    return "lost", None
                time.sleep(0.05)
                continue
            if not search_transport._names(headers, self.root, address["pid"]):
                return "lost", None
            if status == 202:
                if not wait:
                    time.sleep(min(search_transport._retry(headers), 0.2))
                continue
            if status == 200:
                return ("withdrawn", None) if (data or {}).get("state") == "withdrawn" else ("done", data or {})
            if status == 404:
                raise search_processes.NotServed(f"{search_identity.SKILL}: the process serving the project does not serve the version `{search_snapshot.VERSION}` of the search's service")
            return "lost", None   # its status is gone

    def _let_go(self, address, location):
        try:
            search_transport._request(address, "DELETE", location)
        except search_transport.ANSWERED_NOT:
            pass
