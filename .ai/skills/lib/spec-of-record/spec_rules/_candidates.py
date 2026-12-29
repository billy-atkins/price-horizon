"""Candidates for spec checks."""

import project_scope
import record_checks
import source_text
from . import _coverage as checks_coverage
from . import _declarations as checks_declarations
from . import _diagrams as checks_diagrams
from . import _skill_form as checks_skill_form
import re
import reading


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def skill_findings(scope):
    """Each registered skill's form: its skill file's front matter, its Workflow section, and its entry-point script."""
    root = scope.root
    limits, found = checks_skill_form.front_matter_limits()
    for n in project_scope.registry(root)[0]:
        d = root / ".ai/skills" / n
        rel = f".ai/skills/{n}/SKILL.md"
        if not (d / "SKILL.md").exists():
            continue  # registry_findings reports it
        fm = re.match(r'^---\n(.*?)\n---', source_text.read((d / "SKILL.md")).replace("\r\n", "\n"), re.S)
        meta = dict(re.findall(r'^(\w+):\s*(.*)$', fm.group(1), re.M)) if fm else {}
        if not fm:
            found.append((record_checks.AUTHORING, rel, 1, "SKILL.md does not open with YAML front matter"))
        if meta.get("name", "").strip() != n or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)+', n):
            found.append((record_checks.AUTHORING, rel, 1, f"front matter name is not the kebab-case directory name {n}"))
        if not meta.get("description", "").strip():
            found.append((record_checks.AUTHORING, rel, 1, "front matter has no description"))
        for field, limit in limits.items():
            if len(meta.get(field, "").strip()) > limit:
                found.append((record_checks.AUTHORING, rel, 1, f"front matter {field} is longer than {limit} characters"))
        if source_text.section_at_level(source_text.strip_fences(source_text.read((d / "SKILL.md"))), "Workflow") is None:
            found.append((record_checks.AUTHORING, rel, 0, "SKILL.md has no ## Workflow section"))
        if (d / "scripts").is_dir() and not (d / "scripts" / (n + ".py")).exists():
            found.append((record_checks.AUTHORING, f".ai/skills/{n}/scripts", 0, f"no entry-point script named {n}.py"))
    return found


def script_lines(path):
    """-> [(line_no, text)] of a script's comments, each on a line of its own, and docstrings, where its prose is."""
    import code_checks
    text = source_text.read(path)
    docstrings = code_checks.docstring_lines(text) if path.suffix == ".py" else ()
    return [(n, line) for n, line in enumerate(text.split("\n"), 1) if n in docstrings or line.strip().startswith("#")]

# other text pointed at by direction rather than referred to. A word placing something in a hierarchy or a layout, one
# level below a heading, is none of this, so these are places to read, never findings.
DIRECTION = re.compile(
    r"\b(?:the|each|every|this|these|those|its|in|as|per|by|defined|described|stated|shown|given|listed)\s+"
    r"(?:[\w-]+\s+){0,4}?(?:above|below)\b(?!\s+(?:the|an|its|their|every|one|that|which|them)\b)"
    r"|\b(?:already\s+)?(?:named|described|stated|given|listed|defined|shown|mentioned|drawn)\s+(?:above|below|next|earlier)\b"
    r"|\bfollows?\s+the\s+(?:table|list|tree|steps?)\b"
    r"|\bsteps?\s+[\d.]+(?:\s*(?:,|and|to)\s*[\d.]+)*\s+(?:above|below)\b"
    r"|\b(?:what|that|which|as)\s+(?:follows?|precedes?)\b(?!\s+(?:from|for)\b)|\bsee\s+(?:above|below)\b"
    r"|\b(?:the\s+following|these\s+[\w-]+(?:\s+[\w-]+)?)\s*:"
    r"|\b(?:earlier|later)\s+in\s+this\s+(?:file|section|skill|document)\b"
    r"|\bas\s+(?:described|stated|noted|shown|given|defined)\s+(?:earlier|previously)\b|\b(?:foregoing|aforementioned)\b"
    r"|`\s+(?:above|below)\b|\((?:above|below)\)"
    r"|\b(?:next|previous|preceding|following|later|earlier)\s+(?:[\w-]+\s+)?(?:step|section|table|paragraph|list|heading|row|audit|algorithm|tree|lifecycle|constraint|dag|machine|form)s?\b",
    re.I)


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
def _span_fits(match):
    """Only backticks in selected key values can widen a Spec of Record address's delimiter."""
    held = match.group(1)
    delimiter = len(match.group(0)) - len(match.group(0).lstrip("`"))
    if "`" not in held:
        return delimiter == 1
    citation = reading.parse_citation(held)
    if not citation or not citation.part:
        return False
    names = [citation.file, *citation.lineage, *(key for keys, _ in citation.part for key in keys)]
    if any("`" in name for name in names):
        return False
    runs = [len(run) for _, value in citation.part for run in re.findall(r"`+", value)]
    return bool(runs) and delimiter == max(runs) + 1


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File § Script Checks [Name: added-section-stands]
def added_section_findings(scope):
    """The project's root instructions, in a project holding the specs' entry point, hold the section Spec of Record adds."""
    text = scope.text_of.get(source_text.ROOT_INSTRUCTIONS)
    if text is None or not (scope.root / record_checks.SPECS_AGENTS).is_file() or source_text.lines_reached(source_text.ROOT_INSTRUCTIONS, text):
        return []
    return [(ADDED_SECTION_STANDS, source_text.ROOT_INSTRUCTIONS, 1, 'no section titled "%s", which Spec of Record adds to '
             "name %s as its entry point" % (source_text.ADDED_SECTION, record_checks.SPECS_AGENTS))]
ADDED_SECTION_STANDS = "scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File § Script Checks [Name: added-section-stands]"
SCOPE_CHECKS = (record_checks.blank_line_table_findings, record_checks.construct_findings, record_checks.index_findings, checks_coverage.canon_spec_findings,
                checks_coverage.canon_named_findings, checks_skill_form.script_check_carried_out_findings, checks_skill_form.form_template_findings, checks_diagrams.mapping_rule_findings,
                checks_declarations.example_pointer_findings, checks_declarations.example_citation_findings, checks_skill_form.registry_findings, checks_skill_form.scope_findings, checks_skill_form.scope_tree_findings, skill_findings,
                record_checks.voice_table_findings, record_checks.citation_link_findings, checks_coverage.glossary_findings,
                checks_coverage.abbreviation_findings, record_checks.coverage_findings, record_checks.ignored_findings)
