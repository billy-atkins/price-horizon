"""Check DAG tasks and their dependencies."""

import modeling
import expressions
import re


def _reach_from(graph, start):
    seen, todo = set(), list(graph.get(start, ()))
    while todo:
        s = todo.pop()
        if s not in seen:
            seen.add(s)
            todo.extend(graph.get(s, ()))
    return seen

# ---------------------------------------------------------------- DAG

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# a dependency waited for however it ended, `{task} ended`; the one copy of the form, which a task's name never ends in
ENDED = " ended"

# work done outside the specs that leaves facts the tasks after it read, `none, leaving {fact}, {fact}`
LEAVING = re.compile(r'none, leaving (.+)')

# a timeout's literal, `@"{duration}"`, whole
TIMEOUT_LITERAL = re.compile(r'@"[^"]*"')

# the kinds a timeout may be: a FEEL duration, or a value the parser cannot type, a `duration(…)` call among them
DURATION_KINDS = (None, "days and time duration", "years and months duration")


def _dep(text):
    """A Depends On item -> the task it names, its ` ended` set aside."""
    text = text.strip()
    return text[:-len(ENDED)] if text.endswith(ENDED) else text


def _leaves(work):
    """A work cell -> the facts a `none` leaves, or None where the work is not written so."""
    m = LEAVING.fullmatch(work)
    return {f.strip() for f in m.group(1).split(",") if f.strip()} if m else None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
def _dag(r, line, name, fields, tables, found, facts=None):
    """A DAG, what one file decides: the names, the dependencies, the cycles, the guards, the timeouts and
    the tolerated cells; the works, what the tasks give and read, and the Runs When are dag_findings', across files."""
    rule = f"{modeling.RULE} § DAG"
    table = tables[0]
    header, rows = table["header"], table["rows"]
    names = [row[0] for _, row in rows]
    if len(set(names)) != len(names):
        found.append((rule, r, table["line"], "two tasks sharing a name"))
    di = header.index("Depends On")
    known = {f: modeling.kind_of_type(t) for f, (t, _, _) in (facts or {}).items()}
    # each of these columns is written only where some cell of it holds something other than its blank
    for col, blank in (("Guard", "none"), ("Timeout", "none"), ("Tolerated", modeling.answers("Task.Tolerated")[1])):
        if col in header:
            i = header.index(col)
            if all(row[i] == blank for _, row in rows if i < len(row)):
                found.append((rule, r, table["line"], f"a {col} column every cell of which is {blank}"))
    graph = {}
    for ln, row in rows:
        if "," in row[0]:
            found.append((rule, r, ln, f"a task's name holding a comma: {row[0]}"))
        if "and" in row[0].split():
            found.append((rule, r, ln, f"a task's name holding the word and: {row[0]}"))
        if row[0].endswith(ENDED):
            found.append((rule, r, ln, f"a task's name ending in the word ended: {row[0]}"))
        deps = [] if row[di] == "none" else [_dep(d) for d in row[di].split(",")]
        for d in deps:
            if d not in names:
                found.append((rule, r, ln, f"a dependency naming a task the table does not hold: {d}"))
        graph[row[0]] = set(deps)
        if "Guard" in header and header.index("Guard") < len(row) and row[header.index("Guard")] != "none":
            cell = row[header.index("Guard")]
            kind, problems = expressions.check(cell, known)
            for problem in problems:
                found.append((rule, r, ln, f"a guard: {problem}"))
            if kind not in (None, "boolean") and not problems:
                found.append((rule, r, ln, f"a guard giving no yes or no, a {modeling.kind_name(kind)}: {cell}"))
        if "Timeout" in header and header.index("Timeout") < len(row) and row[header.index("Timeout")] != "none":
            cell = row[header.index("Timeout")]
            # the two writings the canon gives: the literal, or a declared fact of a duration type
            if TIMEOUT_LITERAL.fullmatch(cell):
                kind, problems = expressions.check(cell, known)
                for problem in problems:
                    found.append((rule, r, ln, f"a timeout: {problem}"))
                if kind not in DURATION_KINDS and not problems:
                    found.append((rule, r, ln, f"a timeout that is no duration, a {modeling.kind_name(kind)}: {cell}"))
            elif known.get(cell) not in DURATION_KINDS[1:]:
                found.append((rule, r, ln, f"a timeout that is neither a FEEL duration literal nor a declared fact of a duration type: {cell}"))
        if "Tolerated" in header and header.index("Tolerated") < len(row) and row[header.index("Tolerated")] not in modeling.answers("Task.Tolerated"):
            found.append((rule, r, ln, f"a tolerated that is neither {' nor '.join(modeling.answers('Task.Tolerated'))}: {row[header.index('Tolerated')]}"))
    for t in names:
        if t in _reach_from(graph, t):
            found.append((rule, r, table["line"], f"a task that depends on itself, directly or through others: {t}"))
