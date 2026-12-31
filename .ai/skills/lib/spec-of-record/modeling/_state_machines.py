"""State machines for constructs."""

import feel
from . import _classes_table as constructs_classes_table
from . import _declarations as constructs_declarations
from . import _feel as constructs_feel
from . import _fields as constructs_fields
from . import _forms as constructs_forms
import re


# ---------------------------------------------------------------- State Machine

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def _machine(r, line, name, fields, tables, found, facts=None):
    rule = f"{constructs_declarations.RULE} § {name}"
    states, transitions = tables
    # where From stands: after a Name column, where the table opens with one
    off = 1 if transitions["header"][:1] == ["Name"] else 0
    # a Guard or an Effect column is written only where some cell of it is not none
    for col in ("Guard", "Effect"):
        if col in transitions["header"]:
            i = transitions["header"].index(col)
            if all(i < len(row) and row[i] == constructs_fields.NONE_CELL for _, row in transitions["rows"]):
                found.append((rule, r, transitions["line"], f"a{'n' if col == 'Effect' else ''} {col} column every cell of which is none"))
    # a protocol machine runs no effect and takes no transition with no trigger
    if dict((k, v) for _, k, v in fields).get("Protocol") == constructs_declarations.answers("State Machine.Protocol")[0]:
        if "Effect" in transitions["header"]:
            found.append((rule, r, transitions["line"], "a protocol machine with an Effect column"))
        for ln, row in transitions["rows"]:
            if row[off + 2] == constructs_fields.NONE_CELL:
                found.append((rule, r, ln, "a protocol machine's transition with no trigger"))
    names = [row[0] for _, row in states["rows"]]
    for ln, row in states["rows"]:
        if "," in row[0] or "and" in row[0].split():
            found.append((rule, r, ln, f"a state's name holding a comma or the word and: {row[0]}"))
        if row[2] not in constructs_declarations.answers("State.Initial") or row[3] not in constructs_declarations.answers("State.Terminal"):
            pair = constructs_declarations.answers("State.Initial")
            issue = f"neither {' nor '.join(pair)}" if pair == constructs_declarations.answers("State.Terminal") else "outside the declared answers"
            found.append((rule, r, ln, f"a state's initial or terminal {issue}: {row[0]}"))
    if len(set(names)) != len(names):
        found.append((rule, r, states["line"], "two states sharing a name"))
    initial = [row[0] for _, row in states["rows"] if row[2] == constructs_declarations.answers("State.Initial")[0]]
    terminal = {row[0] for _, row in states["rows"] if row[3] == constructs_declarations.answers("State.Terminal")[0]}
    if len(initial) != 1:
        found.append((rule, r, states["line"], f"{'no initial state' if not initial else 'more than one initial state'}"))
    known = set(names)
    edges, triggers, outgoing = [], {}, set()
    forks, joins = [], []
    for ln, row in transitions["rows"]:
        frm, to, trig = row[off], row[off + 1], row[off + 2]
        if "," in frm:
            found.append((rule, r, ln, f"a From listing states: {frm}"))
            continue
        froms = [s.strip() for s in frm.split(" and ")]
        tos = [s.strip() for s in to.split(" and ")]
        for s in froms + tos:
            if s not in known:
                found.append((rule, r, ln, f"a From or To naming a state the States table does not hold: {s}"))
        if len(froms) > 1:
            joins.append((ln, frozenset(froms)))
        if len(tos) > 1:
            forks.append((ln, frozenset(tos)))
        for f in froms:
            outgoing.add(f)
            for t in tos:
                edges.append((f, t))
    for s in names:
        if s not in terminal and s not in outgoing:
            found.append((rule, r, states["line"], f"a state that is not terminal with no way out: {s}"))
        if s in terminal and s in outgoing:
            found.append((rule, r, states["line"], f"a terminal state with a way out: {s}"))
    if len(initial) == 1:
        reached = _reach(initial[0], edges)
        for s in names:
            if s not in reached:
                found.append((rule, r, states["line"], f"a state the initial state cannot reach: {s}"))
    _forks_and_joins(r, rule, forks, joins, edges, found)
    _choices(r, rule, transitions, off, found)


