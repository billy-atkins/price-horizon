"""Read and edit the project's Markdown to-do list."""
import argparse
import hashlib
import json
import os
import re
import tempfile
from contextlib import contextmanager, nullcontext
from dataclasses import dataclass
from pathlib import Path

import reading

# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up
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


def revision(data):
    return "missing" if data is None else hashlib.sha256(data).hexdigest()


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def fence_errors(text):
    return [f"{PATH}:{block.opens}: close the Markdown code fence before the next entry"
            for block in reading.blocks(text) if not block.closed]


def read_items(path):
    # Hash exactly the same Markdown bytes as the editor, including links and CRLF.
    return parse(path.read_bytes().decode("utf-8"))[0]


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def parse(text):
    """Keep the original source spans so an edit never rewrites a neighbouring item."""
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
        values["body"] = "".join(lines[pos:end]).strip()
        if not values["body"]:
            error(h.line, "describe the work in the body")
        if ".ai/tmp/" in values["body"].replace("\\", "/"):
            error(pos + 1, "replace temporary report paths with lasting context")
        items.append(Item(h.title, priority, h.line, end, values, "".join(lines[h.line - 1:end])))
    return items, groups, errors


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def select(items, name, line=None):
    found = [item for item in items if item.name == name and (line is None or item.line == line)]
    if len(found) != 1:
        raise ValueError(f"expected one item named {name!r}, found {len(found)}. Check the name and heading line")
    return found[0]


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def render(name, priority, values, nl):
    if priority not in PRIORITIES or not SLUG.fullmatch(name):
        raise ValueError("supply a kebab-case name and a High, Medium or Low priority")
    if any(not isinstance(values.get(k), str) or not values[k].strip() for k in (*FIELDS, "body")):
        raise ValueError("supply status, category, location and body")
    if any(len(values[k].splitlines()) != 1 for k in FIELDS):
        raise ValueError("each field must fit on one line")
    body = values["body"].replace("\r\n", "\n").strip()
    if fence_errors(body):
        raise ValueError("close the Markdown code fence in the proposed body")
    if reading.headings(body) or "\r" in body or re.match(r"\*\*[^*]+:\*\*", body):
        raise ValueError("use prose without extra headings or fields in the body")
    fields = " \\\n".join(f"**{key.title()}:** {values[key].strip()}" for key in FIELDS)
    return f"### {name}\n\n{fields}\n\n{body}\n\n".replace("\n", nl)


def insert(text, priority, entry, nl):
    _, groups, _ = parse(text)
    lines = text.splitlines(keepends=True)
    later = PRIORITIES[PRIORITIES.index(priority) + 1:]
    at = min((groups[p] for p in later if p in groups), default=len(lines))
    prefix = "".join(lines[:at])
    if prefix and not prefix.endswith(nl):
        prefix += nl
    if prefix and not prefix.endswith(nl * 2):
        prefix += nl
    heading = "" if priority in groups else f"## {priority}{nl}{nl}"
    return prefix + heading + entry + "".join(lines[at:])


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def edit(text, args):
    # A malformed fence makes the end of an entry unreliable even for a deletion.
    nl = "\r\n" if "\r\n" in text else "\n"
    if args.close_fence_before is not None:
        at = args.close_fence_before
        blocks = [b for b in reading.blocks(text) if not b.closed]
        lines = text.splitlines(keepends=True)
        if (args.update_follow_up != "" or len(blocks) != 1
                or not blocks[0].opens < at <= len(lines) + 1):
            raise ValueError("use an update with a line after the unclosed fence")
        block = blocks[0]
        before = "".join(lines[:at - 1])
        if not before.endswith("\n"):
            before += nl
        text = before + block.before + block.char * block.length + nl + "".join(lines[at - 1:])
        for patch in args.repair:
            if isinstance(patch, dict) and isinstance(patch.get("line"), int) and patch["line"] >= at:
                patch["line"] += 1
    errors = fence_errors(text)
    if errors:
        raise ValueError("\n".join(errors))
    items, _, _ = parse(text)
    lines = text.splitlines(keepends=True)
    changes, additions = {}, []
    patches = list(args.repair)
    values = {k: getattr(args, k) for k in (*FIELDS, "priority", "body", "rename") if getattr(args, k) is not None}
    if args.add_follow_up:
        if args.line or args.rename or values.get("status", STATES[0]) != STATES[0]:
            raise ValueError("new items start not-started and take their own name")
        values["status"] = STATES[0]
        priority = values.pop("priority", None)
        additions.append((priority, render(args.add_follow_up, priority, values, nl)))
    elif args.delete_follow_up:
        if values:
            raise ValueError("delete takes no replacement fields")
        item = select(items, args.delete_follow_up, args.line)
        changes[item.line] = (item.end, "")
    elif args.update_follow_up:
        patches.append(dict(values, name=args.update_follow_up, line=args.line))
    for patch in patches:
        if not isinstance(patch, dict) or set(patch) - {"name", "line", "rename", "priority", "body", *FIELDS}:
            raise ValueError("use only named item fields in each repair")
        item = select(items, patch.get("name"), patch.get("line"))
        if item.line in changes:
            raise ValueError("target each item once")
        priority = patch.get("priority", item.priority)
        name = patch.get("rename", item.name)
        updated = {k: patch.get(k, item.values.get(k)) for k in (*FIELDS, "body")}
        entry = render(name, priority, updated, nl)
        if priority != item.priority:
            additions.append((priority, entry))
            entry = ""
        changes[item.line] = (item.end, entry)
    for start, (end, entry) in sorted(changes.items(), reverse=True):
        lines[start - 1:end] = [entry]
    text = "".join(lines)
    if args.fix_header:
        end = next((h.line - 1 for h in reading.headings(text) if h.level in (2, 3)), len(text.splitlines()))
        text = HEADER.replace("\n", nl) + "".join(text.splitlines(keepends=True)[end:])
    for priority, entry in additions:
        text = insert(text, priority, entry, nl)
    return text


