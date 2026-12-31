"""Forms for constructs."""

from . import _citations as constructs_citations
from . import _fields as constructs_fields
from contextvars import ContextVar
import contextlib
import re
import reading


def _test(part):
    """One test: ("null",), ("is", value, kind), ("iv", low, low included, high, high included, kind), or
    ("sym", its text, the facts it names) for one whose end is a fact, or ("sym", its text, ()) for any other, which the
    checks set aside and the parser judges with the names in scope; ("eqv", its text) for a value after `=`."""
    if part == "null":
        return ("null",)
    if part in ("true", "false"):
        return ("is", part, "boolean")
    # a value tested after `=`, which a cell writes alone: FEEL, and the canon's one writing of it kept
    m = re.fullmatch(r'=\s*(.+)', part)
    if m and (constructs_fields._value(m.group(1)) or re.fullmatch(r'"[^"]*"', m.group(1).strip()) or m.group(1).strip() in ("true", "false", "null")):
        return ("eqv", part)
    if re.fullmatch(r'"[^"]*"', part):
        return ("is", part[1:-1], "word")
    v = constructs_fields._value(part)
    if v:
        return ("is", v[0], v[1])  # a number, a date, a date and time, a time or a duration alone
    m = re.fullmatch(r'([\[\(])\s*(.+?)\s*\.\.\s*(.+?)\s*([\]\)])', part)
    if m:
        lo, hi = constructs_fields._end(m.group(2)), constructs_fields._end(m.group(3))
        if lo and hi and "name" in (lo[0], hi[0]):
            return ("sym", part, tuple(e[1] for e in (lo, hi) if e[0] == "name"))
        if lo and hi and lo[1] == hi[1]:
            return ("iv", lo[0], m.group(1) == "[", hi[0], m.group(4) == "]", lo[1])
    m = re.fullmatch(r'(<=|>=|<|>|=)\s*(.+)', part)
    if m:
        e = constructs_fields._end(m.group(2))
        if e and e[0] == "name":
            return ("sym", part, (e[1],))
        if e:
            x, kind = e
            inf = float("inf")
            return {"<": ("iv", -inf, False, x, False, kind), "<=": ("iv", -inf, False, x, True, kind),
                    ">": ("iv", x, False, inf, False, kind), ">=": ("iv", x, True, inf, False, kind)}[m.group(1)]
    # any other text: set aside, the parser, given the names in scope, judging whether it is FEEL
    return ("sym", part, ())


def _tests(body):
    """Each test of a cell, any of which matches; a quoted value is a word however it reads, and a cell written
    plain, opening as no form does and holding no `?`, is one word, commas and all, an expression a cell tests
    equality with written after `=`."""
    if constructs_fields.QUOTED_LIST.fullmatch(body):
        return [("is", q, "word") for q in re.findall(r'"([^"]*)"', body)]
    if not (FORM_OPENING.match(body) or body in ("null", "true", "false") or re.match(r'(?:null|true|false)\s*,', body)
            or constructs_fields._value(body) or "?" in body):
        return [("is", body, "word")]
    return [_test(p) for p in constructs_fields._split(body)]


def symbolic(cell):
    """Whether a cell tests against a fact, or in a form the checks do not read, so what it matches is read."""
    return any(t[0] in ("sym", "eqv") for t in cell[1])


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
def matches(cell, x, absent=False):
    """-> whether a value, or an absent one, meets a cell. `absent` says whether the column's values hold an absent one,
    which `-` then meets. A test against a fact whose value is not given is no hit, so a check reading what a cell
    matches sets such a cell aside first. A test of a word against a number, or of a number against a word, gives null,
    and `not` of null is null, so a negated cell holding one is never met."""
    neg, tests = cell
    if neg and ("unknown",) in tests:
        return False
    if x is constructs_fields.NULL:
        if not neg:
            return any(t[0] == "null" for t in tests) or absent and any(t[0] == "any" for t in tests)
        return all(t[0] == "is" or t[0] == "sym" and t[1].startswith("=") for t in tests)
    hit = False
    for test in tests:
        if neg and test[0] in ("is", "iv") and isinstance(x, str) != isinstance(test[1], str):
            return False
        if test[0] == "any":
            hit = True
        elif test[0] == "is":
            hit = hit or x == test[1]  # a word never equals a number
        elif test[0] == "iv" and isinstance(x, float):
            lo, lo_in, hi, hi_in = test[1:5]
            hit = hit or ((x > lo or lo_in and x == lo) and (x < hi or hi_in and x == hi))
    return hit != neg


