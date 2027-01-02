"""One preview of byte-preserving or mechanical changes for every caller."""
from dataclasses import dataclass, field
import re

import format_directives
import format_forms as forms
import layout
import modeling
import reading
import record_types


@dataclass
class Preview:
    data: bytes
    edits: list = field(default_factory=list)
    issues: list = field(default_factory=list)
    formed: str = None  # the text once each line holds its final words, before a blank line is added or removed

    @staticmethod
    def fail(original, line, reason):
        return Preview(original, issues=[(line, reason)])


LEFT = "left as written: a correction here could change what the Markdown is read as, so correct it by hand"
PROTECTED = format_directives.RULES - {"line-endings"}


def _parts(text):
    # str.splitlines would also treat Unicode separators in values as line endings.
    # A file holding a line feed ends its lines with one, and a carriage return elsewhere in it stays in its line.
    pieces = re.split(r"(\r*\n)" if "\n" in text else r"(\r)", text)
    return pieces[::2], pieces[1::2] + [""]


def _join(lines, endings):
    return "".join(a + b for a, b in zip(lines, endings))


def _prefix(line):
    return line[:len(line) - len(line.lstrip(" \t"))]


def _shape(text):
    """Compare structural roles independent of gaps and physical endings. A code block's line is compared by its
    text past its block's own indentation and by the item holding it, so a block moved with its owner compares equal
    and one parted from its owner does not."""
    result, parents = [], []
    headings = reading.underlined_headings(text)
    mask = format_directives.exclusions(text)[0] if format_directives.mentions(text) else None
    read, blocks = reading.lines(text), reading.blocks(text)
    depth = 0
    for i, (raw, element) in enumerate(zip(text.split("\n"), layout.elements(text))):
        if not element:
            continue
        role = element.kind, i + 1 in headings, mask[i] if mask else None
        if element.kind == layout.FRONT_MATTER:
            result.append((role, raw))
            continue
        ln = read[i]
        if element.kind == layout.CODE_BLOCK and not (ln.kind == reading.FENCED and ln.opens):
            if ln.kind == reading.FENCED:
                result.append((role, reading.dedented(raw.expandtabs(4), blocks[ln.block].dedent), depth))
                continue
            if not ln.opens:
                result.append((role, raw.expandtabs(4)[(ln.holder or 0):], depth))
                continue
        while parents and element.indent < parents[-1]:
            parents.pop()
        depth = len(parents)
        if element.kind == layout.CODE_BLOCK:
            held = raw.strip() if ln.kind == reading.FENCED else raw.expandtabs(4)[(ln.holder or 0):]
            result.append((role, held, depth))
            continue
        result.append((role, element.opens, depth))
        if element.opens and element.kind in (layout.LIST_ITEM, layout.RECORD):
            parents.append(element.holder)
    return result, [span for _, span in reading.spans(text)], record_types.field_structure(text)


def _sections(text):
    """-> [(first 0-based line, the line it ends before)] for the text above the first heading and each heading's own
    text, the parts a doubt is confined to."""
    starts = [0] + [h.line - 1 for h in reading.headings(text) if h.line > 1]
    return list(zip(starts, starts[1:] + [text.count("\n") + 1]))


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
def _once(data, markdown, external, tags=(), path="", held=()):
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
        out.issues.extend(errors)
        frozen = forms.unformed(lines)
        for start, stop in (_sections(text)[k] for k in held if k < len(_sections(text))):
            for row in mask[start:stop]:
                row.update(PROTECTED)
        for i in frozen:
            mask[i].update(PROTECTED)
    else:
        mask, frozen = [set(external) for _ in lines], set()
    for i, ending in enumerate(endings):
        if "\r" in lines[i] and "\n" in ending:
            out.issues.append((i + 1, "a carriage return standing alone inside a line, left as written: it may be a line ending or the line's own text"))
            mask[i].update(PROTECTED)
        if ending in ("", "\n"):
            continue
        if "line-endings" in mask[i]:
            continue
        if ending in ("\r\n", "\r"):
            endings[i] = "\n"
            out.edits.append((i + 1, "line-endings"))
        else:
            out.issues.append((i + 1, "a line ending of more than one carriage return, left as written: it may hold a line that was meant to be blank"))
    if markdown:
        _markdown(lines, endings, mask, frozen, out)
    elif tags and forms.REFERENCES not in external:
        forms.annotations(lines, tags, out, path)
    out.data = bom + _join(lines, endings).encode("utf-8")
    return out


