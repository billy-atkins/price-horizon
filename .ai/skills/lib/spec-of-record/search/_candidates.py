"""Candidates for search."""

import project_files
import project_scope
import record_checks
import source_text
import constructs
from . import _identity as search_identity
import re
import reading
import sys


def citation_candidates(root):
    """-> (path, line, kind, context) for each sentence carrying more than one Spec of Record address, and each
    Spec of Record address inside its clause, in every Markdown file in scope, the skills among them, where
    the rule of writing a reference reaches."""
    out = []
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, s, _ in record_checks.prose_sentences(source_text.read(f)):
            cited = record_checks.citation_spans(s)
            if len(cited) > 1:
                out.append((rel, n, "more than one Spec of Record address in a sentence", s.strip()))
            if any(record_checks.inside_clause(s[:m.start()], s[m.end():]) for m in cited):
                out.append((rel, n, "a Spec of Record address inside its clause", s.strip()))
    return out


def voice_candidates(root):
    """-> list of (path, line, kind, context) for each word and construction Clear Prose has a
    reader test in a sentence of prose, tables and headings aside, each paragraph whose rhythm or
    semicolons a reader tests, each sentence carrying more than one Spec of Record address, and each Spec of Record address inside
    its clause. Places to read, never findings."""
    out, terms = [], record_checks.voice_terms(root)
    if terms is None:
        out.append((record_checks.CLEAR_PROSE_FILE, 0, "missing table", "no Clear Prose tables of words to read the prose against"))
    for f in record_checks.voice_files(root):
        rel, text = f.relative_to(root).as_posix(), source_text.read(f)
        for n, s, masked in record_checks.prose_sentences(text):
            long = len(record_checks.words_of(record_checks.code_masked(s))) > record_checks.LONG_SENTENCE_WORDS
            for m in terms.finditer(masked) if terms else ():
                out.append((rel, n, f"a word kept only for its value: {m.group(1).lower()}", s.strip()))
            for kind, pattern in record_checks.SENTENCE_PATTERNS:
                if (long or kind not in record_checks.LONG_ONLY) and pattern.search(masked):
                    out.append((rel, n, kind, s.strip()))
        for n, lengths, semicolons in record_checks.paragraphs(text):
            if len(lengths) >= record_checks.RHYTHM_SENTENCES:
                shape = f"{len(lengths)} sentences, {round(sum(lengths) / len(lengths))} words on average, the shortest {min(lengths)}"
                if sum(lengths) / len(lengths) > record_checks.RHYTHM_MEAN:
                    out.append((rel, n, "a paragraph whose sentences average long", shape))
                elif min(lengths) >= record_checks.RHYTHM_SHORT:
                    out.append((rel, n, "a paragraph with no short sentence", shape))
            if semicolons > 1:
                out.append((rel, n, "more than one semicolon in a paragraph", f"{semicolons} semicolons"))
    return out + citation_candidates(root)


def style_and_agent_candidates(root):
    """-> list of (path, line, kind, context), for the Finished style and Agent agnostic audits.
    Places to read, never findings."""
    out, style = [], record_checks.style_phrases(root)
    tree = project_files.scope_tree(root)
    named = lambda rel: tree.scope_naming(rel)  # noqa: E731
    if style is None:
        out.append((record_checks.FINISHED_STYLE_FILE, 0, "missing records", "no records of a finished spec's drafting residue to read the specs against"))
    for f in project_files.md_files(root) if style else []:
        rel = f.relative_to(root).as_posix()
        if source_text.SPECS not in tree.scopes_of(rel) or named(rel) == source_text.CANON_SPECS or rel == record_checks.SPECS_AGENTS or rel.startswith(record_checks.STYLE_RULE_DIR):
            continue
        for n, line in enumerate(source_text.strip_fences(source_text.read(f)).split("\n"), 1):
            m = style.search(line)
            if m:
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a phrase that may be drafting residue", line[a:b].strip()))
    instructions = [root / "AGENTS.md", root / record_checks.SPECS_AGENTS]
    for name in project_scope.skill_dirs(root):
        base = root / ".ai/skills" / name
        if base.is_dir():
            instructions += sorted(p for p in base.rglob("*") if p.suffix in {".md"} | record_checks.SCRIPT_SUFFIXES)
    instructions += record_checks.test_scripts(root)
    for f in instructions:
        if not f.exists():
            continue
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(source_text.read(f).split("\n"), 1):
            m = record_checks.VENDOR_NAMES.search(line)
            if m and not line.startswith("VENDOR_NAMES"):
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a line naming a vendor, model or tool", line[a:b].strip()))
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        if named(rel) == search_identity.SKILLS:
            continue
        for n, s in record_checks.long_sentences(source_text.read(f)):
            out.append((rel, n, "a long sentence of chained clauses, which may need a second read", s.strip()))
        if search_identity.CORE_CANON in tree.sub_scopes_of(rel, source_text.CANON_SPECS):
            for n, path in record_checks.application_paths(source_text.read(f)):
                out.append((rel, n, "a path into the application specs, which may be an example from inside the house", path))
    return out


