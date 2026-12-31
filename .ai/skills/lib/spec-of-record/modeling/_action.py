"""Action for constructs."""

import feel
from . import _fields as constructs_fields
import re


# ---------------------------------------------------------------- Algorithm

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
# a step's forms, as the section writes them: a run's head, a loop over a list and its orders, and an End followed by
# words, a result named in the End rather than set
RUN_HEAD = re.compile(r'Run (?P<cite>`[^`]+`)(?P<rest>.*)')
FOR_EACH = re.compile(r'For each (?P<rest>.+): steps (?P<n>\d+) to (?P<m>\d+)')
GATHERING = re.compile(r'(?P<rest>.+), gathering (?P<fact>.+?) into (?P<into>.+)')
ORDER_KEY = re.compile(r'by (?P<expr>.+?) (?P<way>ascending|descending)')
ANY_ORDER, LEFT_OPEN, AT_ONCE = "in any order", "in an order the system leaves open", "at once"
END_WITH = re.compile(r'(?:^|[,.;] )' + constructs_fields.END_WORD + r'\s+\w')
CONTINUE_WORD = "continue"
PART = re.compile(r'(?P<fact>[^.]+?)(?:\.(?P<path>.+))?')

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# the rounding modes, as DMN's rounding functions name them
ROUNDING_MODES = ("half even", "half up", "half down", "up", "down", "ceiling", "floor")


def _names_in(text, declared=()):
    """The names a FEEL expression reads, its functions and the names it binds aside: each declared fact it holds,
    and each other name, read with the declared facts in scope, so a declared name holding a word FEEL keeps reads
    whole."""
    seen = []
    feel.check(text, {n: None for n in declared}, lambda n: seen.append(n) or True, seen)
    return list(dict.fromkeys(seen))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _set(body, names=None):
    """A computation -> (its fact, the part's path or None, its expression), split at the ` to ` whose sides read as
    a fact or its part and a FEEL expression; None for no computation in its form."""
    if not body.startswith("Set "):
        return None
    text = body[4:]
    found = []
    for m in re.finditer(r'(?= to )', text):
        lhs, rhs = text[:m.start()].strip(), text[m.start() + 4:].strip()
        part = PART.fullmatch(lhs)
        name = part["fact"].strip() if part else ""
        if constructs_fields._is_name(name) and rhs and constructs_fields._feel(rhs):
            found.append((name, part["path"], rhs))
    if names is not None:
        found.sort(key=lambda s: any("no fact declares" in p for p in feel.check(s[2], dict(names))[1]))
    return found[0] if found else None


def _run(raw):
    """A run as written, its citation kept -> (citation, [each `with` item], [each item it gives]), the items as
    written, bound to the construct run's own names by `_bind`; None for no run in its form."""
    m = RUN_HEAD.fullmatch(raw.strip())
    if not m:
        return None
    rest, gives = m["rest"], []
    g = rest.rfind(", giving ")
    if g >= 0:
        gives = [x.strip() for x in rest[g + len(", giving "):].split(",")]
        rest = rest[:g]
    withs = []
    if rest.strip():
        if not rest.startswith(" with "):
            return None
        withs = [x.strip() for x in rest[len(" with "):].split(", with ")]
    return m["cite"], withs, gives


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _bind(item, names, argument):
    """A run's `with` item, `{input} as {expression}`, or what it gives, `{output}` or `{output} as {fact}` ->
    (the construct's name, the expression or the fact), split at the ` as ` whose left side is a name the construct
    run has, else at the first whose left side is a name and whose right side is FEEL or a name; None where none
    is."""
    if not argument and item in names:
        return item, item
    cuts = [(item[:m.start()].strip(), item[m.start() + 4:].strip()) for m in re.finditer(r'(?= as )', item)]
    fits = [(a, b) for a, b in cuts if constructs_fields._is_name(a) and b and (constructs_fields._feel(b) if argument else constructs_fields._is_name(b))]
    for a, b in fits:
        if a in names:
            return a, b
    if fits:
        return fits[0]
    return None if argument or not constructs_fields._is_name(item) else (item, item)


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _for_each(text, names=None):
    """A loop over a list -> {item, list, order, fact, into, n, m}, split at the ` of ` whose left side is a name and
    whose list is FEEL, preferring, where the names known are given, the cut whose list reads with no name unknown;
    None for no loop in its form."""
    m = FOR_EACH.fullmatch(text)
    if not m:
        return None
    whole = m["rest"]
    cuts = list(reversed([k.start() for k in re.finditer(r' of ', whole)]))
    if names is not None:
        def resolves(cut):
            lst = whole[cut + 4:].split(", by ")[0].split(", gathering ")[0].split(", in ")[0].split(", at once")[0]
            return not any("no fact declares" in p for p in feel.check(lst, dict(names))[1])
        cuts = [c for c in cuts if resolves(c)] + [c for c in cuts if not resolves(c)]
    for cut in cuts:
        item, rest, fact, into = whole[:cut].strip(), whole[cut + 4:], None, None
        g = GATHERING.fullmatch(rest)
        if g:
            rest, fact, into = g["rest"], g["fact"].strip(), g["into"].strip()
        order = next((o for o in (ANY_ORDER, LEFT_OPEN, AT_ONCE) if rest.endswith(", " + o)), None)
        if order:
            lst = rest[:-len(order) - 2].strip()
        else:
            k = rest.find(", by ")
            lst, order = (rest.strip(), None) if k < 0 else (rest[:k].strip(), rest[k + 2:].strip())
        if constructs_fields._is_name(item) and constructs_fields._feel(lst):
            return dict(item=item, list=lst, order=order, fact=fact, into=into, n=int(m["n"]), m=int(m["m"]))
    return None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _expression(rule, r, ln, text, known, found, bound=None):
    """A FEEL expression a step writes, judged with the facts the step may name in scope -> its kind."""
    names = dict(known)
    names.update(bound or {})
    kind, problems = feel.check(text, names)
    for p in problems:
        found.append((rule, r, ln, f"{p}: {text}"))
    return kind