def _swallowed(read, lines, stop):
    """-> whether deleting the blank lines above line `stop` would make its list item part of the paragraph above:
    GFM lets only a numbered item numbered 1, holding text, open a list straight beneath a paragraph's line."""
    if read[stop].kind != reading.LIST_ITEM:
        return False
    above = next((read[j] for j in range(stop - 1, -1, -1) if read[j].kind != reading.BLANK), None)
    if above is None or above.kind not in (reading.TEXT, reading.TABLE):
        return False
    m = reading.LIST_MARKER.match(lines[stop].expandtabs(4).lstrip(" "))
    mark = m.group("marker")
    return not lines[stop].expandtabs(4).lstrip(" ")[m.end():].strip() or (mark[0].isdigit() and int(mark[:-1]) != 1)


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/spec-style/markdown.md § Blank Lines
# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def _markdown(lines, endings, mask, frozen, out):
    table, errors = layout.rules()
    if errors or table is None:
        out.issues.append((1, "cannot read the canon's blank line table in specs/methodology/spec-style/markdown.md § Blank Lines"))
        return
    read = reading.lines("\n".join(lines))
    literal = reading.span_continuations("\n".join(lines))
    for i, ln in enumerate(read):
        if ln.kind in (reading.BLANK, reading.FRONT_MATTER, reading.FENCED, reading.INDENTED) or i in literal:
            continue
        prefix = _prefix(lines[i])
        if "\t" in prefix and "tabs" not in mask[i]:
            lines[i] = prefix.expandtabs(4) + lines[i][len(prefix):]
            out.edits.append((i + 1, "tabs"))

    # @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
    # a heading written with an underline: a blank line or a moved line would make its underline a thematic break
    underlined = reading.underlined_headings("\n".join(lines))
    for n in sorted(underlined):
        if n + 1 not in underlined and "blank-lines" not in mask[n - 1]:
            out.issues.append((n, "a heading written with an underline, left as written: write it with `#`"))
        mask[n - 1].update(PROTECTED)

    # Each line takes its final words before any line is added or removed, so a line's number means one line throughout.
    forms.short_lines(lines, mask, out)
    forms.markers(lines, mask, out)
    forms.fields(lines, mask, out)
    forms.ordered(lines, mask, out)
    forms.marks(lines, mask, out)
    forms.references(lines, mask, out)

    text = "\n".join(lines)
    elements = layout.elements(text)
    literal = reading.span_continuations(text)
    for i, el in enumerate(elements):
        if not el or i in literal or el.kind in (layout.FRONT_MATTER, layout.CODE_BLOCK):
            continue
        if (not el.opens and el.kind in (layout.LIST_ITEM, layout.RECORD)
                and el.holder is not None and el.indent != el.holder and "list-indentation" not in mask[i]):
            if "\t" in _prefix(lines[i]):
                out.issues.append((i + 1, "a list item's line indented with a tab the tabs rule is kept from, its indentation left as written"))
                continue
            if reading.opens_block(lines[i]):
                continue  # its indentation is what keeps it the item's text, so it is in form as written
            lines[i] = " " * el.holder + lines[i].lstrip(" ")
            out.edits.append((i + 1, "list-indentation"))
    out.formed = "\n".join(lines)

    # Resolve paragraph boundaries before asking which fields need a hard break.
    # Keep coordinates in the original file for exclusions and the preview.
    source = list(range(len(lines)))
    gaps = []
    read = reading.lines(out.formed)
    findings = layout.findings(out.formed, table, corrections=gaps)
    for _, line, reason in findings:
        el = elements[line - 1] if line <= len(elements) else None
        if el and el.kind == layout.CODE_BLOCK and not el.opens and "blank-lines" not in mask[line - 1]:
            out.issues.append((line, reason + " inside a Markdown example"))
    for start, stop in reversed(gaps):
        if "blank-lines" in mask[stop]:
            continue
        above = next((j for j in range(min(start, stop) - 1, -1, -1) if lines[j].strip()), None)
        if above is not None and above in frozen:
            continue
        if start == stop:
            lines.insert(start, "")
            ending = endings[start - 1] if "line-endings" in mask[start] else "\n"
            endings.insert(start, ending)
            source.insert(start, start)
        else:
            if _swallowed(read, lines, stop):
                out.issues.append((stop + 1, "a blank line above a list item that the paragraph above would take in without it, left as written"))
                continue
            del lines[start:stop]
            del endings[start:stop]
            del source[start:stop]
        out.edits.extend((line + 1, "blank-lines") for line in range(start, max(start + 1, stop)))

    fields, examples = [], []
    record_types.block_findings("\n".join(lines), corrections=fields, examples=examples)
    read = reading.lines("\n".join(lines))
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
            rows = sorted(set(rows) | set(forms.extent(read, rows[0])))
            if any(rule in mask[source[j]] for j in rows):
                out.issues.append((original + 1, "a field's list item out of its place holding a line this rule is kept from, the item left as written"))
                continue
            if any("\t" in _prefix(lines[j]) for j in rows):
                out.issues.append((original + 1, "a field's list item out of its place holding a line indented with a tab, the item left as written"))
                continue
            forms.shift(lines, rows, delta)
            out.edits.extend((source[j] + 1, rule) for j in rows if lines[j].strip())
        else:
            raw = lines[i].rstrip()
            if raw.endswith("\\") and not raw.endswith((" \\", "\t\\")):
                out.issues.append((original + 1, "a field's line ending with a backslash that may be the value's own text, left as written"))
                continue
            body = raw.removesuffix("\\").rstrip()
            follows = i + 1 < len(lines) and modeling.opens_key(lines[i + 1])
            lines[i] = body + (" \\" if follows else "")
            out.edits.append((original + 1, rule))


