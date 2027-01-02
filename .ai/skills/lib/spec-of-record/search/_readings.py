"""Readings for search."""

import project_files
import project_scope
import source_text
import code_checks
import constructs
from pathlib import Path
import search_targets
import re
import reading


# @canon-spec: specs/methodology/code-reading-checks.md § Code Reading Checks
# @canon-spec: specs/methodology/semantic-check-methods/code-against-its-specs.md § The Code Against Its Specs
# @canon-spec: specs/methodology/semantic-check-methods/technical-overview-against-the-code.md § The Technical Overview Against the Code
def code_reading_units(root, sources, full_run):
    """Associate each annotation and overview with the code to examine, retaining files without annotations."""
    marks = set()
    for path in sources:
        for line, body in code_checks.annotations(root / path):
            match = code_checks.FORM.match(body)
            if match:
                marks.add(f"{path}:{line} -> {match[1]}")
    governed = sources | marks
    if full_run:
        for path, _, reason in code_checks.list_candidates(root):
            if reason.startswith("a section no annotation cites: "):
                governed.add(path + " " + reason.removeprefix("a section no annotation cites: "))
    overview = "specs/application/technical/architecture.md"
    overview_units = {overview + " -> " + path for path in sources} if (root / overview).is_file() else set()
    return {"Annotations": sources | marks, "Governed code and wiring": governed,
            "Tests": sources | marks, "The technical overview's account of the code": overview_units}

# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills
STACK_TERMS = "the stack's terms for the work"


def stack_path(path):
    """The sources of the one application stack, apart from directory summaries."""
    return path == code_checks.STACK or (path.startswith(code_checks.STACK_FOLDER)
                                         and path.endswith(".md") and not path.endswith("/index.md"))


def stack_sources(root):
    file, folder = root / code_checks.STACK, root / code_checks.STACK_FOLDER
    files = [file] if file.is_file() else sorted(folder.rglob("*.md")) if folder.is_dir() else []
    return {f.relative_to(root).as_posix(): f.read_text(encoding="utf-8")
            for f in files if f.is_file() and f.name != "index.md"}


# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills
def stack_tables(sources):
    """Yield (role, path, numbered table lines) from either layout. Ignore examples in fences."""
    for path, body in sorted(sources.items()):
        lines = reading.lines(body)
        for heading in reading.headings(body):
            section = lines[heading.line:heading.ends - 1]
            choices = "Authoring Skills" in heading.lineage or heading.title == "Authoring Skills"
            found = False
            for line in section:
                if line.kind != reading.TABLE or not line.opens:
                    continue
                table = []
                for item in lines[line.number - 1:]:
                    if item.kind != reading.TABLE or item.opens and table:
                        break
                    table.append(item)
                names = constructs.cells(line.text)
                if choices:
                    found = True
                    yield "choices", path, table
                elif "Part" in names and "Code Roots" in names:
                    yield "parts", path, table
                elif {"Technology", "Kind", "Purpose"} <= set(names):
                    yield "dependencies", path, table
                else:
                    yield "definitions", path, table
            if choices and not found and any(line.text.strip() and not line.fenced for line in section):
                yield "choices", path, []


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def stack_readings(sources):
    """Use descriptions, tables and live stack prose even when their terms disagree."""
    uses, definitions = [], {}
    for role, path, table in stack_tables(sources):
        if len(table) < 3:
            continue
        address = f"{path}:{table[0].number}-{table[-1].number}"
        definitions[address] = (role, path, [line.text for line in table])
        if role == "choices":
            uses.extend(f"{path}:{row.number}-{row.number}" for row in table[2:])
    # A heading or paragraph can define the work without repeating the vocabulary of a choice.
    for path, body in sorted(sources.items()):
        lines = reading.lines(body)
        start = 0
        while start < len(lines):
            if lines[start].stands_in not in (reading.TEXT, reading.HEADING) or not lines[start].text.strip():
                start += 1
                continue
            end = start + 1
            while end < len(lines) and lines[end].stands_in == reading.TEXT and lines[end].text.strip():
                end += 1
            definitions[f"{path}:{start + 1}-{end}"] = ("prose", path, [line.text for line in lines[start:end]])
            start = end
    return uses, definitions


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
# @canon-spec: specs/methodology/semantic-check-methods/placement.md § Placement
def placement_reading_units(root, sources, *, application_audit=False, applied_review=False):
    """Select directory comparisons and the application audit's stack comparisons."""
    paths = {p.relative_to(root).as_posix() for p in project_files.md_files(root)
             if p.relative_to(root).as_posix().startswith("specs/")}
    # A removal loses its index row. A new or restored file can precede the row that lists it.
    paths.update(p for p in sources if p.startswith("specs/") and p.endswith(".md")
                 and (applied_review or not (root / p).is_file()))
    directories = {Path(path).parent for path in sources if path.startswith("specs/")}
    units = {f"{directory.as_posix()}/ -> {path}" for path in paths
             if (directory := Path(path).parent) in directories and (applied_review or not project_files.navigation_index(path))}
    if application_audit and any(map(stack_path, sources)):
        uses, _ = stack_readings(stack_sources(root))
        units.update(f"{use} -> {STACK_TERMS}" for use in uses)
    return units


