"""Public operations for constructs."""

from typing import TYPE_CHECKING as _TYPE_CHECKING
import modeling as _modeling
from construct_rules import (
    DRAFT_CHECK, OPENING_WORDS_HOME, check_decisions, draft_conventions, field_role, opening_words,
    presence_error, valid_presence, in_application_specs, extends,
)
from modeling import (
    ANY_ORDER, AT_ONCE, CONTINUE_WORD, END_WITH, FOR_EACH, GATHERING, LEFT_OPEN, ORDER_KEY, PART,
    ROUNDING_MODES, RUN_HEAD, steps_of, table_ready, for_each, APPLIES_TO, CITATION, NOTHING_ENFORCES,
    RECORDS_FIELD, CLASSES, CLASS_COLUMNS, EXPRESSION_TRIGGERS, trigger_key, checked_facts, construct_reads,
    evaluate, fact_record_findings, CONFIGURED, CONSTRUCT, DECLARED, DECLARED_RULE, DECLARING, DEFINING,
    DEFINITIONS, DIAGRAMS_HOME, FIELDS_RULE, FIELD_TABLES, HOME, INHERITANCE, INSTALLED, INTERFACES, KEYED,
    MODIFIERS, NAMES, ORDERED, PART_IDENTIFIER, REFERENCES, RULE, SPECIFIED_BY, answers, field_rule,
    table_home, table_rule, feel, cells, form_of, keyed, ANY_OLD_KEY, CODE_SPAN, COMPARISON_OPENING,
    COMPARISON_WORDS, DATE, DATE_TIME, DT_DURATION, END, END_AT_TAIL, END_WORD, FACT_NAME, FIELD, FORMS,
    JUMP, JUMP_WORDS, LABEL, LABEL_WORD, LIST_FIELDS, NAMEABLE, NONE_CELL, NONE_COLUMNS, NULL, NUMBER,
    OLD_KEYS, OPTIONAL_COLUMNS, POLICIES, QUESTION, QUOTED, QUOTED_LIST, RECORD_FIELDS, SECTION_FIELDS,
    SEPARATOR_MARK, SEPARATOR_OF_BRANCHES, STATES, TIME, WHY_COLUMN, YM_DURATION, block_faults,
    block_refusal, field_values, jumps, quoted_values, FORM_OPENING, TABLE_OPENERS, construct_named, matches,
    outside, overlap, symbolic, declarations, LIST_OF_CITATION, TABULAR, values_form, RUN_KINDS, WORK_KINDS,
    cited_records_constructs, named_whole, paths, runs_when_findings, Overlapping, Undecided, absent_of,
    aggregate, as_read, configure_fact_readers, computed_columns, default_output, domains_of, fact_records,
    facts_of, rank, resolve, with_reads, CONJUNCT, EXIT, GENERAL, GOVERNED, SUBMACHINE, VALUE, boolean_facts,
    guard, kept_word_facts, kept_words, LIST_OR_RANGE, READS_ITEM, TYPE_KINDS, computing, kind_of_type,
    multi_hit, table_gives, table_takes, column_tables_of, definition_findings, drafted_copy,
    field_table_findings, field_table_of, field_rows, field_table_heads,
)
from ._algorithms import algorithm_findings, io_items
from ._checks import run_checks
from ._conditions import effect_findings, guard_fact_findings, guard_value_findings, recorded_in_findings
from ._constraints import constraint_findings
from ._construct_candidates import construct_candidates
from ._dag import DURATION_KINDS, ENDED, LEAVING, TIMEOUT_LITERAL
from ._definitions import construct_findings, nested_places, placed_declarations
from ._graphs import dag_findings
from ._references import (
    COLUMN_SECTIONS, LEADS, column_table_findings, held_in_findings, name_column_findings,
    _against_a_fact as against_a_fact, _choice_against_a_fact as choice_against_a_fact,
    _kinds_named_only_here as kinds_named_only_here, _settled as settled,
)
from ._submachines import occurrence_findings, submachine_findings

# Drafts replace these tables, and each reading installs its own fact resolvers.
# A normal re-export would retain the objects from the first import.
if _TYPE_CHECKING:
    from modeling import (
        CLOSED_SET, DEFAULTS, DEFINITION_FIELDS, FACTS_SECTION, FIELD_RULE, FIELD_TABLE, FIELD_VALUES,
        MEMBERS, OWN_DEFINITION_FIELDS, OWN_FIELDS, READ_FACT, REQUIRED, ROOT_FIELDS, SPECIFIED,
    )


def __getattr__(name):
    if name in {"CLOSED_SET", "DEFAULTS", "DEFINITION_FIELDS", "FACTS_SECTION", "FIELD_RULE", "FIELD_TABLE",
                "FIELD_VALUES", "MEMBERS", "OWN_DEFINITION_FIELDS", "OWN_FIELDS", "READ_FACT", "REQUIRED",
                "ROOT_FIELDS", "SPECIFIED"}:
        return getattr(_modeling, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
