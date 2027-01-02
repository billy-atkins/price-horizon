"""Records for spec checks."""

import modeling
import source_text
import layout
import re
import reading

LINK_RULE = "sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Reference's Link"
WRITING_A_REFERENCE = "sourcing-and-citation/writing-a-reference.md § Writing a Reference"
ALLOWED = "sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed"
TITLING = "sourcing-and-citation/titling-a-heading.md § Titling a Heading"
SCENARIOS = "acceptance-scenarios.md § Acceptance Scenarios"
TECHNICAL_FILES = "spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability"
WHERE_A_FILE_GOES = "spec-placement/where-a-file-goes.md § Where a File Goes"
AUTHORING = "specs/methodology/skills/authoring-a-skill.md § Authoring a Skill"
SCOPE_TREE = source_text.SCOPE_TREE_HOME
SPECS_AGENTS = "specs/AGENTS.md"

# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
SPECS_ARCHITECTURE = "specs/architecture.md"  # in the agents layer, with the specs' entry point
GLOSSARY = "specs/methodology/glossary/glossary.md"
GLOSSARY_RULE = "glossary/writing-an-entry.md § Writing an Entry"
ABBREVIATION_RULE = "glossary/using-an-abbreviation.md § Using an Abbreviation"
RECORDED_ABBREVIATION = re.compile(r"\(abbreviated ([^)]*)\)")

# the text a diagram shows its reader: a node's label, an edge's label, a quoted string
DIAGRAM_LABEL = re.compile(r'\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|"[^"]*"|\|[^|]*\|')
COVERAGE_RULE = "scope/rules-and-skills.md § Rules and Skills § What Covers a Section"

# @canon-spec: specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Checks a Rule
# the file whose rules the checks reading the code enforce, every other file's being the specification audit's
CODE_RULES = "specs/methodology/code.md"

# the records naming each section stating operating rules, and where they stand
LEDGER = "specs/methodology/scope/rules-and-skills.md"
SKIPPED_STEP_HOME = LEDGER + " § Rules and Skills § Skipped Step"
SKIPPED_STEPS_AT = "Rules and Skills § Skipped Steps"
DIAGRAMS_RULE = "diagrams.md § Diagrams"
IMAGE = re.compile(r"!\[[^\]]*\][(\[]|<img\b", re.I)
WORKING_FILES = "specs/methodology/working-files/kinds-of-working-file.md"
REGISTER = "specs/methodology/external-references.md"
WORKING_FILES_RULE = WORKING_FILES + " § Kinds of Working File"
SCRIPT_SUFFIXES = {".py", ".ps1", ".sh"}

# the name the tests' code is listed under where code is listed by the skill holding it: it is a file of the
# skills and belongs to none of them, so nothing it cites counts as a skill's unit carrying a check out
TESTS_CODE = "tests"

# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
LAYER = {"methodology": "specs/methodology/", "product": "specs/application/product/",
         "technical": "specs/application/technical/"}
CITATION = modeling.CITATION  # the form written once, in constructs, which its construct checks read too

# what a check of prose leaves aside by where a line stands, as the one reading gives it
NOT_PROSE = (reading.HEADING, reading.TABLE, reading.THEMATIC_BREAK)

# The rule of ordinals and counts. The findings are the forms a pattern decides alone.
ORDINALS_RULE = "spec-style/ordinals-and-counts.md § Ordinals and Counts"
NUMBERED_LEAD_IN = re.compile(r'^\*\*\d+[.)]\s')
NUMBERED_ITEM = re.compile(r'^\s*\d+[.)]\s')

# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
WORKING_FILE = re.compile(r'\.ai/(?:plans\b|follow-ups\.md|tmp\b)')
WORKING_FILES_HOME = "specs/methodology/working-files/"

# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
# the types whose records' Impacts each carry a reference to a section
IMPACTS_CITED = ("specs/methodology/spec-placement/open-question.md § Open Question",)

# The rule of fields: every key a form declares, and where that form places it.
FIELDS = "modeling-constructs.md § Fields"

# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
NESTED = "modeling-constructs.md § Fields § A Nested Construct"

# the rule of a Basic Table: its headers, its Reference Key and its rows
TABLES = "modeling-constructs.md § Constructs § Basic Table"
MAPPING = "sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard"

# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
# the kinds of a departure's reason, in their order: the one copy, held to the mapping's Departs For row by
# mapping_rule_findings
DEPARTS_FOR = ("the standard's gap", "the canon's form", "no need yet")

# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
# the environments document, one file or a folder named for it
ENVIRONMENTS = "specs/application/technical/environments.md"
ENVIRONMENTS_FOLDER = ENVIRONMENTS.removesuffix(".md") + "/"

# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
# the closed set of an environment's kinds
KINDS = ("local", "integration", "shared", "production")

# bold marks only a field or a lead-in label, both opening a line, and italic, the one emphasis,
# never opens one.
BOLD_SPAN = re.compile(r'\*\*(.+?)\*\*')

# a line's opening skips indentation, a quote marker, and a list marker: -, *, + or a number
LIST_OR_QUOTE = r'\s*(?:>\s*)*(?:(?:[-*+]|\d+[.)])\s+)?'
LINE_OPENING = re.compile(r'^' + LIST_OR_QUOTE + r'$')
ITALIC_OPENING = re.compile(r'^' + LIST_OR_QUOTE + r'\*(?!\*)\S')
ODD_EMPHASIS = re.compile(r'\*\*\*|__[^_\s][^_]*__')
BOLD_LEAD_INS = "spec-style/markdown.md § Bold Lead-ins"
CLEAR_PROSE = "spec-style/clear-prose.md § Clear Prose"
EMPHASIS = "spec-style/markdown.md § Emphasis"
LITERAL_TEXT = "spec-style/markdown.md § Literal Text"

# The candidates are likely places, not decisions: a reading audit judges each one.
_NUM = (r"(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
        r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|"
        r"seventy|eighty|ninety|hundred|thousand|dozen)")
_UNIT = r"(?:%|percent|ms|seconds?|minutes?|hours?|days?|weeks?|months?|quarters?|years?)"
CANDIDATE = [
    # "the four roles", "all five drivers", "one of the three": a count of a list. A bare
    # "the two" names a pair, which the rule keeps, so it is not listed.
    ("count of a list", re.compile(
        rf"\b(?:all|each of the|any of the|none of the|one of the|of the|these|those|its|their|the)"
        rf"\s+(?!two\b){_NUM}\b(?!\s*{_UNIT})", re.I)),
    # "Two traps worth checking", "Three shapes": a count opening a sentence or lead-in.
    ("count opening a sentence", re.compile(rf"(?:^|[.!?:]\s+|\*\*|\|\s*){_NUM}\b", re.I)),
    # "eighty broken citations", "three config.yaml files": a count of things.
    ("count of things", re.compile(
        rf"\b(?!two\b){_NUM}\s+(?!{_UNIT}\b)(?:[\w.`-]+\s+){{0,2}}?[\w.`-]*[a-z]s\b", re.I)),
    ("digit count", re.compile(
        rf"(?<![\w.$§-])(?<!step )(?<!steps )\d+\s+(?!{_UNIT}\b)[a-z][a-z-]*s\b|\b\d+-way\b|#\d+\b", re.I)),
    ("ordinal", re.compile(
        r"\b(?:second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|"
        r"latter|former)\b|\b\d+(?:st|nd|rd|th)\b|\bthe (?:first|last)\s+(?:two|three|of|one)\b",
        re.I)),
    ("positional reference", re.compile(r"\b(?:item|finding|change|question|row)\s+\d+\b", re.I)),
    # "the closing sentence", "that last part": a position in a passage named by word.
    ("position word", re.compile(
        r"\b(?:opening|closing|final|last|first|penultimate)\s+(?:sentence|paragraph|clause|"
        r"part|bullet|row|column|line|entry|item|point|section|step)s?\b", re.I)),
]
NUMBERED_COMMENT = re.compile(r'^\s*(?:#\s*)?\d+[.)]\s')


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_scripts(root):
    """-> each file of code kept under the tests' folder that is no fixture file, in its paths' order: the tests'
    code and what every test is handed, which the checks of the skills' code reach as they reach
    the code the skills share."""
    base = root / source_text.TESTS
    return sorted(f for f in base.rglob("*") if f.suffix in SCRIPT_SUFFIXES and "__pycache__" not in f.parts
                  and source_text.durable_kind(f.relative_to(root).as_posix()) == source_text.OPERATIVE) if base.is_dir() else []


