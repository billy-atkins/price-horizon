"""Scope for spec checks."""

import project_files
import record_checks
import source_text
import constructs
import record_types
from . import _candidates as checks_candidates
import layout
import re
import reading
import spec_format


class Scope:
    """The scope a run of the audit reads once, and what a test hands a check in place of a folder of files: `root`, the
    files as a tree held in memory; `text_of`, each Markdown file in scope by its path, its references' links stripped;
    `known`, those paths; `lineage`, each one's headings by their lineage; `standards`, the registered standards'
    Names; and `blank_lines`, the Decision Table the blank-line check reads. Reading it runs the construct checks,
    whose setup the checks of a record, a field and a table read, the record types, facts and Reference Keys the specs
    declare, and keeps what they found in `construct_found` and what they warn of in `warned`. `files` maps each path
    to its text or its bytes, or is a commit's tree; `tracked`, the files version control tracks, is all of them where
    none is given."""

    def __init__(self, files, tracked=None):
        self.root = files if isinstance(files, source_text.CommitTree) else project_files.FileTree(files, tracked)
        self.text_of = project_files.spec_texts(self.root)
        self.known = set(self.text_of)
        self.lineage = {p: source_text.lineages(t) for p, t in self.text_of.items()}
        # the standards the scope's own register names, a table of the project's data read from the scope alone
        register = record_checks.in_place(self.root, record_checks.REGISTER)
        self.standards = {m["value"].strip() for l in (source_text.read(register).split("\n") if register.exists() else [])
                          for m in [record_types.FIELD_LINE.match(l)] if m and m["marker"] and m["key"] == "Name" and m["value"]}
        self.blank_lines = layout.rules()[0]
        self.tree = project_files.scope_tree(self.root)
        self.construct_found, self.warned, _ = constructs.run_checks(self.text_of)

    @classmethod
    def read_from(cls, root):
        """-> the scope of a folder's files read into memory once, or of a commit's tree as it is given."""
        root = source_text.as_root(root)
        return cls(root if isinstance(root, source_text.CommitTree) else project_files.FileTree.of_folder(root))


# The checks of one file: each takes a file's path and its text, its references' links stripped, and gives
# [(rule, line, message)].

def block_field_findings(path, text):
    """What the one reader of a block of fields finds wrong in the file, handed on whole."""
    return record_types.block_findings(text)


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
FORMATTING_RULE = "spec-style/formatting.md § Formatting § Formatting Rules"
# the rules whose corrections another check of the audit reports, by the same shared readers
REPORTED_ELSEWHERE = ("line-endings", "blank-lines", "field-breaks", "item-order")


# @canon-spec: specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules
def formatting_findings(path, text, scope):
    """What the formatter's own preview finds in a Markdown file the formatter takes, one of the specs: each
    correction due and each place it leaves as written. The check detects nothing itself, so it reports exactly what
    a correction would change. A correction another check of the audit reports is left to that check."""
    if not path.lower().endswith(".md") or source_text.SPECS not in scope.tree.scopes_of(path):
        return []
    elsewhere = {line for _, line, _ in record_types.block_findings(text)}
    return [(FORMATTING_RULE, line, message) for line, rule, message in spec_format.findings(text.encode("utf-8"))
            if rule not in REPORTED_ELSEWHERE and line not in elsewhere and "inside a Markdown example" not in message]


def _inline_blocks(text, *, include_indented=False):
    """Yield the opening line and text of each block in which inline delimiters can pair."""
    lines = text.split("\n")
    start = None
    for i, element in enumerate([*layout.elements(text), None]):
        code = element is not None and element.kind == layout.CODE_BLOCK
        if start is not None and (element is None or element.opens or element.kind == layout.TABLE or code):
            yield start + 1, "\n".join(lines[start:i])
            start = None
        if code:
            if include_indented and not element.fenced:
                yield i + 1, lines[i]
        elif element is not None and start is None:
            start = i


def _blank_span(match):
    """Erase a span's characters while preserving the physical lines of subsequent diagnostics."""
    return re.sub(r"[^\n]", " ", match.group(0))


