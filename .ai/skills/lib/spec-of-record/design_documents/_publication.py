"""Publish a complete revision only against its original bytes."""

from contextlib import contextmanager
from difflib import SequenceMatcher
import os
from pathlib import Path
import tempfile

import design_evidence


def original_lines(raw, new):
    """Retain the terminators of unchanged lines and of corresponding replacement lines."""
    old = raw.splitlines(keepends=True)
    clean = [line.removesuffix("\n").removesuffix("\r") for line in old]
    endings = [line[len(value):] for line, value in zip(old, clean)]
    default = next((ending for ending in endings if ending), "\n")
    fresh = new.replace("\r\n", "\n").split("\n")
    final = fresh[-1] == ""
    if final:
        fresh.pop()
    output = []
    left = 0
    while left < min(len(clean), len(fresh)) and clean[left] == fresh[left]:
        left += 1
    right = 0
    while right < min(len(clean), len(fresh)) - left and clean[-1 - right] == fresh[-1 - right]:
        right += 1
    end, after = len(clean) - right, len(fresh) - right
    groups = [(0, left, 0, left)]
    groups.extend((i + left, j + left, a + left, b + left) for _, i, j, a, b in
                  SequenceMatcher(None, clean[left:end], fresh[left:after], autojunk=False).get_opcodes())
    groups.append((end, len(clean), after, len(fresh)))
    for i, j, a, b in groups:
        for n in range(a, b):
            at = i + n - a
            ending = endings[at] if at < j else default
            output.append(fresh[n] + ((ending or default) if final or n + 1 < len(fresh) else ""))
    return "".join(output).encode("utf-8")


def unchanged(path, expected):
    try:
        actual = path.read_bytes()
    except FileNotFoundError:
        actual = None
    if actual != expected:
        raise design_evidence.ResearchError("changed since reading " + str(path))


@contextmanager
def publication_turn(design):
    """Serialize the read checks and replacement. Process exit releases the turn, even on interruption."""
    folder = design_evidence.design_folder(design).resolve() / "scratch"
    folder.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        # Exclusive creation and deletion on last close keep the same owner through release.
        fd = os.open(folder / "publishing", os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_TEMPORARY)
    else:
        # A directory lock has no file to unlink while a second writer is acquiring the turn.
        import fcntl
        fd = os.open(folder, os.O_RDONLY)
    try:
        if os.name != "nt":
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        lock = design_evidence.publication_turn(design)
        try:
            yield
        finally:
            lock.free()
    finally:
        os.close(fd)


def publish(design, path, before, data, inputs=(), condition=None):
    """Use one turn across the design, including its reports and the evidence behind the edit."""
    with publication_turn(design):
        if path.resolve() == design.resolve() and design_evidence.directed_at(design):
            raise design_evidence.ResearchError("the plan is frozen")
        _publish(path, before, data, inputs, condition)


def _publish(path, before, data, inputs, condition):
    temp = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink() or path.resolve() != path.absolute():
            raise design_evidence.ResearchError("indirect destination " + str(path))
        if before != data:
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
                temp = Path(stream.name)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            if before is not None:
                temp.chmod(path.stat().st_mode)
        for source, expected in inputs:
            unchanged(source, expected)
        if condition is not None and not condition():
            raise design_evidence.ResearchError('the inputs changed before publication')
        unchanged(path, before)
        if temp and before is None:
            os.link(temp, path)
        elif temp:
            temp.replace(path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)
