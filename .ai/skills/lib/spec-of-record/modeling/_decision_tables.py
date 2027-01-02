"""Decision tables for constructs."""

import reading
import feel
from . import _action as constructs_action
from . import _citations as constructs_citations
from . import _declarations as constructs_declarations
from . import _feel as constructs_feel
from . import _fields as constructs_fields
from . import _forms as constructs_forms
from . import _resolve as constructs_resolve
from . import _table_takes as constructs_table_takes
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
def evaluate(values, rows, conditions, outputs, given, absent=frozenset()):
    """-> the outcome a Decision Table gives a case, by the table as the canon writes it. `given` holds each
    condition's value and each fact a cell names, each read by as_read; each cell is read by feel, given its facts by
    resolve and matched by matches, as the checks read a cell, `-` meeting an absent fact where `absent` names its
    condition, as absent_of works it out. Each hit policy gives the outcome the canon's table of hit policies gives
    it: one row under Unique, Any, Priority and First; every matched row under Rule order, in the table's order, and
    under Output order, in the order of the Output Values; every matched row under Collect, or its aggregate under
    `Collect sum`, `Collect count`, `Collect min` or `Collect max`. A case no row matches takes the Default Output,
    and with none it takes null. Under a hit policy taking a single row the evaluator raises Undecided for that null,
    and Overlapping where rows match that the policy forbids, so a caller can report the table."""
    given = {name: constructs_resolve.as_read(x) for name, x in given.items()}
    policy = values.get("Hit Policy", "Unique").strip() or "Unique"
    hit = [row for row in rows
           if all(constructs_forms.matches(constructs_resolve.resolve(constructs_feel.feel(row[c]), given), given[c], c in absent) for c in conditions)]
    outcome = lambda row: tuple(constructs_resolve._outcome(row[o].strip()) for o in outputs)
    if not hit:
        if constructs_resolve._has_default(values):
            return constructs_resolve.default_output(values, outputs)
        if constructs_table_takes.multi_hit(policy):
            return constructs_fields.NULL
        raise constructs_resolve.Undecided(given)
    if policy == "Unique" and len(hit) > 1 or policy == "Any" and len(set(map(outcome, hit))) > 1:
        raise constructs_resolve.Overlapping(given)
    if policy == "Priority":
        return min(hit, key=lambda row: constructs_resolve.rank(values, outputs, row))
    if policy == "Output order":
        return sorted(hit, key=lambda row: constructs_resolve.rank(values, outputs, row))
    if policy.startswith("Collect "):
        return constructs_resolve.aggregate(policy, [row[outputs[0]] for row in hit])
    if constructs_table_takes.multi_hit(policy):
        return hit
    return hit[0]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § DAG
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def construct_reads(r, values):
    """A DAG's, a State Machine's or a Constraint's Reads, each item a fact's name, a colon and the citation of the
    Facts record declaring it, in the file `r` or another -> ({name: (Type, Values, May Be Absent), or None where the
    citation reaches no record of it}, [each item in no such form])."""
    out, bad = {}, []
    for item in [] if values.get("Reads", "none").strip() == "none" else values["Reads"].split("\n"):
        mm = constructs_table_takes.READS_ITEM.fullmatch(item.strip())
        if not mm or not constructs_fields._is_name(mm.group(1).strip()):
            bad.append(item)
            continue
        cites = constructs_citations.CITATION.findall(item)
        out[mm.group(1).strip()] = constructs_resolve.READ_FACT(r, cites[0], mm.group(1).strip()) if constructs_resolve.READ_FACT and len(cites) == 1 else None
    return out, bad


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
def checked_facts(records):
    """The facts a file's Facts records declare, as a Decision Table takes them: a record with no Type, or breaking
    an item of the Fact's Checks, gives its fact no Type and no values,
    `null` not among them, the fact still declared, so the record's own report is the one
    -> {name: (Type, Values, May Be Absent)}."""
    broken = {ln for ln, _ in fact_record_findings(records)} | {ln for ln, _, d in records if not d.get("Type")}
    facts = constructs_resolve.facts_of(records)
    return {n: ("", "none", constructs_declarations.answers("Fact.May Be Absent")[1]) if ln in broken else facts[n] for ln, n, _ in records}


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
def fact_record_findings(records):
    """Each item of the Fact's Checks a record breaks, each breach
    once, its other fields judged against its Type only once its Type is a type FEEL names -> [(line, message)]."""
    out = []
    for line, name, d in records:
        typed = bool(d.get("Type"))
        if typed and d["Type"] not in constructs_table_takes.TYPE_KINDS:
            try:
                feel.parse_type(d["Type"])
            except feel.FeelError as e:
                typed = False
                out.append((line, f"a Facts record's Type that is no type FEEL names: {name}: {e}"))
        if not typed:
            if not constructs_fields._is_name(name):
                out.append((line, f"a Facts record's name that is neither a fact's name nor a question: {name}"))
        elif d.get("Type") == "boolean" and not constructs_fields.QUESTION.fullmatch(name):
            out.append((line, f"a boolean fact whose name asks no question: {name}"))
        elif d.get("Type") != "boolean" and not constructs_fields.FACT_NAME.fullmatch(name):
            out.append((line, f"a Facts record's name that is no fact's name: {name}"))
        places = d.get("Decimal Places", "none")
        if places != "none" and not (re.fullmatch(r'\d+', places) or places in {n for _, n, _ in records}):
            out.append((line, f"a Facts record's Decimal Places that is neither a whole number nor a fact its file declares: {name}"))
        if typed and places != "none" and d.get("Type") != "number" and not re.search(r'->\s*number$', d.get("Type", "")):
            out.append((line, f"a Facts record's Decimal Places on a fact that is neither a number nor a function giving one: {name}"))
        # judged with the file's facts in scope, a Derivation's parameters bound by the function itself
        scope = {n: constructs_table_takes.kind_of_type(dd.get("Type", "")) for _, n, dd in records}
        derivation = d.get("Derivation", "none")
        if derivation != "none" and typed and not d.get("Type", "").startswith("function"):
            out.append((line, f"a Facts record's Derivation on a fact that is no function: {name}"))
        elif derivation != "none":
            kind, problems = feel.check(derivation, scope)
            if not derivation.startswith("function(") or kind != "function" or any(constructs_resolve._formless(p) for p in problems):
                out.append((line, f"a Facts record's Derivation in no form of a FEEL function: {name}"))
            out += [(line, m) for m in constructs_resolve._expression_problems(problems, f"the Facts record {name}'s Derivation")]
        initial = d.get("Initial Value", "none")
        if initial != "none":
            kind, problems = feel.check(initial, scope)
            if any(constructs_resolve._formless(p) for p in problems):
                out.append((line, f"a Facts record's Initial Value in no form of a FEEL expression: {name}"))
            out += [(line, m) for m in constructs_resolve._expression_problems(problems, f"the Facts record {name}'s Initial Value")]
            if typed and not problems and constructs_action._differs(kind, constructs_table_takes.kind_of_type(d.get("Type", ""))):
                out.append((line, f"a Facts record's Initial Value of another kind than its Type: {name}"))
        if name.split() and name.split()[0] in feel.KEYWORDS:
            out.append((line, f"a fact's name opening with a word FEEL keeps: {name}"))

        if constructs_citations.CITATION.fullmatch(d.get("Values", "")):
            # a citation fact_records left as written names no section holding a closed set
            out.append((line, f"a Facts record's Values citing no record section of a type identifying its records by one field, nor a Basic Table keyed by one column: {name}"))
        else:
            out += [(line, m) for m in constructs_resolve._value_list_problems(d.get("Values", "none"), f"the Facts record {name}'s Values")]
        if typed and d.get("cited") and d.get("Type") != "string":
            out.append((line, f"a Facts record's Values citing a closed set on a fact whose Type is not string: {name}"))
    return out


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Condition's Fact
def _decision_table(r, line, name, fields, tables, found, facts=None):
    """A Decision Table's Checks, in the groups DMN reads a decision table in, its clauses, its FEEL,
    its entries and its rules, each group judging the table only once it breaks no rule read before it, a rule no item
    names among them."""
    rule = f"{constructs_declarations.RULE} § Decision Table"
    facts = facts or {}
    table = tables[0]
    header = table["header"]
    off = 1 if header[:1] == ["Name"] else 0
    cols = header[off:]
    values = dict((k, v) for _, k, v in fields)
    policy = values.get("Hit Policy", "Unique")
    notes = [] if values.get("Annotations", "none") == "none" else [c.strip() for c in values["Annotations"].split(",")]
    # its clauses (DMN 8.3.2): the fields and headers declaring its conditions, outcomes, annotations, the facts it
    # reads and the values its columns give
    start = len(found)
    if "Conditions" not in values:
        return  # its missing Conditions field is reported with its fields
    conds = [c.strip() for c in values["Conditions"].split(",")]
    if any(c not in cols for c in notes + conds):
        found.append((rule, r, line, "a Conditions or Annotations field naming no column of its table"))
        return
    for note in notes:
        if not all(constructs_fields.LABEL_WORD.match(w) for w in note.split(" ")) or note.split(" ")[0].isdigit():
            found.append((rule, r, line, f"an annotation not headed by a field label: {note}"))
    n, m = len(conds), len(notes)
    # its columns: its conditions first, then one or more outcomes, then its annotations
    if cols[:n] != conds or (m and cols[len(cols) - m:] != notes) or len(cols) - n - m < 1:
        found.append((rule, r, line, "columns not conditions first, then one or more outcomes, then annotations"))
        return
    idx = list(range(off, off + n))
    outs = list(range(off + n, len(header) - m))
    computed = [] if values.get("Computed", "none") == "none" else [c.strip() for c in values["Computed"].split(",")]
    if any(c not in [header[k] for k in outs] for c in computed):
        found.append((rule, r, line, "a Computed field naming a column that is no outcome"))
        return
    # its facts: what a cell, a computed header or a computed outcome may name, each with its kind where known
    reads = []
    for item in [] if values.get("Reads", "none") == "none" else values["Reads"].split("\n"):
        mm = constructs_table_takes.READS_ITEM.fullmatch(item.strip())
        named = mm and reading.NAMED.search(item)
        if not mm or not constructs_fields._is_name(mm.group(1).strip()):
            found.append((rule, r, line, f"a Reads item that is not a name, a colon and a citation: {item}"))
        elif named and named.group(1).strip() != mm.group(1).strip():
            found.append((rule, r, line, f"a Reads item named otherwise than the Facts record it cites: {item}"))
        else:
            reads.append(mm.group(1).strip())
            # a fact read from another file, typed by its record as a fact its file declares is
            cites = constructs_citations.CITATION.findall(item)
            read = constructs_resolve.READ_FACT(r, cites[0], mm.group(1).strip()) if constructs_resolve.READ_FACT and len(cites) == 1 else None
            if read and mm.group(1).strip() not in facts:
                facts = dict(facts, **{mm.group(1).strip(): read})
    typed = {f: constructs_table_takes.kind_of_type(t) for f, (t, _, _) in facts.items()}
    known = dict({h: None for h in reads}, **typed)
    for k in idx:
        if not constructs_table_takes.computing(header[k]):
            known.setdefault(header[k], "boolean" if header[k].endswith("?") else None)
    feel_kinds = {k: ("string" if v == "word" else v) for k, v in known.items()}
    for k in idx:
        if not constructs_table_takes.computing(header[k]) and not constructs_fields.FACT_NAME.fullmatch(header[k]) and not constructs_fields.QUESTION.fullmatch(header[k]):
            found.append((rule, r, table["line"], f"a condition's header neither a fact's name nor a computation: {header[k]}"))
    given = [] if values.get("Input Values", "none") == "none" else values["Input Values"].split("\n")
    for item in given:
        h = item.partition(":")[0].strip()
        if not h:
            found.append((rule, r, line, f"an Input Values item with no header: {item}"))
        elif h in facts:
            found.append((rule, r, line, f"Input Values given for a fact its Facts record declares: {h}"))
        elif h.endswith("?"):
            found.append((rule, r, line, f"Input Values given for a question, whose values are true and false: {h}"))
        elif h not in conds:
            found.append((rule, r, line, f"Input Values for a column that is no condition: {h}"))
    if "Default Output" in values and values["Default Output"] != constructs_declarations.DEFAULTS["Default Output"]:
        items = values["Default Output"].split("\n")
        named = [i.partition(":")[0].strip() for i in items]
        if len(outs) == 1 and (len(items) != 1 or values["Default Output"].startswith(header[outs[0]] + ":")):
            found.append((rule, r, line, "a Default Output that is not one value, for its one outcome column"))
        elif len(outs) > 1 and (sorted(named) != sorted(header[k] for k in outs)
                                or any(not i.partition(":")[2].strip() for i in items)):
            found.append((rule, r, line, "a Default Output that is not an item for each outcome column, its header, a colon and its value"))
    if len(found) > start:
        return
    # its FEEL (DMN 10.3): each place's form, names, calls and operators, a cell outside a Computed column taking a
    # word written plain; each place's problems reported once, however often the place breaks one rule
    def place(ln, problems, where):
        for p in dict.fromkeys(problems):
            found.append((rule, r, ln, f"{p}, in {where}"))

    for k in idx:
        if constructs_table_takes.computing(header[k]):
            place(table["line"], feel.check(header[k], feel_kinds)[1], f"the computed header {header[k]}")
    kinds_out = {}
    for ln, row in table["rows"]:
        for k in outs:
            if header[k] in computed:
                kinds_out[(ln, k)], problems = feel.check(row[k], feel_kinds)
                place(ln, problems, f"the computed outcome {row[k]}")
            elif not constructs_resolve._plain(row[k]):
                place(ln, feel.check(row[k], feel_kinds)[1], f"the outcome cell {row[k]}")
    if constructs_resolve._has_default(values):
        for h, v in constructs_resolve.default_output(values, [header[k] for k in outs]).items():
            if h in computed or not constructs_resolve._plain(v):
                place(line, feel.check(v, feel_kinds)[1], f"the Default Output {v}")
    cells = {}
    for ln, row in table["rows"]:
        for k in idx:
            cells[(ln, k)] = constructs_feel.feel(row[k])
            problems = []
            for t in cells[(ln, k)][1]:
                if t[0] == "eqv":
                    problems.append(f"a value tested after `=`, which a cell writes alone: {t[1]}")
                if t[0] == "sym":
                    problems += [f"a name no fact declares: {fact}" for fact in t[2] if fact not in known]
            # the cell parsed whole, since only a whole cell writes `-`, or `not(…)` around its tests
            if not constructs_resolve._plain(row[k].strip()[4:-1] if cells[(ln, k)][0] else row[k]):
                problems = feel.check_tests(row[k], known) + problems
            place(ln, problems, f"the cell {row[k]}")
    for item in given:
        h, _, c = item.partition(":")
        for p in constructs_resolve._value_list_problems(c.strip(), f"the Input Values item {h.strip()}"):
            found.append((rule, r, line, p))
    if len(found) > start:
        return
    # its entries (DMN 8.2.8, 8.3.3): each entry against its clause, an input entry within its column's values, for
    # the values its test gives against its column's value, and an outcome cell of its output's type and one value
    domains = {h: d for h, d in constructs_resolve.domains_of(header, idx, values, facts).items() if not constructs_forms.symbolic(d)}
    for k in idx:
        h = header[k]
        ftype, _, absent = facts.get(h, ("", "none", constructs_declarations.answers("Fact.May Be Absent")[1]))
        want = "boolean" if h.endswith("?") else constructs_table_takes.TYPE_KINDS.get(ftype)
        d = domains.get(h)
        # a column's values, or, where it gives none, its cells, of one kind
        kinds = constructs_forms._kind(d) if d else {want} if want else set().union(*[constructs_forms._kind(cells[(ln, k)]) for ln, _ in table["rows"]])
        if len(kinds) > 1:
            found.append((rule, r, table["line"], f"a condition column testing values of more than one kind: {h}"))
        col = next(iter(kinds)) if len(kinds) == 1 else None
        for ln, _ in table["rows"]:
            c = cells[(ln, k)]
            got = constructs_forms._kind(c)
            ends = [(f, known[f]) for t in c[1] if t[0] == "sym" for f in t[2] if col and known.get(f) and known[f] != col]
            if d and constructs_forms.outside(c, d):
                found.append((rule, r, ln, f"a cell outside its column's values: {h}"))
            elif not d and ftype and any(t[0] == "null" for t in c[1]) and absent != constructs_declarations.answers("Fact.May Be Absent")[0]:
                found.append((rule, r, ln, f"a cell outside its column's values, a null its fact may not hold: {h}"))
            elif not d and want and got and got != {want}:
                found.append((rule, r, ln, f"a cell outside its column's values, testing a {', '.join(sorted(got))} where its fact is a {ftype}: {h}"))
            elif ends:
                found.append((rule, r, ln, f"a cell outside its column's values, testing a {col} column against a {ends[0][1]} fact: {ends[0][0]}"))
    for ln, row in table["rows"]:
        for k in outs:
            if header[k] in computed:
                continue
            if header[k].endswith("?") and row[k] not in ("true", "false", "null"):
                found.append((rule, r, ln, f"a question's outcome cell neither true, false nor null: {row[k][:20]}"))
            elif not header[k].endswith("?") and not (constructs_resolve._plain(row[k]) or constructs_fields._value(row[k]) or row[k] in ("true", "false", "null")
                                                      or re.fullmatch(r'"[^"]*"', row[k])):
                found.append((rule, r, ln, f"an outcome cell holding other than one value: {row[k][:20]}"))
    if len(found) > start:
        return
    # its rules (DMN 8.1, 8.2.11, 8.2.12): how its rows match cases and its hit policy takes them
    # its cells: a condition no row tests, or one every row tests by one value where no Default Output and no
    # multiple-hit policy catches the cases it excludes, tells no case from another; a configured instance's
    # columns are its data's
    alike = False
    if len(table["rows"]) > 1 and values.get("Held In", "none") == "none":
        single = not constructs_table_takes.multi_hit(policy) and not constructs_resolve._has_default(values)
        for k in idx:
            column = {row[k] for _, row in table["rows"] if len(row) > k}
            if column == {"-"} or (len(column) == 1 and single):
                alike = True
                found.append((rule, r, table["line"], f"a condition column telling no case from another: {header[k]}"))
    # its values: under First, the outcome where no other row matches is a last row testing nothing
    if constructs_resolve._has_default(values) and policy == "First":
        found.append((rule, r, line, "a First table's fall-through written as a Default Output, not a last row testing nothing"))
    # an aggregating Collect: one outcome column, of numbers but for a count
    agg_ok = lambda ln, k, v: kinds_out.get((ln, k)) in ("number", None) if header[k] in computed \
        else (constructs_fields._value(v) or (None, None))[1] == "number"
    if policy.startswith("Collect ") and (len(outs) != 1 or policy != "Collect count"
                                          and any(not agg_ok(ln, outs[0], row[outs[0]]) for ln, row in table["rows"])):
        found.append((rule, r, line, f"a {policy} table whose outcome is not one column{'' if policy == 'Collect count' else ' of numbers'}"))
    doms = [domains.get(header[k]) for k in idx]
    absent = constructs_resolve.absent_of(header, idx, domains, facts)
    rows = [(ln, [cells[(ln, k)] for k in idx], [constructs_resolve._outcome(row[k]) for k in outs]) for ln, row in table["rows"]]
    ranked = None
    if "Output Values" in values:
        ranked = constructs_forms._ranked(values["Output Values"])
        if policy not in ("Priority", "Output order"):
            found.append((rule, r, line, "an Output Values field where the hit policy reads none"))
        elif ranked is None or any(h not in [header[k] for k in outs] for h in ranked):
            found.append((rule, r, line, "an Output Values item that is not an outcome column's header and a quoted list"))
            ranked = None
    if ranked:
        for ln, _, ob in rows:
            for h, allowed in ranked.items():
                if ob[outs.index(header.index(h))] not in allowed:
                    found.append((rule, r, ln, f"an outcome missing from its Output Values: {h}"))
                    return

    def rank(ob):
        return tuple(ranked[header[k]].index(o) for k, o in zip(outs, ob) if header[k] in ranked)

    if alike:
        return  # which rows a case matches is judged once every condition column tells one case from another
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            (la, ca, oa), (lb, cb, ob) = rows[a], rows[b]
            if any(constructs_forms.symbolic(x) or constructs_forms.symbolic(y) for x, y in zip(ca, cb)):
                continue  # what a cell testing against a fact matches waits on that fact, read by the audit
            # a case lies within its columns' Input Values, where they are given
            meet = all(any(constructs_forms.matches(x, v, ab) and constructs_forms.matches(y, v, ab) and (not d or constructs_forms.matches(d, v))
                           for v in constructs_forms._points(x, y, *([d] if d else [])))
                       for x, y, d, ab in zip(ca, cb, doms, absent))
            if policy == "Unique" and meet:
                found.append((rule, r, lb, "a case two rows match, where the hit policy is Unique"))
            if policy == "Any" and meet and oa != ob:
                found.append((rule, r, lb, "two rows a case matches giving different outcomes, where the hit policy is Any"))
    if any(constructs_forms.symbolic(c) for c in cells.values()):
        return  # which rows a case reaches, and whether every case is matched, wait on the facts it names

    def pool(k, *cs):
        return [x for x in constructs_forms._points(*cs, *([doms[k]] if doms[k] else [])) if all(constructs_forms.matches(c, x, absent[k]) for c in cs[:1])
                and (not doms[k] or constructs_forms.matches(doms[k], x))]

    # a row that gives no case its outcome: one matching no case, or, where a row ahead takes a
    # case first, one whose every case a row ahead takes
    for b, (lb, cb, ob) in enumerate(rows):
        ahead = [c for a, (_, c, o) in enumerate(rows)
                 if policy == "First" and a < b or policy == "Priority" and ranked and rank(o) < rank(ob)]
        pools = [pool(k, cb[k], *[c[k] for c in ahead]) for k in range(len(idx))]
        if constructs_forms._escape(pools, ahead, absent) is None:
            found.append((rule, r, lb, "a row that gives no case its outcome"))
    # coverage, decided where every condition gives its values, no Default Output stands in, and the table takes one
    # row's outcome: under a hit policy taking every row it matches, a case matching none means no row applies
    if not constructs_resolve._has_default(values) and all(doms) and not constructs_table_takes.multi_hit(policy):
        case = constructs_forms._escape([pool(k, doms[k], *[c[k] for _, c, _ in rows]) for k in range(len(idx))],
                       [c for _, c, _ in rows], absent)
        if case is not None:
            shown = tuple(constructs_resolve._shown(x, constructs_forms._kind(doms[k])) for k, x in enumerate(case))
            found.append((rule, r, table["line"], f"a case no row matches: {shown}"))