def mentions(item, work):
    pattern = r"(?<![\w-])" + re.escape(work) + r"(?![\w-])"
    return bool(work) and any(re.search(pattern, line.text) for line in reading.lines(item.values["body"]) if not line.fenced)


def item_revision(item):
    return revision((item.priority + "\n" + item.text.rstrip()).encode())


# @canon-spec specs/methodology/working-files/design-log-entry.md § Design Log Entry § Script Checks [Name: activity-evidence-complete]
@contextmanager
def approve_handoff(design, decision, name, text):
    import design_documents as dd

    if not re.fullmatch(r"handoff-chosen-[1-9]\d*", decision):
        raise ValueError("expected a handoff-chosen entry")
    design = Path(design).resolve()
    if design.parent.parent != Path(".ai/plans").resolve() or design.parent.name not in ("design-specs", "implement-specs"):
        raise ValueError("use a current design path")
    entries = dd.log_entries(dd.read(design))
    choice = next((dd.activity_data(fields) for kind, _, fields in entries
                   if kind == "handoff-chosen" and fields["Entry"] == decision), None)
    item = select(parse(text)[0], name)
    if not choice or choice["value"] != name or not all(mentions(item, w) for w in (design.stem, choice["subject"])):
        raise ValueError("entry must identify the selected work and source design")
    path = dd.design_folder(design) / "scratch" / "destinations" / (decision + ".json")
    baseline = json.loads(dd.read(path))
    prior = dd.destination_records(design, name).get("follow-up-logged")
    if prior != baseline.get("follow-up-logged"):
        raise ValueError("the selected follow-up changed since the handoff decision")
    if baseline.get("follow-up-logged") == item_revision(item):
        raise ValueError("handoff requires a changed entry")
    dd.save_attempt(path, dict(baseline, approved=item_revision(item)))
    try:
        yield
    except BaseException:
        dd.save_attempt(path, baseline)
        raise


def load():
    return PATH.read_bytes() if PATH.exists() else None


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
@contextmanager
def exclusive_write(expected):
    PATH.parent.mkdir(exist_ok=True)
    lock = PATH.with_suffix(".md.lock")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError("follow-up write in progress, read again before retrying") from None
    try:
        if revision(load()) != expected:
            raise ValueError("list changed, read it again")
        yield
    finally:
        lock.unlink()


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def save(data, expected):
    with tempfile.NamedTemporaryFile(dir=PATH.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.close()
            if revision(load()) != expected:
                raise ValueError("list changed, read it again")
            os.replace(temp, PATH)
        finally:
            stream.close()
            temp.unlink(missing_ok=True)


# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
# @canon-spec specs/methodology/working-files/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def main(argv=None):
    parser = argparse.ArgumentParser(allow_abbrev=False, description="Manage .ai/follow-ups.md from the project root")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--show-follow-ups", nargs="?", const="", metavar="NAME")
    action.add_argument("--check-follow-ups", action="store_true")
    action.add_argument("--add-follow-up", metavar="NAME")
    action.add_argument("--update-follow-up", nargs="?", const="", metavar="NAME")
    action.add_argument("--delete-follow-up", metavar="NAME")
    parser.add_argument("--revision", help="revision from the reviewed list, or missing for a new file")
    parser.add_argument("--line", type=int, help="heading line to disambiguate duplicate names")
    parser.add_argument("--priority", choices=PRIORITIES)
    parser.add_argument("--status", choices=STATES)
    for field in ("category", "location", "body", "rename"):
        parser.add_argument("--" + field)
    parser.add_argument("--fix-header", action="store_true")
    parser.add_argument("--close-fence-before", type=int, metavar="LINE")
    parser.add_argument("--handoff", nargs=2, metavar=("DESIGN", "DECISION"))
    parser.add_argument("--repair", type=json.loads, action="append", default=[], help="additional approved JSON update")
    args = parser.parse_args(argv)
    try:
        data = load()
        current = revision(data)
        text = data.decode("utf-8") if data is not None else ""
        if args.show_follow_ups is not None or args.check_follow_ups:
            print("revision", current)
            if data is None:
                raise ValueError(f"{PATH} missing, use --add-follow-up with --revision missing")
            items, _, errors = parse(text)
            if args.show_follow_ups is not None:
                if args.show_follow_ups:
                    item = select(items, args.show_follow_ups, args.line)
                    print(f"{item.priority}, line {item.line}")
                    print(item.text, end="")
                else:
                    print(text, end="")
                return 0
        else:
            if args.revision != current:
                raise ValueError("supply the current --revision from --show-follow-ups")
            if data is None and not args.add_follow_up:
                raise ValueError("create the list with --add-follow-up first")
            if args.update_follow_up == "" and not (args.fix_header or args.repair or args.close_fence_before):
                raise ValueError("name an item or specify a repair")
            text = edit(HEADER if data is None else text, args)
            _, _, errors = parse(text)
            if not errors:
                output = text.encode("utf-8")
                with exclusive_write(current):
                    approval = nullcontext()
                    if args.handoff:
                        if not (args.add_follow_up or args.update_follow_up):
                            raise ValueError("handoff needs an addition or update")
                        approval = approve_handoff(*args.handoff, args.rename or args.add_follow_up or args.update_follow_up, text)
                    with approval:
                        save(output, current)
                print("revision", revision(output))
        for error in errors:
            print(error)
        print(f"{len(errors)} problems")
        return int(bool(errors))
    except (ValueError, OSError, TypeError) as exc:
        print(f"{PATH}: {exc}")
        return 1
