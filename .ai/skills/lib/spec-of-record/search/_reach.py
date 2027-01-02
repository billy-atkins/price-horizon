"""Reach for search."""

import project_files
import record_checks
import source_text
import code_checks
import languages
from pathlib import Path
from . import _identity as search_identity
from . import _markdown_keys as search_markdown_keys
from . import _models as search_models
from . import _parsers as search_parsers
from . import _references as search_references
from . import _tokens as search_tokens
import reading


# ---------------------------------------------------------------------------------------------------------------------
# The index and the searches

# @canon-spec: specs/methodology/semantic-check-methods/where-a-rule-lives.md § Where a Rule Lives
def rule_comparison_units(root, sources, changed=None):
    """Each passage can state a rule whose other home is outside the reader's assigned file: in Markdown, each
    paragraph and each table; in code, each run of its comments and docstrings, an annotation aside."""
    units = set(sources)
    for path in sorted(sources):
        source = root / path
        if not source.is_file():
            continue
        text = source_text.read(source)
        if path.endswith(".md"):
            passages = search_tokens.paragraphs([(line.number, line.text.strip() if line.stands_in in (reading.TEXT, reading.TABLE) else "")
                                   for line in reading.lines(text)])
        else:
            runs = search_tokens.code_prose(text, search_references.LANGUAGES.get(Path(path).suffix.lower()) or languages.variant(path))
            passages = [p for run in runs for p in search_tokens.paragraphs([(n, "" if said.startswith("@") else said) for n, said in run])]
        for passage in passages:
            first, last = passage[0][0], passage[-1][0]
            if changed is None or path not in changed or any(first <= n <= last for n in changed[path]):
                units.add(f"{path}:{first}-{last} -> rule statements across the scope and their governing homes")
    return units

# a language whose files call the units of another's, and that other
CALLS_INTO = {"tsx": "typescript", "javascript": "typescript"}


def code_language(path):
    """-> the language a file's name calls for, or None for a file no parser reads."""
    return search_references.LANGUAGES.get(Path(path).suffix.lower()) or languages.variant(path)


def language_family(path):
    """-> the language standing for those whose files call one another's units, or None for a file no parser reads."""
    language = code_language(path)
    return CALLS_INTO.get(language, language)


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit
def definitions_and_calls(path, text):
    """-> ([(name, first line, last line)] of the definitions a file holds, [(the name called, its line)]), or None
    where no parser reads the file's units."""
    language = code_language(path)
    if not language:
        return None
    units, structures, gap, _ = search_parsers.read_units(text, Path(path).stem, language)
    held = [(name.rsplit(".", 1)[-1], first, last) for name, kind, first, last in units if kind not in ("module", "file", "constant")]
    if gap and (gap != search_references.TAG_LIMIT or not held):
        return None
    return held, [(name, line) for structure, name, _, line in structures if structure in ("calls", "constructs")]


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
def code_reach(changes, texts):
    """-> {path: 1-based lines} of the reach in code from `changes`, {path: the 1-based lines a change wrote}: the unit
    holding each change, the units it calls and the units calling it among `texts`, {path: text}, the files of its
    language; a file whose units no parser reads, whole. A unit is a definition, the narrowest one holding a line, or
    the rest of the file outside every definition. Two units of one name are told apart by their lines."""
    def every(path):
        return set(range(1, len(texts[path].split("\n")) + 1))

    def unit_at(path, line):
        held, _ = read[path]
        around = [u for u in held if u[1] <= line <= u[2]]
        if around:
            name, first, last = min(around, key=lambda u: u[2] - u[1])
            return name, frozenset(range(first, last + 1))
        return None, frozenset(every(path) - {n for _, first, last in held for n in range(first, last + 1)})

    families = {language_family(p) for p in changes} - {None}
    read = {p: definitions_and_calls(p, t) for p, t in texts.items() if language_family(p) in families}
    reach = {}
    for path, lines in changes.items():
        if not read.get(path):
            reach.setdefault(path, set()).update(every(path))
            continue
        for name, own in {unit_at(path, line) for line in lines}:
            reach.setdefault(path, set()).update(own)
            called = {to for to, line in read[path][1] if line in own}
            for other in (p for p in read if read[p] and language_family(p) == language_family(path)):
                for defined, first, last in read[other][0]:
                    if defined in called:
                        reach.setdefault(other, set()).update(range(first, last + 1))
                for to, line in read[other][1]:
                    if name and to == name:
                        reach.setdefault(other, set()).update(unit_at(other, line)[1])
    return reach


