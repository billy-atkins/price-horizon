"""The script checks and candidate functions of the specs, one copy of each, that the audit skill runs over the
complete scope and the design skill runs over a design's work. Every check enforces one stated rule and names it, so a
failure points at the rule rather than only at a line. Nothing here needs judgment.

A check reads the tree it is given as its root: the working tree, a pathlib.Path, or the last commit read through git
in memory, spec_text.CommitTree, the one reader both serve, so the checks run over either tree and write no file.
Standard library and the code the skills share only: constructs, the construct checks, with expressions; spec_text,
the reading of a spec's text and of a tree; record_types, the record types and facts the specs declare; layout; and
citation_links.
"""
import os
import posixpath
import re
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

import citation_links
import constructs
import layout
import reading
import spec_text
from record_types import (
    CONSTRUCT_KEYS, FACT_HOME, FIELD_KEYS, FIELD_LINE, KEY_VALUE, LAST_TOP_LEVEL, NAME_CITED, RECORD_FORM,
    TYPES, _TEXT_OF, basic_tables, block_findings, block_path, cited_value_findings, closed_set, closed_set_findings,
    _indent, construct_keys, declared_types, derive, nested_lines, opens_key, parse_records, part_citation, read_block, read_fact,
    is_form_template, read_for_records, record_citation, row_citation, type_of, value_of)
from spec_text import (
    REGISTRY, REGISTRY_RULE, SCOPE_HOME, headings, indexed, lineages, md_files, methodology_files, parse_citation, read, registry, resolve, scope_paths,
    sections, skill_dirs, strip_fences, tracked)


LINK_RULE = "sourcing-and-citation/writing-a-citation.md § Writing a Citation § A Citation's Link"
WRITING_A_CITATION = "sourcing-and-citation/writing-a-citation.md § Writing a Citation"
ALLOWED = "sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed"
TITLING = "sourcing-and-citation/titling-a-heading.md § Titling a Heading"
SCENARIOS = "acceptance-scenarios.md § Acceptance Scenarios"
TECHNICAL_FILES = "spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability"
WHERE_A_FILE_GOES = "spec-placement/where-a-file-goes.md § Where a File Goes"

# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
SCOPE_KINDS = {"Agent instructions", "Specs", "Skills", "Fixture files", "Documentation", "Working files", "Code"}
AUTHORING = "specs/methodology/skills/authoring-a-skill.md § Authoring a Skill"
SCOPE_TREE = "specs/methodology/scope/what-spec-of-record-governs.md"
SPECS_AGENTS = "specs/AGENTS.md"
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
SPECS_ARCHITECTURE = "specs/architecture.md"  # in the agents layer, with the specs' entry point
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
SPECS_MAIN = "specs/main.md"  # where specs/ holds one: in the agents layer too, a spec of the core canon
GLOSSARY = "specs/methodology/glossary/glossary.md"
GLOSSARY_RULE = "glossary/writing-an-entry.md § Writing an Entry"
ABBREVIATION_RULE = "glossary/using-an-abbreviation.md § Using an Abbreviation"
RECORDED_ABBREVIATION = re.compile(r"\(abbreviated ([^)]*)\)")
# the text a diagram shows its reader: a node's label, an edge's label, a quoted string
DIAGRAM_LABEL = re.compile(r'\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|"[^"]*"|\|[^|]*\|')
AUDIT_SKILL = ".ai/skills/audit-specs/SKILL.md"
CODE_CHECKS = ".ai/skills/verify-spec-implementation/SKILL.md"  # names the check enforcing each section of the canon's rules for code
COVERAGE_RULE = "scope/rules-and-skills.md § Rules and Skills"
# The table in the audit skill naming the audit reading each section stating rules:
# (section heading, the column naming the sections)
COVERAGE_TABLES = (("The audits", "Enforces"),)
# the records naming each section stating operating rules, and where they stand
LEDGER = "specs/methodology/scope/rules-and-skills.md"
SKIPPED_STEP_HOME = LEDGER + " § Rules and Skills § Skipped Step"
SKIPPED_STEPS_AT = "Rules and Skills § Skipped Steps"
DIAGRAMS_RULE = "modeling-constructs.md § Diagrams"
IMAGE = re.compile(r"!\[[^\]]*\][(\[]|<img\b", re.I)
WORKING_FILES = "specs/methodology/working-files/main.md"
REGISTER = "specs/methodology/external-references.md"
WORKING_FILES_RULE = "working-files.md § The Working Files"
SCRIPT_SUFFIXES = {".py", ".ps1", ".sh"}
# the name the kept tests' code is listed under where code is listed by the skill holding it: it is a file of the
# skills and belongs to none of them, so nothing it cites counts as a skill's unit carrying a check out
KEPT_TESTS_CODE = "kept tests"


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def kept_test_scripts(root):
    """-> each file of code kept under the kept tests' folder that is no fixture file, in its paths' order: the tests'
    code, the kept comparison and what every test is handed, which the checks of the skills' code reach as they reach
    the code the skills share."""
    import spec_text
    base = root / spec_text.KEPT_TESTS
    return sorted(f for f in base.rglob("*") if f.suffix in SCRIPT_SUFFIXES and "__pycache__" not in f.parts
                  and spec_text.durable_kind(f.relative_to(root).as_posix()) == spec_text.OPERATIVE) if base.is_dir() else []
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
LAYER = {"methodology": "specs/methodology/", "product": "specs/application/product/",
         "technical": "specs/application/technical/"}

CITATION = constructs.CITATION  # the form written once, in constructs, which its construct checks read too
# A whole file is a valid citation form and carries no section token, so CITATION
# never sees one. Only the direction check applies to it: naming a file in another
# layer is the same dependency whether or not a section is named. The span must
# resolve to a known file, so a passing mention of a directory is not read as one.
WHOLE_FILE = re.compile(r'`([\w./-]+\.md)`')
LOOSE_SECTION = re.compile(r'(?<!`)§')
# what a check of prose leaves aside by where a line stands, as the one reading gives it
NOT_PROSE = (reading.HEADING, reading.TABLE, reading.THEMATIC_BREAK)

# The rule of ordinals and counts. The findings are the forms a pattern decides alone.
ORDINALS_RULE = "spec-style/ordinals-and-counts.md § Ordinals and Counts"
NUMBERED_LEAD_IN = re.compile(r'^\*\*\d+[.)]\s')
NUMBERED_ITEM = re.compile(r'^\s*\d+[.)]\s')
# @canon-spec specs/methodology/working-files/main.md § The Working Files
WORKING_FILE = re.compile(r'\.ai/(?:plans\b|follow-ups\.md|tmp\b)')
WORKING_FILES_HOME = "specs/methodology/working-files/"

IMPACTS_CITED = ("specs/methodology/spec-placement/open-question.md § Open Question",)


# The rule of fields: every key a form declares, and where that form places it.
FIELDS = "modeling-constructs.md § Fields"
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
NESTED = "modeling-constructs.md § Fields § A Nested Construct"
# the rule of a Basic Table: its headers, its Reference Key and its rows
TABLES = "modeling-constructs.md § Constructs § Basic Table"
MAPPING = "sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard"
# @canon-spec specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
# the kinds of a departure's reason, in their order: the one copy, held to the mapping's Departs For row by
# mapping_rule_findings
DEPARTS_FOR = ("the standard's gap", "the canon's form", "no need yet")
# the environments document, one file or a folder named for it, and the closed set of kinds
ENVIRONMENTS = "specs/application/technical/environments.md"
ENVIRONMENTS_FOLDER = "specs/application/technical/environments/"


def in_environments(r):
    """Whether `r` is a file of the environments document, its one file or a file of the folder named for it."""
    return r == ENVIRONMENTS or r.startswith(ENVIRONMENTS_FOLDER)
# @canon-spec specs/methodology/spec-placement/environments.md § Environments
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


def unnamed_record_sections(r, body):
    """The lineage of each section of file `r` holding a Records field whose title is the Plural Name of no type
    whose records may sit there."""
    live = strip_fences(body).split("\n")
    return {lineage for lineage, (h, end) in sections(body).items()
            if not type_of(lineage.split(" § ")[-1], r) and any(_records_key(l) for l in live[h + 1:end])}


def _records_key(line):
    f = opens_key(line)
    return f is not None and f["key"] == "Records" and not f["indent"]


def record_findings(r, body, found):
    """Each record section in a file: its shape, its type's fields, and its placement, each nested record checked
    against the type its field cites; a fenced block whose info string is `markdown` is read as the Markdown it holds,
    its record sections checked against the types the block declares and the canon's."""
    _record_findings(r, body, found, r, 0)
    for start, _, inner in layout.markdown_blocks(body):
        _record_findings(block_path(r, start), inner, found, r, start + 1)


def _record_findings(host, body, found, r, offset):
    """The record sections of `body`, read by the path `host`, a fenced block's own among them, each finding reported
    in file `r` at the body's line plus `offset`."""
    lines = body.split("\n")
    live = strip_fences(body).split("\n")

    def at(i):
        return i + 1 + offset
    for lineage in unnamed_record_sections(host, body):
        found.append((RECORD_FORM, r, at(sections(body)[lineage][0]), f"a record section titled with no declared type's Plural Name: {lineage.split(' § ')[-1]}"))
    for lineage in sections(body):
        title = lineage.split(" § ")[-1]
        spec = type_of(title, host)
        if not spec or spec["home"] == f"{host} § {lineage}":
            continue  # no type's, or its type's own definition, titled with its Plural Name and reported at the declaration
        h, end = sections(body)[lineage]
        if spec.get("abstract"):
            # an abstract type holds no records of its own
            found.append((RECORD_FORM, r, at(h), f"a record section titled with an abstract type's Plural Name: {title}"))
            continue
        # the section fields its type declares, before its Records, read from the section's block through the one
        # reader of a block of fields
        first = next((i for i in range(h + 1, end) if opens_key(live[i]) and not opens_key(live[i])["indent"]), None)
        block = read_block(live, first, 0, end)[0] if first is not None else []
        given = [(f["key"], (value_of(f) if isinstance(value_of(f), str) else "").strip(), f["line"])
                 for f in block if f["key"] in spec["section_fields"]]
        for i in range(h + 1, end):
            mm = opens_key(live[i])
            if _records_key(live[i]):
                break
            if mm and not mm["indent"] and mm["key"] in FIELD_KEYS and mm["key"] not in spec["section_fields"] + ["Diagrams", "Records"]:
                found.append((spec["home"], r, at(i), f"a section field its type does not declare: {mm['key']}"))
        keys = [k for k, _, _ in given]
        if keys != [f for f in spec["section_fields"] if f in keys]:
            found.append((spec["home"], r, at(h), constructs.block_refusal("a record section", keys, spec["section_fields"], noun="section field")))
        for f in spec["section_required"]:
            if f not in keys:
                found.append((spec["home"], r, at(h), f"a record section without the section field its type requires: {f}"))
        for k, v, i in given:
            if spec["section_defaults"].get(k) == v:
                found.append((spec["home"], r, at(i), f"the {k} field written at its default value, {v}"))
            if k in spec["section_values"] and v not in spec["section_values"][k]:
                found.append((spec["home"], r, at(i), f"the {k} field holds a value its type does not allow: {v}"))
        # the last top-level section binds a document kept as one file, never the main file a folder's shared records
        # sit in
        if spec["last_top_level"] and not r.endswith("/main.md") and (" § " in lineage or end != len(lines)):
            found.append((spec["home"], r, at(h), f"the {title} section is not its file's last top-level section"))
        records, problems = parse_records(body, lineage, spec["section_fields"])
        for rule, i, msg in problems:
            found.append((rule, r, at(i), msg))
        _check_records(records, spec, host, r, at, found, f"the {title} section")


def _check_records(records, spec, host, r, at, found, scope):
    """Each record of one collection, a record section's own items or the records one field holds, against its type:
    its fields, their order, its required fields, its values, its identifying values and its unique fields, a construct
    nested beneath a field only where the field's Holds cites the rule of a nested construct, and each field holding
    records checked against the type it cites in turn."""
    home, names, given = spec["home"], set(), set()
    for rec in records:
        line = at(rec[0][2])
        if rec[0][0] is None:
            found.append((home, r, line, f"an item of {scope} that is no record of its type, opening with no field"))
            continue
        keys = [key for key, _, _ in rec]
        if keys[0] not in spec["fields"]:
            found.append((home, r, line, f"an item of {scope} that is no record of its type, opening with no field its type gives: {keys[0]}"))
            continue
        if keys != [f for f in spec["fields"] if f in keys] or any(k not in spec["fields"] for k in keys):
            found.append((home, r, line, constructs.block_refusal("a record", keys, spec["fields"], spec["required"])))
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
                held_spec = type_of(held, host)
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
            members = closed_set(strip_fences(_TEXT_OF[origin]), spec["cited"][key], origin) if key in spec["cited"] and origin in _TEXT_OF else None
            if members is not None and value not in members:
                found.append((home, r, line, f"the {key} field holds a value its closed set does not: {value}"))
        for key in spec["identifying"]:
            if not values.get(key):
                found.append((RECORD_FORM, r, line, f"an identifying value left blank: {key}"))
        ident = tuple(str(values.get(key, "")) for key in spec["identifying"])
        if ident in names:
            found.append((RECORD_FORM, r, line, f"two records of {scope} share their identifying values: {ident}"))
        names.add(ident)
        for key in [f for f in spec["unique"] if [f] != spec["identifying"]]:
            if values.get(key) and (key, str(values[key])) in given:
                found.append((RECORD_FORM, r, line, f"two records of {scope} share a value of {key}, a field unique on its own: {values[key]}"))
            given.add((key, str(values.get(key))))
        if spec["home"] in IMPACTS_CITED and "Impacts" in values and not CITATION.search(str(values["Impacts"])):
            found.append((home, r, line, "a record's Impacts carries no section citation"))



