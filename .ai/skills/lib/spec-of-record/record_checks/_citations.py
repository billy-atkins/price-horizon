"""Citations for spec checks."""

import project_files

import modeling
import project_scope
import source_text
from . import _records as checks_records
from . import _typography as checks_typography
import citation_links
import layout
import re
import reading


# The checks reading across files: each takes a file's path and its text with the scope it resolves against, and
# gives [(rule, line, message)].

def blank_line_findings(path, text, scope):
    """Every blank line stands where the canon's Decision Table of blank lines gives one, and nowhere else."""
    return layout.findings(text, scope.blank_lines)


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form
def names_a_place(citation):
    """-> whether a code span read as a Spec of Record address is one by its own form: it names a section, a Markdown file or a
    folder. Any other text holding a slash, as `read/write`, may be a Spec of Record address of a file or none."""
    return bool(citation.lineage) or citation.written.endswith((".md", "/"))


def _found(path, found):
    """-> the findings a check gathered as (rule, path, line, message), the file's own, without their path."""
    return [(rule, line, message) for rule, at, line, message in found if at == path]


def technical_list(text):
    """-> [(line, entry)] of each entry of the technical-specs list a file's front matter holds, whatever it names."""
    out, inside = [], False
    for ln in reading.lines(text):
        if ln.kind != reading.FRONT_MATTER:
            break
        entry = re.fullmatch(r"\s*-\s+(\S.*?)\s*", ln.text)
        if entry and inside:
            out.append((ln.number, entry.group(1)))
        elif ln.text.strip():
            inside = ln.text.strip() == "technical-specs:"
    return out


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def technical_specs_findings(path, text, scope):
    """A technical-specs list in a file's front matter stands only in a product spec, names only technical files that
    exist, and is sorted in plain character order."""
    paths, found = [p for _, p in technical_list(text)], []
    if paths and not path.startswith(checks_records.LAYER["product"]):
        found.append((checks_records.TECHNICAL_FILES, 0, "technical-specs appears outside a product spec"))
    found += [(checks_records.TECHNICAL_FILES, 0, f"technical-specs names a non-technical file: {p}") for p in paths if not p.startswith(checks_records.LAYER["technical"])]
    if paths and paths != sorted(paths):
        found.append((checks_records.TECHNICAL_FILES, 0, "technical-specs is not sorted in plain character order"))
    found += [(checks_records.TECHNICAL_FILES, 0, f"technical-specs names a missing file: {p}") for p in paths if p not in scope.known]
    return found


def environments_findings(path, text, scope):
    """The environments document's environments, each opening with its Kind, one of them local, and its tables of
    tools and of tasks."""
    found = []
    if path.startswith("specs/"):
        checks_records.environment_findings(path, text, found, scope.text_of)
    return _found(path, found)


def record_form_findings(path, text, scope):
    """Each record section of a file read for records, against the type the scope declares for it."""
    found = []
    if modeling.read_for_records(path):
        checks_records.record_findings(path, text, found)
    return _found(path, found)


def field_place_findings(path, text, scope):
    """Each field of a file read for records carries a key a form declares, where that form places it, by the types
    the scope declares."""
    found = []
    if modeling.read_for_records(path):
        checks_typography.field_findings(path, text, found)
    return _found(path, found)


def table_findings(path, text, scope):
    """Each Basic Table's headers, its fields, its Reference Key and its rows, and the Table Names of a section's
    tables, by the constructs' keys the scope declares."""
    found = []
    checks_typography.header_findings(path, text, found)
    checks_typography.basic_findings(path, text, found, scope.standards)
    return _found(path, found)


# The checks of the whole scope: each takes the scope and gives [(rule, path, line, message)].

def blank_line_table_findings(scope):
    """The canon's Decision Table of blank lines, read as the blank-line check reads it, where the scope holds its
    file: the module's copy of the table's names held against that file."""
    return layout.rules(scope.text_of[layout.HOME])[1] if layout.HOME in scope.known else []


def construct_findings(scope):
    """The construct checks' findings, handed on whole: the checks run as the scope is read, each construct's structure,
    file by file, and the checks reading across files, each a unit of the construct checks' code carrying its own
    annotation, so this unit carries out no check and cites nothing."""
    return list(scope.construct_found)


# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def index_findings(scope):
    """Every directory of the specifications has an index, naming each file and directory beside it and nothing
    that is not there."""
    root, found = scope.root, []
    for d in sorted({root / "specs"} | {p for p in (root / "specs").rglob("*") if p.is_dir()}):
        rel_d = d.relative_to(root).as_posix()
        idx = d / "index.md"
        if not idx.is_file():
            found.append((checks_records.WHERE_A_FILE_GOES, rel_d, 0, "directory has no index.md"))
            continue
        named, problems = project_files.index_entries(source_text.read(idx))
        found += [(checks_records.WHERE_A_FILE_GOES, rel_d + "/index.md", 0, problem) for problem in problems]
        present = {c.name + ("/" if c.is_dir() else "") for c in d.iterdir() if c.name != "index.md"}
        found += [(checks_records.WHERE_A_FILE_GOES, rel_d + "/index.md", 0, f"no row names {n}") for n in sorted(present - named)]
        found += [(checks_records.WHERE_A_FILE_GOES, rel_d + "/index.md", 0, f"a row names {n}, which is not here") for n in sorted(named - present)]
    return found


def citation_link_findings(scope):
    """Every reference where the canon has one written as a link is a link reaching what it resolves to, and none
    is one where the canon has none."""
    return [(checks_records.LINK_RULE, path, line, problem) for path, line, problem in citation_links.problems(scope)]


# @canon-spec: specs/methodology/diagrams.md § Diagrams
def image_findings(path, text):
    """No spec embeds an image: a diagram is checked in as source."""
    if not path.startswith("specs/"):
        return []
    return [(checks_records.DIAGRAMS_RULE, n, "embeds an image rather than a diagram's source")
            for n, line in enumerate(source_text.strip_fences(text).split("\n"), 1) if checks_records.IMAGE.search(modeling.CODE_SPAN.sub("", line))]


def in_place(root, path):
    """-> the path, within the scope a check reads, of a file holding a table of the project's data."""
    return root / path


def first_table(text, title, column=None, level=2):
    """-> (header cells, rows of cells) of the table in the section at the given level titled `title` that
    record_types.table_holding finds by `column`, its key's columns first; or None."""
    body = source_text.section_at_level(text, title, level)
    return None if body is None else modeling.table_holding(body, column)


def workflow_citations(root):
    """-> {(path, section)} each registered skill's steps cite, under ## Workflow in the skill's own file
    and in each of its references, from the first step on: a Workflow's opening paragraph is
    not a step; with what each shared step they reach cites."""
    cited = set()
    for n in project_scope.registry(root)[0]:
        d = root / ".ai/skills" / n
        for f in [d / "SKILL.md"] + sorted((d / "references").glob("*.md")):
            body = source_text.section_at_level(source_text.strip_fences(source_text.read(f)), "Workflow") if f.exists() else None
            first = re.search(r'^(?:### |\*\*)', body or "", re.M)
            for m in checks_records.CITATION.finditer(body[first.start():] if first else ""):
                citation = reading.parse_citation(m.group(1))
                if citation and citation.lineage:
                    target = citation.path + (f" [{citation.selector}]" if citation.selector else "")
                    cited.add((citation.file, target))
    return cited | shared_step_citations(root, {target for path, target in cited if path == SHARED_STEPS})

# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills
SHARED_STEPS = "specs/methodology/design-workflow/builders-steps.md"


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def shared_step_citations(root, due):
    """-> {(path, section)} the shared steps due cite, and those of each shared step they refer to in turn. A section's
    own text alone is its step, so citing the whole home takes none of the steps under it."""
    home = root / SHARED_STEPS
    text = source_text.strip_fences(source_text.read(home)) if home.exists() else ""
    lines, steps, cited, due = text.split("\n"), source_text.sections(text), set(), set(due)
    while due:
        first, end = steps.pop(due.pop(), (0, 0))
        found = {source_text.resolve(m.group(1), SHARED_STEPS) for m in checks_records.CITATION.finditer("\n".join(lines[first:end]))}
        cited |= {(path, target) for path, target in found if target}
        due |= {target for path, target in found if path == SHARED_STEPS}
    return cited
