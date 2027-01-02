"""Design documents and the evidence used to check them."""

from ._application_research_chosen import (
    APPLICATION_SCOPES, ASSESSED_AGAIN_FOR, CAUSE_RULE, GOALS_SEARCHED_RULE, RESEARCH_COVERS_RULE,
    application_research_chosen, assessment_verdicts, coverage_due, earlier_paths, kept_verdicts,
    modern_research, research_indexes, research_report, researched_areas,
)
from ._assignments import (
    KEPT, checks_without_cases, code_checks_without_cases, collected_script_cases,
    covers_the_tests, impact_matches, owed_obligations, owed_script_comparisons, scoped_script_cases,
)
from ._canon_rule import canon_rule, report_parts, search_commits
from ._canon_table_error import CanonTableError
from ._carried_forward import carried_forward
from ._changes import (
    additional_files, additional_matches, created_paths, holds_fixture_file, logged_places, phrase_places, places, retired_phrases,
    step_files, step_places, within_steps,
)
from ._check_changes_outside_steps import check_changes_outside_steps, check_retired_wording, show_fix_candidates, show_retired_wording
from ._checklist import (
    apply_origin, change_reading_checks, change_since, changed_audit_files, files_at, kept_copy, ranges,
    revision_texts, rewritten_units, rule_comparisons, start_inventory, targeted_code_readings, text_of_bytes,
)
from ._citation_file import (
    INPUT_MARK, SAVED_RESEARCH, citation_file, citation_miss, design_file, directly_assigned,
    evidence_fingerprint, input_folder, input_key, input_mark, keep_input, reaches, recovered, report,
    research_reports, search_reaches_area, standing_places,
)
from ._content_hash import binding, content_hash, read_entries, stamped_entry_lines
from ._destination_records import destination_records, valued_activities
from ._earlier import (
    APPLYING_COPY, KEPT_REVISION, Earlier, before, copy_folders, drop, git_changes, is_kept, keep_others, last_commit,
    revision_paths, searches_earlier,
)
from ._drafts import (
    draft_decision_table, draft_place_problems, held_text, keyed_edit, own_text_alone, projected_definitions,
    require_fixture_file, snippet_lines, stand_whole_places,
)
from ._evidence import (
    READS, covered_scopes, evidence_revision, independent_readings, instructions_reached,
    prescribed_readings, resting_on_nothing, revision_digest, scoped_evidence_sources,
    snapshot_revision, unique_evidence_fields,
)
from ._field_of import VERSIONED, field_of, records, records_read
from ._findings import (
    SIFTS, audit_observation_problems, authority_problems, cause_change, change_places, deeper,
    departure_problems, earlier_order, is_change, justified_problems, kept_as_problems, order_problems,
    own_places, place_order_problems, settlement_line, sift_problems, users_call,
)
from ._forms import (
    AUDITS, AUDIT_OUTCOMES, AUDIT_SKILLS, BLOCKS_RULE, BYPASS, CHECKING_ENTRIES, ENTRY_AT_VERSION_READ,
    FINISHED, GOALS_AGREED_RULE, HISTORICAL_TRIAGES, KEY, NO_PLANS_FOLDER, PAST_THE_FRAME, PLAN_TYPES, REQUEST,
    SETTLED_JUDGMENTS, STATES, STATUS_RULE, TRIAGE, UNFINISHED_CALL, UNFINISHED_NAME, agreed_before, apply_under,
    archive_brief, continuation, current_major, cut_short, dependency_view, directed_at, effective_text,
    field_blocks, find_brief, gate_problems, goal_type, header_text, held_back, history_path, impact_members,
    is_design, is_plans_folder, later_apply_replaced, locate_brief, log_type, named, of_current_major,
    opening_fields, optional_entry_fields, own_names, plan_type, publication_turn, read_design, read_designs,
    read_name, rename, report_fields, retired_type, status_unread,
)
from ._handback import (
    COLD_PARTS_KEPT, EVIDENCE_MARK, PLACES_RULE, QUOTED_RULE, REPORT_WORKFLOW, cleared_report, cold_lines,
    evidence_marks, fingerprint, fingerprinted, part_texts, report_hash, report_stamp, returned_report,
    unmatched_cold_parts, with_report_stamp,
)
from ._historical_checks import (
    WORK_MODULES, WORK_RUN, check_constructs, checks_over, work_changes,
)
from ._judgments import (
    a_design, cause_key, frame_finding_places, frame_judgment_problems, goal_judgment_problems, holds_part,
    last_words, quoted_problems, report_counts, settled_findings, unresolved_places, versions_read, words_at,
)
from ._legacy_places import findings_of, legacy_places
from ._over_applied import load_report, log_entries, over_applied
from ._owes_ending import owes_ending
from ._research_record import ResearchError, expanded, frame_parts, record_of, split_record
from ._part_span import level_three, level_two, part_span, section
from ._plan import (
    AUDIT_KIND, Attempt, Bypass, SUB_SCOPE_FIELDS, audit_destination, read_plan, reference_problems,
    report_destinations, sub_scope_problems,
)
from ._plan_sections import (
    STARTED_BY, UNRECORDED_ATTEMPT, VALIDATION_RUNNING, captured_research, plan_parts, publish_history,
    rename_reference, save_attempt, unrecorded_attempts, validation_folder, validation_turn,
)
from ._proposal_decisions import proposal_decisions
from ._read_report import (
    ONE_PLACE, PLACE_FIELDS, RECORD_PARTS, REVIEWER_PARTS, places_problems, read_report, report_places,
)
from ._receipt_paths import question_links, receipt_paths
from ._report_ending import report_ending, settlement_block
from ._report_fields import (
    ANCHORS, ASSESSED, AUTHORITIES, BLANK_LINES_RULE, BROKEN_RULES, BUILDER_PARTS, CARRIED, COMPARED_FRAME,
    COMPARED_GOALS, CONFIRMED_BY, CONSTRUCT, CONSTRUCT_CHOICE, COUNTED, COUNT_RULE, CUT_SHORT, DECIDED,
    DEPARTURE_REASON, DIAGNOSIS_ANSWERED, DIFFERENTIAL, EVERY_SELF_REVIEW, FIELDS_RULE, FINGERPRINT,
    FIXES_OF_THE_PLAN, FIX_APPROVED, FLAWS, FORM_RULE, FRAME_COMPARISON, FRAME_JUDGMENTS, GOAL_COMPARISON,
    GOAL_JUDGMENTS, HAND_BACK, INDICATORS, JUDGMENT, LANDS_ON, LEAD_IN_PLACE, MARKS, MISS_QUESTION,
    NONE_HELD, ORDERS, OWN_READING, OWN_SETTLING, PURPOSE_RE_EVALUATION, READ_VERSION,
    RECORDED_JUDGMENTS_RULE, REPORT_FORM, REPORT_HOME, REPORT_STAMPED, REPORT_TITLE, REQUIRED_BY,
    REVIEWER_ACCOUNT, REVIEWS, REVIEW_READING, SCRIPTS, SEARCHES_PART, SETTLEMENT_FIELDS,
    STAMPED_REPORT_RULE, STOPPED_AT, THE_STRUCTURE, TITLE_FIELDS, TRACED_CONSTRUCTS, UNDER_ITS_GOAL, UNFIXED,
    USER_EDIT, WORKED_CASE, as_given, as_record, beneath, cite, cited_places, covered, covers, place_key,
    place_list, place_of, rel_to, report_file, report_types, report_version,
)
from ._report_form import (
    AUDIT_FINDINGS, JUDGED_FINDING, RUN_OBSERVATIONS, SCRIPT_FINDING, audit_finding_problems, form_problems,
    layout_problems, settled_problems, triage_read, triaged_report,
)
from ._report_keys import (
    AUDIT_CHOICE_HOME, AUDIT_KINDS, apply_begun, audit_choice, audit_choice_table, changed_files,
    choice_options, declared_design_changes, design_changes, design_files, design_sub_scopes, key_problems,
    left_out, line_places, required_sub_scopes, settled_list, step_lines,
)
from ._require import require
from ._research_view import (
    at_place, beside_records, combined_impact, contributions, declined_places, names_of_text, own_at,
    research_view, with_admissions,
)
from ._review_evidence import (
    ACTIVITY, APPLY_ACTIVITY, AUTHORIZED, BASIS, HISTORY, STEER_CITED, VALIDATIONS, activity_data,
    activity_progress, review_basis, review_evidence, review_stage, review_text, withdraws_reading,
)
from ._rows_as_written import rows_as_written
from ._search_evidence import (
    scope_files,
    COMMITTED_FILES, COMMITTED_FIXTURES, CURRENT_FILES, CURRENT_FIXTURES, LOGGED_SEARCH_FIELDS, MEANING,
    NAMES_NO_FILE, NAMES_NO_PLACE, NAMES_NO_WORD, SEARCH_SUB_SCOPES, SNAPSHOT_CODE, WORKING_FILES_TARGET,
    answer_inputs, asked_exact, check_answer, earlier_targets, exact_owed, logged_form, navigation,
    requested_window, rerun_targets, reviewer_keys, run_search, search_fact, search_form_problems,
    search_ground, search_place, search_target, serves_no_goal, unquoted,
)
from ._sections import (
    OBSERVATION_HOME, OBSERVATION_RULE, OPEN_TRIAGE, ROUTED, TRIAGES_HOME, canon_table, check_steers,
    hash_as_stamped, kebab, observation_problems, observation_records, observations_section, stamp, triages,
    validation,
)
from ._step_form import (
    binding_type, check_goals, check_steps, draft_record_problems, name_history, names_of,
    objective_constructs, read_steps, resolve_report_name, step_drafts, typed,
)
from ._suites import (
    AUTHORING_HOME, BOUND_LEAVING_THE_APPLICATION, BOUND_OUTCOME, CARRIED_BY_SKILL, ENFORCING_COLUMNS,
    INSTRUCTIONS_NAME, JUNIT, JUNIT_FAILED, JUNIT_OUTCOME, JUNIT_RERUN, JUNIT_ROOTS, JUNIT_TIME,
    SCRIPT_CHECK_NAMED, SUITE_FILE_FIELDS, SWEEP_BOUND_HOME, TESTS_RULE, TEST_ACTIONS, TEST_ACTIONS_NAME,
    TEST_CANON_NAMED_RULE, TEST_CHECKS, TEST_DECLARES, TEST_FILE_PATTERN, TEST_FIXTURE_FORM_RULE,
    TEST_FIXTURE_READ_RULE, TEST_HELD_RULE, TEST_INDEX_RULE, TEST_NO_INSTRUCTIONS_RULE, TEST_REPORT_RULE,
    TEST_SCRIPTS_DIR, TEST_SHARED, TEST_WAYS, check_units, coverage_problems, covering_files, held_both_ways,
    held_by_script, junit_problems, read_test_report, script_check_records, script_test_suites,
    stated_actions, suite_covers_path, sweep_bound, sweep_includes, table_enforced, tests_folder_problems,
)
from ._test_runtime import (
    TestDecisionError, atomic_result, collect_test_links, file_digest, lost_coverage, model_threads_env,
    previous_declaration, result_digest, result_history, run_pytest, run_size, runner_identity,
    selection_source, test_decision, test_policy, test_run_folder, write_results,
)
from ._text_at import text_at
from ._text_units import (
    UNITS_CARRIED_OUT, UNIT_HOME, logic_constructs, text_units, unit_file, unit_table_held, units_of,
)
from ._values_of import values_of
from ._vocabulary import (
    AGREED_VERSION, ANY_DESIGN_NAMES, APPLICATION_RESEARCH, AREAS, AREA_HOME, ASSESSED_AREAS, ASSESSMENT_HOME,
    BINDING_HOME, CARRIED_FORWARD, CASE_HOME, CAUSE, CHANGED_FOUNDATION, CHANGES, CODE_PLANS, DECLARED_HOME,
    DEPENDS_ON, DESIGN_REASSESSMENT, DESIGN_SCOPE, DRAFT_HOME, FIELDS, FINISHED_NAME, FIRST_VERSION,
    FORMER_OBSERVATIONS, FORMER_USER_WORDS, FRAME, FRAME_PART_TYPES, FRAME_RECORDS, FREED, GOALS_AGREED,
    GOAL_HOME, GONE_NAME, IMPACT, IMPACTS_HOME, LOG, LOG_HOME, MATERIAL, NOT_YET_DRAFTED, NOT_YET_STATED,
    OBJECTIVE_HOME, OBSERVATIONS, OLD_REASSESSMENT, OLD_STEER_TYPES, OPTIONAL, OUTCOMES, OUTCOME_HOME,
    OUT_OF_SCOPE_ITEM, OVER_APPLIED_HOME, PLANS, PRINCIPLE_HOME, RETIRED, RETIRED_HOME, SEARCH_HOME, SECTIONS,
    SENT_BACK, STAMP, STEER_HOME, STEP_BACK, STEP_BACK_CAUSES, STEP_BACK_FIELDS, STEP_HOME, TIMESTAMP, UNSTAMPED,
    UNSTAMPED_SECTIONS, UNTIL_FINISHED, UNVERSIONED, VERSION, cause_fields, changes_parts, declaration,
    declared_type, design_version, entry_version, major_start, major_starts, material, parse_version, raised,
    read_cause, set_names, starts_major, steer_changes, steer_type, valid_stamp, valid_timestamp, version_text,
    versions,
)
from ._what_paths import COMPARISONS, named_places, what_paths
from ._with_version import LOG_RULE, design_folder, with_version
from ._work_checks import local_skill, show_authoring_skills
from ._workspace import (
    REFACTOR_AND_REFINE_PATHS, cycle_reading, is_applying, kept_changes, refactor_and_refine_lines,
    repo_root, show_cycle_line_changes, uncommitted_changes,
)
from ._workstack import (
    UndeclaredScope, check_scope, check_stack, cross_file_citations, declared_scopes, design_scope_of,
    folder_file, is_working_file, required_paths, resolve, scope_list, within_bound,
)
