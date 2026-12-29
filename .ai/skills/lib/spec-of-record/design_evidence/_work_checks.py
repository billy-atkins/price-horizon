"""Work checks for design documents."""

import constructs
from . import _citation_file as design_citation_file
from pathlib import Path
import spec_text
import collections
import re


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills § Script Checks [Name: independent-authoring-skill]
def local_skill(root, name):
    """Return the exact local instructions or an explanation, without executing or displaying them."""
    folder = root / ".ai" / "skills"
    try:
        matches = [p for p in folder.iterdir() if p.name.casefold() == name.casefold()]
        if len(matches) != 1 or matches[0].name != name:
            return None, "missing or ambiguous local skill"
        directory = matches[0]
        instructions = directory / "SKILL.md"
        if not directory.is_dir() or directory.resolve() != directory:
            return None, "not a direct local skill directory"
        if (not instructions.is_file() or instructions.resolve() != instructions
                or not any(p.name == "SKILL.md" for p in directory.iterdir())):
            return None, "missing local SKILL.md"
        if not instructions.read_text(encoding="utf-8-sig").strip():
            return None, "empty local SKILL.md"
    except UnicodeError:
        return None, "cannot decode local skill instructions"
    except (OSError, RuntimeError):
        return None, "cannot read local skill instructions"
    return instructions.relative_to(root).as_posix(), None


# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills § Script Checks [Name: independent-authoring-skill]
def show_authoring_skills(value):
    """--show-authoring-skills: report the checked project choices without choosing the work or running a skill."""
    import search
    root = Path(value).resolve()
    try:
        sources = search.stack_sources(root)
        if not sources:
            return design_citation_file.report("show-authoring-skills", [("technical stack", "cannot read the technical stack")])
        rows, problems = [], []
        for role, path, table in search.stack_tables(sources):
            if role != "choices":
                continue
            if (len(table) < 2 or constructs.cells(table[0].text) != ["Skill", "Use When"]
                    or not re.fullmatch(r"\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|", table[1].text.strip())):
                problems.append((path, "expected an Authoring Skills table headed Skill and Use When"))
                continue
            for row in table[2:]:
                fields = constructs.cells(row.text)
                source = f"{path}:{row.number}"
                match = re.fullmatch(r"`([^`/\\:]+)`", fields[0]) if fields else None
                if not match or match[1] in (".", "..") or len(fields) != 2 or not fields[1]:
                    problems.append((source, "invalid Skill or Use When: " + row.text))
                else:
                    rows.append((source, match[1], fields[1]))
        if rows:
            registered, errors = spec_text.registry(root)
            counts = collections.Counter(name.casefold() for _, name, _ in rows)
            for source, name, use in rows:
                if counts[name.casefold()] != 1:
                    reason = "duplicate skill"
                elif errors:
                    reason = "cannot verify skill registry"
                elif name.casefold() in registered:
                    reason = "registered skill"
                else:
                    file, reason = local_skill(root, name)
                if reason:
                    problems.append((source, f"{name} | {use} | {reason}"))
                else:
                    print(f"{source} | {name} | {use} | {file}")
        elif not problems:
            print("No project authoring skills listed.")
    except (OSError, UnicodeError) as error:
        return design_citation_file.report("show-authoring-skills", [("unreadable stack or registry", str(error))])
    return design_citation_file.report("show-authoring-skills", problems)
