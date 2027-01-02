"""Zoom out reach for search."""

import reading
import project_files
import project_scope
import source_text
import code_checks
import languages
from pathlib import Path
from . import _clients as search_clients
from . import _results as search_results
from . import _identity as search_identity
from . import _reach as search_reach
from . import _references as search_references
from . import _tokens as search_tokens
import re


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
# @canon-spec: specs/methodology/semantic-check-methods/passage-still-stating-replaced-wording.md § A Passage Still Stating Replaced Wording
def zoom_out_reach(root, places, code=False, replaced=()):
    """-> {path: 1-based lines} the zoom-out reaches from `places`, {path: the 1-based lines a change wrote}.
    In Markdown it reaches:
      around, the parent of each section, whole;
      up, each ancestor's text before its first child heading;
      across, each place referring to what it reached around, an ancestor or the file whole, and each passage still stating
      what the change replaced. A passage reached across in Markdown is read around and up in turn and no further, and
      one in any other file as it stands.
    `replaced` is the text each change replaced, read from the files at the run's base. Its distinctive phrases, the
    bold terms and the code spans it holds but a Spec of Record address's or a path's, are asked of the search by terms, which finds
    each in whatever form it takes. The text itself is asked of the search by meaning, whose ranking's first part is
    read. A text closing on a question is asked as a statement of the rule answering it.
    In code it reaches the unit holding the change, its callees and its callers, among the code roots' files where
    `code` is true, and among the scope's scripts and the tests otherwise. Any other file is reached whole, one whose
    units no parser reads among it."""
    root = Path(root)
    reach = {}
    markdown = {p: l for p, l in places.items() if p.endswith(".md") and (root / p).is_file()}
    other = {p: l for p, l in places.items() if p not in markdown and (root / p).is_file()}
    # the files read for callers and callees: those in a changed file's language or one whose files call into it, a name
    # whose ending the search does not list being read only where a changed file ends so
    if code:
        stack = code_checks.code_roots(root)
        near = [f for f, _ in code_checks.code_files(root, *stack)] if other and stack else []
    else:
        tops = set(project_files.scope_paths(root)) | {source_text.TESTS} if other else set()
        near = [f for top in tops for f in ([root / top] if (root / top).is_file() else (root / top).rglob("*"))]
    families, endings = {search_reach.language_family(p) for p in other} - {None}, set(languages.CODE) | {Path(p).suffix.lower() for p in other}
    texts = {}
    for f in near:
        path = f.relative_to(root).as_posix()
        if f.suffix.lower() in endings and f.is_file() and not project_scope.is_working_file(path) and search_reach.language_family(path) in families:
            texts[path] = f.read_text(encoding="utf-8", errors="replace")
    texts.update({p: (root / p).read_text(encoding="utf-8", errors="replace") for p in other})
    python = {p: l for p, l in other.items() if p.endswith(".py")}
    for found in (script_reach(root, python, {p: t for p, t in texts.items() if p.endswith(".py")}),
                  search_reach.code_reach({p: l for p, l in other.items() if p not in python}, texts)):
        for path, lines in found.items():
            reach.setdefault(path, set()).update(lines)
    if code:
        return reach
    text_of = {}

    def text(path):
        if path not in text_of:
            text_of[path] = source_text.read(root / path) if (root / path).is_file() else ""
        return text_of[path]
    for path in markdown:
        text(path)
    citing = citing_places(root) if markdown else []
    for path in {c[0] for c in citing}:
        if path.endswith(".md"):
            text(path)
    for path, lines in markdown_reach(text_of, markdown, citing).items():
        reach.setdefault(path, set()).update(n + 1 for n in lines)
    asked = [r for r in replaced if len(r.strip()) >= search_identity.SENTENCE]
    if asked:
        engine = search_clients.search_of(root)
        try:
            found = []
            for gone in asked:
                # a Spec of Record address or a path is reached by the places referring to it, and asked of no search by terms
                phrases = {p for p in re.findall(r"`([^`\n]{3,})`", gone) if "/" not in p and not reading.marked(p)}
                phrases |= set(re.findall(r"\*\*([^*\n]{3,}?)\.?\*\*", gone))
                for phrase in sorted(phrases):
                    # each form it takes, its words apart among them, as a search by wording for replaced wording asks
                    found.extend(engine.terms(phrase, exact=False).places)
                passage = search_references.strip_markup(gone)
                if search_tokens.is_question(passage):
                    passage = 'The rule determines the answer to “%s”.' % passage.strip()
                found.extend(engine.meaning(passage).places)
        finally:
            engine.close()
        for place in found:
            path = getattr(place, "path", None)
            if path and not path.endswith(".md") and (root / path).is_file():
                # a passage in a script or another file, its comment or docstring among them: the passage itself
                reach.setdefault(path, set()).update(range(place.first, place.last + 1))
                continue
            if not path or not text(path):
                continue
            for n in {place.first, place.last}:
                got, _ = around_and_up(text(path), n)
                reach.setdefault(path, set()).update(x + 1 for x in got)
    return reach


