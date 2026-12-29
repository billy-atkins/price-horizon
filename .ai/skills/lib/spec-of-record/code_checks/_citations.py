"""Citations for code checks."""

from . import _candidates as code_candidates_module
import reading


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
    lines, names = text.split("\n"), code_candidates_module.canon_names(canon)
    def names_canon(s):
        return "§" in s or bool(names and names.search(s))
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
