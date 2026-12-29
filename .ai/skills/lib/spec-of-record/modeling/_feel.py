"""Feel for constructs."""

from . import _fields as constructs_fields
from . import _forms as constructs_forms
import re


def feel(text):
    """A cell -> (negated, tests), each test as `_test` sorts it into the forms the checks read, or set aside for
    the parser to judge with the names in scope, as a Decision Table's cell is judged. A cell
    written plain is one value, commas and all."""
    v = text.strip()
    if v == "-":
        return (False, [("any",)])
    m = re.fullmatch(r'not\((.*)\)', v)
    # the parenthesis `not` opens closes the cell; `not(a) and not(b)` is one expression, its own first test closing sooner
    neg, body = (True, m.group(1).strip()) if m and constructs_fields._balanced(m.group(1)) else (False, v)
    return neg, constructs_forms._tests(body)
