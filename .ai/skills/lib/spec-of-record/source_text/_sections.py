"""Sections for spec text."""

from pathlib import Path
from . import _trees as spec_trees
import reading
import reference_text


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link
def read(path):
    """-> a file's text with each reference's link stripped, so every check reads the reference as written."""
    path = path if isinstance(path, spec_trees.CommitTree) else Path(path)
    return reference_text.strip(path.read_text(encoding="utf-8"))
HEADING = reading.SECTION_HEADING  # a heading naming a section, the one reading's
RECORD_SELECTOR = reading.KEYED  # a Spec of Record address's keyed part, the one reading's


def strip_fences(text):
    """-> the text with each line of a fenced block blank, its fences among them, so a check reads no example as live
    content and each other line keeps its number. An indented code block's lines stand."""
    return reading.live(text, blank="")


def headings(text):
    """-> [(level, title)] of the headings naming sections, the file's title among them, from live content only."""
    return [(h.level, h.title) for h in reading.headings(text)]


def section_at_level(text, title, level=2):
    """Read the named heading at its required level, including its subsections."""
    lines = text.split("\n")
    headings = [h for h in reading.headings(text) if h.level <= level]
    for index, heading in enumerate(headings):
        if heading.level == level and heading.title == title:
            end = headings[index + 1].line - 1 if index + 1 < len(headings) else len(lines)
            return "\n" + "\n".join(lines[heading.line:end]) + ("\n" if end < len(lines) else "")
    return None


def sections(text):
    """-> {lineage: (heading_line, end_line)}, 0-based, over raw lines.

    A section's own text is the lines after its heading up to the next heading at any
    level. A fenced block's lines hold no heading, and are kept in the numbering,
    since a diagram's fence is part of the section it sits in. Of two headings sharing
    a lineage, the lineage names the first.
    """
    return {reading.MARK.join(lineage): (h.line - 1, h.ends - 1) for lineage, h in reading.sections(text).items()}


def parse_citation(cite, host):
    """A Spec of Record address's (file, lineage, selector), as the one reading reads its form; a same-file form resolves to its
    host, and the selector is the text of a record or part address's `[...]`, or None. Text that is no Spec of Record address
    names itself as a file."""
    c = reading.parse_citation(cite)
    if c is None:
        return cite.strip(), "", None
    return c.file or host, c.path, c.selector


def resolve(cite, host):
    """A Spec of Record address's (file, lineage); a same-file form resolves to its host. A record
    address's `[...]` selector is dropped: this names the record section holding it."""
    path, target, _ = parse_citation(cite, host)
    return path, target


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def lineages(text):
    """-> {the path of a section below the file's title, its headings joined by the section sign}, one to each
    section."""
    return {reading.MARK.join(lineage) for lineage in reading.sections(text)}

# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# the home of the tree of scopes: scope_tree reads its Scopes records and the table placing a file that serves several
# sub-scopes, so a scope's paths are read from there
SCOPE_HOME = "scope/what-spec-of-record-governs.md § What Spec of Record Governs"
SCOPE_TREE_HOME = "specs/methodology/scope/what-spec-of-record-governs.md"
SCOPES_TITLE = "What Spec of Record Governs"
SCOPES_SECTION = SCOPES_TITLE + " § Scopes"

# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# the script's copy of the tree's scopes, each with its parent, in the records' order, held to the Scopes records by the
# audit's check so a difference is reported for the user to review; the names the scripts take a scope by
SCOPES = (("spec-of-record", None), ("specs", "spec-of-record"), ("canon-specs", "specs"), ("core-canon", "canon-specs"),
          ("skills", "canon-specs"), ("application-specs", "specs"), ("code", "spec-of-record"),
          ("documentation", "spec-of-record"), ("working-files", "spec-of-record"), ("other", "spec-of-record"))
SPEC_OF_RECORD, SPECS, CANON_SPECS, APPLICATION_SPECS = "spec-of-record", "specs", "canon-specs", "application-specs"
CORE_CANON, SKILLS = "core-canon", "skills"
CODE, DOCUMENTATION, WORKING_FILES, OTHER = "code", "documentation", "working-files", "other"

# @canon-spec: specs/methodology/checks.md § Check
# the value a reader names the fixture files by, which no scope's name takes in
FIXTURE_FILES = "fixture-files"

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
READING_CHECKS = "specs/methodology/semantic-check-methods/specification-reading-checks.md"

# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
CODE_READING_CHECKS = "specs/methodology/code-reading-checks.md"

# Each skill is responsible only for its own methodology table.
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
OWNED_CHECK_TABLES = {
    "audit-specs": ("specs/methodology/audit-script-checks.md", "Audit Script Checks"),
    "audit-spec-implementation": (CODE_READING_CHECKS, "Code Reading Checks"),
}