def _reach(start, edges):
    seen, todo = {start}, [start]
    while todo:
        s = todo.pop()
        for a, b in edges:
            if a == s and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def _forks_and_joins(r, rule, forks, joins, edges, found):
    """Every fork is closed by one join from states its branches reach, and a join closes one fork:
    a pairing of forks and joins sought whole, so an outer fork never takes an inner fork's join."""
    can = []
    for _, branches in forks:
        reach = set()
        for b in branches:
            reach |= _reach(b, edges)
        can.append([j for j, (_, froms) in enumerate(joins) if froms <= reach])
    closer = {}  # join -> fork

    def take(f, tried):
        for j in can[f]:
            if j not in tried:
                tried.add(j)
                if j not in closer or take(closer[j], tried):
                    closer[j] = f
                    return True
        return False

    for f, (ln, _) in enumerate(forks):
        if not take(f, set()):
            found.append((rule, r, ln, "a fork no join closes"))
    for j, (ln, _) in enumerate(joins):
        if j not in closer:
            found.append((rule, r, ln, "a join no fork opens"))

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# a guard's test of one fact, as a conjunct of its guard: a comparison, `in`, `between`, or a question alone or within
# `not(…)`; a value a literal FEEL writes, which the cell it becomes tests as itself
CONJUNCT = (
    ("cmp", re.compile(r'(?P<f>[^<>=!()"]+?)\s*(?P<op><=|>=|!=|<|>|=)\s*(?P<v>.+)')),
    ("in", re.compile(r'(?P<f>[^<>=!()"]+?) in (?P<v>[\[\]\(][^,]*\.\.[^,]*[\]\)\[])')),
    ("in", re.compile(r'(?P<f>[^<>=!()"]+?) in \((?P<v>.+)\)')),
    ("between", re.compile(r'(?P<f>[^<>=!()"]+?) between (?P<a>.+?) and (?P<b>.+)')),
    ("not", re.compile(r'not\((?P<f>[^<>=!()"]+)\)')),
    ("bare", re.compile(r'(?P<f>[^<>=!()"]+)')),
)
VALUE = re.compile(r'"[^"]*"|true|false|null')

# a guard of another of FEEL's forms, read and never decided: one test the checks set aside
GENERAL = ""


def _conjuncts(text):
    """A guard's conjuncts: split at each `and` outside quotes, brackets and braces, a `between`'s own `and` and the
    one in `date and time(…)` aside."""
    parts, cur, depth, quoted, between, i = [], "", 0, False, 0, 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            quoted = not quoted
        elif not quoted and ch in "[({":
            depth += 1
        elif not quoted and ch in "])}":
            depth -= 1
        if not quoted and depth == 0 and re.match(r'\bbetween\b', text[i:]) and (i == 0 or not text[i - 1].isalnum()):
            between += 1
        if not quoted and depth == 0 and text.startswith(" and ", i) and not text.startswith(" and time(", i):
            if between:
                between -= 1
            else:
                parts.append(cur.strip())
                cur, i = "", i + 5
                continue
        cur += ch
        i += 1
    return parts + [cur.strip()]


def _conjunct(part):
    """A conjunct -> (fact, its cell, whether it tests the fact as a boolean), or None where it is no test of one fact
    the checks read."""
    for kind, pattern in CONJUNCT:
        m = pattern.fullmatch(part)
        if not m:
            continue
        f = m["f"].strip()
        if not constructs_fields._is_name(f) or kept_words(f):
            return None
        if kind == "cmp":
            v, op = m["v"].strip(), m["op"]
            boolean = v in ("true", "false")
            if op == "=":
                cell = v if VALUE.fullmatch(v) or constructs_fields._value(v) else "= " + v
            elif op == "!=":
                cell = f"not({v})" if VALUE.fullmatch(v) or constructs_fields._value(v) else None
            else:
                cell = f"{op} {v}"
            return (f, cell, boolean) if cell else None
        if kind == "in":
            return f, m["v"].strip(), False
        if kind == "between":
            return f, f"[{m['a'].strip()}..{m['b'].strip()}]", False
        return f, "false" if kind == "not" else "true", True
    return None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard(text):
    """An exclusive choice's guard, a FEEL boolean expression -> {fact: cell} where it is a conjunction of tests of
    facts, each fact tested once, {GENERAL: a test set aside} for any other FEEL boolean, or None for one in no form
    FEEL has or giving no yes or no; `none` tests no fact."""
    if text.strip() == constructs_fields.NONE_CELL:
        return {}
    kind, problems = feel.check(text, {}, lambda n: True)
    if any("no form FEEL has" in p for p in problems) or kind not in (None, "boolean"):
        return None
    out = {}
    if _disjunctive(text):
        return {GENERAL: (False, [("sym", text, ())])}
    for part in _conjuncts(text):
        c = _conjunct(part)
        if c is None or c[0] in out:
            return {GENERAL: (False, [("sym", text, ())])}
        out[c[0]] = constructs_feel.feel(c[1])
    return out


def kept_words(name):
    """The words FEEL keeps that a name holds, which a fact a guard tests holds none of."""
    return [w for w in name.rstrip("?").split() if w in feel.KEYWORDS]