def environment_findings(r, body, found, text_of=None):
    """Each environment's section opens with one Kind field from the closed set, on a line of its own, and holds no
    other; exactly one environment is local; and its tool and task tables carry the headers the rule sets.
    A document laid out as a folder is judged whole once, at its index file, which every folder holds, across each of
    its other files read in `text_of`, its main file among them where it holds one."""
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


def _environments_in(r, body, found, rule):
    """One file's environments, checked -> how many are local: a file's top-level sections, or, in the document's one
    file or its main file where it has one top-level section, that section's children."""
    lines, local, opening = body.split("\n"), 0, set()
    secs = sorted(sections(body).items(), key=lambda x: x[1][0])
    whole = r == ENVIRONMENTS or r.endswith("/main.md")
    depth = 1 if whole and sum(" § " not in lin for lin, _ in secs) == 1 else 0
    for lineage, (h, end) in secs:
        if lineage.count(" § ") != depth:
            continue
        j = next((j for j in range(h + 1, end) if lines[j].strip()), None)
        f = opens_key(lines[j]) if j is not None else None
        mm = re.fullmatch(r"(\S+)", (f["value"] or "").strip()) if f and f["key"] == "Kind" and not f["indent"] else None
        if not mm or mm.group(1) not in KINDS or (j + 1 < end and lines[j + 1].strip()):
            found.append((rule, r, h + 1, "an environment does not open with a Kind field, on a line of its own, of local, integration, shared or production"))
            continue
        opening.add(j)
        local += mm.group(1) == "local"
    for i, line in enumerate(lines):
        if line.lstrip().startswith("**Kind:**") and i not in opening:
            found.append((rule, r, i + 1, "a Kind field other than the one opening an environment's section"))
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("| ") else []
        if cells[:1] == ["Tool"] and (cells[:3] != ["Tool", "Version", "Purpose"] or len(cells) < 4):
            found.append((rule, r, i + 1, "a tools table not headed Tool, Version and Purpose with at least one install column after them"))
        if cells[:1] == ["Task"] and cells not in (["Task", "Command", "Does"], ["Task", "Command", "Does", "Runs On"]):
            found.append((rule, r, i + 1, "a tasks table not headed Task, Command and Does, with Runs On after them where a task needs it"))
    return local


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# a word in a proper noun's own casing, a capital after a lowercase letter within the word, which a header keeps
OWN_CASING = re.compile(r"^[A-Za-z0-9]*[a-z][A-Z][A-Za-z0-9]*$")


def header_findings(r, body, found, standards):
    """Each Basic Table's header is a field label, but a header in backticks and a word in a proper noun's own casing; a construct's table, in its block, follows its
    construct's definition and is no Basic Table."""
    live = strip_fences(body)
    lines = live.split("\n")
    in_construct = {t["line"] for _, _, _, tables, _ in constructs.declarations(live, sections(body)) for t in tables}
    for i, l in enumerate(lines):
        if not l.startswith("|") or i + 1 >= len(lines) or not re.match(r"^\|[-| :]+\|\s*$", lines[i + 1]) \
                or (i > 0 and lines[i - 1].startswith("|")) or i + 1 in in_construct:
            continue
        for h in constructs._cells(l):
            # a label's first word opens with a capital, a later word made of digits alone
            if not h or h in ("...", "-") or h.startswith("`") or (all(constructs.LABEL_WORD.match(w) or OWN_CASING.match(w) for w in h.split(" "))
                                                                     and not h.split(" ")[0].isdigit()):
                continue
            found.append((TABLES, r, i + 1, f"a header that is no field label: {h}"))
        # a mapping onto a standard opened by none of its fields escapes the Basic Table's reading of its form
        cells, k = constructs._cells(l), i - 1
        while k >= 0 and not lines[k].strip():
            k -= 1
        if cells and cells[0] in standards and "Treatment" in cells \
                and not (k >= 0 and lines[k].startswith(tuple(f"**{f}:**" for f in constructs.TABLE_OPENERS))):
            found.append((MAPPING, r, i + 1, f"a mapping onto a standard opened by none of its fields: {cells[0]}"))


def field_findings(r, body, found):
    """Each field's key is one a form declares, and it sits where that form places it,
    a record's fields, a nested record's among them, placed by the one reader through the type its field cites, and the
    fields of a construct nested beneath a record's field placed as that construct's."""
    raw = body.split("\n")
    live = strip_fences(body).split("\n")
    secs = sorted(sections(body).items(), key=lambda x: x[1][0])
    unnamed = unnamed_record_sections(r, body)
    # the lines the reader places as a record's fields, in a record section of a known type, at any depth
    placed = set()
    for lineage in sections(body):
        spec = type_of(lineage.split(" § ")[-1], r)
        if spec and spec["home"] != f"{r} § {lineage}":
            records, _ = parse_records(body, lineage, spec["section_fields"])
            # a construct's fields nested beneath a record's field are that construct's
            placed |= {i for rec in records for i in nested_lines(rec)}
            todo = list(records)
            while todo:
                rec = todo.pop()
                for key, value, i in rec:
                    placed.add(i)
                    if isinstance(value, list):
                        todo += value
    for i, line in enumerate(live):
        mm = FIELD_LINE.match(line)
        if not mm or i in placed:
            continue
        indent, dash, key = mm["indent"], mm["marker"], mm["key"]
        owner = [(lin, s) for lin, s in secs if s[0] < i < s[1]]
        lineage, (h, end) = owner[-1] if owner else ("", (-1, len(raw)))
        if lineage in unnamed:
            continue  # record_findings reports the section once, its type unknown
        title = lineage.split(" § ")[-1]
        spec = type_of(title, r)
        if spec and spec["home"] == f"{r} § {lineage}":
            spec = None  # its type's own definition, no record section of it
        if spec and (indent or dash) and key in spec["fields"]:
            continue  # a record's own field, whatever another form declares by the same key
        # a type's own section field, whatever another form declares by the same key
        place = "record section" if spec and not indent and not dash and key in spec["section_fields"] else FIELD_KEYS.get(key)
        if place is None:
            found.append((FIELDS, r, i + 1, f"a field whose key no form declares: {key}"))
            continue
        if place == "diagram":
            ok = any(b.word == "mermaid" and h < b.opens - 1 < end for b in reading.blocks(body))
        elif place == "record section":
            ok = spec is not None and not indent and not dash
        elif place == "environment":
            ok = in_environments(r) and not indent and not dash
        elif place == "construct":
            # a field of the construct's block
            ok = not indent and not dash
        else:
            ok = spec is not None and key in spec["fields"] and bool(indent or dash)
        if not ok:
            found.append((FIELDS, r, i + 1, f"the {key} field outside the place its form gives it"))



def basic_findings(r, body, found, standards):
    """A Basic Table's Reference Key names columns its header holds, each row's
    values under them are identifying values, unique alone or together; its Required names columns its header holds beside
    its key; and a row leaves no cell blank under either."""
    for lineage, t in ((lin, t) for lin, ts in basic_tables(body).items() for t in ts):
        missing = [k for k in t["required"] if k not in t["header"]]
        if missing:
            found.append((TABLES, r, t["field"], f"a Required naming no column its table holds: {', '.join(missing)}"))
        both = [k for k in t["required"] if k in t["key"]]
        if both:
            found.append((TABLES, r, t["field"], f"a Required naming a column its Reference Key names: {', '.join(both)}"))
        for ln, row in t["rows"]:
            for c in t["required"]:
                if c in t["header"] and not (row[t["header"].index(c)] if t["header"].index(c) < len(row) else ""):
                    found.append((TABLES, r, ln, f"a blank cell in a column its Required names: {c}"))
        # a table headed first by a registered standard's Name and holding a Treatment column is a mapping, written in its one form, a Departs For and a Why
        # on each row that departs and on no other
        if t["header"] and t["header"][0] in standards and "Treatment" in t["header"]:
            std = t["header"][0]
            if (t["header"] != [std, "Section", "Treatment", "Departs For", "Why"] or t["key"] != [std]
                    or t["required"] != ["Section", "Treatment"] or t["name"] != f"{std} Elements"):
                found.append((MAPPING, r, t["field"], "a mapping onto a standard not in its form: its Table Name the standard's "
                              "Name and `Elements`, its Reference Key that Name, its Required `Section, Treatment`, and its "
                              "columns that Name, Section, Treatment, Departs For and Why"))
                continue
            for ln, row in t["rows"]:
                treatment, kind, why = (row[k].strip() if k < len(row) else "" for k in (2, 3, 4))
                kinds = [k.strip() for k in kind.split(",")] if kind else []
                if not treatment.startswith(("the same", "differs:", "not written")):
                    found.append((MAPPING, r, ln, "a Treatment opening neither `the same`, `differs:` nor `not written`"))
                elif treatment.startswith("the same") and (kind or why):
                    found.append((MAPPING, r, ln, "a Departs For or a Why on a row whose Treatment is the same"))
                elif not treatment.startswith("the same") and (not kinds or len(kinds) > 2 or any(k not in DEPARTS_FOR for k in kinds)
                                                               or kinds != sorted(set(kinds), key=DEPARTS_FOR.index)):
                    found.append((MAPPING, r, ln, "a departure whose Departs For is not one or two of " + ", ".join(DEPARTS_FOR)
                                  + ", in that order"))
                elif not treatment.startswith("the same") and not why:
                    found.append((MAPPING, r, ln, "a departure with no Why"))
        if not t["order"]:
            found.append((TABLES, r, t["field"], constructs.block_refusal("a table", t["openers"], constructs.TABLE_OPENERS, owner="its form")))
        if not t["key"]:
            continue
        missing = [k for k in t["key"] if k not in t["header"]]
        if missing:
            found.append((TABLES, r, t["field"], f"a Reference Key naming no column its table holds: {', '.join(missing)}"))
            continue
        idx = [t["header"].index(k) for k in t["key"]]
        seen = set()
        for ln, row in t["rows"]:
            values = tuple(row[i].strip() if i < len(row) else "" for i in idx)
            if any(not v for v in values):
                found.append((TABLES, r, ln, f"a key value left blank: {values}"))
            if values in seen:
                found.append((TABLES, r, ln, f"two rows sharing their key: {values}"))
            seen.add(values)
    # of tables in one section keyed by the same declared columns, all but one declare a distinct Table Name, a construct's keyed tables among them
    live = strip_fences(body)
    keyed = {}
    for lineage, ts in basic_tables(body).items():
        keyed.setdefault(lineage, []).extend((tuple(t["key"]), t["name"], t["field"]) for t in ts if t["key"])
    for _, construct, _, tables, lineage in constructs.declarations(live, sections(body)):
        for key, k in CONSTRUCT_KEYS.get(construct, {}).items():
            column = key.split(".")[-1]
            for t in (tables if k is None else tables[k:k + 1]):
                if column in t["header"]:
                    keyed.setdefault(lineage, []).append(((column,), t.get("name"), t["line"]))
    names = {}
    for lineage, ts in basic_tables(body).items():
        names.setdefault(lineage, []).extend((t["name"], t["field"]) for t in ts if t["name"])
    for _, _, _, tables, lineage in constructs.declarations(live, sections(body)):
        names.setdefault(lineage, []).extend((t["name"], t["line"]) for t in tables if t.get("name"))
    for lineage, ns in names.items():
        for n, (name, ln) in enumerate(ns):
            if not all(constructs.LABEL_WORD.match(w) for w in name.split(" ")) or name.split(" ")[0].isdigit():
                found.append(("modeling-constructs.md § Constructs § Tabular Construct", r, ln, f"a Table Name that is no field label: {name}"))
            if any(name == n2 for n2, _ in ns[:n]):
                found.append(("modeling-constructs.md § Constructs § Tabular Construct", r, ln, f"a Table Name another table of its section declares: {name}"))
    for lineage, ks in keyed.items():
        for n, (key, name, ln) in enumerate(ks):
            if any(key == k2 and name == n2 for k2, n2, _ in ks[:n]):
                found.append((TABLES, r, ln, f"two tables in one section keyed by {list(key)}, sharing a Table Name or both unnamed: § {lineage}"))


