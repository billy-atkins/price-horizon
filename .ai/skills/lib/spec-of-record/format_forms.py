"""The formatter's corrections that keep every line where it is: a list item's marker and the lines it holds, a
field's alignment and spacing, the order of a Sources or a Diagrams list, curly marks in prose, and the spacing of a
Spec of Record address, a part's key and a formatting directive. Each changes text within a line and adds or removes
no line, so a line's number names the same line before and after, and an exclusion's mask reads the same."""
import re

import format_directives
import layout
import modeling
import reading

LISTS, MARKERS, SPACING, MARKS, ORDER, REFERENCES = (
    "list-indentation", "list-markers", "field-spacing", "quotation-marks", "item-order", "reference-spacing")
ITEM = re.compile(r"^(?P<indent> *)(?P<marker>[-*+]|\d{1,9}[.)])(?P<gap> +)(?=\S)")
KEY_GAP = re.compile(r"^(\s*(?:-\s+)?\*\*[^*`]+?:\*\*) {2,}(?=\S)")
CURLY = {"\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'"}
ORDERED_KEYS = ("Sources", "Diagrams")

# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
# the blocks GFM reads as raw HTML, which the canon's Markdown names no element for
_BLOCK_TAGS = (
    "address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|dialog|dir|div|dl|dt|"
    "fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|"
    "menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|title|tr|"
    "track|ul")
_HTML_RUNS = (
    (re.compile(r"^<(?:pre|script|style|textarea)(?:\s|>|$)", re.I), re.compile(r"</(?:pre|script|style|textarea)>", re.I)),
    (re.compile(r"^<!--"), re.compile(r"-->")),
    (re.compile(r"^<\?"), re.compile(r"\?>")),
    (re.compile(r"^<![A-Za-z]"), re.compile(r">")),
    (re.compile(r"^<!\[CDATA\["), re.compile(r"\]\]>")),
)
_HTML_BLOCK = re.compile(r"^</?(?:%s)(?:\s|/?>|$)" % _BLOCK_TAGS, re.I)
_HTML_ALONE = re.compile(r"^(?:<[A-Za-z][\w-]*(?:\s+[^<>]*)?/?>|</[A-Za-z][\w-]*\s*>)\s*$")
_MATH = "$$"


def _text(lines):
    return "\n".join(lines)


def _tabbed(line):
    return "\t" in line[:len(line) - len(line.lstrip(" \t"))]


# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def unformed(lines):
    """-> the 0-based lines of text the canon's Markdown names no element for: a raw HTML block as GFM reads one, a
    comment running over several lines among them, and display math between two lines of `$$`. A comment on one line
    is left out, since a formatting directive is one."""
    read = reading.lines(_text(lines))
    out, i, n = set(), 0, len(read)
    while i < n:
        ln = read[i]
        content = ln.text.expandtabs(4).strip()
        if ln.kind not in (reading.TEXT, reading.LIST_ITEM) or not content:
            i += 1
            continue
        if ln.kind == reading.LIST_ITEM:
            m = reading.LIST_MARKER.match(content)
            content = content[m.end():].strip() if m else content
        if content == _MATH or (content.startswith(_MATH) and not content.endswith(_MATH)):
            j = i + 1
            while j < n and not read[j].text.strip().endswith(_MATH):
                j += 1
            out.update(range(i, min(j, n - 1) + 1))
            i = j + 1
            continue
        closing = next((close for opening, close in _HTML_RUNS if opening.match(content)), None)
        if closing is not None:
            j = i
            if closing.pattern == "-->" and closing.search(content[4:]):
                i += 1  # a comment on one line
                continue
            while j < n and not closing.search(read[j].text if j > i else content[2:]):
                j += 1
            out.update(range(i, min(j, n - 1) + 1))
            i = j + 1
            continue
        alone = _HTML_ALONE.match(content) and (i == 0 or read[i - 1].kind == reading.BLANK or not ln.continues)
        if _HTML_BLOCK.match(content) or alone:
            j = i
            while j < n and read[j].text.strip():
                j += 1
            out.update(range(i, j))
            i = j
            continue
        i += 1
    return out


