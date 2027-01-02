"""Coverage for spec checks."""

import project_files
import project_scope
import record_checks
import source_text
import record_types
import re
import reading


# @canon-spec: specs/methodology/glossary/writing-an-entry.md § Writing an Entry
def glossary_findings(scope):
    """The glossary holds no reference and holds one table of bare terms, unique and sorted, each with
    its abbreviation in its own column and its definition ending with its other full names in the
    fixed form, none shared or equal to a term."""
    root = scope.root
    got = record_checks.glossary_terms(root)
    if got is None:
        return [(record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, 0, "the glossary is missing")]
    header, rows = got
    found, text = [], source_text.read((root / record_checks.GLOSSARY))
    for n in sorted({c.line for c in reading.citations(text) if c.stands_in != reading.FENCED and record_checks.names_a_place(c)}):
        found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, "the glossary holds no reference"))
    if header != ["Term", "Abbreviation", "Definition"]:
        found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, 0, "the table's header is not | Term | Abbreviation | Definition |"))
    if len(record_checks.TABLE_RULE.findall(text)) != 1:
        found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, 0, "the glossary does not hold exactly one table"))
    folded = [t.casefold() for _, t, _, _, _, _, _ in rows]
    if folded != sorted(folded):
        found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, 0, "the terms are not in sorted order"))
    owner = {}
    for n, term, abbreviation, others, definition, trail, width in rows:
        if width != 3:
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: a row holds a term, its abbreviation or none, and a definition, nothing else"))
        if abbreviation and not record_checks.BARE_ABBREVIATION.fullmatch(abbreviation):
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: not a bare abbreviation: {abbreviation}"))
        if not record_checks.BARE_TERM.match(term):
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"not a bare term: {term}"))
        if folded.count(term.casefold()) > 1 and [t for _, t, *_ in rows].count(term) == 1:
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"the term is listed twice: {term}"))
        if re.search(r'\bAbbreviated\b', definition):
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: an abbreviation goes in its Abbreviation column"))
        if re.search(r'\bAlso called\b', definition[:trail]):
            found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: other full names are the trailing sentence, Also called"))
        for o in others:
            k = o.casefold()
            if k in folded:
                found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: the other name {o} is a term"))
            elif owner.setdefault(k, term) != term:
                found.append((record_checks.GLOSSARY_RULE, record_checks.GLOSSARY, n, f"{term}: the other name {o} also belongs to {owner[k]}"))
    return found


# @canon-spec: specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation
def abbreviation_findings(scope):
    """An abbreviation inside the house, in the glossary's Abbreviation column or recorded in the application specs as
    "(abbreviated X)", is bare, is recorded once, and is used in no specification, documentation, file of agent
    instructions, skill, its scripts among it, or tests' code but where it is recorded."""
    root = scope.root
    got = record_checks.glossary_terms(root)
    names = [abbreviation for _, _, abbreviation, _, _, _, _ in got[1] if abbreviation] if got else []
    found = []
    app = sorted(project_files.indexed(root, "specs/application"))
    for f in app:
        for n, line in enumerate(source_text.read(f).split("\n"), 1):
            for m in record_checks.RECORDED_ABBREVIATION.finditer(line):
                if not record_checks.BARE_ABBREVIATION.fullmatch(m.group(1)):
                    found.append((record_checks.ABBREVIATION_RULE, f.relative_to(root).as_posix(), n,
                                  "not a bare abbreviation: " + m.group(1)))
                    continue
                if m.group(1) in names:
                    found.append((record_checks.ABBREVIATION_RULE, f.relative_to(root).as_posix(), n,
                                  "an abbreviation inside the house recorded a second time: " + m.group(1)))
                names.append(m.group(1))
    if not names:
        return found
    used = re.compile(r"(?<![A-Za-z0-9])(?:%s)s?(?![A-Za-z0-9])" % "|".join(re.escape(n) for n in sorted(set(names), key=len, reverse=True)), re.I)
    files = [p for p in project_files.md_files(root) if not p.relative_to(root).as_posix().startswith(".ai/")]
    for name in project_scope.skill_dirs(root):
        base = root / ".ai/skills" / name
        if base.is_dir():
            files += sorted(p for p in base.rglob("*") if p.suffix in {".md"} | record_checks.SCRIPT_SUFFIXES)
    files += record_checks.test_scripts(root)
    application = {p.relative_to(root).as_posix() for p in app}
    for f in files:
        rel = f.relative_to(root).as_posix()
        if not f.is_file():
            continue
        text = scope.text_of[rel] if rel in scope.text_of else source_text.read(f)
        # a fenced block is a Markdown file's; a script's text holds none
        fences = reading.blocks(text) if f.suffix == ".md" else ()
        for ln in reading.lines(text) if fences else [reading.Line(n, l, reading.TEXT, True, 0, None) for n, l in enumerate(text.split("\n"), 1)]:
            n, line = ln.number, ln.text
            held = fences[ln.block] if ln.fenced else None
            if held is not None and (n == held.opens or (held.closed and n == held.closes)):
                continue
            diagram = held is not None and held.word == "mermaid"
            if diagram:
                # a diagram's node ids are identifiers, not prose; only the text it shows is read
                line = " ".join(m.group(0) for m in record_checks.DIAGRAM_LABEL.finditer(line))
            if rel == record_checks.GLOSSARY and line.startswith("|"):
                # the Abbreviation column is where the methodology's are recorded
                cells = line.split("|")
                if len(cells) > 3:
                    line = "|".join(cells[:2] + [""] + cells[3:])
            if rel in application:
                line = record_checks.RECORDED_ABBREVIATION.sub("", line)
            for m in used.finditer(line):
                found.append((record_checks.ABBREVIATION_RULE, rel, n,
                              "an abbreviation inside the house, for people only; spell out its term: " + m.group(0)))
    return found

