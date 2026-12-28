"""What the skills read and check of code, one copy of each: the app-spec annotations of the application's code, with
the candidate list beside them; and the canon named in a Python file's comments and docstrings outside an annotation.

The application's code is the code roots, less what is excluded, that the technical specs' stack document names, its
stack.md or the files of a folder named for it. Those checks read the tree given as their root, the working tree or a
commit read through spec_text.CommitTree. The check of a Python file reads the text it is given.
"""
import ast
import io
from pathlib import Path
import re
import tokenize

import constructs
import reading
from spec_text import indexed, lineages

# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
STACK = "specs/application/technical/stack.md"
# the stack document laid out as a folder, its code roots in whichever of its files holds them
STACK_FOLDER = "specs/application/technical/stack/"
# @canon-spec specs/methodology/code.md § Citing the Specs From Code
SPECS = ("specs/application/product/", "specs/application/technical/")
RULE = "code.md § Citing the Specs From Code"
STACK_RULE = "spec-placement/technical-stack.md § The Technical Stack"
# a line naming the tag at all; then the form the canon sets for it
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
TAG = re.compile(r"@app-spec\b")
# a plain comment line only: a documentation comment, /// or //! or /** or /*!, is never one
FORM = re.compile(reading.COMMENT + r"@app-spec (\S.*?)" + reading.COMMENT_END)  # the comment an annotation is, the one reading's form


def stack_table(root):
    """Combine part tables across a stack document, aligning each row by its column headings."""
    f, folder = root / STACK, root / STACK_FOLDER
    if f.is_file():
        files = [f]
    elif folder.is_dir():
        files = sorted(folder.rglob("*.md"))
    else:
        return None
    tables, cur = [], []
    for f in files:
        for line in f.read_text(encoding="utf-8").splitlines() + [""]:
            if line.startswith("|"):
                cur.append(line)
            elif cur:
                tables.append(cur)
                cur = []
    parts = []
    for table in tables:
        rows = [constructs._cells(row) for row in table]
        if "Code Roots" in rows[0]:
            parts.append(rows)
    if not parts:
        return None
    columns = list(dict.fromkeys(name for table in parts for name in table[0]))
    combined = [columns, ["---"] * len(columns)]
    for table in parts:
        for row in table[2:]:
            fields = dict(zip(table[0], row))
            combined.append([fields.get(name, "") for name in columns])
    return combined


def language_cells(root):
    """-> [(a Language cell of the stack's table of parts, the language its name opens with, or None)]. A cell opens with
    none where it is blank, or where its first word is no language the scripts list and it names another part, whose
    language it leaves to that part's row."""
    from languages import ALIASES, CODE, canonical
    rows = stack_table(root)
    if not rows or "Language" not in rows[0]:
        return []
    column, part = rows[0].index("Language"), rows[0].index("Part") if "Part" in rows[0] else None
    known = {canonical(name) for name in CODE.values()} | set(ALIASES.values())
    parts = [row[part].replace("`", "").strip().casefold() if part is not None else "" for row in rows[2:]]
    out = []
    for n, row in enumerate(rows[2:]):
        value = row[column].replace("`", "").strip().casefold()
        name = next((alias for alias in ALIASES if " " in alias and value.startswith(alias)), None)
        token = re.match(r"[\w#+.-]+", value)
        language = canonical(name or token.group()) if name or token else None
        if language not in known and any(other and other in value for k, other in enumerate(parts) if k != n):
            language = None
        out.append((row[column], language))
    return out


def stack_languages(root):
    from languages import TEST_DEFINITIONS
    return sorted({name for _, name in language_cells(root) if name}.difference(TEST_DEFINITIONS.values()))


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def unnamed_languages(root):
    return [("stack.md", 0, "a part's Language cell opening with no language's name: " + (cell or "blank"))
            for cell, name in language_cells(root) if name is None]


def code_roots(root):
    rows = stack_table(root)
    if not rows:
        return None
    head = rows[0]
    r, x = head.index("Code Roots"), head.index("Excluded") if "Excluded" in head else None
    roots, excluded = [], []
    for row in rows[2:]:
        roots += re.findall(r"`([^`]+)`", row[r])
        if x is not None:
            excluded += re.findall(r"`([^`]+)`", row[x])
    roots = [p.rstrip("/") for p in roots]
    return (roots, [p.rstrip("/") for p in excluded]) if roots else None


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
def missing_roots(root, roots, excluded):
    return [("stack.md", 0, "names a code root that does not exist: " + r) for r in roots if not (root / r).exists()]


