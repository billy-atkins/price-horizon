"""With version for design documents."""

from . import _forms as design_forms
from . import _vocabulary as design_vocabulary
import re

APPLYING_COPY = "applying.files"


# @canon-spec specs/methodology/working-files/design-document/designs-version.md § The Design's Version
def with_version(text, version):
    """-> a design's text with its header's Version set to version, the field added right after its Name where it holds
    none, and left out at 0.1.0, its default."""
    head = design_forms.header_text(text)
    rest = text[len(head):]
    if version == design_vocabulary.version_text(design_vocabulary.FIRST_VERSION):
        head = re.sub(r"( \\)?\n\*\*Version:\*\* \S+( \\)?$", lambda m: m.group(2) or "", head, count=1, flags=re.M)
    elif re.search(r"^\*\*Version:\*\* ", head, re.M):
        head = re.sub(r"^(\*\*Version:\*\* )\S+", lambda m: m.group(1) + version, head, count=1, flags=re.M)
    else:
        head = re.sub(r"^(\*\*Name:\*\* [^\n]*?)( \\)?$", lambda m: m.group(1) + " \\\n**Version:** " + version + (m.group(2) or ""),
                      head, count=1, flags=re.M)
    return head + rest
LOG_RULE = "specs/methodology/working-files/design-log-entry.md § Design Log Entry"


# @canon-spec specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
def design_folder(design):
    """-> a design's folder of working files, `.ai/tmp/<skill-name>/<design>/`."""
    return design.parents[2] / "tmp" / design.parent.name / design.stem
