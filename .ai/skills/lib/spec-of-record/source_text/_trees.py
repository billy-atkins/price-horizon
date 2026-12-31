"""Trees for spec text."""

from pathlib import Path
from pathlib import PurePosixPath
from . import _processes as spec_processes
import fnmatch
import os
import subprocess


class CommitTree:
    """A commit's files read through git in memory, a path of the tree as pathlib.Path gives one: the one reader a check
    reads a tree through, the working tree being a pathlib.Path, so every check runs over either tree and writes no
    file. A file's text is read as the working tree's is, its line endings made newlines."""

    def __init__(self, repo, commit="HEAD", rel="", store=None, run_git=None):
        self.repo, self.commit, self.rel = Path(repo), commit, rel
        if run_git is not None:
            self.run_git = run_git
        if store is None:
            out = self.run_git(["git", "ls-tree", "-r", "-z", commit], self.repo)
            files = {}
            for entry in out.decode("utf-8").split("\0"):
                if entry:
                    meta, path = entry.split("\t", 1)
                    if meta.split()[1] == "blob":
                        files[path] = meta.split()[2]
            dirs = {""} | {p.rsplit("/", 1)[0] for f in files for p in [f] if "/" in f}
            dirs |= {d.rsplit("/", i)[0] for d in list(dirs) for i in range(1, d.count("/") + 1)}
            store = {"files": files, "dirs": dirs, "blobs": {}}
        self.store = store

    @staticmethod
    def run_git(command, root, **kwargs):
        return subprocess.run(command, cwd=root, capture_output=True, check=True, **spec_processes.NO_WINDOW, **kwargs).stdout

    def _at(self, rel):
        node = object.__new__(type(self))
        node.repo, node.commit, node.rel, node.store = self.repo, self.commit, rel, self.store
        node.run_git = self.run_git
        return node

    def __truediv__(self, other):
        rel = posix_join(self.rel, str(other).replace("\\", "/"))
        return self._at(rel)

    def joinpath(self, *others):
        node = self
        for other in others:
            node = node / other
        return node

    @property
    def name(self):
        return PurePosixPath(self.rel).name

    @property
    def stem(self):
        return PurePosixPath(self.rel).stem

    @property
    def suffix(self):
        return PurePosixPath(self.rel).suffix

    @property
    def parts(self):
        return PurePosixPath(self.rel).parts

    @property
    def parent(self):
        return self._at(self.rel.rsplit("/", 1)[0] if "/" in self.rel else "")

    def as_posix(self):
        return self.rel

    def __str__(self):
        return f"{self.commit}:{self.rel}"

    __repr__ = __str__

    def __eq__(self, other):
        return isinstance(other, CommitTree) and (self.commit, self.rel) == (other.commit, other.rel)

    def __hash__(self):
        return hash((self.commit, self.rel))

    def __lt__(self, other):
        return self.rel < other.rel

    def resolve(self):
        return self

    def relative_to(self, other):
        base = other.rel if isinstance(other, CommitTree) else str(other)
        return PurePosixPath(self.rel).relative_to(base or ".")

    def is_relative_to(self, other):
        base = other.rel if isinstance(other, CommitTree) else str(other)
        return not base or self.rel == base or self.rel.startswith(base + "/")

    def is_file(self):
        return self.rel in self.store["files"]

    def is_dir(self):
        return self.rel in self.store["dirs"]

    def exists(self):
        return self.is_file() or self.is_dir()

    def _below(self):
        """Every file and directory under this one, as paths from the tree's root."""
        prefix = self.rel + "/" if self.rel else ""
        return sorted(p for p in self.store["files"].keys() | self.store["dirs"] if p and p.startswith(prefix))

    def iterdir(self):
        prefix = self.rel + "/" if self.rel else ""
        return [self._at(p) for p in self._below() if "/" not in p[len(prefix):]]

    def glob(self, pattern):
        prefix, steps = (self.rel + "/" if self.rel else ""), pattern.split("/")
        return [self._at(p) for p in self._below() if len(p[len(prefix):].split("/")) == len(steps)
                and all(fnmatch.fnmatchcase(s, g) for s, g in zip(p[len(prefix):].split("/"), steps))]

    def rglob(self, pattern):
        return [self._at(p) for p in self._below() if fnmatch.fnmatchcase(p.rsplit("/", 1)[-1], pattern)]

    def read_bytes(self):
        if not self.is_file():
            raise FileNotFoundError(str(self))
        blobs = self.store["blobs"]
        if not blobs:
            # every blob read in one call, as a check reads most of the tree
            shas = sorted(set(self.store["files"].values()))
            out = self.run_git(["git", "cat-file", "--batch"], self.repo, input="\n".join(shas).encode() + b"\n")
            at, loaded = 0, {}
            for sha in shas:
                end = out.find(b"\n", at)
                header = out[at:end].split() if end >= 0 else []
                if header == [sha.encode(), b"missing"]:
                    raise ValueError(f"Git reports object {sha} missing")
                if len(header) != 3 or header[:2] != [sha.encode(), b"blob"] or not header[2].isdigit():
                    raise ValueError(f"Git returned an invalid batch header for object {sha}")
                start = end + 1
                stop = start + int(header[2])
                if out[stop:stop + 1] != b"\n":
                    raise ValueError(f"Git returned incomplete content for object {sha}")
                loaded[sha] = out[start:stop]
                at = stop + 1
            blobs.update(loaded)
        return blobs[self.store["files"][self.rel]]

    def read_text(self, encoding="utf-8"):
        return self.read_bytes().decode(encoding).replace("\r\n", "\n").replace("\r", "\n")

    def tracked(self):
        """-> every file the commit holds, the tracked set a check of the working tree reads from git ls-files."""
        return set(self.store.get("tracked", self.store["files"]))


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report
def audit_read(operation, *args, **kwargs):
    """Retry a busy file at the operation that needs it. Never substitute an empty or cached input."""
    import errno
    import time
    for delay in (0.05, 0.2, None):
        try:
            return operation(*args, **kwargs)
        except OSError as error:
            if delay is None or not (isinstance(error, (PermissionError, BlockingIOError))
                                     or error.errno in (errno.EBUSY, errno.ETXTBSY)
                                     or getattr(error, "winerror", None) in (32, 33)):
                raise
            time.sleep(delay)


