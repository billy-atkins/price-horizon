"""Public operations for search."""

from ._readings import index_reading_units

from code_checks import list_candidates
from constructs import construct_candidates
from search_targets import candidate_tree, listed, under
from process_info import QUERY, STILL_ACTIVE, SYNCHRONIZE, TERMINATE, process_started
from ._candidate_groups import candidate_groups, candidates, counterpart_candidates, direction_candidates
from ._candidates import (
    citation_candidates, glossary_candidates, literal_candidates, skill_candidates,
    style_and_agent_candidates, voice_candidates,
)
from ._clients import Local, Searcher, Served, search_of
from ._commands import (
    Asked, COVERS, FLAGS, OPTIONS, USAGE, WRITES_A_RESULT, files_worked_over, main, run_check_requirements,
    run_check_result, run_dispose, run_install_model, run_show_cited_sections, run_show_citers,
    run_show_code_structure, run_show_lines, run_show_pattern_matches, run_show_similar_passages,
    run_show_snapshot_code, run_show_term_uses, stopping, usage,
)
from ._identity import (
    CANDIDATES, COMMITTED_FIXTURE, COMMITTED_OPERATIVE, CORE_CANON, CURRENT_FIXTURE, CURRENT_OPERATIVE,
    DEEPEST, DIMENSIONS, DURABLE_KIND, EMBED_BATCH, EMBED_RUN, HELD, INDEX, KEPT_KINDS, KINDS, MAX_NAME,
    MODEL, NAMES_NOTHING, NOT_KEPT_STRUCTURES, NO_FILE, NO_PLACE, NO_WORD, OF_A_COMMIT, OLD_RESULTS, PASSAGE,
    QUESTION_TURNED_BACK, RANKED, SCHEMA, SCRATCH, SENTENCE, SKILL, SKILLS, SNAPSHOT, STANDS, STRUCTURES,
    TARGETS, TIERS, WORKING, code_reading, own_reading, working_files,
)
from ._index import Search
from ._install_model import (
    REQUIREMENTS, check_requirements, embedder, install_model, missing_requirements, requirements_report,
)
from ._launch import (
    BREAKAWAY_FROM_JOB, NEW_PROCESS_GROUP, NO_WINDOW, STANDS_IN, dispose, launch, served_code,
)
from ._markdown_keys import (
    comment_annotations, construct_tables, constructs_keys, find_part, key_columns, markdown_parts,
    section_parts, unit_covered,
)
from ._models import (
    ANNOTATION, BARE, ENTRY, LINK, MissingRequirements, markdown_citations, markdown_headings,
    markdown_lines, markdown_passages, parse_citation, remove_old_models, squeeze, strip_links, written,
)
from ._parsers import (
    CALL_QUERIES, DIFFERENCES, LABEL_LANGUAGES, QUOTED, SIBLING_BODIES, SIBLING_LANGUAGES, TEMPLATES,
    UNIT_QUERIES, compiled_queries, indexed_units, python_comment_lines, read_tree_sitter, read_units,
    tag_roles, tree_sitter_parser,
)
from ._processes import (
    ADDRESS, BUSY, CALLS, DISPOSED, ENDED, FAILURE, GONE, NOT_READY, NotServed, PROCESS, PROCESS_HEADER,
    READY_NOW, ROOT_HEADER, RUNNING, RUN_PAST, SEARCH_LOCK, SERVING_LOCK, Started, end_outright, released,
    started_by,
)
from ._reach import (
    CALLS_INTO, code_language, code_reach, counterpart_reading_units, definitions_and_calls, language_family,
    rule_comparison_units, skill_form_units,
)
from ._readings import (
    STACK_TERMS, code_reading_units, diagram_reading_units, placement_reading_units, stack_path,
    stack_readings, stack_sources, stack_tables, summary_reading_units,
)
from ._records import FileLock, end_serving_within, forget_address, mark_run, read_address, read_run
from ._references import (
    EXTRA_CALLS, JAVA_BASE, JAVA_NEW, LANGUAGES, NO_UNITS, RELATIONS, RELATION_QUERIES, RUBY_NEW,
    TAGGED_CALLS, TAGGED_REFERENCES, TAG_LIMIT, TREE_SITTER, bare_field, item_field, operation_gap,
    read_python, sentences, split_passage, strip_markup,
)
from ._requirements import (
    CannotSearch, GIT, MODEL_MEMORY, NONE_READ, Requirement, asked, committed_tree, home, model_folder,
    model_threads, project_root_of, version_control,
)
from ._results import PLACE, Place, Result, valid_place
from ._scoring import PassageScores, comparable_counts, fixture_files, operative_files, prerequisite_roles
from ._service import Service, internal, serve, start_watcher, watch
from ._snapshot import BOUNDS, IDLE, KEEP, LIVE, POLL, READY, RUN, STAND, STARTS, TRIES, VERSION
from ._target_snapshot import snapshot
from ._tokens import (
    CODE_FENCES, MARKDOWN_FENCES, MAY_OPEN_HTML, NO_PROSE, code_prose, inline_runs, is_question,
    markdown_prose, normalize, opening_comments, paragraphs, phrase, prose_sentences, python_prose,
    run_sentences, stems, together_in, tree_sitter_prose, words_apart,
)
from ._transport import ANSWERED_NOT, is_served
from ._zoom_out_reach import (
    around_and_up, citing_places, markdown_reach, script_reach, script_units, whole_section, zoom_out_reach,
)


def __getattr__(name):
    """Read state that the owner replaces during a run."""
    if name == "MODEL_LOADS":
        from . import _models as _owner
        return _owner.MODEL_LOADS
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

import project_scope

# the packages beneath this one read a code file's comments through these parsers
project_scope.provide_units(LANGUAGES, read_units)
