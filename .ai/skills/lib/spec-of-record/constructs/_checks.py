"""Checks for constructs."""

import reading
import construct_rules
import modeling
import project_files
import record_checks
import source_text
from . import _algorithms as constructs_algorithms
from . import _conditions as constructs_conditions
from . import _constraints as constructs_constraints
from . import _construct_candidates as constructs_construct_candidates
from . import _definitions as constructs_definitions
from . import _graphs as constructs_graphs
from . import _references as constructs_references
from . import _submachines as constructs_submachines
import expressions
from functools import cache


# @canon-spec: specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
def run_checks(text_of, definitions=None, citations=False, draft=False, decisions=None):
    """The construct checks whole, over the specs' texts by their paths, references' links stripped ->
    (findings, warnings, candidates). The setup they read runs fresh first: the record types, facts and closed sets
    the specs declare, each construct's Reference Key, and the parts a reference names; no state of an earlier call is
    read. Then each declared construct's structure, file by file, and the checks that read across files. The setup
    stays in place after the call, for a caller reading the specs further by it. `definitions`, where given, takes
    the place of the script's copy of each definition's table of fields and of its tables of columns it names, for
    this call alone, as a design's Drafts leave them, and the copy stands again after it. `citations`, where true, keeps
    the findings of the audit-specs script's check that a reference to a part matches exactly one part."""
    conventions, errors = construct_rules.draft_conventions(text_of.get(modeling.HOME, "")) if draft else ({}, [])
    if draft and decisions:
        conventions = decisions
    with modeling.drafted_copy(definitions or {}, conventions), modeling.reuse_declarations():
        found, warnings, candidates = _run_checks(text_of, citations, draft)
        if draft:
            errors += construct_rules.opening_word_findings()
            import record_types
            for path, body in text_of.items():
                if record_types.is_form_template(path):
                    continue
                if conventions or "| Required |" in body:
                    construct_rules.check_decisions(path, body, found)
                if conventions and "**Records:**" in body:
                    record_checks.record_findings(path, body, found)
        return errors + found, warnings, candidates


def _run_checks(text_of, citations=False, draft=False):
    """The construct checks whole, as run_checks has them, over the script's copy of the definitions as it stands."""
    import record_types

    # Every cross-file check visits the same bodies. Keep only these projections for this run.
    sections = cache(source_text.sections)
    strip_fences = cache(source_text.strip_fences)

    # no form template is authored with the constructs, a skill's or the core canon's
    text_of = {r: body for r, body in text_of.items() if not record_types.is_form_template(r)}
    # Draft files replace the whole source, including declarations inside worked examples.
    # For ordinary partial inputs without declarations the installed canon supplies the setup.
    canon = {r: body for r, body in project_files.canon_texts().items() if not record_types.is_form_template(r)}
    setup = dict(canon, **text_of)
    declared = dict(canon, **{r: body for r, body in text_of.items() if draft or r not in canon or modeling.declarations(strip_fences(body), sections(body))})
    for state in (record_types.TYPES, record_types.BLOCK_TYPES, record_types.DECLARATION_TEXTS,
                  record_types.CONSTRUCT_KEYS, record_types.NAME_CITED):
        state.clear()
    found, warned = [], []
    found += record_types.declared_types(declared)
    record_types.DECLARATION_TEXTS.update(text_of)
    found += record_types.closed_set_findings(declared, sections, strip_fences)
    found += record_types.construct_keys(declared)
    found = [f for f in found if f[1] in text_of]
    # the parts a reference names, read for the Name column's check; the reference's own findings, the audit-specs
    # script's check that a reference to a part matches exactly one part, kept where they are asked for
    for r, body in text_of.items():
        for i, line in enumerate(strip_fences(body).split("\n"), 1):
            for m in modeling.CITATION.finditer(line):
                cite = m.group(1).strip()
                if not reading.nested(cite) and not cite.startswith("§"):
                    continue
                path, target, sel = source_text.parse_citation(cite, r)
                if sel is not None and path in setup and target in sections(setup[path]):
                    record_types.record_citation(sel, path, target, setup, r, i, found if citations else [])
    for r, body in text_of.items():
        constructs_definitions.construct_findings(r, strip_fences(body), found, sections(body))
    # a Name column, present exactly where a part of its table is referred to from outside its section
    constructs_references.name_column_findings(text_of, record_types.NAME_CITED, found, sections, strip_fences)
    # a submachine state, governed by one machine and left by its exits
    constructs_submachines.submachine_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # an effect, the Algorithm or the Decision Table a transition runs
    constructs_conditions.effect_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # the facts an exclusive choice's guard compares a fact with, declared in any file
    constructs_conditions.guard_fact_findings(text_of, found, sections, strip_fences)
    # the word a guard tests a fact for, one of the fact's Values
    constructs_conditions.guard_value_findings(text_of, found, sections, strip_fences)
    # the fact a machine's state is recorded in, its Values holding each state
    constructs_conditions.recorded_in_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # a configured instance's Held In, and the construct an Extends extends
    constructs_references.held_in_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # what runs an Algorithm, and the facts a run gives
    constructs_algorithms.algorithm_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # each Constraint's rule, when it holds and what keeps it, a rule nothing keeps a warning
    constructs_constraints.constraint_findings(text_of, found, warned, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # each DAG's tasks' work and what runs it, and two tasks free at once giving one fact or reading what the other gives
    constructs_graphs.dag_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # each trigger written in FEEL in its form, and a machine's Trigger Classes
    constructs_submachines.occurrence_findings(text_of, found, sections, strip_fences, modeling.CITATION, source_text.resolve)
    # each copy the checks hold of a table in the specs, held to its home: the constructs' fields, columns and
    # definitions, and FEEL's functions, its kept words and the canon's functions
    for path in (modeling.HOME, modeling.DIAGRAMS_HOME):
        if path in text_of:
            text = text_of[path]
            found += [(rule, path, line or 1, msg) for rule, line, msg in modeling.field_table_findings(text, sections(text), path)]
    if modeling.HOME in text_of:
        text = text_of[modeling.HOME]
        for check in (constructs_references.column_table_findings, modeling.definition_findings):
            found += [(rule, modeling.HOME, line or 1, msg) for rule, line, msg in check(text, sections(text))]
    path = "specs/methodology/expressions.md"
    if path in text_of:
        text = text_of[path]
        for check, rule in ((expressions.function_table_findings, "expressions.md § Expressions § FEEL § Its Functions"),
                            (expressions.keyword_findings, "expressions.md § Expressions § FEEL § Names"),
                            (expressions.library_table_findings, "expressions.md § Expressions § FEEL § The Canon's Functions")):
            found += [(rule, path, line or 1, msg) for line, msg in check(text)]
    candidates = constructs_construct_candidates.construct_candidates(list(text_of.items()), sections, strip_fences)
    return found, warned, candidates
