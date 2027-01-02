"""Prose for spec checks."""

import modeling
import project_files
import project_scope
import source_text
from pathlib import Path
from . import _citations as checks_citations
from . import _records as checks_records
import os
import re
import reading
import subprocess
import tempfile


def sections_enforced(text, title, home):
    """-> {(path, section)} each section the Enforces column of the check table under `title` cites, the table read from
    the text of the file `home`, or None where that file holds no such table."""
    table = checks_citations.first_table(text, title, "Enforces")
    if table is None:
        return None
    k = table[0].index("Enforces")
    cited = (source_text.resolve(m.group(1), home) for row in table[1] for m in checks_records.CITATION.finditer(row[k] if k < len(row) else ""))
    return {(path.strip(), target.strip()) for path, target in cited if target}


# @canon-spec: specs/methodology/checks.md § Check
CHECK_DIRECTORY = "specs/methodology/rule-checks/"
# @canon-spec: specs/methodology/checks.md § Check
CHECK_REFERENCE = "Check Reference"
# @canon-spec: specs/methodology/checks.md § Check
CHECK_TYPES = {"Script Checks", "Semantic Checks"}


# @canon-spec: specs/methodology/checks.md § Check
def _address(body, path):
    """Read one whole-section citation, linked or plain."""
    match = re.fullmatch(r"(?:\[(`[^`\n]+`)\]\([^)]+\)|(`[^`\n]+`))", body)
    if match:
        file, title, selector = source_text.parse_citation((match[1] or match[2])[1:-1], path)
        if title and selector is None and file.startswith("specs/") and not set(file.split("/")) & {"", ".", ".."}:
            return file + reading.MARK + title
    return None


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def check_references(path, text):
    """Yield (owner, group, heading) for each direct reference, keeping malformed and repeated claims."""
    if CHECK_REFERENCE not in text:
        return
    lines = text.split("\n")
    for h in reading.headings(text):
        if h.title == CHECK_REFERENCE:
            parent = reading.MARK.join(h.lineage[:-1])
            body = "\n".join(lines[h.line:h.ends - 1]).strip()
            group = _address(body, path) if h.ends == h.subtree_ends else None
            yield path + reading.MARK + parent, group, h


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def group_rule(path, text, *, headings=None):
    """Return the single group's address and its return reference."""
    titles = [h for h in (reading.headings(text) if headings is None else headings) if h.level == 2]
    if len(titles) != 1:
        return None, None
    h = titles[0]
    body = "\n".join(text.split("\n")[h.line:h.ends - 1]).strip()
    return path + reading.MARK + h.title, _address(body.removeprefix("**Rule.** "), path) if body.startswith("**Rule.** ") else None


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def check_owners(files, found):
    """Validate both directions before applying exemptions for readings or operating rules."""
    claims, groups, owners, valid = {}, {}, {}, set()

    def report(path, line, problem):
        found.append((checks_records.COVERAGE_RULE, path, line, problem))

    for path, text in files.items():
        if path.startswith(CHECK_DIRECTORY):
            headings = reading.headings(text)
            group, owner = group_rule(path, text, headings=headings)
            types, keys = set(), set()
            for h in headings:
                if h.level <= 2:
                    continue
                if h.level != 3 or h.title not in CHECK_TYPES or h.title in types:
                    report(path, h.line, "expected one direct section per type of check")
                    continue
                types.add(h.title)
                section = reading.MARK.join(h.lineage)
                records, errors = modeling.parse_records(text, section)
                if not records or errors:
                    report(path, h.line, "expected a nonempty section of check records")
                for record in records:
                    name = next((v for k, v, _ in record if k == "Name"), None)
                    if not isinstance(name, str) or not name.strip():
                        report(path, h.line, "expected a check Name in text")
                        continue
                    key = (h.title, name)
                    if key in keys:
                        report(path, h.line, "expected a unique check Name in the record section")
                    keys.add(key)
            if not group or not owner or not keys or owner.startswith(CHECK_DIRECTORY):
                report(path, 0, "expected a nonempty check group identifying one governing rule")
            else:
                groups[group] = owner
            continue
        for owner, group, heading in check_references(path, text):
            owners.setdefault(owner, []).append(group)
            if len(heading.lineage) < 2 or not group or not group.startswith(CHECK_DIRECTORY):
                report(path, heading.line, "expected a direct reference to a group of checks")
            else:
                claims.setdefault(group, []).append(owner)
        for h in reading.headings(text):
            if h.title in CHECK_TYPES:
                report(path, h.line, "check records must be separate from the governing rule")
    for group in sorted(set(claims) | set(groups)):
        owner = groups.get(group)
        if not owner or claims.get(group) != [owner] or owners.get(owner) != [group]:
            report(reading.parted(group)[0], 0, f"check group and governing section must agree uniquely: {group}")
        else:
            valid.add(owner)
    return valid


# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section
def coverage_findings(scope):
    """Every section stating a rule, of the specs' entry point and of the methodology's files, is covered: named, itself
    or through a section it sits under, by the table of the audit reading it or by a Skipped Step, or citing its own
    separate group of checks. A section stating operating rules is also cited by a step of a registered skill's
    Workflow, or by a shared step such a step reaches."""
    root = scope.root
    of_specs, of_code = checks_citations.in_place(root, source_text.READING_CHECKS), checks_citations.in_place(root, source_text.CODE_READING_CHECKS)
    operating, found = set(), []
    files = {f.relative_to(root).as_posix(): source_text.read(f)
             for f in [root / checks_records.SPECS_AGENTS] + project_files.methodology_files(root)
             if f.exists() and f.name != "architecture.md" and not modeling.is_form_template(f.name)}
    covered = check_owners(files, found)
    if not of_specs.exists():
        found.append((checks_records.COVERAGE_RULE, source_text.READING_CHECKS, 0, "the specification reading checks are missing, so no rule's check is named"))
        return found
    by_specs = sections_enforced(source_text.read(of_specs), "Specification Reading Checks", source_text.READING_CHECKS)
    if by_specs is None:
        found.append((checks_records.COVERAGE_RULE, source_text.READING_CHECKS, 0, "no Enforces column in a table under Specification Reading Checks"))
    # each section a Skipped Step's Sections names states operating rules
    ledger = source_text.read(checks_citations.in_place(root, checks_records.LEDGER)) if checks_citations.in_place(root, checks_records.LEDGER).exists() else ""
    held = [lin for lin in source_text.sections(ledger) if lin == checks_records.SKIPPED_STEPS_AT
            and (modeling.type_of(reading.leaf(lin), checks_records.LEDGER) or {}).get("home") == checks_records.SKIPPED_STEP_HOME]
    if not held:
        found.append((checks_records.COVERAGE_RULE, checks_records.LEDGER, 0, f"no Skipped Step records under § {checks_records.SKIPPED_STEPS_AT}"))
    for lin in held:
        for rec in modeling.parse_records(ledger, lin, modeling.type_of(reading.leaf(lin), checks_records.LEDGER)["section_fields"])[0]:
            for key, value, _ in rec:
                for m in checks_records.CITATION.finditer(str(value) if key == "Sections" else ""):
                    path, target = source_text.resolve(m.group(1), checks_records.LEDGER)
                    if target:
                        operating.add((path.strip(), target.strip()))
    by_code = sections_enforced(source_text.read(of_code), "Code Reading Checks", source_text.CODE_READING_CHECKS) if of_code.exists() else None
    if by_code is None:
        found.append((checks_records.COVERAGE_RULE, source_text.CODE_READING_CHECKS, 0, "no table of the code's checks, so no rule for code is named"))
    named = operating | {at for at in by_specs or () if at[0] != checks_records.CODE_RULES} | {at for at in by_code or () if at[0] == checks_records.CODE_RULES}
    cited = checks_citations.workflow_citations(root)
    for path, target in sorted(operating):
        if path in scope.known and not any(p == path and (s == target or reading.beneath(target, s)) for p, s in cited):
            found.append((checks_records.COVERAGE_RULE, source_text.READING_CHECKS, 0,
                          f"no registered skill's Workflow step cites the section stating operating rules {path} § {target}"))
    for rel, text in files.items():
        if rel.startswith(CHECK_DIRECTORY):
            continue
        for lin in source_text.sections(text):
            parts = reading.titles(lin)
            if parts[-1] == CHECK_REFERENCE or rel + reading.MARK + lin in covered:
                continue
            if not any((rel, reading.MARK.join(parts[:k])) in named for k in range(1, len(parts) + 1)):
                found.append((checks_records.COVERAGE_RULE, rel, 0, f"no check or step names § {lin}"))
    return found


