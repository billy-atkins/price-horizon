"""Items for follow-ups."""

from dataclasses import dataclass
from pathlib import Path
import hashlib
import re
import reading


# @canon-spec: specs/methodology/working-files/follow-up.md § A Follow-up
PATH = Path(".ai/follow-ups.md")
PRIORITIES = ("High", "Medium", "Low")
STATES = ("not-started", "in-progress")
CITATION = "/specs/methodology/working-files/follow-up.md#a-follow-up"
HEADER = f"# Follow-ups\n\nOptional work recorded under [A Follow-up]({CITATION}).\n\n"
FIELDS = ("status", "category", "location")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FLAGS = (("--show-follow-ups",), ("--check-follow-ups",), ("--add-follow-up",),
         ("--update-follow-up",), ("--delete-follow-up",))


@dataclass
class Item:
    name: str
    priority: str
    line: int
    end: int
    values: dict
    text: str
    body_line: int


def revision(data):
    return "missing" if data is None else hashlib.sha256(data).hexdigest()


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def fence_errors(text):
    return [f"{PATH}:{block.opens}: close the Markdown code fence before the next entry"
            for block in reading.blocks(text) if not block.closed]


def read_items(path):
    # Hash exactly the same Markdown bytes as the editor, including links and CRLF.
    return parse(path.read_bytes().decode("utf-8"))[0]


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def parse(text):
    """Keep the original source spans so an edit never rewrites a neighboring item."""
    lines = text.splitlines(keepends=True)
    headings = reading.headings(text)
    errors, items, names, groups = fence_errors(text), [], set(), {}
    priority = None

    def error(line, detail):
        errors.append(f"{PATH}:{line}: {detail}")

    first = next((h.line - 1 for h in headings if h.level in (2, 3)), len(lines))
    if not lines or lines[0].strip() != "# Follow-ups":
        error(1, "start with # Follow-ups")
    link = re.compile(r"(?<![!\\])\[[^\]\n]+\]\(" + re.escape(CITATION) + r"\)")
    if not any(l.indent < 4 and not l.fenced and link.search(reading.SPAN.sub("", l.text))
               for l in reading.lines("".join(lines[:first]))):
        error(2, f"cite [A Follow-up]({CITATION}) in the introduction")
    for i, h in enumerate(headings):
        if h.level == 1 and h.line == 1:
            continue
        end = headings[i + 1].line - 1 if i + 1 < len(headings) else len(lines)
        if h.level == 2:
            priority = h.title
            if priority not in PRIORITIES or priority in groups or any(
                    PRIORITIES.index(p) > PRIORITIES.index(priority) for p in groups):
                error(h.line, "use each priority at most once in High, Medium, Low order")
            else:
                groups[priority] = h.line - 1
            if "".join(lines[h.line:end]).strip():
                error(h.line + 1, "start the entry with ### name")
            continue
        if h.level != 3:
            error(h.line, "use only priority and item headings below the title")
            continue
        if priority not in PRIORITIES:
            error(h.line, "put the item under High, Medium or Low")
        if not SLUG.fullmatch(h.title) or h.title in names:
            error(h.line, "give the entry a unique kebab-case name")
        names.add(h.title)
        values = {}
        fields = []
        pos = h.line
        while pos < end:
            if not lines[pos].strip():
                pos += 1
                continue
            if reading.lines(text)[pos].kind == reading.INDENTED:
                break
            match = re.fullmatch(r"\*\*([^*]+):\*\*\s*(.*)", lines[pos].strip())
            if not match:
                break
            key, value = match.groups()
            fields.append(key)
            values[key.lower()] = value.removesuffix("\\").strip()
            pos += 1
        if fields != ["Status", "Category", "Location"]:
            error(h.line, "use Status, Category, Location once each in that order")
        for key in FIELDS:
            if not values.get(key):
                error(h.line, f"supply a nonempty {key.title()}")
        if values.get("status") not in STATES:
            error(h.line, "set Status to not-started or in-progress")
        values["body"] = "".join(lines[pos:end]).rstrip("\r\n")
        if not values["body"].strip():
            error(h.line, "describe the work in the body")
        if ".ai/tmp/" in values["body"].replace("\\", "/"):
            error(pos + 1, "replace temporary report paths with lasting context")
        items.append(Item(h.title, priority, h.line, end, values, "".join(lines[h.line - 1:end]), pos + 1))
    return items, groups, errors


# @canon-spec: specs/methodology/working-files/follow-up.md § A Follow-up
def body_starts(text):
    """Zero-based starts of independent bodies, including those opening with a list."""
    if not text.startswith("# Follow-ups") or text.partition("\n")[0].rstrip() != "# Follow-ups":
        return ()
    items, _, _ = parse(text)
    return tuple(item.body_line - 1 for item in items if item.values["body"])
