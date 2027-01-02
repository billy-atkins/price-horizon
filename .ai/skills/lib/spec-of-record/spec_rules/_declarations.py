"""Declarations for spec checks."""

import project_files
import record_checks
import source_text
import record_types
import re
import reading


# @canon-spec: specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
def example_pointer_findings(scope):
    """Each directory of the worked examples a section names exists, and each topic's directory, a subject's
    subdirectory, is named by a section of the canon outside the examples."""
    root = scope.root
    out, rule = [], "scope/progressive-disclosure.md § Progressive Disclosure"
    tree = root / "specs/methodology/examples"
    named = set()
    for path in [root / record_checks.SPECS_AGENTS, *project_files.methodology_files(root)]:
        if not path.exists():
            continue
        rel = path.relative_to(root).as_posix()
        for n, line in enumerate(source_text.read(path).split("\n"), 1):
            for m in re.finditer(r"`(specs/methodology/examples/[^`\s]*?)/?`", line):
                named.add(m.group(1).rstrip("/"))
                there = root / m.group(1)
                if not (there.is_file() if m.group(1).endswith(".md") else there.is_dir()):
                    out.append((rule, rel, n, f"a worked example's directory or file that does not exist: {m.group(1)}"))
    for topic in sorted(p for p in tree.glob("*/*") if p.is_dir()) if tree.is_dir() else []:
        t = topic.relative_to(root).as_posix()
        if t not in named:
            out.append((rule, t, 0, f"a topic of the worked examples no section of the canon names: {t}"))
    return out
EXAMPLE_OPENING = "spec-style/clear-prose.md § Clear Prose § Example Introduction"
EXAMPLE_REFERENCE = "scope/progressive-disclosure.md § Progressive Disclosure § Referring to a Worked Example"


# @canon-spec: specs/methodology/rule-checks/example-introduction.md § Example Introduction § Script Checks [Name: example-opens-with-introduction]
def example_openings(path, body, headings):
    """Return the addressable case sections and the findings at their openings."""
    found, cases = [], set()
    lines = body.splitlines()
    tree = path.startswith("specs/methodology/examples/") and not path.endswith("/index.md")
    sections_by_path = {heading.lineage: heading for heading in headings}
    repeated = {heading.lineage for heading in headings if heading.repeated}
    identified = [heading for heading in headings if heading.title.startswith("Example of ") and heading.level > 1]
    if tree and not identified:
        found.append((EXAMPLE_OPENING, path, 1, "worked-example file has no dedicated example section"))
    for heading in identified:
        before = len(found)
        case = reading.MARK.join(heading.lineage)
        intro = sections_by_path.get(heading.lineage + ("Example Introductions",))
        first = next((n for n in range(heading.line, heading.subtree_ends - 1) if lines[n].strip()), None)
        if any(title.startswith("Example of ") for title in heading.lineage[:-1]):
            found.append((EXAMPLE_OPENING, path, heading.line, f"{case}: examples must be sibling cases"))
            continue
        if len(heading.lineage) < 2:
            found.append((EXAMPLE_OPENING, path, heading.line, f"{case}: expected a containing topic"))
            continue
        if any(heading.lineage[:i] in repeated for i in range(1, len(heading.lineage) + 1)):
            found.append((EXAMPLE_OPENING, path, heading.line, f"{case}: ambiguous example section"))
            continue
        if intro is None or first != intro.line - 1 or intro.level != heading.level + 1 or intro.repeated:
            found.append((EXAMPLE_OPENING, path, heading.line, f"{case}: expected one Example Introductions section first"))
            continue
        records, problems = record_types.parse_records(body, reading.MARK.join(intro.lineage))
        for _, line, message in problems:
            found.append((EXAMPLE_OPENING, path, line + 1, f"{case}: {message}"))
        if len(records) != 1:
            found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: expected exactly one introduction record"))
            continue
        values = {key: value for key, value, _ in records[0]}
        purpose = values.get("Purpose")
        required = ["Name", "Purpose", "Expected Behavior"]
        diagnostic = ("Warning Sign", "Consequence")
        for key in sorted(values.keys() - set(required) - set(diagnostic)):
            found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: unexpected {key}"))
        if purpose == "Issue to recognize":
            required.extend(diagnostic)
        elif purpose == "Example to follow":
            for key in diagnostic:
                if key in values:
                    found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: {key} belongs to an issue example"))
        elif purpose:
            found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: unknown Purpose {purpose}"))
        for key in required:
            if not str(values.get(key) or "").strip():
                found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: missing {key}"))
        specimen = next((h for h in headings if h.level == intro.level
                         and intro.line < h.line < heading.subtree_ends), None)
        if (specimen is None or specimen.title.startswith("Example of ")
                or not any(line.strip() for line in lines[specimen.line:specimen.subtree_ends - 1])):
            found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: expected a separate specimen after the introduction"))
        if len(found) == before:
            cases.add(case)
    return cases, found


# @canon-spec: specs/methodology/rule-checks/referring-to-a-worked-example.md § Referring to a Worked Example § Script Checks [Name: example-citation-reaches-case]
def example_citation_findings(scope):
    """Check case openings independently of references, then resolve each explicit example reference."""
    cases, references, found = {}, [], []
    for path in project_files.canon_files(scope.root):
        if not path.endswith(".md") or record_types.is_form_template(path) or path.startswith("tests/"):
            continue
        body = source_text.read(scope.root / path)
        headings = reading.headings(body)
        cases[path], local = example_openings(path, body, headings)
        found.extend(local)
        for number, line in enumerate(reading.live(body, front_matter=True).splitlines(), 1):
            for target in re.findall(r"\bSee example[ \t]+`([^`\n]+)`", line):
                references.append((path, number, target))
    for path, number, target in references:
        dest, section, part = source_text.parse_citation(target, path)
        if part or section not in cases.get(dest, ()):
            found.append((EXAMPLE_REFERENCE, path, number, f"example reference does not reach a dedicated case section: {target}"))
    return found
