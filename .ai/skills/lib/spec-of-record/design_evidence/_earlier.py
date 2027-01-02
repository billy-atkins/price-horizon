"""The project as it stood before a design's changes, for every check of applied work.

Under version control that is the last commit. The canon has a design's work judged the same without it, so in a project
with no version control, or with no commit yet, the copy that project_files finds stands in for that commit. A check
asks `before` for the earlier files and never asks which of the two it was given."""

from . import _with_version as design_with_version
from pathlib import Path
import project_files
import spec_text
import difflib
import functools
import re
import shutil
import subprocess

# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
# the copy's folder in a design's folder, and the file naming the Revision taken over a folder of kept files, by which a
# later run tells which files still stand as they were
APPLYING_COPY, KEPT_REVISION = project_files.APPLYING_COPY, project_files.KEPT_REVISION
copy_folders, is_kept = project_files.copy_folders, project_files.is_kept


def last_commit(root):
    """-> the last commit's hash, or None where the project has no version control or no commit yet."""
    try:
        found = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], capture_output=True, text=True, cwd=root, **spec_text.NO_WINDOW)
    except FileNotFoundError:
        return None
    return found.stdout.strip() if found.returncode == 0 and found.stdout.strip() else None


def git_changes(root=None):
    """-> [(status, path)] for each file git reports changed against the last commit, a new untracked one among
    them, both ends of a rename and the destination of a copy. Return None without version control."""
    try:
        found = subprocess.run(["git", "status", "--porcelain=v1", "-uall", "-z"], cwd=root,
                               capture_output=True, text=True, encoding="utf-8", errors="surrogateescape", **spec_text.NO_WINDOW)
    except FileNotFoundError:
        return None
    if found.returncode:
        return None
    return _status_paths(found.stdout)


def _status_paths(output):
    """Git -z places the destination first, then the source without a status."""
    records = iter(output.split("\0"))
    changes = []
    for entry in records:
        if len(entry) <= 3:
            continue
        status = entry[:2]
        changes.append((status, entry[3:]))
        if "R" in status or "C" in status:
            source = next(records, None)
            if source and "R" in status:
                changes.append(("D " if status[0] == "R" else " D", source))
    return changes


# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def revision_paths(root):
    """-> the files a Revision is taken over: the operative and fixture files."""
    import search
    return sorted(set(search.listed(root, root)) | set(search.listed(root, root, spec_text.FIXTURE)))


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def _project_files(root):
    """-> {path: file} for each standing file the copy keeps: every file of the project but the working files and what
    the stack excludes."""
    return {path: Path(root) / path for path in sorted(project_files.project_paths(root)[1])
            if not spec_text.is_working_file(path) and (Path(root) / path).is_file()}


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
class Earlier:
    """One comparison for every check of applied work. `tree` reads the earlier files, a CommitTree of the last commit
    or a FileTree of the copy. `commit` is the last commit, or None where the copy serves, and `folder` is then the
    copy's. `name` is what a check's output calls the earlier files."""

    def __init__(self, root, commit=None, folder=None):
        self.root, self.commit, self.folder = Path(root), commit, folder
        self.name = "the last commit" if commit else "the copy kept as the design first applied"

    @functools.cached_property
    def _texts(self):
        """-> {path: the kept file} for each file the copy holds, asked only where there is no last commit."""
        return project_files.copied_files(self.folder)

    @functools.cached_property
    def tree(self):
        if self.commit:
            return spec_text.CommitTree(self.root, self.commit)
        return project_files.copy_tree(self.folder)

    def text(self, path):
        """-> a file's earlier text, or None where it did not stand."""
        if self.commit:
            shown = subprocess.run(["git", "show", f"{self.commit}:{path}"], capture_output=True, cwd=self.root, **spec_text.NO_WINDOW)
            raw = shown.stdout if shown.returncode == 0 else None
        else:
            raw = spec_text.audit_read(self._texts[path].read_bytes) if path in self._texts else None
        return None if raw is None else raw.decode("utf-8", "replace").replace("\r\n", "\n")

    def changes(self):
        """-> [(status, path)] for each file added, changed or removed since, in the form git_changes gives."""
        if self.commit:
            return git_changes(self.root) or []
        now = _project_files(self.root)
        if not project_files.others_folder(self.folder).is_dir():
            # an older copy holds only the files a Revision is taken over, and tells no other file's change
            now = {path: now[path] for path in now.keys() & set(revision_paths(self.root))}
        out = []
        for path in sorted(self._texts.keys() | now.keys()):
            if path not in self._texts:
                out.append(("??", path))
            elif path not in now:
                out.append((" D", path))
            elif spec_text.audit_read(self._texts[path].read_bytes) != spec_text.audit_read(now[path].read_bytes):
                out.append((" M", path))
        return out

    def lines(self, path):
        """-> (the lines the work changed or cut before, the lines it added): Git's own diff where there is a
        commit, and difflib's over the two texts otherwise."""
        text = (self.root / path).read_text(encoding="utf-8", errors="replace")
        length = len(text.split("\n"))
        whole = set(range(1, length + 1))
        if self.commit:
            diff = subprocess.run(["git", "diff", "-U0", "--no-color", self.commit, "--", path], capture_output=True,
                                  text=True, encoding="utf-8", errors="replace", cwd=self.root, **spec_text.NO_WINDOW).stdout
            if not diff:  # a file git does not yet track: every line is the change's
                return whole, set(whole)
            spans = [(int(m.group(1)), int(m.group(2) or 1)) for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", diff, re.M)]
        else:
            old = self.text(path)
            if old is None:
                return whole, set(whole)
            spans = [(b1 + 1, b2 - b1) if b2 > b1 else (b1, 0) for op, _, _, b1, b2 in
                     difflib.SequenceMatcher(None, old.splitlines(), text.splitlines(), autojunk=False).get_opcodes() if op != "equal"]
        changed, added = set(), set()
        for start, count in spans:
            added |= set(range(start, start + count))
            # a deletion is given the line before it, and it stands before the line after
            changed |= set(range(start, start + count)) if count else {min(start + 1, length)}
        return changed, added


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def keep_others(root, folder):
    """In a project with no last commit, copy every file but those a Revision is taken over, the working files and what the stack excludes."""
    beside, held = project_files.others_folder(folder), set(revision_paths(root))
    beside.mkdir(parents=True, exist_ok=True)
    for path, file in _project_files(root).items():
        if path not in held:
            (beside / path).parent.mkdir(parents=True, exist_ok=True)
            spec_text.audit_read(shutil.copyfile, file, beside / path)


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def drop(folder):
    """Remove a copy standing in for a last commit, whole or cut short."""
    for held in copy_folders(folder):
        shutil.rmtree(held, ignore_errors=True)


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def _standing_copy(root, design):
    """-> the folder of the copy standing in for the last commit: the design's own, or that of the unfinished design
    whose changes stand in the project."""
    own = design_with_version.design_folder(Path(design)) / APPLYING_COPY if design is not None else None
    return own if own and is_kept(own) else project_files.standing_copy(root)


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def before(root, design=None):
    """-> the Earlier of the changes standing in the files, or None where there is neither a last commit nor a copy.
    The copy is that of the design whose changes stand, which may be another than the design asked for."""
    commit = last_commit(root)
    if commit:
        return Earlier(root, commit=commit)
    folder = _standing_copy(root, design)
    return Earlier(root, folder=folder) if folder else None


# @canon-spec: specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks
def searches_earlier(root, kept):
    """-> whether a search reads the earlier files: kept changes stand, and a last commit or a copy holds what stood
    before them."""
    return bool(kept) and before(root) is not None
