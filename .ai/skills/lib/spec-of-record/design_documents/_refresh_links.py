"""Refresh links for design documents."""

import design_evidence
from pathlib import Path
import spec_text
import citation_links
import subprocess


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def refresh_links(value):
    """--refresh-links: writes and refreshes each reference's link in the files a person reads; -> 0."""
    root = Path(value).resolve()
    if value == ".":
        # run from anywhere in the repository, the links are written over the whole of it
        found = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, **spec_text.NO_WINDOW)
        root = Path(found.stdout.strip()) if found.returncode == 0 else root
    changed = citation_links.refresh_tree(root)
    design_evidence.report("refresh-links", [])
    print("%d files changed" % len(changed))
    return 0
