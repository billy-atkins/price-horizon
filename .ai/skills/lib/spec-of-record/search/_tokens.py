"""Tokens for search."""

import languages
from . import _models as search_models
from . import _parsers as search_parsers
from . import _references as search_references
import ast
import io
import re
import reading
import sqlite3
import threading
import tokenize


# ---------------------------------------------------------------------------------------------------------------------
# Terms

def normalize(text):
    """-> text with an identifier split into its words, at a change of case and between a letter and a digit, so
    `append_entry`, `--append-entry` and `AppendEntry` are each found by `append entry`. The index's tokenizer splits at
    every other character that is no letter or digit, and reduces each word to its stem."""
    text = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", text)
    return re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", text)


def phrase(text):
    """-> the index's query for a phrase: its words in order, or None where it holds no word."""
    words = re.findall(r"[^\W_]+", normalize(text))
    return '"' + " ".join(words) + '"' if words else None


def is_question(asked):
    """Whether what a search by meaning was asked is a passage closing on a question: its last character, past any
    closing quotation mark or bracket, a question mark. A Spec of Record address is never one, nor a passage holding a question
    within it and closing on a statement."""
    parsed = search_models.parse_citation(asked)
    return not (parsed and parsed[0]) and asked.rstrip().rstrip("\"'”’)]»").endswith(("?", "？"))

# ---------------------------------------------------------------------------------------------------------------------
# Where prose stands, the one place a phrase's words may stand apart
#
# The search defines neither prose nor a sentence. In Markdown, where a line stands is the one reading's, and CommonMark
# joins a paragraph's lines, GitHub Flavored Markdown parting a table's cells. Code is read by its language's grammar,
# Python's own tokenizer and parser or tree-sitter's. Within each run of prose, a sentence is bounded as Unicode
# Standard Annex #29, Unicode Text Segmentation, bounds it.

# the languages a fenced block may name to hold Markdown, read as Markdown
MARKDOWN_FENCES = ("markdown", "md")

# the names a fenced block may give a language the search parses, each with the language its code is read as
CODE_FENCES = {"python": "python", "py": "python", "typescript": "typescript", "ts": "typescript", "tsx": "tsx",
               "csharp": "c_sharp", "cs": "c_sharp", "c#": "c_sharp"}


def stems(text):
    """-> the stems of a text's words in their order, each reduced by the tokenizer the index reduces its words by, so
    a phrase's words are matched against a sentence as the index matches them."""
    db = getattr(stems.held, "db", None)  # one to a thread: the serving process searches in more than one
    if db is None:
        db = stems.held.db = sqlite3.connect(":memory:")
        db.execute("create virtual table said using fts5(x, tokenize='porter unicode61')")
        db.execute("create virtual table said_terms using fts5vocab(said, instance)")
    db.execute("delete from said")
    db.execute("insert into said(rowid, x) values (1, ?)", (normalize(text),))
    return [term for (term,) in db.execute("select term from said_terms order by offset")]
stems.held = threading.local()


def together_in(got, wanted):
    """Whether the stems wanted stand together, in their order, among the stems got."""
    return any(got[i:i + len(wanted)] == wanted for i in range(len(got) - len(wanted) + 1))


def words_apart(sentence, groups):
    """Whether a sentence holds the groups of stems wanted in their order, each group's stems together, with other
    words between the groups, and holds them nowhere together."""
    got, at = stems(sentence), 0
    for group in groups:
        at = next((i + len(group) for i in range(at, len(got) - len(group) + 1) if got[i:i + len(group)] == group), None)
        if at is None:
            return False
    return not together_in(got, [s for g in groups for s in g])


def prose_sentences(text, kind, language, selected=None, unread=None):
    """-> [(first line, last line, sentence)] of each sentence of prose a file holds, its lines counted from 1: in
    Markdown, the prose `markdown_prose` reads; in code, the prose of its comments and docstrings; in any other file,
    none. `selected`, where given, holds the languages whose grammars the project selected. Why any code's comments could
    not be read is appended to `unread`, where a list is given."""
    if kind == "markdown":
        runs = markdown_prose(text, selected=selected, unread=unread)
    elif kind == "code":
        runs = code_prose(text, language, unread)
    else:
        runs = []
    return [s for run in runs for s in run_sentences(run)]