def _sound(data, out, markdown, external, tags, path, held):
    """-> None where a preview keeps the reading and is stable, else the reason it is not published."""
    structural = [line for line, rule in out.edits if rule != "line-endings"]
    if markdown and structural and out.formed is not None:
        after = "\n".join(_parts(out.data.decode("utf-8-sig"))[0])
        if _shape(out.formed) != _shape(after):
            return "structure"
    again = _once(out.data, markdown, external, tags, path, held)
    if again.data != out.data:
        return "interact"
    return None


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting
def preview(data, markdown=True, external=(), tags=(), path=""):
    """Only publish an idempotent change that keeps the same reading. Where a correction would not, the doubt is
    confined to the section holding it: that section is left as written and reported, and the rest of the file is
    corrected."""
    if not set(external) <= format_directives.RULES:
        raise ValueError("unknown formatting rule")
    out = _once(data, markdown, external, tags, path)
    if out.data == data:
        out.edits.clear()
        return out
    if _sound(data, out, markdown, external, tags, path, ()) is not None:
        if not markdown:
            return out.fail(data, min(out.edits)[0], "corrections interact, " + LEFT)
        text = "\n".join(_parts(data.decode("utf-8-sig"))[0])
        count = len(_sections(text))
        doubted = []
        for k in range(count):
            alone = tuple(j for j in range(count) if j != k)
            trial = _once(data, markdown, external, tags, path, alone)
            if trial.data != data and _sound(data, trial, markdown, external, tags, path, alone) is not None:
                doubted.append(k)
        out = _once(data, markdown, external, tags, path, tuple(doubted))
        if not doubted or _sound(data, out, markdown, external, tags, path, tuple(doubted)) is not None:
            return out.fail(data, 1, "the file " + LEFT)
        for k in doubted:
            start, stop = _sections(text)[k]
            out.issues.append((start + 1, f"lines {start + 1} to {stop} {LEFT}"))
    if out.data == data:
        out.edits.clear()
    out.edits = sorted(set(out.edits))
    out.issues = sorted(set(out.issues))
    return out


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
def findings(data, markdown=True, external=(), tags=(), path=""):
    """-> [(1-based line, the rule a correction is due by or None, message)]: what the one preview finds, each place
    left as written with its cause and each correction due. Every check of a file's formatting reports from this, so
    what a check reports is what a correction would change or leave, and the two cannot disagree."""
    result = preview(data, markdown, external, tags, path)
    return ([(line, None, message) for line, message in result.issues]
            + [(line, rule, f"formatting correction required: {rule}") for line, rule in result.edits])


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Delivering Formatted Text
def for_delivery(text):
    """Format a new Markdown draft before it is offered for approval or published."""
    result = preview(text.encode("utf-8"))
    if result.issues:
        # every place left as written, each with its line and its cause, so one reading of the refusal finds them all
        raise ValueError("formatting at " + "; ".join(f"line {line}: {message}" for line, message in result.issues))
    return result.data.decode("utf-8")
