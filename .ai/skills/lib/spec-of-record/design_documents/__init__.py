"""Public operations for design documents."""

from ._research_inputs import (refers, annotated_places, CODE_ANNOTATION, FENCED, referring_places,
                               BUILDERS_CHOICE)
from ._comparisons import files_changed_since
from ._validation import tell_the_builder
from ._causes import stands
from ._show_replacements import open_questions_raised

from audit_requests import (
    assigned_evidence, declared_eval_cases, keep_files, audit_owner, audit_proof_matches,
    script_assignment_gaps, assignment_scope_problems, audit_run, audit_types, case_evidence_gaps,
    incomplete_code_report, receipt_outcomes, admit_request, audit_history, fresh_boundary, log_decision,
    matching_run, recover_selection, requested_boundary, settled_runs, spec_selection, targeted_base,
    evidence_gaps, eval_case_checks, impact_gaps, read_results, case_inputs, pass_applies, result_matches,
)
from design_evidence import (
    APPLICATION_SCOPES, ASSESSED_AGAIN_FOR, CAUSE_RULE, GOALS_SEARCHED_RULE, RESEARCH_COVERS_RULE,
    application_research_chosen, assessment_verdicts, coverage_due, earlier_paths, kept_verdicts,
    modern_research, research_indexes, research_report, researched_areas, KEPT, KEPT_REVISION,
    checks_without_cases, code_checks_without_cases, collected_script_cases, covers_the_tests,
    impact_matches, owed_obligations, owed_script_comparisons, scoped_script_cases, canon_rule, report_parts,
    search_commits, CanonTableError, carried_forward, created_paths, git_changes, holds_fixture_file,
    logged_places, phrase_places, places, retired_phrases, step_files, step_places, within_steps,
    check_changes_outside_steps, check_retired_wording, scope_files, show_fix_candidates, show_retired_wording, apply_origin, change_reading_checks,
    change_since, changed_audit_files, files_at, kept_copy, ranges, revision_texts, rewritten_units,
    rule_comparisons, start_inventory, targeted_code_readings, text_of_bytes, INPUT_MARK, SAVED_RESEARCH,
    citation_file, citation_miss, design_file, directly_assigned, evidence_fingerprint, input_folder,
    input_key, input_mark, keep_input, reaches, recovered, report, research_reports, search_reaches_area,
    standing_places, binding, content_hash, read_entries, stamped_entry_lines, destination_records,
    valued_activities, Earlier, before, drop, is_kept, keep_others, searches_earlier,
    draft_decision_table, draft_place_problems, held_text, keyed_edit, own_text_alone,
    projected_definitions, require_fixture_file, snippet_lines, stand_whole_places, READS, covered_scopes,
    evidence_revision, independent_readings, instructions_reached, prescribed_readings, resting_on_nothing,
    revision_digest, revision_paths, scoped_evidence_sources, snapshot_revision, unique_evidence_fields,
    VERSIONED, field_of, records, records_read, SIFTS, audit_observation_problems, authority_problems,
    cause_change, change_places, deeper, departure_problems, earlier_order, is_change, justified_problems,
    kept_as_problems, order_problems, own_places, place_order_problems, settlement_line, sift_problems,
    users_call, AUDITS, AUDIT_OUTCOMES, AUDIT_SKILLS, BLOCKS_RULE, BYPASS, CHECKING_ENTRIES,
    ENTRY_AT_VERSION_READ, FINISHED, GOALS_AGREED_RULE, HISTORICAL_TRIAGES, KEY, NO_PLANS_FOLDER,
    PAST_THE_FRAME, PLAN_TYPES, REQUEST, SETTLED_JUDGMENTS, STATES, STATUS_RULE, TRIAGE, UNFINISHED_CALL,
    UNFINISHED_NAME, agreed_before, apply_under, archive_brief, current_major, cut_short, field_blocks,
    find_brief, gate_problems, goal_type, header_text, held_back, impact_members, is_design, is_plans_folder,
    later_apply_replaced, locate_brief, log_type, named, of_current_major, opening_fields,
    optional_entry_fields, own_names, plan_type, read_design, read_designs, read_name, rename, report_fields,
    retired_type, status_unread, COLD_PARTS_KEPT, EVIDENCE_MARK, PLACES_RULE, QUOTED_RULE, REPORT_WORKFLOW,
    cleared_report, cold_lines, evidence_marks, fingerprint, fingerprinted, part_texts, report_hash,
    report_stamp, returned_report, unmatched_cold_parts, with_report_stamp, WORK_MODULES, WORK_RUN,
    check_constructs, checks_over, last_commit, work_changes, a_design, cause_key, frame_finding_places,
    frame_judgment_problems, goal_judgment_problems, holds_part, last_words, quoted_problems, report_counts,
    settled_findings, unresolved_places, versions_read, words_at, findings_of, legacy_places, load_report,
    log_entries, over_applied, owes_ending, frame_parts, level_three, level_two, part_span, section,
    AUDIT_KIND, Attempt, Bypass, SUB_SCOPE_FIELDS, audit_destination, read_plan, reference_problems,
    report_destinations, sub_scope_problems, STARTED_BY, UNRECORDED_ATTEMPT, VALIDATION_RUNNING, plan_parts,
    rename_reference, save_attempt, unrecorded_attempts, validation_folder, validation_turn,
    proposal_decisions, ONE_PLACE, PLACE_FIELDS, RECORD_PARTS, REVIEWER_PARTS, places_problems, read_report,
    report_places, question_links, receipt_paths, report_ending, settlement_block, ANCHORS, ASSESSED,
    AUTHORITIES, BLANK_LINES_RULE, BROKEN_RULES, BUILDER_PARTS, CARRIED, COMPARED_FRAME, COMPARED_GOALS,
    CONFIRMED_BY, CONSTRUCT, CONSTRUCT_CHOICE, COUNTED, COUNT_RULE, CUT_SHORT, DECIDED, DEPARTURE_REASON,
    DIAGNOSIS_ANSWERED, DIFFERENTIAL, EVERY_SELF_REVIEW, FIELDS_RULE, FINGERPRINT, FIXES_OF_THE_PLAN,
    FIX_APPROVED, FLAWS, FORM_RULE, FRAME_COMPARISON, FRAME_JUDGMENTS, GOAL_COMPARISON, GOAL_JUDGMENTS,
    HAND_BACK, INDICATORS, JUDGMENT, LANDS_ON, LEAD_IN_PLACE, MARKS, MISS_QUESTION, NONE_HELD, ORDERS,
    OWN_READING, OWN_SETTLING, PURPOSE_RE_EVALUATION, READ_VERSION, RECORDED_JUDGMENTS_RULE, REPORT_FORM,
    REPORT_HOME, REPORT_STAMPED, REPORT_TITLE, REQUIRED_BY, REVIEWER_ACCOUNT, REVIEWS, REVIEW_READING,
    SCRIPTS, SEARCHES_PART, SETTLEMENT_FIELDS, STAMPED_REPORT_RULE, STOPPED_AT, THE_STRUCTURE, TITLE_FIELDS,
    TRACED_CONSTRUCTS, UNDER_ITS_GOAL, UNFIXED, USER_EDIT, WORKED_CASE, as_given, as_record, beneath, cite,
    cited_places, covered, covers, place_key, place_list, place_of, rel_to, report_file, report_types,
    report_version, AUDIT_FINDINGS, JUDGED_FINDING, RUN_OBSERVATIONS, SCRIPT_FINDING, audit_finding_problems,
    form_problems, layout_problems, settled_problems, triage_read, triaged_report, APPLYING_COPY,
    AUDIT_CHOICE_HOME, AUDIT_KINDS, apply_begun, audit_choice, audit_choice_table, choice_options,
    declared_design_changes, design_changes, design_files, design_sub_scopes, key_problems, left_out,
    line_places, required_sub_scopes, settled_list, step_lines, require, at_place, beside_records,
    combined_impact, contributions, declined_places, names_of_text, own_at, research_view, with_admissions,
    ACTIVITY, APPLY_ACTIVITY, AUTHORIZED, BASIS, HISTORY, STEER_CITED, VALIDATIONS, activity_data,
    activity_progress, review_basis, review_evidence, review_stage, review_text, withdraws_reading,
    rows_as_written, COMMITTED_FILES, COMMITTED_FIXTURES, CURRENT_FILES, CURRENT_FIXTURES,
    LOGGED_SEARCH_FIELDS, MEANING, NAMES_NO_FILE, NAMES_NO_PLACE, NAMES_NO_WORD, SEARCH_SUB_SCOPES,
    SNAPSHOT_CODE, WORKING_FILES_TARGET, answer_inputs, asked_exact, check_answer, earlier_targets,
    exact_owed, logged_form, navigation, requested_window, rerun_targets, reviewer_keys, run_search,
    search_fact, search_form_problems, search_ground, search_place, search_target, serves_no_goal, unquoted,
    OBSERVATION_HOME, OBSERVATION_RULE, OPEN_TRIAGE, ROUTED, TRIAGES_HOME, canon_table, check_steers,
    hash_as_stamped, kebab, observation_problems, observation_records, observations_section, stamp, triages,
    validation, binding_type, check_goals, check_steps, draft_record_problems, name_history, names_of,
    objective_constructs, read_steps, resolve_report_name, step_drafts, typed, AUTHORING_HOME,
    BOUND_LEAVING_THE_APPLICATION, BOUND_OUTCOME, CARRIED_BY_SKILL, ENFORCING_COLUMNS, INSTRUCTIONS_NAME,
    JUNIT, JUNIT_FAILED, JUNIT_OUTCOME, JUNIT_RERUN, JUNIT_ROOTS, JUNIT_TIME, SCRIPT_CHECK_NAMED,
    SUITE_FILE_FIELDS, SWEEP_BOUND_HOME, TESTS_RULE, TEST_ACTIONS, TEST_ACTIONS_NAME, TEST_CANON_NAMED_RULE,
    TEST_CHECKS, TEST_DECLARES, TEST_FILE_PATTERN, TEST_FIXTURE_FORM_RULE, TEST_FIXTURE_READ_RULE,
    TEST_HELD_RULE, TEST_INDEX_RULE, TEST_NO_INSTRUCTIONS_RULE, TEST_REPORT_RULE, TEST_SCRIPTS_DIR,
    TEST_SHARED, TEST_WAYS, check_units, coverage_problems, covering_files, held_both_ways, held_by_script,
    junit_problems, read_test_report, script_check_records, script_test_suites, stated_actions,
    suite_covers_path, sweep_bound, sweep_includes, table_enforced, tests_folder_problems, TestDecisionError,
    atomic_result, collect_test_links, file_digest, lost_coverage, model_threads_env, previous_declaration,
    result_digest, result_history, run_pytest, run_size, runner_identity, selection_source, test_decision,
    test_policy, test_run_folder, write_results, text_at, UNITS_CARRIED_OUT, UNIT_HOME, logic_constructs,
    text_units, unit_file, unit_table_held, units_of, values_of, AGREED_VERSION, ANY_DESIGN_NAMES,
    APPLICATION_RESEARCH, AREAS, AREA_HOME, ASSESSED_AREAS, ASSESSMENT_HOME, BINDING_HOME, CARRIED_FORWARD,
    CASE_HOME, CAUSE, CHANGED_FOUNDATION, CHANGES, CODE_PLANS, DECLARED_HOME, DEPENDS_ON,
    DESIGN_REASSESSMENT, DESIGN_SCOPE, DRAFT_HOME, FIELDS, FINISHED_NAME, FIRST_VERSION, FORMER_OBSERVATIONS,
    FORMER_USER_WORDS, FRAME, FRAME_PART_TYPES, FRAME_RECORDS, FREED, GOALS_AGREED, GOAL_HOME, GONE_NAME,
    IMPACT, IMPACTS_HOME, LOG, LOG_HOME, MATERIAL, NOT_YET_DRAFTED, NOT_YET_STATED, OBJECTIVE_HOME,
    OBSERVATIONS, OLD_REASSESSMENT, OLD_STEER_TYPES, OPTIONAL, OUTCOMES, OUTCOME_HOME, OUT_OF_SCOPE_ITEM,
    OVER_APPLIED_HOME, PRINCIPLE_HOME, RETIRED, RETIRED_HOME, SEARCH_HOME, SECTIONS, SENT_BACK, STAMP,
    STEER_HOME, STEP_BACK, STEP_BACK_CAUSES, STEP_BACK_FIELDS, STEP_HOME, TIMESTAMP, UNSTAMPED,
    UNSTAMPED_SECTIONS, UNTIL_FINISHED, UNVERSIONED, VERSION, cause_fields, changes_parts, declaration,
    declared_type, design_version, entry_version, major_start, major_starts, material, parse_version, raised,
    read_cause, set_names, starts_major, steer_changes, steer_type, version_text, versions, COMPARISONS,
    named_places, what_paths, LOG_RULE, design_folder, with_version, local_skill, show_authoring_skills,
    REFACTOR_AND_REFINE_PATHS, is_applying, kept_changes, refactor_and_refine_lines,
    repo_root, show_cycle_line_changes, uncommitted_changes, UndeclaredScope, check_scope,
    check_stack, cross_file_citations, declared_scopes, design_scope_of, folder_file, is_working_file,
    resolve, scope_list, within_bound,
)
from search import around_and_up, citing_places, markdown_reach, script_reach, script_units, whole_section
from ._actions import (
    folder_files, left_unread, report_of, show_test_coverage, show_test_times, with_script_output,
)
from ._agreement_stands import agreement_stands
from ._applied_history import applied_history, check_issue_history, replay_apply, valid_cause_links
from ._archive import (
    CUTS_SHORT, DIAGNOSIS_FIELDS, DIAGNOSIS_HOME, DIAGNOSIS_RULE, FLAW_KEY, approval_stamp, archive_design,
    diagnosis_file, diagnosis_problems, fact_values, flaw_set, read_diagnosis, show_flaw_set,
    show_index_rows, show_phase, show_validation,
)
from ._assessments import linked_research, save_routes
from ._audit_assignments import prepare_audit_assignment, publish_audit_results
from ._audit_tests import audit_tests
from ._briefs import research_brief, research_state, show_research
from ._canon_tables import (
    DRAFT_RULE, FixtureCitationTableError, annotation_findings, decision_migration, draft_targets,
    fixture_citation_policy, fixture_examples, heading_findings, prior_decisions, review_collections,
    specimen_blocks, unnecessary_draft, valid_fixture_records,
)
from ._causes import COVERING_KINDS, cause_problems, citer_gaps, union_coverage_problems
from ._check_audits import audit_credit, audit_report_gaps, audit_run_gaps, check_audits, kept_answers
from ._check_citations import check_citations, draft_readings
from ._check_form import check_form
from ._check_frame_records import check_frame_records
from ._check_tests import check_tests
from ._check_work import check_work
from ._cold_parts_problems import cold_parts_problems, hand_back_part, report_stamp_files
from ._commands import FLAGS, main
from ._decisions import show_decision_evidence
from ._prospective import show_proposed_reach
from ._revisions import show_revision, write_revision
from ._report_inputs import show_report_inputs
from ._comparisons import (
    ResearchWork, check_research_return, checked_work, fold_supported, has_research_inputs,
    linked_reports, research_context, research_history, research_work,
)
from ._coverage import admitted_research, draft_admissions, move_research, verdict_lineage, write_assessed_areas
from ._current_support import (
    answer_detail, approval_routes, carries_search, combine_answer, current_support, discovery_routes,
    earlier_research, report_set,
)
from ._dependencies import (
    save_question_baseline, save_question_comparison, check_question_slice,
    STATUS_ENTERED, check_design_names, check_open_question_report, check_workstack, free_design, plans_folder, question_keys,
    show_part_references, show_design, show_open_questions, show_workstack, with_status,
)
from ._entries import (
    check_log, check_retired, definitions_in, entry_fields, entry_problems, goals_problems, header_problems,
    reliance_problems, sections_owed, steer_table_problems,
)
from ._fold_verdicts import fold_verdicts
from ._frame_change_activity import frame_change_activity
from ._goals_searched_problems import goals_searched_problems
from ._history import ReadingDue, ResearchAnswer, ResearchHistory, replay_research
from ._history_fields import history_fields, launch_proof
from ._inventory import (
    applied_answers, autopilot_call, diagnoses_due, diagnosis_gaps, frame_links, inventory_queue,
    inventory_steps, linked_causes, missing_step_answers, offer_allowed, original_agreement_matches,
    reassessment_fields,
)
from ._issues import (
    accepted_source, is_apply_choice, issue_index, issues_after_pass, issues_at_apply, issues_due,
    reload_failure, report_digests, retained_sources, step_back_answer,
)
from ._launches import activity_problems
from ._lineage import lineage_problems
from ._log import keep_earlier, log_entry
from ._migrations import draft_problems
from ._questions import (
    activity_fields, check_cited_headings, check_design_form, check_scope_of_steps, design_problems,
    item_citation_problems, launch_stage, standing_sent_back,
)
from ._refresh_links import refresh_links
from ._report_research import (
    anchor_problems, carried_reports, follows_a_rounds_change, named_reports, phase_record, phase_start,
    reads_assessed_problems, rounds_since_the_last_reading, search_matches, search_problems,
)
from ._required_checks import builder_check_problems, required_checks
from ._research_inputs import (
    changes_in_inputs, only_route_changed, prior_scope, research_design_text, research_entry,
    research_findings, research_inputs, research_request, research_requests, search_facts_hold,
)
from ._review_basis import (
    READINGS, already_reported, dependency_named, earlier_entry, linked_activities, plan_digest,
    proves_what_stands, reached_the_commit, reading_before, review_digest, run_limit, step_back_due,
)
from ._review_launches import (
    Launches, corroborates_agreement, lapse_undecided, proposal_with_prior_sources, readiness,
)
from ._restore_files import restore_files
from ._scope_holding_sub_scopes_alone import not_stated, scope_holding_sub_scopes_alone
from ._settlement import (
    counted_reports, cover_problems, delivery_problems, earlier_report_problems, entry_report_problems,
    miss_read_problems, report_context, settling_read_problems, steer_cut, tactical_fix_problems,
    written_before,
)
from ._show_audit_choice import show_audit_choice
from ._show_replacements import (
    check_handed_back, handed_back_problems, self_review_output, show_replacements,
)
from ._stamp_problems import (
    finding_texts, proving_fixes, stamp_problems, unsuccessful_passes, write_report_stamp,
)
from ._stamp_design import stamp_design
from ._stamped_digests import (
    COMMIT_RULE, ORDER_RULE, STAMPED_UNITS, TEST_RUN_RULE, applied_self_reviews, earlier_run_gaps, is_pass,
    stamped_digests, stamped_units_of, touched_units,
)
from ._stamps import stamp_settled_report
from ._stand_step import stand_step, stood_steps
from ._take_up_report import check_settled_report, take_up_report
from ._tests_run import tests_run
from ._traces import applied_reading_problems, changed_since_stamp, check_self_review, prepare_assignment
from ._triaged_run import audit_carried_problems, triaged_run
from ._validation import (
    check_activities, check_design, reconcile_attempt, recover_attempts, rename_part, run_validation,
)
from ._verification import (
    JUDGMENT_KEY, RoundJudgments, TRACE_HEADER, constructs_in, current_trace_requirements,
    earlier_trace_requirements, judgment_key_problems, own_reads, path_name, recorded_judgments,
    recorded_trace_requirements, round_judgments, trace_output, trace_problems, traced_constructs,
)
from ._with_entry import (
    AUTOPILOT_DISABLED, AUTOPILOT_ENABLED, AUTOPILOT_RULE, AUTOPILOT_USER_ANSWER, autopilot_enabled,
    autopilot_problems, next_count, with_entry, write_design,
)


def __getattr__(name):
    """Read state that the owner replaces during a run."""
    if name == "PLANS":
        import design_evidence as _owner
        return _owner.PLANS
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
