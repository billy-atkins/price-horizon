"""Construct definitions, decision tables and record parsing."""

from typing import TYPE_CHECKING as _TYPE_CHECKING
from . import _declarations, _resolve
from ._action import (
    ANY_ORDER, AT_ONCE, CONTINUE_WORD, END_WITH, FOR_EACH, GATHERING, LEFT_OPEN, ORDER_KEY, PART,
    ROUNDING_MODES, RUN_HEAD, steps_of, table_ready, _for_each as for_each, _kind_name as kind_name,
    _unset_at_ends as unset_at_ends, _expression as expression, _step_sets as step_sets, _run as run,
    _set as set, _bind as bind, _action as action, _differs as differs,
)
from ._basic_tables import basic_tables
from ._citations import APPLIES_TO, CITATION, NOTHING_ENFORCES, RECORDS_FIELD
from ._classes_table import CLASSES, CLASS_COLUMNS, EXPRESSION_TRIGGERS, trigger_key
from ._decision_tables import (
    checked_facts, construct_reads, evaluate, fact_record_findings, _decision_table as decision_table,
)
from ._declarations import (
    CONFIGURED, CONSTRUCT, DECLARED, DECLARED_RULE, DECLARING, DEFINING, DEFINITIONS, DIAGRAMS_HOME,
    FIELDS_RULE, FIELD_TABLES, HOME, INHERITANCE, INSTALLED, INTERFACES, KEYED, MODIFIERS, NAMES, ORDERED,
    PART_IDENTIFIER, REFERENCES, RULE, SPECIFIED_BY, answers, field_rule, table_home, table_rule,
)
from ._feel import feel
from ._fields import (
    _cells as cells, _form_of as form_of, _keyed as keyed, ANY_OLD_KEY, CODE_SPAN, COMPARISON_OPENING,
    COMPARISON_WORDS, DATE, DATE_TIME, DT_DURATION, END, END_AT_TAIL, END_WORD, FACT_NAME, FIELD, FORMS,
    JUMP, JUMP_WORDS, LABEL, LABEL_WORD, LIST_FIELDS, NAMEABLE, NONE_CELL, NONE_COLUMNS, NULL, NUMBER,
    OLD_KEYS, OPTIONAL_COLUMNS, POLICIES, QUESTION, QUOTED, QUOTED_LIST, RECORD_FIELDS, SECTION_FIELDS,
    SEPARATOR_MARK, SEPARATOR_OF_BRANCHES, STATES, TIME, WHY_COLUMN, YM_DURATION, block_faults,
    block_refusal, field_values, jumps, quoted_values, _a as a, _margin_field as margin_field,
    _jump_form as jump_form, _is_name as is_name, _ends_in_jump as ends_in_jump,
)
from ._forms import (
    FORM_OPENING, TABLE_OPENERS, construct_named, matches, outside, overlap, symbolic, _points as points,
    _kind as kind, _reuse_declarations as reuse_declarations,
)
from ._forms_declarations import declarations
from ._list_of_citation import LIST_OF_CITATION, TABULAR, values_form
from ._parse_records import parse_records
from ._read_declarations import (
    RUN_KINDS, WORK_KINDS, cited_records_constructs, named_whole, paths, runs_when_findings,
)
from ._record_declarations import (
    BLOCK_TYPES, FIELD_KEYS, FORM_FIELD_KEYS, KEY_VALUE, SET_UP_FROM, TYPES, block_path, closed_set,
    form_field_keys, is_form_template, read_for_records, type_of, _TEXT_OF as DECLARATION_TEXTS,
    _self_holding_findings as self_holding_findings, _raw_type as raw_type, _resolve_types as resolve_types,
)
from ._record_fields import (
    FACT_HOME, FIELDS, FIELD_LINE, LAST_TOP_LEVEL, NESTED_HOME, RECORD_FORM, opens_key, read_block,
    read_item, _indent as indent, _next_nonblank as next_nonblank,
)
from ._records import Record, derive, nested_lines, record_fields, record_of, value_of
from ._resolve import (
    Overlapping, Undecided, absent_of, aggregate, as_read, configure_fact_readers, computed_columns,
    default_output, domains_of, fact_records, facts_of, rank, resolve, with_reads, _named as named,
    _has_default as has_default,
)
from ._state_machines import (
    CONJUNCT, EXIT, GENERAL, GOVERNED, SUBMACHINE, VALUE, boolean_facts, guard, kept_word_facts, kept_words,
    _machine as machine, _choice_groups as choice_groups, _cell as cell,
)
from ._table_takes import (
    LIST_OR_RANGE, READS_ITEM, TYPE_KINDS, computing, kind_of_type, multi_hit, table_gives, table_takes,
    _classes_form as classes_form, _named_otherwise as named_otherwise,
)
from ._tables import (
    CONSTRUCTS_HOME, CONSTRUCT_KEYS, NAME_CITED, cited_value_findings, construct_keys,
    declared_construct_keys, row_citation, table_holding,
)
from ._verification import (
    column_tables_of, definition_findings, drafted_copy, field_table_findings, field_table_of,
    _field_rows as field_rows, _field_table_heads as field_table_heads, _column_rows as column_rows,
)

# Drafts replace these tables, and each reading installs its own fact resolvers.
# A normal re-export would retain the objects from the first import.
if _TYPE_CHECKING:
    from ._declarations import (
        DEFAULTS, DEFINITION_FIELDS, FIELD_RULE, FIELD_TABLE, FIELD_VALUES, MEMBERS, OWN_DEFINITION_FIELDS,
        OWN_FIELDS, REQUIRED, ROOT_FIELDS, SPECIFIED,
    )
    from ._resolve import CLOSED_SET, FACTS_SECTION, READ_FACT


def __getattr__(name):
    if name == "conventions":
        return _declarations._conventions
    if name in {"CLOSED_SET", "FACTS_SECTION", "READ_FACT"}:
        return getattr(_resolve, name)
    if name in {"DEFAULTS", "DEFINITION_FIELDS", "FIELD_RULE", "FIELD_TABLE", "FIELD_VALUES", "MEMBERS",
                "OWN_DEFINITION_FIELDS", "OWN_FIELDS", "REQUIRED", "ROOT_FIELDS", "SPECIFIED"}:
        return getattr(_declarations, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
