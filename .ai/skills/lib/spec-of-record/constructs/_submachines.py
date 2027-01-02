"""Submachines for constructs."""

import construct_rules
import modeling
from . import _definitions as constructs_definitions
import expressions
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine § A Submachine State
def submachine_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A submachine state: what its form fixes. A state is governed by the State Machine
    its description names after the words `governed by`, which name a machine only, never a part of one, and never
    nothing; a description citing another machine's whole section names it so; one machine at most; no machine
    governing itself; no protocol machine's state governed; no governed state terminal; and a governed state left, of
    its transitions with no trigger, as its machine's exits have it. A transition with a trigger is UML's group
    Transition, which the form leaves free. A machine extending another governs with its base's states and its own, read
    as one machine, and its own states are left unchecked, its tables holding a part of a machine. `citation` and
    `resolve` are the reference check's own."""
    machines, bases, states_of = {}, {}, {}
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(strip_fences(body), sections(body)):
            if name != "State Machine":
                continue
            values = dict((k, v) for _, k, v in fields)
            if construct_rules.extends(fields):
                bases[(r, lineage)] = [resolve(c, r) for c in citation.findall(values["Extends"])]
            elif len(tables) == 2:
                machines[(r, lineage)] = (values.get("Protocol") == modeling.answers("State Machine.Protocol")[0], tables)
            else:
                continue
            states_of[(r, lineage)] = [row for t in tables if t["header"][:1] == ["State"] for _, row in t["rows"]]

    def with_bases(key):
        """The machine `key` with every machine it extends."""
        todo, got = [key], []
        while todo:
            at = todo.pop()
            if at not in got:
                got.append(at)
                todo += bases.get(at, [])
        return got

    governs = {}
    for (r, lineage), (protocol, (states, transitions)) in machines.items():
        header = transitions["header"]
        off = 1 if header[:1] == ["Name"] else 0
        gi = header.index("Guard") if "Guard" in header else None
        rows = [(tl, t) for tl, t in transitions["rows"] if len(t) > off + 2]
        for ln, row in states["rows"]:
            if len(row) < 4:
                continue
            spans = [m.group(1) for m in modeling.GOVERNED.finditer(row[1])]
            if any(not citation.findall(s) for s in spans):
                found.append((modeling.SUBMACHINE, r, ln, f"the words governed by naming nothing: {row[0]}"))
            named = [c for s in spans for c in citation.findall(s)]
            for c in named:
                if "[" in c:
                    found.append((modeling.SUBMACHINE, r, ln, f"a part of a machine cited after the words governed by: {row[0]}"))
            keys = [resolve(c, r) for c in named if "[" not in c]
            for key in keys:
                if key not in states_of:
                    found.append((modeling.SUBMACHINE, r, ln, f"the words governed by naming no State Machine: {row[0]}"))
            for c in citation.findall(row[1]):
                key = resolve(c, r)
                if "[" not in c and key in states_of and key != (r, lineage) and c not in named:
                    found.append((modeling.SUBMACHINE, r, ln, f"a state citing a machine's whole section without the words governed by: {row[0]}"))
            governing = [key for key in keys if key in states_of]
            if not governing:
                continue
            if protocol:
                found.append((f"{modeling.RULE} § State Machine", r, ln, f"a protocol machine's state governed by a machine: {row[0]}"))
            if len(set(governing)) > 1:
                found.append((modeling.SUBMACHINE, r, ln, f"a state governed by more than one machine: {row[0]}"))
            gov = governing[0]
            governs.setdefault((r, lineage), set()).add(gov)
            if row[3] == modeling.answers("State.Terminal")[0]:
                found.append((modeling.SUBMACHINE, r, ln, f"a governed state that is terminal: {row[0]}"))
                continue
            exits = {s[0] for m in with_bases(gov) for s in states_of.get(m, ()) if len(s) > 3 and s[3] == modeling.answers("State.Terminal")[0]}
            # its machine's end: the transitions with no trigger; one with a trigger is a group Transition
            ends = [(tl, t) for tl, t in rows if t[off] == row[0] and t[off + 2] == modeling.NONE_CELL]
            in_join = any(row[0] in t[off].split(" and ") for _, t in rows if " and " in t[off])
            # a machine with no terminal state is left on its triggers alone; one in a join's From, by the join alone
            if not exits or in_join:
                for tl, _ in ends:
                    why = "whose machine never ends" if not exits else "in a join's From"
                    found.append((modeling.SUBMACHINE, r, tl, f"a governed state {why}, left by a transition with no trigger: {row[0]}"))
                continue
            if len(exits) == 1:
                if len(ends) != 1 or modeling.cell(ends[0][1], gi) != modeling.NONE_CELL:
                    found.append((modeling.SUBMACHINE, r, ln, f"a governed state whose machine has one terminal state, not left by one transition with no trigger and no guard: {row[0]}"))
                continue
            left = []
            for tl, t in ends:
                m = modeling.EXIT.fullmatch(modeling.cell(t, gi))
                if not m or m.group(1) not in exits:
                    found.append((modeling.SUBMACHINE, r, tl, f"a transition from a governed state guarded by no terminal state of its machine: {modeling.cell(t, gi)}"))
                else:
                    left.append(m.group(1))
            for x in sorted(exits - set(left)):
                found.append((modeling.SUBMACHINE, r, ln, f"a governed state left by no transition for its machine's terminal state: {x}"))
            for x in sorted({x for x in left if left.count(x) > 1}):
                found.append((modeling.SUBMACHINE, r, ln, f"a governed state left by two transitions for one terminal state: {x}"))
    # a machine extending another holds the governed states of its base
    for key in bases:
        held = {g for m in with_bases(key) for g in governs.get(m, ())}
        if held:
            governs[key] = held
    # no machine governs itself, directly or through the machines it governs
    for start in governs:
        seen, todo = set(), list(governs[start])
        while todo:
            m = todo.pop()
            if m == start:
                found.append((modeling.SUBMACHINE, start[0], 1, f"a machine governing itself: § {start[1]}"))
                break
            if m not in seen:
                seen.add(m)
                todo.extend(governs.get(m, ()))


