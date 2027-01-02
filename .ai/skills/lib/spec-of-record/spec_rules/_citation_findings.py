"""Citation findings for spec checks."""

import record_checks
import constructs
import record_types
from . import _diagrams as checks_diagrams
from . import _scope as checks_scope
import posixpath
import reading


def _citations(text, path):
    """Yield each reference to a section with its opening line, resolved file, heading and selector."""
    if not reading.marked(text):
        return
    for first, block in checks_scope._inline_blocks(text, include_indented=True):
        for match in record_checks.CITATION.finditer(block):
            citation = reading.parse_citation(match.group(1))
            offset = block.count("\n", 0, match.start())
            yield (first + offset, citation.written, citation.file or path, citation.path, citation.selector,
                   block.split("\n")[offset])


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def citation_findings(path, text, scope):
    """Every reference to a section resolves to that heading path in a file that exists, by a path from the project's
    root, and targets no index; and every record reference resolves to the record it names."""
    found = []
    for i, cite, cited, target, sel, _ in _citations(text, path):
        if cited not in scope.known:
            relative = posixpath.normpath(posixpath.join(posixpath.dirname(path), cited))
            found.append((record_checks.WRITING_A_REFERENCE, path, i, f"not a project-root path: {cited}" if relative in scope.known
                          else f"refers to a file that does not exist: {cited}"))
            continue
        if target not in scope.lineage[cited]:
            found.append((record_checks.WRITING_A_REFERENCE, path, i, f"no such heading path in {cited}: § {target}"))
        elif sel is not None:
            record_types.record_citation(sel, cited, target, scope.text_of, path, i, found)
        if cited.endswith("index.md"):
            found.append((record_checks.WRITING_A_REFERENCE, path, i, "refers to an index.md, which is never a reference's target"))
    return record_checks.found(path, found)


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
def direction_findings(path, text, scope):
    """A reference, to a section or to a whole file, never points down a layer or crosses between the application and
    the methodology but where the layers allow it, a Construct field, a nested construct's among them, citing its
    construct's definition from any layer."""
    found, layer = [], checks_diagrams.layer_of(path)
    # naming a whole file of another layer is the same dependency as naming a section of it; only a file the scope
    # holds is read so, never the mention of a folder
    for cited in reading.citations(text):
        if not cited.lineage and cited.stands_in != reading.FENCED and cited.file in scope.known:
            checks_diagrams.direction(layer, cited.file, path, cited.line, found, section=False)
    for i, _, cited, target, _, line in _citations(text, path):
        if cited in scope.known and not (line.lstrip().startswith("**Construct:** ") and cited == constructs.HOME and target.startswith("Constructs § ")):
            checks_diagrams.direction(layer, cited, path, i, found)
    return record_checks.found(path, found)


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
def skill_citation_findings(path, text, scope):
    """A reference to a section of a skill's file comes only from a file of the same skill."""
    own = path.split("/")[2] if path.startswith(".ai/skills/") else None
    return [(record_checks.AUTHORING, i, f"refers to another skill's file: {cited}") for i, _, cited, _, _, _ in _citations(text, path)
            if cited in scope.known and cited.startswith(".ai/skills/") and cited.split("/")[2] != own]


def diagram_form_findings(path, text, scope):
    """Each diagram of the specifications in its form, its sources referring to it back."""
    found = []
    if path.startswith("specs/"):
        checks_diagrams.diagram_findings(path, text, scope.text_of, scope.known, scope.lineage, found)
    return record_checks.found(path, found)