def posix_join(base, rel):
    """-> rel joined to base, a path from the tree's root, '.' and '..' folded."""
    out = [p for p in base.split("/") if p]
    for part in rel.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            out = out[:-1]
        else:
            out.append(part)
    return "/".join(out)


def file_inventory(root):
    """Return the tracked set and the complete visible set from one Git listing.
    The question mark marks an untracked path. NUL separators keep path spelling intact."""
    def has_repository():
        ceilings = {os.path.normcase(os.path.abspath(p))
                    for p in os.environ.get("GIT_CEILING_DIRECTORIES", "").split(os.pathsep) if p}
        folder = Path(root).resolve()
        for path in (folder, *folder.parents):
            if path != folder and os.path.normcase(str(path)) in ceilings:
                break
            if (path / ".git").exists():
                return True
        return False

    def inventory():
        try:
            result = subprocess.run(["git", "ls-files", "-t", "-z", "--cached", "--others", "--exclude-standard"],
                                    cwd=root, capture_output=True, **spec_processes.NO_WINDOW)
        except FileNotFoundError:
            if not has_repository():
                return None
            raise
        if not result.returncode:
            return result.stdout
        reason = result.stderr.decode("utf-8", "replace").strip()
        if "not a git repository" in reason.lower() and not has_repository():
            return None
        raise PermissionError(f"cannot list files in {root}: {reason}")

    output = audit_read(inventory)
    if output is None:
        return None, None
    held, listed = set(), set()
    for item in output.split(b"\0"):
        if item:
            path = os.fsdecode(item[2:])
            listed.add(path)
            if item[:1] != b"?":
                held.add(path)
    return held, listed


def tracked(root, others=False):
    """-> the set of files version control tracks under root, as paths from it, and with others the untracked files
    git does not ignore too, or None where root is under no version control: the commit's own files, for a commit's
    tree."""
    if isinstance(root, CommitTree):
        return set(root.store["files"]) if others else root.tracked()
    command = ["git", "ls-files"] + (["--cached", "--others", "--exclude-standard"] if others else [])
    try:
        out = subprocess.run(command, cwd=root, capture_output=True, text=True, check=True, **spec_processes.NO_WINDOW).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return set(out.split("\n")) - {""}


def as_root(root):
    """-> the tree a check reads: a CommitTree as it is, anything else the working tree at that path."""
    return root if isinstance(root, CommitTree) else Path(root).resolve()
