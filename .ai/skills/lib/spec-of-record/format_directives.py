"""Read formatting exclusions and preserve the physical endings of protected Markdown."""
from difflib import SequenceMatcher
import re

import modeling
import reading

# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
RULES = frozenset(("line-endings", "blank-lines", "list-indentation", "tabs", "field-breaks"))
TAG = re.compile(r"<!-- @format-specs-disable-(file|next): ([a-z-]+(?:, [a-z-]+)*) -->")


def rule_names(value):
    names = value.split(", ")
    if len(names) != len(set(names)) or not set(names) <= RULES:
        raise ValueError("expected distinct rule names separated by a comma and a space")
    return set(names)


def field_lines(lines, literal, *, keep_fences=False):
    """Keep source coordinates while hiding text that cannot open a Markdown field."""
    raw = []
    for i, line in enumerate(lines):
        if line.kind in (reading.FRONT_MATTER, reading.INDENTED):
            raw.append("")
        elif line.kind == reading.FENCED:
            raw.append(line.text if keep_fences else "")
        elif i in literal:
            # The continuation belongs to the value, even if it looks like another key.
            raw.append(" " * line.indent + "literal")
        else:
            raw.append(line.text)
    return raw


def _end(lines, start, literal):
    """The first line outside the target, excluding any trailing gap."""
    target = lines[start]
    if target.kind == reading.TEXT and modeling.opens_key(target.text):
        raw = field_lines(lines, literal, keep_fences=True)
        fields, _ = modeling.read_block(raw, start, target.indent)
        field = fields[0]
        children = (field["items"] or []) + (field["blocks"] or [])
        if field["nested"]:
            children.append(field["nested"])
        return 1 + max(part["lines"][-1] for part in [field, *children])
    end = start + 1
    for i in range(end, len(lines)):
        line = lines[i]
        if line.kind == reading.BLANK:
            continue
        if i in literal:
            end = i + 1
            continue
        if target.kind == reading.LIST_ITEM:
            if line.indent < target.holder and (line.block is None or line.opens):
                break
        elif line.opens and (not line.continues or modeling.opens_key(line.text)):
            break
        elif line.text.lstrip().startswith("<!-- @format-specs") and line.block is None:
            break
        end = i + 1
    return end


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
def exclusions(text, external=()):
    """Return a zero-based rule mask and one-based diagnostics. Never treat examples as controls."""
    lines = reading.lines(text)
    mask = [set(external) for _ in lines]
    issues = []
    literal = reading.span_continuations(text) if "format-specs" in text.lower() else ()
    first = True
    for i, line in enumerate(lines):
        if line.kind in (reading.BLANK, reading.FRONT_MATTER):
            continue
        value = line.text.strip()
        if i in literal or line.kind in (reading.INDENTED, reading.FENCED) or not re.match(r"<!--\s*@?format-specs", value, re.I):
            first = False
            continue
        match = TAG.fullmatch(value)
        if not match:
            issues.append((i + 1, "invalid formatting directive"))
            continue
        try:
            names = rule_names(match[2])
        except ValueError as error:
            issues.append((i + 1, str(error)))
            continue
        if match[1] == "file":
            if not first:
                issues.append((i + 1, "file exclusion after content"))
                continue
            begin, end = 0, len(lines)
        else:
            first = False
            begin = i + 1
            start = begin
            while start < len(lines) and lines[start].kind == reading.BLANK:
                start += 1
            if start == len(lines) or lines[start].text.lstrip().startswith("<!-- @format-specs"):
                issues.append((i + 1, "missing or ambiguous next element"))
                continue
            end = _end(lines, start, literal)
        for row in mask[begin:end]:
            row.update(names)
    return mask, issues


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def revision(original, updated):
    """Encode an edit made on logical lines, retaining protected endings across insertions and deletions."""
    updated = updated.replace("\r\n", "\n")
    if "format-specs" not in updated:
        return updated.encode("utf-8")
    mask, issues = exclusions(updated.removeprefix("\ufeff"))
    if issues:
        line, message = issues[0]
        raise ValueError(f"formatting at line {line}: {message}")
    if "\r\n" not in original or not any("line-endings" in rules for rules in mask):
        return updated.encode("utf-8")
    old = original.split("\n")
    before = [line.removesuffix("\r") for line in old]
    after = updated.split("\n")
    # Match unchanged lines by content. A replaced line inherits its former ending,
    # while an inserted line uses the nearest ending in the same protected region.
    matches = SequenceMatcher(None, before, after, autojunk=False)
    for _, a, b, c, d in matches.get_opcodes():
        for i in range(c, min(d, len(after) - 1)):
            if "line-endings" not in mask[i]:
                continue
            j = a + i - c
            if j >= b or j >= len(old) - 1:
                j = min(a if c == 0 or "line-endings" not in mask[c - 1] else a - 1, len(old) - 2)
            if old[max(0, j)].endswith("\r"):
                after[i] += "\r"
    return "\n".join(after).encode("utf-8")


def write_revision(path, updated):
    path.write_bytes(revision(path.read_bytes().decode("utf-8"), updated))
