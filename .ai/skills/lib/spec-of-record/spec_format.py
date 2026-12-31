"""One preview of byte-preserving or mechanical changes for every caller."""
from dataclasses import dataclass, field
import re

import format_directives
import layout
import modeling
import reading
import record_types


@dataclass
class Preview:
    data: bytes
    edits: list = field(default_factory=list)
    issues: list = field(default_factory=list)

    @staticmethod
    def fail(original, line, reason):
        return Preview(original, issues=[(line, reason)])


def _parts(text):
    # str.splitlines would also treat Unicode separators in values as line endings.
    pieces = re.split(r"(\r\n|\r|\n)", text)
    return pieces[::2], pieces[1::2] + [""]


def _join(lines, endings):
    return "".join(a + b for a, b in zip(lines, endings))


def _prefix(line):
    return line[:len(line) - len(line.lstrip(" \t"))]


def _shape(text):
    """Compare structural roles independent of gaps and physical endings."""
    result, parents = [], []
    headings = reading.underlined_headings(text)
    mask = format_directives.exclusions(text)[0] if "format-specs" in text else None
    for i, (raw, element) in enumerate(zip(text.split("\n"), layout.elements(text))):
        if not element:
            continue
        role = element.kind, i + 1 in headings, mask[i] if mask else None
        if element.kind in (layout.CODE_BLOCK, layout.FRONT_MATTER):
            result.append((role, raw))
            continue
        while parents and element.indent < parents[-1]:
            parents.pop()
        result.append((role, element.opens, len(parents)))
        if element.opens and element.kind in (layout.LIST_ITEM, layout.RECORD):
            parents.append(element.holder)
    return result, [span for _, span in reading.spans(text)], record_types.field_structure(text)


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
def _once(data, markdown, external):
    out = Preview(data)
    if b"\0" in data:
        return out.fail(data, 1, "not a text file")
    bom = b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b""
    try:
        lines, endings = _parts(data[len(bom):].decode("utf-8"))
    except UnicodeDecodeError:
        return out.fail(data, 1, "not UTF-8 text")
    text = "\n".join(lines)
    if markdown:
        mask, errors = format_directives.exclusions(text, external)
        if errors:
            return Preview(data, issues=errors)
    else:
        mask = [external] * len(lines)
    for i, ending in enumerate(endings):
        if ending in ("\r\n", "\r") and "line-endings" not in mask[i]:
            endings[i] = "\n"
            out.edits.append((i + 1, "line-endings"))
    if markdown:
        _markdown(lines, endings, text, mask, out)
    out.data = bom + _join(lines, endings).encode("utf-8")
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/spec-style/markdown.md § Blank Lines
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def _markdown(lines, endings, text, mask, out):
    table, errors = layout.rules()
    if errors or table is None:
        out.issues.append((1, "cannot read the canon's blank line table"))
        return
    elements = layout.elements(text)
    literal = reading.span_continuations(text)
    for i, el in enumerate(elements):
        if not el or i in literal or el.kind in (layout.FRONT_MATTER, layout.CODE_BLOCK):
            continue
        prefix = _prefix(lines[i])
        if "\t" in prefix and "tabs" not in mask[i]:
            lines[i] = prefix.expandtabs(4) + lines[i][len(prefix):]
            out.edits.append((i + 1, "tabs"))
        if (not el.opens and el.kind in (layout.LIST_ITEM, layout.RECORD)
                and el.holder is not None and el.indent != el.holder and "list-indentation" not in mask[i]):
            if "\t" in _prefix(lines[i]):
                out.issues.append((i + 1, "list indentation depends on excluded tabs"))
                continue
            lines[i] = " " * el.holder + lines[i].lstrip(" ")
            out.edits.append((i + 1, "list-indentation"))

    # Resolve paragraph boundaries before asking which fields need a hard break.
    # Keep coordinates in the original file for exclusions and the preview.
    source = list(range(len(lines)))
    gaps = []
    findings = layout.findings("\n".join(lines), table, corrections=gaps)
    for _, line, reason in findings:
        el = elements[line - 1]
        if el and el.kind == layout.CODE_BLOCK and not el.opens and "blank-lines" not in mask[line - 1]:
            out.issues.append((line, reason + " inside a Markdown example"))
    for start, stop in reversed(gaps):
        if "blank-lines" in mask[stop]:
            continue
        if start == stop:
            lines.insert(start, "")
            ending = endings[start - 1] if "line-endings" in mask[start] else "\n"
            endings.insert(start, ending)
            source.insert(start, start)
        else:
            del lines[start:stop]
            del endings[start:stop]
            del source[start:stop]
        out.edits.extend((line + 1, "blank-lines") for line in range(start, max(start + 1, stop)))

    fields, examples = [], []
    record_types.block_findings("\n".join(lines), corrections=fields, examples=examples)
    for i, rule, message in examples:
        original = source[i]
        if rule not in mask[original]:
            out.issues.append((original + 1, f"{rule} inside a Markdown example: {message}"))
    for i, rule, item in fields:
        original = source[i]
        if rule in mask[original]:
            continue
        if item:
            rows, delta = item
            if any(rule in mask[source[j]] or "\t" in _prefix(lines[j]) or
                   (elements[source[j]] and elements[source[j]].kind == layout.CODE_BLOCK) for j in rows):
                out.issues.append((original + 1, "cannot move the whole item safely"))
                continue
            for j in rows:
                if lines[j].strip():
                    lines[j] = " " * delta + lines[j][max(0, -delta):]
                    out.edits.append((source[j] + 1, rule))
        else:
            raw = lines[i].rstrip()
            if raw.endswith("\\") and not raw.endswith((" \\", "\t\\")):
                out.issues.append((original + 1, "possible literal backslash in field value"))
                continue
            body = raw.removesuffix("\\").rstrip()
            follows = i + 1 < len(lines) and modeling.opens_key(lines[i + 1])
            lines[i] = body + (" \\" if follows else "")
            out.edits.append((original + 1, rule))


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
def preview(data, markdown=True, external=()):
    """Only publish an idempotent change that keeps the same reading."""
    if not set(external) <= format_directives.RULES:
        raise ValueError("unknown formatting rule")
    out = _once(data, markdown, external)
    if out.data == data:
        out.edits.clear()
        return out
    structural = [line for line, rule in out.edits if rule != "line-endings"]
    if structural:
        before, after = ("\n".join(_parts(b.decode("utf-8-sig"))[0]) for b in (data, out.data))
        if _shape(before) != _shape(after):
            return out.fail(data, min(structural), "correction could change Markdown structure, literal text or exclusion scope")
    again = _once(out.data, markdown, external)
    if again.data != out.data or (again.issues and not out.issues):
        return out.fail(data, min(out.edits)[0], "corrections interact, review the structure")
    out.edits = sorted(set(out.edits))
    return out


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def for_delivery(text):
    """Format a new Markdown draft before it is offered for approval or published."""
    result = preview(text.encode("utf-8"))
    if result.issues:
        line, message = result.issues[0]
        raise ValueError(f"formatting at line {line}: {message}")
    return result.data.decode("utf-8")
