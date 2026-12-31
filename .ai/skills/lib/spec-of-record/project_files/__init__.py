"""File inventories and project trees for each scope."""

from ._indexes import index_entries, navigation_index

from ._apply_copy import (
    APPLYING_COPY, KEPT_REVISION, copied_files, copy_folders, copy_tree, is_kept, others_folder, standing_copy,
)
from ._canon_texts import canon_texts
from ._file_tree import FileTree, project_paths
from ._fixtures import (
    BELOW_NORMAL_PRIORITY, EXAMPLES, FIXTURES_INDEX, FIXTURE_FIELDS, FIXTURE_INDENT, FIXTURE_KEY,
    FIXTURE_RECORDS, MODEL_THREADS_NAMED, NICER_BY, fixture_spans, fixtures_of, machine, md_files,
    methodology_files, spec_texts, yield_the_machine,
)
from ._scope_paths import canon_files, scope_paths, scope_tree
from ._scope_tree import ScopeTree, indexed, reads_markers