def glossary_candidates(root):
    """-> list of (path, line, kind, context), for the Glossary terms audit: a line outside the
    glossary where a term or one of its other names seems to be defined. Places to read."""
    got, out = record_checks.glossary_terms(root), []
    if got is None:
        return out
    names = set()
    for _, term, _, others, _, _, _ in got[1]:
        names.update([term] + others)
    alt = "|".join(sorted((r'\s+'.join(map(re.escape, x.split())) for x in names), key=len, reverse=True))
    name = rf"(?:{alt})s?"
    # A definition equates the term with a kind, "A field is a key-value pair", or glosses it
    # in apposition, "Spec of Record, the methodology"; "is written" or "is missing" states a rule
    # about the term instead, and a term after an article or a comma is an item in a list.
    defining = re.compile(
        rf"(?:(?:^|[.!?:]\s+|\|\s*)|\b(?:a|an|the)\s+){name}\b(?:\s*\([^)]*\)|\s*{constructs.CODE_SPAN.pattern})?"
        rf"\s+(?:(?:is|are)\s+(?:a|an|the|one|what|where|how)\b|means\b|names\s+\w)"
        rf"|(?<!\ba\s)(?<!\ban\s)(?<!\bthe\s)(?<!,\s)\b{name},\s+(?:a|an|the)\b", re.I)
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        if rel == record_checks.GLOSSARY:
            continue
        for n, line in enumerate(source_text.strip_fences(source_text.read(f)).split("\n"), 1):
            m = defining.search(line)
            if m:
                a, b = max(0, m.start() - 40), min(len(line), m.end() + 60)
                out.append((rel, n, "a glossary term that may be defined here", line[a:b].strip()))
    return out


def skill_candidates(root):
    """Places to read in registered skills and their shared code: external imports, long sentences
    and application-specific paths. A project's other skills are outside this reading."""
    out, names = [], set(project_scope.registry(root)[0])
    base = root / ".ai/skills"
    stdlib = set(getattr(sys, "stdlib_module_names", ()))
    if not stdlib:
        out.append(("(this Python)", 0, "imports not checked", "sys.stdlib_module_names needs Python 3.10 or later"))
    # a skill's script may import its own helpers beside it and the code the skills share
    directory = project_scope.skill_library(root)
    shared = base / directory if directory else None
    lib = {p.stem for p in shared.iterdir() if p.suffix == ".py" or (p / "__init__.py").is_file()} if shared else set()
    folders = sorted(names) + ([directory] if directory else [])
    for n in folders:
        for py in sorted((base / n).rglob("*.py")):
            for k, line in enumerate(source_text.read(py).split("\n"), 1):
                m = re.match(r'^\s*(?:import\s+([A-Za-z_]\w*)|from\s+([A-Za-z_]\w*)[\w.]*\s+import\b)', line)
                mod = m and (m.group(1) or m.group(2))
                if mod and stdlib and mod not in stdlib and mod not in lib and not (py.parent / f"{mod}.py").exists():
                    out.append((py.relative_to(root).as_posix(), k, "import from outside the standard library", line.strip()))
    for n in folders:
        for f in sorted((base / n).rglob("*.md")):
            for k, s in record_checks.long_sentences(source_text.read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a long sentence of chained clauses, which may need a second read", s.strip()))
            for k, path in record_checks.application_paths(source_text.read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
        for f in sorted(p for p in (base / n).rglob("*") if p.suffix in record_checks.SCRIPT_SUFFIXES):
            for k, path in record_checks.application_paths(source_text.read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
    return out


def literal_candidates(root):
    """-> list of (path, line, kind, context), for the Markup audit.

    A backtick span naming no heading, field key, path, Spec of Record address, identifier or markup
    the project holds may be a name; an italic span of more than a few words may be stress
    that needs structure instead. Places to read, never findings.
    """
    import record_types
    import reading
    known, out, fenced = set(record_types.FIELD_KEYS), [], []
    for f in project_files.md_files(root):
        text = source_text.read(f)
        known.update(title for _, title in source_text.headings(text))
        # a span written verbatim in a fenced example, a Gherkin keyword or a Mermaid
        # directive, is literal text the project itself shows
        fenced += [b.content + "\n" for b in reading.blocks(text) if b.closed]
    fenced_words = set(" ".join(fenced).split())
    fenced_text = "\n".join(fenced)
    literal = re.compile('[' + reading.SECTION + r'/._*\[\]:=()<>#;~]|^-|^[a-z0-9-]+$')
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(source_text.strip_fences(source_text.read(f)).split("\n"), 1):
            for m in constructs.CODE_SPAN.finditer(line):
                span = m["text"]
                if span in known or literal.search(span) or span in fenced_words or span in fenced_text:
                    continue
                out.append((rel, n, "backtick span that may be a name", span))
            prose = constructs.CODE_SPAN.sub("", line)
            for m in re.finditer(r'(?<![*\w])\*(?!\*)([^*]+?)\*(?!\*)', prose):
                if len(m.group(1).split()) > 6:
                    out.append((rel, n, "italic span longer than a short phrase", m.group(1)[:80]))
    return out