def _kind_name(kind):
    """A kind's name, a Facts record's `word` being FEEL's `string`."""
    name = kind if isinstance(kind, str) else kind[0] if isinstance(kind, tuple) else None
    return "string" if name == "word" else name


def _differs(a, b):
    """Whether two kinds, each known, differ: a list from a context, a number from a string, and so on."""
    x, y = _kind_name(a), _kind_name(b)
    return x is not None and y is not None and x not in ("function", "fn") and y not in ("function", "fn") and x != y


def _parts(text):
    """A step's text, its code spans blanked -> (its condition or None, [(each branch, where it starts)]). A
    comparison's condition is the longest text before a comma that FEEL reads as an expression."""
    if not text.startswith(constructs_fields.COMPARISON_OPENING) or text.count(constructs_fields.SEPARATOR_OF_BRANCHES) != 1:
        return None, [(text, 0)]
    head, second = text[len(constructs_fields.COMPARISON_OPENING):].split(constructs_fields.SEPARATOR_OF_BRANCHES)
    start = len(constructs_fields.COMPARISON_OPENING)
    second_at = start + len(head) + len(constructs_fields.SEPARATOR_OF_BRANCHES)
    cuts = [i for i in range(len(head)) if head.startswith(", ", i)]
    for i in reversed(cuts):
        if constructs_fields._feel(head[:i]):
            return head[:i], [(head[i + 2:], start + i + 2), (second, second_at)]
    if cuts:
        return head[:cuts[0]], [(head[cuts[0] + 2:], start + cuts[0] + 2), (second, second_at)]
    return head, [("", start + len(head)), (second, second_at)]


def _clause(branch, at):
    """A branch and where it starts -> (what it does, where that starts, how it ends: ('jump', n), ('end',) or
    ('next',))."""
    lead = len(branch) - len(branch.lstrip())
    text = branch.strip().rstrip(".")
    js = [j for j in constructs_fields.jumps(text) if j[1]]
    if js and constructs_fields._ends_in_jump(text):
        body, end = text[:js[-1][2]], ("jump", js[-1][1])
    elif constructs_fields.END_AT_TAIL.search(text):
        body, end = text[:len(text) - len(constructs_fields.END_WORD)], ("end",)
    else:
        body, end = text, ("next",)
    body = body.strip().rstrip(",.").strip()
    body = re.sub(r'(?:,| and)\s*' + CONTINUE_WORD + r'$', "", body).strip()
    return ("" if body == CONTINUE_WORD else body), at + lead, end


def table_ready(table):
    """Whether an Algorithm's table is one its steps can be read from: headed Step and Action, each row as wide as its
    header; any other is reported by the checks of its form, each file's own."""
    header = table["header"]
    form = constructs_fields.FORMS["Algorithm"][0]
    return header[:len(form)] == form and all(len(row) == len(header) for _, row in table["rows"])


def steps_of(table):
    """An Algorithm's table, numbered from 1 in order -> [(line, step, its text with code spans blanked, as written,
    condition, [(branch, body, body as written, end)])]."""
    out = []
    for k, (ln, row) in enumerate(table["rows"], 1):
        form, raw = constructs_fields._form_of(row[1]), row[1]
        cond, branches = _parts(form)
        done = []
        for b, at in branches:
            body, start, end = _clause(b, at)
            done.append((b, body, raw[start:start + len(body)], end))
        out.append((ln, k, form, raw, cond, done))
    return out