# @canon-spec: specs/methodology/spec-style/markdown.md § Literal Text
def literal_text_findings(path, text):
    """Report a wide backtick run unless a correctly delimited Spec of Record address owns it."""
    if "``" not in text:
        return []
    found = []
    for first, block in _inline_blocks(text):
        remainder = constructs.CITATION.sub(lambda m: _blank_span(m) if checks_candidates._span_fits(m) else m.group(0), block)
        for number, line in enumerate(remainder.split("\n"), first):
            if "``" in line:
                found.append((record_checks.LITERAL_TEXT, number, "a run of backticks, where literal text opens and closes with one"))
    return found


def _prose(line):
    """-> a line with each code span blanked, since a code span is literal text and markup inside one is never bold
    or italic."""
    return constructs.CODE_SPAN.sub(lambda m: "x" * len(m.group(0)), line)


# @canon-spec: specs/methodology/modeling-constructs.md § Fields
# @canon-spec: specs/methodology/spec-style/clear-prose.md § Clear Prose
# @canon-spec: specs/methodology/spec-style/markdown.md § Bold Lead-ins
# @canon-spec: specs/methodology/spec-style/markdown.md § Emphasis
def bold_span_findings(path, text):
    """Every bold span opens a line and closes on a colon, a field in its form, or on a period or a question mark, a
    bold lead-in; bold italic and underscore bold are reported wherever they stand, and so is a dash serving as
    punctuation outside code."""
    found = []
    for i, line in enumerate(source_text.strip_fences(text).split("\n"), 1):
        prose = _prose(line)
        for m in record_checks.BOLD_SPAN.finditer(prose):
            if not record_checks.LINE_OPENING.match(prose[:m.start()]):
                found.append((record_checks.EMPHASIS, i, f"bold outside a line's opening: {line[m.start():m.end()][:60]}"))
            elif m.group(1).endswith(":") and not record_types.FIELD_LINE.match(line):
                found.append((record_checks.FIELDS, i, f"a field not in its form, its key in bold, then a space, any list marker a hyphen: {line[m.start():m.end() + 10][:60]}"))
            elif not m.group(1).endswith((":", ".", "?")):
                found.append((record_checks.BOLD_LEAD_INS, i, f"bold opening a line must close on a colon, period or question mark: {line[m.start():m.end()][:60]}"))
        if "—" in prose or "–" in prose:
            found.append((record_checks.CLEAR_PROSE, i, "an em dash or an en dash, where a sentence takes a period, a comma, a colon or parentheses"))
        if record_checks.ODD_EMPHASIS.search(prose):
            found.append((record_checks.EMPHASIS, i, "bold italic or underscore bold"))
    return found


# @canon-spec: specs/methodology/spec-style/markdown.md § Emphasis
def italic_opening_findings(path, text):
    """No line opens with italic, after any list marker, quote marker and indentation."""
    return [(record_checks.EMPHASIS, i, "a line opens with italic")
            for i, line in enumerate(source_text.strip_fences(text).split("\n"), 1) if record_checks.ITALIC_OPENING.match(_prose(line))]


# @canon-spec: specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts
def numbered_findings(path, text):
    """No bold lead-in and no list item carries a number."""
    found = []
    for i, line in enumerate(source_text.strip_fences(text).split("\n"), 1):
        if record_checks.NUMBERED_LEAD_IN.match(line):
            found.append((record_checks.ORDINALS_RULE, i, "bold lead-in carries a number"))
        elif record_checks.NUMBERED_ITEM.match(line):
            found.append((record_checks.ORDINALS_RULE, i, "list item carries a number"))
    return found


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
def working_file_named_findings(path, text):
    """No file of the specifications but a file of the working files' own document, and the specifications' agent
    instructions, names a working file."""
    if not path.startswith("specs/") or path.startswith(record_checks.WORKING_FILES_HOME) or path == record_checks.SPECS_AGENTS:
        return []
    return [(record_checks.ALLOWED, i, f"names a working file: {m.group(0)}")
            for i, line in enumerate(source_text.strip_fences(text).split("\n"), 1) for m in record_checks.WORKING_FILE.finditer(line)]


# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference
def loose_section_findings(path, text):
    """Report each physical line with a section sign outside its inline span."""
    if not reading.marked(text):
        return []
    return [(record_checks.WRITING_A_REFERENCE, number, "a § outside a backtick span")
            for first, block in _inline_blocks(text, include_indented=True)
            for number, line in enumerate(reading.SPAN.sub(_blank_span, block).split("\n"), first)
            if reading.marked(line)]


