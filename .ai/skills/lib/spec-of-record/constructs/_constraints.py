"""Constraints for constructs."""

import construct_rules
import modeling
from . import _algorithms as constructs_algorithms
from . import _dag as constructs_dag
from . import _definitions as constructs_definitions
from . import _submachines as constructs_submachines
import expressions
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
def constraint_findings(text_of, found, warned, sections, strip_fences, citation, resolve):
    """Each Constraint checked once, across files, its references resolved: each Reads item in its form; each rule a
    FEEL boolean judged with the facts in scope; an Applies To in one of its forms, referring to an operation whole; and an
    Enforced By that is references joined by `and`, or `nothing:` and words, the latter appended to `warned`, never to
    `found`. The facts in scope are the file's own, those its Reads cites and those of what the rule holds after or
    before: an Algorithm, the one a transition's effect runs, or a DAG. `citation` and `resolve` are the citation
    check's own."""
    rule = f"{modeling.RULE} § Constraint"
    decls, facts_in, record_secs, beneath = {}, {}, set(), constructs_definitions.nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        lines = live.split(chr(10))
        record_secs.update((r, lineage) for lineage, (h, end) in secs.items()
                           if any(l.strip() == modeling.RECORDS_FIELD for l in lines[h:end]))
        facts_in[r] = modeling.facts_of(modeling.fact_records(live, secs))
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(live, secs):
            decls[(r, lineage)] = (line, name, dict((k, v) for _, k, v in fields), tables)

    def kinds_in(r, names):
        return {n: modeling.kind_of_type(facts_in.get(r, {})[n][0]) if n in facts_in.get(r, {}) else None for n in names}

    def io_of(key, when, names):
        """The facts the Algorithm at `key` takes, and gives where `when` is after, added to `names`."""
        target = decls.get(key)
        if not target or target[1] != "Algorithm":
            return
        for k in ["Inputs"] + (["Output"] if when == "after" else []):
            for _, n in constructs_algorithms.io_items(target[2], k):
                names.setdefault(n, kinds_in(key[0], [n])[n])

    def dag_io(dkey, when, names, seen=()):
        """What a rule `before` the DAG at `dkey` reads, what its first tasks' work takes, and `after` it, what its
        tasks' work takes and gives, an Algorithm's, a Decision Table's or a nested DAG's, added to `names`."""
        target = decls.get(dkey)
        if not target or target[1] != "DAG" or not target[3] or dkey in seen:
            return
        header = target[3][0]["header"]
        if "Work" not in header or "Depends On" not in header:
            return
        w, di = header.index("Work"), header.index("Depends On")
        for _, row in target[3][0]["rows"]:
            if max(w, di) >= len(row) or (when == "before" and row[di] != "none"):
                continue
            c = citation.search(row[w])
            k = modeling.named_whole(c.group(1), dkey[0], modeling.WORK_KINDS, decls, beneath, resolve) if c else None
            t = decls.get(k)
            if not t:
                # work done outside the specs gives what it leaves, `none, leaving {fact}, {fact}`
                for n in (constructs_dag._leaves(row[w]) or set()) if when == "after" else set():
                    names.setdefault(n, kinds_in(dkey[0], [n])[n])
                continue
            if t[1] == "Algorithm":
                io_of(k, when, names)
            elif t[1] == "Decision Table" and t[3]:
                given = modeling.table_gives(t[2], t[3][0]) if when == "after" else []
                for n in modeling.table_takes(t[2], t[3][0], facts_in[k[0]]) + given:
                    names.setdefault(n, kinds_in(dkey[0], [n])[n] or kinds_in(k[0], [n])[n])
            elif t[1] == "DAG":
                dag_io(k, when, names, seen + (dkey,))

    def effect_of(key, cite):
        """The citation a transition's Effect cell holds, the transition named by `[Transitions.Name: …]` in `cite`, or by
        `[Name: …]`, which the reference check reports outside the application specs, or None."""
        _, _, _, tables = decls[key]
        m = re.search(r'\[(?:Transitions\.)?Name: ([^\]]+)\]', cite)
        if not m or len(tables) < 2 or "Effect" not in tables[1]["header"]:
            return None
        header = tables[1]["header"]
        for _, row in tables[1]["rows"]:
            if row[0].strip() == m.group(1).strip() and len(row) == len(header):
                c = citation.search(row[header.index("Effect")])
                return c.group(0) if c else None
        return None

    for (r, lineage), (line, name, values, tables) in sorted(decls.items()):
        if name != "Constraint" or not tables or construct_rules.extends(values):
            continue
        table = tables[0]
        header = table["header"]
        off = 1 if header[:1] == ["Name"] else 0
        # a closing Why column is the table's form, as construct_findings admits it, so the rules beside it are read;
        # each row's rule, Applies To and Enforced By stand where they stood, read by position from off
        form = header[off:-1] if header[-1:] == [modeling.WHY_COLUMN] else header[off:]
        if form != modeling.FORMS["Constraint"][0]:
            continue  # its form is the declaring check's to report
        read, bad = modeling.construct_reads(r, values)
        for item in bad:
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        scope = constructs_submachines._kinds(modeling.with_reads(facts_in.get(r, {}), read))
        for ln, row in table["rows"]:
            if len(row) != len(header):
                continue
            text, applies, enforced = row[off], row[off + 1], row[off + 2]
            names = dict(scope)
            m = modeling.APPLIES_TO.fullmatch(applies.strip())
            if not m:
                found.append((rule, r, ln, f"an Applies To that is neither `always` nor `after` or `before` a reference: {applies}"))
            elif m["cite"] and not citation.fullmatch(m["cite"]):
                found.append((rule, r, ln, f"an Applies To referring to a whole file, no operation: {m['cite']}"))
            elif m["cite"]:
                whole = modeling.named_whole(m["cite"], r, ("Algorithm", "DAG"), decls, beneath, resolve)
                key = whole or resolve(m["cite"].strip("`"), r)
                target = decls.get(key)
                # a reference resolving to no section is the reference checks' to report; a section declaring no
                # construct is an operation its own text states, read with the file's facts alone
                if key in record_secs:
                    found.append((rule, r, ln, f"an Applies To referring to a record section, which states no operation: {m['cite']}"))
                elif target and target[1] == "Algorithm" and not whole:
                    found.append((rule, r, ln, f"an Applies To referring to a step of an Algorithm, not the Algorithm: {m['cite']}"))
                elif target and target[1] == "DAG" and not whole:
                    found.append((rule, r, ln, f"an Applies To referring to a task of a DAG, not the DAG: {m['cite']}"))
                elif target and target[1] == "DAG":
                    dag_io(key, m["when"], names)
                elif target and target[1] not in ("Algorithm", "State Machine"):
                    found.append((rule, r, ln, f"an Applies To referring to what is no operation, {modeling.a(target[1])}: {m['cite']}"))
                elif target and target[1] == "State Machine" and not re.search(r"\[(?:Transitions\.)?Name:", m["cite"]):
                    found.append((rule, r, ln, f"an Applies To referring to a State Machine and no transition of it: {m['cite']}"))
                elif target and target[1] == "State Machine":
                    effect = effect_of(key, m["cite"])
                    if effect:
                        io_of(modeling.named_whole(effect, key[0], modeling.RUN_KINDS, decls, beneath, resolve), m["when"], names)
                elif target:
                    io_of(key, m["when"], names)
            kind, problems = expressions.check(text, names)
            for problem in problems:
                found.append((rule, r, ln, f"a rule: {problem}"))
            if kind not in (None, "boolean") and not problems:
                found.append((rule, r, ln, f"a rule giving no yes or no, a {modeling.kind_name(kind)}: {text}"))
            form = modeling.form_of(enforced)
            if modeling.NOTHING_ENFORCES.match(form):
                warned.append((rule, r, ln, f"a rule nothing keeps, its Enforced By opening `nothing:`: {text}"))
            elif re.match(r'(?i)\s*nothing\b', form):
                found.append((rule, r, ln, f"an Enforced By opening `nothing` in other than `nothing:` and words: {enforced}"))
            elif not citation.search(enforced):
                found.append((rule, r, ln, "a rule stated but enforced nowhere: its Enforced By refers to nothing"))
            elif citation.sub(" ", enforced).replace("`", "").split() != ["and"] * (len(citation.findall(enforced)) - 1):
                found.append((rule, r, ln, f"an Enforced By that is neither references joined by `and` nor `nothing:` and words: {enforced}"))