def diagram_findings(r, body, text_of, known, lineage, found):
    """Each diagram's form, its Caption and Sources a block of fields read through the
    one reader, and its sources citing it back."""
    rule = "modeling-constructs.md § Diagrams"
    lines, secs = body.split("\n"), sections(body)
    for block in reading.blocks(body):
        if block.word != "mermaid":
            continue
        start = block.opens - 1
        owner = [(lin, s) for lin, s in secs.items() if s[0] < start < s[1]]
        if not owner:
            found.append((rule, r, start + 1, "a diagram with no heading of its own"))
            continue
        dlin, (h, end) = max(owner, key=lambda x: x[1][0])
        rest = [(i, lines[i]) for i in range(h + 1, end) if lines[i].strip()]
        while rest and rest[-1][1].strip() == "---":
            rest.pop()
        if not rest or rest[0][0] != start:
            found.append((rule, r, start + 1, "a diagram's section holds something before the diagram"))
            continue
        close = block.closes - 1 if block.closed and block.closes - 1 < end else None
        rest = [(i, l) for i, l in rest if close is not None and i > close]
        first = opens_key(rest[0][1]) if rest else None
        if not first or first["key"] != "Caption" or first["indent"]:
            found.append((rule, r, start + 1, "a diagram not followed by its **Caption:**"))
            continue
        stop = rest[-1][0] + 1
        fields, after = read_block(lines, rest[0][0], 0, stop)
        keys = [f["key"] for f in fields]
        caption = fields[0]
        if any(CITATION.search(l) or WHOLE_FILE.search(l) for l in [lines[i] for i in caption["lines"]]):
            found.append((rule, r, caption["line"] + 1, "a diagram's caption carries a citation"))
        if "Sources" not in keys:
            found.append((rule, r, start + 1, "a diagram's caption not followed by its **Sources:**"))
            continue
        sources = fields[keys.index("Sources")]
        if keys != ["Caption", "Sources"] or any(i for i in range(after, stop) if lines[i].strip()):
            found.append((rule, r, start + 1, "a diagram's section holds something other than its diagram, its Caption and its Sources"))
        if sources["inline"]:
            found.append((rule, r, sources["line"] + 1, "a diagram's Sources written on its key's line, not beneath it"))
        cites = []
        for it in sources["items"] or []:
            mm = re.fullmatch(r'`([^`]+)`', it["text"] or "") if it["fields"] is None else None
            if not mm:
                found.append((rule, r, it["line"] + 1, "a diagram's section holds something other than one citation per Sources bullet"))
                continue
            if "§" not in mm.group(1):
                found.append((rule, r, it["line"] + 1, f"a Sources bullet is not a section citation: {mm.group(1)}"))
                continue
            cites.append((it["line"], mm.group(1)))
        if not cites:
            found.append((rule, r, start + 1, "a diagram's Sources list is empty"))
        if [c for _, c in cites] != sorted(c for _, c in cites):
            found.append((rule, r, cites[0][0] + 1, "a diagram's Sources list is not sorted"))
        for i, c in cites:
            path, target = resolve(c, r)
            if path not in known or target not in lineage[path]:
                continue  # the citation check already reports it
            if (path, target) == (r, dlin):
                found.append((rule, r, i + 1, "a diagram lists its own section as a source"))
                continue
            src = text_of[path].split("\n")
            sh, se = sections(text_of[path])[target]
            back = False
            own = strip_fences("\n".join(src[sh + 1:se])).split("\n")
            if type_of(target.split(" § ")[-1], path):
                # a record section, or a record, cites its diagrams in its Diagrams field only
                k = next((k for k, l in enumerate(own) if opens_key(l) and opens_key(l)["key"] == "Diagrams"), None)
                field = []
                if k is not None:
                    # the Diagrams field's list, read through the one reader of a block of fields
                    fields, _ = read_block(own, k, _indent(own[k]), len(own))
                    field = (value_of(fields[0]) or "").split("\n") if fields else []
                own = field
            for l in own:
                for cm in CITATION.finditer(l):
                    if resolve(cm.group(1), path) == (r, dlin):
                        back = True
            if not back:
                found.append((rule, r, i + 1, f"source does not cite the diagram back: {c}"))



def layer_of(rel):
    for name, prefix in LAYER.items():
        if rel.startswith(prefix):
            return name
    if rel in (SPECS_AGENTS, SPECS_MAIN, SPECS_ARCHITECTURE):
        return "agents"
    return "project" if rel == "AGENTS.md" else None


def direction(src_layer, path, rel, line, found, section=True):
    """A citation never points down a layer except from the agents layer: the specs' entry point, their main file and
    their architecture file; application and methodology never cite each other in either direction, but for a Construct
    field citing its construct's definition, which the caller leaves out; an application spec never cites the agents
    layer; and no spec cites a section of the project's root instructions, though a plain mention of them is no
    citation of their content. Shared by both forms."""
    dst_layer = layer_of(path)
    if not (src_layer and dst_layer and src_layer != dst_layer):
        return
    specs = ("methodology", "product", "technical")
    bad = (
        (src_layer == "methodology" and dst_layer in ("product", "technical"))
        or (src_layer in ("product", "technical") and dst_layer in ("methodology", "agents"))
        or (src_layer == "product" and dst_layer == "technical")
        or (section and src_layer in specs and dst_layer == "project")
    )
    if bad:
        found.append(("sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed",
                      rel, line, f"{src_layer} cites {dst_layer}: {path}"))


# @canon-spec specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
def mapping_rule_findings(scope):
    """The script's copy of the kinds of a departure's reason against the mapping's Departs For row; and each sentence of a methodology file, its overview and
    its index aside, naming a departure from a registered standard, citing its mapping's row."""
    root = scope.root
    out = []
    # the copy is held to the file it copies where the scope holds that file, as the construct checks' copies are
    sc = "specs/methodology/sourcing-and-citation/external-reference.md"
    row = next((l for l in scope.text_of.get(sc, "").split("\n") if l.startswith("| Departs For |")), "")
    if sc in scope.known and tuple(re.findall(r"`([^`]+)`", row)[:3]) != DEPARTS_FOR:
        out.append((MAPPING, sc, 0, f"the script's kinds of a departure's reason are not the Departs For row's: {list(DEPARTS_FOR)}"))
    if not (root / REGISTER).exists():
        out.append((MAPPING, REGISTER, 0, "no register of external standards, so no departure from one is checked"))
    names = sorted(scope.standards | {"FEEL"}, key=len, reverse=True)
    if not names:
        return out
    alt = "|".join(re.escape(n) for n in names)
    named = re.compile(r"\b(?i:(?:depart(?:s|ed|ing|ures?)?|differ(?:s|ed|ing|ences?)?|deviat(?:es?|ed|ing|ions?)) from|unlike|contrary to) (?P<n>" + alt + r")\b")
    for path in methodology_files(root):
        rel = path.relative_to(root).as_posix()
        if rel == "specs/methodology/architecture.md":
            continue
        lines = strip_fences(read(path)).split("\n")
        for n, line in enumerate(lines, 1):
            if line.startswith("|"):
                continue
            after = next((l for l in lines[n:] if l.strip()), "")
            f = opens_key(after)
            opens = re.match(r"(.+) Elements$", (f["value"] or "").strip()) if f and f["key"] == "Table Name" else None
            for sentence in re.split(r"(?<=\.)\s+(?=[A-Z`])", line):
                # a sentence opening a mapping, ending at a colon before the mapping's table, names no departure of its own
                for m in named.finditer(sentence):
                    std = "DMN" if m["n"] == "FEEL" else m["n"]
                    if sentence.rstrip().endswith(":") and opens and opens.group(1) == std:
                        continue
                    if f"{std} Elements." not in sentence:
                        out.append((MAPPING, rel, n, f"a departure from {std} named in prose, citing no row of its mapping: {sentence[:90]}"))
    return out


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure
def example_pointer_findings(scope):
    """Each directory of the worked examples a section names exists, and each topic's directory, a subject's
    subdirectory, is named by a section of the canon outside the examples."""
    root = scope.root
    out, rule = [], "scope/progressive-disclosure.md § Progressive Disclosure"
    tree = root / "specs/methodology/examples"
    named = set()
    for path in [root / SPECS_AGENTS, root / SPECS_MAIN, *methodology_files(root)]:
        if not path.exists():
            continue
        rel = path.relative_to(root).as_posix()
        for n, line in enumerate(read(path).split("\n"), 1):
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
EXAMPLE_REFERENCE = "scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example"


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction § Script Checks [Name: example-opens-with-introduction]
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
        case = " § ".join(heading.lineage)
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
        records, problems = parse_records(body, " § ".join(intro.lineage))
        for _, line, message in problems:
            found.append((EXAMPLE_OPENING, path, line + 1, f"{case}: {message}"))
        if len(records) != 1:
            found.append((EXAMPLE_OPENING, path, intro.line, f"{case}: expected exactly one introduction record"))
            continue
        values = {key: value for key, value, _ in records[0]}
        purpose = values.get("Purpose")
        required = ["Name", "Purpose", "Expected Behavior"]
        diagnostic = ("Warning Sign", "Consequence")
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


# @canon-spec specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure § Citing a Worked Example § Script Checks [Name: example-citation-reaches-case]
def example_citation_findings(scope):
    """Check case openings independently of references, then resolve each explicit example citation."""
    cases, references, found = {}, [], []
    for path in spec_text.canon_files(scope.root):
        if not path.endswith(".md") or is_form_template(path) or path.startswith("tests/"):
            continue
        body = read(scope.root / path)
        headings = reading.headings(body)
        cases[path], local = example_openings(path, body, headings)
        found.extend(local)
        for number, line in enumerate(reading.live(body, front_matter=True).splitlines(), 1):
            for target in re.findall(r"\bSee example[ \t]+`([^`\n]+)`", line):
                references.append((path, number, target))
    for path, number, target in references:
        dest, section, part = parse_citation(target, path)
        if part or section not in cases.get(dest, ()):
            found.append((EXAMPLE_REFERENCE, path, number, f"example citation does not reach a dedicated case section: {target}"))
    return found


class Scope:
    """The scope a run of the audit reads once, and what a test hands a check in place of a folder of files: `root`, the
    files as a tree held in memory; `text_of`, each Markdown file in scope by its path, its citations' links stripped;
    `known`, those paths; `lineage`, each one's headings by their lineage; `standards`, the registered standards'
    Names; and `blank_lines`, the Decision Table the blank-line check reads. Reading it runs the construct checks,
    whose setup the checks of a record, a field and a table read, the record types, facts and Reference Keys the specs
    declare, and keeps what they found in `construct_found` and what they warn of in `warned`. `files` maps each path
    to its text or its bytes, or is a commit's tree; `tracked`, the files version control tracks, is all of them where
    none is given."""

    def __init__(self, files, tracked=None):
        self.root = files if isinstance(files, spec_text.CommitTree) else spec_text.FileTree(files, tracked)
        self.text_of = spec_text.spec_texts(self.root)
        self.known = set(self.text_of)
        self.lineage = {p: lineages(t) for p, t in self.text_of.items()}
        # the standards the scope's own register names, a table of the project's data read from the scope alone
        register = in_place(self.root, REGISTER)
        self.standards = {m["value"].strip() for l in (read(register).split("\n") if register.exists() else [])
                          for m in [FIELD_LINE.match(l)] if m and m["marker"] and m["key"] == "Name" and m["value"]}
        self.blank_lines = layout.rules()[0]
        self.construct_found, self.warned, _ = constructs.run_checks(self.text_of)

    @classmethod
    def read_from(cls, root):
        """-> the scope of a folder's files read into memory once, or of a commit's tree as it is given."""
        root = spec_text.as_root(root)
        return cls(root if isinstance(root, spec_text.CommitTree) else spec_text.FileTree.of_folder(root))


# The checks of one file: each takes a file's path and its text, its citations' links stripped, and gives
# [(rule, line, message)].

# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec specs/methodology/spec-style/markdown.md § Markdown
def block_field_findings(path, text):
    """Each block of fields ends each line a field's key directly follows with one space and a backslash, and no
    other, a fenced block of Markdown and a construct nested beneath a field among them."""
    return block_findings(text)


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


# @canon-spec specs/methodology/spec-style/markdown.md § Literal Text
def literal_text_findings(path, text):
    """Report a wide backtick run unless a correctly delimited citation owns it."""
    if "``" not in text:
        return []
    found = []
    for first, block in _inline_blocks(text):
        remainder = constructs.CITATION.sub(lambda m: _blank_span(m) if _span_fits(m) else m.group(0), block)
        for number, line in enumerate(remainder.split("\n"), first):
            if "``" in line:
                found.append((LITERAL_TEXT, number, "a run of backticks, where literal text opens and closes with one"))
    return found


def _prose(line):
    """-> a line with each code span blanked, since a code span is literal text and markup inside one is never bold
    or italic."""
    return constructs.CODE_SPAN.sub(lambda m: "x" * len(m.group(0)), line)


# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose
# @canon-spec specs/methodology/spec-style/markdown.md § Bold Lead-ins
# @canon-spec specs/methodology/spec-style/markdown.md § Emphasis
def bold_span_findings(path, text):
    """Every bold span opens a line and closes on a colon, a field in its form, or on a period or a question mark, a
    bold lead-in; bold italic and underscore bold are reported wherever they stand, and so is a dash serving as
    punctuation outside code."""
    found = []
    for i, line in enumerate(strip_fences(text).split("\n"), 1):
        prose = _prose(line)
        for m in BOLD_SPAN.finditer(prose):
            if not LINE_OPENING.match(prose[:m.start()]):
                found.append((EMPHASIS, i, f"bold outside a line's opening: {line[m.start():m.end()][:60]}"))
            elif m.group(1).endswith(":") and not FIELD_LINE.match(line):
                found.append((FIELDS, i, f"a field not in its form, its key in bold, then a space, any list marker a hyphen: {line[m.start():m.end() + 10][:60]}"))
            elif not m.group(1).endswith((":", ".", "?")):
                found.append((BOLD_LEAD_INS, i, f"bold opening a line must close on a colon, period or question mark: {line[m.start():m.end()][:60]}"))
        if "—" in prose or "–" in prose:
            found.append((CLEAR_PROSE, i, "an em dash or an en dash, where a sentence takes a period, a comma, a colon or parentheses"))
        if ODD_EMPHASIS.search(prose):
            found.append((EMPHASIS, i, "bold italic or underscore bold"))
    return found