# @canon-spec: specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading
def heading_findings(path, text):
    """A heading carries no ordinal, no section sign and no bracket, and is unique among its siblings."""
    found, seen, stack = [], set(), []
    for lvl, title in source_text.headings(text):
        stack = stack[: lvl - 1] + [title]
        parent = reading.MARK.join(stack[:-1]) or "(file)"
        if re.match(r'^\d+[.)]\s', title):
            found.append((record_checks.TITLING, 0, f"heading carries an ordinal: {title}"))
        if reading.marked(title):
            found.append((record_checks.TITLING, 0, f"heading contains §: {title}"))
        if "[" in title:
            found.append((record_checks.TITLING, 0, f"heading contains [: {title}"))
        if (parent, title) in seen:
            found.append((record_checks.TITLING, 0, f"duplicate heading under {parent}: {title}"))
        seen.add((parent, title))
    return found


# @canon-spec: specs/methodology/acceptance-scenarios.md § Acceptance Scenarios
def scenario_findings(path, text):
    """A Test Scenarios section sits one level below its capability, and a file holding one holds a gherkin block;
    and every gherkin block's scenarios each carry a Given, a When and a Then."""
    found, hs = [], source_text.headings(text)
    for idx, (lvl, title) in enumerate(hs):
        if title != "Test Scenarios":
            continue
        prev = [h for h in hs[:idx] if h[0] < lvl]
        if not prev or prev[-1][0] != lvl - 1:
            found.append((record_checks.SCENARIOS, 0, "Test Scenarios is not exactly one level below its capability"))
        if not any(b.word == "gherkin" for b in reading.blocks(text)):
            found.append((record_checks.SCENARIOS, 0, "Test Scenarios section has no ```gherkin fence"))
    # A Given naming no role is not reported, since the words alone do not decide it: a scenario about system state has
    # no actor, and another may name its role in the Then.
    for fenced in reading.blocks(text):
        if fenced.word != "gherkin" or not fenced.closed:
            continue
        for chunk in re.split(r'^\s*Scenario:', fenced.content + "\n", flags=re.M)[1:]:
            title = chunk.split("\n", 1)[0].strip()[:48]
            for kw in ("Given", "When", "Then"):
                if not re.search(rf'^\s*{kw}\b', chunk, re.M):
                    found.append((record_checks.SCENARIOS, 0, f"scenario has no {kw}: {title}"))
    return found


# @canon-spec: specs/methodology/diagrams.md § Diagrams
def mermaid_flowchart_findings(path, text):
    """Every fenced mermaid block of the specifications declares a flowchart, read across the whole fence, since a
    diagram opens with a block of its configuration."""
    if not path.startswith("specs/"):
        return []
    return [(record_checks.DIAGRAMS_RULE, 0, "a mermaid block that does not declare flowchart")
            for b in reading.blocks(text) if b.word == "mermaid" and b.closed and not re.search(r'^\s*flowchart\b', b.content, re.M)]


# @canon-spec: specs/methodology/diagrams.md § Diagrams
def diagram_source_findings(path, text):
    """Every mermaid diagram of the specifications names its layout engine in its front matter, and a classDef stands
    before each class statement naming its class."""
    found = []
    for block in reading.blocks(text) if path.startswith("specs/") else ():
        if block.word != "mermaid" or not block.closed:
            continue
        lines = block.content.split("\n")
        ends = lines.index("---", 1) if lines[0] == "---" and "---" in lines[1:] else 0
        if not any(re.match(r"\s*layout:\s*\S", l) for l in lines[1:ends]):
            found.append((record_checks.DIAGRAMS_RULE, block.opens, "a diagram whose front matter names no layout engine"))
        styled = set()
        for n, line in enumerate(lines[ends:], block.opens + 1 + ends):
            defined = re.match(r"\s*classDef\s+([\w,-]+)\s", line)
            used = re.match(r"\s*class\s+\S.*\s([\w-]+)\s*;?\s*$", line)
            styled.update(defined.group(1).split(",") if defined else ())
            if used and used.group(1) not in styled:
                found.append((record_checks.DIAGRAMS_RULE, n, f"a class statement naming a class no classDef before it gives: {used.group(1)}"))
    return found
