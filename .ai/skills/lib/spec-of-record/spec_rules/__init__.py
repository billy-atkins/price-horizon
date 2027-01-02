"""Specification checks and candidate findings."""

from ._candidates import (
    ADDED_SECTION_STANDS, DIRECTION, SCOPE_CHECKS, added_section_findings, script_lines, skill_findings,
)
from ._citation_findings import (
    citation_findings, diagram_form_findings, direction_findings, skill_citation_findings,
    _citations as citations,
)
from ._coverage import (
    CANON_NAMED, CANON_SPEC, CANON_SPEC_FORM, CANON_SPEC_TAG, CITING_FROM_CODE, FORM_TEMPLATE_RULE,
    PLACEHOLDER, placeholder_cites, SCRIPT_CHECK_CARRIED_OUT, TEMPLATE_FIELD, TEMPLATE_HEADING,
    abbreviation_findings, canon_named_findings, canon_spec_annotations, canon_spec_findings,
    glossary_findings,
)
from ._declarations import (
    EXAMPLE_OPENING, EXAMPLE_REFERENCE, example_citation_findings, example_openings,
    example_pointer_findings,
)
from ._diagrams import diagram_findings, direction, layer_of, mapping_rule_findings
from ._scope import (
    Scope, block_field_findings, bold_span_findings, formatting_findings, diagram_source_findings, heading_findings,
    italic_opening_findings, literal_text_findings, loose_section_findings, mermaid_flowchart_findings,
    numbered_findings, scenario_findings, working_file_named_findings,
)
from ._skill_form import (
    AUTHORING_HOME, AUTHORING_SECTION, form_template_findings, front_matter_limits, registry_findings,
    scope_findings, scope_tree_findings, script_check_carried_out_findings,
)