def code_prose(text, language, unread=None):
    """-> [run] of the prose of code in a language the search parses, as its grammar reads its comments and
    docstrings, or none for any other language."""
    if language == "python":
        return python_prose(text)
    if language in search_references.TREE_SITTER:
        return tree_sitter_prose(text, language, unread)
    return []

# what holds no prose in a Markdown text, by where the one reading says its lines stand; a fenced block is read as what
# it holds
NO_PROSE = (reading.FENCED, reading.FRONT_MATTER, reading.HEADING, reading.INDENTED, reading.THEMATIC_BREAK)

# a line only CommonMark's own parser tells the meaning of: one that may open HTML
MAY_OPEN_HTML = re.compile(r"(?m)^\s*<")


def markdown_prose(text, offset=0, selected=None, unread=None):
    """-> [run], each run a list of (line, its text), of the prose a Markdown text holds, in the order it stands: a
    paragraph, its lines one run, a list's item among them; a field's value in a record form, which the hard line break
    ending it bounds; and a table's cell. A fenced block naming Markdown is read as Markdown. One naming a language the
    search parses gives the prose of that language's code, or, where `selected` leaves the language out, its opening
    `//` comments alone, `unread` saying so where the block may hold others. HTML holds no prose. `offset` is the number
    of lines standing above the text in its file."""
    from markdown_it import MarkdownIt
    read, underlined = reading.lines(text), reading.underlined_headings(text)
    held = ["" if ln.kind in NO_PROSE or ln.number in underlined else ln.text for ln in read]
    html = set()  # the 0-based lines HTML holds, a fence among them the HTML's own text
    if MAY_OPEN_HTML.search(text):
        body = "\n".join("" if ln.kind == reading.FRONT_MATTER else ln.text for ln in read)
        for tok in MarkdownIt("commonmark").enable("table").parse(body):
            if tok.map and tok.type == "html_block":
                html.update(range(*tok.map))
                held[tok.map[0]:tok.map[1]] = [""] * len(range(*tok.map))
    prose, runs = "\n".join(held), []
    for tok in MarkdownIt("commonmark").enable("table").parse(prose):
        if tok.type == "inline" and tok.map:
            runs += inline_runs(tok.content, offset + tok.map[0] + 1)
    for block in reading.blocks(text):
        if block.opens - 1 in html:
            continue
        named, above = block.word.lower(), offset + block.opens
        if named in MARKDOWN_FENCES:
            runs += markdown_prose(block.content, above, selected, unread)
        elif named in CODE_FENCES:
            language = CODE_FENCES[named]
            name = languages.canonical(language)
            if selected is None or language == "python" or name in selected:
                found = code_prose(block.content, language, unread)
            else:
                found = opening_comments(block.held)
                rest = block.held[found[-1][0][0] if found else 0:]
                if unread is not None and any(re.search(r"//|/\*", line) for line in rest):
                    unread.append(f"The project does not select {name}, so only the comments opening a block of it were read. "
                                  f"Run setup-spec-of-record.py --add-language {name}")
            runs += [[(line + above, said) for line, said in run] for run in found]
    return sorted(runs, key=lambda run: run[0][0])


def opening_comments(lines):
    """-> [run] of the `//` comments code opens with, each line a run: read with no grammar, since no string can hold
    them."""
    runs = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped and not stripped.startswith("//"):
            break
        if stripped:
            runs.append([(i, stripped.lstrip("/").strip())])
    return runs


def inline_runs(content, first):
    """-> [run] of an inline block's text whose first line is the file's line `first`: its lines joined into one run,
    as CommonMark joins a paragraph's, each hard line break, a backslash or two spaces ending a line, ending a run."""
    runs, run = [], []
    for k, line in enumerate(content.split("\n")):
        hard = line.endswith("\\") or line.endswith("  ")
        run.append((first + k, line[:-1] if line.endswith("\\") else line))
        if hard:
            runs.append(run)
            run = []
    return runs + ([run] if run else [])


