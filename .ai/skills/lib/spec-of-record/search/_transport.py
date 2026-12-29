"""Transport for search."""

from pathlib import Path
from . import _processes as search_processes
from . import _requirements as search_requirements
from . import _snapshot as search_snapshot
import http.server
import json
import os


# -- the service's requests, made over HTTP on the machine's own address

def _quoted(root):
    from urllib.parse import quote
    return quote(str(Path(root)), safe="")


def _request(address, method, path, body=None, timeout=None, headers=()):
    """-> (status, headers, the JSON body or None) of one request to the address, bearing its key. It raises
    TimeoutError where no answer comes within `timeout`, LIVE where none is given, and OSError, an HTTPException or a
    ValueError where anything but an answer in the service's form comes."""
    connection = http.client.HTTPConnection(address.get("host", "127.0.0.1"), int(address["port"]), timeout=search_snapshot.LIVE if timeout is None else timeout)
    try:
        sent = {"Authorization": "Bearer " + str(address["key"]), **dict(headers)}
        data = None if body is None else json.dumps(body).encode("utf-8")
        if data is not None:
            sent["Content-Type"] = "application/json"
        connection.request(method, path, body=data, headers=sent)
        answer = connection.getresponse()
        payload = answer.read()
        return answer.status, answer.headers, (json.loads(payload) if payload else None)
    finally:
        connection.close()


def _names(headers, root, pid):
    """Whether an answer names the project root and the process its folder records: the project's own process's."""
    return headers is not None and headers.get(search_processes.ROOT_HEADER) == _quoted(root) and headers.get(search_processes.PROCESS_HEADER) == str(pid)


def _retry(headers):
    try:
        return max(0.05, float(headers.get("Retry-After") or 1))
    except (TypeError, ValueError):
        return 1.0
ANSWERED_NOT = (OSError, http.client.HTTPException, ValueError)


# -- the routing of a search, decided from the folder its files stand in

def is_served(root, project=None):
    """-> whether a search of the files standing in `root` is sent to a serving process: where the folder is the
    project's own folder, `project` where a test names the project it wrote, else `home()`. It is decided from the
    folder alone, never from the project root it resolves to, so a worktree copy of the project, whose project root is
    the project's, is searched in its asker's own process."""
    served = Path(project).resolve() if project else search_requirements.home()
    return os.path.normcase(str(Path(root).resolve())) == os.path.normcase(str(served))