def _fact_scopes(text_of, sections, strip_fences):
    """-> {file: {name: (Type, Values, May Be Absent)}}, the facts each file's own Facts sections declare."""
    return {r: modeling.facts_of(modeling.fact_records(strip_fences(body), sections(body))) for r, body in text_of.items()}


def _kinds(facts):
    """{name: (Type, …) or None} -> {name: the kind its Type gives, or None where it has none}."""
    return {n: modeling.kind_of_type(re.sub(r'\s+', " ", d[0])) if d else None for n, d in facts.items()}


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# @canon-spec: specs/methodology/modeling-constructs.md § Time
def _trigger_problems(trigger, kinds):
    """A trigger written in FEEL -> [problem]: its expression in no form FEEL has, or giving no value of its kind."""
    opening = next((o for o in modeling.EXPRESSION_TRIGGERS if trigger.startswith(o)), None)
    if opening is None:
        return []
    kind, problems = expressions.check(trigger[len(opening):], kinds)
    out = [f"a trigger's expression: {p}: {trigger}" for p in problems]
    # FEEL's built-in today() or now(), as the parser resolves a call, a fact's longer name winning
    if {"today", "now"} & expressions.called(trigger[len(opening):], kinds):
        out.append(f"a trigger reading the wall clock by today() or now(), which `after` and `at` read: {trigger}")
    if kind is not None and modeling.kind_name(kind) not in modeling.EXPRESSION_TRIGGERS[opening]:
        out.append(f"a trigger `{opening.strip()}` whose expression gives {modeling.kind_name(kind)}, not "
                   f"{' or '.join(modeling.EXPRESSION_TRIGGERS[opening])}: {trigger}")
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine § What It Means
# @canon-spec: specs/methodology/modeling-constructs.md § Time
def occurrence_findings(text_of, found, sections, strip_fences, citation, resolve):
    """Each trigger written in FEEL in its form, judged with the facts in scope,
    its file's and those its Reads cites, each Reads item in its form; no protocol machine taken on time or a condition; and each Trigger Classes table in its form, its rows
    whole, its classes triggers, a member citing another machine's class reaching it, and no state taking a class and
    one of its members. `citation` and `resolve` are the reference check's own."""
    machine = f"{modeling.RULE} § State Machine"
    scopes = _fact_scopes(text_of, sections, strip_fences)
    machines = {}
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(strip_fences(body), sections(body)):
            if name == "State Machine" and len(tables) == 2:
                machines[(r, lineage)] = tables[1].get("classes")
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        claimed = set()
        for line, name, fields, tables, lineage in modeling.declarations(live, secs):
            values = dict((k, v) for _, k, v in fields)
            if name != "State Machine" or len(tables) != 2:
                continue
            read, bad = modeling.construct_reads(r, values)
            for item in bad:
                found.append((machine, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
            transitions = tables[1]
            if construct_rules.extends(fields):
                # it holds what it adds to its base, so its Trigger Classes table is judged for its form alone
                if transitions.get("classes"):
                    claimed.add(transitions["classes"]["line"])
                    modeling.classes_form(r, transitions["classes"], found)
                continue
            kinds = _kinds(modeling.with_reads(scopes.get(r, {}), read))
            off = 1 if transitions["header"][:1] == ["Name"] else 0
            protocol = values.get("Protocol") == modeling.answers("State Machine.Protocol")[0]
            taken = {}
            for ln, row in transitions["rows"]:
                if off + 2 >= len(row):
                    continue
                trigger = row[off + 2]
                taken.setdefault(row[off], set()).add(modeling.trigger_key(trigger))
                opening = next((o for o in modeling.EXPRESSION_TRIGGERS if trigger.startswith(o)), None)
                if protocol and opening:
                    found.append((machine, r, ln, f"a protocol machine's transition taken on time or a condition: {trigger}"))
                for p in _trigger_problems(trigger, kinds):
                    found.append((machine, r, ln, p))
            classes = transitions.get("classes")
            if not classes:
                continue
            claimed.add(classes["line"])
            members = {}
            for ln, (member, cls) in modeling.classes_form(r, classes, found):
                cited = citation.findall(member)
                if cited and member.strip("` ") == cited[0]:
                    # a member citing another machine's Trigger Classes table stands for every member it gives the class
                    given, seen, todo = [], set(), [resolve(cited[0], r)]
                    while todo:
                        key = todo.pop()
                        if key in seen:
                            continue
                        seen.add(key)
                        for _, rw in (machines.get(key) or {}).get("rows", []):
                            if len(rw) == 2 and rw[1] == cls:
                                inner = citation.findall(rw[0])
                                if inner and rw[0].strip("` ") == inner[0]:
                                    todo.append(resolve(inner[0], key[0]))
                                else:
                                    given.append(rw[0])
                    if not given:
                        found.append((machine, r, ln, f"a member citing no machine whose Trigger Classes table holds the class: {member}"))
                    expanded = [member] + given
                else:
                    expanded = [member]
                    for p in _trigger_problems(member, kinds):
                        found.append((machine, r, ln, f"a Trigger Classes member, {p}"))
                for m in expanded:
                    if protocol and any(m.startswith(o) for o in modeling.EXPRESSION_TRIGGERS):
                        found.append((machine, r, ln, f"a protocol machine's transition taken on time or a condition, by a member of its class: {m}"))
                    if modeling.trigger_key(m) in members:
                        found.append((machine, r, ln, f"a member written twice in a Trigger Classes table, or given twice by its citations: {m}"))
                    members[modeling.trigger_key(m)] = cls
            if classes["header"] != modeling.CLASS_COLUMNS:
                continue
            triggers = set().union(*taken.values()) if taken else set()
            classes_named = {row[1] for _, row in classes["rows"] if len(row) == 2}
            for cls in sorted(classes_named - triggers):
                found.append((machine, r, classes["line"], f"a class no transition's trigger names: {cls}"))
            for state, ts in sorted(taken.items()):
                for member in sorted(m for m in ts if members.get(m) in ts):
                    found.append((machine, r, transitions["line"], f"a state taking a class's trigger and a member's too: {state}, {member}"))
        # a Trigger Classes table, or a table headed Member and Class, that no machine's section holds before a subsection
        lines = live.split(chr(10))
        for i, l in enumerate(lines):
            f = modeling.margin_field(l)
            if f and f["key"] == "Table Name" and (f["value"] or "").strip() == modeling.CLASSES:
                k = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("|")), None)
                if k is not None and k + 1 not in claimed:
                    found.append((machine, r, k + 1, "a Trigger Classes table outside a machine's section, within a subsection of it, or a second in one"))
                    claimed.add(k + 1)
            elif (l.startswith("|") and modeling.cells(l) == modeling.CLASS_COLUMNS and (i == 0 or not lines[i - 1].startswith("|")) and i + 1 not in claimed
                  and not modeling.named_otherwise(lines, i)):
                found.append((machine, r, i + 1, "a table headed Member and Class outside a machine's section, or within a subsection of it"))
