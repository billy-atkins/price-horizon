"""Paths for languages."""

import project_scope
import source_text
from contextlib import contextmanager
from pathlib import Path
import os
import re
import subprocess
import tempfile


def application_path(rel):
    path = Path(rel)
    return (not rel.startswith(("specs/", "tests/spec-of-record/"))
            and not any(part in project_scope.IGNORED for part in path.parts[:-1])
            and not re.search(r"\.(?:min|generated|g)\.", path.name))


def application_paths(root, paths):
    """Filter language evidence independently of the formal inventory. A commit already omits submodule contents."""
    from functools import cache

    @cache
    def owned(directory):
        if directory == root:
            return True
        return (directory != directory.parent and not directory.is_symlink()
                and not (directory / ".git").exists() and owned(directory.parent))

    for rel in paths:
        if not application_path(rel):
            continue
        if isinstance(root, Path):
            path = root / rel
            if path.is_symlink() or not owned(path.parent):
                continue
        yield rel


def provisional_source(rel):
    if not application_path(rel):
        return False
    path = Path(rel)
    return path.suffix.lower() in project_scope.TEST_DEFINITIONS or path.suffix.lower() in project_scope.CODE or bool(project_scope.variant(rel))


def candidates(root):
    """Provisional application evidence only. Formal code checks keep their own boundaries."""
    for base, folders, files in os.walk(root):
        folders[:] = [d for d in folders if d not in project_scope.IGNORED and not (Path(base) / d / ".git").exists()]
        for filename in files:
            path = Path(base) / filename
            rel = path.relative_to(root).as_posix()
            if not path.is_symlink() and provisional_source(rel):
                yield rel


def under_git(root):
    """Respect the same discovery ceiling as Git, including for a checkout inside another repository."""
    ceilings = {os.path.normcase(os.path.abspath(c))
                for c in os.environ.get("GIT_CEILING_DIRECTORIES", "").split(os.pathsep) if c}
    folder = os.path.abspath(root)
    while not os.path.exists(os.path.join(folder, ".git")):
        parent = os.path.dirname(folder)
        if parent == folder or os.path.normcase(parent) in ceilings:
            return False
        folder = parent
    return True


@contextmanager
def ignore_rules(root):
    """Apply the project's ignore files even when it was unpacked without a repository."""

    def git(args, data=None, allowed=(0,)):
        try:
            answer = subprocess.run(["git", *args], cwd=root, **source_text.NO_WINDOW,
                                    input=data, capture_output=True)
        except OSError as error:
            raise RuntimeError(f"Cannot run Git to read ignore rules. Check Git on PATH: {error}") from error
        if answer.returncode not in allowed:
            raise RuntimeError(answer.stderr.decode(errors="replace") or f"Git exited with {answer.returncode}")
        return answer.stdout

    with tempfile.TemporaryDirectory() as scratch:
        args = ["check-ignore", "-z", "--stdin"]
        if not under_git(root):
            git(["init", "-q", "--bare", scratch])
            args = [f"--git-dir={scratch}", f"--work-tree={root}", *args, "--no-index"]

        def ignored(paths):
            data = ("\0".join(paths) + "\0").encode()
            return {p.rstrip("/") for p in git(args, data, (0, 1)).decode().split("\0") if p}

        yield ignored


def project_paths(root):
    if not isinstance(root, Path):
        # A commit supplies its own tracked inventory, independent of today's ignore files.
        return sorted(rel for rel in root.store["files"] if provisional_source(rel))
    paths = list(candidates(root))
    if not paths:
        return []
    with ignore_rules(root) as ignored:
        return sorted(set(paths) - ignored(paths))
