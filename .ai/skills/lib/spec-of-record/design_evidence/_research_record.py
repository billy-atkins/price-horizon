"""The detailed part of a frame, stored once per distinct reading in its design's folder."""

from . import _part_span
from . import _vocabulary
from pathlib import Path
import hashlib
import re

import reading
import record_types


class ResearchError(ValueError):
    """The requested reading of a frame cannot be established."""


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
LABEL = "**Research file:** "
AREA = "### " + _vocabulary.AREAS


def bounds(text):
    """Only the two research sections at their declared position can move."""
    heads = [h for h in reading.headings(text) if h.level == 3 and h.lineage[0] == "The Design Frame"]
    titles = [h.title for h in heads]
    if titles not in [list(_vocabulary.FRAME), *[["Scope", _vocabulary.AREAS, title, "Approach", "Frame Outcomes"]
                                                for title in _vocabulary.CARRIED_FORWARD]]:
        raise ResearchError("expected one Assessed Areas section before Approach and at most one reuse section")
    lines = text.split("\n")
    return tuple(sum(len(line) + 1 for line in lines[:h.line - 1]) for h in (heads[1], heads[-2]))


def owner(text):
    end = next((n for _, n in _part_span.level_two(text)), None)
    header = text.splitlines()[:end]
    first = next((n for n, line in enumerate(header) if record_types.opens_key(line)), len(header))
    if first == len(header):
        raise ResearchError("missing design header")
    block, _ = record_types.read_block(header, first, 0, len(header))
    fields = {f["key"]: str(record_types.value_of(f)).strip() for f in block}
    name = fields.get("Name", "")
    if not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ResearchError("expected a design name for its research")
    skill = _vocabulary.CODE_PLANS if fields.get("Scope") == "code" else "design-specs"
    return Path(".ai/tmp") / skill / name


def location(text, key):
    if not re.fullmatch("[0-9a-f]{64}", key):
        raise ResearchError("expected a research file identifier")
    path = owner(text) / "research" / (key + ".md")
    if path.resolve() != Path.cwd().resolve() / path:
        raise ResearchError("research must stay in the design's own folder")
    return path


def has_pointer(text):
    """Recognize the field at the left margin outside examples."""
    return LABEL in text and any(line.text.startswith(LABEL) and line.stands_in != reading.FENCED
                                 for line in reading.lines(text))


def identity(body):
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area
def split_record(text):
    """Return the compact text, immutable destination and the original sections, including authored reasons."""
    start, end = bounds(text)
    body = text[start:end]
    if has_pointer(body) or not body.startswith(AREA + "\n"):
        raise ResearchError("expected complete inline research")
    key = identity(body)
    return text[:start] + AREA + "\n\n" + LABEL + key + "\n\n" + text[end:], location(text, key), body


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder
def record_of(text):
    """Resolve only the identifier at the frame's own position. Never follow a supplied path."""
    if LABEL not in text:
        return None
    frame = _part_span.section(text, "The Design Frame") or ""
    if not has_pointer(frame):
        return None
    start, end = bounds(text)
    part = text[start:end]
    key = part.partition(LABEL)[2].strip()
    if part != AREA + "\n\n" + LABEL + key + "\n\n":
        raise ResearchError("a research file and inline evidence cannot both supply the frame")
    path = location(text, key)
    try:
        body = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeError) as error:
        raise ResearchError("cannot read research " + path.as_posix()) from error
    if identity(body) != key or has_pointer(body):
        raise ResearchError("research changed at " + path.as_posix())
    whole = text[:start] + body + text[end:]
    if bounds(whole) != (start, start + len(body)) or not body.startswith(AREA + "\n"):
        raise ResearchError("incomplete research at " + path.as_posix())
    return whole, path, body


def expanded(text):
    record = record_of(text)
    return record[0] if record else text


def frame_parts(text):
    return _part_span.frame_parts(expanded(text))
