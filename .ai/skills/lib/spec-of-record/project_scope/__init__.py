"""Project scope, stack classification and annotations."""

from ._annotations import annotation_lines, annotations, check_annotations, provide_units, rule_of
from ._classification import ALIASES, CODE, IGNORED, TEST_DEFINITIONS, WHY, canonical, require, variant
from ._registry import (
    declared_library, library_at, REGISTRATIONS, REGISTRY, REGISTRY_RULE, registry, section_records,
    skill_dirs, skill_library,
)
from ._scope import (
    A_RUN, DESIGNS_CHANGE, DESIGN_SCOPE, FIXTURE_FILE, OVERVIEW, READS_MARKER, READ_FOR, SCRATCH_SPACE,
    SERVING_VALUES, SET_FILE_NAMES, TESTS_FILE, TEST_DECLARES, TEST_SETS, TEST_SET_FILE, THE_FILE,
    WORKING_FILES_COLUMN, WORKING_FILES_HOME, WORKING_FILES_SECTION, WORKING_FILE_PATHS, canon_leaves,
    canon_scope_home, excluded_path, exclusion_patterns, files_under, is_working_file, named_by, reached,
    run_sub_scopes, scope_folder, scope_records, serving_table, working_files_table,
)
from ._stack import (
    FORM, RULE, SPECS, STACK, STACK_FOLDER, STACK_RULE, TAG, code_files, code_roots, language_cells,
    missing_roots, stack_files, stack_languages, stack_table, unnamed_languages,
)
