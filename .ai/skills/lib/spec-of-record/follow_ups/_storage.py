"""Storage for follow-ups."""

import follow_up_items
from contextlib import contextmanager
from pathlib import Path
import os
import tempfile


def load():
    return follow_up_items.PATH.read_bytes() if follow_up_items.PATH.exists() else None


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@contextmanager
def exclusive_write(expected):
    follow_up_items.PATH.parent.mkdir(exist_ok=True)
    lock = follow_up_items.PATH.with_suffix(".md.lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError("follow-up write in progress, read again before retrying") from None
    try:
        if follow_up_items.revision(load()) != expected:
            raise ValueError("list changed, read it again")
        yield
    finally:
        lock.unlink()


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def save(data, expected):
    with tempfile.NamedTemporaryFile(dir=follow_up_items.PATH.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.close()
            if follow_up_items.revision(load()) != expected:
                raise ValueError("list changed, read it again")
            os.replace(temp, follow_up_items.PATH)
        finally:
            stream.close()
            temp.unlink(missing_ok=True)