# @canon-spec specs/methodology/spec-style/markdown.md § Emphasis
def italic_opening_findings(path, text):
    """No line opens with italic, after any list marker, quote marker and indentation."""
    return [(EMPHASIS, i, "a line opens with italic")
            for i, line in enumerate(strip_fences(text).split("\n"), 1) if ITALIC_OPENING.match(_prose(line))]


# @canon-spec specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts
def numbered_findings(path, text):
    """No bold lead-in and no list item carries a number."""
    found = []
    for i, line in enumerate(strip_fences(text).split("\n"), 1):
        if NUMBERED_LEAD_IN.match(line):
            found.append((ORDINALS_RULE, i, "bold lead-in carries a number"))
        elif NUMBERED_ITEM.match(line):
            found.append((ORDINALS_RULE, i, "list item carries a number"))
    return found


# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
def working_file_named_findings(path, text):
    """No file of the specifications but a file of the working files' own document, and the specifications' agent
    instructions, names a working file."""
    if not path.startswith("specs/") or path.startswith(WORKING_FILES_HOME) or path == SPECS_AGENTS:
        return []
    return [(ALLOWED, i, f"names a working file: {m.group(0)}")
            for i, line in enumerate(strip_fences(text).split("\n"), 1) for m in WORKING_FILE.finditer(line)]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
def loose_section_findings(path, text):
    """Report each physical line with a section sign outside its inline span."""
    if "§" not in text:
        return []
    return [(WRITING_A_CITATION, number, "a § outside a backtick span")
            for first, block in _inline_blocks(text, include_indented=True)
            for number, line in enumerate(reading.SPAN.sub(_blank_span, block).split("\n"), first)
            if LOOSE_SECTION.search(line)]


# @canon-spec specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading
def heading_findings(path, text):
    """A heading carries no ordinal, no section sign and no bracket, and is unique among its siblings."""
    found, seen, stack = [], set(), []
    for lvl, title in headings(text):
        stack = stack[: lvl - 1] + [title]
        parent = " § ".join(stack[:-1]) or "(file)"
        if re.match(r'^\d+[.)]\s', title):
            found.append((TITLING, 0, f"heading carries an ordinal: {title}"))
        if "§" in title:
            found.append((TITLING, 0, f"heading contains §: {title}"))
        if "[" in title:
            found.append((TITLING, 0, f"heading contains [: {title}"))
        if (parent, title) in seen:
            found.append((TITLING, 0, f"duplicate heading under {parent}: {title}"))
        seen.add((parent, title))
    return found


# @canon-spec specs/methodology/acceptance-scenarios.md § Acceptance Scenarios
def scenario_findings(path, text):
    """A Test Scenarios section sits one level below its capability, and a file holding one holds a gherkin block;
    and every gherkin block's scenarios each carry a Given, a When and a Then."""
    found, hs = [], headings(text)
    for idx, (lvl, title) in enumerate(hs):
        if title != "Test Scenarios":
            continue
        prev = [h for h in hs[:idx] if h[0] < lvl]
        if not prev or prev[-1][0] != lvl - 1:
            found.append((SCENARIOS, 0, "Test Scenarios is not exactly one level below its capability"))
        if not any(b.word == "gherkin" for b in reading.blocks(text)):
            found.append((SCENARIOS, 0, "Test Scenarios section has no ```gherkin fence"))
    # A scenario-actor check was tried here and removed. "A Given names its actor by role" is real, but absence of a
    # role name does not decide a violation: a scenario about system state has no actor, and one may name its role in
    # the Then instead. Flagging every Given without a role produced mostly noise, which is worse than no check
    # because a reader stops reading the output.
    for fenced in reading.blocks(text):
        if fenced.word != "gherkin" or not fenced.closed:
            continue
        for chunk in re.split(r'^\s*Scenario:', fenced.content + "\n", flags=re.M)[1:]:
            title = chunk.split("\n", 1)[0].strip()[:48]
            for kw in ("Given", "When", "Then"):
                if not re.search(rf'^\s*(?:{kw}|And)\b', chunk, re.M) or not re.search(rf'^\s*{kw}\b', chunk, re.M):
                    found.append((SCENARIOS, 0, f"scenario has no {kw}: {title}"))
    return found


# @canon-spec specs/methodology/modeling-constructs.md § Diagrams
def mermaid_flowchart_findings(path, text):
    """Every fenced mermaid block of the specifications declares a flowchart, read across the whole fence, since a
    diagram opens with a block of its configuration."""
    if not path.startswith("specs/"):
        return []
    return [(DIAGRAMS_RULE, 0, "a mermaid block that does not declare flowchart")
            for b in reading.blocks(text) if b.word == "mermaid" and b.closed and not re.search(r'^\s*flowchart\b', b.content, re.M)]


# The checks reading across files: each takes a file's path and its text with the scope it resolves against, and
# gives [(rule, line, message)].

# @canon-spec specs/methodology/spec-style/markdown.md § Blank Lines
def blank_line_findings(path, text, scope):
    """Every blank line stands where the canon's Decision Table of blank lines gives one, and nowhere else."""
    return layout.findings(text, scope.blank_lines)


def _citations(text, path):
    """Yield each section citation with its opening line, resolved file, heading and selector."""
    if "§" not in text:
        return
    for first, block in _inline_blocks(text, include_indented=True):
        for match in CITATION.finditer(block):
            citation = reading.parse_citation(match.group(1))
            offset = block.count("\n", 0, match.start())
            yield (first + offset, citation.written, citation.file or path, citation.path, citation.selector,
                   block.split("\n")[offset])


def _found(path, found):
    """-> the findings a check gathered as (rule, path, line, message), the file's own, without their path."""
    return [(rule, line, message) for rule, at, line, message in found if at == path]


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation
def citation_findings(path, text, scope):
    """Every citation of a section resolves to that heading path in a file that exists, by a path from the project's
    root, and targets no index; and every record citation resolves to the record it names."""
    found = []
    for i, cite, cited, target, sel, _ in _citations(text, path):
        if cited not in scope.known:
            relative = posixpath.normpath(posixpath.join(posixpath.dirname(path), cited))
            found.append((WRITING_A_CITATION, path, i, f"not a project-root path: {cited}" if relative in scope.known
                          else f"cites a file that does not exist: {cited}"))
            continue
        if target not in scope.lineage[cited]:
            found.append((WRITING_A_CITATION, path, i, f"no such heading path in {cited}: § {target}"))
        elif sel is not None:
            record_citation(sel, cited, target, scope.text_of, path, i, found)
        if cited.endswith("index.md"):
            found.append((WRITING_A_CITATION, path, i, "cites an index.md, which is never a citation target"))
    return _found(path, found)


# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
def direction_findings(path, text, scope):
    """A citation, of a section or of a whole file, never points down a layer or crosses between the application and
    the methodology but where the layers allow it, a Construct field citing its construct's definition from any
    layer."""
    found, layer = [], layer_of(path)
    for i, line in enumerate(strip_fences(text).split("\n"), 1):
        for m in WHOLE_FILE.finditer(line):
            if m.group(1) in scope.known:
                direction(layer, m.group(1), path, i, found, section=False)
    for i, _, cited, target, _, line in _citations(text, path):
        if cited in scope.known and not (line.startswith("**Construct:** ") and cited == constructs.HOME and target.startswith("Constructs § ")):
            direction(layer, cited, path, i, found)
    return _found(path, found)


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed
def skill_citation_findings(path, text, scope):
    """A citation of a section of a skill's file comes only from a file of the same skill."""
    own = path.split("/")[2] if path.startswith(".ai/skills/") else None
    return [(AUTHORING, i, f"cites another skill's file: {cited}") for i, _, cited, _, _, _ in _citations(text, path)
            if cited in scope.known and cited.startswith(".ai/skills/") and cited.split("/")[2] != own]


# @canon-spec specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability
def technical_specs_findings(path, text, scope):
    """A technical-specs list in a file's front matter stands only in a product spec, names only technical files that
    exist, and is sorted in plain character order."""
    if not text.startswith("---"):
        return []
    fm = text.split("---", 2)[1]
    paths = re.findall(r'^\s*-\s+(\S+\.md)\s*$', fm, re.M) if "technical-specs:" in fm else []
    found = []
    if paths and not path.startswith("specs/application/product/"):
        found.append((TECHNICAL_FILES, 0, "technical-specs appears outside a product spec"))
    found += [(TECHNICAL_FILES, 0, f"technical-specs names a non-technical file: {p}") for p in paths if not p.startswith("specs/application/technical/")]
    if paths and paths != sorted(paths):
        found.append((TECHNICAL_FILES, 0, "technical-specs is not sorted in plain character order"))
    found += [(TECHNICAL_FILES, 0, f"technical-specs names a missing file: {p}") for p in paths if p not in scope.known]
    return found


# @canon-spec specs/methodology/modeling-constructs.md § Diagrams
def diagram_form_findings(path, text, scope):
    """Each diagram of the specifications in its form, its sources citing it back."""
    found = []
    if path.startswith("specs/"):
        diagram_findings(path, text, scope.text_of, scope.known, scope.lineage, found)
    return _found(path, found)


# @canon-spec specs/methodology/spec-placement/environments.md § Environments
def environments_findings(path, text, scope):
    """The environments document's environments, each opening with its Kind, one of them local, and its tables of
    tools and of tasks."""
    found = []
    if path.startswith("specs/"):
        environment_findings(path, text, found, scope.text_of)
    return _found(path, found)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
# @canon-spec specs/methodology/sourcing-and-citation/external-reference.md § External Reference
# @canon-spec specs/methodology/spec-placement/open-question.md § Open Question
# @canon-spec specs/methodology/spec-style/markdown.md § Markdown
def record_form_findings(path, text, scope):
    """Each record section of a file read for records, against the type the scope declares for it."""
    found = []
    if read_for_records(path):
        record_findings(path, text, found)
    return _found(path, found)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Record Form
# @canon-spec specs/methodology/modeling-constructs.md § Fields
# @canon-spec specs/methodology/modeling-constructs.md § Fields § A Nested Construct
def field_place_findings(path, text, scope):
    """Each field of a file read for records carries a key a form declares, where that form places it, by the types
    the scope declares."""
    found = []
    if read_for_records(path):
        field_findings(path, text, found)
    return _found(path, found)


# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Basic Table
# @canon-spec specs/methodology/modeling-constructs.md § Constructs § Keyed Construct
def table_findings(path, text, scope):
    """Each Basic Table's headers, its fields, its Reference Key and its rows, and the Table Names of a section's
    tables, by the constructs' keys the scope declares; a mapping onto a standard is held to its own form instead."""
    found = []
    header_findings(path, text, found, scope.standards)
    basic_findings(path, text, found, scope.standards)
    return [f for f in _found(path, found) if f[0] != MAPPING]


# @canon-spec specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
def mapping_table_findings(path, text, scope):
    """Each table whose first header is a registered standard's Name and which holds a Treatment column is a mapping
    onto that standard in its one form, opened by its fields."""
    found = []
    header_findings(path, text, found, scope.standards)
    basic_findings(path, text, found, scope.standards)
    return [f for f in _found(path, found) if f[0] == MAPPING]


# The checks of the whole scope: each takes the scope and gives [(rule, path, line, message)].

# @canon-spec specs/methodology/spec-style/markdown.md § Blank Lines
def blank_line_table_findings(scope):
    """The canon's Decision Table of blank lines, read as the blank-line check reads it, where the scope holds its
    file: the module's copy of the table's names held against that file."""
    return layout.rules(scope.text_of[layout.HOME])[1] if layout.HOME in scope.known else []


def construct_findings(scope):
    """The construct checks' findings, handed on whole: the checks run as the scope is read, each construct's structure,
    file by file, and the checks reading across files, each a unit of the construct checks' code carrying its own
    annotation, so this unit carries out no check and cites nothing."""
    return list(scope.construct_found)


# @canon-spec specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes
def index_findings(scope):
    """Every directory of the specifications has an index, naming each file and directory beside it and nothing
    that is not there."""
    root, found = scope.root, []
    for d in sorted({root / "specs"} | {p for p in (root / "specs").rglob("*") if p.is_dir()}):
        rel_d = d.relative_to(root).as_posix()
        idx = d / "index.md"
        if not idx.exists():
            found.append((WHERE_A_FILE_GOES, rel_d, 0, "directory has no index.md"))
            continue
        named = set(re.findall(r'^\|\s*`([^`]+)`', read(idx), re.M))
        present = {c.name + ("/" if c.is_dir() else "") for c in d.iterdir()
                   if c.name != "index.md" and (c.is_dir() or c.suffix == ".md")}
        found += [(WHERE_A_FILE_GOES, rel_d + "/index.md", 0, f"no row names {n}") for n in sorted(present - named)]
        found += [(WHERE_A_FILE_GOES, rel_d + "/index.md", 0, f"a row names {n}, which is not here") for n in sorted(named - present)]
    return found


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § A Citation's Link
def citation_link_findings(scope):
    """Every citation where the canon has one written as a link is a link reaching what it resolves to, and none
    is one where the canon has none."""
    return [(LINK_RULE, path, line, problem) for path, line, problem in citation_links.problems(scope)]