# the rule of citing from code: a comment line naming the tag, and the form it takes in a script, a comment of its
# own holding the tag, a colon, one space and a citation
CITING_FROM_CODE = "sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code"

# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
CANON_SPEC_TAG = reading.CANON_TAG

# a comment naming the tag anywhere on a line, a line of code's trailing one among them; then its form
CANON_SPEC = reading.CANON_TAGGED
CANON_SPEC_FORM = reading.CANON_ANNOTATION  # read by its `strict`, the annotation exactly as the canon writes it


def canon_spec_annotations(root):
    """Each line of a registered skill's scripts, the code the skills share or the tests' code naming the
    canon-spec tag -> [(the skill's directory name, or TESTS_CODE for the tests' code, the script's path, its
    1-based line, the line)], in the files' order and their lines'."""
    out = []
    for name in project_scope.skill_dirs(root):
        for f in sorted((root / ".ai/skills" / name).rglob("*")):
            if f.suffix not in record_checks.SCRIPT_SUFFIXES or "__pycache__" in f.parts:
                continue
            rel = f.relative_to(root).as_posix()
            out += [(name, rel, i, line) for i, line in project_scope.annotation_lines(source_text.read(f), rel, CANON_SPEC)]
    for f in record_checks.test_scripts(root):
        rel = f.relative_to(root).as_posix()
        out += [(record_checks.TESTS_CODE, rel, i, line)
                for i, line in project_scope.annotation_lines(source_text.read(f), rel, CANON_SPEC)]
    return out


def canon_named_findings(scope):
    """What the one unit reading a file for the canon named outside a spec annotation finds in each Python script of a
    registered skill and each module the skills share, handed on whole."""
    root = scope.root
    import code_checks
    canon, out = project_files.canon_files(root), []
    for name in project_scope.skill_dirs(root):
        for f in sorted((root / ".ai/skills" / name).rglob("*.py")):
            if "__pycache__" in f.parts:
                continue
            rel = f.relative_to(root).as_posix()
            out += [(CANON_NAMED, rel, n, "names the canon outside a spec annotation: " + line.strip())
                    for n, line in code_checks.canon_named_outside_an_annotation(rel, source_text.read(f), canon)]
    return out