def script_units(text):
    """-> [(first line, last line, name, names it calls)] for each function and class of a Python script, and each
    statement outside them, 1-based."""
    import ast
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return [(1, len(text.split("\n")), None, set())]
    out = []

    def calls(node):
        return {c.func.id if isinstance(c.func, ast.Name) else c.func.attr for c in ast.walk(node)
                if isinstance(c, ast.Call) and isinstance(c.func, (ast.Name, ast.Attribute))}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append((node.lineno, node.end_lineno, node.name, calls(node)))
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append((node.lineno, node.end_lineno, None, calls(node)))
    return out


def script_reach(root, changes, scripts=None):
    """-> {path: 1-based lines} of the reach in a script: the unit holding each change, the units it calls and the
    units calling it, as the canon's zoom-out gives it; a script not in Python read whole. `scripts`, {path: text},
    the scripts read for callers and callees, the scope's own where none are given."""
    if scripts is None:
        scripts = {p: (root / p).read_text(encoding="utf-8", errors="replace") for s in project_files.scope_paths(root)
                   for p in ([s] if (root / s).is_file() else
                             [f.relative_to(root).as_posix() for f in (root / s).rglob("*") if f.is_file()]
                             if (root / s).is_dir() else [])
                   if p.endswith((".py", ".ps1", ".sh"))}
    units = {p: script_units(t) for p, t in scripts.items() if p.endswith(".py")}
    reach = {}
    for path, lines in changes.items():
        if path not in scripts:
            continue
        if path not in units:
            reach.setdefault(path, set()).update(range(1, len(scripts[path].split("\n")) + 1))
            continue
        for line in lines:
            holding = [u for u in units[path] if u[0] <= line <= u[1]]
            if not holding:
                continue
            first, last, name, called = min(holding, key=lambda u: u[1] - u[0])
            reach.setdefault(path, set()).update(range(first, last + 1))
            for other, its in units.items():
                for f, l, n, c in its:
                    if (n and n in called) or (name and name in c):
                        reach.setdefault(other, set()).update(range(f, l + 1))
    return reach


def whole_section(secs, lineage):
    """-> the 0-based lines of a section with every section within it."""
    start, end = secs[lineage]
    for other, (_, e) in secs.items():
        if reading.beneath(other, lineage):
            end = max(end, e)
    return set(range(start, end))


def around_and_up(text, line):
    """-> (the 0-based lines read around and up from a 1-based line, the lineages read around and up), as the
    canon's zoom-out has the builder read them."""
    secs = source_text.sections(text)
    at = line - 1
    holding = next((l for l, (s, e) in secs.items() if s <= at < e), None)
    tops = sorted((s, l) for l, (s, _) in secs.items() if not reading.nested(l))
    first = tops[0][0] if tops else len(text.split("\n"))
    lines, names = set(range(0, first)), set()  # a file's text before its first section, read up from every line
    if holding is None or not reading.nested(holding):
        place = [l for _, l in tops].index(holding) if holding in [l for _, l in tops] else -1
        near = [l for n, (_, l) in enumerate(tops) if abs(n - place) <= 1] if place >= 0 else [l for _, l in tops[:1]]
    else:
        near = [reading.parted_last(holding)[0]]
    for lineage in near:
        lines |= whole_section(secs, lineage)
        names |= {l for l in secs if l == lineage or reading.beneath(l, lineage)}
    parts = reading.titles(holding or "")
    for depth in range(1, len(parts)):
        ancestor = reading.MARK.join(parts[:depth])
        if ancestor in secs:
            names.add(ancestor)
            lines |= set(range(*secs[ancestor]))
    return lines, names


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out
def citing_places(root):
    """-> [(the file a reference stands in, its 1-based line, the file it names, the heading path it names or "")] for
    each reference the operative files as they stand hold, found by the search the skills share, its search for every
    cited section, and by no pattern of the design script's own."""
    engine = search_clients.search_of(root)
    try:
        given = engine.cited_sections().places
    finally:
        engine.close()
    out = []
    for place in given:
        at = search_results.PLACE.fullmatch(str(place))
        if not at or not at["target"]:
            raise ValueError("unreadable reference search result: " + str(place))
        cited, _, lineage = reading.parted(re.sub(r" \[[^\]]*\]$", "", at["target"]))
        out.append((reading.titles(at["cited"])[0], int(at["line"] or at["first"]), cited, lineage))
    return out


def markdown_reach(text_of, changes, citing):
    """-> {path: 0-based lines} the builder zooms out to from each line a change wrote in a Markdown file in scope:
    around, up, and across, each passage referring to what it read around, an ancestor or the file whole, read around and
    up in turn. citing gives each reference the operative files hold, as citing_places finds them by the search."""
    reach, read_names = {}, {}
    for path, lines in changes.items():
        if path not in text_of:
            continue
        for line in lines:
            got, names = around_and_up(text_of[path], line)
            reach.setdefault(path, set()).update(got)
            read_names.setdefault(path, set()).update(names)
    for host, n, cited, lineage in citing:
        if host in text_of and cited in read_names and (lineage in read_names[cited] or not lineage):
            got, _ = around_and_up(text_of[host], n)
            reach.setdefault(host, set()).update(got)
    return reach