def _points(*cells):
    """Every boundary the cells name, a point between and beyond each, and, where they test words,
    a word none names: enough that two cells agree on these points only where they agree everywhere;
    an absent value among them where a cell tests one. A date is a whole day, so the point beside a
    date's boundary is the day before or after it."""
    words, nums, kinds, absent = set(), set(), set(), False
    for neg, tests in cells:
        for test in tests:
            if test[0] == "null":
                absent = True
            elif test[0] == "is" and isinstance(test[1], str):
                words.add(test[1])
            elif test[0] == "is":
                nums.add(test[1])
                kinds.add(test[2])
            elif test[0] == "iv":
                nums |= {x for x in (test[1], test[3]) if abs(x) != float("inf")}
                kinds.add(test[5])
    tail = [constructs_fields.NULL] if absent else []
    if kinds == {"date"}:
        return sorted(set(nums) | {n + d for n in nums for d in (-86400.0, 86400.0)}) + tail
    if kinds:
        ns = sorted(nums) or [0.0]
        return sorted(set(ns) | {ns[0] - 1, ns[-1] + 1} | {(a + b) / 2 for a, b in zip(ns, ns[1:])}) + tail
    return sorted(words) + ["\x00a value no cell names"] + tail


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def overlap(a, b):
    """Whether one case can match both cells; a cell testing against a fact is set aside, never overlapping."""
    if symbolic(a) or symbolic(b):
        return False
    return any(matches(a, x) and matches(b, x) for x in _points(a, b))

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
FORM_OPENING = re.compile(r'not\(|[<>=!\[\]\("@{]|-$|(?:date and time|date|time|duration)\(')


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
def outside(cell, dom):
    """Whether a cell names a value its column's Input Values do not hold, one of another kind among them, or matches none
    they hold."""
    if symbolic(cell):
        return False
    if _kind(dom) and not _kind(cell) <= _kind(dom):
        return True
    if any(not matches(dom, t[1]) for t in cell[1] if t[0] == "is"):
        return True
    if any(t[0] == "null" for t in cell[1]) and not matches(dom, constructs_fields.NULL):
        return True
    return not any(matches(cell, x) and matches(dom, x) for x in _points(cell, dom))


def _kind(cell):
    """The kinds of value a cell tests: words, numbers, dates, dates and times, times or durations; none for
    `-`, `null` or a test against a fact."""
    return {t[-1] for t in cell[1] if t[0] in ("is", "iv")}


def _escape(pools, rows, absent=None):
    """A case, one value from each condition's pool, that no row matches, or None. Each pool's
    values are grouped by the rows still matching, so each group is searched once; `absent` says, for each
    condition, whether its values hold an absent one, which `-` then matches."""
    if not all(pools):
        return None
    seen = set()

    def walk(k, alive, case):
        if not alive:
            return tuple(case) + tuple(p[0] for p in pools[k:])
        if k == len(pools) or (k, alive) in seen:
            return None
        seen.add((k, alive))
        for x in pools[k]:
            hit = walk(k + 1, frozenset(i for i in alive if matches(rows[i][k], x, bool(absent and absent[k]))),
                       case + [x])
            if hit is not None:
                return hit
        return None

    return walk(0, frozenset(range(len(rows))), [])


def _ranked(value):
    """An Output Values field -> {header: [values, highest priority first]}, or None where an item
    is not a header, a colon and a quoted list."""
    out = {}
    for item in value.split("\n"):
        h, _, v = item.partition(":")
        if not constructs_fields.QUOTED_LIST.fullmatch(v):
            return None
        out[h.strip()] = re.findall(r'"([^"]*)"', v)
    return out


def construct_named(value):
    """The definition a Construct field names, read from its citation -> (name, path), the path None where the citation leaves it out and "" where the field is a bare name, kept as written
    and read so in the application specs alone."""
    m = constructs_citations.CITATION.fullmatch(value.strip())
    c = reading.parse_citation(m.group(1)) if m else None
    if not c or c.selector or len(c.lineage) != 2 or c.lineage[0] != "Constructs":
        return value.strip(), ""
    return c.lineage[1], c.file or None

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# the fields opening a table, in their order: its name, its key, its required columns and the root's Why last among
# them, so a Why line keeps what the lines before it opened
TABLE_OPENERS = ("Table Name", "Reference Key", "Required", "Why")

# The checks read the same declarations under one set of definitions. Their tables are read-only
# to the checks. Keep diagnostics with them even when the first caller did not request them.
_declarations = ContextVar("declarations", default=None)


@contextlib.contextmanager
def _reuse_declarations():
    token = _declarations.set({})
    try:
        yield
    finally:
        _declarations.reset(token)
