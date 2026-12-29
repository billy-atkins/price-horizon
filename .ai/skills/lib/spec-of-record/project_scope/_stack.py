"""Stack for code checks."""

from . import _classification as project_scope_classification
from . import _scope as project_scope_scope
import modeling
from pathlib import Path
import re
import reading


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
STACK = "specs/application/technical/stack.md"

# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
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
        rows = [modeling.cells(row) for row in table]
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
    rows = stack_table(root)
    if not rows or "Language" not in rows[0]:
        return []
    column, part = rows[0].index("Language"), rows[0].index("Part") if "Part" in rows[0] else None
    known = {project_scope_classification.canonical(name) for name in project_scope_classification.CODE.values()} | set(project_scope_classification.ALIASES.values())
    parts = [row[part].replace("`", "").strip().casefold() if part is not None else "" for row in rows[2:]]
    out = []
    for n, row in enumerate(rows[2:]):
        value = row[column].replace("`", "").strip().casefold()
        name = next((alias for alias in project_scope_classification.ALIASES if " " in alias and value.startswith(alias)), None)
        token = re.match(r"[\w#+.-]+", value)
        language = project_scope_classification.canonical(name or token.group()) if name or token else None
        if language not in known and any(other and other in value for k, other in enumerate(parts) if k != n):
            language = None
        out.append((row[column], language))
    return out


def stack_languages(root):
    return sorted({name for _, name in language_cells(root) if name}.difference(project_scope_classification.TEST_DEFINITIONS.values()))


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
    """All searchable inputs, including test definitions. Prune excluded trees before descending."""
    for r in roots:
        if project_scope_scope.excluded_path(r, excluded):
            continue
        base = root / r
        if base.is_dir():
            yield from sorted(project_scope_scope.files_under(base, root, excluded))
        elif base.is_file():
            yield base, r


def code_files(root, roots, excluded):
    for f, rel in stack_files(root, roots, excluded):
        if Path(rel).suffix.lower() not in project_scope_classification.TEST_DEFINITIONS:
            yield f, rel
