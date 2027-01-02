"""Citations for code checks."""

from . import _candidates as code_candidates_module
import reading


# @canon-spec: specs/methodology/rule-checks/citing-from-code.md § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
def canon_named_outside_an_annotation(path, text, canon):
    """Return line numbers and text of non-annotation comments or docstrings naming canon in Python source."""
    if not path.endswith(".py"):
        return []
    lines, names = text.split("\n"), code_candidates_module.canon_names(canon)
    def names_canon(s):
        return reading.marked(s) or bool(names and names.search(s))
    found = {}
    for n, comment in code_candidates_module.comment_lines(text).items():
        line = lines[n - 1]
        if line.strip().startswith("#") and reading.ANNOTATION.match(line):
            continue
        if names_canon(comment):
            found[n] = line
    for n in code_candidates_module.docstring_lines(text):
        if n <= len(lines) and names_canon(lines[n - 1]):
            found[n] = lines[n - 1]
    return sorted(found.items())
