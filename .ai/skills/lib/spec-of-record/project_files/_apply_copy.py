"""The copy of a project's files standing in for its last commit, where the project has none.

Under version control the last commit holds the files as they stood before a design's changes. A project without version
control, or with no commit yet, has no such record. There the design script keeps a copy in the design's folder at the
design's first apply. Every reader of the earlier files finds that copy here, the search among them."""

import hashlib
import re
from pathlib import Path

import source_text
from . import _file_tree as spec_file_tree

# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
# the copy's folder in a design's folder, and the file in it naming the Revision taken over the copy, written last
APPLYING_COPY, KEPT_REVISION = "applying.files", ".revision"

# @canon-spec: specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through
# the states ending a design, whose copy then stands in for nothing
ENDED = ("complete", "abandoned")


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def others_folder(folder):
    """-> the folder beside a copy holding the project's files outside Spec of Record's scope. The copy's own files are
    the ones its Revision is taken over."""
    folder = Path(folder)
    return folder.with_name(folder.name + ".others")


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def copy_folders(folder):
    """-> the folders a copy's files stand in."""
    return Path(folder), others_folder(folder)


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def is_kept(folder):
    """-> whether a copy stands whole: the file naming its Revision is written last."""
    return (Path(folder) / KEPT_REVISION).is_file()


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def copied_files(folder):
    """-> {path in the project: the kept file} for each file a copy holds."""
    return {f.relative_to(held).as_posix(): f for held in copy_folders(folder)
            for f in held.rglob("*") if f.is_file() and f != Path(folder) / KEPT_REVISION}


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def copy_tree(folder):
    """-> the copy's files as a tree read like a commit's, each file named by a digest of its content as git names a
    commit's, so a reader keeping what it read tells a file that changed. Nothing is written in the copy."""
    held = {path: source_text.audit_read(f.read_bytes) for path, f in copied_files(folder).items()}
    tree = spec_file_tree.FileTree(held)
    if held:
        names = {path: hashlib.sha256(data).hexdigest() for path, data in held.items()}
        tree.store["files"], tree.store["blobs"] = names, {names[path]: data for path, data in held.items()}
    return tree


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
def standing_copy(root):
    """-> the folder of the copy of the unfinished design whose changes stand in the project, or None. A project
    without version control holds one design's changes at a time."""
    for marker in sorted((Path(root) / ".ai/tmp").glob("*/*/%s/%s" % (APPLYING_COPY, KEPT_REVISION))):
        folder = marker.parents[1]
        document = Path(root) / ".ai/plans" / folder.parent.name / (folder.name + ".md")
        if document.is_file():
            status = re.search(r"^\*\*Status:\*\* ([\w-]+)", document.read_text(encoding="utf-8"), re.M)
            if not status or status.group(1) not in ENDED:
                return marker.parent
    return None
