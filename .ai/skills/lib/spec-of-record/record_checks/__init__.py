"""Checks for records, citations and prose."""

from ._check_homes import CHECK_HOMES, SCRIPT_CHECK_HOME
from ._citations import (
    SHARED_STEPS, blank_line_findings, blank_line_table_findings, citation_link_findings, construct_findings,
    environments_findings, field_place_findings, first_table, image_findings, in_place, index_findings,
    names_a_place, record_form_findings, shared_step_citations, table_findings, technical_list,
    technical_specs_findings, workflow_citations, _found as found,
)
from ._prose import (
    CHECK_DIRECTORY, CHECK_REFERENCE, CHECK_TYPES, check_owners, check_references, group_rule,
    APPLICATION_PATH, BARE_ABBREVIATION, BARE_TERM, CLEAR_PROSE_FILE, EXAMPLE_PATH, FINISHED_STYLE_FILE,
    GENERIC_APPLICATION_FILES, LONG_ONLY, LONG_SENTENCE_MARKS, LONG_SENTENCE_WORDS, OTHER_NAMES, QUOTED,
    RESIDUE_PATTERNS, RHYTHM_MEAN, RHYTHM_SENTENCES, RHYTHM_SHORT, SENTENCE_BREAK, SENTENCE_PATTERNS,
    STYLE_RULE_DIR, TABLE_RULE, VENDOR_NAMES, VOICE_TABLES, application_paths, citation_spans, clear_prose,
    code_masked, coverage_findings, glossary_terms, ignore_rules, ignored_findings, inside_clause,
    long_sentences, paragraphs, prose_sentences, sections_enforced, style_phrases, term_forms, voice_files,
    voice_table_findings, voice_tables, voice_terms, words_of,
)
from ._records import (
    ABBREVIATION_RULE, ALLOWED, AUTHORING, BOLD_LEAD_INS, BOLD_SPAN, CANDIDATE, CITATION, CLEAR_PROSE,
    CODE_RULES, COVERAGE_RULE, DEPARTS_FOR, DIAGRAMS_RULE, DIAGRAM_LABEL, EMPHASIS, ENVIRONMENTS,
    ENVIRONMENTS_FOLDER, FIELDS, GLOSSARY, GLOSSARY_RULE, IMAGE, IMPACTS_CITED, ITALIC_OPENING, KINDS, LAYER,
    LEDGER, LINE_OPENING, LINK_RULE, LIST_OR_QUOTE, LITERAL_TEXT, MAPPING, NESTED, NOT_PROSE,
    NUMBERED_COMMENT, NUMBERED_ITEM, NUMBERED_LEAD_IN, ODD_EMPHASIS, ORDINALS_RULE, RECORDED_ABBREVIATION,
    REGISTER, SCENARIOS, SCOPE_TREE, SCRIPT_SUFFIXES, SKIPPED_STEPS_AT, SKIPPED_STEP_HOME, SPECS_AGENTS,
    SPECS_ARCHITECTURE, TABLES, TECHNICAL_FILES, TESTS_CODE, TITLING, WHERE_A_FILE_GOES, WORKING_FILE,
    WORKING_FILES, WORKING_FILES_HOME, WORKING_FILES_RULE, WRITING_A_REFERENCE, environment_findings,
    in_environments, record_findings, test_scripts, unnamed_record_sections, _NUM as NUMBER_WORDS,
    _check_records as check_records,
)
from ._typography import (
    NESTED_TABLE, OWN_CASING, basic_findings, field_findings, header_findings, mapping_table_findings,
    _is_mapping as is_mapping,
)
