"""Algorithms for constructs."""

import reading
import construct_rules
import modeling
from . import _definitions as constructs_definitions
import re


def io_items(values, key):
    """An Algorithm's Inputs or Output -> [(the item as written, the fact's name)], an Inputs item naming the record
    of another file read for its name."""
    out = []
    for item in [] if values.get(key, "none") == "none" else values[key].split("\n"):
        mm = modeling.READS_ITEM.fullmatch(item.strip())
        out.append((item.strip(), (mm.group(1) if mm and key == "Inputs" else item).strip()))
    return out


def _known_names(values, steps, facts, bind):
    """The facts an Algorithm knows outside its loops -> {name: kind}: its Inputs and its Output, its file's facts,
    and each fact a step sets whole, a run gives or a loop gathers."""
    base = {f: modeling.kind_of_type(t) for f, (t, _, _) in (facts or {}).items()}
    for key in ("Inputs", "Output"):
        for _, n in io_items(values, key):
            base.setdefault(n, None)
    # each split read again with the names the last reading found, until the names hold, so a fact whose name holds
    # ` to ` is known by the cut whose names resolve
    names = None
    for _ in range(len(steps) + 2):
        known = dict(base)
        for _, _, form, _, _, done in steps:
            for fact, kind, how in modeling.step_sets(form, done, bind, names):
                if how != "part":
                    known.setdefault(fact, kind)
        if names is not None and set(known) == set(names):
            break
        names = known
    return known


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def _algorithm(rule, r, line, values, table, steps, facts, bind, found):
    """An Algorithm's own checks, its runs bound by `bind` (a run as written -> its target and bindings, or None)
    -> ({step: whether it goes back}, the unit giving a step the names in scope there with their kinds)."""
    rows = table["rows"]
    for key in ("Inputs", "Output"):
        for item, n in io_items(values, key):
            if not modeling.is_name(n):
                found.append((rule, r, line, f"an Inputs item that is neither a fact's name nor a name, a colon and a citation: {item}"
                              if key == "Inputs" else f"an Output item that is not a fact's name: {item}"))
    known = _known_names(values, steps, facts, bind)
    # each Output fact set on its paths, one its Inputs also name holding, where none sets it, what it was given
    made = {fact for _, _, form, _, _, done in steps for fact, _, _ in modeling.step_sets(form, done, bind, known)}
    inputs = {n for _, n in io_items(values, "Inputs")}
    for item, n in io_items(values, "Output"):
        if n not in made and n not in inputs:
            found.append((rule, r, line, f"an Output fact nothing sets: {item}"))
    loops = [(step, modeling.for_each(form.strip().rstrip("."), known)) for _, step, form, _, _, _ in steps]
    loops = [(step, lp) for step, lp in loops if lp]
    wanted = {n for _, n in io_items(values, "Output")} & made - inputs
    for ln, step, facts_left in modeling.unset_at_ends(steps, loops, wanted, bind, known):
        found += [(rule, r, ln, f"an End reached with an Output fact unset: {fact}, step {step}") for fact in sorted(facts_left)]
    # each loop's body: the steps after it, to its last, inside any loop holding it, never the table's last step
    for step, lp in loops:
        if lp["n"] != step + 1 or lp["m"] < lp["n"] or lp["m"] >= len(rows):
            found.append((rule, r, steps[step - 1][0], f"a loop's body not the steps after it, ending before the last step: step {step}"))
    for a, la in loops:
        for b, lb in loops:
            if a < b <= la["m"] < lb["m"]:
                found.append((rule, r, steps[b - 1][0], f"a loop's body reaching past the body holding it: step {b}"))
    # each loop's item, judged outermost first with the items of the loops holding it in scope
    items = {}

    def scope_at(step):
        s = dict(known)
        for lstep, lp in loops:
            if lp["n"] <= step <= lp["m"] and lstep in items:
                s[items[lstep][0]] = items[lstep][1]
        return s
    for step, lp in loops:
        ln = steps[step - 1][0]
        kind = modeling.expression(rule, r, ln, lp["list"], scope_at(step), found)
        if kind is not None and not (isinstance(kind, tuple) and kind[0] == "list"):
            found.append((rule, r, ln, f"a loop over what is no list: {lp['list']}"))
        items[step] = (lp["item"], kind[1] if isinstance(kind, tuple) and kind[0] == "list" else None)
        if lp["into"] and known.get(lp["into"]) is not None and modeling.kind_name(known[lp["into"]]) != "list":
            found.append((rule, r, ln, f"a loop gathering into a fact that holds no list: {lp['into']}"))
        if lp["order"] is None or lp["order"] not in (modeling.ANY_ORDER, modeling.LEFT_OPEN, modeling.AT_ONCE) and not all(
                modeling.ORDER_KEY.fullmatch(k.strip()) for k in lp["order"].split(", then ")):
            found.append((rule, r, ln, f"a loop's order not written `by` an expression and `ascending` or `descending`, `{modeling.ANY_ORDER}`, `{modeling.LEFT_OPEN}` or `{modeling.AT_ONCE}`: step {step}"))
        elif lp["order"] not in (modeling.ANY_ORDER, modeling.LEFT_OPEN, modeling.AT_ONCE):
            for k in lp["order"].split(", then "):
                modeling.expression(rule, r, ln, modeling.ORDER_KEY.fullmatch(k.strip())["expr"], scope_at(step), found, {lp["item"]: items[step][1]})
        # a pass at once sets only its item and what it gathers: by a computation, a run or a loop it holds
        if lp["order"] == modeling.AT_ONCE:
            for ln2, s2, form2, _, _, done in steps[lp["n"] - 1:lp["m"]]:
                for f in [fact for fact, _, _ in modeling.step_sets(form2, done, bind, known)]:
                    if f not in (lp["item"], lp["fact"]):
                        found.append((rule, r, ln2, f"a pass at once setting a fact other than its item and what it gathers: {f}"))
    back_at = {}
    for ln, step, form, raw, cond, done in steps:
        scope = scope_at(step)
        comparison = form.startswith(modeling.COMPARISON_OPENING)
        if comparison and form.count(modeling.SEPARATOR_OF_BRANCHES) != 1:
            found.append((rule, r, ln, f"a comparison not written in its form: step {step}"))
            back_at[step] = False
            continue
        modeling.jump_form(rule, r, ln, form, raw, found)
        if not comparison and modeling.SEPARATOR_MARK in form:
            found.append((rule, r, ln, f"a comparison's `{modeling.SEPARATOR_MARK}` in a step that is no comparison: step {step}"))
        loop = modeling.for_each(form.strip().rstrip("."), known)
        if not loop and form.startswith("For each"):
            found.append((rule, r, ln, f"a loop over a list not written in its form: step {step}"))
            back_at[step] = False
            continue
        if comparison:
            kind = modeling.expression(rule, r, ln, cond, scope, found)
            if kind is not None and kind != "boolean":
                found.append((rule, r, ln, f"a comparison's condition giving no yes or no: {cond}"))
        for b, body, braw, end in done:
            tail = b.rstrip(". ")
            if any(j[1] for j in modeling.jumps(b)) and not modeling.ends_in_jump(b) or modeling.END.search(b) and not modeling.END_AT_TAIL.search(tail):
                found.append((rule, r, ln, f"a jump or an End that does not end its branch: step {step}"))
            # an End with words after it, outside a computation's or a run's own FEEL
            if not body.startswith(("Set ", "Run ")) and modeling.END_WITH.search(b):
                found.append((rule, r, ln, f"an End with words after it, a result set before it instead: step {step}"))
            if comparison and body.startswith("For each"):
                found.append((rule, r, ln, f"a loop folded into a comparison's branch: step {step}"))
            elif not loop:
                modeling.action(rule, r, ln, step, body, braw, scope, bind, found)
        # a value a condition chooses: one computation, FEEL's if then else
        if comparison:
            sets = [modeling.set(body, known) for _, body, _, _ in done]
            bodies = [body for _, body, _, _ in done]
            ends = [end for _, _, _, end in done]
            facts_set = {s[0] for s in sets if s}
            only_set = all(s or not body for s, body in zip(sets, bodies)) and len(facts_set) == 1
            if only_set and ends[0] == ends[1]:
                found.append((rule, r, ln, f"a comparison whose only work is setting one fact, an if then else: step {step}"))
        for target in [j[1] for j in modeling.jumps(form) if j[1]]:
            if not target.isdigit() or not 1 <= int(target) <= len(rows):
                found.append((rule, r, ln, f"a jump to a step the table does not hold: {target}"))
                continue
            t = int(target)
            if t <= step and not comparison:
                found.append((rule, r, ln, f"a step that is no comparison going back: step {step}"))
            for _, lp in loops:
                if lp["n"] <= step <= lp["m"] and not lp["n"] <= t <= lp["m"]:
                    found.append((rule, r, ln, f"a jump out of a loop's body: step {step} to step {t}"))
                elif lp["n"] <= t <= lp["m"] and not lp["n"] <= step <= lp["m"]:
                    found.append((rule, r, ln, f"a jump into a loop's body from outside it: step {step} to step {t}"))
        back = [b for b, _, _, _ in done if any(j[1] and j[1].isdigit() and int(j[1]) <= step for j in modeling.jumps(b))]
        if comparison and back and len(back) == len(done):
            found.append((rule, r, ln, f"a comparison going back on every branch, with none going forward: step {step}"))
        back_at[step] = bool(back)
        if step == len(rows):
            for b, _, _, _ in done:
                if not (b.rstrip(". ").endswith(modeling.END_WORD) or modeling.jumps(b)):
                    found.append((rule, r, ln, "a last step, or a branch of it, that neither ends nor jumps"))
    return back_at, scope_at


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Algorithm
def algorithm_findings(text_of, found, sections, strip_fences, citation, resolve):
    """Each Algorithm checked whole, once, across files: its own forms, by `_algorithm`; a
    Runs When referring to each construct that runs it, and no other; work running no construct; a run citing an Algorithm
    or a Decision Table, its arguments naming what that construct takes, each one it takes given or known, and giving
    only what it gives; and a Terminates cell where a step goes back or a run recurs, and only there, judged on one
    graph of what runs what. `citation` and `resolve` are the reference check's own."""
    rule = f"{modeling.RULE} § Algorithm"
    decls, facts_in, places, beneath = {}, {}, set(), constructs_definitions.nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        places.update((r, lineage) for lineage in secs)
        facts_in[r] = modeling.facts_of(modeling.fact_records(live, secs))
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def kinds_in(r, names):
        return {n: modeling.kind_of_type(facts_in.get(r, {})[n][0]) if n in facts_in.get(r, {}) else None for n in names}

    def takes(key):
        """The facts a construct run takes and those it gives -> ({name: kind}, {name: kind}): an Algorithm's Inputs
        and Output; a Decision Table's as table_takes and table_gives have them."""
        r = key[0]
        _, name, values, tables = decls[key]
        if name == "Algorithm":
            return (kinds_in(r, [n for _, n in io_items(values, "Inputs")]),
                    kinds_in(r, [n for _, n in io_items(values, "Output")]))
        if not tables:
            return {}, {}
        return kinds_in(r, modeling.table_takes(values, tables[0], facts_in.get(r, {}))), kinds_in(r, modeling.table_gives(values, tables[0]))

    def bind_in(r):
        def bind(raw):
            run = modeling.run(raw)
            if not run:
                return None
            key = modeling.named_whole(run[0], r, modeling.RUN_KINDS, decls, beneath, resolve)
            target = decls.get(key)
            out = dict(cite=run[0], key=key, kind=target[1] if target else None, withs=[], gives=[], unbound=[])
            if not target or target[1] not in modeling.RUN_KINDS:
                out["gives"] = [(g, g, None) for g in run[2]]
                return out
            ins, outs = takes(key)
            for item in run[1]:
                b = modeling.bind(item, ins, True)
                if b:
                    out["withs"].append((b[0], b[1], ins.get(b[0])))
                else:
                    out["unbound"].append(item)
            for item in run[2]:
                b = modeling.bind(item, outs, False) or (item, item)
                out["gives"].append((b[0], b[1], outs.get(b[0])))
            return out
        return bind

    # every Algorithm's steps, read once
    algos, unread = {}, set()
    for key, (line, name, values, tables) in decls.items():
        if name != "Algorithm":
            continue
        if not tables or not modeling.table_ready(tables[0]):
            unread.add(key)
            continue
        rows = tables[0]["rows"]
        if not construct_rules.extends(values) and [row[0] for _, row in rows] != [str(n) for n in range(1, len(rows) + 1)]:
            found.append((rule, key[0], tables[0]["line"], "steps not numbered from 1 in order"))
            unread.add(key)
            continue
        algos[key] = modeling.steps_of(tables[0])

    # what runs what: an Algorithm's run of a construct, a Decision Table's computed cell citing one; and the
    # constructs running an Algorithm: those, a State Machine's Effect and a state's work
    edges, runners = {}, {}
    for key, steps in algos.items():
        bind = bind_in(key[0])
        for _, step, _, _, _, done in steps:
            for _, body, braw, _ in done:
                b = bind(braw) if body.startswith("Run ") else None
                if b and b["kind"] in modeling.RUN_KINDS:
                    edges.setdefault(key, set()).add(b["key"])
                    if b["key"] != key:
                        runners.setdefault(b["key"], set()).add(key)
    for key, (line, name, values, tables) in decls.items():
        cells = []
        if name == "State Machine" and len(tables) == 2:
            if "Description" in tables[0]["header"]:
                d = tables[0]["header"].index("Description")
                cells += [row[d] for _, row in tables[0]["rows"] if d < len(row)]
            if "Effect" in tables[1]["header"]:
                e = tables[1]["header"].index("Effect")
                cells += [row[e] for _, row in tables[1]["rows"] if e < len(row)]
        elif name == "Decision Table" and tables:
            for col in modeling.computed_columns(values, tables[0]):
                i = tables[0]["header"].index(col)
                cells += [row[i] for _, row in tables[0]["rows"] if i < len(row)]
        elif name == "DAG" and tables and "Work" in tables[0]["header"]:
            w = tables[0]["header"].index("Work")
            cells += [row[w] for _, row in tables[0]["rows"] if w < len(row)]
        for cell in cells:
            for c in citation.findall(cell):
                target = modeling.named_whole(c, key[0], modeling.RUN_KINDS, decls, beneath, resolve)
                if target != key and decls.get(target, (0, ""))[1] in modeling.RUN_KINDS:
                    if decls[target][1] == "Algorithm":
                        runners.setdefault(target, set()).add(key)
                    if name == "Decision Table":
                        edges.setdefault(key, set()).add(target)

    def reaches(a, goal, seen):
        for b in sorted(edges.get(a, ())):
            if b == goal or b not in seen and (seen.add(b) or reaches(b, goal, seen)):
                return True
        return False

    for key, steps in algos.items():
        r = key[0]
        line, _, values, tables = decls[key]
        if construct_rules.extends(values):
            continue
        table = tables[0]
        bind = bind_in(r)
        # a fact its Inputs cite from another file, typed by its record as a fact its file declares is
        cited = {n: modeling.READ_FACT(r, modeling.CITATION.findall(item)[0], n) for item, n in io_items(values, "Inputs")
                 if modeling.READ_FACT and modeling.READS_ITEM.fullmatch(item) and len(modeling.CITATION.findall(item)) == 1}
        own = modeling.with_reads(facts_in.get(r, {}), {n: d for n, d in cited.items() if d})
        back_at, scope_at = _algorithm(rule, r, line, values, table, steps, own, bind, found)
        # a Precision: the significant digits each operation keeps, a whole number above zero
        if "Precision" in values and not (re.fullmatch(r'[1-9]\d*', values["Precision"]) and int(values["Precision"]) < 34):
            found.append((rule, r, line, f"a Precision that is no whole number above zero and below FEEL's 34: {values['Precision']}"))
        # a Rounding Mode: one DMN's rounding functions round as, or a fact the Algorithm knows whose Values lie among them
        mode = values.get("Rounding Mode")
        if mode is not None and mode not in modeling.ROUNDING_MODES:
            named = [n for _, n in io_items(values, "Inputs")] + list(facts_in.get(r, {}))
            record = own.get(mode)
            if mode not in named:
                found.append((rule, r, line, f"a Rounding Mode that is neither a mode nor a fact the Algorithm knows: {mode}"))
            elif record and (record[1] == "none" or not set(re.findall(r'"([^"]*)"', record[1])) <= set(modeling.ROUNDING_MODES)):
                found.append((rule, r, line, f"a Rounding Mode naming a fact whose Values hold no mode: {mode}"))
        if "Runs When" in values:
            found += [(rule, r, ln, message) for ln, message in modeling.runs_when_findings(
                key, line, values["Runs When"], runners.get(key, set()), decls, beneath, citation, resolve, unread)]
        ti = table["header"].index("Terminates") if "Terminates" in table["header"] else None
        for ln, step, form, raw, cond, done in steps:
            recurs = False
            for _, body, braw, _ in done:
                b = bind(braw) if body.startswith("Run ") else None
                if not b:
                    # work naming an Algorithm or a Decision Table whole runs it, in no run's form; a part's
                    # reference names a step or a row, and runs nothing
                    if body and not body.startswith(("Set ", "Run ", "For each")):
                        for c in citation.findall(braw):
                            if decls.get(modeling.named_whole(c, r, modeling.RUN_KINDS, decls, beneath, resolve), (0, ""))[1] in modeling.RUN_KINDS:
                                found.append((rule, r, ln, f"work running a construct, a run not written in its form: {c}"))
                    continue
                if b["kind"] not in modeling.RUN_KINDS:
                    if b["kind"] or not b["key"] or b["key"] in places:
                        found.append((rule, r, ln, f"a run citing no Algorithm or Decision Table: {b['cite']}"))
                    continue
                recurs = recurs or b["key"] == key or reaches(b["key"], key, set())
                ins, outs = takes(b["key"])
                named = {n for n, _, _ in b["withs"]}
                for item in b["unbound"]:
                    found.append((rule, r, ln, f"a run naming as an argument no Input the construct run takes: {item}"))
                for n in sorted(n for n in named if n not in ins):
                    found.append((rule, r, ln, f"a run naming as an argument no Input the construct run takes: {n}"))
                for n in sorted(n for n in ins if n not in named and n not in scope_at(step)):
                    found.append((rule, r, ln, f"a run leaving an Input the construct run takes neither given nor known: {n}"))
                for out, fact, kind in b["gives"]:
                    if out not in outs:
                        found.append((rule, r, ln, f"a run giving a fact the construct run does not give: {out}"))
                    elif modeling.differs(kind, scope_at(step).get(fact)):
                        found.append((rule, r, ln, f"a run giving a value of another kind than the fact it is written to: {fact}"))
            # a Terminates cell where a step goes back or a run recurs, and only there
            cell = table["rows"][step - 1][1][ti].strip() if ti is not None else modeling.NONE_CELL
            if cell == modeling.NONE_CELL:
                if back_at.get(step):
                    found.append((rule, r, ln, f"a step going back with no Terminates cell saying why it ends: step {step}"))
                elif recurs:
                    found.append((rule, r, ln, f"a run recurring with no Terminates cell saying why it ends: step {step}"))
            elif not (back_at.get(step) or recurs):
                found.append((rule, r, ln, f"a Terminates cell on a step that neither goes back nor recurs: step {step}"))
            elif modeling.CITATION.fullmatch(cell):
                # the Constraint its end rests on, one some construct enforces
                target = decls.get(resolve(modeling.CITATION.fullmatch(cell).group(1), r))
                if not target or target[1] != "Constraint" or not target[3]:
                    found.append((rule, r, ln, f"a Terminates cell citing no Constraint: {cell}"))
                    continue
                sel = reading.NAMED.search(cell)
                off = 1 if target[3][0]["header"][:1] == ["Name"] else 0
                for _, crow in target[3][0]["rows"]:
                    if (not sel or off and crow[0] == sel.group(1).strip()) and len(crow) > off + 2 \
                            and modeling.NOTHING_ENFORCES.match(modeling.form_of(crow[off + 2])):
                        found.append((rule, r, ln, f"a Terminates cell citing a Constraint nothing enforces: {cell}"))
                        break
            else:
                # the number that shrinks with each pass, as FEEL computes it
                kind = modeling.expression(rule, r, ln, cell, scope_at(step), found)
                if kind is not None and kind != "number":
                    found.append((rule, r, ln, f"a Terminates cell giving no number: step {step}"))
        if ti is not None and all(row[ti] == modeling.NONE_CELL for _, row in table["rows"]):
            found.append((rule, r, table["line"], "a Terminates column every cell of which is none"))