# @canon-spec: specs/methodology/semantic-check-methods/reading-units.md § Reading Units
def skill_form_units(root, sources, files, full_run):
    """The registered skills, the shared code and the tests; the two homes of the skills' rules whole; the states a
    design's work goes through, the steps its builder takes and the roles its checks have, each by itself; and each
    section identifying a separate group of checks."""
    tree = project_files.scope_tree(root)
    governed = {p for p in sources if search_identity.SKILLS in tree.sub_scopes_of(p)}
    whole = {"specs/methodology/skills/registered-skills.md", "specs/methodology/skills/authoring-a-skill.md"}
    in_parts = {"specs/methodology/design-workflow/order-of-a-designs-work.md",
                "specs/methodology/design-workflow/design-refactor-refine.md"}
    governed.update(p for p in whole if (full_run or p in files) and (root / p).is_file())
    candidates = {p.relative_to(root).as_posix() for p in project_files.md_files(root)} | in_parts | {
        record_checks.SHARED_STEPS} | set(files) if full_run else files
    for path in candidates:
        if not path.endswith(".md") or not (root / path).is_file():
            continue
        text = source_text.read(root / path)
        if path.startswith(record_checks.CHECK_DIRECTORY):
            _, rule = record_checks.group_rule(path, text)
            if rule:
                governed.add(rule)
            continue
        governed.update(owner for owner, _, _ in record_checks.check_references(path, text))
        for title in source_text.sections(text):
            # An earlier revision can still contain checks beneath their rule.
            owner, _, kind = reading.parted_last(title)
            if owner and kind in record_checks.CHECK_TYPES:
                governed.add(path + reading.MARK + owner)
            if path == record_checks.SHARED_STEPS and reading.nested(title):
                governed.add(path + reading.MARK + title)
        if path in in_parts:
            rows = search_models.markdown_lines(text)
            for title, key, _, _ in search_markdown_keys.markdown_parts([r[0] for r in rows], [r[1] for r in rows], search_models.markdown_headings(rows)):
                if key.startswith("States.State: ") or (title.endswith("Check Roles") and key.startswith("Check: ")):
                    governed.add(path + reading.MARK + title + " [" + key + "]")
    return governed


# @canon-spec: specs/methodology/semantic-check-methods/counterpart-currency.md § Counterpart Currency
def counterpart_reading_units(root, sources):
    """Follow declared product pairings and references back from the technical side, including unpaired files."""
    product, technical = code_checks.SPECS
    selected = {p for p in sources if p.startswith((product, technical)) and p.endswith(".md")}
    units = set(selected)
    for base in (product, technical):
        candidates = set(project_files.indexed(root, base.rstrip("/")))
        candidates.update(root / path for path in selected if path.startswith(base) and (root / path).is_file())
        for file in candidates:
            path = file.relative_to(root).as_posix()
            rows = search_models.markdown_lines(source_text.read(file))
            for _, _, form, fenced, _, dest, _, _ in search_models.markdown_citations(rows, search_models.markdown_headings(rows)):
                if not dest or fenced:
                    continue
                if (base == product and form == "label" and dest.startswith(technical)) or (base == technical and dest.startswith(product)):
                    if path in selected or dest in selected:
                        units.add(path + " -> " + dest)
    return units
