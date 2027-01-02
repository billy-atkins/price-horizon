"""Editing for follow-ups."""

import follow_up_items
import re
import reading
import spec_format


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def select(items, name, line=None):
    found = [item for item in items if item.name == name and (line is None or item.line == line)]
    if len(found) != 1:
        raise ValueError(f"expected one item named {name!r}, found {len(found)}. Check the name and heading line")
    return found[0]


def _separated(text, nl):
    """Leave existing endings intact and separate the next heading by a blank line."""
    if not text or re.search(r"\n\r?\n\Z", text):
        return text
    return text + (nl if text.endswith("\n") else nl * 2)


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-file-valid]
def render(name, priority, values, nl, *, check_body=True):
    if priority not in follow_up_items.PRIORITIES or not follow_up_items.SLUG.fullmatch(name):
        raise ValueError("supply a kebab-case name and a High, Medium or Low priority")
    if any(not isinstance(values.get(k), str) or not values[k].strip() for k in (*follow_up_items.FIELDS, "body")):
        raise ValueError("supply status, category, location and body")
    if any(len(values[k].splitlines()) != 1 for k in follow_up_items.FIELDS):
        raise ValueError("each field must fit on one line")
    body = values["body"]
    if follow_up_items.fence_errors(body):
        raise ValueError("close the Markdown code fence in the proposed body")
    if reading.headings(body) or re.search(r"\r(?!\n)", body) or re.match(r"\*\*[^*]+:\*\*", body):
        raise ValueError("use prose without extra headings or fields in the body")
    fields = " \\\n".join(f"**{key.title()}:** {values[key].strip()}" for key in follow_up_items.FIELDS)
    entry = f"### {name}\n\n{fields}\n\n".replace("\n", nl) + body
    if check_body:
        entry = _separated(entry, nl)
        proposed = follow_up_items.HEADER + f"## {priority}\n\n" + entry
        if spec_format.for_delivery(proposed) != proposed:
            raise ValueError("review the formatting of the proposed follow-up in context")
    return entry


def insert(text, priority, entry, nl):
    _, groups, _ = follow_up_items.parse(text)
    lines = text.splitlines(keepends=True)
    later = follow_up_items.PRIORITIES[follow_up_items.PRIORITIES.index(priority) + 1:]
    at = min((groups[p] for p in later if p in groups), default=len(lines))
    prefix = _separated("".join(lines[:at]), nl)
    if at < len(lines):
        entry = _separated(entry, nl)
    heading = "" if priority in groups else f"## {priority}{nl}{nl}"
    return prefix + heading + entry + "".join(lines[at:])


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def edit(text, args):
    # New lines use LF even when untouched entries still have CRLF.
    nl = "\n"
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
    errors = follow_up_items.fence_errors(text)
    if errors:
        raise ValueError("\n".join(errors))
    items, _, _ = follow_up_items.parse(text)
    lines = text.splitlines(keepends=True)
    changes, additions = {}, []
    patches = list(args.repair)
    values = {k: getattr(args, k) for k in (*follow_up_items.FIELDS, "priority", "body", "rename") if getattr(args, k) is not None}
    if args.add_follow_up:
        if args.line or args.rename or values.get("status", follow_up_items.STATES[0]) != follow_up_items.STATES[0]:
            raise ValueError("new items start not-started and take their own name")
        values["status"] = follow_up_items.STATES[0]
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
        if not isinstance(patch, dict) or set(patch) - {"name", "line", "rename", "priority", "body", *follow_up_items.FIELDS}:
            raise ValueError("use only named item fields in each repair")
        item = select(items, patch.get("name"), patch.get("line"))
        if item.line in changes:
            raise ValueError("target each item once")
        priority = patch.get("priority", item.priority)
        name = patch.get("rename", item.name)
        updated = {k: patch.get(k, item.values.get(k)) for k in (*follow_up_items.FIELDS, "body")}
        if "body" not in patch:
            # Keep the exact approved span, including indentation and the final line ending.
            updated["body"] = "".join(lines[item.body_line - 1:item.end])
        entry = render(name, priority, updated, nl, check_body="body" in patch)
        if priority != item.priority:
            additions.append((priority, entry))
            entry = ""
        changes[item.line] = (item.end, entry)
    for start, (end, entry) in sorted(changes.items(), reverse=True):
        lines[start - 1:end] = [entry]
    text = "".join(lines)
    if args.fix_header:
        end = next((h.line - 1 for h in reading.headings(text) if h.level in (2, 3)), len(text.splitlines()))
        text = follow_up_items.HEADER.replace("\n", nl) + "".join(text.splitlines(keepends=True)[end:])
    for priority, entry in additions:
        text = insert(text, priority, entry, nl)
    return text
