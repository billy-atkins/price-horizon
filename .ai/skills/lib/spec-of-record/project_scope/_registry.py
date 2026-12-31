"""Registry for spec text."""

import modeling
import source_text
import library_inputs
import re

REGISTRY = "specs/methodology/skills/registered-skills.md"
REGISTRY_RULE = "skills/registered-skills.md § Registered Skills"
REGISTRATIONS = "Registered Skills § Skill Registrations"


def section_records(text, lineage):
    """-> [({field: value}, 1-based line)] of the records a record section of a file's text holds, in their order, or
    None where the text holds no section of that lineage."""
    if lineage not in source_text.sections(text):
        return None
    records, _ = modeling.parse_records(text, lineage)
    return [({k: v for k, v, _ in rec}, rec[0][2] + 1) for rec in records]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
def registry(root):
    """-> (skill names, problems): the skills the skills registry registers, read from its registrations.

    A missing registry, one registering no skill, or a registration not naming one is a problem, so a broken registry
    is reported rather than read as an empty scope. A commit made before the registry held records is read by the
    table it held.
    """
    p = root / REGISTRY
    if not p.exists():
        return [], [(source_text.SCOPE_HOME, REGISTRY, 0, "the skills registry is missing, so the scope cannot be read")]
    text, names, problems = source_text.read(p), [], []
    registered = section_records(text, REGISTRATIONS)
    if registered is None and type(root) is source_text.CommitTree:
        names = re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", source_text.section_at_level(text, "Registered Skills") or "", re.M)
    for values, line in registered or []:
        name = values.get("Skill", "")
        if isinstance(name, str) and re.fullmatch(r"[a-z0-9-]+", name):
            names.append(name)
        else:
            problems.append((REGISTRY_RULE, REGISTRY, line, "a skill registration does not name a skill"))
    if not names:
        problems.append((source_text.SCOPE_HOME, REGISTRY, 0, "the skills registry names no skill, so the scope cannot be read"))
    return names, problems


def declared_library(text):
    """A flat library belongs to the skills only when this revision says so."""
    records = section_records(text, source_text.SCOPES_SECTION)
    if records is None:
        # Earlier releases named the same scope in a table under the parent heading.
        tables = modeling.basic_tables(text).get(source_text.SCOPES_TITLE, ())
        items = (cells[3] for table in tables if table["header"] == ["Scope", "Parent", "Holds", "Named By"]
                 for _, cells in table["rows"] if len(cells) == 4 and cells[0] == f"`{source_text.SKILLS}`")
    else:
        items = (record.get("Named By", "") for record, _ in records if record.get("Name") == source_text.SKILLS)
    paths = {path for item in items for path in re.findall(r"`([^`]+)`", item)}
    return next((p for p in (library_inputs.SHARED_CODE, library_inputs.LEGACY_CODE) if p in paths), None)


def library_at(root):
    """Read ownership from the revision itself, never from a host module's name."""
    if (root / library_inputs.SHARED_CODE.rstrip("/")).is_dir():
        return library_inputs.SHARED_CODE
    home = root / source_text.SCOPE_TREE_HOME
    return declared_library(source_text.read(home)) if home.is_file() else None


def skill_library(root):
    """Return the skills-relative library directory owned by this checkout or historical revision."""
    if isinstance(root, source_text.CommitTree) and root.repo is not None:
        prefix = library_at(root)
    else:
        prefix = library_inputs.SHARED_CODE
    if prefix and (root / prefix.rstrip("/")).is_dir():
        return prefix.removeprefix(".ai/skills/").rstrip("/")


def skill_dirs(root):
    """Registered skills and their shared library, when present."""
    directory = skill_library(root)
    return registry(root)[0] + ([directory] if directory else [])