def ignored_findings(scope):
    """Each working file the working-files table names is ignored by a line of .gitignore
    naming it or a directory holding it, and un-ignored by none. A line ending in a slash
    names a directory only, as git reads it."""
    return ignore_rules(scope.root)


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def ignore_rules(root):
    """Run Git on the supplied ignore rules, including when the file checks can be reused."""
    wf = checks_citations.in_place(root, checks_records.WORKING_FILES)
    table = checks_citations.first_table(source_text.read(wf), "Kinds of Working File", project_scope.WORKING_FILES_COLUMN) if wf.exists() else None
    if table is None:
        return [(checks_records.WORKING_FILES_RULE, checks_records.WORKING_FILES, 0, "no table of working files to check")]
    gi = root / ".gitignore"
    paths = [match[1] for row in table[1] if row and (match := re.match(r"`([^`]+)`", row[0]))]
    if not paths:
        return [(checks_records.WORKING_FILES_RULE, checks_records.WORKING_FILES, 0, "the table of working files names no path to check")]
    # A snapshot or a fixture may have no Git worktree. Check only the root ignore
    # text supplied by that tree, independent of checkout, index, templates and user configuration.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    with tempfile.TemporaryDirectory() as folder:
        def git(args, **kwargs):
            return subprocess.run(["git", "-c", "core.excludesFile=" + os.devnull, *args],
                                  cwd=folder, env=env, capture_output=True, **kwargs)

        try:
            git(["init", "--quiet", "--template="], check=True)
            if gi.exists():
                # its line endings as read: git takes a blank line ending in a carriage return for a pattern
                (Path(folder) / ".gitignore").write_text(source_text.read(gi), encoding="utf-8", newline="\n")
            result = git(["check-ignore", "--no-index", "--stdin", "-z"],
                         input=b"\0".join(os.fsencode(path) for path in paths) + b"\0")
            if result.returncode not in (0, 1):
                raise OSError(result.stderr.decode(errors="replace").strip())
        except (OSError, subprocess.CalledProcessError) as error:
            return [(checks_records.WORKING_FILES_RULE, ".gitignore", 0, f"cannot verify working-file ignore rules: {error}")]
    ignored = {os.fsdecode(path) for path in result.stdout.split(b"\0") if path}
    return [(checks_records.WORKING_FILES_RULE, ".gitignore", 0, f"a working file is not ignored: {path}")
            for path in paths if path not in ignored]
STYLE_RULE_DIR = "specs/methodology/spec-style/"
FINISHED_STYLE_FILE = STYLE_RULE_DIR + "what-a-finished-spec-reads-like.md"
RESIDUE_PATTERNS = "What a Finished Spec Reads Like § Drafting Residue Patterns"
CLEAR_PROSE_FILE = STYLE_RULE_DIR + "clear-prose.md"


def style_phrases(root):
    """-> a pattern of the phrases the finished style's drafting residue patterns quote, the one list of them, or
    None where it cannot be read. A commit made before the patterns were records is read by the table it held."""
    f = checks_citations.in_place(root, FINISHED_STYLE_FILE)
    patterns = project_scope.section_records(source_text.read(f), RESIDUE_PATTERNS) if f.exists() else None
    quoting = [values.get("Phrases", "") for values, _ in patterns or []]
    if patterns is None and type(root) is source_text.CommitTree and f.exists():
        header, rows = checks_citations.first_table(source_text.read(f), "What a Finished Spec Reads Like", "Example") or ([], [])
        quoting = [dict(zip(header, row)).get("Example", "") for row in rows]
    phrases = {q.strip(" ,.") for held in quoting for q in re.findall(r'"([^"]+)"', held)}
    phrases = sorted((p for p in phrases if p), key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(map(re.escape, phrases)) + r")\b", re.I) if phrases else None

