"""Workspace for design documents."""

from . import _earlier as design_earlier
from . import _forms as design_forms
from pathlib import Path
import spec_text
import subprocess


def repo_root():
    try:
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, **spec_text.NO_WINDOW)
    except FileNotFoundError:  # no git on the machine
        return Path.cwd()
    return Path(found.stdout.strip()) if found.returncode == 0 else Path.cwd()


def is_applying(design_text):
    """Whether a design's own Status, its header's, reads applying."""
    return dict(design_forms.opening_fields(design_forms.header_text(design_text))).get("Status") == "applying"


def uncommitted_changes(root):
    """The project's changes against the files before a design's, the last commit or, without one, the copy kept for the
    design whose changes stand: the files added and removed and both ends of a rename among them, a file version control
    ignores left out; none where nothing kept those files."""
    # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
    # without version control there is no list of changes to ask for, so the files are compared with the copy
    earlier = design_earlier.before(root)
    return sorted({path for _, path in earlier.changes()}) if earlier else []


def kept_changes(root, design_text):
    """-> the paths the project holds changed against the files before a design's changes, where the design is not
    applying, so its reading is of those files, as the canon has a send-back's reading made while kept changes stand;
    else none. While a design is applying, the changes are its apply's own writing: a reading of the files takes them
    as they stand, and a reading of the plan's references alone takes the earlier files, which check_cited_headings
    asks for itself."""
    return [] if is_applying(design_text) else uncommitted_changes(root)