def extent(read, i):
    """-> the 0-based lines a list item opening at line i holds beneath its first line, as GFM gives an item its
    lines: each line at the item's text or beyond, the blank lines between them, and every line of a fenced block
    opened among them, however far in it stands."""
    holder, last, inside = read[i].holder, i, set()
    for j in range(i + 1, len(read)):
        ln = read[j]
        if ln.kind == reading.BLANK:
            continue
        if ln.kind == reading.FENCED and not ln.opens and ln.block in inside:
            last = j
            continue
        if ln.indent < holder:
            break
        if ln.kind == reading.FENCED and ln.opens:
            inside.add(ln.block)
        last = j
    return range(i + 1, last + 1)


def shift(lines, rows, delta):
    """Move each line of rows that is not blank by delta columns, a line with less indentation than is taken off it
    brought to the margin."""
    for j in rows:
        if not lines[j].strip():
            continue
        if delta > 0:
            lines[j] = " " * delta + lines[j]
        else:
            lead = len(lines[j]) - len(lines[j].lstrip(" "))
            lines[j] = lines[j][min(-delta, lead):]


# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def short_lines(lines, mask, out):
    """A line of a list item's paragraph standing short of the item's text is brought to the item's text. GFM reads
    such a line as the item's own, and the canon's Markdown ends the item at it, so the two then agree."""
    text = _text(lines)
    read = reading.lines(text)
    literal = reading.span_continuations(text)
    para = None  # the text indentation of the item whose paragraph is running, or None
    running = False
    for i, ln in enumerate(read):
        if ln.kind == reading.LIST_ITEM:
            m = reading.LIST_MARKER.match(ln.text.expandtabs(4).lstrip(" "))
            para = ln.holder if m and ln.text.expandtabs(4).lstrip(" ")[m.end():].strip() else None
            running = para is not None
            continue
        if ln.kind != reading.TEXT:
            para, running = None, False
            continue
        if not running:
            para, running = ln.holder, True
            continue
        if para is None or ln.indent >= para:
            continue
        if LISTS in mask[i]:
            para = ln.holder
            continue
        # a quote's mark opens a block of its own beneath a paragraph, so such a line is no line of the item's
        if i in literal or _tabbed(lines[i]) or reading.UNDERLINE.match(ln.text.strip()) or ln.text.lstrip().startswith(">"):
            out.issues.append((i + 1, "a line short of its list item's text, left as written: moving it could change what it is read as"))
            para = ln.holder
            continue
        lines[i] = " " * para + lines[i].lstrip(" ")
        out.edits.append((i + 1, LISTS))


# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def markers(lines, mask, out):
    """A bulleted item opens with a hyphen and one space. A numbered item keeps its number and its mark and takes one
    space after it. The lines an item holds move with its text. Two lists standing together that one marker would
    join are left as written and reported."""
    read = reading.lines(_text(lines))
    stack, lists, conflicts, found = [], [], set(), []  # stack: (text indentation, list)
    for i, ln in enumerate(read):
        if ln.kind == reading.BLANK or (ln.kind == reading.FENCED and not ln.opens):
            continue
        popped = None
        while stack and ln.indent < stack[-1][0]:
            popped = stack.pop()
        if ln.kind != reading.LIST_ITEM:
            continue
        m = None if _tabbed(lines[i]) else ITEM.match(lines[i])
        lead = reading.LIST_MARKER.match(ln.text.expandtabs(4).lstrip(" "))
        mark = lead.group("marker") if lead else "-"
        kind = mark if mark in "-*+" else "1" + mark[-1]
        if popped is not None and lists[popped[1]][0] == kind:
            at = popped[1]
        else:
            lists.append((kind, i))
            at = len(lists) - 1
            if popped is not None and kind in "-*+" and lists[popped[1]][0] in ("-", "*", "+"):
                conflicts.update((at, popped[1]))
        stack.append((ln.holder, at))
        if m:
            found.append((i, m, at))
    for at in sorted(conflicts):
        kind, line = lists[at]
        if any(lists[other][0] != "-" for other in conflicts) and MARKERS not in mask[line]:
            out.issues.append((line + 1, "two lists standing together that one marker would join, left as written"))
    kept = {at for i, _, at in found if MARKERS in mask[i]}  # a list one of whose items the rule is kept from stays one list
    for i, m, at in reversed(found):
        if MARKERS in mask[i]:
            continue
        indent, mark, gap = m.group("indent"), m.group("marker"), len(m.group("gap"))
        rest = lines[i][m.end():]
        if mark in "*+" and at not in conflicts and at not in kept:
            mark = "-"
            out.edits.append((i + 1, MARKERS))
        if gap > 1:
            rows = extent(read, i)
            if any(MARKERS in mask[j] or LISTS in mask[j] for j in rows):
                lines[i] = indent + mark + " " * gap + rest
                continue
            if any(_tabbed(lines[j]) for j in rows):
                out.issues.append((i + 1, "a list item's lines depend on tabs, its marker's spacing left as written"))
                lines[i] = indent + mark + " " * gap + rest
                continue
            shift(lines, rows, 1 - gap)
            out.edits.extend((j + 1, MARKERS) for j in (i, *rows) if lines[j].strip())
            gap = 1
        lines[i] = indent + mark + " " * gap + rest


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
def fields(lines, mask, out):
    """A field's key standing one column out of line with the key opening its paragraph is brought into line, more
    than one space after a key becomes one, and a field's fenced value a column out of its place is moved whole. A key
    two columns beyond the key above it in one paragraph is left and reported: a blank line would make it that
    field's own, and bringing it into line the block's, and the text does not say which was meant."""
    text = _text(lines)
    els = layout.elements(text)
    anchor, record, above = None, False, None
    for i, el in enumerate(els):
        if el is None or el.kind not in (layout.FIELD, layout.RECORD):
            anchor = None
            continue
        if not el.opens:
            continue
        if el.kind == layout.RECORD:
            anchor, record = el.holder, True
        elif anchor is None:
            anchor, record = el.indent, False
        elif el.indent - anchor == 1 or (el.indent - anchor == -1 and record):
            if LISTS not in mask[i] and not _tabbed(lines[i]):
                lines[i] = " " * anchor + lines[i].lstrip(" ")
                out.edits.append((i + 1, LISTS))
        elif el.indent - anchor == 2:
            if "blank-lines" not in mask[i]:
                out.issues.append((i + 1, "a field's key two columns beyond the key above it with no blank line between, left as written: "
                                          "a blank line would make it that field's own, and bringing it into line the block's"))
            for row in (mask[above], mask[i]):
                row.update(format_directives.RULES - {"line-endings"})
        else:
            anchor, record = el.indent, False
        above = i
        spaced = KEY_GAP.sub(r"\1 ", lines[i])
        if spaced != lines[i] and SPACING not in mask[i]:
            lines[i] = spaced
            out.edits.append((i + 1, SPACING))
    read = reading.lines(_text(lines))
    for i, ln in enumerate(read):
        if ln.kind != reading.FENCED or not ln.opens or ln.block is None:
            continue
        above = next((j for j in range(i - 1, -1, -1) if read[j].kind != reading.BLANK), None)
        m = modeling.FIELD.match(lines[above].expandtabs(4)) if above is not None and read[above].kind in (reading.TEXT, reading.LIST_ITEM) else None
        if not m or (m["value"] or "").strip():
            continue
        key = read[above].holder if m["marker"] else read[above].indent
        if ln.indent - key not in (1, 3):
            continue
        rows = [j for j in range(i, len(read)) if read[j].kind == reading.FENCED and read[j].block == ln.block]
        if any(LISTS in mask[j] or _tabbed(lines[j]) for j in rows):
            continue
        shift(lines, rows, key + 2 - ln.indent)
        out.edits.extend((j + 1, LISTS) for j in rows if lines[j].strip())


# @canon-spec: specs/methodology/diagrams.md § Diagrams
def ordered(lines, mask, out):
    """The items of a Sources or a Diagrams list, each one reference on one line, stand in the order the audit's
    check of the list passes. A list holding anything else is left for that check to report."""
    read = reading.lines(_text(lines))
    for i, ln in enumerate(read):
        m = modeling.FIELD.match(lines[i]) if ln.kind in (reading.TEXT, reading.LIST_ITEM) else None
        if not m or m["key"] not in ORDERED_KEYS or (m["value"] or "").strip():
            continue
        rows, j = [], i + 1
        while j < len(read) and read[j].kind == reading.LIST_ITEM and (not rows or read[j].indent == read[rows[0]].indent):
            rows.append(j)
            j += 1
        if len(rows) < 2 or (j < len(read) and read[j].kind != reading.BLANK and read[j].indent >= read[rows[0]].holder):
            continue
        cites = [re.fullmatch(r"\s*- `([^`]+)`\s*", lines[r]) for r in rows]
        if not all(cites) or any(ORDER in mask[r] for r in rows):
            continue
        wanted = sorted(rows, key=lambda r: cites[rows.index(r)].group(1))
        if wanted == rows:
            continue
        moved = [lines[r] for r in wanted]
        for r, line in zip(rows, moved):
            if lines[r] != line:
                lines[r] = line
                out.edits.append((r + 1, ORDER))


# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def marks(lines, mask, out):
    """A curly quotation mark or apostrophe in prose becomes its straight form. One in a table's cell is left and
    reported, since a mark opening a cell can decide how the cell is read. One in code is left."""
    text = _text(lines)
    if not any(c in text for c in CURLY):
        return
    read = reading.lines(text)
    spans = []
    for offset, held in reading.spans(text):
        ticks = len(text) - offset - len(text[offset:].lstrip("`"))
        spans.append((offset, offset + len(held) + 2 * ticks))
    at, k = 0, 0
    for i, ln in enumerate(read):
        line = lines[i]
        if any(c in line for c in CURLY):
            if ln.kind == reading.TABLE:
                if MARKS not in mask[i]:
                    out.issues.append((i + 1, "a curly mark in a table's cell, left as written"))
            elif ln.kind in (reading.TEXT, reading.LIST_ITEM, reading.HEADING) and MARKS not in mask[i]:
                chars = list(line)
                for c, ch in enumerate(chars):
                    if ch in CURLY and not any(a <= at + c < b for a, b in spans):
                        chars[c] = CURLY[ch]
                if "".join(chars) != line:
                    lines[i] = "".join(chars)
                    out.edits.append((i + 1, MARKS))
        at += len(line) + 1


address = reading.spaced_address


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form
# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Exclusions
def references(lines, mask, out):
    """The spacing of a Spec of Record address a code span holds on one line, and of a formatting directive, is brought
    to the canon's form. The place an address names is unchanged."""
    text = _text(lines)
    read = reading.lines(text)
    for i, ln in enumerate(read):
        if REFERENCES in mask[i] or ln.kind in (reading.FENCED, reading.INDENTED, reading.FRONT_MATTER, reading.BLANK):
            continue
        line = lines[i]
        fixed = format_directives.respaced(line)
        if fixed is None and "§" in line and "`" in line:
            def swap(m):
                better = address(m.group(2))
                return m.group(0) if better is None or better == m.group(2) else m.group(1) + better + m.group(1)
            fixed = re.sub(r"(?<!`)(`+)(?!`)([^`\n]*§[^`\n]*)(?<!`)\1(?!`)", swap, line)
        if fixed is not None and fixed != line:
            lines[i] = fixed
            out.edits.append((i + 1, REFERENCES))


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
def annotations(lines, tags, out, path=""):
    """In a code file, a spec annotation of one of the given tags whose only fault is its spacing takes the canon's:
    its comment sign, one space, the tag, a colon, one space and its address in the canon's spacing. An annotation
    with any other fault is left as written."""
    loose = re.compile(r"^(?P<sign>\s*(?://(?![/!])|#+|--|;+|%+|<!--|/\*(?![*!])))\s*@(?P<tag>%s)-spec\s*:\s*(?P<rest>\S.*?)\s*$".replace("%s", "|".join(tags)))
    text = _text(lines)
    if "-spec" not in text:
        return
    if str(path).lower().endswith((".py", ".pyi", ".pyw")):
        try:
            rows = sorted({t.start[0] - 1 for t in reading.python_comments(text) if not t.line[:t.start[1]].strip()})
        except Exception:
            return
    else:
        rows = range(len(lines))
    for i in rows:
        m = loose.match(lines[i])
        if not m:
            continue
        rest, closer = m.group("rest"), ""
        for opener, close in (("<!--", "-->"), ("/*", "*/")):
            if m.group("sign").strip() == opener:
                if not rest.endswith(close):
                    rest = None
                    break
                rest, closer = rest[:-len(close)].rstrip(), " " + close
        better = address(rest) if rest else None
        if better is None and rest and reading.parse_citation(rest):
            better = rest
        if better is None:
            continue
        fixed = f"{m.group('sign')} @{m.group('tag')}-spec: {better}{closer}"
        if fixed != lines[i]:
            lines[i] = fixed
            out.edits.append((i + 1, REFERENCES))
