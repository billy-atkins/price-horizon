"""Read formatting exclusions and preserve the physical endings of protected Markdown."""
from difflib import SequenceMatcher
import re

import modeling
import reading

# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
RULES = frozenset(("line-endings", "blank-lines", "list-indentation", "tabs", "field-breaks", "list-markers",
                   "field-spacing", "quotation-marks", "item-order", "reference-spacing"))
TAG = re.compile(r"<!-- @format-specs-disable-(file|next): ([a-z-]+(?:, [a-z-]+)*) -->")
STEM = "format-specs"
_LOOSE = re.compile(r"^(\s*)<!--\s*@format-specs-disable-(file|next)\s*:\s*([a-z-]+(?:\s*,\s*[a-z-]+)*)\s*-->\s*$")
_OPENS = re.compile(r"<!--\s*(@?[A-Za-z][\w-]*)")
_NAMES = ("format-specs-disable-next", "format-specs-disable-file")


def mentions(text):
    """-> whether a text may hold a formatting directive, one misspelled among them: the one test every reader of
    directives asks before reading them."""
    lowered = text.lower()
    return "format-spec" in lowered or ("<!--" in text and any(meant(line) for line in text.split("\n") if "<!--" in line))


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
def meant(value):
    """-> "file" or "next" where a line is a comment written as a formatting directive or near enough to one that
    its writer meant one, else None. A misspelled directive is so reported, and never passes as a plain comment."""
    m = _OPENS.match(value.strip())
    if not m:
        return None
    word = m[1].lower().lstrip("@")
    if not word.startswith("format-spec") and max(
            SequenceMatcher(None, word, name, autojunk=False).ratio() for name in _NAMES) < 0.8:
        return None
    return "file" if word.endswith("file") else "next"


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
def respaced(line):
    """-> a formatting directive whose only fault is its spacing, in the canon's spacing, else None."""
    m = _LOOSE.match(line)
    if not m:
        return None
    names = ", ".join(name.strip() for name in m[3].split(","))
    return f"{m[1]}<!-- @format-specs-disable-{m[2]}: {names} -->"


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
        elif line.block is None and meant(line.text):
            break
        end = i + 1
    return end


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
def exclusions(text, external=()):
    """Return a zero-based rule mask and one-based diagnostics. Never treat examples as controls. A directive that
    cannot be read is reported, and what it stands over is kept from every rule, since its writer meant some
    protection and the reading cannot say which."""
    lines = reading.lines(text)
    mask = [set(external) for _ in lines]
    issues = []
    if not mentions(text):
        return mask, issues
    literal = reading.span_continuations(text)
    first = True
    for i, line in enumerate(lines):
        if line.kind in (reading.BLANK, reading.FRONT_MATTER):
            continue
        value = line.text.strip()
        kind = None if i in literal or line.kind in (reading.INDENTED, reading.FENCED) else meant(value)
        if kind is None:
            first = False
            continue
        match = TAG.fullmatch((respaced(value) or value).strip())
        names = None
        if not match:
            issues.append((i + 1, "a formatting directive that cannot be read, what it stands over left as written: "
                                  "write `<!-- @format-specs-disable-next: rule, rule -->` or `-file`"))
        else:
            kind = match[1]
            try:
                names = rule_names(match[2])
            except ValueError:
                issues.append((i + 1, "a formatting directive naming a rule twice or one the formatter does not have, "
                                      "what it stands over left as written: the rules are " + ", ".join(sorted(RULES))))
        if kind == "file":
            if not first:
                issues.append((i + 1, "a file's formatting directive standing after the file's content, where it protects nothing: move it above the first line"))
                continue
            begin, end = 0, len(lines)
        else:
            first = False
            begin = i + 1
            start = begin
            while start < len(lines) and lines[start].kind == reading.BLANK:
                start += 1
            if start == len(lines) or (lines[start].block is None and meant(lines[start].text)):
                issues.append((i + 1, "a formatting directive with no element beneath it to protect"))
                continue
            end = _end(lines, start, literal)
        for row in mask[begin:end]:
            row.update(RULES if names is None else names)
    return mask, issues


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def revision(original, updated):
    """Encode an edit made on logical lines, retaining protected endings across insertions and deletions."""
    updated = updated.replace("\r\n", "\n")
    if not mentions(updated):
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
