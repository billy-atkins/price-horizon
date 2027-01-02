"""Graphs for constructs."""

import construct_rules
import modeling
from . import _algorithms as constructs_algorithms
from . import _dag as constructs_dag
from . import _definitions as constructs_definitions
from . import _submachines as constructs_submachines
import expressions


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG § A Sure Giver
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG § A Task's End
def dag_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A DAG, across files: each task's work `none`, `none, leaving` facts the file declares or the DAG's
    Reads cites, or the citation of an Algorithm, a Decision Table or a DAG, whole, a table's outcome columns facts of
    either; each Reads item in its form; no
    DAG holding itself through the DAGs its tasks cite; `ended` waited for only of a task that can end other than done, and `true`
    tolerated only of one that can fail; no two tasks free at once giving one fact or one reading, by its work or its guard, what
    the other gives, no task reading what a task after it gives, and a fact read that no task before the reader gives
    surely declared May Be Absent; and a Runs When naming each DAG and State Machine that runs the DAG, and no other.
    `citation` and `resolve` are the reference check's own."""
    rule = f"{modeling.RULE} § DAG"
    decls, facts_in, places, beneath = {}, {}, set(), constructs_definitions.nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        places.update((r, lineage) for lineage in secs)
        facts_in[r] = modeling.facts_of(modeling.fact_records(live, secs))
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def outcomes_of(key):
        """The facts a Decision Table gives, its outcome columns."""
        _, _, values, tables = decls[key]
        return set(modeling.table_gives(values, tables[0])) if tables else set()

    def reads_of(key):
        """The facts a Decision Table reads, those its run takes."""
        _, _, values, tables = decls[key]
        return set(modeling.table_takes(values, tables[0], facts_in[key[0]])) if tables else set()

    # each DAG's tasks, their works resolved; a nested DAG's gives are its tasks' gives, resolved after all are read
    dags, nested, dag_facts = {}, {}, {}
    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name != "DAG" or not tables or construct_rules.extends(values):
            continue
        header = tables[0]["header"]
        if header[:3] != modeling.FORMS["DAG"][0]:
            continue  # its form is the declaring check's to report
        wi, di = header.index("Work"), header.index("Depends On")
        col = {c: header.index(c) for c in ("Guard", "Timeout", "Tolerated") if c in header}
        read, bad = modeling.construct_reads(r, values)
        for item in bad:
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        facts = dag_facts[(r, lineage)] = modeling.with_reads(facts_in[r], read)
        known = constructs_submachines._kinds(facts)
        tasks = {}
        for ln, row in tables[0]["rows"]:
            if len(row) != len(header):
                continue
            items = [] if row[di] == "none" else [d.strip() for d in row[di].split(",")]
            deps = {constructs_dag._dep(d) for d in items}
            ended = {constructs_dag._dep(d) for d in items if d.endswith(constructs_dag.ENDED)}
            work, leaves = row[wi], constructs_dag._leaves(row[wi])
            key = target = None
            if leaves is not None:
                for f in sorted(leaves - set(facts)):
                    found.append((rule, r, ln, f"a `none` leaving a fact nothing declares: {f}"))
            elif work != "none":
                c = citation.fullmatch(work)
                key = modeling.named_whole(c.group(1), r, modeling.WORK_KINDS, decls, beneath, resolve) if c else None
                target = decls.get(key)
                if c and not key:
                    found.append((rule, r, ln, f"a work citing a part of a construct, which runs nothing: {work}"))
                elif not c or ((target or key in places) and (not target or target[1] not in modeling.WORK_KINDS)):
                    found.append((rule, r, ln, f"a work that is neither `none` nor the citation of an Algorithm, a Decision Table or a DAG: {work}"))
                elif target and target[1] == "DAG":
                    nested.setdefault((r, lineage), set()).add(key)
                elif target and target[1] == "Decision Table":
                    for h in sorted(outcomes_of(key) - set(facts)):
                        found.append((rule, r, ln, f"a Decision Table a task runs whose outcome column no fact declares: {h}"))
            cell = lambda c, blank: row[col[c]] if c in col else blank
            guard_reads = []  # the names the guard uses, which the expression check collects
            if cell("Guard", "none") != "none":
                expressions.check(cell("Guard", "none"), known, used=guard_reads)
            tasks[row[0]] = {
                "line": ln, "deps": deps, "ended": ended, "leaves": leaves or set(),
                "work": key if target else None,
                "kind": target[1] if target else None,
                "guarded": cell("Guard", "none") != "none", "timed": cell("Timeout", "none") != "none",
                "tolerated": cell("Tolerated", modeling.answers("Task.Tolerated")[1]) == modeling.answers("Task.Tolerated")[0], "guard_reads": set(guard_reads),
            }
        dags[(r, lineage)] = (line, tables[0]["line"], tasks)

    # an extending DAG's tasks run the DAGs they cite, though its tables are checked for their form alone
    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name == "DAG" and tables and construct_rules.extends(values) and "Work" in tables[0]["header"]:
            wi = tables[0]["header"].index("Work")
            for _, row in tables[0]["rows"]:
                c = citation.fullmatch(row[wi]) if wi < len(row) else None
                key = modeling.named_whole(c.group(1), r, ("DAG",), decls, beneath, resolve) if c else None
                if key and decls.get(key, (0, ""))[1] == "DAG":
                    nested.setdefault((r, lineage), set()).add(key)
    # a DAG holding itself through the DAGs its tasks' work cites
    for key in sorted(nested):
        if key in constructs_dag._reach_from(nested, key):
            found.append((rule, key[0], decls[key][0], f"a DAG holding itself through the tasks it cites: § {key[1]}"))

    def gives_of(key, seen=()):
        """What a construct's run gives: an Algorithm's Output, a table's outcomes, a nested DAG's tasks' gives."""
        kind = decls[key][1]
        if kind == "Algorithm":
            return {n for _, n in constructs_algorithms.io_items(decls[key][2], "Output")}
        if kind == "Decision Table":
            return outcomes_of(key)
        if kind == "DAG" and key in dags and key not in seen:
            return set().union(*(task_gives(t, seen + (key,)) for t in dags[key][2].values()), set())
        return set()

    def task_gives(t, seen=()):
        return gives_of(t["work"], seen) if t["work"] else t["leaves"]

    shadow_of = {}

    def shadowed(dkey):
        """The tasks of a DAG that are tolerated or wait to be done, directly or through others, for one that is: within
        a nested DAG their failure or unreaching lets the run complete, so what they give may be absent for a parent."""
        if dkey not in shadow_of:
            tasks = dags[dkey][2]
            out = {t for t, d in tasks.items() if d["tolerated"]}
            changed = True
            while changed:
                changed = False
                for t, d in tasks.items():
                    if t not in out and any(u in out for u in d["deps"] - d["ended"]):
                        out.add(t)
                        changed = True
            shadow_of[dkey] = out
        return shadow_of[dkey]

    def inout_of(key, seen=()):
        """An Algorithm's Outputs its Inputs also name, facts holding their earlier value where its run is not done; a
        nested DAG's are its tasks' works', through any depth."""
        if not key:
            return set()
        if decls[key][1] == "Algorithm":
            return {n for _, n in constructs_algorithms.io_items(decls[key][2], "Output")} & {n for _, n in constructs_algorithms.io_items(decls[key][2], "Inputs")}
        if decls[key][1] == "DAG" and key in dags and key not in seen:
            return set().union(*(inout_of(d["work"], seen + (key,)) for d in dags[key][2].values() if d["work"]), set())
        return set()

    def sure_gives(name, t, dkey, seen=()):
        """What a task gives on every run its done-waiters run: nothing where guarded; within a nested DAG, nothing
        where tolerated or waiting to be done for a tolerated task, a tolerated task in the reader's own DAG leaving its
        done-waiters unreached when it fails; a nested DAG's through its own tasks."""
        if t["guarded"] or (seen and name in shadowed(dkey)):
            return inout_of(t["work"])
        if not t["work"]:
            return t["leaves"]
        key = t["work"]
        if decls[key][1] == "DAG":
            if key not in dags or key in seen:
                return set()
            return set().union(*(sure_gives(u, d, key, seen + (key,)) for u, d in dags[key][2].items()), set())
        return gives_of(key)

    def reads_of_work(key, seen=()):
        """What a task's work reads: an Algorithm's Inputs, what a table's run takes, a nested DAG's tasks' reads,
        by work or guard, less what its tasks give."""
        kind = decls[key][1]
        if kind == "Algorithm":
            return {n for _, n in constructs_algorithms.io_items(decls[key][2], "Inputs")}
        if kind == "Decision Table":
            return reads_of(key)
        if kind == "DAG" and key in dags and key not in seen:
            inner = dags[key][2].values()
            reads = set().union(*((reads_of_work(d["work"], seen + (key,)) if d["work"] else set()) | d["guard_reads"] for d in inner), set())
            return reads - set().union(*(task_gives(d, seen + (key,)) for d in inner), set())
        return set()

    for key, (line, tline, tasks) in sorted(dags.items()):
        graph = {t: d["deps"] for t, d in tasks.items()}
        # a task can fail where its work is an Algorithm or a DAG or it has a timeout; it can be unreached where a
        # task it waits for to be done can fail or be unreached, a guard alone only skipping and an `ended` wait never
        # leaving its waiter unreached; and it can end other than done where it can fail, be skipped or be unreached
        fail = {t: d["kind"] in ("Algorithm", "DAG") or d["timed"] for t, d in tasks.items()}
        unreached = {t: False for t in tasks}
        changed = True
        while changed:
            changed = False
            for t, d in tasks.items():
                if not unreached[t] and any(fail.get(u) or unreached.get(u) for u in d["deps"] - d["ended"]):
                    unreached[t] = changed = True
        other = {t: fail[t] or d["guarded"] or unreached[t] for t, d in tasks.items()}
        for t, d in sorted(tasks.items()):
            for y in sorted(d["ended"]):
                if y in tasks and not other[y]:
                    found.append((rule, key[0], d["line"], f"a dependency `ended` on a task that can only end done: {y}"))
            if d["tolerated"] and not fail[t]:
                found.append((rule, key[0], d["line"], f"a tolerated true on a task that cannot fail: {t}"))
        gives = {t: task_gives(d) for t, d in tasks.items()}
        sure = {t: sure_gives(t, d, key) for t, d in tasks.items()}
        reads = {t: (reads_of_work(d["work"]) if d["work"] else set()) | d["guard_reads"] for t, d in tasks.items()}

        def through_ended(start):
            """The tasks `start` reaches through a path crossing a dependency `ended`."""
            out, seen, todo = set(), set(), [(d, d in tasks[start]["ended"]) for d in tasks[start]["deps"]]
            while todo:
                t, crossed = todo.pop()
                if (t, crossed) in seen or t not in tasks:
                    continue
                seen.add((t, crossed))
                if crossed:
                    out.add(t)
                todo.extend((d, crossed or d in tasks[t]["ended"]) for d in tasks[t]["deps"])
            return out

        for a in sorted(tasks):
            before = constructs_dag._reach_from(graph, a)
            crossed = through_ended(a)
            for b in sorted(tasks):
                if a == b:
                    continue
                if a < b and b not in before and a not in constructs_dag._reach_from(graph, b):
                    shared = gives[a] & gives[b]
                    if shared:
                        found.append((rule, key[0], tline, f"two tasks free at once whose work gives one fact: {a} and {b}, {', '.join(sorted(shared))}"))
                    for x, y in ((a, b), (b, a)):
                        race = reads[x] & gives[y]
                        if race:
                            found.append((rule, key[0], tline, f"a task reading a fact a task free at once gives: {x} reads {', '.join(sorted(race))}, which {y} gives"))
                elif a in constructs_dag._reach_from(graph, b):
                    # a fact the later task reads too, by work or guard, it rewrites, which the earlier read is of before
                    late = reads[a] & (gives[b] - reads[b])
                    if late:
                        found.append((rule, key[0], tline, f"a task reading a fact a task after it gives: {a} reads {', '.join(sorted(late))}, which {b} gives"))
            for f in sorted(reads[a]):
                givers = [b for b in before if f in gives[b]]
                if givers and not any((f in sure[b] and b not in crossed) or f in inout_of(tasks[b]["work"]) for b in givers):
                    # the fact's record, in the DAG's file or the file of the work reading it
                    record = dag_facts.get(key, facts_in[key[0]]).get(f) or (facts_in.get(tasks[a]["work"][0], {}).get(f) if tasks[a]["work"] else None)
                    if record and record[2] != modeling.answers("Fact.May Be Absent")[0]:
                        found.append((rule, key[0], tline, f"a task reading a fact no task before it gives surely, whose record does not say it may be absent: {a} reads {f}, which {', '.join(sorted(givers))} gives"))

    # what runs a DAG: a DAG whose task's work cites it, and a State Machine whose state's description cites it
    runners = {}
    for parent, children in nested.items():
        for child in children:
            runners.setdefault(child, set()).add(parent)
    for key, (line, name, values, tables) in decls.items():
        if name == "State Machine" and tables and "Description" in tables[0]["header"]:
            d = tables[0]["header"].index("Description")
            for _, row in tables[0]["rows"]:
                for c in citation.findall(row[d] if d < len(row) else ""):
                    target = modeling.named_whole(c, key[0], ("DAG",), decls, beneath, resolve)
                    if decls.get(target, (0, ""))[1] == "DAG":
                        runners.setdefault(target, set()).add(key)
    for key, (line, tline, tasks) in sorted(dags.items()):
        values = decls[key][2]
        if "Runs When" not in values:
            continue  # its absence is the fields check's to report
        found += [(rule, key[0], ln, message) for ln, message in modeling.runs_when_findings(
            key, line, values["Runs When"], runners.get(key, set()), decls, beneath, citation, resolve)]