# @canon-spec specs/methodology/skills/setting-up-an-agent.md § Setting Up an Agent
# the reviewers an agent writes to set itself up, which the project keeps out of git
REVIEWERS = ("review-light", "review-medium", "review-high")
AGNOSTIC_RULE = "scope/agent-agnostic.md § Agent Agnostic"


# @canon-spec specs/methodology/scope/agent-agnostic.md § Agent Agnostic
# @canon-spec specs/methodology/skills/setting-up-an-agent.md § Setting Up an Agent
def reviewer_findings(scope):
    """No reviewer an agent wrote to set itself up is tracked, read from the tracked set. A project
    that is not a git repository, or a machine without git, tracks nothing to check."""
    root = scope.root
    return [(AGNOSTIC_RULE, p, 0, "a reviewer definition an agent wrote to set itself up is tracked")
            for p in sorted(tracked(root) or ()) if any(c.split(".")[0] in REVIEWERS for c in PurePosixPath(p).parts)]


# @canon-spec specs/methodology/modeling-constructs.md § Diagrams
def image_findings(path, text):
    """No spec embeds an image: a diagram is checked in as source."""
    if not path.startswith("specs/"):
        return []
    return [(DIAGRAMS_RULE, n, "embeds an image rather than a diagram's source")
            for n, line in enumerate(strip_fences(text).split("\n"), 1) if IMAGE.search(constructs.CODE_SPAN.sub("", line))]


def in_place(root, path):
    """-> where a table of the project's data a check reads stands: in the scope it checks, and nowhere else, so a
    scope holding no such table has its check report the table missing, never read the one beside the script's own code in its place."""
    return root / path


def level2_section(text, title):
    """-> the body of the level-2 section titled `title`, from the end of its heading's line to the next level-2
    heading, the headings as the one reading gives them, or None."""
    lines = text.split("\n")
    twos = [h for h in reading.headings(text) if h.level == 2]
    for n, h in enumerate(twos):
        if h.title == title:
            last = n + 1 == len(twos)
            return "\n" + "\n".join(lines[h.line:len(lines) if last else twos[n + 1].line - 1]) + ("" if last else "\n")
    return None


def first_table(text, title, column=None):
    """-> (header cells, rows of cells) of the first table in the level-2 section titled
    `title` whose header holds `column`, or of its first table where no column is given; or None."""
    body = level2_section(text, title)
    if body is None:
        return None
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    tables, cur = [], []
    for l in body.split("\n") + [""]:
        if l.startswith("|"):
            cur.append(l)
        elif cur:
            tables.append(cur)
            cur = []
    for t in tables:
        if len(t) >= 2 and (column is None or column in cells(t[0])):
            return cells(t[0]), [cells(l) for l in t[2:]]
    return None


def workflow_citations(root):
    """-> {(path, section)} each registered skill's steps cite, under ## Workflow in the skill's own file
    and in each of its references, from the first step on: a Workflow's opening paragraph is
    not a step."""
    cited = set()
    for n in registry(root)[0]:
        d = root / ".ai/skills" / n
        for f in [d / "SKILL.md"] + sorted((d / "references").glob("*.md")):
            body = level2_section(strip_fences(read(f)), "Workflow") if f.exists() else None
            first = re.search(r'^(?:### |\*\*)', body or "", re.M)
            for m in CITATION.finditer(body[first.start():] if first else ""):
                path, _, target = m.group(1).partition(" § ")
                if target:
                    cited.add((path.strip(), target.strip()))
    return cited


# @canon-spec specs/methodology/scope/rules-and-skills.md § Rules and Skills
def coverage_findings(scope):
    """Every section of the specs' entry point and of the methodology's files, its overview aside, is
    named, itself or through a section it sits under, in the column naming the sections in the audit
    skill's coverage table, or in the Sections of a Skipped Step record beside the
    record type's declaration, or, for a section of the canon's rules for code, in the verify skill's table of checks;
    or is named by a record section of checks standing directly under it, which names no section under
    that one; and each section stating operating rules is cited, itself or through a section it
    sits under, by a step of a registered skill's Workflow, which is where its step is found. A record
    section of checks holds records and no rule, so none is reported."""
    root = scope.root
    sk = in_place(root, AUDIT_SKILL)
    if not sk.exists():
        return [(COVERAGE_RULE, AUDIT_SKILL, 0, "the audit skill is missing, so no rule's check is named")]
    text, named, operating, found = read(sk), set(), set(), []
    for title, column in COVERAGE_TABLES:
        table = first_table(text, title, column)
        if table is None:
            found.append((COVERAGE_RULE, AUDIT_SKILL, 0, f"no {column} column in a table under ## {title}"))
            continue
        k = table[0].index(column)
        for row in table[1]:
            for m in CITATION.finditer(row[k] if k < len(row) else ""):
                path, _, target = m.group(1).partition(" § ")
                if target:
                    named.add((path.strip(), target.strip()))
    # each section a Skipped Step's Sections names states operating rules
    ledger = read(in_place(root, LEDGER)) if in_place(root, LEDGER).exists() else ""
    held = [lin for lin in sections(ledger) if lin == SKIPPED_STEPS_AT
            and (type_of(lin.split(" § ")[-1], LEDGER) or {}).get("home") == SKIPPED_STEP_HOME]
    if not held:
        found.append((COVERAGE_RULE, LEDGER, 0, f"no Skipped Step records under § {SKIPPED_STEPS_AT}"))
    for lin in held:
        for rec in parse_records(ledger, lin, type_of(lin.split(" § ")[-1], LEDGER)["section_fields"])[0]:
            for key, value, _ in rec:
                for m in CITATION.finditer(str(value) if key == "Sections" else ""):
                    path, _, target = m.group(1).partition(" § ")
                    if target:
                        named.add((path.strip(), target.strip()))
                        operating.add((path.strip(), target.strip()))
    # a section of the canon's rules for code is named by the check on code
    checks = in_place(root, CODE_CHECKS)
    table = first_table(read(checks), "The checks", "Enforces") if checks.exists() else None
    if table is None:
        found.append((COVERAGE_RULE, CODE_CHECKS, 0, "no table of the code's checks, so no rule for code is named"))
    for row in table[1] if table else []:
        k = table[0].index("Enforces")
        for m in CITATION.finditer(row[k] if k < len(row) else ""):
            path, _, target = m.group(1).partition(" § ")
            if target and path.strip() == "specs/methodology/code.md":
                named.add((path.strip(), target.strip()))
    cited = workflow_citations(root)
    for path, target in sorted(operating):
        if path in scope.known and not any(p == path and (s == target or target.startswith(s + " § ")) for p, s in cited):
            found.append((COVERAGE_RULE, AUDIT_SKILL, 0,
                          f"no registered skill's Workflow step cites the section stating operating rules {path} § {target}"))
    for f in [root / SPECS_AGENTS, root / SPECS_MAIN] + methodology_files(root):
        rel = f.relative_to(root).as_posix()
        # no form template takes a check, told by its name
        if not f.exists() or f.relative_to(root).as_posix() == "specs/methodology/architecture.md" or is_form_template(f.name):
            continue
        lins = sections(read(f))
        # a check's records stand under the section stating the rule it enforces
        records = {lin for lin in lins if (type_of(lin.split(" § ")[-1], rel) or {}).get("home") in CHECK_HOMES}
        for lin in lins:
            parts = lin.split(" § ")
            if lin in records or any(r.rpartition(" § ")[0] == lin for r in records):
                continue
            if not any((rel, " § ".join(parts[:k])) in named for k in range(1, len(parts) + 1)):
                found.append((COVERAGE_RULE, rel, 0, f"no check or step names § {lin}"))
    return found


# @canon-spec specs/methodology/working-files/main.md § The Working Files
def ignored_findings(scope):
    """Each working file the working-files table names is ignored by a line of .gitignore
    naming it or a directory holding it, and un-ignored by none. A line ending in a slash
    names a directory only, as git reads it."""
    root = scope.root
    wf = in_place(root, WORKING_FILES)
    table = first_table(read(wf), "The Working Files") if wf.exists() else None
    if table is None:
        return [(WORKING_FILES_RULE, WORKING_FILES, 0, "no table of working files to check")]
    gi = root / ".gitignore"
    paths = [match[1] for row in table[1] if row and (match := re.match(r"`([^`]+)`", row[0]))]
    if not paths:
        return []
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
                (Path(folder) / ".gitignore").write_text(read(gi), encoding="utf-8")
            result = git(["check-ignore", "--no-index", "--stdin", "-z"],
                         input=b"\0".join(os.fsencode(path) for path in paths) + b"\0")
            if result.returncode not in (0, 1):
                raise OSError(result.stderr.decode(errors="replace").strip())
        except (OSError, subprocess.CalledProcessError) as error:
            return [(WORKING_FILES_RULE, ".gitignore", 0, f"cannot verify working-file ignore rules: {error}")]
    ignored = {os.fsdecode(path) for path in result.stdout.split(b"\0") if path}
    return [(WORKING_FILES_RULE, ".gitignore", 0, f"a working file is not ignored: {path}")
            for path in paths if path not in ignored]


STYLE_RULE_DIR = "specs/methodology/spec-style/"
FINISHED_STYLE_FILE = STYLE_RULE_DIR + "what-a-finished-spec-reads-like.md"
CLEAR_PROSE_FILE = STYLE_RULE_DIR + "clear-prose.md"


def style_phrases(root):
    """-> a pattern of the phrases the Example column of the finished style's table quotes, the one list of them, or
    None where it cannot be read."""
    f = in_place(root, FINISHED_STYLE_FILE)
    table = first_table(read(f), "What a Finished Spec Reads Like", "Example") if f.exists() else None
    if table is None:
        return None
    k = table[0].index("Example")
    phrases = {q.strip(" ,.") for row in table[1] if k < len(row) for q in re.findall(r'"([^"]+)"', row[k])}
    phrases = sorted((p for p in phrases if p), key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(map(re.escape, phrases)) + r")\b", re.I) if phrases else None


