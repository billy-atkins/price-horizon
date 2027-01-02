"""Candidate groups for search."""

import project_files
import project_scope
import record_checks
import source_text
import spec_rules
import code_checks
import constructs
from . import _candidates as search_candidates
import search_targets
import re


def candidates(root):
    """-> list of (path, line, pattern, context), for the Ordinals and counts audit."""
    import reading
    out = []

    def scan(rel, n, line, patterns):
        for name, rx in patterns:
            m = rx.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, name, line[s:e].strip()))

    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        text = source_text.read(f)
        md = source_text.strip_fences(text).split("\n")
        heads = {h.line for h in reading.headings(text)}
        for n, line in enumerate(md, 1):
            if n < len(md) and md[n].strip() and n not in heads:
                # a count wrapped onto the next line: add that line's opening words
                line = line + " " + " ".join(md[n].split()[:3])
            patterns = record_checks.CANDIDATE + ([("count in a heading", re.compile(rf"\b{record_checks.NUMBER_WORDS}\b|\d", re.I))]
                                    if n in heads else [])
            scan(rel, n, line, patterns)
    scripts = [f for n in project_scope.skill_dirs(root) if (root / ".ai/skills" / n).is_dir()
               for f in sorted((root / ".ai/skills" / n).rglob("*")) if f.suffix in record_checks.SCRIPT_SUFFIXES] + record_checks.test_scripts(root)
    for f in scripts:
        rel = f.relative_to(root).as_posix()
        lines = spec_rules.script_lines(f)
        for k, (n, line) in enumerate(lines):
            # a count wrapped onto the next line, "three" then "config.yaml files"
            nxt = " " + lines[k + 1][1].strip() if k + 1 < len(lines) else ""
            scan(rel, n, line + nxt, record_checks.CANDIDATE + [("numbered comment", record_checks.NUMBERED_COMMENT)])
    return out


def direction_candidates(root):
    """-> list of (path, line, pattern, context): candidate lines pointing at other text by direction,
    for the Ordinals and counts audit."""
    out = []
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(source_text.strip_fences(source_text.read(f)).split("\n"), 1):
            m = spec_rules.DIRECTION.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                out.append((rel, n, "pointed at by direction", line[s:e].strip()))
    for base in [root / ".ai/skills" / n for n in project_scope.skill_dirs(root)] + [None]:
        for f in record_checks.test_scripts(root) if base is None else sorted(base.rglob("*")) if base.is_dir() else []:
            if f.suffix in record_checks.SCRIPT_SUFFIXES:
                for n, line in spec_rules.script_lines(f):
                    m = spec_rules.DIRECTION.search(line)
                    if m:
                        s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                        out.append((f.relative_to(root).as_posix(), n, "pointed at by direction", line[s:e].strip()))
    return out


# @canon-spec: specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def counterpart_candidates(text_of):
    """-> [(path, line, pattern, context)] for the Counterpart currency audit: each entry of a product file's
    technical-specs list naming a technical file that cites no section of that product file; and each product file a
    technical file cites a section of whose list does not name that technical file, at the first such citation."""
    listed = {path: record_checks.technical_list(text) for path, text in text_of.items()}
    cites = {path: {} for path in text_of}  # each file it cites a section of: the line first doing so
    for path, text in text_of.items():
        for line, _, cited, _, _, _ in spec_rules.citations(text, path):
            cites[path].setdefault(cited, line)
    return ([(path, line, "a technical file citing nothing back", named)
             for path, entries in listed.items() for line, named in entries if named in text_of and path not in cites[named]]
            + [(path, line, "a product file not naming this file", cited)
               for path in text_of if path.startswith(record_checks.LAYER["technical"]) for cited, line in cites[path].items()
               if cited in text_of and cited.startswith(record_checks.LAYER["product"]) and path not in {named for _, named in listed[cited]}])


def candidate_groups(root, subjects=None):
    """Return the ordered groups of places to read. A share needs only the checks and files it judges.
    Local methods still read their reference tables, scope declarations and the complete index walk.
    Methods comparing files or names across the project retain the whole operative tree."""
    groups = [
        ("Ordinals and counts audit: numbers", candidates, False, True),
        ("Markup audit", search_candidates.literal_candidates, False, False),
        ("Glossary terms audit", search_candidates.glossary_candidates, False, True),
        ("Finished style and Agent agnostic audits", search_candidates.style_and_agent_candidates, False, True),
        ("Finished style audit's reading of Clear Prose and of where a reference sits", search_candidates.voice_candidates, True, True),
        ("Skill form audit", search_candidates.skill_candidates, False, False),
        ("Ordinals and counts audit: text pointed at by direction", direction_candidates, False, True),
        ("Construct choice and form audit", None, False, False),
        ("Counterpart currency audit", counterpart_candidates, False, False),
    ]
    selected = []
    for title, collect, counted, local in groups:
        heading = "Candidates for the " + title + ("," if ":" in title else ":") + " places to read, not findings"
        if subjects is None or any(check in heading for check in subjects):
            selected.append((heading, collect, counted, local))
    if not selected:
        return []
    paths = None
    if subjects is not None and all(local for _, _, _, local in selected):
        paths = {project_scope.REGISTRY, record_checks.CLEAR_PROSE_FILE, record_checks.FINISHED_STYLE_FILE, record_checks.GLOSSARY, code_checks.STACK}
        for files in subjects.values():
            paths.update(files)
    tree = search_targets.candidate_tree(root, paths)
    text_of, result = None, []
    for heading, collect, counted, _ in selected:
        if collect in (None, counterpart_candidates):
            if text_of is None:
                text_of = {f.relative_to(tree).as_posix(): source_text.read(f) for f in project_files.md_files(tree)}
            rows = collect(text_of) if collect else constructs.run_checks(text_of)[2]
        else:
            rows = collect(tree)
        if subjects is not None:
            wanted = {path for check, files in subjects.items() if check in heading for path in files}
            rows = [row for row in rows if row[0] in wanted]
        result.append((heading, project_scope.reached(tree, rows, 0), counted))
    return result