# @canon-spec: specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency
def summary_reading_units(root, sources, *, design=False):
    """Pair each affected overview with its sources. Include index entries here during design review."""
    spec_files = {p.relative_to(root).as_posix() for p in project_files.md_files(root)
                  if p.relative_to(root).as_posix().startswith("specs/")}
    units = set()
    for path in sorted(spec_files):
        folder = Path(path).parent
        if path.endswith("/architecture.md"):
            if path == "specs/methodology/architecture.md":
                for skill in project_scope.skill_dirs(root):
                    directory = root / ".ai/skills" / skill
                    if directory.is_dir():
                        for source in search_targets.under(directory, root):
                            if source_text.durable_kind(source) == source_text.OPERATIVE and (source in sources or path in sources):
                                units.add(path + " -> " + source)
            for source in spec_files:
                if source != path and Path(source).is_relative_to(folder) and (source in sources or path in sources):
                    units.add(path + " -> " + source)
    if design:
        units.update(index_reading_units(root, sources))
    return units


# @canon-spec: specs/methodology/diagrams.md § Diagrams
# @canon-spec: specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency
def diagram_reading_units(root, sources):
    """A real diagram with its host and each source reference, excluding fenced examples in fixtures."""
    import record_types
    units = set()
    tree = project_files.scope_tree(root)
    for file in project_files.md_files(root):
        path = file.relative_to(root).as_posix()
        # the specifications' files and the skills', the tests' aside
        named = tree.scope_naming(path)
        if named is None or not (source_text.SPECS in tree.above(named) and tree.is_leaf(named) or named == source_text.SPECS):
            continue
        text = source_text.read(file)
        blocks = [block for block in reading.blocks(text) if block.word == "mermaid"]
        if not blocks:
            continue
        sections = source_text.sections(text)
        lines = text.splitlines()
        for block in blocks:
            owner = max(((start, end, title) for title, (start, end) in sections.items()
                         if start < block.opens - 1 < end), default=None)
            if not owner:
                if path in sources:
                    units.add(f"{path}:{block.opens}")
                continue
            start, end, title = owner
            diagram = path + reading.MARK + title
            captions = next((idx for idx in range(block.closes, min(end, len(lines)))
                             if lines[idx].startswith("**Caption:**")), None) if block.closed else None
            fields = record_types.read_block(lines, captions, 0, min(end, len(lines)))[0] if captions is not None else []
            source_field = next((f for f in fields if f["key"] == "Sources"), None)
            citations = re.findall(r"`([^`]+)`", str(record_types.value_of(source_field))) if source_field else []
            if path in sources or any(reading.titles(c)[0] in sources for c in citations):
                units.add(diagram)
                for citation in citations:
                    destination = path + " " + citation if citation.startswith("§") else citation
                    units.add(diagram + " -> " + destination)
    return units


# @canon-spec: specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions
def index_reading_units(root, sources):
    """Return each selected entry with its immediate source, using a child's index for a directory."""
    indexes = set()
    for path in sources:
        if project_files.navigation_index(path):
            indexes.add(path)
            if path.endswith("/index.md") and path != "specs/index.md":
                path = Path(path).parent.as_posix()
        if path.startswith(("specs/", source_text.FIXTURES + "/")):
            indexes.add((Path(path).parent / "index.md").as_posix())
    units = set()
    for path in sorted(indexes):
        if not project_files.navigation_index(path) or not (root / path).is_file():
            continue
        folder = Path(path).parent
        names, _ = project_files.index_entries(source_text.read(root / path))
        for name in names:
            if not re.fullmatch(r"[^/\\]+/?", name) or name.rstrip("/") in (".", "..", "index.md"):
                continue
            source = (folder / name / "index.md" if name.endswith("/") else folder / name).as_posix()
            if (path in sources or source in sources) and (root / source).is_file():
                units.add(path + " -> " + source)
    return units