def in_environments(r):
    """Whether `r` is a file of the environments document, its one file or a file of the folder named for it."""
    return r == ENVIRONMENTS or r.startswith(ENVIRONMENTS_FOLDER)


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def unnamed_record_sections(r, body):
    """The lineage of each section of file `r` holding a Records field whose title is the Plural Name of no type
    whose records may sit there."""
    live = source_text.strip_fences(body).split("\n")
    return {lineage for lineage, (h, end) in source_text.sections(body).items()
            if not modeling.type_of(reading.leaf(lineage), r) and any(_records_key(l) for l in live[h + 1:end])}


def _records_key(line):
    f = modeling.opens_key(line)
    return f is not None and f["key"] == "Records" and not f["indent"]


# @canon-spec: specs/methodology/spec-style/markdown.md § Markdown
def record_findings(r, body, found):
    """Each record section in a file: its shape, its type's fields, and its placement, each nested record checked
    against the type its field cites; a fenced block whose info string is `markdown` is read as the Markdown it holds,
    its record sections checked against the types the block declares and the canon's."""
    _record_findings(r, body, found, r, 0)
    for start, _, inner in layout.markdown_blocks(body):
        _record_findings(modeling.block_path(r, start), inner, found, r, start + 1)


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference
# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
def _record_findings(host, body, found, r, offset):
    """The record sections of `body`, read by the path `host`, a fenced block's own among them, each finding reported
    in file `r` at the body's line plus `offset`."""
    lines = body.split("\n")
    live = source_text.strip_fences(body).split("\n")

    def at(i):
        return i + 1 + offset
    for lineage in unnamed_record_sections(host, body):
        found.append((modeling.RECORD_FORM, r, at(source_text.sections(body)[lineage][0]), f"a record section titled with no declared type's Plural Name: {lineage.split(' § ')[-1]}"))
    for lineage in source_text.sections(body):
        title = reading.leaf(lineage)
        spec = modeling.type_of(title, host)
        if not spec or spec["home"] == f"{host} § {lineage}":
            continue  # no type's, or its type's own definition, titled with its Plural Name and reported at the declaration
        h, end = source_text.sections(body)[lineage]
        if spec.get("abstract"):
            # an abstract type holds no records of its own
            found.append((modeling.RECORD_FORM, r, at(h), f"a record section titled with an abstract type's Plural Name: {title}"))
            continue
        # the section fields its type declares, before its Records, read from the section's block through the one
        # reader of a block of fields
        first = next((i for i in range(h + 1, end) if modeling.opens_key(live[i]) and not modeling.opens_key(live[i])["indent"]), None)
        block = modeling.read_block(live, first, 0, end)[0] if first is not None else []
        given = [(f["key"], (modeling.value_of(f) if isinstance(modeling.value_of(f), str) else "").strip(), f["line"])
                 for f in block if f["key"] in spec["section_fields"]]
        for i in range(h + 1, end):
            mm = modeling.opens_key(live[i])
            if _records_key(live[i]):
                break
            if mm and not mm["indent"] and mm["key"] in modeling.FIELD_KEYS and mm["key"] not in spec["section_fields"] + ["Diagrams", "Records"]:
                found.append((spec["home"], r, at(i), f"a section field its type does not declare: {mm['key']}"))
        keys = [k for k, _, _ in given]
        if keys != [f for f in spec["section_fields"] if f in keys]:
            found.append((spec["home"], r, at(h), modeling.block_refusal("a record section", keys, spec["section_fields"], noun="section field")))
        for f in spec["section_required"]:
            if f not in keys:
                found.append((spec["home"], r, at(h), f"a record section without the section field its type requires: {f}"))
        for k, v, i in given:
            if spec["section_defaults"].get(k) == v:
                found.append((spec["home"], r, at(i), f"the {k} field written at its default value, {v}"))
            if k in spec["section_values"] and v not in spec["section_values"][k]:
                found.append((spec["home"], r, at(i), f"the {k} field holds a value its type does not allow: {v}"))
        if spec["last_top_level"] and (reading.nested(lineage) or end != len(lines)):
            found.append((spec["home"], r, at(h), f"the {title} section is not its file's last top-level section"))
        records, problems = modeling.parse_records(body, lineage, spec["section_fields"])
        for rule, i, msg in problems:
            found.append((rule, r, at(i), msg))
        _check_records(records, spec, host, r, at, found, f"the {title} section")


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec: specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference
# @canon-spec: specs/methodology/spec-placement/open-question.md § Open Question
def _check_records(records, spec, host, r, at, found, collection):
    """Each record of one collection, a record section's own items or the records one field holds, against its type:
    its fields, their order, its required fields, its values, its identifying values and its unique fields, a construct
    nested beneath a field only where the field's Holds cites the rule of a nested construct, and each field holding
    records checked against the type it cites in turn."""
    home, names, given = spec["home"], set(), set()
    for rec in records:
        line = at(rec[0][2])
        if rec[0][0] is None:
            found.append((home, r, line, f"an item of {collection} that is no record of its type, opening with no field"))
            continue
        keys = [key for key, _, _ in rec]
        if keys[0] not in spec["fields"]:
            found.append((home, r, line, f"an item of {collection} that is no record of its type, opening with no field its type gives: {keys[0]}"))
            continue
        if keys != [f for f in spec["fields"] if f in keys] or any(k not in spec["fields"] for k in keys):
            found.append((home, r, line, modeling.block_refusal("a record", keys, spec["fields"], spec["required"])))
            continue
        missing = [f for f in spec["required"] if f not in keys]
        if missing:
            found.append((home, r, line, f"a record without the field its type requires: {', '.join(missing)}"))
            continue
        # a construct nested beneath a field whose Holds cites the rule of a nested construct alone
        for key, block in getattr(rec, "constructs", {}).items():
            if key not in spec.get("nested", ()):
                found.append((NESTED, r, at(block["line"]), f"a construct nested beneath a field whose Holds does not cite {NESTED}: {key}"))
        values = {key: value for key, value, _ in rec}
        for key, value in values.items():
            if key in spec["holds"]:
                held, many = spec["holds"][key]
                if not isinstance(value, list):
                    found.append((home, r, line, f"a field holding records whose value is no list of records: {key}"))
                    continue
                if not many and len(value) > 1:
                    found.append((home, r, line, f"a field holding one record holding more than one item: {key}"))
                held_spec = modeling.type_of(held, host)
                if held_spec:
                    _check_records(value, held_spec, host, r, at, found, f"the {key} field")
                continue
            if isinstance(value, list):
                found.append((home, r, line, f"the {key} field holds records where its Values hold none"))
                continue
            if spec["defaults"].get(key) == value:
                found.append((home, r, line, f"the {key} field written at its default value, {value}"))
            if key in spec["values"] and value not in spec["values"][key]:
                found.append((home, r, line, f"the {key} field holds a value its type does not allow: {value}"))
            # resolved in the file declaring the field, where its citation is written
            origin = spec.get("origin", {}).get(key)
            members = modeling.closed_set(source_text.strip_fences(modeling.DECLARATION_TEXTS[origin]), spec["cited"][key], origin) if key in spec["cited"] and origin in modeling.DECLARATION_TEXTS else None
            if members is not None and value not in members:
                found.append((home, r, line, f"the {key} field holds a value its closed set does not: {value}"))
        for key in spec["identifying"]:
            if not values.get(key):
                found.append((modeling.RECORD_FORM, r, line, f"an identifying value left blank: {key}"))
        ident = tuple(str(values.get(key, "")) for key in spec["identifying"])
        if ident in names:
            found.append((modeling.RECORD_FORM, r, line, f"two records of {collection} share their identifying values: {ident}"))
        names.add(ident)
        for key in [f for f in spec["unique"] if [f] != spec["identifying"]]:
            if values.get(key) and (key, str(values[key])) in given:
                found.append((modeling.RECORD_FORM, r, line, f"two records of {collection} share a value of {key}, a field unique on its own: {values[key]}"))
            given.add((key, str(values.get(key))))
        if spec["home"] in IMPACTS_CITED and "Impacts" in values and not CITATION.search(str(values["Impacts"])):
            found.append((home, r, line, "a record's Impacts carries no reference to a section"))


# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
def environment_findings(r, body, found, text_of=None):
    """Each environment's section opens with one Kind field from the closed set, on a line of its own, and holds no
    other; exactly one environment is local; and its tool and task tables carry the headers the rule sets.
    A document laid out as a folder is judged whole once, at its index file, which every folder holds, across each of
    its other files read in `text_of`."""
    if r == ENVIRONMENTS:
        files = {r: body}
    elif r == ENVIRONMENTS_FOLDER + "index.md":
        files = {p: b for p, b in (text_of or {}).items()
                 if p.startswith(ENVIRONMENTS_FOLDER) and not p.endswith("/index.md")}
    else:
        return
    rule = "spec-placement/environments.md § Environments"
    local = sum(_environments_in(p, b, found, rule) for p, b in sorted(files.items()))
    if local != 1:
        found.append((rule, r, 0, f"{local} environments are local, not exactly one"))


# @canon-spec: specs/methodology/spec-placement/environments.md § Environments
def _environments_in(r, body, found, rule):
    """One file's environments, checked -> how many are local: a file's top-level sections, or, in the document's one
    file where it has one top-level section, that section's children."""
    lines, stands, local, opening = body.split("\n"), reading.lines(body), 0, set()
    secs = sorted(source_text.sections(body).items(), key=lambda x: x[1][0])
    depth = 1 if r == ENVIRONMENTS and sum(not reading.nested(lin) for lin, _ in secs) == 1 else 0
    for lineage, (h, end) in secs:
        if lineage.count(reading.MARK) != depth:
            continue
        j = next((j for j in range(h + 1, end) if lines[j].strip()), None)
        f = modeling.opens_key(lines[j]) if j is not None else None
        mm = re.fullmatch(r"(\S+)", (f["value"] or "").strip()) if f and f["key"] == "Kind" and not f["indent"] else None
        if not mm or mm.group(1) not in KINDS or (j + 1 < end and lines[j + 1].strip()):
            found.append((rule, r, h + 1, "an environment does not open with a Kind field, on a line of its own, of local, integration, shared or production"))
            continue
        opening.add(j)
        local += mm.group(1) == "local"
    for i, line in enumerate(lines):
        if stands[i].fenced:
            continue
        if line.lstrip().startswith("**Kind:**") and i not in opening:
            found.append((rule, r, i + 1, "a Kind field other than the one opening an environment's section"))
        cells = modeling.cells(line) if stands[i].kind == reading.TABLE and not (i and stands[i - 1].kind == reading.TABLE) else []
        if cells[:1] == ["Tool"] and (cells[:3] != ["Tool", "Version", "Purpose"] or len(cells) < 4):
            found.append((rule, r, i + 1, "a tools table not headed Tool, Version and Purpose with at least one install column after them"))
        if cells[:1] == ["Task"] and cells not in (["Task", "Command", "Does"], ["Task", "Command", "Does", "Runs On"]):
            found.append((rule, r, i + 1, "a tasks table not headed Task, Command and Does, with Runs On after them where a task needs it"))
    return local
