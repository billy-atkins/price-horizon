"""Publish a complete revision only against its original bytes."""

from contextlib import contextmanager
import os
from pathlib import Path
import tempfile

import design_evidence
import format_directives


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def original_lines(raw, new):
    """Encode a revision as the formatting rule delivers script-written text: LF, a protected ending kept."""
    return format_directives.revision(raw, new)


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