def stack_files(root, roots, excluded):
    """All searchable files under declared roots, including test definitions."""
    for r in roots:
        base = root / r
        for f in sorted(base.rglob("*")) if base.is_dir() else ([base] if base.is_file() else []):
            rel = f.relative_to(root).as_posix()
            if ".git" in rel.split("/"):
                continue
            if f.is_file() and not any(rel == e or rel.startswith(e + "/") for e in excluded):
                yield f, rel


def code_files(root, roots, excluded):
    from languages import TEST_DEFINITIONS
    for f, rel in stack_files(root, roots, excluded):
        if Path(rel).suffix.lower() not in TEST_DEFINITIONS:
            yield f, rel


def annotations(f):
    """-> [(line number, line)] of every line naming the tag."""
    try:
        text = f.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return []
    return [(n, line) for n, line in enumerate(text.split("\n"), 1) if TAG.search(line)]


def rule_of(finding):
    """-> the section a finding of check_annotations enforces: the technical stack's for a finding on the stack
    file, the annotations' rule for any other."""
    return STACK_RULE if finding[0] == "stack.md" else RULE


# @canon-spec specs/methodology/code.md § Citing the Specs From Code
def check_annotations(root):
    stack = code_roots(root)
    if stack is None:
        return [("stack.md", 0, "no stack file naming a code root: " + STACK)]
    found, heads = missing_roots(root, *stack) + unnamed_languages(root), {}
    for f, rel in code_files(root, *stack):
        run = []
        for n, line in annotations(f) + [(None, None)]:
            m = FORM.match(line) if line is not None else None
            if line is not None and not m:
                found.append((rel, n, "not an annotation in the form the rule sets: " + line.strip()))
            if m and run and run[-1][0] == n - 1:
                run.append((n, m.group(1)))
            else:
                if len(run) > 1 and [c for _, c in run] != sorted(c for _, c in run):
                    found.append((rel, run[0][0], "annotations not in plain character order"))
                run = [(n, m.group(1))] if m else []
            if not m:
                continue
            path, _, target = (s.strip() for s in m.group(1).partition(" § "))
            if not path.startswith(SPECS) or not path.endswith(".md"):
                found.append((rel, n, "cites no product or technical spec: " + m.group(1)))
                continue
            if path not in heads:
                spec = root / path
                heads[path] = lineages(spec.read_text(encoding="utf-8")) if spec.is_file() else None
            if heads[path] is None:
                found.append((rel, n, "names no file that exists: " + path))
            elif target and target not in heads[path]:
                found.append((rel, n, "names no section that exists: " + m.group(1)))
    return found


def list_candidates(root):
    import search
    return search.list_candidates(root)


def canon_names(canon):
    """-> one pattern matching each of the canon's files by its path and by its file name, standing apart from the
    characters a path is made of on each side."""
    names = sorted({n for p in canon for n in (p, p.rsplit("/", 1)[-1])}, key=len, reverse=True)
    return re.compile(r"(?<![\w./-])/?(?:" + "|".join(re.escape(n) for n in names) + r")(?![\w-])") if names else None


def docstring_lines(text):
    """-> the numbers of the lines a docstring stands on, of the module, of each class and of each function."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return set()
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                out.update(range(first.lineno, first.end_lineno + 1))
    return out


def comment_lines(text):
    """-> {line number: the comment} of each comment the tokenizer finds, on a line of its own or after code."""
    out = {}
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT:
                out[tok.start[0]] = tok.string
    except (tokenize.TokenError, IndentationError, SyntaxError):
        pass
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
def canon_named_outside_an_annotation(path, text, canon):
    """Each line of a Python file naming a section of the canon by a section sign, or a file of the canon by its path
    or its file name, in a comment or a docstring that is no spec annotation -> [(line number, the line)]. A comment
    is read by the standard library's tokenizer, after code on its line or on a line of its own, and a docstring by
    its parser. A comment is an annotation only where the one reading's form reads one, a comment on a line of its
    own, which stays as it is. canon is the canon's files by path from the project's root, each matched by its path
    and by its file name; path names the file checked, read as Python only where it is a Python file."""
    if not path.endswith(".py"):
        return []
    lines, names = text.split("\n"), canon_names(canon)
    def names_canon(s):
        return "§" in s or bool(names and names.search(s))
    found = {}
    for n, comment in comment_lines(text).items():
        line = lines[n - 1]
        if line.strip().startswith("#") and reading.ANNOTATION.match(line):
            continue
        if names_canon(comment):
            found[n] = line
    for n in docstring_lines(text):
        if n <= len(lines) and names_canon(lines[n - 1]):
            found[n] = lines[n - 1]
    return sorted(found.items())
