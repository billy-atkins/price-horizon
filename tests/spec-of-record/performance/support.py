"""Shared access to the project fixtures and the screen's inventory digests."""
import hashlib
from pathlib import Path

import spec_text


def digest(body):
    return hashlib.sha256(body).hexdigest()


def fixtures(*names):
    snippets = {}
    for name in names:
        path = Path(spec_text.FIXTURES) / (name + ".md")
        records, errors = spec_text.fixtures_of(path.read_text(encoding="utf-8"))
        assert not errors, (path, errors)
        for row in records:
            assert row["key"] not in snippets, row["key"]
            snippets[row["key"]] = row["snippet"]
    return snippets