def python_prose(text):
    """-> [run] of the prose of Python code, as its own tokenizer and parser read it: each comment standing alone on
    its line joined with the comments on the lines below it into one run, an empty comment ending a run; a comment
    after code a run of its own; and each docstring, its paragraphs each a run."""
    runs, run, last = [], [], None
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return []
    for tok in tokens:
        if tok.type != tokenize.COMMENT:
            if tok.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT) and run:
                runs.append(run)
                run = []
            continue
        line, said = tok.start[0], tok.string.lstrip("#").strip()
        alone = not tok.line[:tok.start[1]].strip()
        if run and (not alone or last != line - 1 or not said):
            runs.append(run)
            run = []
        if said:
            run.append((line, said))
        if not alone and run:
            runs.append(run)
            run = []
        last = line
    if run:
        runs.append(run)
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return runs
    lines = text.split("\n")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            head = node.body[0]
            if isinstance(head, ast.Expr) and isinstance(head.value, ast.Constant) and isinstance(head.value.value, str):
                written = lines[head.lineno - 1:head.end_lineno]
                written[-1] = written[-1][:head.end_col_offset]
                written[0] = written[0][head.col_offset:]
                written = [re.sub(r'^[rRbBuU]*("""|\'\'\'|"|\')', "", w) if i == 0 else w for i, w in enumerate(written)]
                written[-1] = re.sub(r'("""|\'\'\'|"|\')$', "", written[-1])
                runs += paragraphs([(head.lineno + i, w.strip()) for i, w in enumerate(written)])
    return runs


def paragraphs(lines):
    """-> [run] of a comment's or a docstring's lines, (line, text), a blank line ending each run."""
    runs, run = [], []
    for line, said in lines:
        if said:
            run.append((line, said))
        elif run:
            runs.append(run)
            run = []
    return runs + ([run] if run else [])


def tree_sitter_prose(text, language, unread=None):
    """-> [run] of the prose of code tree-sitter parses, as its grammar reads the code's comments: each comment
    standing alone on its line joined with the line comments on the lines below it into one run, a block comment's
    paragraphs each a run with the stars opening its lines left out, and a comment after code a run of its own. Where
    its grammar cannot be loaded or cannot read the text, it gives none, and why is appended to `unread`."""
    source = text.encode("utf-8")
    try:
        tree = search_parsers.tree_sitter_parser(language).parse(source)
    except Exception as error:
        if unread is not None:
            unread.append(f"{language} parser unavailable: {search_models.squeeze(str(error))}")
        return []
    lines, found, stack = text.split("\n"), [], [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "comment":
            found.append(node)
        stack.extend(reversed(node.children))
    runs, run, last = [], [], None
    for node in sorted(found, key=lambda n: n.start_byte):
        written = source[node.start_byte:node.end_byte].decode("utf-8", "replace")
        line = node.start_point[0] + 1
        alone = not lines[line - 1][:node.start_point[1]].strip()
        if written.startswith("//"):
            said = written.lstrip("/").strip()
            if run and (not alone or last != line - 1 or not said):
                runs.append(run)
                run = []
            if said:
                run.append((line, said))
            if not alone and run:
                runs.append(run)
                run = []
            last = line
            continue
        if run:
            runs.append(run)
            run = []
        body = re.sub(r"^/\*+|\*+/$", "", written).split("\n")
        runs += paragraphs([(line + i, re.sub(r"^\s*\*?\s?", "", b).strip()) for i, b in enumerate(body)])
    return runs + ([run] if run else [])


def run_sentences(run):
    """-> [(first line, last line, sentence)] of a run of prose, its lines joined by a space as CommonMark joins a
    paragraph's, each sentence bounded as Unicode Standard Annex #29 bounds it."""
    from uniseg.sentencebreak import sentences
    joined, at = "", []
    for line, piece in run:
        if joined:
            joined += " "
            at.append(line)
        joined += piece
        at += [line] * len(piece)
    out, pos = [], 0
    for sentence in sentences(joined):
        said = sentence.strip()
        if said:
            start = pos + len(sentence) - len(sentence.lstrip())
            out.append((at[start], at[start + len(said) - 1], said))
        pos += len(sentence)
    return out