# A sentence long enough, and chained enough, that it may need a second read: a candidate for
# the reading of Clear Prose, never a finding.
LONG_SENTENCE_WORDS, LONG_SENTENCE_MARKS = 40, 6
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?=[A-Z*`(\"])")

# A path into the application specs, which in the canon may be an example drawn from inside the house: a candidate for
# the reading of Clear Prose, never a finding. The files every project's application specs hold, by the methodology's
# own rules, and paths written as examples, are no candidates.
APPLICATION_PATH = re.compile(r"specs/application/[\w./-]+\.md")

# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
# @canon-spec: specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail
# @canon-spec: specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure
# @canon-spec: specs/methodology/spec-placement/technical-stack.md § The Technical Stack
GENERIC_APPLICATION_FILES = {"specs/application/index.md", "specs/application/product/index.md",
                             "specs/application/product/architecture.md", "specs/application/technical/index.md",
                             "specs/application/technical/architecture.md", "specs/application/technical/stack.md",
                             "specs/application/technical/environments.md",
                             "specs/application/technical/project-structure.md"}
EXAMPLE_PATH = re.compile(r"/example[\w-]*(?:/|\.md$)")


def application_paths(text):
    """-> (line, path) for each path into the application specs naming a file of a project's
    own, fenced blocks included, since an example is often fenced."""
    for n, line in enumerate(text.split("\n"), 1):
        for m in APPLICATION_PATH.finditer(line):
            path = m.group(0)
            if path not in GENERIC_APPLICATION_FILES and not EXAMPLE_PATH.search(path):
                yield n, path


def prose_sentences(text):
    """-> (line, sentence as written, sentence masked) for each sentence of prose; headings, tables and
    fenced blocks aside. Inline code is masked at its own length, so a sentence is cut from the line
    as written; the masked sentence also hides quoted text, which a rule quoting a pattern holds."""
    stands = reading.lines(text)
    for n, line in enumerate(source_text.strip_fences(text).split("\n"), 1):
        if not line.strip() or stands[n - 1].kind in checks_records.NOT_PROSE or line.lstrip().startswith("---"):
            continue
        masked = modeling.CODE_SPAN.sub(lambda m: "X" * len(m.group(0)), line)
        hidden = QUOTED.sub(lambda q: "Q" * len(q.group(0)), masked)
        start = 0
        for m in list(SENTENCE_BREAK.finditer(masked)) + [None]:
            end = m.start() if m else len(masked)
            yield n, line[start:end], hidden[start:end]
            start = m.end() if m else end


def words_of(sentence):
    """-> the words of a sentence: a word holds a letter or a digit, so a dash or a list marker is none."""
    return [w for w in sentence.split() if re.search(r"[A-Za-z0-9]", w)]


def long_sentences(text):
    """-> (line, sentence) for each sentence of prose over LONG_SENTENCE_WORDS words holding
    LONG_SENTENCE_MARKS or more commas, semicolons and colons; inline code counts as one word whose
    marks are not counted."""
    for n, s, _ in prose_sentences(text):
        code = code_masked(s)
        if len(words_of(code)) > LONG_SENTENCE_WORDS and len(re.findall(r"[,;:]", code)) >= LONG_SENTENCE_MARKS:
            yield n, s

# The words and the constructions Clear Prose has a reader test: candidates for its reading, never
# findings, since a word or a construction stays wherever it is natural and adds real value to its
# sentence. The words are an editorial list, read from the section's tables at run time, as the canon
# has such a list read.
QUOTED = re.compile(r'"[^"\n]*"')

# The tables' names are a copy, since a table renamed would leave its words unread; --check-scope
# reports a name the section no longer holds.
# @canon-spec: specs/methodology/spec-style/clear-prose.md § Clear Prose
VOICE_TABLES = ("Emphasis Words", "Generic Terms")

# The script's own search terms for the constructions Clear Prose names, no copy of a list the canon
# holds: a construction they miss is the reading audit's to find.
SENTENCE_PATTERNS = (
    ("a comma that may splice two statements", re.compile(r",\s+(?:it is|there is|this is)\b", re.I)),
    ("a contrast that may say what a thing is not", re.compile(r",\s+not\b|\brather than\b|\bnot just\b", re.I)),
    ("a clause that may trail a finished sentence", re.compile(r",\s+(?:meaning|ensuring|making|allowing|leaving|giving|save|unlike)\b[^,;:]*[.!?]?\s*$", re.I)),
    ("a reason that may want a sentence of its own", re.compile(r",\s+(?:so|since|because)\b[^,;:]*[.!?]?\s*$", re.I)),
    ("a chain of its", re.compile(r"(?:\bits\b.*){3}|(?:\b(?:its own|itself)\b.*){2}", re.I)),
    ("never and always in one sentence", re.compile(r"^(?=.*\bnever\b)(?=.*\balways\b)", re.I)),
    ("a contraction", re.compile(r"\b\w+(?:n't|'re|'ve|'ll|'m|'d)\b|\b(?:it|that|there|what|here|who|let)'s\b", re.I)),
    ("a curly quotation mark", re.compile("[“”‘’]")),
)

# A sentence's long constructions are read only where the sentence is long.
LONG_ONLY = {"a reason that may want a sentence of its own"}

# A paragraph of long sentences with no short one between: the script's own measure, which the pilot tunes.
RHYTHM_SENTENCES, RHYTHM_MEAN, RHYTHM_SHORT = 3, 30, 15


def clear_prose(root):
    """-> the text of the Clear Prose section, or "" where it is missing."""
    f = checks_citations.in_place(root, CLEAR_PROSE_FILE)
    return (source_text.section_at_level(source_text.read(f), "Clear Prose") or "") if f.exists() else ""


# @canon-spec: specs/methodology/spec-style/clear-prose.md § Clear Prose
def voice_table_findings(scope):
    """-> a finding for each table VOICE_TABLES names that the Clear Prose section does not hold."""
    root = scope.root
    if CLEAR_PROSE_FILE not in scope.known:
        return []
    held = voice_tables(root)
    return [("spec-style/clear-prose.md § Clear Prose", CLEAR_PROSE_FILE, 0,
             f"no table named {t}, which the script reads its words from") for t in VOICE_TABLES if t not in held]


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
def voice_tables(root):
    """-> {name: table} of the tables VOICE_TABLES names that the Clear Prose section holds."""
    return {t["name"]: t for tables in modeling.basic_tables(clear_prose(root)).values() for t in tables if t["name"] in VOICE_TABLES}


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def voice_terms(root):
    """-> a pattern of the terms the tables VOICE_TABLES name in the Clear Prose section, a term matched with a plain
    ending, or None."""
    terms = []
    for table in voice_tables(root).values():
        k = table["header"].index(table["key"][0]) if table["key"] and table["key"][0] in table["header"] else 0
        terms += [cells[k] for _, cells in table["rows"] if k < len(cells) and cells[k]]
    terms = sorted(set(terms), key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(term_forms(t) for t in terms) + r")\b", re.I) if terms else None


def term_forms(term):
    """-> a pattern of a term's plain forms: its first word with an ending, a final "e" dropped
    before "-ing" and "-ed", and a final "s" of a verb phrase's first word dropped first, as
    "serves as" reads "serving as"; the rest of a phrase as written."""
    first, _, rest = term.partition(" ")
    stem = first[:-1] if rest and first.endswith("s") else first
    forms = [re.escape(stem) + r"(?:s|es|ly|d|ed|ing)?"]
    if stem.endswith("e"):
        forms.append(re.escape(stem[:-1]) + r"(?:ing|ed)")
    head = "(?:" + "|".join(forms) + ")"
    return head + ((r"\s+" + re.escape(rest)) if rest else "")


def voice_files(root):
    """-> the files the Finished style audit reads for Clear Prose: the specs, the documentation and
    both files of agent instructions; the skills are Skill form's to read for it."""
    return [f for f in project_files.md_files(root) if not f.relative_to(root).as_posix().startswith(".ai/")]


def citation_spans(sentence):
    """-> the match of each code span of a sentence that holds a Spec of Record address of a section or of a Markdown file."""
    held = ((m, reading.parse_citation(m.group(2))) for m in reading.SPAN.finditer(sentence))
    return [m for m, cited in held if cited and (cited.lineage or cited.file.endswith(".md"))]


def inside_clause(before, after):
    """-> whether a Spec of Record address sits inside its clause: it neither closes the clause, nor stands in parentheses, nor opens
    its sentence, a lead-in or a list marker before it, nor follows "as", a few words between them at most."""
    closes = re.match(r"\s*\)?\s*(?:[.;:,!?]|$)", after)
    enclosed = before.count("(") > before.count(")")
    opens = re.fullmatch(r"\s*(?:[-*]\s+|\d+\.\s+)?(?:\*\*[^*]*\*\*\s*)?", before)
    named = re.search(r"\bas\s+(?:[\w-]+\s+){0,3}$", before, re.I)
    return not (closes or enclosed or opens or named)


def code_masked(s):
    """-> a sentence with its inline code masked, so code counts as one word."""
    return modeling.CODE_SPAN.sub(lambda m: "X" * len(m.group(0)), s)


def paragraphs(text):
    """-> (first line, [words in each sentence], semicolons) for each paragraph of prose: lines
    between blank lines, a list item, a heading, a table, a field and a fenced block each ending one;
    inline code and quoted text hold no semicolon counted."""
    lines = source_text.strip_fences(text).split("\n")
    stands = reading.lines(text)
    cur, first = [], 0
    for n, line in enumerate(lines + [""], 1):
        stripped = line.lstrip()
        kind = stands[n - 1].kind if n <= len(stands) else reading.BLANK
        prose = stripped and kind not in checks_records.NOT_PROSE and kind != reading.LIST_ITEM and not stripped.startswith(("---", "> ")) \
            and not re.match(r"^\*\*[^*]+:\*\*", stripped)
        if prose:
            first = first or n
            cur.append(line)
            continue
        if cur:
            sentences = list(prose_sentences("\n".join(cur)))
            lengths = [len(words_of(code_masked(s))) for _, s, _ in sentences if words_of(code_masked(s))]
            yield first, lengths, sum(masked.count(";") for _, _, masked in sentences)
        cur, first = [], 0
VENDOR_NAMES = re.compile(r"\b(Claude|Anthropic|OpenAI|Codex|GPT|Copilot|Cursor|Gemini)\b|CLAUDE\.md|\.claude/|\.cursor/")

# A definition's other full names are its trailing sentence, "Also called X." or "Also called
# X, Y.", optional; a term's abbreviation is in its own column.
OTHER_NAMES = re.compile(r'(?:\s*Also called ([^.]+)\.)?\s*$')
BARE_TERM = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ,'-]*$")

# @canon-spec: specs/methodology/glossary/writing-an-entry.md § Writing an Entry
BARE_ABBREVIATION = re.compile(r"[A-Za-z0-9]+")
TABLE_RULE = re.compile(r'^\|[\s|:-]+\|$', re.M)


def glossary_terms(root):
    """-> (header, [(line, term, abbreviation, other names, definition, where the other names
    start, cells)]), or None when there is no glossary."""
    g = root / checks_records.GLOSSARY
    if not g.exists():
        return None
    rows, header = [], None
    for row in reading.lines(source_text.read(g)):
        if row.kind != reading.TABLE or TABLE_RULE.match(row.text):
            continue
        n, cells = row.number, modeling.cells(row.text)
        if header is None:
            header = cells
            continue
        term, abbreviation, definition = cells[0], (cells[1] if len(cells) > 2 else ""), "|".join(cells[2:])
        m = OTHER_NAMES.search(definition)
        others = ([abbreviation] if abbreviation else []) + \
                 ([x.strip() for x in m.group(1).split(",")] if m.group(1) else [])
        rows.append((n, term, abbreviation, others, definition, m.start(), len(cells)))
    return header, rows
