"""Parse type for expressions."""

from . import _tokens as expressions_tokens
from . import _vocabulary as expressions_vocabulary
import re


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Lists, Contexts and Functions
# a type as FEEL names it, a Facts record's Type among them
SIMPLE_TYPES = {n: {"Any": None, "Null": None, "context": ("ctx", ()), "list": ("list", None),
                    "range": ("range", None)}.get(n, n) for n in expressions_vocabulary.TYPE_NAMES}


def _split_top(text):
    parts, depth, cur = [], 0, ""
    for k, ch in enumerate(text):
        depth += {"<": 1, ">": -1}.get(ch, 0) if not (ch == ">" and text[k - 1:k] == "-") else 0
        if ch == "," and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    return parts + [cur.strip()]


def parse_type(text):
    """A type as FEEL names it -> its kind: a simple type's, ("list", the items'), ("ctx", ((entry, its kind), …)),
    ("range", its ends'), "function", or None for Any and Null; FeelError for no type FEEL names."""
    t = text.strip()
    if t in SIMPLE_TYPES:
        return SIMPLE_TYPES[t]
    m = re.fullmatch(r'(list|range)\s*<(.+)>', t)
    if m:
        return (m.group(1), parse_type(m.group(2)))
    m = re.fullmatch(r'context\s*<(.+)>', t)
    if m:
        out = {}
        for entry in _split_top(m.group(1)):
            name, colon, kind = entry.partition(":")
            if not colon or not name.strip():
                raise expressions_tokens.FeelError(f"a context's entry with no name and type: {entry}")
            out[name.strip()] = parse_type(kind)
        return ("ctx", tuple(out.items()))
    if re.fullmatch(r'function\s*<.*>\s*->\s*.+', t):
        return "function"
    raise expressions_tokens.FeelError(f"no type FEEL names: {t}")
