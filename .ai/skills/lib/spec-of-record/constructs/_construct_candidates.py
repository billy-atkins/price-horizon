"""Find construct choices that require a reader."""

import modeling
import re
import reading
from . import _algorithms as constructs_algorithms
from . import _references as constructs_references


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs
def construct_candidates(files, sections, strip_fences):
    """-> [(path, line, pattern, context)] for the Construct choice and form audit, each a construct's wording a script
    finds and cannot judge, its context saying what is read there: a construct extending another; a State Machine's
    choice, and a Decision Table's coverage, its cells do not settle; a Decision Table's condition whose kinds only it
    names; an Algorithm's or a DAG's occurrence in words; an Algorithm's rounding by a fact its file does not record, a
    loop whose order is open, and a step that may fold a comparison; and a table shaped as a construct's with no
    declaration. `files` holds (path, body) pairs."""
    out = []

    def cited(r, values):
        # the facts an Algorithm's Inputs cite by a record, in its file or another
        for item, name in constructs_algorithms.io_items(values, "Inputs"):
            cites = modeling.CITATION.findall(item)
            if modeling.READ_FACT and modeling.READS_ITEM.fullmatch(item) and len(cites) == 1 and modeling.READ_FACT(r, cites[0], name):
                yield name
    for r, body in files:
        live = strip_fences(body)
        declared = set()
        secs = sections(body)
        facts = modeling.checked_facts(modeling.fact_records(live, secs))
        for line, name, fields, tables, lineage in modeling.declarations(live, secs):
            declared |= {t["line"] for t in tables}
            if name == "State Machine" and len(tables) == 2 and constructs_references._choice_against_a_fact(tables[1]):
                out.append((r, line, "an exclusive choice testing against a fact or in another of FEEL's forms",
                            f"§ {lineage}: whether two of its guards can hold at once is read"))
            if dict((k, v) for _, k, v in fields).get("Extends", "none") != "none":
                out.append((r, line, "a construct extending another",
                            f"§ {lineage}: whether its tables hold only what its base lacks, and the two read as one are what its construct's section checks for, is read"))
            if name == "Decision Table" and tables and constructs_references._against_a_fact(fields, tables[0]):
                out.append((r, line, "cells testing against a fact or in another of FEEL's forms",
                            f"§ {lineage}: which rows a case reaches, and whether every case matches one, is read"))
            elif name == "Decision Table" and tables and not constructs_references._settled(fields, tables[0], facts):
                out.append((r, line, "coverage the cells do not settle",
                            f"§ {lineage}: whether every case matches a row is read"))
            if name == "Decision Table" and tables:
                for h in constructs_references._kinds_named_only_here(fields, tables[0], facts):
                    out.append((r, line, "a condition whose kinds only its table names",
                                f"§ {lineage}: whether the values of {h} hold every kind of case is read, or it is written as the questions defining its kinds"))
            # a Runs When holding words beside its citations
            if name in ("Algorithm", "DAG") and tables:
                runs_when = dict((k, v) for _, k, v in fields).get("Runs When", "")
                if re.sub(r'\band\b', "", modeling.CITATION.sub("", runs_when)).strip(" ,;."):
                    out.append((r, line, f"{'an Algorithm' if name == 'Algorithm' else 'a DAG'} run on an occurrence in words",
                                f"§ {lineage}: whether something runs it on that occurrence, and for a job's run what a missed and a late run do, is read"))
            if name == "Algorithm" and tables:
                values = dict((k, v) for _, k, v in fields)
                mode = values.get("Rounding Mode")
                if mode and mode not in modeling.ROUNDING_MODES and mode not in facts and mode not in cited(r, values):
                    out.append((r, line, "a Rounding Mode naming a fact known by name alone",
                                f"§ {lineage}: whether {mode}'s Values hold only the modes, no record of it being cited, is read"))
                for ln, row in tables[0]["rows"]:
                    loop = modeling.for_each(modeling.form_of(row[1]).strip().rstrip("."))
                    if loop and loop["order"] in (modeling.ANY_ORDER, modeling.LEFT_OPEN):
                        out.append((r, ln, f"a loop {loop['order']}", f"§ {lineage}: whether its order changes what it gives, and a Constraint recording it where it does, is read"))
                    # a comparison's words in a step that is none, its separator the Algorithm's check to report
                    text = modeling.form_of(row[1])
                    if not text.startswith(modeling.COMPARISON_OPENING) and modeling.SEPARATOR_MARK not in text \
                            and modeling.COMPARISON_WORDS.search(text) and not text.startswith(("Set ", "Run ", "For each ")):
                        out.append((r, ln, "a comparison a step may fold", f"§ {lineage}: {row[1][:100]}"))
        tables = []
        for ln in reading.lines(live):
            if ln.kind == reading.TABLE:
                if ln.opens:
                    tables.append([])
                tables[-1].append(ln)
        for opening, *rows in tables:
            if opening.number in declared:
                continue
            header = modeling.cells(opening.text)
            # a construct's form shows its tables with placeholder rows, and declares none
            template = any("..." in modeling.cells(ln.text) for ln in rows[1:])
            lead = tuple(modeling.keyed(header[1:] if header[:1] == ["Name"] else header))
            if not template and any(lead[:len(k)] == k for k in constructs_references.LEADS):
                out.append((r, opening.number, "a construct's table with no declaration", opening.text.strip()[:120]))
    return out
