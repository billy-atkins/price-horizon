"""Candidates for code checks."""

import reading
import project_files
import project_scope
import source_text
import ast
import search_targets
import io
import re
import tokenize


# @canon-spec: specs/methodology/acceptance-scenarios.md § Acceptance Scenarios
def list_candidates(root):
    root = search_targets.candidate_tree(root)
    stack = project_scope.code_roots(root)
    if stack is None:
        return [("stack.md", 0, "no stack file naming a code root: " + project_scope.STACK)]
    cited, out = set(), []
    for f, rel in project_scope.code_files(root, *stack):
        marks = [project_scope.FORM.match(line) for _, line in project_scope.annotations(f)]
        marks = [m.group(1) for m in marks if m]
        if not marks:
            out.append((rel, 0, "a file citing no spec: wiring, or governed code missing its annotations"))
        cited.update(marks)
    whole = {c for c in cited if not reading.nested(c)}
    for base in project_scope.SPECS:
        for spec in sorted(project_files.indexed(root, base.rstrip("/"))):
            rel = spec.relative_to(root).as_posix()
            if spec.name == "index.md" or rel in whole:
                continue
            own = [c.split(reading.MARK, 1)[1] for c in cited if reading.beneath(c, rel)]
            for lin in sorted(source_text.lineages(spec.read_text(encoding="utf-8"))):
                # a section is covered by its own citation, or by one of a section it sits under; a Test Scenarios
                # section, which a test cites, only by its own
                if lin in own or not lin.endswith("Test Scenarios") and any(reading.beneath(lin, c) for c in own):
                    continue
                out.append((rel, 0, "a section no annotation cites: § " + lin))
    return out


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
