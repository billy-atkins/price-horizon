"""Check for spec checks."""

import project_scope
import record_checks
import spec_rules


def candidate_groups(root, subjects=None):
    import search
    return search.candidate_groups(root) if subjects is None else search.candidate_groups(root, subjects)
ONE_FILE_CHECKS = (spec_rules.block_field_findings, spec_rules.literal_text_findings, spec_rules.bold_span_findings, spec_rules.italic_opening_findings,
                   spec_rules.numbered_findings, spec_rules.working_file_named_findings, spec_rules.loose_section_findings, spec_rules.heading_findings,
                   spec_rules.scenario_findings, spec_rules.mermaid_flowchart_findings, spec_rules.diagram_source_findings, record_checks.image_findings)
ACROSS_FILES_CHECKS = (record_checks.blank_line_findings, spec_rules.formatting_findings, spec_rules.citation_findings, spec_rules.direction_findings, spec_rules.skill_citation_findings,
                       record_checks.technical_specs_findings, spec_rules.diagram_form_findings, record_checks.environments_findings, record_checks.record_form_findings,
                       record_checks.field_place_findings, record_checks.table_findings, record_checks.mapping_table_findings)


def check(root, warned=None, *, check_ignore=True):
    """The audit's run over the scope -> [(rule, path, line, message)]: the scope read once from the root, or the
    scope given, each file handed to each check of one file and each check reading across files, and the scope
    handed to each whole-scope check except ignore rules when the caller checks those separately.
    A warning, what the specs record as a gap of the system, is appended to
    `warned` where a list is given, and is never a finding. Of the project's root instructions, only what stands in
    the part Spec of Record adds is reported, and the lack of that part."""
    scope = root if isinstance(root, spec_rules.Scope) else spec_rules.Scope.read_from(root)
    if warned is not None:
        warned += project_scope.reached(scope.root, scope.warned, 1)
    found = []
    for path, text in scope.text_of.items():
        for unit in ONE_FILE_CHECKS:
            found += [(rule, path, line, message) for rule, line, message in unit(path, text)]
        for unit in ACROSS_FILES_CHECKS:
            found += [(rule, path, line, message) for rule, line, message in unit(path, text, scope)]
    for unit in spec_rules.SCOPE_CHECKS:
        if check_ignore or unit is not record_checks.ignored_findings:
            found += unit(scope)
    return project_scope.reached(scope.root, found, 1) + spec_rules.added_section_findings(scope)