CANON_NAMED = "rule-checks/citing-from-code.md § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]"


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code
def canon_spec_findings(scope):
    """Each canon-spec annotation in a registered skill's scripts, the code the skills share or the tests' code: in its
    form, citing the specs' entry point or a methodology file, or a section of one, that exists, a part it cites
    being a check's record, matching one record, and each run of them on consecutive lines sorted in plain character order."""
    root = scope.root
    out, run = [], []
    # The index walk already read most targets. An unindexed file can still be cited.
    targets = dict(scope.text_of)
    headings = dict(scope.lineage)
    checked = set()
    canon = project_scope.scope_folder(source_text.CORE_CANON)

    def has_target(path, lineage):
        if path not in targets:
            target = root / path
            if not target.is_file():
                return False
            if lineage:
                targets[path] = source_text.read(target)
                headings[path] = source_text.lineages(targets[path])
        return True

    annotations = canon_spec_annotations(root)
    for k, (_, rel, i, line) in enumerate(annotations):
        m = CANON_SPEC_FORM.strict(line)
        if not m:
            out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation not in its form: " + line.strip()))
        else:
            cite = m.group(1)
            run.append((i, cite))
            path, lineage, sel = source_text.parse_citation(cite, rel)
            if not (path == record_checks.SPECS_AGENTS or path.startswith(canon)) or not path.endswith(".md"):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing neither specs/AGENTS.md nor a methodology spec: " + cite))
            elif path.endswith("/index.md"):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing an index.md, never a citation target: " + cite))
            elif not has_target(path, lineage):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation naming no file: " + path))
            elif lineage and lineage not in headings[path]:
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation naming no heading: " + cite))
            elif sel is not None and (path, lineage, sel) not in checked:
                if (record_types.type_of(reading.leaf(lineage), path) or {}).get("home") not in record_checks.CHECK_HOMES:
                    out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing a part of a section that is no check's record: " + cite))
                else:
                    prior = len(out)
                    record_types.record_citation(sel, path, lineage, targets, rel, i, out)
                    if len(out) == prior:
                        checked.add((path, lineage, sel))
        # a run ends where the next annotation is not on the next line of the same script
        following = annotations[k + 1] if k + 1 < len(annotations) else None
        if not following or following[1] != rel or following[2] != i + 1:
            if run and [c for _, c in run] != sorted(c for _, c in run):
                out.append((CITING_FROM_CODE, rel, run[0][0], "canon-spec annotations not sorted in plain character order"))
            run = []
    return out

# the record of the check this script carries out over the Script Check records
SCRIPT_CHECK_CARRIED_OUT = "rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]"

# the record of the check holding a form template to its form; a placeholder, a token in braces; a
# field a template lays out, its key and its placeholder; a citation a placeholder holds, its file and its section; and
# a heading
FORM_TEMPLATE_RULE = "rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]"
PLACEHOLDER = re.compile(r"\{[^{}]*\}")
TEMPLATE_FIELD = re.compile(r"^\s*(?:- )?\*\*([^*]+):\*\*\s*(\{.*\})")


def placeholder_cites(text):
    """-> [(file, heading path)] for each address in the text's code spans naming a section of a spec or a skill file."""
    return [(c.file, c.path) for c in reading.citations(text)
            if c.lineage and c.file.endswith(".md") and c.file.startswith(("specs/", ".ai/skills/"))]


TEMPLATE_HEADING = re.compile(r"^#{1,6} \S")


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def _form_parts(root, path, lineage):
    """The parts a form's table of parts gives, in its order, each as a template lays it out, a heading or a field's key
    in bold, and the text of the section `lineage` of `path` holding the table -> ([part], text), or None where the
    section holds no such table. A table keyed by Part gives each as the first literal of its Heading or its Form cell;
    one keyed by Section gives level-two headings, and one keyed by Field gives fields."""
    f = root / path
    if not f.is_file():
        return None
    text = source_text.read(f)
    span = source_text.sections(text).get(lineage)
    if not span:
        return None
    held = "\n".join(text.split("\n")[span[0]:span[1]])
    table = record_types.table_holding(held, "Part")
    column = next((c for c in ("Heading", "Form") if table and table[0][0] == "Part" and c in table[0]), None)
    if column:
        k = table[0].index(column)
        literals = [re.search(r"`([^`]+)`", cells[k]) for cells in table[1] if k < len(cells)]
        return [m.group(1).strip() for m in literals if m], held
    for key, laid_out in (("Section", "## %s"), ("Field", "**%s:**")):
        for t in record_types.basic_tables(text).get(lineage, []):
            if t["key"] == [key]:
                k = t["header"].index(key)
                return [laid_out % cells[k].strip() for _, cells in t["rows"] if k < len(cells)], held
    return None
