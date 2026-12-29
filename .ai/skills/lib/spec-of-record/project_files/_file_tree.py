"""File tree for spec text."""

import project_scope
import source_text
from pathlib import Path
from . import _scope_paths as spec_scope_paths


class FileTree(source_text.CommitTree):
    """Files held in memory by their paths from the tree's root, a path of the tree as CommitTree gives one: what the
    audit reads a folder's files into once, and what a test hands a check in place of a folder. `files` maps each path to
    its text or its bytes; `tracked`, the files version control tracks, is every file where none is given."""

    def __init__(self, files, tracked=None):
        data = {p: (t.encode("utf-8") if isinstance(t, str) else t) for p, t in files.items()}
        dirs = {""}
        for p in data:
            parts = p.split("/")
            dirs |= {"/".join(parts[:i]) for i in range(1, len(parts))}
        self.repo, self.commit, self.rel = None, "files", ""
        self.store = {"files": {p: p for p in data}, "dirs": dirs, "blobs": data,
                      "tracked": set(data) if tracked is None else set(tracked)}

    @classmethod
    def of_folder(cls, root):
        """Read tracked and unignored files, or the unpacked project. Stack exclusions need no content."""
        root = Path(root)
        held, listed = source_text.file_inventory(root)
        tree = spec_scope_paths.scope_tree(root)
        if listed is None:
            listed = {p for _, p in project_scope.files_under(root, root, (project_scope.SCRATCH_SPACE,), tree.excluded_from_code)}
        files = {}
        for p in sorted(listed):
            if tree.excluded_from_code(p):
                continue
            try:
                files[p] = source_text.audit_read((root / p).read_bytes)
            except FileNotFoundError:
                continue  # listed by version control and gone from the working tree
        return cls(files, held if held is not None else set(files))

    def read_bytes(self):
        self.store.setdefault("reads", set()).add(self.rel)
        return super().read_bytes()

    def __str__(self):
        return self.rel

    __repr__ = __str__
