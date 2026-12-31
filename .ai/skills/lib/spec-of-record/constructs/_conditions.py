"""Conditions for constructs."""

import construct_rules
import modeling
from . import _definitions as constructs_definitions
from . import _submachines as constructs_submachines
import expressions
import re


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def effect_findings(text_of, found, sections, strip_fences, citation, resolve):
    """An Effect cell cites the Algorithm or the Decision Table its transition runs, or
    is `none`. `citation` and `resolve` are the reference check's own."""
    decls, beneath = {}, constructs_definitions.nested_places(text_of, sections, strip_fences)
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in constructs_definitions.placed_declarations(strip_fences(body), sections(body)):
            decls[(r, lineage)] = (line, name)
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in modeling.declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or "Effect" not in tables[1]["header"]:
                continue
            e = tables[1]["header"].index("Effect")
            for ln, row in tables[1]["rows"]:
                cell = row[e].strip() if e < len(row) else ""
                if cell == modeling.NONE_CELL:
                    continue
                cites = citation.findall(cell)
                alone = len(cites) == 1 and not citation.sub("", cell).strip()
                run = modeling.named_whole(cites[0], r, modeling.RUN_KINDS, decls, beneath, resolve) if alone else None
                if decls.get(run, (0, ""))[1] not in modeling.RUN_KINDS:
                    found.append((f"{modeling.RULE} § State Machine", r, ln, f"an Effect cell citing no Algorithm or Decision Table: {cell}"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard_value_findings(text_of, found, sections, strip_fences):
    """A guard testing a fact for a word, by `=`, `!=` or `in`, wherever FEEL's grammar puts
    it, tests one of the fact's Values, a quoted list or a closed set its Values cite; the fact is the one the machine's
    own file declares or the one its Reads cites, never one found in other files by its name alone."""
    for r, body in text_of.items():
        own = modeling.facts_of(modeling.fact_records(strip_fences(body), sections(body)))
        for line, name, fields, tables, lineage in modeling.declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or "Guard" not in tables[1]["header"]:
                continue
            facts = modeling.with_reads(own, modeling.construct_reads(r, dict((k, v) for _, k, v in fields))[0])
            g = tables[1]["header"].index("Guard")
            for ln, row in tables[1]["rows"]:
                text = row[g] if g < len(row) else modeling.NONE_CELL
                if text.strip() == modeling.NONE_CELL:
                    continue
                for fact, word in expressions.compared(text, {f: None for f in facts}) or []:
                    values = modeling.quoted_values(facts[fact][1]) if facts.get(fact) else None
                    if values is not None and word not in values:
                        found.append((f"{modeling.RULE} § State Machine", r, ln, f"a guard testing {fact} for a value outside its Values: {word}"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def guard_fact_findings(text_of, found, sections, strip_fences):
    """Each fact an exclusive choice's guard names is one its machine's file declares or its Reads cites, or `exit`, and
    two facts it compares, in a test the checks read, are of one kind. A machine extending another names its base's facts
    too, so none of its guards is judged."""
    for r, body in text_of.items():
        own = modeling.facts_of(modeling.fact_records(strip_fences(body), sections(body)))
        for line, name, fields, tables, lineage in modeling.declarations(strip_fences(body), sections(body)):
            if name != "State Machine" or len(tables) != 2 or construct_rules.extends(fields):
                continue
            declared = modeling.with_reads(own, modeling.construct_reads(r, dict((k, v) for _, k, v in fields))[0])
            kind_of = constructs_submachines._kinds(declared)
            off = 1 if tables[1]["header"][:1] == ["Name"] else 0
            for rows in modeling.choice_groups(tables[1], off).values():
                if len(rows) < 2:
                    continue
                parsed = [(ln, modeling.guard(g) or {}) for ln, g in rows]
                seen = {}
                for _, p in parsed:
                    for f, c in p.items():
                        seen.setdefault(f, set()).update(modeling.kind(c))
                kinds = dict(kind_of)
                kinds.update({f: next(iter(ks)) for f, ks in seen.items() if f not in kind_of and len(ks) == 1})
                scope = {f: kinds.get(f) for f in set(declared) | {"exit"}}
                for ln, p in parsed:
                    named = {f for f in p if f != modeling.GENERAL} | {f for c in p.values() for t in c[1] if t[0] == "sym" for f in t[2]}
                    for f in sorted(named - set(scope)):
                        found.append((f"{modeling.RULE} § State Machine", r, ln, f"a guard naming a fact its file does not declare and its Reads does not cite: {f}"))
                    for fact, c in p.items():
                        if fact == modeling.GENERAL:
                            for m in expressions.check(c[1][0][1], scope)[1]:
                                found.append((f"{modeling.RULE} § State Machine", r, ln, f"{m}, in the guard {c[1][0][1]}"))
                            continue
                        for t in c[1]:
                            if t[0] == "sym" and not t[2]:
                                # a test in another of FEEL's forms: each name it holds in scope
                                for m in expressions.check_tests(t[1], scope):
                                    found.append((f"{modeling.RULE} § State Machine", r, ln, f"{m}, in a guard testing {fact}"))
                        for f in {f for t in c[1] if t[0] == "sym" for f in t[2]}:
                            if kinds.get(f) and kinds.get(fact) and kinds[f] != kinds[fact]:
                                found.append((f"{modeling.RULE} § State Machine", r, ln, f"a guard comparing a {kinds[fact]} fact with a {kinds[f]} one: {f}"))


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § State Machine
def recorded_in_findings(text_of, found, sections, strip_fences, citation, resolve):
    """A Recorded In field names the fact the entity records its state in, a fact's name,
    a colon and the citation of the Facts record declaring it, whose Values, a quoted list or a closed set's citation
    read as one, hold each state's name.
    `citation` and `resolve` are the reference check's own."""
    rule = f"{modeling.RULE} § State Machine"
    records, cited = {}, {}
    for r, body in text_of.items():
        live, secs = strip_fences(body), sections(body)
        for lineage, span in secs.items():
            if lineage.rsplit(" § ", 1)[-1] == modeling.FACTS_SECTION:
                for _, name, d in modeling.fact_records(live, {lineage: span}):
                    records[(r, lineage, name)] = d.get("Values", "none")
                    cited[(r, lineage, name)] = d.get("cited")
    for r, body in text_of.items():
        for line, name, fields, tables, lineage in modeling.declarations(strip_fences(body), sections(body)):
            value = dict((k, v) for _, k, v in fields).get("Recorded In")
            if name != "State Machine" or len(tables) != 2 or value in (None, "none") or construct_rules.extends(fields):
                continue
            mm, cites = modeling.READS_ITEM.fullmatch(value.strip()), citation.findall(value)
            named = re.search(r'\[Name: ([^\]]+)\]', value)
            if not mm or len(cites) != 1 or not named or named.group(1).strip() != mm.group(1).strip():
                found.append((rule, r, line, f"a Recorded In field that is not a fact's name, a colon and the citation of its Facts record: {value}"))
                continue
            path, section = resolve(cites[0], r)
            values = records.get((path, section, mm.group(1).strip()))
            if values is None:
                found.append((rule, r, line, f"a Recorded In field citing no Facts record: {value}"))
                continue
            listed = modeling.quoted_values(values)
            if listed is None:
                found.append((rule, r, line, f"a Recorded In field citing a Facts record whose Values are no quoted list: {value}"))
                continue
            for ln, row in tables[0]["rows"]:
                if row and row[0] not in listed:
                    found.append((rule, r, ln, f"a state not among the Values of the fact its machine is recorded in: {row[0]}"))
            # a state drawn from a closed set opens its description with the citation of its member, its record or its row
            source = cited.get((path, section, mm.group(1).strip()))
            if source:
                home = resolve(citation.findall(source)[0], path)
                for ln, row in tables[0]["rows"]:
                    if len(row) < 2 or row[0] not in listed:
                        continue
                    opening = modeling.CITATION.match(row[1])
                    named = re.search(r'\[[^:\]]+: ([^\]]+)\]$', opening.group(1)) if opening else None
                    if not named or resolve(opening.group(1), r) != home or named.group(1).strip() != row[0]:
                        found.append((rule, r, ln, f"a state drawn from a closed set whose description opens with no citation of its member, its record or its row: {row[0]}"))