# A sentence long enough, and chained enough, that it may need a second read: a candidate for
# the reading of Clear Prose, never a finding.
LONG_SENTENCE_WORDS, LONG_SENTENCE_MARKS = 40, 6
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?=[A-Z*`(\"])")


# A path into the application specs, which in the canon may be an example drawn from inside the
# house: a candidate for the reading of Clear Prose, never a finding. The files every project's application specs hold, by the methodology's own rules,
# and paths written as examples, are no candidates.
APPLICATION_PATH = re.compile(r"specs/application/[\w./-]+\.md")
# @canon-spec specs/methodology/spec-placement/environments.md § Environments
# @canon-spec specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail
# @canon-spec specs/methodology/spec-placement/technical-stack.md § The Technical Stack
GENERIC_APPLICATION_FILES = {"specs/application/index.md", "specs/application/product/index.md",
                             "specs/application/product/architecture.md", "specs/application/technical/index.md",
                             "specs/application/technical/architecture.md", "specs/application/technical/stack.md",
                             "specs/application/technical/environments.md"}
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
    for n, line in enumerate(strip_fences(text).split("\n"), 1):
        if not line.strip() or stands[n - 1].kind in NOT_PROSE or line.lstrip().startswith("---"):
            continue
        masked = constructs.CODE_SPAN.sub(lambda m: "X" * len(m.group(0)), line)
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
# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose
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
# A span holding a section token or a path to a file: the script's own reading of a citation, for the
# candidate of where a citation sits.
CITATION_SPAN = re.compile(r"`[^`]*(?:§|/[^`\s]*\.md)[^`]*`")
# A paragraph of long sentences with no short one between: the script's own measure, which the pilot tunes.
RHYTHM_SENTENCES, RHYTHM_MEAN, RHYTHM_SHORT = 3, 30, 15


def clear_prose(root):
    """-> the text of the Clear Prose section, or "" where it is missing."""
    f = in_place(root, CLEAR_PROSE_FILE)
    return (level2_section(read(f), "Clear Prose") or "") if f.exists() else ""


# @canon-spec specs/methodology/spec-style/clear-prose.md § Clear Prose
def voice_table_findings(scope):
    """-> a finding for each table VOICE_TABLES names that the Clear Prose section does not hold."""
    root = scope.root
    if CLEAR_PROSE_FILE not in scope.known:
        return []
    held = {m["value"].strip() for l in clear_prose(root).split("\n") for m in [opens_key(l)] if m and m["key"] == "Table Name" and m["value"]}
    return [("spec-style/clear-prose.md § Clear Prose", CLEAR_PROSE_FILE, 0,
             f"no table named {t}, which the script reads its words from") for t in VOICE_TABLES if t not in held]


def voice_terms(root):
    """-> a pattern of the terms the tables VOICE_TABLES name in the Clear Prose section, a term matched with a plain
    ending, or None."""
    body = clear_prose(root)
    terms, table = [], None
    for line in body.split("\n"):
        m = opens_key(line)
        if m and m["key"] == "Table Name":
            table = (m["value"] or "").strip()
        elif table in VOICE_TABLES and line.startswith("|") and not TABLE_RULE.match(line):
            cell = line.strip().strip("|").split("|")[0].strip()
            if cell != "Term":
                terms.append(cell)
        elif line.strip() and not line.startswith(("|", "**Reference Key:**", "**Required:**")):
            table = None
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
    return [f for f in md_files(root) if not f.relative_to(root).as_posix().startswith(".ai/")]


def citation_candidates(root):
    """-> (path, line, kind, context) for each sentence carrying more than one citation, and each
    citation inside its clause, in every Markdown file in scope, the skills among them, where
    the rule of writing a citation reaches."""
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, s, _ in prose_sentences(read(f)):
            if len(CITATION_SPAN.findall(s)) > 1:
                out.append((rel, n, "more than one citation in a sentence", s.strip()))
            if any(inside_clause(s[:m.start()], s[m.end():]) for m in CITATION_SPAN.finditer(s)):
                out.append((rel, n, "a citation inside its clause", s.strip()))
    return out


def inside_clause(before, after):
    """-> whether a citation sits inside its clause: it neither closes the clause, nor stands in
    parentheses or a quotation, nor opens its sentence, a lead-in or a list marker before it, nor
    follows "as" or "per", as in "as `X` has it", nor takes a possessive; each of those is a name or a gloss.
    The reader decides whether any other is a name."""
    closes = re.match(r"\s*\)?\s*(?:[.;:,!?]|$)", after)
    enclosed = before.count("(") > before.count(")") or before.count('"') % 2
    opens = re.fullmatch(r"\s*(?:[-*]\s+|\d+\.\s+)?(?:\*\*[^*]*\*\*\s*)?", before)
    named = re.search(r"\b(?:as|per)\s+(?:[\w-]+\s+){0,3}$", before, re.I) or after.startswith("'")
    return not (closes or enclosed or opens or named)


def code_masked(s):
    """-> a sentence with its inline code masked, so code counts as one word."""
    return constructs.CODE_SPAN.sub(lambda m: "X" * len(m.group(0)), s)


def voice_candidates(root):
    """-> list of (path, line, kind, context) for each word and construction Clear Prose has a
    reader test in a sentence of prose, tables and headings aside, each paragraph whose rhythm or
    semicolons a reader tests, each sentence carrying more than one citation, and each citation inside
    its clause. Places to read, never findings."""
    out, terms = [], voice_terms(root)
    if terms is None:
        out.append((CLEAR_PROSE_FILE, 0, "missing table", "no Clear Prose tables of words to read the prose against"))
    for f in voice_files(root):
        rel, text = f.relative_to(root).as_posix(), read(f)
        for n, s, masked in prose_sentences(text):
            long = len(words_of(code_masked(s))) > LONG_SENTENCE_WORDS
            for m in terms.finditer(masked) if terms else ():
                out.append((rel, n, f"a word kept only for its value: {m.group(1).lower()}", s.strip()))
            for kind, pattern in SENTENCE_PATTERNS:
                if (long or kind not in LONG_ONLY) and pattern.search(masked):
                    out.append((rel, n, kind, s.strip()))
        for n, lengths, semicolons in paragraphs(text):
            if len(lengths) >= RHYTHM_SENTENCES:
                shape = f"{len(lengths)} sentences, {round(sum(lengths) / len(lengths))} words on average, the shortest {min(lengths)}"
                if sum(lengths) / len(lengths) > RHYTHM_MEAN:
                    out.append((rel, n, "a paragraph whose sentences average long", shape))
                elif min(lengths) >= RHYTHM_SHORT:
                    out.append((rel, n, "a paragraph with no short sentence", shape))
            if semicolons > 1:
                out.append((rel, n, "more than one semicolon in a paragraph", f"{semicolons} semicolons"))
    return out + citation_candidates(root)


def paragraphs(text):
    """-> (first line, [words in each sentence], semicolons) for each paragraph of prose: lines
    between blank lines, a list item, a heading, a table, a field and a fenced block each ending one;
    inline code and quoted text hold no semicolon counted."""
    lines = strip_fences(text).split("\n")
    stands = reading.lines(text)
    cur, first = [], 0
    for n, line in enumerate(lines + [""], 1):
        stripped = line.lstrip()
        kind = stands[n - 1].kind if n <= len(stands) else reading.BLANK
        prose = stripped and kind not in NOT_PROSE and kind != reading.LIST_ITEM and not stripped.startswith(("---", "> ")) \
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


def style_and_agent_candidates(root):
    """-> list of (path, line, kind, context), for the Finished style and Agent agnostic audits.
    Places to read, never findings."""
    out, style = [], style_phrases(root)
    if style is None:
        out.append((FINISHED_STYLE_FILE, 0, "missing table", "no table of a finished spec's phrases to read the specs against"))
    for f in md_files(root) if style else []:
        rel = f.relative_to(root).as_posix()
        if not rel.startswith("specs/") or rel == SPECS_AGENTS or rel.startswith(STYLE_RULE_DIR):
            continue
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = style.search(line)
            if m:
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a phrase that may be drafting residue", line[a:b].strip()))
    instructions = [root / "AGENTS.md", root / SPECS_AGENTS]
    for name in skill_dirs(root):
        base = root / ".ai/skills" / name
        if base.is_dir():
            instructions += sorted(p for p in base.rglob("*") if p.suffix in {".md"} | SCRIPT_SUFFIXES)
    instructions += kept_test_scripts(root)
    for f in instructions:
        if not f.exists():
            continue
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(read(f).split("\n"), 1):
            m = VENDOR_NAMES.search(line)
            if m and not line.startswith("VENDOR_NAMES"):
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, "a line naming a vendor, model or tool", line[a:b].strip()))
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if rel.startswith(".ai/skills/"):
            continue
        for n, s in long_sentences(read(f)):
            out.append((rel, n, "a long sentence of chained clauses, which may need a second read", s.strip()))
        if rel in (SPECS_AGENTS, SPECS_MAIN, SPECS_ARCHITECTURE) or rel.startswith("specs/methodology/"):
            for n, path in application_paths(read(f)):
                out.append((rel, n, "a path into the application specs, which may be an example from inside the house", path))
    return out


# A definition's other full names are its trailing sentence, "Also called X." or "Also called
# X, Y.", optional; a term's abbreviation is in its own column.
OTHER_NAMES = re.compile(r'(?:\s*Also called ([^.]+)\.)?\s*$')
BARE_TERM = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ,'-]*$")
TABLE_RULE = re.compile(r'^\|[\s|:-]+\|$', re.M)


def glossary_terms(root):
    """-> (header, [(line, term, abbreviation, other names, definition, where the other names
    start, cells)]), or None when there is no glossary."""
    g = root / GLOSSARY
    if not g.exists():
        return None
    rows, header = [], None
    for n, line in enumerate(read(g).split("\n"), 1):
        if not line.startswith("|") or TABLE_RULE.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
            continue
        term, abbreviation, definition = cells[0], (cells[1] if len(cells) > 2 else ""), "|".join(cells[2:])
        m = OTHER_NAMES.search(definition)
        others = ([abbreviation] if abbreviation else []) + \
                 ([x.strip() for x in m.group(1).split(",")] if m.group(1) else [])
        rows.append((n, term, abbreviation, others, definition, m.start(), len(cells)))
    return header, rows


# @canon-spec specs/methodology/glossary/writing-an-entry.md § Writing an Entry
def glossary_findings(scope):
    """The glossary cites nothing and holds one table of bare terms, unique and sorted, each with
    its abbreviation in its own column and its definition ending with its other full names in the
    fixed form, none shared or equal to a term."""
    root = scope.root
    got = glossary_terms(root)
    if got is None:
        return [(GLOSSARY_RULE, GLOSSARY, 0, "the glossary is missing")]
    header, rows = got
    found, text = [], read((root / GLOSSARY))
    for n, line in enumerate(strip_fences(text).split("\n"), 1):
        if CITATION.search(line) or WHOLE_FILE.search(line):
            found.append((GLOSSARY_RULE, GLOSSARY, n, "the glossary cites nothing"))
    if header != ["Term", "Abbreviation", "Definition"]:
        found.append((GLOSSARY_RULE, GLOSSARY, 0, "the table's header is not | Term | Abbreviation | Definition |"))
    if len(TABLE_RULE.findall(text)) != 1:
        found.append((GLOSSARY_RULE, GLOSSARY, 0, "the glossary does not hold exactly one table"))
    folded = [t.casefold() for _, t, _, _, _, _, _ in rows]
    if folded != sorted(folded):
        found.append((GLOSSARY_RULE, GLOSSARY, 0, "the terms are not in sorted order"))
    owner = {}
    for n, term, abbreviation, others, definition, trail, width in rows:
        if width != 3:
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: a row holds a term, its abbreviation or none, and a definition, nothing else"))
        if abbreviation and not BARE_TERM.match(abbreviation):
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: not a bare abbreviation: {abbreviation}"))
        if not BARE_TERM.match(term):
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"not a bare term: {term}"))
        if folded.count(term.casefold()) > 1 and [t for _, t, *_ in rows].count(term) == 1:
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"the term is listed twice: {term}"))
        if re.search(r'\bAbbreviated\b', definition):
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: an abbreviation goes in its Abbreviation column"))
        if re.search(r'\bAlso called\b', definition[:trail]):
            found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: other full names are the trailing sentence, Also called"))
        for o in others:
            k = o.casefold()
            if k in folded:
                found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: the other name {o} is a term"))
            elif owner.setdefault(k, term) != term:
                found.append((GLOSSARY_RULE, GLOSSARY, n, f"{term}: the other name {o} also belongs to {owner[k]}"))
    return found


# @canon-spec specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation
def abbreviation_findings(scope):
    """An abbreviation inside the house, in the glossary's Abbreviation column or recorded in the application specs
    as "(abbreviated X)", is used in no specification, file of agent instructions or skill, its scripts among it, but where it is recorded, and is
    recorded once; the term is spelled out everywhere else, and the short form is for people."""
    root = scope.root
    got = glossary_terms(root)
    names = [abbreviation for _, _, abbreviation, _, _, _, _ in got[1] if abbreviation] if got else []
    found = []
    app = sorted(indexed(root, "specs/application"))
    for f in app:
        for n, line in enumerate(read(f).split("\n"), 1):
            for m in RECORDED_ABBREVIATION.finditer(line):
                if not re.fullmatch(r"[A-Za-z0-9]+", m.group(1)):
                    found.append((ABBREVIATION_RULE, f.relative_to(root).as_posix(), n,
                                  "not a bare abbreviation: " + m.group(1)))
                    continue
                if m.group(1) in names:
                    found.append((ABBREVIATION_RULE, f.relative_to(root).as_posix(), n,
                                  "an abbreviation inside the house recorded a second time: " + m.group(1)))
                names.append(m.group(1))
    if not names:
        return []
    used = re.compile(r"(?<![A-Za-z0-9])(?:%s)s?(?![A-Za-z0-9])" % "|".join(re.escape(n) for n in sorted(set(names), key=len, reverse=True)), re.I)
    files = [p for p in md_files(root) if not p.relative_to(root).as_posix().startswith(".ai/")]
    for name in skill_dirs(root):
        base = root / ".ai/skills" / name
        if base.is_dir():
            files += sorted(p for p in base.rglob("*") if p.suffix in {".md"} | SCRIPT_SUFFIXES)
    files += kept_test_scripts(root)
    for f in files:
        rel = f.relative_to(root).as_posix()
        if not f.is_file():
            continue
        text = read(f)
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
                line = " ".join(m.group(0) for m in DIAGRAM_LABEL.finditer(line))
            if rel == GLOSSARY and line.startswith("|"):
                # the Abbreviation column is where the methodology's are recorded
                cells = line.split("|")
                if len(cells) > 3:
                    line = "|".join(cells[:2] + [""] + cells[3:])
            if f in app:
                line = RECORDED_ABBREVIATION.sub("", line)
            for m in used.finditer(line):
                found.append((ABBREVIATION_RULE, rel, n,
                              "an abbreviation inside the house, for people only; spell out its term: " + m.group(0)))
    return found


def glossary_candidates(root):
    """-> list of (path, line, kind, context), for the Glossary terms audit: a line outside the
    glossary where a term or one of its other names seems to be defined. Places to read."""
    got, out = glossary_terms(root), []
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
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if rel == GLOSSARY:
            continue
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = defining.search(line)
            if m:
                a, b = max(0, m.start() - 40), min(len(line), m.end() + 60)
                out.append((rel, n, "a glossary term that may be defined here", line[a:b].strip()))
    return out


# the rule of citing from code: a comment line naming the tag, and the form it takes in a script, a comment of its
# own holding the tag, a space and a citation
CITING_FROM_CODE = "sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code"
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code
CANON_SPEC_TAG = "@canon-spec"
# a comment naming the tag anywhere on a line, a line of code's trailing one among them; then its form
CANON_SPEC = re.compile(r"#.*" + CANON_SPEC_TAG + r"\b")
CANON_SPEC_FORM = re.compile(r"^\s*# " + CANON_SPEC_TAG + r" (\S.*?)\s*$")


def canon_spec_annotations(root):
    """Each line of a registered skill's scripts, the code the skills share or the kept tests' code naming the
    canon-spec tag -> [(the skill's directory name, or KEPT_TESTS_CODE for the kept tests' code, the script's path, its
    1-based line, the line)], in the files' order and their lines'."""
    out = []
    for name in skill_dirs(root):
        for f in sorted((root / ".ai/skills" / name).rglob("*")):
            if f.suffix not in SCRIPT_SUFFIXES or "__pycache__" in f.parts:
                continue
            rel = f.relative_to(root).as_posix()
            out += [(name, rel, i, line) for i, line in enumerate(read(f).split("\n"), 1) if CANON_SPEC.search(line)]
    for f in kept_test_scripts(root):
        rel = f.relative_to(root).as_posix()
        out += [(KEPT_TESTS_CODE, rel, i, line) for i, line in enumerate(read(f).split("\n"), 1) if CANON_SPEC.search(line)]
    return out


# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]
def canon_named_findings(scope):
    """Each line of a registered skill's Python scripts, or of the code the skills share, naming the canon in a comment
    or a docstring outside a spec annotation, by the one unit making the check."""
    root = scope.root
    import code_checks
    import spec_text
    canon, out = spec_text.canon_files(root), []
    for name in skill_dirs(root):
        for f in sorted((root / ".ai/skills" / name).rglob("*.py")):
            if "__pycache__" in f.parts:
                continue
            rel = f.relative_to(root).as_posix()
            out += [(CANON_NAMED, rel, n, "names the canon outside a spec annotation: " + line.strip())
                    for n, line in code_checks.canon_named_outside_an_annotation(rel, read(f), canon)]
    return out


CANON_NAMED = CITING_FROM_CODE + " § Script Checks [Name: canon-named-only-in-an-annotation]"


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
# @canon-spec specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Citing From Code
def canon_spec_findings(scope):
    """Each canon-spec annotation in a registered skill's scripts or the code the skills share: in its
    form, citing the specs' entry point or a methodology file, or a section of one, that exists, a part it cites
    being a check's record, matching one record, and each run of them on consecutive lines sorted in plain character order."""
    root = scope.root
    out, run = [], []
    annotations = canon_spec_annotations(root)
    for k, (_, rel, i, line) in enumerate(annotations):
        m = CANON_SPEC_FORM.match(line)
        if not m:
            out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation not in its form: " + line.strip()))
        else:
            cite = m.group(1)
            run.append((i, cite))
            path, lineage, sel = parse_citation(cite, rel)
            target = root / path
            if not (path == SPECS_AGENTS or path.startswith("specs/methodology/")) or not path.endswith(".md"):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing neither specs/AGENTS.md nor a methodology spec: " + cite))
            elif path.endswith("/index.md"):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing an index.md, never a citation target: " + cite))
            elif not target.is_file():
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation naming no file: " + path))
            elif lineage and lineage not in sections(read(target)):
                out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation naming no heading: " + cite))
            elif sel is not None:
                # of the records, a check's alone
                if (type_of(lineage.split(" § ")[-1], path) or {}).get("home") not in CHECK_HOMES:
                    out.append((CITING_FROM_CODE, rel, i, "a canon-spec annotation citing a part of a section that is no check's record: " + cite))
                else:
                    # a unit carrying out a check cites the check's record
                    record_citation(sel, path, lineage, {path: read(target)}, rel, i, out)
        # a run ends where the next annotation is not on the next line of the same script
        following = annotations[k + 1] if k + 1 < len(annotations) else None
        if not following or following[1] != rel or following[2] != i + 1:
            if run and [c for _, c in run] != sorted(c for _, c in run):
                out.append((CITING_FROM_CODE, rel, run[0][0], "canon-spec annotations not sorted in plain character order"))
            run = []
    return out


# the home of the type whose records are a skill's script checks
SCRIPT_CHECK_HOME = "specs/methodology/checks.md § Script Check"
# @canon-spec specs/methodology/checks.md § Check
# the homes of the two types a check's record takes
CHECK_HOMES = (SCRIPT_CHECK_HOME, "specs/methodology/checks.md § Semantic Check")
# the record of the check this script carries out over the Script Check records
SCRIPT_CHECK_CARRIED_OUT = "skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]"


# the record of the check holding a form template in the core canon to its form; a placeholder, a token in braces; a field a template lays out, its key and its placeholder; a citation a placeholder
# holds, its file and its section; and a heading
FORM_TEMPLATE_RULE = "scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]"
PLACEHOLDER = re.compile(r"\{[^{}]*\}")
TEMPLATE_FIELD = re.compile(r"^\s*(?:- )?\*\*([^*]+):\*\*\s*(\{.*\})")
PLACEHOLDER_CITE = re.compile(r"`(specs/[^`§]+?\.md) § ([^`\[]+?)(?: \[[^`]*\])?`")
TEMPLATE_HEADING = re.compile(r"^#{1,6} \S")


def _form_parts(root, path, lineage):
    """The headings a form's table of parts gives, in its order: the first literal of each Heading cell of the table
    keyed by Part in the section `lineage` of `path` -> [heading], or None where the section holds no such table."""
    f = root / path
    if not f.is_file():
        return None
    text = read(f)
    span = sections(text).get(lineage)
    if not span:
        return None
    lines = text.split("\n")[span[0]:span[1]]
    head = next((i for i, l in enumerate(lines) if l.startswith("| Part | Heading |")), None)
    if head is None:
        return None
    parts = []
    for l in lines[head + 2:]:
        if not l.startswith("|"):
            break
        m = re.search(r"`([^`]+)`", l.strip().strip("|").split("|")[1])
        if m:
            parts.append(m.group(1).strip())
    return parts


# @canon-spec specs/methodology/scope/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
def form_template_findings(scope):
    """Each form template in the core canon, a file under specs/ whose name ends
    `-form-template`, cites a section in its first placeholder; each heading it lays out, outside a fence, is a part's
    heading that section's table of parts gives, in the table's order; and each field it lays out with a placeholder
    citing a record type's section is a field that type declares, in the type's order, a record's first field opening
    the next record."""
    root = scope.root
    homes = {spec["home"]: spec for spec in TYPES.values()}
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if not rel.startswith("specs/") or not f.stem.endswith("-form-template"):
            continue
        body = read(f)
        first = PLACEHOLDER.search(body)
        cite = PLACEHOLDER_CITE.search(first.group(0)) if first else None
        if not cite:
            out.append((FORM_TEMPLATE_RULE, rel, 1, "a form template whose first placeholder cites no section stating its form"))
            continue
        parts = _form_parts(root, cite.group(1), cite.group(2).strip())
        lines, at = body.split("\n"), -1
        order = {}
        stands = reading.lines(body)
        for i, line in enumerate(lines):
            if stands[i].fenced:
                continue
            if parts is not None and stands[i].kind == reading.HEADING and TEMPLATE_HEADING.match(line):
                heading = line.strip()
                if heading not in parts:
                    out.append((FORM_TEMPLATE_RULE, rel, i + 1, f"a heading no part of its form gives: {heading}"))
                elif parts.index(heading) <= at:
                    out.append((FORM_TEMPLATE_RULE, rel, i + 1, f"a heading out of its form's order: {heading}"))
                else:
                    at = parts.index(heading)
            m = TEMPLATE_FIELD.match(line)
            if not m:
                continue
            key = m.group(1).strip()
            for path, lineage in PLACEHOLDER_CITE.findall(m.group(2)):
                spec = homes.get(f"{path} § {lineage.strip()}")
                if not spec:
                    continue
                declared = list(spec["fields"]) + [k for k in spec["section_fields"] if k not in spec["fields"]]
                if key not in declared:
                    out.append((FORM_TEMPLATE_RULE, rel, i + 1, f"a field its record type does not declare: {key}"))
                    continue
                k = declared.index(key)
                if k and order.get(spec["home"], -1) > k:
                    out.append((FORM_TEMPLATE_RULE, rel, i + 1, f"a field out of its record type's order: {key}"))
                order[spec["home"]] = k
    return out


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]
def script_check_carried_out_findings(scope):
    """Each Script Check record standing in the specs, a record in a fenced block aside, cited by a canon-spec
    annotation in the scripts of a skill its Carried Out By names, or in the code the skills share. A kept test's
    annotation says the test holds the check, and never counts as a unit's that carries it out."""
    root = scope.root
    cited = {}
    for name, _, _, line in canon_spec_annotations(root):
        m = CANON_SPEC_FORM.match(line)
        if m and name != KEPT_TESTS_CODE:
            cited.setdefault(m.group(1), set()).add(name)
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        if not rel.startswith("specs/") or is_form_template(rel):
            continue
        body = read(f)
        for lineage, (h, _) in sections(body).items():
            spec = type_of(lineage.split(" § ")[-1], rel)
            if not spec or spec["home"] != SCRIPT_CHECK_HOME:
                continue
            records, _ = parse_records(body, lineage, spec["section_fields"])
            for rec in records:
                values = dict((k, v) for k, v, _ in rec)
                named = str(values.get("Name", "")).strip()
                skills = set(re.findall(r"`\.ai/skills/([^`/]+)/`", str(values.get("Carried Out By", ""))))
                if not cited.get(f"{rel} § {lineage} [Name: {named}]", set()) & (skills | {"lib"}):
                    line = next((ln for k, _, ln in rec if k == "Name"), h) + 1
                    out.append((SCRIPT_CHECK_CARRIED_OUT, rel, line, f"a script check no canon-spec annotation cites in the scripts of a skill carrying it out, or in the code the skills share: {named}"))
    return out


SUB_SCOPES_HOME = "specs/methodology/design-workflow/designs-reviews.md"


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def sub_scope_findings(scope):
    """The sub-scope names the skills' shared code copies, against the Sub-scopes table they are copied from."""
    root = scope.root
    from design_documents import SUB_SCOPES
    if SUB_SCOPES_HOME not in scope.known:
        return []
    text = read(root / SUB_SCOPES_HOME)
    table = re.search(r'^\*\*Table Name:\*\* Sub-scopes \\\n(?:[^\n]+\n)*\n\|[^\n]*\n\|[-| ]+\|\n((?:\|[^\n]*\n)+)', text, re.M)
    if not table:
        return [(AUTHORING, SUB_SCOPES_HOME, 0, "the Sub-scopes table is missing")]
    named = re.findall(r'^\|\s*`([^`]+)`\s*\|', table.group(1), re.M)
    if named != list(SUB_SCOPES):
        return [(AUTHORING, SUB_SCOPES_HOME, 0, f"the Sub-scopes table names {named}, not the sub-scopes the scripts read, {list(SUB_SCOPES)}")]
    return []


# @canon-spec specs/methodology/skills/registered-skills.md § Registered Skills
def registry_findings(scope):
    """The skills registry: it names each skill it registers, and each registered skill has its skill file; a missing
    or empty registry is a finding, never an empty scope."""
    names, found = registry(scope.root)
    return found + [(REGISTRY_RULE, REGISTRY, 0, f"the registered skill {n} has no SKILL.md")
                    for n in names if not (scope.root / ".ai/skills" / n / "SKILL.md").exists()]


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def scope_findings(scope):
    """The scope's kinds are the ones the script reads, and each home its table names exists."""
    root = scope.root
    found = []
    scope = root / SCOPE_TREE
    if not scope.exists():
        return found
    text = read(scope)
    rows = re.findall(r'^\|\s*([A-Z][^|]*?)\s*\|[^|]*\|([^|]*)\|', level2_section(text, "What Spec of Record Governs") or "", re.M)
    rows = [(k, named) for k, named in rows if k != "Kind"]
    kinds = {k for k, _ in rows}
    if kinds != SCOPE_KINDS:
        found.append((SCOPE_HOME, SCOPE_TREE, 0, f"the kinds are {sorted(kinds)}, not the ones the script reads, {sorted(SCOPE_KINDS)}"))
    for kind, named in rows:
        for home in re.findall(r'`([^`]+)`', named):
            path = home.split(" § ")[0].strip()
            if path.endswith((".md", "/")) and not (root / path.rstrip("/")).exists():
                found.append((SCOPE_HOME, SCOPE_TREE, 0, f"the {kind} row names {path}, which does not exist"))
    return found


# @canon-spec specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope
def scope_tree_findings(scope):
    """The scope's tree names exactly the methodology's files and folders, each folder alone, and every path it names
    exists."""
    root = scope.root
    if not (root / SCOPE_TREE).exists():
        return []
    text = read(root / SCOPE_TREE)
    found = []
    shape = reading.sections(text).get(("The Shape of the Scope",))
    tree = next((b.content + "\n" for b in reading.blocks(text) if shape and shape.line < b.opens and b.closed and not b.info), None)
    rule = "scope/what-spec-of-record-governs.md § The Shape of the Scope"
    if tree is None:
        return [(rule, SCOPE_TREE, 0, "the scope's tree is missing")]
    stack, listed = [], set()
    for line in tree.split("\n"):
        m = re.match(r'^([│ ├└─]*)(\S+)', line)
        if not m or not m.group(2).strip("…"):
            continue
        depth, name = len(m.group(1)) // 4, m.group(2)
        stack = stack[:depth] + [name]
        path = "".join(s if s.endswith("/") else s + "/" for s in stack[:-1]) + name
        if "<" in path:
            continue
        full = path
        if not (root / full.rstrip("/")).exists():
            found.append((rule, SCOPE_TREE, 0, f"the tree names {full}, which does not exist"))
        inner = full[len("specs/methodology/"):].rstrip("/") if full.startswith("specs/methodology/") else ""
        if inner and "/" not in inner:
            listed.add(name)
        elif inner:
            found.append((rule, SCOPE_TREE, 0, f"the tree draws {full}, inside a methodology folder its own index.md lists"))
    # the methodology's top level as its index names it, a folder by its name ending `/`, and the index itself, its
    # main file among them where it holds one, the tree drawing a main file only where one stands
    idx = root / "specs/methodology/index.md"
    actual = set(re.findall(r'^\|\s*`([^`]+)`', read(idx), re.M)) | {"index.md"} if idx.is_file() else set()
    for n in sorted(actual - listed):
        found.append((rule, SCOPE_TREE, 0, f"the tree does not name specs/methodology/{n}"))
    for n in sorted(listed - actual):
        found.append((rule, SCOPE_TREE, 0, f"the tree names specs/methodology/{n}, which is not there"))
    return found


