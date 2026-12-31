"""Destination records for design documents."""

import follow_up_items
from . import _forms as design_forms
from . import _sections as design_sections
from . import _vocabulary as design_vocabulary
import spec_text


# @canon-spec: specs/methodology/working-files/design-log-entry.md § Design Log Entry § What an Activity Records
def valued_activities():
    """-> {kind: whether its Activity holds a value}, from the canon's table of what each kind's Activity records."""
    header, rows = design_sections.canon_table((design_vocabulary.LOG_HOME[0], "Design Log Entry § What an Activity Records"), "Entry Kind", "Value")
    at = header.index("Value")
    return {row[0].strip("`"): row[at] != "none" for row in rows}


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def destination_records(design, destination):
    """Read only the named record, using the source design's naming convention."""
    parent = design.parent
    found = {}
    for folder in parent.parent.iterdir():
        if folder.name not in ("design-specs", "implement-specs"):
            continue
        for path in folder.glob("*.md"):
            if path != design and design_forms.rename(path.stem, folder.name, parent.name) == destination:
                found["design-spawned"] = spec_text.read(path)
    follow = parent.parent.parent / "follow-ups.md"
    if follow.is_file():
        matches = [item for item in follow_up_items.read_items(follow) if item.name == destination]
        if len(matches) == 1:
            found["follow-up-logged"] = follow_up_items.item_revision(matches[0])
    return found
