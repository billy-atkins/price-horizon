"""Preferences for languages."""

import project_scope
from pathlib import Path
import hashlib
import json
import os
import re
import runtime


def preference_path(root):
    identity = os.path.normcase(str(Path(root).resolve()))
    return runtime.home() / "projects" / (hashlib.sha256(identity.encode()).hexdigest() + ".json")


def manual(root):
    path = preference_path(root)
    if not path.is_file():
        return set()
    return set(json.loads(path.read_text(encoding="utf-8"))).difference(project_scope.TEST_DEFINITIONS.values())


def change(root, add, remove):
    path = preference_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_suffix(".lock")
    with lock.open("x") as handle:
        try:
            added, removed = set(map(project_scope.canonical, add)), set(map(project_scope.canonical, remove))
            if added.intersection(project_scope.TEST_DEFINITIONS.values()):
                raise ValueError("Gherkin defines tests. Select the language implementing their steps.")
            if not all(re.fullmatch(r"[a-z0-9_+-]+", item) for item in added | removed):
                raise ValueError("Expected a parser name")
            selected = (manual(root) | added) - removed
            runtime.atomic_write(path, json.dumps(sorted(selected)))
        finally:
            handle.close()
            lock.unlink()
