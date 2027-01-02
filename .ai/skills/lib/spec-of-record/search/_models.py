"""Models for search."""

from . import _identity as search_identity
from . import _references as search_references
import re
import reading
import shutil
import sqlite3
import threading

_EMBEDDERS, _LOADING = {}, threading.Lock()
MODEL_LOADS = 0   # how many times this process has loaded the model
ENTRY = "python .ai/skills/" + search_identity.SKILL + "/scripts/" + search_identity.SKILL + ".py"


def _sqlite_present(root):
    if not hasattr(sqlite3.Connection, "enable_load_extension"):
        return False
    try:
        sqlite3.connect(":memory:").execute("create virtual table t using fts5(x)")
    except sqlite3.Error:
        return False
    return True


class MissingRequirements(Exception):
    """Raised by any use of the search where something it requires is missing, before anything is read or written."""


def remove_old_models(active):
    """Remove each model folder but the active one, a stale output. One a process holds open cannot be renamed on Windows,
    so it stays for a later run. Elsewhere the process keeps reading the files it has open."""
    for folder in [active.parent / "model", *active.parent.glob("model-*")]:
        if folder == active or not folder.is_dir():
            continue
        retired = folder if folder.name.endswith("-retired") else folder.with_name(folder.name + "-retired")
        try:
            folder.rename(retired)
        except OSError:
            continue
        shutil.rmtree(retired, ignore_errors=True)

# ---------------------------------------------------------------------------------------------------------------------
# A Markdown file as the index holds it, each part taken from the one reading

LINK = re.compile(r"\[(`[^`\n]+`)\]\((?:/|#)[^)\s]*\)")
BARE = reading.BARE
ANNOTATION = reading.ANNOTATION
squeeze = reading.squeeze


def strip_links(text):
    """-> text with the link each reference carries set aside, the reference left as written."""
    return LINK.sub(r"\1", text)


def written(rows):
    """-> the text the rows were read from, which the one reading keeps once read."""
    return "\n".join(r[0] for r in rows)


def markdown_lines(text):
    """-> [(line, fenced, info)] for each line of a Markdown file, as the one reading reads it: whether it stands in
    a fenced block, its fences among it, and the block's info string. Front matter is read as a block of its own, its
    info `front matter`."""
    found = reading.blocks(text)
    return [(ln.text, ln.kind in (reading.FENCED, reading.FRONT_MATTER),
             "front matter" if ln.kind == reading.FRONT_MATTER else found[ln.block].word if ln.kind == reading.FENCED else "")
            for ln in reading.lines(text)]


def markdown_headings(rows):
    """-> [(lineage, occurrence, level, line, own_end, subtree_end)], lines 1-based, ends exclusive, from the headings
    the one reading gives. A level-1 heading is the file's title and opens no lineage. The whole file is the lineage
    ''. `occurrence` counts the headings sharing a lineage, the first being 1."""
    heads = [h for h in reading.headings(written(rows)) if h.level > 1]
    total = len(rows) + 1
    out, seen = [("", 1, 0, 1, heads[0].line if heads else total, total)], {}
    for h in heads:
        lineage = reading.MARK.join(squeeze(title) for title in h.lineage)
        seen[lineage] = seen.get(lineage, 0) + 1
        out.append((lineage, seen[lineage], h.level, h.line, h.ends, h.subtree_ends))
    return out


def parse_citation(written):
    """-> (path or None for the same file, lineage, key or None) of a Spec of Record address as written, as the one reading reads
    its form, or None where the text is no Spec of Record address. A whole-file address gives the lineage ''."""
    c = reading.parse_citation(written)
    return None if c is None else (c.file or None, c.path, c.key)


def lines_naming(text, name):
    """-> each line of a Markdown file whose code span holds the name alone."""
    return sorted({reading.line_at(text, at).number for at, held in reading.spans(text) if held.strip() == name})


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def markdown_citations(rows, headings):
    """-> [(line, host lineage, form, fenced, written, path, lineage, key)] for each reference a Markdown file holds, a
    code span in a Spec of Record address's form, one broken across lines among them, or an annotation's line in a
    fenced block, and for each `technical-specs` entry of the front matter, a label and no reference. A same-file reference in a fenced `markdown` block names a
    section of the file that block holds, so it is no citer of the file around it and is left out."""
    out, text = [], written(rows)

    def host(line):
        best = ""
        for lineage, _, _, start, _, _ in headings[1:]:
            if start <= line:
                best = lineage
        return best

    # a code span is read outside every fenced block and then within each block's own lines, as the one reading gives
    # them, so a fence's backticks never pair with a code span's, and a span never runs across a fence
    spanned = set()
    for offset, held in reading.spans(text):
        parsed = parse_citation(held)
        if not parsed:
            continue
        line = reading.line_at(text, offset).number
        _, fenced, info = rows[line - 1]
        spanned.add(line)
        if fenced and info == "markdown" and parsed[0] is None:
            continue
        out.append((line, host(line), "citation", int(fenced), squeeze(held), parsed[0], parsed[1], parsed[2]))
    front = False
    for i, (line, fenced, info) in enumerate(rows):
        if info == "front matter":
            if line.strip().startswith("technical-specs:"):
                front = True
            elif front and line.strip().startswith("- "):
                path = line.strip()[2:].strip().strip("'\"")
                out.append((i + 1, "", "label", 0, path, path, "", None))
            elif not line.startswith((" ", "\t")):
                front = False
        elif fenced:
            a = ANNOTATION.match(line)
            parsed = parse_citation(a.group(2)) if a else None
            if parsed and parsed[0]:
                out.append((i + 1, host(i + 1), "annotation", 1, squeeze(a.group(2)), parsed[0], parsed[1], parsed[2]))
            elif not reading.FENCE.match(line.lstrip()):
                # a Spec of Record address written bare in a fenced block, as a brief writes one: where it ends is told only by the
                # headings of the file it names, so the rest of its line is kept and read against them as it is asked for
                found = list(BARE.finditer(line))
                for n, b in enumerate(found):
                    rest = squeeze(line[b.end():found[n + 1].start()] if n + 1 < len(found) else line[b.end():])
                    if rest and line[max(0, b.start() - 1):b.start()] != "`":
                        out.append((i + 1, host(i + 1), "bare", 1, squeeze(b.group(1) + reading.MARK + rest), b.group(1), rest, None))
    return sorted(set(out), key=lambda c: tuple("" if v is None else v for v in c))


def markdown_passages(rows, headings):
    """-> [(lineage, line_start, line_end, text)]: each section's own text in passages the model reads whole, split at
    its blank lines and then at its sentences. A fenced block's lines are left out, a diagram's and an example's among
    them, since they state nothing in prose."""
    out = []
    heading = {ln.number for ln in reading.lines(written(rows)) if ln.kind == reading.HEADING}
    for lineage, _, _, start, own_end, _ in headings:
        block, first = [], None
        for n in range(start, own_end + 1):
            row = rows[n - 1] if n < own_end and n - 1 < len(rows) else ("", False, "")
            live = row[0].strip() and not row[1] and n not in heading
            if live:
                block.append(row[0].strip())
                first = first or n
            elif block:
                text = squeeze(search_references.strip_markup(" ".join(block)))
                for piece in search_references.split_passage(text):
                    out.append((lineage, first, n - 1, piece))
                block, first = [], None
    return out