def _step_sets(form, done, bind, names=None):
    """What one step sets -> [(fact, kind, how)], the one reading of setting the checks share. `how` is "computed" for
    a computation setting a whole fact, "part" for one setting a part of it, "given" for a fact a run gives and
    "gathered" for the list a loop gathers. The kind is known for a given fact alone, and None for any other."""
    out = []
    loop = _for_each(form.strip().rstrip("."), names)
    if loop and loop["into"]:
        out.append((loop["into"], None, "gathered"))
    for _, body, raw, _ in done:
        s, b = _set(body, names), bind(raw)
        if s:
            out.append((s[0], None, "computed" if s[1] is None else "part"))
        if b:
            out += [(fact, kind, "given") for _, fact, kind in b["gives"]]
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _unset_at_ends(steps, loops, wanted, bind, known):
    """-> [(line, step, the facts of `wanted` a path to an End of that step sets nowhere)]. What each step is surely
    reached with is what every way to it sets; a loop's body may take no pass, so what only it sets is never sure
    after the loop, but the list the loop gathers is. A computation setting a part replaces that part of the value a
    fact already holds, so it sets no fact whole."""
    reached, left, waiting = {1: set()}, {}, [1]

    def go(target, held):
        if not 1 <= target <= len(steps):
            return
        was = reached.get(target)
        now = held if was is None else was & held
        if now != was:
            reached[target] = now
            waiting.append(target)
    bodies = dict(loops)
    while waiting:
        step = waiting.pop()
        ln, _, form, _, _, done = steps[step - 1]
        left.pop(step, None)
        held = reached[step]
        within = max((lp["n"] for lp in bodies.values() if lp["n"] <= step <= lp["m"]), default=0)
        last = next((lp["m"] for lp in bodies.values() if lp["n"] == within), len(steps))
        if step in bodies:
            after = held | ({bodies[step]["into"]} if bodies[step]["into"] else set())
            go(step + 1, held)
            if bodies[step]["m"] < last or not within:
                go(bodies[step]["m"] + 1, after)
            continue
        for branch in done:
            after = held | {fact for fact, _, how in _step_sets(form, [branch], bind, known) if how != "part"}
            end = branch[3]
            if end[0] == "end":
                if wanted - after:
                    left[step] = (ln, step, left.get(step, (0, 0, set()))[2] | wanted - after)
            elif end[0] == "jump":
                go(int(end[1]) if end[1].isdigit() else 0, after)
            elif step < last:  # a body's last step takes the next pass, which reaches nothing with more than its first
                go(step + 1, after)
    return [left[step] for step in sorted(left)]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _action(rule, r, ln, step, body, raw, known, bind, found):
    """A branch's or a step's action: a computation, a run, work in words, or nothing; a value written to a fact, a
    part or an Input of the kind it holds."""
    if not body:
        return
    if body.startswith("Set "):
        s = _set(body, known)
        if not s:
            found.append((rule, r, ln, f"a computation not written `Set` a fact or its part `to` a FEEL expression: step {step}"))
            return
        target_kind = known.get(s[0])
        if s[1]:
            # a part set by FEEL's context put: each step of its path a name, none of them reaching through a list
            steps_of_path = s[1].split(".")
            if not all(constructs_fields._is_name(p.strip()) for p in steps_of_path):
                found.append((rule, r, ln, f"a part set by a path that is not names joined by `.`: {s[0]}.{s[1]}"))
                target_kind = None
            elif any(_kind_name(feel.check(".".join([s[0]] + steps_of_path[:k]), known)[0]) == "list"
                     for k in range(len(steps_of_path))):
                found.append((rule, r, ln, f"a part set through a list, which FEEL's context put does not reach: {s[0]}.{s[1]}"))
                target_kind = None
            else:
                target_kind = _expression(rule, r, ln, f"{s[0]}.{s[1]}", known, found)
        kind = _expression(rule, r, ln, s[2], known, found)
        if _differs(kind, target_kind):
            found.append((rule, r, ln, f"a value of another kind than the fact or part it is written to: step {step}"))
    elif re.match(r'(?i)set\b', body):
        found.append((rule, r, ln, f"a computation not written `Set` a fact or its part `to` a FEEL expression: step {step}"))
    elif body.startswith("Run "):
        b = bind(raw)
        if not b:
            found.append((rule, r, ln, f"a run not written `Run`, a citation, its arguments and the facts it gives: step {step}"))
            return
        for name, expr, kind_wanted in b["withs"]:
            kind = _expression(rule, r, ln, expr, known, found)
            if _differs(kind, kind_wanted):
                found.append((rule, r, ln, f"an argument of another kind than the Input it gives: {name}"))
