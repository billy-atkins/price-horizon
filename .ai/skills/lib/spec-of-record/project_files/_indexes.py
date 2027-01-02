"""Read the structure of navigation indexes."""

from . import _fixtures as spec_fixtures
import re
import source_text


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def navigation_index(path):
    """Identify a directory or fixture index by its project-relative path."""
    return (path.startswith("specs/") and path.endswith("/index.md")) or path == source_text.FIXTURES + "/" + spec_fixtures.FIXTURES_INDEX


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]
# @canon-spec: specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def index_entries(text):
    """Return the listed names and structural problems, without interpreting the descriptions."""
    import modeling
    tables = [table for group in modeling.basic_tables(text).values() for table in group]
    names, problems = set(), []
    if len(tables) != 1 or tables[0]["header"] != ["File", "Description"]:
        problems.append("expected one index table with File and Description columns")
    for table in tables:
        for line, cells in table["rows"]:
            name = re.fullmatch(r"`([^`]+)`", cells[0]) if cells else None
            if not name:
                problems.append(f"line {line} has no file or directory name in code spans")
                continue
            if name[1] in names:
                problems.append(f"line {line} repeats the entry for {name[1]}")
            names.add(name[1])
            if len(cells) != 2 or not cells[1]:
                problems.append(f"line {line} needs a name and one nonempty description cell")
    return names, problems