def _disjunctive(text):
    """Whether a guard joins anything by `or` outside quotes, brackets and braces, and so is no conjunction."""
    depth, quoted = 0, False
    for i, ch in enumerate(text):
        if ch == '"':
            quoted = not quoted
        elif not quoted and ch in "[({":
            depth += 1
        elif not quoted and ch in "])}":
            depth -= 1
        elif not quoted and depth == 0 and text.startswith(" or ", i):
            return True
    return False


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def kept_word_facts(text):
    """The facts a guard's conjuncts test whose names hold a word FEEL keeps."""
    out = []
    for part in _conjuncts(text) if text.strip() != constructs_fields.NONE_CELL and not _disjunctive(text) else []:
        for _, pattern in CONJUNCT:
            m = pattern.fullmatch(part)
            if m and kept_words(m["f"].strip()) and constructs_fields._is_name(m["f"].strip()):
                out.append(m["f"].strip())
                break
    return out


def boolean_facts(text):
    """The facts a guard tests as booleans: alone, within `not(…)`, or against `true` or `false`."""
    if text.strip() == constructs_fields.NONE_CELL or _disjunctive(text):
        return []
    return [c[0] for c in (_conjunct(p) for p in _conjuncts(text)) if c and c[2]]


def _choice_groups(transitions, off):
    """A machine's transitions by the state they leave and their trigger -> {(From, Trigger): [(line, guard)]}, a
    table with no Guard column guarding each transition by none."""
    gi = transitions["header"].index("Guard") if "Guard" in transitions["header"] else None
    groups = {}
    for ln, row in transitions["rows"]:
        # two triggers in FEEL are one where their tokens are
        trig = constructs_classes_table.trigger_key(row[off + 2] or constructs_fields.NONE_CELL)
        groups.setdefault((row[off], trig), []).append((ln, row[gi] if gi is not None else constructs_fields.NONE_CELL))
    return groups


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def _choices(r, rule, transitions, off, found):
    """An exclusive choice: two or more transitions from one state on one trigger, or on none,
    whose guards, read as a Unique Decision Table over their facts where each is a conjunction of tests of facts,
    never both hold; the facts a guard compares a fact with are `guard_fact_findings`' across files."""
    groups = _choice_groups(transitions, off)
    for (frm, trig), rows in groups.items():
        if len(rows) < 2:
            continue
        parsed = []
        for ln, g in rows:
            p = guard(g)
            kept = kept_word_facts(g)
            for f in kept:
                found.append((rule, r, ln, f"a fact a guard tests whose name holds a word FEEL keeps: {f}"))
            for f in boolean_facts(g) if p is not None else ():
                if not constructs_fields.QUESTION.fullmatch(f):
                    found.append((rule, r, ln, f"a boolean fact a guard tests whose name asks no question: {f}"))
            if p is None:
                if not kept:
                    found.append((rule, r, ln, f"an exclusive choice's guard in no form FEEL has, or giving no yes or no: {g}"))
            elif any(not constructs_forms.symbolic(c) and not any(constructs_forms.matches(c, x) for x in constructs_forms._points(c)) for c in p.values()):
                found.append((rule, r, ln, f"a guard no case meets: {g}"))
            parsed.append((ln, p))
        kinds = {}
        for _, p in parsed:
            for fact, c in (p or {}).items():
                kinds.setdefault(fact, set()).update(constructs_forms._kind(c))
        for fact, ks in kinds.items():
            if len(ks) > 1:
                found.append((rule, r, rows[0][0], f"an exclusive choice's fact tested as values of more than one kind: {fact}"))
        for a in range(len(parsed)):
            for b in range(a + 1, len(parsed)):
                (la, ga), (lb, gb) = parsed[a], parsed[b]
                if ga is None or gb is None:
                    continue
                named = set(ga) | set(gb)
                if all(constructs_forms.overlap(ga.get(f, constructs_feel.feel("-")), gb.get(f, constructs_feel.feel("-"))) for f in named):
                    found.append((rule, r, lb, f"two guards from {frm} on {trig} that can both hold"))
SUBMACHINE = "modeling-constructs.md § Constructs § State Machine § A Submachine State"

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine § A Submachine State
# the words naming a state's governing machine, then its citations; and the guard naming the terminal state reached
GOVERNED = re.compile(r"governed by((?: *`[^`]+`(?:,? (?:and )?)?)*)", re.I)
EXIT = re.compile(r'exit = "([^"]+)"')


def _cell(row, i):
    return row[i] if i is not None and i < len(row) else constructs_fields.NONE_CELL