# @canon-spec specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def skill_findings(scope):
    """Each registered skill's form: its skill file's front matter, its Workflow section, and its entry-point script."""
    root, found = scope.root, []
    for n in registry(root)[0]:
        d = root / ".ai/skills" / n
        rel = f".ai/skills/{n}/SKILL.md"
        if not (d / "SKILL.md").exists():
            continue  # registry_findings reports it
        fm = re.match(r'^---\n(.*?)\n---', read((d / "SKILL.md")).replace("\r\n", "\n"), re.S)
        meta = dict(re.findall(r'^(\w+):\s*(.*)$', fm.group(1), re.M)) if fm else {}
        if not fm:
            found.append((AUTHORING, rel, 1, "SKILL.md does not open with YAML front matter"))
        if meta.get("name", "").strip() != n or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)+', n):
            found.append((AUTHORING, rel, 1, f"front matter name is not the kebab-case directory name {n}"))
        if not meta.get("description", "").strip():
            found.append((AUTHORING, rel, 1, "front matter has no description"))
        if len(meta.get("description", "").strip()) > 1024:
            found.append((AUTHORING, rel, 1, "front matter description is longer than 1024 characters"))
        if len(n) > 64:
            found.append((AUTHORING, rel, 1, f"skill name is longer than 64 characters: {n}"))
        if level2_section(strip_fences(read((d / "SKILL.md"))), "Workflow") is None:
            found.append((AUTHORING, rel, 0, "SKILL.md has no ## Workflow section"))
        if (d / "scripts").is_dir() and not (d / "scripts" / (n + ".py")).exists():
            found.append((AUTHORING, f".ai/skills/{n}/scripts", 0, f"no entry-point script named {n}.py"))
    return found


def script_lines(path):
    """-> [(line_no, text)] of a script's comments and docstrings, where its prose is."""
    out, in_doc = [], False
    for n, line in enumerate(read(path).split("\n"), 1):
        s = line.strip()
        if path.suffix == ".py" and s.count('"""') % 2 == 1:
            out.append((n, line))
            in_doc = not in_doc
        elif in_doc or s.startswith("#"):
            out.append((n, line))
    return out


def candidates(root):
    """-> list of (path, line, pattern, context), for the Ordinals and counts audit."""
    out = []

    def scan(rel, n, line, patterns):
        for name, rx in patterns:
            m = rx.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 60)
                out.append((rel, n, name, line[s:e].strip()))

    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        text = read(f)
        md = strip_fences(text).split("\n")
        heads = {h.line for h in reading.headings(text)}
        for n, line in enumerate(md, 1):
            if n < len(md) and md[n].strip() and n not in heads:
                # a count wrapped onto the next line: add that line's opening words
                line = line + " " + " ".join(md[n].split()[:3])
            patterns = CANDIDATE + ([("count in a heading", re.compile(rf"\b{_NUM}\b|\d", re.I))]
                                    if n in heads else [])
            scan(rel, n, line, patterns)
    scripts = [f for n in skill_dirs(root) if (root / ".ai/skills" / n).is_dir()
               for f in sorted((root / ".ai/skills" / n).rglob("*")) if f.suffix in SCRIPT_SUFFIXES] + kept_test_scripts(root)
    for f in scripts:
        rel = f.relative_to(root).as_posix()
        lines = script_lines(f)
        for k, (n, line) in enumerate(lines):
            # a count wrapped onto the next line, "three" then "config.yaml files"
            nxt = " " + lines[k + 1][1].strip() if k + 1 < len(lines) else ""
            scan(rel, n, line + nxt, CANDIDATE + [("numbered comment", NUMBERED_COMMENT)])
    return out


# other text pointed at by direction rather than cited. A word placing something in a hierarchy or a layout, one
# level below a heading, is none of this, so these are places to read, never findings.
DIRECTION = re.compile(
    r"\b(?:the|each|every|this|these|those|its|in|as|per|by|defined|described|stated|shown|given|listed)\s+"
    r"(?:[\w-]+\s+){0,4}?(?:above|below)\b(?!\s+(?:the|an|its|their|every|one|that|which|them)\b)"
    r"|\b(?:already\s+)?(?:named|described|stated|given|listed|defined|shown|mentioned|drawn)\s+(?:above|below|next|earlier)\b"
    r"|\bfollows?\s+the\s+(?:table|list|tree|steps?)\b"
    r"|\bsteps?\s+[\d.]+(?:\s*(?:,|and|to)\s*[\d.]+)*\s+(?:above|below)\b"
    r"|\b(?:what|that|which|as)\s+(?:follows?|precedes?)\b(?!\s+(?:from|for)\b)|\bsee\s+(?:above|below)\b"
    r"|\b(?:the\s+following|these\s+[\w-]+(?:\s+[\w-]+)?)\s*:"
    r"|\b(?:earlier|later)\s+in\s+this\s+(?:file|section|skill|document)\b"
    r"|\bas\s+(?:described|stated|noted|shown|given|defined)\s+(?:earlier|previously)\b|\b(?:foregoing|aforementioned)\b"
    r"|`\s+(?:above|below)\b|\((?:above|below)\)"
    r"|\b(?:next|previous|preceding|following|later|earlier)\s+(?:[\w-]+\s+)?(?:step|section|table|paragraph|list|heading|row|audit|algorithm|tree|lifecycle|constraint|dag|machine|form)s?\b",
    re.I)


def direction_candidates(root):
    """-> list of (path, line, pattern, context): candidate lines pointing at other text by direction,
    for the Ordinals and counts audit."""
    out = []
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
            m = DIRECTION.search(line)
            if m:
                s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                out.append((rel, n, "pointed at by direction", line[s:e].strip()))
    for base in [root / ".ai/skills" / n for n in skill_dirs(root)] + [None]:
        for f in kept_test_scripts(root) if base is None else sorted(base.rglob("*")) if base.is_dir() else []:
            if f.suffix in SCRIPT_SUFFIXES:
                for n, line in script_lines(f):
                    m = DIRECTION.search(line)
                    if m:
                        s, e = max(0, m.start() - 60), min(len(line), m.end() + 40)
                        out.append((f.relative_to(root).as_posix(), n, "pointed at by direction", line[s:e].strip()))
    return out


def _span_fits(match):
    """Only backticks in selected key values can widen a citation's delimiter."""
    held = match.group(1)
    delimiter = len(match.group(0)) - len(match.group(0).lstrip("`"))
    if "`" not in held:
        return delimiter == 1
    citation = reading.parse_citation(held)
    if not citation or not citation.part:
        return False
    names = [citation.file, *citation.lineage, *(key for keys, _ in citation.part for key in keys)]
    if any("`" in name for name in names):
        return False
    runs = [len(run) for _, value in citation.part for run in re.findall(r"`+", value)]
    return bool(runs) and delimiter == max(runs) + 1


def skill_candidates(root):
    """An unregistered skill whose own file cites the methodology's rules, which may belong to the
    methodology or may simply follow Authoring a Skill; and a registered skill's script importing
    from outside the standard library, which the rule allows where the standard library
    cannot serve; and a skill's long sentence of chained clauses, and a path into the application
    specs in a skill, for the Skill form audit's reading of Clear Prose. Places to read, never findings."""
    out, names = [], set(registry(root)[0])
    base = root / ".ai/skills"
    if base.is_dir():
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            sk = d / "SKILL.md"
            if d.name not in names and sk.exists() and re.search(r'specs/(?:methodology/|AGENTS\.md)', read(sk)):
                out.append((f".ai/skills/{d.name}/SKILL.md", 0, "unregistered skill citing the methodology's rules", d.name))
    stdlib = set(getattr(sys, "stdlib_module_names", ()))
    if not stdlib:
        out.append(("(this Python)", 0, "imports not checked", "sys.stdlib_module_names needs Python 3.10 or later"))
    # a skill's script may import its own helpers beside it and the code the skills share
    lib = {p.stem for p in (base / "lib").glob("*.py")} if (base / "lib").is_dir() else set()
    for n in sorted(names) + (["lib"] if lib else []):
        for py in sorted((base / n).rglob("*.py")):
            for k, line in enumerate(read(py).split("\n"), 1):
                m = re.match(r'^\s*(?:import\s+([A-Za-z_]\w*)|from\s+([A-Za-z_]\w*)[\w.]*\s+import\b)', line)
                mod = m and (m.group(1) or m.group(2))
                if mod and stdlib and mod not in stdlib and mod not in lib and not (py.parent / f"{mod}.py").exists():
                    out.append((py.relative_to(root).as_posix(), k, "import from outside the standard library", line.strip()))
    for n in sorted(names) + (["lib"] if lib else []):
        for f in sorted((base / n).rglob("*.md")):
            for k, s in long_sentences(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a long sentence of chained clauses, which may need a second read", s.strip()))
            for k, path in application_paths(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
        for f in sorted(p for p in (base / n).rglob("*") if p.suffix in SCRIPT_SUFFIXES):
            for k, path in application_paths(read(f)):
                out.append((f.relative_to(root).as_posix(), k, "a path into the application specs, which may be an example from inside the house", path))
    return out


def literal_candidates(root):
    """-> list of (path, line, kind, context), for the Markup audit.

    A backtick span naming no heading, field key, path, citation, identifier or markup
    the project holds may be a name; an italic span of more than a few words may be stress
    that needs structure instead. Places to read, never findings.
    """
    known, out, fenced = set(FIELD_KEYS), [], []
    for f in md_files(root):
        text = read(f)
        known.update(title for _, title in headings(text))
        # a span written verbatim in a fenced example, a Gherkin keyword or a Mermaid
        # directive, is literal text the project itself shows
        fenced += [b.content + "\n" for b in reading.blocks(text) if b.closed]
    fenced_words = set(" ".join(fenced).split())
    fenced_text = "\n".join(fenced)
    literal = re.compile(r'[§/._*\[\]:=()<>#;~]|^-|^[a-z0-9-]+$')
    for f in md_files(root):
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(strip_fences(read(f)).split("\n"), 1):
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


def candidate_groups(root):
    """-> [(heading, [(path, line, name, context)], counted)]: each reading audit's candidates, in the order they are
    listed; counted marks the group of Clear Prose's reader tests, listed as a count for each file unless asked in
    detail."""
    text_of = {f.relative_to(root).as_posix(): read(f) for f in md_files(root)}
    return [
        ("Candidates for the Ordinals and counts audit: numbers, places to read, not findings", candidates(root), False),
        ("Candidates for the Markup audit: places to read, not findings", literal_candidates(root), False),
        ("Candidates for the Glossary terms audit: places to read, not findings", glossary_candidates(root), False),
        ("Candidates for the Finished style and Agent agnostic audits: places to read, not findings",
         style_and_agent_candidates(root), False),
        ("Candidates for the Finished style audit's reading of Clear Prose and of where a citation sits: places to "
         "read, not findings", voice_candidates(root), True),
        ("Candidates for the Skill form audit: places to read, not findings", skill_candidates(root), False),
        ("Candidates for the Ordinals and counts audit: text pointed at by direction, places to read, not findings",
         direction_candidates(root), False),
        ("Candidates for the Construct choice and form audit: places to read, not findings",
         constructs.run_checks(text_of)[2], False),
    ]


ONE_FILE_CHECKS = (block_field_findings, literal_text_findings, bold_span_findings, italic_opening_findings,
                   numbered_findings, working_file_named_findings, loose_section_findings, heading_findings,
                   scenario_findings, mermaid_flowchart_findings, image_findings)
ACROSS_FILES_CHECKS = (blank_line_findings, citation_findings, direction_findings, skill_citation_findings,
                       technical_specs_findings, diagram_form_findings, environments_findings, record_form_findings,
                       field_place_findings, table_findings, mapping_table_findings)
SCOPE_CHECKS = (blank_line_table_findings, construct_findings, index_findings, canon_spec_findings,
                canon_named_findings, script_check_carried_out_findings, form_template_findings, mapping_rule_findings,
                example_pointer_findings, example_citation_findings, registry_findings, scope_findings, scope_tree_findings, skill_findings,
                sub_scope_findings, voice_table_findings, citation_link_findings, glossary_findings,
                abbreviation_findings, coverage_findings, ignored_findings, reviewer_findings)


def check(root, warned=None):
    """The audit's run over the scope -> [(rule, path, line, message)]: the scope read once from the root, or the
    scope given, each file handed to each check of one file and each check reading across files, and the scope
    handed to each check of the whole scope. A warning, what the specs record as a gap of the system, is appended to
    `warned` where a list is given, and is never a finding."""
    scope = root if isinstance(root, Scope) else Scope.read_from(root)
    if warned is not None:
        warned += scope.warned
    found = []
    for path, text in scope.text_of.items():
        for unit in ONE_FILE_CHECKS:
            found += [(rule, path, line, message) for rule, line, message in unit(path, text)]
        for unit in ACROSS_FILES_CHECKS:
            found += [(rule, path, line, message) for rule, line, message in unit(path, text, scope)]
    for unit in SCOPE_CHECKS:
        found += unit(scope)
    return found
