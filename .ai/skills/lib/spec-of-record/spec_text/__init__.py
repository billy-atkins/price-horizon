"""Public operations for spec text."""

from project_files import index_entries, navigation_index

from project_files import (
    canon_texts, FileTree, BELOW_NORMAL_PRIORITY, EXAMPLES, FIXTURES_INDEX, FIXTURE_FIELDS, FIXTURE_INDENT,
    FIXTURE_KEY, FIXTURE_RECORDS, MODEL_THREADS_NAMED, NICER_BY, fixture_spans, fixtures_of, machine,
    md_files, methodology_files, spec_texts, yield_the_machine, canon_files, scope_paths, scope_tree,
    ScopeTree, indexed, reads_markers,
)
from project_scope import (
    declared_library, library_at, REGISTRATIONS, REGISTRY, REGISTRY_RULE, registry, section_records,
    skill_dirs, A_RUN, DESIGNS_CHANGE, DESIGN_SCOPE, FIXTURE_FILE, OVERVIEW, READS_MARKER, READ_FOR,
    SCRATCH_SPACE, SERVING_VALUES, SET_FILE_NAMES, TESTS_FILE, TEST_DECLARES, TEST_SETS, TEST_SET_FILE,
    THE_FILE, WORKING_FILES_COLUMN, WORKING_FILES_HOME, WORKING_FILES_SECTION, WORKING_FILE_PATHS,
    canon_leaves, canon_scope_home, excluded_path, exclusion_patterns, files_under, is_working_file,
    named_by, reached, run_sub_scopes, scope_folder, scope_records, serving_table, working_files_table,
)
from source_text import (
    NO_WINDOW, background_worker, manual_attempt, publish_manual_report, pytest_environment, run_starter,
    APPLICATION_SPECS, CANON_SPECS, CODE, CODE_READING_CHECKS, CORE_CANON, DOCUMENTATION, FIXTURE_FILES,
    HEADING, OTHER, OWNED_CHECK_TABLES, READING_CHECKS, RECORD_SELECTOR, SCOPES, SCOPES_SECTION,
    SCOPES_TITLE, SCOPE_HOME, SCOPE_TREE_HOME, SKILLS, SPECS, SPEC_OF_RECORD, WORKING_FILES, headings,
    lineages, parse_citation, read, resolve, section_at_level, sections, strip_fences, ADDED_SECTION,
    FIXTURE, FIXTURES, FIXTURES_SECTION, OPERATIVE, ROOT_INSTRUCTIONS, TESTS, durable_kind, lines_reached,
    own_files, TEST_REPORT, TEST_RUN, TEST_RUN_NAMED, TEST_RUN_STARTER, CommitTree, as_root, audit_read,
    file_inventory, posix_join, tracked,
)
from ._excludes import (
    ANNOTATION, CHECK_NAMED, TEST_RUN_TURN, check_named, clear_run, take_run_turn, test_annotations,
)
